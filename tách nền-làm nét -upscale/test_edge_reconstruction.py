import unittest

import numpy as np

from edge_reconstruction import premul_base, reconstruct


class EdgeReconstructionTests(unittest.TestCase):
    def test_shaded_opaque_edge_and_original_material(self):
        bg = np.array([.94, .06, .88], np.float32)
        for material in ([.36, .37, .38], [.42, .14, .35], [.52, .12, .08]):
            with self.subTest(material=material):
                ref = np.array(material, np.float32)
                rgb = np.broadcast_to(bg, (31, 31, 3)).copy()
                alpha = np.zeros((31, 31), np.float32)
                rgb[6:25, 6:25] = ref
                alpha[6:25, 6:25] = 1
                shaded = .57 * ref
                rgb[6, 9:22] = .72 * shaded + .28 * bg
                fg, support, _ = reconstruct(rgb, alpha, rgb, bg)
                np.testing.assert_allclose(fg[6, 15], shaded, atol=.025)
                self.assertAlmostEqual(alpha[6, 15], .72, delta=.025)
                np.testing.assert_array_equal(fg[13, 13], ref)
                self.assertEqual(support[13, 13], 0)

    def test_hidden_rgb_does_not_bleed_during_resize(self):
        padded = np.full((9, 9, 3), [.32, .1, .26], np.float32)
        rgb = padded.copy()
        alpha = np.full((9, 9), 255, np.uint8)
        rgb[:, :4] = [1, 0, 1]
        alpha[:, :4] = 0
        result = premul_base(rgb, alpha, (27, 27), padded)
        np.testing.assert_allclose(result, np.broadcast_to(padded[0, 0], result.shape), atol=1e-5)


if __name__ == "__main__":
    unittest.main()
