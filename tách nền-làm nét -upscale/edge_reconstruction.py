"""Local background-mixture fitting for keyed sprite contours."""
import cv2
import numpy as np


def linear(rgb):
    rgb = np.clip(rgb, 0, 1)
    return np.where(rgb <= .04045, rgb / 12.92, ((rgb + .055) / 1.055) ** 2.4)


def srgb(rgb):
    rgb = np.clip(rgb, 0, 1)
    return np.where(rgb <= .0031308, 12.92 * rgb, 1.055 * rgb ** (1/2.4) - .055)


def mixture_fraction(pixel, background, interior):
    vector = interior-background
    return np.clip(((pixel-background)*vector).sum(1) /
                   np.maximum((vector*vector).sum(1),1e-6),.01,1)


def reconstruct(rgb, alpha, initial, key_bg):
    """Return straight foreground RGB, bounded color correction support and local key."""
    mask = np.zeros_like(alpha, dtype=np.float32)
    # A transparent GIF border has no observable background mixture.
    if key_bg is None or not np.any(alpha > .04):
        return initial, mask, np.broadcast_to(np.zeros(3,np.float32), rgb.shape)
    bg = np.asarray(key_bg, dtype=np.float32)
    clear = ((alpha < .025) & (np.linalg.norm(rgb-bg, axis=2) < .22)).astype(np.float32)
    def blur(value):
        return cv2.GaussianBlur(value, (0,0), 3)
    local_bg = (blur(rgb*clear[:,:,None]) + .08*bg) / (blur(clear)[:,:,None] + .08)
    inside = (alpha > .12).astype(np.uint8)
    depth = cv2.distanceTransform(inside, cv2.DIST_L2, 5)
    smooth = cv2.GaussianBlur(alpha, (3,3), .65)
    gx = cv2.Sobel(smooth, cv2.CV_32F, 1, 0, scale=.125)
    gy = cv2.Sobel(smooth, cv2.CV_32F, 0, 1, scale=.125)
    gradient = cv2.magnitude(gx,gy)
    width = 1 + 2*np.clip(cv2.dilate(gradient,np.ones((5,5),np.uint8))*3,0,1)
    y,x = np.where((alpha>.015) & (depth<=width))
    if not len(y):
        return initial, mask, local_bg
    # The distance gradient points inward even on the opaque side of a hard edge.
    nx = gx[y,x]+cv2.Sobel(depth,cv2.CV_32F,1,0,scale=.125)[y,x]
    ny = gy[y,x]+cv2.Sobel(depth,cv2.CV_32F,0,1,scale=.125)[y,x]
    norm = np.maximum(np.hypot(nx,ny),.001)
    nx,ny = nx/norm,ny/norm
    obs = rgb[y,x]
    back = local_bg[y,x]
    obs_lin,back_lin = linear(obs),linear(back)
    coverage = alpha[y,x]
    acc = np.zeros_like(obs)
    weights = np.zeros_like(coverage)
    fitted_alpha = np.zeros_like(coverage)
    evidence = np.zeros_like(coverage)
    same = np.zeros_like(coverage)
    for dy in range(-4,5):
        for dx in range(-4,5):
            distance = np.hypot(dx,dy)
            if not 0 < distance <= 4.5:
                continue
            yy = np.clip(y+dy,0,alpha.shape[0]-1)
            xx = np.clip(x+dx,0,alpha.shape[1]-1)
            alignment = (nx*dx+ny*dy)/distance
            reliable = ((alpha[yy,xx]>.94) & (depth[yy,xx]>depth[y,x]+.35)
                        & (alignment>-.05))
            ref = rgb[yy,xx]
            difference = np.linalg.norm(obs-ref,axis=1)
            spatial = np.exp(-.22*distance)*np.clip(.45+.55*alignment,0,1)
            repeated = reliable & (depth[yy,xx]>2.5) & (distance>=2)
            same = np.maximum(same, repeated*np.exp(-(difference/.035)**2)*spatial)
            # Some palettized assets were composited in encoded RGB. Choose the
            # mixture model with the smaller residual measured in display space.
            ref_lin = linear(ref)
            a = mixture_fraction(obs,back,ref)
            al = mixture_fraction(obs_lin,back_lin,ref_lin)
            err = np.linalg.norm(back+a[:,None]*(ref-back)-obs,axis=1)
            err_lin = np.linalg.norm(srgb(back_lin+al[:,None]*(ref_lin-back_lin))-obs,axis=1)
            use_lin = err_lin < err
            frac = np.where(use_lin,al,a)
            residual = np.minimum(err,err_lin)
            # A drawn outline can be darker than the interior sample. Fit a
            # shaded reference plus key light without mistaking shading for spill.
            rr = (ref*ref).sum(1)
            bb = (back*back).sum(1)
            rb = (ref*back).sum(1)
            ro = (ref*obs).sum(1)
            bo = (back*obs).sum(1)
            det = np.maximum(rr*bb-rb*rb,1e-7)
            key_part = (bo*rr-ro*rb)/det
            shaded_alpha = np.clip(1-key_part,.04,1)
            shade = (ro*bb-bo*rb)/det/shaded_alpha
            shaded_ref = ref*np.clip(shade,.25,1)[:,None]
            shade_err = np.linalg.norm(obs-back-shaded_alpha[:,None]*(shaded_ref-back),axis=1)
            # A well-conditioned, substantially better fit is needed to change material shading.
            shaded = ((det>.025*rr*bb) & (key_part>.035) & (key_part<.94)
                      & (shade>=.25) & (shade<.99) & (shade_err+.012<residual))
            frac = np.where(shaded,shaded_alpha,frac)
            ref = np.where(shaded[:,None],shaded_ref,ref)
            residual = np.where(shaded,shade_err+.008,residual)
            use_lin &= ~shaded
            # Require a significant shift toward the measured key chromaticity.
            spill = obs-ref
            direction = back-ref
            spill -= spill.mean(1,keepdims=True)
            direction -= direction.mean(1,keepdims=True)
            projection = (spill*direction).sum(1)/np.maximum(np.linalg.norm(direction,axis=1),.001)
            conf = (np.clip((projection-.016)/.070,0,1)*np.exp(-(residual/.075)**2)
                    *np.clip((1-frac)/.12,0,1)*reliable)
            w = spatial*conf**3
            fitted_alpha += w*frac
            # Near zero alpha, inversion amplifies palette noise. Propagate the
            # interior estimate there; retain measured shading at larger alpha.
            div = np.maximum(frac,.20)[:,None]
            inferred = np.where(use_lin[:,None],
                srgb(back_lin+(obs_lin-back_lin)/div), back+(obs-back)/div)
            color = np.clip(ref + np.clip(inferred-ref,-.10,.10)*np.clip((frac-.15)/.5,0,1)[:,None],0,1)
            acc += w[:,None]*linear(color)
            weights += w
            evidence = np.maximum(evidence,conf)
    amount = evidence*np.clip(weights/.30,0,1)*(1-np.clip(same/.32,0,1))
    corrected = initial.copy()
    target = acc/np.maximum(weights[:,None],1e-7)
    corrected[y,x] = srgb(linear(initial[y,x])*(1-amount[:,None])+target*amount[:,None])
    # Refine coverage only where an interior/key mixture explains the observed
    # pixel. This is a per-pixel fit, with no geometric shrink of the matte.
    mix = fitted_alpha/np.maximum(weights,1e-7)
    alpha[y,x] += amount*(np.minimum(coverage,mix)-coverage)
    mask[y,x] = amount
    return corrected,mask,local_bg


def premul_base(rgb, alpha, size, padded):
    a = alpha.astype(np.float32)/255
    def resize(value):
        return cv2.resize(value,size,interpolation=cv2.INTER_CUBIC)
    coverage = resize(a)
    color = resize(linear(rgb)*a[:,:,None])/np.maximum(coverage[:,:,None],.02)
    return np.where((coverage>.04)[:,:,None],srgb(color),resize(padded))


def inspect_upscaled(texture, base, alpha, support, background):
    # Reject new upscaler color excursions toward the key only on supported edges.
    size = (texture.shape[1],texture.shape[0])
    rim = cv2.resize(cv2.dilate(support,np.ones((3,3),np.uint8)),size)
    direction = cv2.resize(background,size)-base
    direction -= direction.mean(2,keepdims=True)
    direction /= np.maximum(np.linalg.norm(direction,axis=2,keepdims=True),.001)
    excess = ((texture-base)*direction).sum(2)
    strength = rim*(alpha>0)*np.clip((excess-.008)/.035,0,1)
    return texture-(strength*np.maximum(0,excess))[:,:,None]*direction

