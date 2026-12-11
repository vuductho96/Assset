# ZOOMBURST — Special Skills & Status Effects

| Metadata | Value |
|---|---|
| Document ID | SKL-001 |
| Version | 0.2.0 |
| Date | 2026-12-11 |
| Status | ESTABLISHED skill/voice direction; OBSERVED existing implementations; OPEN status and balance rules |
| Authority | [GAME_DESIGN](../GAME_DESIGN.md), [DECISIONS](../core/DECISIONS.md): DD-002, DD-004, DD-015–022, DD-028–031 |
| Open decisions | [OPEN_ITEMS](../core/OPEN_ITEMS.md): OI-006, OI-016–018, OI-020–022, OI-024–026, OI-033, OI-036–037, OI-039–040 |
| Baseline | [IMPLEMENTATION_BASELINE](../core/IMPLEMENTATION_BASELINE.md): IBL-09–10; additional selected source inspection below |
| Revision inspected | [c5f2e0f](https://github.com/vuductho96/ZoomBurst/commit/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb) |
| Verification | Source and document review only; no runtime, microphone or device tests executed |

## 1. Purpose and scope

Special skills supplement the central hold-and-swipe interaction. They allow the player to clear a cluster, propagate destruction or temporarily control enemy movement. The core fantasy remains direct interaction with the horde rather than controlling a hero, managing player health or waiting exclusively for cooldowns. Ordinary Voice Casting is an optional additional input path for the same abilities, not a separate combat economy.

This document owns activation, targeting, cooldown, skill lifecycle, status timing, input restriction and integration contracts. It does not authorize new elements, additional active skills, a new mana system, an Ultimate, a second combat engine or the sourcing of new SFX. Exact effect coefficients, rank mappings, status stacking and counterplay are subject to their respective open items.

### 1.1 Authority and status

- ESTABLISHED: agreed design direction. Preserve it when implementing a scoped change.
- OBSERVED: behavior or declaration read in the pinned source; not proof of successful execution.
- PROPOSED: technical contract or candidate for owner review; not independent authorization to alter gameplay.
- OPEN: unresolved rules or values. Keep working behavior until an approved change, or isolate experiments.
- DEFERRED: not part of current implementation authority.

If a source observation conflicts with the target design, record the gap rather than silently choosing one. In particular, existing permanent passive mechanics and temporary upgrades may overlap proposed elemental reactions. Preserve existing stable IDs and player data while resolving these differences.

## 2. Requirements and module ownership

| ID | Requirement | Status |
|---|---|---|
| SKL-R01 | Meteor, Thunder and Freeze supplement direct Swipe; preserve ordinary skill input paths | ESTABLISHED direction |
| SKL-R02 | Keyboard, HUD and voice use one activation authority, cooldown and targeting policy | Engineering contract; existing implementation partially observed |
| SKL-R03 | Only successful casts consume cooldown and count as casts; rejection is explicit | OBSERVED contract to preserve; new no-target rules OPEN |
| SKL-R04 | Use shared combat events, actual geometry and target eligibility; death/rewards processed once | ESTABLISHED integration |
| SKL-R05 | Status effects use explicit duration, eligibility, expiry and ownership | Engineering contract; exact policy OPEN |
| SKL-R06 | Enemy disruption is visible, bounded and restricted to in-game actions | ESTABLISHED direction; exact skills/timings OPEN |
| SKL-R07 | Skill effects, status timers, voice callbacks and UI cannot leak across runs | Engineering contract |
| SKL-R08 | Manual play remains available with microphone off, denied or unsupported | ESTABLISHED direction; OBSERVED fallback design |
| SKL-R09 | UI reflects authoritative cooldown, state and outcome, not animation estimates | ESTABLISHED direction |
| SKL-R10 | Skill power progression and synergy reuse existing IDs and proc budgets | ESTABLISHED direction; tuning OPEN |
| SKL-R11 | Ultimate and new SFX asset sourcing remain deferred | DEFERRED (DD-031) |

| Related module | Owns |
|---|---|
| [COMBAT](COMBAT.md) | Swipe, damage, collision, chain and death accounting |
| [INFECTION](INFECTION.md) | Simulation clock, pause, terminal result and pressure |
| [PERMANENT_SKILL_TREE](../progression/PERMANENT_SKILL_TREE.md) | Persistent stat/mechanic acquisition and migration |
| [ROGUELITE_CARDS](../progression/ROGUELITE_CARDS.md) | Temporary modifiers, ranks and offers |
| [CARD_UNLOCK](../progression/CARD_UNLOCK.md) | Campaign card eligibility including Toxic Gas |
| [BUILD_MILESTONES](../progression/BUILD_MILESTONES.md) | In-run evolution thresholds and behavior changes |
| [BUILD_SYNERGY](../progression/BUILD_SYNERGY.md) | Natural combinations, reaction rules and coefficients |
| [ENEMY_SYSTEM](../enemies/ENEMY_SYSTEM.md) | Enemy identities, life state and target eligibility |
| [ENEMY_BEHAVIORS](../enemies/ENEMY_BEHAVIORS.md) | Movement, burrow, phase, blink and selected special abilities |
| [BOSS_SYSTEM](../bosses/BOSS_SYSTEM.md) | Boss encounter and ability ownership |
| [ABYSSAL_BURROWER](../bosses/act02/ABYSSAL_BURROWER.md) | Screen invasion, web and acid encounter |
| [GAMEPLAY_HUD](../ui/GAMEPLAY_HUD.md) | Skill readiness, microphone UI, notices and input routing |
| [VFX_SYSTEM](../gamefeel/VFX_SYSTEM.md) | Effect rendering, layering and cosmetic budgets |
| [SFX_SYSTEM](../gamefeel/SFX_SYSTEM.md) | Existing audio hooks and later integration boundary |
| [STAT_TRACKING](../data/STAT_TRACKING.md) | Cast, damage, status and reaction attribution |
| [PERFORMANCE](../engineering/PERFORMANCE.md) | Profiling, budgets and low-quality equivalence |
| [QA_STANDARD](../engineering/QA_STANDARD.md) | Implementation and independent verification |

Several links point to planned modules. Their absence does not authorize filling their unresolved rules with assumptions.

## 3. Existing source baseline (OBSERVED)

The following source paths were inspected in the pinned revision above, either in the previous baseline audit or for this document. Recheck the actual branch before changes. Existing configuration is evidence, not the new final balance sheet.

| Source | Observed responsibility |
|---|---|
| `src/config/skills.ts` | Stable skill IDs, names, aliases, keyboard shortcuts, base cooldowns/floors, targeting labels, visuals and audio keys |
| `src/skills/SkillManager.ts` | Cast validation, deadlines, pending Meteor and Thunder, global/boss Freeze, cast counters, cleanup |
| `src/skills/SkillTargeting.ts` | Coordinate clamp, center fallback, nearest living target and densest grid bucket |
| `src/progression/RunStats.ts` | Effective skill radius, damage, target count, cooldown and duration |
| `src/config/balance.ts` | Temporary ranks and passive effect configuration |
| `src/config/passiveBalance.ts` | Existing passive caps, proc limits and status tuning |
| `src/core/PassiveCombat.ts` | Existing parallel/echo/split/trail, conditional Shatter, burn, poison and gravity effects |
| `src/core/CombatEvent.ts` | Source IDs, root lineage, target tracking, bounded secondary events |
| `src/core/Game.ts` | Skill tick and movement integration; shared damage/death logic |
| `src/config/voice.ts` | Supported language list, deduplication and retry constants |
| `src/voice/VoiceCommandRouter.ts` | Normalized exact aliases, ambiguity/duplicate rejection and cast callback |
| `src/voice/VoiceManager.ts` | Opt-in state, recognition generation token, bounded reconnect and suspension |
| `src/ui/SkillHud.ts` | Skill buttons, cooldown presentation, microphone state, command outcome |
| `src/main.ts` | Input dispatch and UI/lifecycle integration (selected source observations in IBL) |

### 3.1 Active skill configuration

| Stable ID | Key | Base cooldown | Minimum cooldown | Base effect | Targeting |
|---|---|---:|---:|---|---|
| `meteor` | 1 | 15 s | 7 s | radius 120; damage 12; 0.45 s before impact | Pointer or densest group fallback |
| `thunder` | 2 | 12 s | 6 s | radius 100; damage 5; 20 targets; 0.8 s nominal strike sequence | Nearest target followed by local jumps |
| `freeze` | 3 | 20 s | 10 s | duration 3 s; no base direct damage | Arena-wide movement freeze |

Radius values are runtime coordinate units in the current configuration, not guaranteed CSS pixels or future world units. Timing is simulation seconds. Thunder's initial target search and subsequent jump radius are different operations; do not interpret the radius as a limit on the initial search without inspecting code. Freeze has infinite configured targeting radius; do not pass Infinity into a finite area-rendering routine.

### 3.2 Existing temporary modifiers

| Stable rank ID | Observed effect declaration | Current rarity / max rank |
|---|---|---|
| `arcaneHaste` | Cooldown multiplier 0.9 per rank, subject to per-skill minimum | Rare / 8 |
| `meteorExpansion` | +20% of base Meteor radius per rank | Rare / 4 |
| `meteorOverload` | +30% of base Meteor damage per rank | Common / 4 |
| `thunderCascade` | +5 maximum Thunder targets per rank | Rare / 4 |
| `superconductor` | +25% of base Thunder damage per rank | Common / 4 |
| `absoluteZero` | +0.5 s of Freeze duration per rank, declared maximum 5 s for the rank component | Epic / 4 |

These are current declarations, not a final card catalog. `RunStats` combines additional permanent and passive modifiers, so the actual effective values cannot be inferred from these rows alone. Do not rename or duplicate internal IDs merely to simplify display labels. The separate passive keystone/mechanic named `absoluteZero` must not be confused with the temporary rank of the same spelling. Rarity classification conflicts (e.g. existing Rare cooldown card) belong to OI-016 and the card migration, not an unsolicited skill rewrite.

### 3.3 Current execution and known boundaries

`SkillManager.cast` currently checks PLAYING and remaining cooldown before constructing a skill effect. Meteor stores a target and effective radius/damage; Thunder stores a root combat event, target set and remaining strikes; Freeze stores separate ordinary-enemy and boss deadlines. Accepted casts update the cooldown deadline, successful activation counter by input source, skill count and feedback. Thunder returns `no-target` before consuming cooldown if no living initial target exists. Meteor and Freeze do not require a living target in this implementation.

`SkillManager.update` resolves Meteor once when its deadline is reached. Thunder walks its scheduled strikes, searches near its previous position after the initial target and avoids repeat IDs. If no eligible target is found, the sequence ends. Thunder shock is conditional on passive stats and survival. Freeze is checked against current simulation time; the movement path in Game.ts consults the freeze condition. This does not establish that all enemy abilities or hazards are frozen.

`clearEffects` removes pending active skill effects and Freeze deadlines. `reset` also zeroes cooldown and cast counters. The manager resizes pending Meteor and Thunder origin positions. These are useful existing owners; extend them only where necessary. No separate general status registry, full Campaign/Endless skill integration or all enemy-specific immunity rules are established by this audit.

## 4. Skill taxonomy and data boundaries

| Category | Examples | Activation authority |
|---|---|---|
| Active skill | Meteor, Thunder, Freeze | Explicit validated player cast |
| Passive effect | Lightning Chain, Gravity Well, Fire Trail, Toxic Cloud | Existing configured trigger while held, dragging or on death |
| Permanent modifier | Damage/radius, parallel swipe, cooldown, conditional mechanics | Starting profile snapshot / approved progression owner |
| In-run modifier | Meteor damage/radius, Thunder targets, Freeze duration | Selected temporary card ranks |
| Synergy reaction | Combustion, Shatter, Overload | Shared combat lineage and approved reaction conditions |
| Enemy/boss ability | Frost cursor slow, web, silence, healing, spawning | Enemy/boss state machine and cast policy |
| Cosmetic effect | Trail art, sparks, falling Meteor animation, web overlay | VFX reads events; does not own damage or status |

Do not conflate active Thunder and passive Lightning Chain, active Meteor and Fire Trail, or Freeze and a frozen-death proc. They can share a visual language, but their triggers, source attribution and lifecycle differ. Do not add a fourth active skill just because a passive effect has an elemental name. No dedicated synergy-card economy is approved.

A proposed data contract for future extensions (adapt to existing types, do not force a new architecture): stable skill/effect ID; activation kind; source owner; eligibility predicate; targeting policy; cooldown and duration in simulation seconds; stat references; effect handler; feedback event; cancellation/cleanup policy. Preserve current `SkillId` and `SkillInput` unions where practical. Runtime values and cosmetic resources must be separable.

## 5. Unified activation and targeting

### 5.1 Cast flow (SKL-R02–04)

1. Input adapter identifies an existing skill ID and input source. Resolve pointer/aim context without activating from accidental UI swipes.
2. Validate current run identity, gameplay state and whether that action is permitted by active restrictions. Do not accept stale recognition callbacks from a previous run.
3. Check availability and cooldown through the authoritative skill manager. Do not use the HUD's display timer as the gate.
4. Resolve target using the skill's policy. Validate coordinates, living targets, targetability and encounter restrictions.
5. Accept exactly one cast, create the pending effect or status, set cooldown and update counters. Rejected requests must not trigger impact damage or successful cast feedback.
6. During simulation update, resolve the effect using actual geometry and shared damage/status operations. Emit cosmetic feedback from accepted effect events.
7. When the effect finishes or the run ends, clear its pending work and ownership. Preserve final statistics for settlement before resetting counters.

Source uses the result kinds `cast`, `cooldown` (with remaining time), `inactive` and `no-target`. Reuse these contracts or add a narrowly justified rejection for a future disruption; do not report silence as a successful cast. A rejected request is not a death, an XP event or a successful skill activation. Keyboard repeat, double-click and simultaneous voice/keyboard requests must obey the same gate.

### 5.2 Aim policy

Mouse/touch coordinates belong to arena space. Convert viewport coordinates once through the existing transform; reject non-finite coordinates; clamp or reject out-of-bounds according to the skill's agreed rule. Avoid targeting UI controls as if they were enemy positions. Preserve current pointer/cluster behavior until a new policy is approved.

Observed `targetPoint` clamps finite coordinates to arena bounds and otherwise returns arena center. Meteor uses the densest spatial bucket only when no pointer argument exists; Thunder initial target is the closest alive enemy to the aim point, with ID tie-break. Later Thunder strikes search a bounded neighborhood and exclude previously struck IDs. Exact behavior for hidden, phasing and flying enemies is OPEN (OI-022); visibility alone must not decide eligibility.

## 6. Active skill specifications

### 6.1 Meteor (`meteor`)

**Role:** Localized, high-impact destruction. Reward grouping enemies and accurate aiming. Gravity + Meteor is an established natural combination: gather enemies, then damage the cluster within the real impact area. Do not invent a hidden bonus multiplier for the combination.

Observed behavior: valid pointer locks impact position; absent pointer chooses densest grid group with center fallback. Cast stores effective damage/radius and schedules impact after configured delay. On expiry the shared Meteor impact handler applies damage and existing passive effects.

Implementation constraints:
- A falling projectile or impact animation cannot trigger a second damage event.
- Enemies moving into or out of the actual impact area before impact must be evaluated consistently with the selected collision policy. Audit `Game.meteorImpact`/`skillImpact` before changes.
- A delayed impact must not run after terminal finalization, even if its visual animation still plays.
- Permanent, temporary and milestone modifiers must agree with the impact radius shown by VFX. Avoid double application of card ranks.
- Existing burn-related passives are not proof of Fire + Toxic Gas cloud ignition. See synergy module.

OPEN: aim fallback refinements for touch/voice, empty-arena cast policy changes, impact overlap semantics, effect coefficients and future milestone changes.

### 6.2 Thunder (`thunder`)

**Role:** Distributed destruction and propagation across nearby enemies. Suitable for scattered threats and chain-oriented builds. Use target caps rather than firing indefinitely until every enemy is destroyed.

Observed behavior: closest living initial target; no target rejects without cooldown. Stores an attack root and distinct strikes set. Subsequent scheduled strikes search near the previous target position. Max targets and damage use effective stats; optional shock/retention exists in passive logic. If the initial target dies before its strike, current logic may choose another nearby valid target. Existing behavior must be regression-tested rather than assumed from visuals.

Implementation constraints:
- A single cast must not repeatedly hit the same instance through its ordinary strike sequence unless a future approved mechanic explicitly permits it.
- Stop when target budget is exhausted or no valid candidate remains; do not consume new enemy IDs solely to satisfy a VFX sequence.
- Preserve damage ownership as Thunder; secondary chain effects receive distinct lineage/source attribution according to COMBAT and STAT_TRACKING.
- Extra bounces and chain distance must be visible and bounded. Distinguish Thunder target cap from explosion chain cap.
- Thunder + Chain Reaction special interaction remains distinct from current native jumps and passive relay behavior.

OPEN: future bounce distance, damage retention/decay, eligibility, extra-bounce caps, Overload triggers and coefficient.

### 6.3 Freeze (`freeze`)

**Role:** Temporary control and opportunity to swipe, group and destroy enemies. Freeze is not a pause button, player invulnerability or a general reset of Infection.

Observed behavior: arena-wide movement control, no base direct damage, deadline on simulation time. Existing Freeze affects new ordinary arrivals while the deadline remains active, because the ordinary freeze query uses the global state. Boss uses a separate deadline, with an existing conditional cap through RunStats. Do not assume every boss is immune or assign a universal boss freeze duration from the conditional cap.

Implementation constraints:
- Do not advance the deadline from wall-clock time while simulation is suspended unless approved clock policy changes.
- Freeze movement according to actual target eligibility; determine separately whether enemy casts, heal timers, spawn and special transitions are affected.
- Do not freeze the entire game clock or automatically stop Infection merely because movement stops.
- Frozen-death Shatter is an effect through approved reaction logic, not base Freeze damage. Avoid duplicate attribution if existing passive Shatter also triggers.
- Restore movement after expiry without resetting unrelated statuses or teleporting enemies. Clear deadlines on retry/end.

OPEN: status refresh/stacking, hidden enemy interaction, boss/Elite immunity or resistance, movement versus cast interruption, revised duration limits, shatter condition and effects.

## 7. Cooldown and modifier semantics

The current source uses a per-skill deadline and duration snapshot assigned at successful cast. Remaining time is `max(0, deadline - game.time)`; progress is `1 - remaining / duration` when cooling down, otherwise 1. `RunStats.cooldown` currently combines permanent haste, Arch Haste, passive haste and the temporary rank multiplier:

```text
observed effectiveCooldown = max(minimumCooldown,
    baseCooldown
    * (1 - permanentHaste)
    * (1 - permanentArchHaste)
    * (1 - passiveSkillHaste)
    * 0.9 ^ arcaneHasteRank)
```

Example from config only: with rank 1 and all other haste zero, Meteor's next cooldown is 13.5 seconds; at high rank it cannot fall below the declared 7-second minimum. This calculation is not a recommendation to retain these numbers in final balance. Current deadlines do not recalculate just because a new modifier is acquired while cooling down. Preserve this behavior unless OI-006 approves a different policy.

Rules for scoped changes:
- Cooldown is distinct from effect duration, startup delay, animation length and voice deduplication.
- Use finite validated stats and positive cooldown floors; no divide-by-zero progress or negative remaining time.
- Compute effective stats through the shared RunStats layer; do not introduce independent multipliers in HUD, audio, voice or renderer.
- Decide which effects snapshot stats at cast and which read current modifiers dynamically. Current Meteor radius/damage and Thunder count/damage are snapshotted, while some passive contributions are evaluated at strike/impact. Do not claim uniform snapshot semantics without auditing them.
- New run initialization currently resets skill deadlines; starting availability changes require explicit design approval.
- Balance test actual effective values, including max permanent + temporary combinations, not just a tooltip example.

## 8. Passive elemental effects and synergy boundaries

### 8.1 Observed passive configuration (not final tuning)

| Effect | Existing declaration | Trigger family |
|---|---|---|
| Lightning Chain (`lightning`) | interval 1.4 s; radius 135; 2 targets per rank; damage 1 in base config | Held field, periodic |
| Toxic Cloud (`toxic`) | 0.18 chance per rank in card description; base radius 34, duration 1.3 s, tick 0.36 s, damage 1 | On death |
| Gravity Well (`gravity`) | interval 3.1 s; radius 115; duration 0.85 s; pull 115 | Held field, periodic |
| Fire Trail (`fire`) | radius 14; duration 0.65 s; tick 0.26 s; base damage 1 | Dragging leaves ember zones |

Inspect actual handlers and modifier caps for effective values, chance clamping, tick counts and damage. Existing passive account mechanics can add other effects with overlapping names. None of the values above are approved replacements for the target balance.

### 8.2 Natural combinations and initial reactions

| Combination | Established direction | Unresolved details |
|---|---|---|
| Gravity + Meteor | Pull enemies together for actual area damage | Pull resistance, timing, impact collision |
| Gravity + Toxic Gas | Keep enemies within a damaging cloud | Cloud tick, refresh and movement policies |
| Additional Swipe + Fire Trail | Additional real swipe geometry can complement fire trails | Which line spawns trails, proc inheritance and budgets |
| Fire + Toxic Gas | Combustion: cloud ignition causing an area explosion | Trigger eligibility, consumption, repeat guard, damage |
| Freeze + Explosion | Shatter: frozen targets release ice destruction | Lethal/impact condition, source ownership, existing passive interaction |
| Thunder + Chain Reaction | Overload: additional electric propagation | Trigger, chance, target budget and damage |

The exact reaction contract belongs to BUILD_SYNERGY (OI-021). Do not create duplicate `combustion`, `shatter` or relay mechanics just because an existing name does not match a new description. Identify existing effects and prerequisites first. Natural combinations can emerge from geometry without a special reaction or announcement.

Toxic Gas is the target Act II card unlock. Current `toxic`/Toxic Cloud is already in the code catalog. Keep this ID until CARD_UNLOCK and migration rules resolve its eligibility and compatibility; do not silently grant a second poison card, revoke existing progression or rename stored IDs.

## 9. Status effect contract

This section specifies required questions and a proposed common representation. It is not an instruction to introduce a new registry if the current status fields and ability owners are sufficient.

### 9.1 Status ownership and timing

A status must identify its target scope (enemy instance, arena, player input or hazard), source/cast owner, start time, expiry, magnitude if applicable, eligibility predicate and removal policy. An authoritative query answers whether it is active. A deadline or timer uses the clock defined by INFECTION; VFX lifetime alone cannot grant or remove a status.

Proposed representation for a status that needs generalized ownership:

```ts
// Illustrative contract; adapt to existing types, not a required class.
type StatusScope = 'enemy' | 'arena' | 'input' | 'hazard';
type StatusInstance = {
  id: string;
  effectId: string;
  scope: StatusScope;
  runId: string;
  ownerId: string;
  targetId?: number;
  startsAt: number;
  endsAt: number;
  magnitude?: number;
};
```

If using a fixed timestamp field like `shockedUntil`, define how refresh and ownership work and test pooled instance reuse. Never use an unchecked wall-clock timeout to apply gameplay effects to an old run. Cosmetic timeouts may exist but must be cancelled or generation-guarded.

### 9.2 Status decision matrix

| Status/condition | Intended role or observation | Required unresolved policy |
|---|---|---|
| Frozen | Existing ordinary/boss movement deadlines | Cast interruption, resistance, refresh, hidden states |
| Shocked | Existing conditional Thunder passive timestamp | Bonus formula, refresh/stack, immunity, attribution |
| Poisoned / toxic zone | Damage over time associated with poison | Target vs zone ownership, tick schedule, overlap/stack |
| Burning / ember zone | Periodic fire damage | Direct vs zone effect, refresh, ignition interaction |
| Pulled / displaced | Gravity control | Ground bounds, boss resistance, displacement while frozen |
| Shield / healing | Enemy or boss protection/recovery | Damage interaction, interruptibility, expiration |
| Burrow / phase / blink | Enemy movement and targetability states, not necessarily statuses | Eligible hits, pressure and re-entry timing |
| Swipe suppressed | Enemy web/disruption affects in-game Swipe | Duration, refresh, allowed skills and release behavior |
| Cursor slowed | Prior enemy concept | Exact input/aim mechanism, intensity and counterplay |
| Silence | Prior enemy concept | Affected skill types, voice vs manual parity, duration |
| Card-stack loss | Prior exceptional enemy idea, not an approved final rule | Whether used at all; scope and restoration; never touch permanent data |

Shielding and healing are not automatically invulnerability. A flying sprite is not automatically untargetable. Do not infer immunity from Elite/Boss tier, asset appearance or animation state. Resolve rules per enemy/ability and apply them consistently in both modes.

### 9.3 Refresh, overlap and cancellation

For each implemented status, choose a documented policy: independent instances, replace, refresh to a new deadline, maximum duration, capped stacks or reject reapplication. These are alternatives, not approved defaults. Establish effect-specific limits and deterministic ordering for simultaneous expiry, damage and recast. A single expired instance must not remove another active source's restriction. Never let a repeated application leave permanent loss of control.

Periodic damage must use simulation timestamps and shared CombatEvents. Do not derive tick frequency from render FPS. If a frame crosses multiple scheduled ticks, apply the agreed simulation catch-up/work policy; do not silently drop legitimate damage or create unlimited catch-up bursts. Count accepted damage and death once. A zone cannot retain a stale reference to a recycled enemy instance.

## 10. Enemy-caused input disruption

Enemy abilities may interfere with cursor gameplay to create a temporary priority threat. This is not authority to interfere with the OS pointer, browser controls, keyboard outside the game or microphone settings. Input feedback must remain clear even if a particular combat action is blocked.

### 10.1 Abyssal Burrower screen web

Established signature: the centipede head invades the actual viewport from an edge or corner above the HUD, faces the viewer and spits a web on the screen/lens. It is not a ground trap or cursor-shaped VFX. Separate head animation, web overlay and gameplay restriction lifetime. The discussed five-second duration is an OPEN candidate under OI-025, not a production constant.

The intended disruption disables Swipe temporarily while the cursor can still move. Availability of Meteor, Thunder, Freeze and voice casting during web is OPEN; implement a common action-permission query rather than making voice bypass a blocked skill button. Whether spawn and Infection continue is governed by the encounter/clock decision, not by the web animation. Do not turn a web attack into a global pause automatically.

If approved, the action restriction must have a bounded duration, clear telegraph, authoritative active/remaining state and cleanup on expiry, encounter cancellation, terminal state and retry. Whether boss death clears it immediately and whether overlapping web refreshes it need encounter-specific policy. On end/retry, remove all old-run restrictions regardless of ownership. The overlay may render above HUD, but cannot trap all input indefinitely or block necessary pause/accessibility/exit controls. Define any special input capture explicitly.

### 10.2 Other enemy concepts

Frost slowing cursor, temporary skill silence and exceptional card-stack disruption were discussed as possible variety for selected enemies, not a requirement to add these to every enemy or implement them now. Avoid excessive simultaneous lockouts. Each adopted ability requires an approved enemy spec, tell/cast/recovery timing, intensity/duration, allowed actions, stacking/counterplay and test coverage. If a temporary-card penalty is ever approved, it must affect only the run and use card-state authority; it cannot remove permanent tree purchases, Gold or saved unlocks.

## 11. Voice Casting — preserve current feature

### 11.1 Supported commands in current source

| Skill | Keyboard | English (`en-US`) | Vietnamese (`vi-VN`) |
|---|---|---|---|
| Meteor | 1 | meteor | thiên thạch |
| Thunder | 2 | thunder | sấm sét |
| Freeze | 3 | freeze | đóng băng |

The owner already uses ordinary voice skill activation. Keep its voluntary nature, manual alternatives and existing voice infrastructure. Do not convert it into an Ultimate or require voice to clear Campaign. No new voice provider, wake word, continuous background recording or custom server processing is authorized.

Observed router normalizes Unicode NFC, lowercase, punctuation and whitespace, then matches an entire normalized alias. Ambiguous aliases are rejected. Existing config: 900 ms deduplication, 80-character maximum transcript, retry delays 400/850/1600 ms and stop timeout 2200 ms. These are source constants, not performance targets. Deduplication uses wall time for recognizer hygiene, not simulation cooldown. The actual provider and browser recognition quality require manual verification.

### 11.2 State and permission lifecycle

Observed manager states: OFF, REQUESTING PERMISSION, LISTENING, RECOGNIZING, RECONNECTING, PERMISSION DENIED, UNSUPPORTED, ERROR, SUSPENDED. Only final recognized results are routed to cast; interim recognition may update UI but must not fire skills. Manager generation tokens and enabled/playable checks prevent old callbacks from routing after disconnect. Retries are bounded. Changing language resets routing state; reset disables mic and clears recognition metrics. Preserve these behaviors.

| Scenario | Required behavior |
|---|---|
| First run / new run | Current mic defaults off; opt in through explicit control |
| Permission denied | Clear outcome, ordinary keyboard/HUD/touch play remains available |
| Unsupported browser | Honest unavailable state, no repeated prompts |
| Interim result | No cast |
| Unknown/ambiguous phrase | No cast or cooldown consumed |
| Duplicate recognition | No extra accepted cast |
| Valid command during cooldown | Same rejection as manual input |
| Pause / Level Up | Suspend recognition; no stale cast during modal |
| Resume | Reconnect only under current enabled/playable policy |
| End / quit / retry | Stop old generation and retry timers; reset or persist only agreed preferences |
| Voice and keyboard race | One accepted cast under shared cooldown gate |

The README states that browser speech recognition may depend on a remote service and internet access; keyboard and HUD controls work without recognition. Do not advertise guaranteed offline voice or absolute microphone privacy from static source review. Verify actual provider behavior, permissions and platform limitations before making claims. Avoid adding transcript persistence or analytics containing microphone content. Aggregate accepted casts by skill and input source is sufficient for current statistics.

## 12. HUD, feedback and accessibility

Existing `SkillHud` renders the stable three skill buttons and labels, shortcut, READY or remaining seconds, progress and microphone control. It reads the manager's remaining/progress, disables buttons when not playing, displays microphone state and command outcome. It also shows short notices and highlight animations. This is reusable infrastructure, not evidence that the final HUD layout has been achieved.

Future HUD requirements:
- Skill availability reflects both cooldown and current action permission, with a distinct temporary blocked state when implemented. READY must not misleadingly imply a silenced skill can cast.
- Cooldown display rounds for readability without changing the actual gate. A cast at a boundary uses simulation state, not the rounded label.
- A skill button click or mic toggle must not generate an arena Swipe behind it; pointer targeting and capture must remain correct on touch and resize.
- Freeze, shock, poison, burn and web cues distinguish gameplay state from decorative art. Keep boss/Elite threats and Infection visible. Reduce flashes/particles without changing the effect.
- Do not add a permanent Ultimate meter or unused Ultimate button as part of this module. No new SFX assets; preserve existing sound event hooks.
- Use labels/icons in addition to color; keep manual controls available even if voice fails. Brief rejection feedback should be informative without flooding the screen.

## 13. Lifecycle and mode integration

Both Campaign and Endless must call the same skill/stat/status owners. Content unlock and boss behavior may change eligibility, not create duplicate skill engines. Act II Toxic Gas unlocking affects the card pool; it does not grant automatic active casting or permanent damage.

| Lifecycle phase | Active effects / deadlines | Input / voice |
|---|---|---|
| Load / menu | No active run effects | No combat cast |
| Start | Initialize run state and stat snapshot | Existing mic off default; manual input enabled when playing |
| Playing | Advance simulation effects and cooldowns | Validate actions and current restrictions |
| Pause / Level Up | Follow authoritative simulation-clock policy; preserve valid state | Reject casts and suspend recognition according to existing policy |
| Resume | Continue only valid current-run effects | Restore allowed actions, not stale input |
| Boss death in Endless | Continue run; encounter-owned hazards follow approved cleanup | Clear only appropriate encounter-owned restrictions |
| Terminal Campaign/Endless result | Stop new gameplay effects and freeze final counters before settlement | No casts; stop old recognition generation |
| Retry / new run | Reset deadlines, statuses, pending effects and temporary ranks | Fresh input/voice state; no previous-run callback |

Do not use a visual boss-death or skill animation as the terminal authority. Pending impacts after victory/defeat must not modify the finalized ledger. End presentation may replay purely cosmetic effects without causing gameplay. Exact pause/resume and boss-death/expiry ordering follows OI-005 and OI-025.

## 14. Statistics and performance integration

Use shared accepted events for cast count per skill/input source, damage source, status applied/expired, reaction activation and rejected-cast reason where needed for debugging. Existing `activations`, `castCounts`, CombatEvents metrics and settlement fields are a starting point. Full per-source damage analysis remains part of STAT_TRACKING; do not sum raw and secondary damage into the same total twice. Avoid using recognition event counts as successful cast counts. Do not store raw voice transcripts in run history by default.

Use the existing spatial grid and bounded proc lineage rather than scanning all enemies for every effect on every render frame. The current passive config has explicit limits (`newProcs=12`, `secondaryDepth=1`, `chainDepth=24`, `chainEvents=128`, `maxZones=48`, `poisonZones=4` among others); these are observed constants and need profiling before changes. Their scope is not interchangeable: a per-root reaction cap is different from an arena zone cap or frame event budget.

Profile dense Meteor impacts, full Thunder sequences, Freeze over large populations, simultaneous Toxic/Fire zones and boss web overlays. Reduce cosmetic emission first. Do not drop accepted hits, silently shorten status duration, skip reward events or alter target eligibility just to reach FPS. Validate timers and ownership on long Endless sessions and repeated retries. No achieved FPS claim without benchmark evidence.

## 15. Source migration and safe implementation order (PROPOSED)

1. Inspect current runtime revision and actual skill, passive, pointer, voice, HUD and test files; reproduce baseline. Check existing AGENTS instructions and working-tree changes.
2. Map each requested requirement to an existing owner. Record whether it is already implemented, partial or missing. Preserve valid skill IDs, card ranks, save data and manual/voice paths.
3. Resolve the particular OPEN item that changes gameplay semantics. A new enemy status does not authorize rewriting all three active skills. A card rename does not authorize changing damage or cooldown.
4. Add narrowly scoped validation and lifecycle fixes. For a generalized status layer, first prove existing ownership cannot meet the task; migrate incrementally with compatibility tests.
5. Implement approved skill/status change using shared CombatEvents, targetability and RunStats. Reuse old effects where semantics match; reconcile overlap rather than creating duplicate procs.
6. Wire HUD and VFX to real state, preserve accessibility and manual controls. Respect deferred Ultimate/SFX boundary.
7. Run unit tests, existing Playwright scenarios, browser input tests and relevant performance cases. Record actual results separately from this specification. Update the baseline only with evidence.

Existing test commands in package.json include `npm test`, `npm run test:e2e`, `npm run build` and `npm run balance:passives`. Check current scripts before running. `tests/unit/skills.test.ts` and `tests/unit/voice.test.ts` are known paths; progression/passive-tree test declarations cover some related mechanics. The full suite was not run for this document.

## 16. Acceptance test matrix

The following are proposed verification scenarios, not executed results. For every case record revision, profile/ranks, mode, seed if relevant, inputs, expected/actual, evidence and pass/fail. Cases touching unresolved semantics require the approved policy before pass/fail is assigned.

| ID | Scenario | Expected condition |
|---|---|---|
| SKL-T01 | Cast each active skill through keyboard and HUD | Same accepted skill, cooldown and effect path |
| SKL-T02 | Repeat cast immediately during cooldown | Rejected; no new effect or successful cast count |
| SKL-T03 | Keyboard/voice requests for same skill in same update window | Only one accepted cast while on cooldown |
| SKL-T04 | Thunder with empty arena | Existing no-target behavior; no cooldown consumed |
| SKL-T05 | Meteor/Freeze with empty arena | Existing behavior preserved until approved change |
| SKL-T06 | Aim near arena boundary and invalid/non-finite aim | Valid clamped/fallback position under existing policy; no crash |
| SKL-T07 | Meteor with pointer and without pointer | Correct pointer impact or cluster/center fallback |
| SKL-T08 | Delayed Meteor overlaps enemies moving through target area | Exactly one real impact; target eligibility and VFX match |
| SKL-T09 | Initial Thunder target dies before strike | Safe valid retarget/termination according to existing logic |
| SKL-T10 | Thunder in dense horde | Bounded number of distinct ordinary strike targets |
| SKL-T11 | Thunder loses nearby eligible targets | Ends sequence without errors or invalid damage |
| SKL-T12 | Freeze active and new normal enemies arrive | Current global movement-freeze behavior verified |
| SKL-T13 | Freeze ordinary and boss with relevant modifiers | Distinct documented deadlines; no accidental universal immunity |
| SKL-T14 | Freeze expiration | Movement resumes without clearing unrelated statuses |
| SKL-T15 | Pause/Level Up during cooldown or pending impact | Simulation effects respect clock and suspension policy |
| SKL-T16 | Select haste card during existing cooldown | Existing deadline snapshot behavior unless approved migration |
| SKL-T17 | Max configured haste/ranks | Finite cooldown, documented minimum respected |
| SKL-T18 | Resize with pending Meteor/Thunder | Correct position transform and impact alignment |
| SKL-T19 | Fire/Toxic overlapping zones | Approved trigger and bounded consumption/reaction; no infinite loop |
| SKL-T20 | Frozen target killed by explosion with passive Shatter present | Approved ownership, no duplicate proc/death reward |
| SKL-T21 | Thunder + chain with secondary procs | Approved bounded lineage and distinct attribution |
| SKL-T22 | Multiple status owners overlap then one expires | Remaining valid restriction not accidentally removed |
| SKL-T23 | Web screen invasion and expiry | Correct viewport layer, in-game Swipe permission and bounded expiry |
| SKL-T24 | Web with manual/voice skill attempt | Both obey the same approved action policy |
| SKL-T25 | Web/boss hazard during retry or terminal result | All previous-run restriction/overlay ownership removed |
| SKL-T26 | Microphone denied or unsupported | Clear UI and fully usable manual controls |
| SKL-T27 | Interim, unknown, duplicate and ambiguous recognition | No unintended cast; correct reason |
| SKL-T28 | English and Vietnamese aliases with punctuation/spacing | Existing normalization and exact-match behavior |
| SKL-T29 | Pause, language switch or retry during recognition callback | Old generation ignored; no stale casts |
| SKL-T30 | Recognition service failure/reconnect exhaustion | Bounded retries and safe fallback; no gameplay freeze |
| SKL-T31 | HUD press while pointer held / touch input | No accidental Swipe beneath control; accurate cooldown |
| SKL-T32 | Terminal transition with pending skill effects | Finalized stats/rewards unchanged by late callbacks |
| SKL-T33 | Campaign and Endless same effect and base conditions | Shared skill/status rules, explicit mode modifiers only |
| SKL-T34 | High population and overlapping effects with reduced VFX | Same accepted gameplay outcomes; profile performance |
| SKL-T35 | Repeated runs and pooled enemies | No leaked deadlines, shock, zones, mic sessions or cast counters |
| SKL-T36 | Damage/cast summary compared to event ledger | Accepted counts and source attribution reconcile |

## 17. Open decisions and out-of-scope boundaries

| Open item | Decision needed before changing behavior |
|---|---|
| OI-006 | Targeting refinements, cooldown policy, status duration/refresh/stack/immunity, input interruption |
| OI-016–018 | Rarity and card catalog migration; Toxic Gas unlock and existing toxic ID |
| OI-020–021 | Milestone evolution and exact elemental reaction semantics/caps |
| OI-022–025 | Enemy/boss eligibility, ability rules and web restrictions/counterplay |
| OI-026, OI-033 | Feedback thresholds, HUD layout, accessibility and modal behavior |
| OI-036–037 | Statistics schema and measured performance budgets |
| OI-039–040 | Ultimate and SFX sourcing remain deferred |

No additional elements, mana, automatic Ultimate trigger, new progression currency, mandatory voice interaction, blanket boss immunity, indefinite cursor lock or general loss of permanent upgrades is authorized. New skill types or a new active bar require owner approval. Unapproved numerical proposals belong in configuration experiments rather than the canonical spec.

## 18. Definition of done for a scoped implementation

- [ ] Relevant established requirement IDs and open decisions recorded; source/asset paths audited at current revision.
- [ ] Existing active skills, temporary rank IDs, permanent progression and voice/manual inputs preserved or migrated by approved policy.
- [ ] Accepted/rejected cast paths and cooldown/targeting share one authority; no accidental duplicate impact or successful cast count.
- [ ] Enemy/status eligibility, duration, refresh and cleanup explicitly defined for the changed feature.
- [ ] Skill geometry and VFX correspond to actual combat; accessibility options affect presentation only.
- [ ] Shared events account for damage, death, rewards and reactions once; terminal snapshot protected.
- [ ] Pause, level-up, resize, retry, boss death and microphone permission/failure cases verified where applicable.
- [ ] Build, targeted tests and independent QA results reported with evidence, including untested areas.
- [ ] Deferred Ultimate and SFX work remains untouched; no unsupported new tuning or content introduced.

Refer to [INDEX](../INDEX.md) for task routing and [QA_STANDARD](../engineering/QA_STANDARD.md) for the evidence format. Document completion does not imply runtime implementation or verification.
