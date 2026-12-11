# ZOOMBURST — Core Combat System

| Metadata | Value |
|---|---|
| Document ID | CMB-001 |
| Version | 0.2.0 |
| Date | 2026-12-11 |
| Status | ESTABLISHED combat identity and constraints; implementation details OPEN |
| Design authority | [GAME_DESIGN](../GAME_DESIGN.md), [DECISIONS](../core/DECISIONS.md) |
| Open decisions | [OPEN_ITEMS](../core/OPEN_ITEMS.md): OI-001–003, OI-015, OI-021–022, OI-026, OI-036–037 |
| Implementation evidence | [IMPLEMENTATION_BASELINE](../core/IMPLEMENTATION_BASELINE.md), IBL-03–05, IBL-06–10 |
| Audited source revision | [c5f2e0f](https://github.com/vuductho96/ZoomBurst/commit/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb) (prior selected source audit) |
| Runtime verification | Not performed for this document |

## 1. Purpose and scope

The weapon in ZOOMBURST is the player's pointer or touch gesture. Combat is direct, continuous and arena-wide: attack the horde itself, not through a controllable character. Killing enemies creates opportunities for cascading destruction, rewards and growth.

This module owns the contract from attack input to hit detection, damage, lethal events, explosion propagation and combo accounting. It does not own the final tuning of HP, the economy, the complete skill catalog, enemy AI, save migration or cosmetic asset selection. A requirement ID is a traceable design or engineering contract, not evidence that the code already satisfies it.

**Design priorities:** immediate input response; real and perceptible power growth; coherent combat accounting; satisfying cascading destruction; readable feedback; bounded runtime work. A new mechanic should improve at least one of these without breaking the others.

### Status conventions

- ESTABLISHED: approved design intent or constraint, as recorded in DECISIONS.md.
- PROPOSED: a recommended technical approach or test contract; adapt to existing architecture and obtain approval when it changes behavior.
- OPEN: the final rule, coefficient, threshold or implementation choice is unresolved.
- OBSERVED: source evidence at the pinned revision, not a runtime test result.
- DEFERRED: Ultimate and acquisition of SFX assets. Ordinary voice-activated skills are not deferred.

## 2. Authority and system boundaries

| System | Ownership | Combat integration |
|---|---|---|
| Combat (this file) | Attack geometry, hit/damage/death, propagation, combo | Authoritative combat outcomes |
| [INFECTION](INFECTION.md) | Pressure, clock, pause, terminal outcome | Receives live population and lifecycle events |
| [SKILLS_AND_STATUS](SKILLS_AND_STATUS.md) | Activation, targets, cooldowns, status | Invokes shared combat path |
| [ENEMY_SYSTEM](../enemies/ENEMY_SYSTEM.md) | Enemy definitions, tier, HP, hitbox and identity | Resolves target stats and death behavior |
| [ENEMY_BEHAVIORS](../enemies/ENEMY_BEHAVIORS.md) | Movement, evasion, phasing, burrow and splitting | Supplies targetability and valid behavior events |
| [PERMANENT_SKILL_TREE](../progression/PERMANENT_SKILL_TREE.md) | Long-term upgrades and modifier definitions | Supplies permanent stat snapshot |
| [ROGUELITE_CARDS](../progression/ROGUELITE_CARDS.md) | In-run rank and eligibility | Supplies temporary modifiers |
| [BUILD_MILESTONES](../progression/BUILD_MILESTONES.md) | In-run evolution | Adds approved attack capabilities |
| [BUILD_SYNERGY](../progression/BUILD_SYNERGY.md) | Elemental reaction eligibility and effects | Requests bounded secondary events |
| [DIFFICULTY](../balance/DIFFICULTY.md) | Enemy challenge and scaling | Supplies encounter difficulty, not adaptive cancellation of power |
| [ECONOMY](../progression/ECONOMY.md) | Reward entitlement, payout and tuning | Consumes once-only kill credits |
| [STAT_TRACKING](../data/STAT_TRACKING.md) | Run/profile statistics, attribution and snapshots | Observes actual accepted combat events |
| [GAME_FEEL](../gamefeel/GAME_FEEL.md) / [VFX_SYSTEM](../gamefeel/VFX_SYSTEM.md) | Feedback and visual quality | Consumes accepted combat events without modifying outcome |
| [PERFORMANCE](../engineering/PERFORMANCE.md) | Profiling and budgets | Bounded work, responsive input, stable cleanup |

Some linked modules are planned rather than delivered as of this document. Their pending status does not authorize inventing their requirements.

## 3. Combat terminology

| Term | Meaning |
|---|---|
| Gesture | A continuous pointer-down/held/touch interaction, ending on release or cancellation |
| Swipe pass | A movement across a target or region; a human/test measurement, not automatically a damage tick |
| Trace segment | A segment between sampled positions in world space |
| Field | The actual effective attack area around a sample/trace, subject to existing hit rules |
| Pulse | An attack timing event that may apply damage while held; may intersect multiple targets |
| Hit | One accepted damage application to a valid target |
| Direct hit | Damage caused by the primary attack rather than a downstream proc |
| Root event | A causal attack context for related effects |
| Secondary event | An effect produced by another event, with explicit lineage and restrictions |
| Lethal hit | Accepted damage causing a live target to reach the death threshold |
| Kill | Once-only live-to-dead transition; independent of the number of hit effects shown |
| Chain | Causally linked propagation from a destruction event, not merely all kills close in time |
| Combo | Consecutive kills according to the active combo timing policy |
| Proc | A conditional effect activation, e.g. secondary explosion or elemental reaction |

A player may hold the pointer and cross a target once while several pulses occur. Conversely a fast trace may cross a target between pulses. Resolve these cases in OI-001; never tune Hard by simply equating three pulses to three physical swipes.

## 4. Approved combat invariants

| ID | Requirement | Decision trace |
|---|---|---|
| CMB-001 | Direct mouse/touch attacks; no hero, joystick or conventional player HP | DD-002–003 |
| CMB-002 | Input and direct feedback are responsive, including dense hordes | DD-001, DD-022, DD-030 |
| CMB-003 | Visible attack geometry agrees with its real combat footprint | DD-004, DD-022 |
| CMB-004 | Campaign and Endless share core damage, status and base-reward rules | DD-004, DD-015 |
| CMB-005 | Every enemy death is processed once, regardless of overlapping sources | DD-004 |
| CMB-006 | Chain reactions propagate meaningfully without unbounded recursion | DD-004, DD-021–022 |
| CMB-007 | Hard ordinary enemies target roughly 2–3 base-strength swipes; replay power remains meaningful | DD-011–012 |
| CMB-008 | Effects and announcements scale with actual destruction, not arbitrary visual events | DD-001, DD-022 |
| CMB-009 | Cosmetic quality settings do not change actual damage, kills or earned rewards | DD-030 |
| CMB-010 | Preserve existing functional systems, stable IDs and save compatibility during changes | DD-028, DD-032–033 |

## 5. Input and gesture handling

### 5.1 Player-facing behavior (ESTABLISHED)

Mouse: hold and drag through the horde. Touch: use a finger to attack through the arena. The player does not navigate a character. Special skill controls coexist with this attack mechanism; microphone permission must not be required to use ordinary combat.

The game responds to accepted input immediately. An ordinary hit provides a perceptible response even when the target survives. A kill and a large chain must feel substantially different. Changing effect quality cannot alter the player's attack capability.

### 5.2 Input pipeline (PROPOSED contract; reuse PointerInput)

1. Normalize mouse/touch/pointer events into the existing input representation.
2. Resolve whether the pointer is active and owned by the arena rather than a UI control.
3. Convert screen coordinates through the current arena/render transform into world coordinates.
4. Feed valid samples/segments to the existing simulation attack path and collect candidates from the broadphase.
5. Apply targetability, collision and hit timing rules before damage.
6. Emit feedback based on actual input and accepted hits; never substitute VFX overlap for collision.

Preserve the existing mouse/touch semantics unless OI-001 is specifically resolved. Do not add a second input listener that duplicates attacks. Use pointer capture and cancellation handling when appropriate for the actual browser implementation; avoid globally blocking normal UI interaction.

### 5.3 Lifecycle and edge cases

| Scenario | Required outcome / boundary |
|---|---|
| Pointer down over valid arena | Attack follows current hold/pulse policy |
| Fast movement between samples | Audit swept/path collision; no missed intended targets caused solely by sampling gaps under the approved geometry |
| Stationary hold | Preserve current pulse behavior; final hold-vs-motion rule OPEN |
| Re-enter same target | Apply explicit existing hit eligibility, not arbitrary extra hits |
| Release, pointercancel, lost capture | Clear active attack and stale samples |
| Pause or Level Up | No accidental attacks through modal; clock behavior owned by Infection/lifecycle |
| Touch on UI or skill button | Consume intended action, not a simultaneous arena attack unless explicitly supported |
| Resize, DPR or viewport changes | Recompute transform; no displaced hit area or phantom long segment |
| Focus loss / background tab | Clear unsafe active input; resume behavior aligned with lifecycle |
| Enemy-induced Swipe lock | Respect status; expire/clear correctly, without affecting OS pointer |
| Retry / new run | No trace from previous arena, input ownership or prior target IDs |

Multi-touch policy, pointer capture details, gesture interpolation limits and per-target hit cadence remain OPEN. Test the existing code before changing any of these.

## 6. Collision and additional swipe lines

### 6.1 Geometry

Keep attack geometry in world units. The visible sprite's alpha mask is not automatically the combat hitbox. Use enemy-defined hit shapes/targetability and the existing spatial query followed by a narrowphase test. Ground and flying entities must use their approved combat projection; a visual altitude offset alone must not make collision misleading.

A swept capsule or equivalent segment-to-target distance is a candidate for fast continuous movement, not a mandate to replace the current collision code. If adopted, segment endpoints, radius and enemy hit extent must use a common coordinate system. For a circular enemy and a capsule trace, the geometric candidate test is distance from enemy center to segment <= combined radii; timing/targetability still determines whether a hit is accepted. For noncircular enemies, use the existing supported collision representation or an explicitly validated replacement.

### 6.2 Power growth

- Increased swipe radius enlarges the actual hit region and visible footprint consistently.
- Additional swipe lines create real attack geometry, not just extra decorative trails.
- Echo, split and lingering trails must have their own approved timing, effect attribution and lifetime.
- Overlapping lines must obey explicit hit rules. Do not accidentally multiply damage because the renderer draws several strokes or candidate queries return the same target twice.
- A secondary line may legitimately apply separate damage if its defined mechanic permits it. Do not globally deduplicate all damage on a target for an entire gesture.

**Observed:** PassiveCombat already implements parallel, echo, split and trail paths. Before creating extra-line mechanics, inspect those paths, their damage factors and proc gates. The target Gold-funded tree and existing Account XP/passive tree are unresolved migration concerns, not authorization to discard working geometry.

### 6.3 Spatial query constraints (PROPOSED)

Reuse current broadphase; query the relevant bounding region, then test actual geometry and eligibility. Avoid full-population scans per trace segment if profiling demonstrates a bottleneck. Resolve duplicated candidate IDs within the appropriate event scope. Test at cell edges and arena boundaries, and when enemies move or are pooled. Never cull a valid gameplay target just because it is off a cosmetic draw list.

## 7. Damage computation and modifier ownership

### 7.1 Shared stat model

All combat sources consume a consistent effective-stat calculation. The permanent snapshot, temporary card ranks, conditional passives, active status and difficulty modifier have distinct ownership. The UI must show the same effective behavior used by combat.

The following is a conceptual dependency model, not a new formula:

```text
Base source definition + permanent snapshot + in-run card ranks
    + approved conditional modifiers + approved status interactions
    -> effective source parameters
    -> eligible collision / target check
    -> accepted hit and actual HP change
    -> optional lethal transition and secondary requests
```

Do not choose additive versus multiplicative stacking from this diagram. Preserve the current RunStats and passive caps until an explicit balance task resolves OI-002. Define rounding at the correct ownership boundary; display rounding must not change combat. Reject invalid/non-finite values rather than letting them corrupt HP, event queues or rewards.

### 7.2 Current source observations (not future defaults)

From `src/config/balance.ts` and the pinned prior audit:

| Parameter | Current declaration |
|---|---:|
| Cursor radius | 24 |
| Cursor damage | 1 |
| Pulse interval | 0.1 s |
| Minimum pulse interval | 0.034 s |
| Blast radius | 35 |
| Blast damage | 1 |
| Chain propagation chance | 0.7 |
| Blast delay | 0.08 s |
| Base critical-blast multiplier | 3 |
| Double detonation delay | 0.16 s |
| Combo timeout | 1.5 s |

Current `RunStats.cursorRadius` combines base radius, Gold-funded modifiers, card rank and passive collision radius. `swipeDamage(conditional)` combines base damage, flat touch/card contribution, hand damage and capped passive swipe contribution. `pulseInterval` has a configured minimum. `blastRadius`, `blastDamage`, `chainChance` and `secondaryChance` derive from existing modifiers and temporary ranks. Probability helpers clamp to [0, 1]. These observations are not instructions to reimplement the getters; consult actual code for the exact equation and every modifier.

The current `RunStats` references several entries in the upgrade array by index. Reordering the card catalog can change gameplay unless consumers are migrated with tests. Preserve stable UpgradeIds, especially power, radius, rapid, blastRadius, blastPower, chain, critical and double.

### 7.3 Critical and conditional damage

Critical hits and critical blasts are distinct concepts. A source may have its own chance and multiplier. Do not apply the existing triple-damage blast multiplier to every damage source by default. Conditional effects may depend on target type, current HP, freeze, combo or other existing mechanics. Audit classification: current generic non-normal enemies and future Elite tier are not guaranteed equivalent.

Resolve whether a delayed event captures damage at creation or reads current stats when it resolves. Use a consistent policy per effect and document it. If a level-up happens between an event's creation and impact, the event must follow that policy rather than acquire both old and new bonuses unintentionally.

## 8. Damage acceptance and death transaction

### 8.1 Contract

Only an eligible, live target may receive an accepted hit. Targetability (evasion, underground, phasing, shield, freeze or immunity) is defined by enemy/status modules, not inferred by a sprite disappearing. Repeated target hits must honor the event's deduplication and cadence rules.

### 8.2 Logical order (PROPOSED integration contract)

```text
Attack request
  -> validate run / source / target / timing
  -> resolve damage and status modifiers
  -> accept hit once within its defined event scope
  -> update HP and emit hit outcome
  -> if lethal and still alive: claim death exactly once
       -> remove from active gameplay eligibility
       -> record kill and source lineage
       -> credit configured run rewards once
       -> request allowed explosions / reactions / children
       -> notify population, boss and mode lifecycle owners
       -> request cosmetic death feedback
```

This is a responsibility ordering, not permission to reorder existing Game.damage without auditing side effects. Boss-end precedence, spawn accounting and actual queue scheduling are coordinated with other modules. A death animation may remain visible after combat eligibility ends. Such a visual remnant must not produce a second kill or reward, or be counted as a live enemy simply because it is still rendered.

### 8.3 Overlapping lethal sources

If a swipe, Meteor and a blast affect the same target near-simultaneously, only the first accepted lethal transition can own the death. Subsequent requests must detect that the target is no longer eligible. Any contribution accounting for earlier nonlethal hits is separate. Do not award full kill credit to every source for a single target. Exact source tie-breaking and effective-damage/overkill metrics are OPEN (OI-002, OI-036).

If an adult skeleton splits, the parent's death is counted once. Child spawn is a separate once-only behavior event, and each child must have a distinct live entity identity with its own eligibility and reward. Reusing a pooled object must not reuse a stale death flag, hit history or identity that collides with the previous occupant.

### 8.4 Boss and terminal cases

Boss damage may interrupt a configured heal or cast only when that boss's behavior allows it. Current Cathedral Overlord healing interruption is not a universal boss rule. Campaign final boss death, Endless encounter death and simultaneous Infection 100% conditions must use the approved lifecycle policy. Combat must not independently award an extra victory bonus or end Endless on a boss kill. Stop accepting new combat after terminal result; handle queued work under the explicit finalization policy, not by awarding post-result kills silently.

## 9. Combat event lineage and bounded propagation

### 9.1 Existing architecture to preserve

The prior audit observed `CombatEvents` in `src/core/CombatEvent.ts` with event ID, shared root ID and remaining proc budget, source ID, attack skill, depth, proc factor and a target set. `hit` can reject an already-recorded target in the same context. `secondary` checks depth and root budget; `chain` carries root lineage. An observer and aggregate metrics already exist. `Game.ts` handles explosion enqueue, application and chain tracking; `PassiveCombat.ts` handles secondary attack mechanics.

These are extension points, not reasons to create an independent combat bus. Some existing source IDs name mechanisms similar to planned reactions (combustion, pandemic, contagion, relay); the exact approved reaction conditions still require inspection.

### 9.2 Conceptual event fields (PROPOSED; map onto existing types)

| Field | Purpose |
|---|---|
| Run identity | Prevent events from a prior run affecting the current one |
| Event/root identity | Distinguish the hit and its causal attack lineage |
| Chain identity / generation | Track propagation without confusing it with combo |
| Source / effect identity | Damage origin and effect-family attribution |
| Target instance identity | Target-specific eligibility and once-only death |
| Timestamp / simulation tick | Stable scheduling and test reproduction |
| Secondary/proc restrictions | Prevent prohibited re-triggering |
| Outcome | Accepted hit, actual damage, lethal ownership, optional secondary request |

Do not force a new schema or change persisted IDs merely to match this table. It states semantic responsibilities. RunStats and ProfileStore remain distinct from live event ownership.

## 10. Explosion and Chain Reaction

### 10.1 Design goal (ESTABLISHED)

A successful attack can initiate a chain that travels through enemy groups. The late-game player should see an expanding cascade rather than identical static hit flashes. More enemies can be an opportunity for greater destruction, not merely a penalty. Direct swipe feedback is immediate even if downstream propagation is scheduled with short delays.

### 10.2 Propagation contract

A qualifying death may produce an explosion. The explosion queries eligible targets within its actual area, applies damage according to its source parameters and records causal links. Further qualifying kills may propagate the chain. The exact initial blast eligibility, propagation chance, radius, generation rules and delays are OPEN; preserve existing values until tuning is authorized.

Chain effects should never be triggered solely because a cosmetic blast sprite finished playing. A visual ring may illustrate radius/timing, but combat events own damage and propagation.

### 10.3 Work limits and recursion

Use existing bounded event processing and proc restrictions. Prior declarations in `passiveBalance.limits` include newProcs 12, secondaryDepth 1, chainDepth 24, chainEvents 128, blastTargets 128, chainTargets 96, maxZones 48 and poisonZones 4. The previous audit observed an 85-event frame budget in balance config. These are **existing source values**, not newly approved production budgets. Inspect how each is enforced and its scope before changing it.

Distinguish three limits:

- A mechanic's legitimate eligibility cap (such as a configured maximum number of targets).
- A simulation work budget controlling how accepted scheduled work is processed across ticks.
- A presentation budget controlling particles, sound and cosmetic detail.

An eligibility cap is a game rule; a work budget must not silently discard already-accepted damage or rewards; a cosmetic budget cannot change combat results. If existing queue behavior drops work, measure and document it before altering the policy. Queue backlog must remain bounded and must not leak into another run. Deterministic ordering for equally scheduled events is a proposed engineering approach; preserve the existing ordering if already valid.

### 10.4 Double detonation and elemental interactions

An additional blast is a distinct permitted event, not a second credit for its source enemy. Existing secondary restrictions must be respected. Special reactions approved in direction (Fire + Toxic Gas, Freeze + Explosion, Thunder + Chain Reaction) belong to BUILD_SYNERGY. They use shared lineage, and must not recursively produce themselves without a defined bound. Natural combinations (Gravity clustering targets for Meteor, for example) can arise from ordinary geometry without inventing a bonus damage formula.

### 10.5 Chain measurement

Track connected chain size according to the selected causal definition. A chain with several explosions does not necessarily mean several kills. Two unrelated kill streams can contribute to one combo without belonging to one chain. Largest-chain display and records must use one authoritative counter. Definition of merges, root membership, chain lifetime and whether reaction-linked kills count are OPEN in OI-003 and OI-036.

## 11. Combo and reward boundary

Combo rewards rapid consecutive destruction; chain describes propagation. Keep them separate in data and UI. Existing `ComboSystem` in `src/core/rules.ts` increments count, tracks highest, expiry and base Gold, and settles a bonus from the reached tier. The prior config has a 1.5 s base timeout and combo bonus cap per run; permanent/passive modifiers may alter behavior. Current tier thresholds and multiplier values are not new design defaults.

Preserve existing combo timeout, reset, protection and settlement behavior until explicitly changed. Finalization must account for any remaining eligible combo according to the authoritative settlement policy. Do not calculate bonus independently in the HUD or Run Summary. A large chain may advance combo, but does not warrant duplicate base Gold. Reward multipliers, combo bonus cap, defeat and abandon policies belong to ECONOMY and SAVE_SYSTEM.

Use actual kill counts to update the side combo display; trigger a centered announcement only for meaningful tiers. Thresholds and presentation frequency are owned by GAME_FEEL. Avoid spamming a notification for each kill in a mass chain.

## 12. Difficulty and earned-power validation

**Established:** Easy/Normal generally favor rapid ordinary kills. From Hard onward ordinary enemies have meaningful HP; the owner's initial target is about 2–3 base-strength swipes on Hard. Higher difficulty also increases density, spawn and Elite pressure. At equivalent encounter conditions, earned upgrades must improve real combat power rather than cause compensating enemy HP scaling.

**Observed gap:** current source uses Normal, Infested, Outbreak, Apocalypse and Extinction; generic normal HP is 1 in the inspected initialization. Do not silently relabel a legacy difficulty as Hard or multiply HP from a mockup. The difficulty module owns the final mapping.

### Proposed measurement protocol

1. Pin source revision and configuration; choose representative ordinary enemy and controlled targetability.
2. Use a base profile without permanent or temporary damage modifiers; disable only unrelated sources through an explicit test fixture, not by changing production difficulty.
3. Record path geometry, speed, dwell time, distance, sampling cadence, valid pulse count and accepted hits for repeated passes.
4. Run the same scenario with a progressed profile and the same encounter conditions. Record time-to-kill, accepted hit count and passes separately.
5. Repeat for mobile-like input and representative frame rates, and include a real horde to evaluate chain effects.

The target 2–3 passes is not a requirement for every possible speed/dwell time. Define and approve the representative measurement in the balance task. No hidden enemy HP increase may cancel the progressed profile's advantage.

## 13. Feedback and rendering integration

| Accepted event | Gameplay feedback direction |
|---|---|
| Active swipe | Clear trace/field consistent with geometry |
| Nonlethal hit | Immediate hit flash/reaction and HP change as appropriate |
| Ordinary kill | Short clear death effect |
| Multi-kill | Grouped escalating feedback |
| Chain | Visible propagation through clusters |
| Elite kill | Distinct emphasis and actual reward |
| Boss kill | Appropriate encounter climax, not ordinary feedback repeated many times |
| Milestone | Visible change corresponding to newly applied mechanic |

Feedback uses existing render and audio hooks where available. SFX sourcing is deferred; do not remove current audio support. Damage numbers may be aggregated or disabled; screen shake and flash may be reduced. Rendering never becomes the authority for damage or death. Boss/Elite recognition and control responsiveness must survive crowded effects. The Abyssal Burrower viewport overlay is a separately defined exception to normal VFX layering and cannot modify the operating system cursor.

## 14. Pause, status changes and teardown

Attack generation and scheduled effects must observe the run lifecycle. Do not progress gameplay using wall-clock callbacks while simulation is paused unless an explicitly approved mechanic requires it. Keep input ownership, skill states, pending attack contexts, zones, chain state, combo and particle lifetimes consistent with their owners.

At retry/new run, clear old traces, delayed events, target sets, proc budgets, active zones, queued chain events and stale feedback callbacks. Reset temporary card effects as specified; preserve legitimate permanent snapshot and saved progress. No delayed old event may damage a newly spawned enemy with a reused instance ID. On viewport resize, update existing world-space geometry/target positions consistently rather than reusing old screen coordinates.

## 15. Source integration checklist

The following paths were identified in the prior baseline. Inspect the actual working revision before editing. No new source audit or runtime execution was done for this document.

| Source | Relevant responsibilities |
|---|---|
| `src/input/PointerInput.ts` | Input sampling and pointer lifecycle |
| `src/core/Game.ts` | Attack routing, HP, death, explosions, offers, lifecycle |
| `src/core/geometry.ts` | Existing geometry and spatial utilities to audit |
| `src/core/CombatEvent.ts` | Event lineage, hit deduplication and metrics |
| `src/core/EventQueue.ts` | Existing event queue to inspect |
| `src/core/PassiveCombat.ts` | Parallel/echo/split/trail, conditional damage and reactions |
| `src/core/rules.ts` | Combo and shared rules |
| `src/core/GameLoop.ts` | Fixed-step loop and frame event budget |
| `src/progression/RunStats.ts` | Derived combat parameters |
| `src/config/balance.ts`, `passiveBalance.ts` | Current values and limits |
| `src/skills/SkillManager.ts` | Skill integration and status |
| `src/spawn/SpawnDirector.ts` | Population/spawn behavior |
| `src/rendering/CanvasRenderer.ts`, `VfxManager.ts`, `CombatLayers.ts` | Rendering/feedback candidates; inspect actual use |
| `src/progression/RunSession.ts`, `src/progression/Profile.ts` | Run settlement and persistence boundary |

At the inspected revision the game already has a 1/60 s fixed step, 0.1 s clamp and requestAnimationFrame scheduling. This is source evidence, not measured input latency or FPS. Reuse the current engine rather than introducing a second physics loop, event queue or save system by default.

## 16. Acceptance criteria and regression matrix

These are proposed QA cases for the approved invariants. They must be adapted to actual test tooling and final open rules. Do not mark them passed until executed.

| Test ID | Scenario | Expected result | Trace |
|---|---|---|---|
| CMB-T01 | Mouse hold/drag and equivalent touch path | Valid attacks, no character movement, feedback corresponds to hits | CMB-001–003 |
| CMB-T02 | Rapid trace across target between samples | Agreed swept/pulse rule honored; compare accepted hit trace | OI-001 |
| CMB-T03 | Stationary hold, exit and re-entry | Existing valid hit cadence reproduced; no frame-based extra damage | OI-001 |
| CMB-T04 | Pointercancel, release, focus loss, resize | No phantom attack or stale segment | CMB-002–003 |
| CMB-T05 | Radius and extra-line upgrade | Actual hit region changes with visuals; overlaps obey mechanic | CMB-003, DD-010 |
| CMB-T06 | Swipe + Meteor + blast overlap on low HP | Exactly one death, one reward credit, consistent attribution | CMB-005 |
| CMB-T07 | Nonlethal hit on Elite | HP decreases, feedback visible, no kill credit | CMB-004–005 |
| CMB-T08 | Dead parent splitter, simultaneous hits | Children spawn once; each has unique identity | CMB-005 |
| CMB-T09 | Pool reuse following death | New instance is eligible; no inherited death/reward flag | CMB-005 |
| CMB-T10 | Cluster with deterministic propagation seed | Chain resolves per config, visible propagation, no extra kill | CMB-006 |
| CMB-T11 | Two independent chains in same combo window | Metrics distinguish causal chains from combo | OI-003 |
| CMB-T12 | Double detonation and secondary reaction loop | Bounded events and no duplicate kill or Gold | CMB-005–006 |
| CMB-T13 | Delayed damage across level-up | Chosen snapshot/live-stat policy applied consistently | OI-002 |
| CMB-T14 | Burrow/phase/evade/shield states | Targetability matches defined state, no accidental immunity | OI-022 |
| CMB-T15 | Same encounter across game modes | Shared base combat outcome, except explicit configured modifiers | CMB-004 |
| CMB-T16 | Hard base vs progressed profile | Measure passes and pulses separately; progression gives real advantage | CMB-007 |
| CMB-T17 | Pause/resume during pending chain | Clock policy respected, no duplicate pending event | OI-005 |
| CMB-T18 | Infection terminal or boss terminal while events pending | One result and settlement, no phantom post-result credit | CMB-005, OI-005 |
| CMB-T19 | Retry with pending echo, zone or explosion | No old attack affects new run | CMB-010 |
| CMB-T20 | High/low VFX quality with identical seed/input | Same gameplay outcome and reward totals | CMB-009 |
| CMB-T21 | Dense horde / large chain stress | Bounded work, input response measured, no silently lost accepted kills | CMB-002, CMB-006 |
| CMB-T22 | Full run with combo and mixed damage | Counts, credited rewards, statistics and result snapshot reconcile | CMB-005, OI-036 |

Existing unit suites include `tests/unit/game.test.ts`, `progression.test.ts`, `passive-tree.test.ts`, `skills.test.ts`, and e2e game/spawn/VFX tests. Inspect tests first, extend them where possible. The prior baseline recorded `npm test`, `npm run test:e2e`, `npm run build`, `npm run balance`, and `npm run balance:passives`. Discover current scripts before execution. Record exact test commands, pass/fail counts, environment and reproduction steps. A test name or successful build alone is not proof of combat correctness.

## 17. Unresolved parameters (do not invent)

| Open item | Required resolution |
|---|---|
| OI-001 | Final swipe sampling, dwell/pulse/re-entry rules, collision shape and multitouch policy |
| OI-002 | Modifier order, critical behavior, rounding, snapshots, immunity and simultaneous damage ordering |
| OI-003 | Chain roots/merges, propagation chance, combo boundaries, detonation and event limits |
| OI-005 | Pause clock and terminal ordering |
| OI-015 | Hard mapping, representative hits-to-kill methodology and difficulty tuning |
| OI-021 | Reaction triggers, coefficients, consumption and proc eligibility |
| OI-022 | State-specific targetability and hitbox rules |
| OI-026 | Feedback tier thresholds and visual budgets |
| OI-036 | Effective/raw damage, attribution and final stats schema |
| OI-037 | Device-specific performance budgets and benchmark targets |

If the task requires one of these decisions, inspect existing behavior, present the conflict and scope a resolution. Do not choose a production value from a prior chat illustration. Preserve functioning rules outside the task and label experimental tuning explicitly. The permanent tree economy migration, card taxonomy migration and full Campaign/Endless conversion are separate tasks.

## 18. Codex implementation handoff

Before editing combat:

1. Read AGENTS, GAME_DESIGN, INDEX, the relevant DD/OI entries and this module. Load only the dependency modules required by the change.
2. Pin current runtime revision and inspect existing combat path, data definitions and tests. Identify whether the desired mechanic already exists (especially extra swipe lines and elemental effects).
3. State the exact requirement IDs, observed gap, affected files, preserved behavior, and unresolved rules. Do not plan a wholesale rewrite as a substitute for understanding the engine.
4. Implement a targeted change using authoritative stat calculation, event lineage and one death/reward path. Separate cosmetic effects from simulation. No unapproved balance constants or changes to save identity.
5. Run focused unit tests and relevant browser tests; record real combat evidence for input, visuals, damage and chain. Run regression and build checks appropriate to scope. Profile when claiming performance improvements.
6. Have independent QA inspect the changed behavior against CMB requirements and affected test cases. Correct findings, report untested scenarios and leave open decisions open.

### Definition of done

The requested combat mechanic works under the specified conditions, uses the existing authoritative architecture or a justified compatible extension, preserves progression and unrelated behaviors, passes the applicable regression tests and produces evidence of actual outcomes. No unsupported claim of performance, balance or completion.

## 19. Revision history

| Version | Change |
|---|---|
| 0.2.0 | First modular combat specification: design invariants, source integration, event/reward safety, QA matrix and unresolved parameters. |
