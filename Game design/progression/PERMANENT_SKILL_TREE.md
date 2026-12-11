# ZOOMBURST — Permanent Skill Tree & Balance Specification

| Metadata | Value |
|---|---|
| Document ID | PST-001 |
| Version | 0.2.0 |
| Date | 2026-12-11 |
| Status | ESTABLISHED progression objective; OBSERVED legacy systems; PROPOSED balance candidate B01; OPEN final tuning and migration |
| Authority | [GAME_DESIGN](../GAME_DESIGN.md), [DECISIONS](../core/DECISIONS.md): DD-009–012, DD-017–021 |
| Open items | [OPEN_ITEMS](../core/OPEN_ITEMS.md): OI-011–016, OI-019–021, OI-035 |
| Source baseline | [IMPLEMENTATION_BASELINE](../core/IMPLEMENTATION_BASELINE.md); [pinned revision c5f2e0f](https://github.com/vuductho96/ZoomBurst/commit/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb) |
| Verification | Selective source inspection, candidate arithmetic and document checks; no runtime balance test executed |

## 1. Purpose

Build a connected, PoE-inspired permanent progression system that gives the player a better starting position in every new run. The long-term objective is to earn Gold and eventually complete the entire tree. The player should feel stronger without the game secretly increasing enemy health to cancel the investment. Temporary roguelite cards and milestones must remain the major source of transformation during an individual run.

The owner explicitly requested additional investment in balance. This document therefore goes beyond listing stat nodes: it defines an auditable first candidate, a cost curve normalized to measured Gold income, additive modifier buckets, effect eligibility, proc rules, comparative test scenarios and criteria for revising the candidate. Candidate B01 is NOT an approved production catalog. It may be implemented in an isolated balance lab if the task authorizes experimentation; it must not overwrite existing saves or live balance merely because it is described here.

### 1.1 Ownership and reading

This module owns permanent node topology, purchase eligibility, ranks, modifier definitions, permanent mechanics and their balance targets. [ECONOMY](ECONOMY.md) owns reward sources and entitlement; [COMBAT](../gameplay/COMBAT.md) owns hit/death resolution; [SKILLS_AND_STATUS](../gameplay/SKILLS_AND_STATUS.md) owns casts and statuses; [INFECTION](../gameplay/INFECTION.md) owns pressure. [ROGUELITE_CARDS](ROGUELITE_CARDS.md), [BUILD_MILESTONES](BUILD_MILESTONES.md), [BUILD_SYNERGY](BUILD_SYNERGY.md) own temporary progression. [DIFFICULTY](../balance/DIFFICULTY.md) owns enemy difficulty. [SAVE_SYSTEM](../data/SAVE_SYSTEM.md) owns transaction durability and migration. Read only relevant dependencies per [AGENTS](../AGENTS.md) and [INDEX](../INDEX.md).

## 2. Requirements and authority

| ID | Requirement | Status |
|---|---|---|
| PST-R01 | Gold buys persistent power; Run XP and cards remain independent | ESTABLISHED |
| PST-R02 | All intended permanent nodes can eventually be acquired; no irreversible mutually exclusive end state | ESTABLISHED |
| PST-R03 | Connected tree with meaningful prerequisites and recognizable branches | ESTABLISHED direction; topology OPEN |
| PST-R04 | Swipe damage, area, extra lines and elemental power affect actual gameplay | ESTABLISHED direction |
| PST-R05 | Permanent power improves equivalent replay conditions; no compensating enemy scaling | ESTABLISHED |
| PST-R06 | Temporary choices retain value at zero, partial and full permanent progression | ESTABLISHED direction; thresholds PROPOSED |
| PST-R07 | One typed modifier pipeline; no hidden double application or uncontrolled multiplicative growth | ESTABLISHED integrity; implementation PROPOSED |
| PST-R08 | Costs, prerequisites, rank caps and quote validation are enforced by authoritative transactions | ESTABLISHED integrity |
| PST-R09 | Preserve existing Gold, ranks, unlocks and passive allocation until approved migration | ESTABLISHED |
| PST-R10 | No uncontrolled recursive procs, duplicate kills, or cosmetic-only additional swipe lines | ESTABLISHED |
| PST-R11 | Present accurate rank, delta, cost, dependencies, completion and available Gold | ESTABLISHED intent; layout PROPOSED |
| PST-R12 | Benchmark node value, completion time, build diversity and late-run performance before finalizing balance | ESTABLISHED intent; gates PROPOSED |
| PST-R13 | Refund/respec, final node catalog and legacy conversion are explicit owner decisions | OPEN |

## 3. Source baseline and conflicts

Source inspection is pinned, not a live guarantee. Re-audit before coding. Do not confuse source repository ZoomBurst with the separate Assset design vault.

| Source | Observed responsibility |
|---|---|
| [config/permanent.ts](https://github.com/vuductho96/ZoomBurst/blob/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb/src/config/permanent.ts) | Gold Mutation Lab: 25 rank-based nodes; Destruction, Chain Reaction, Arcane Mastery, Horde Evolution, Economy & Resistance |
| [UpgradeRegistry.ts](https://github.com/vuductho96/ZoomBurst/blob/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb/src/progression/UpgradeRegistry.ts) | Validates prerequisites/cycles, ceil(base × growth^rank), buy 1/5/max quotes, additive effect aggregation with optional rank step |
| [config/passiveTree.ts](https://github.com/vuductho96/ZoomBurst/blob/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb/src/config/passiveTree.ts) | Separate connected graph: six branches, small/notable/keystone nodes, cross-links, explicit exclusivity for Parallel Swipe vs Phantom Echo |
| [config/passiveBalance.ts](https://github.com/vuductho96/ZoomBurst/blob/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb/src/config/passiveBalance.ts) | 45-point account cap, per-stat caps and mechanic/proc limits |
| [passive/Allocation.ts](https://github.com/vuductho96/ZoomBurst/blob/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb/src/progression/passive/Allocation.ts) | Graph allocation, prerequisites, exclusivity, repair and refund connectivity |
| [passive/Account.ts](https://github.com/vuductho96/ZoomBurst/blob/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb/src/progression/passive/Account.ts) | Account XP and Skill Points earned from settled runs |
| [RunStats.ts](https://github.com/vuductho96/ZoomBurst/blob/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb/src/progression/RunStats.ts) | Combines Mutation Lab ranks, passive snapshot, temporary card ranks and selected difficulty |
| [PassiveCombat.ts](https://github.com/vuductho96/ZoomBurst/blob/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb/src/core/PassiveCombat.ts) | Actual parallel/echo/split/trail/impact and elemental mechanic paths |
| [Profile.ts](https://github.com/vuductho96/ZoomBurst/blob/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb/src/progression/Profile.ts) | Schema v2; stores Gold ranks and separate account/passive allocation; v1 migration |
| [ProfileStore.ts](https://github.com/vuductho96/ZoomBurst/blob/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb/src/persistence/ProfileStore.ts) | Transactional purchase and passive allocation, backup, safe writes |
| [Difficulty.ts](https://github.com/vuductho96/ZoomBurst/blob/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb/src/progression/Difficulty.ts) | Existing difficulty gates tied to H01/H02/H03/H05; Extinction can read selected horde modifiers |
| src/ui/PassiveTreeView.ts, PassiveNodeIcon.ts, ProgressionViews.ts | Existing UI files present in tree; audit actual behavior before visual changes |

### 3.1 Reuse instead of replacement

The runtime already contains considerable work. Reuse graph visualization, stable ID validation, purchase quotes, compiled modifier snapshots, combat event contexts and mechanic implementations when they match the target. Source includes actual Parallel Swipe (35% secondary damage, 25% proc effectiveness, 85% primary), delayed Echo, Split, Lingering Edge, Impact, Combustion, Overcharge, Absolute Zero, Event Horizon and Pandemic. Those values are observed legacy declarations, not new targets. Names shared with target reactions do not prove identical mechanics.

Legacy Gold D01 alone has 20 ranks at cost 100, growth 1.30 and +0.2 flat damage/rank. At rank 20 it contributes +4 flat damage before other multipliers. This is substantial relative to base damage 1. Do not add an entire new damage tree on top of these bonuses without modeling effective power. Likewise the current passive caps and 45-point allocation cannot be assumed safe once every node is obtainable. Existing Expanded Choices can increase card count; do not quietly remove it or silently retain it in a three-card target without resolving the conflict with card design.

### 3.2 Conflict disposition

| Conflict | Required handling |
|---|---|
| Gold upgrades + Account XP/Skill Points vs Gold-funded target | Inventory both systems, preserve data, prototype one effective target modifier layer; owner approves conversion |
| Mutually exclusive keystones vs eventual full completion | Preserve legacy allocation; candidate uses runtime budgets rather than permanent exclusion |
| Horde unlock tied to tree purchases | Preserve earned difficulty access and explicit selection; no hidden increase in encounter strength when buying damage |
| Legacy powerful stat stacking vs candidate | Compare actual starting/run stats using saved fixtures; do not simply add or multiply both full trees |
| Existing refund and allocation controls | Do not remove entitlements or introduce new refund policy without approval |

## 4. Balance philosophy

### 4.1 Meaningful improvement, not forced equality

Early purchases should solve visible friction: a little more direct damage, a wider contact area, more reliable chains. Mid-tree purchases specialize temporarily in preferred play style. Notables and keystones add a different mechanic rather than a tiny increment repeated indefinitely. A completed tree is allowed to trivialize earlier content: that is earned power. It should not trivialize every future Endless pressure level or make all in-run cards irrelevant.

Do not make the six branches identical in numeric DPS. Radius and Gravity improve coverage, chain improves dense-pack clearance, damage improves isolated enemies and boss pressure, utility improves early tempo, and elemental upgrades require the corresponding skill/card. Compare benefit under appropriate conditions, cost per benefit, and opportunity cost. No single branch should dominate all measured scenarios. Avoid artificial difficulty catch-up: enemy stats must depend on chosen mode/map/difficulty/time, not the player's rank.

### 4.2 Candidate B01 power envelope (PROPOSED)

These limits apply to permanent-only modifiers in the isolated candidate, not total endgame damage including cards. They are starting gates to tune, not a cap on fun or a guarantee of performance.

| Stat bucket | Initial candidate envelope | Why |
|---|---:|---|
| Unconditional direct swipe damage | +45% | Avoid multiplying several permanent damage branches independently |
| Conditional swipe damage | +25% total | Rewards elite/execute/first-hit conditions without universal stacking |
| Collision radius | +30% | Circle area grows quadratically: 1.30² = 1.69× before path overlap |
| Blast radius | +22% | 1.22² = 1.4884× geometric area, not guaranteed kills |
| Chain damage | +30% | Strong at density but not equal to unlimited propagation |
| Chain propagation chance | +10 percentage points permanent | Final probability clamped to [0,1] |
| Skill area/radius | +20% permanent | Distinguish area from radius in config/UI |
| Element-specific damage | +35% per relevant element including universal skill damage | One combined additive bucket |
| Cooldown reduction | 15% | Existing configured minimum cooldown still applies |
| Run XP gain | +15% | Earlier cards without runaway XP feedback |
| Infection growth reduction | 10% | Preserve pressure, no permanent immunity |
| Additional swipe geometry | One offset line plus bounded secondary events | New coverage, not duplicate damage on overlap |

The envelope is intentionally moderate; if full permanent progression plus a late build fails to feel powerful, increase actual measured outcomes after comparison rather than introduce uncontrolled stat products. Conversely, full-tree normal enemies being easy is not a defect. Evaluate boss/elite and Endless performance independently.

## 5. Candidate B01 graph — 36 nodes, 120 purchasable ranks

Six radial branches, each with six nodes. This is a practical first balance candidate, not an authorized replacement of the existing larger graph. A richer graph can reuse these effect budgets and split nodes further without silently increasing maximum power. Origin is free and is not counted as a purchasable node. Candidate IDs below are namespaced (`b01.*`) for the lab only; production ID mapping remains OPEN.

### 5.1 Shared topology and rank progression

Every branch uses the following template. A connection is a visual/graph edge; a prerequisite is the actual purchase condition. Define each explicitly. Rank requirements are checked for first and subsequent purchase; full completion must remain reachable. Cross-branch links may be added only if graph validation and price analysis support them; no mandatory cross-link in this candidate.

```text
                   Origin (free)
                        |
                    N1 (5 ranks)
                    /         \
             N2 (5)           N3 (4)
                    \         /
                    N4 (3)   N5 (2)
                       \     /
                        K (1)
```

| Slot | Type | Max ranks | Minimum prerequisite |
|---|---|---:|---|
| N1 | Small | 5 | Origin |
| N2 | Small | 5 | N1 rank 2 |
| N3 | Small/specialization | 4 | N1 rank 2 |
| N4 | Notable | 3 | N2 rank 3 |
| N5 | Notable | 2 | N2 rank 3 AND N3 rank 2 |
| K | Keystone | 1 | N4 rank 2 AND N5 rank 2 |

Total per branch = 20 ranks. Six branches = 120 ranks, 36 purchasable nodes + free origin. Player may complete all branches. No mutually exclusive permanent nodes. Repeated rank effects must list exact per-rank delta; a keystone unlock is applied once, not multiplied by rank.

### 5.2 Swipe damage (prefix `d`)

| Slot / ID | Display name | Proposed effect per rank / unlock | Role |
|---|---|---|---|
| N1 / b01.d1 | Honed Edge | +4% direct swipe damage | Early measurable damage |
| N2 / b01.d2 | Tempered Strike | +3% direct swipe damage | Reliable main line |
| N3 / b01.d3 | Keen Eye | +1.5 pp swipe critical chance | Variance, not guaranteed hit |
| N4 / b01.d4 | Titan Hunter | +6% swipe damage vs Elite/boss, conditional bucket | Durable threats |
| N5 / b01.d5 | Deep Cut | +0.10 absolute critical multiplier (2.0 → 2.2 if base remains 2.0) | Critical scaling |
| K / b01.d6 | Precision Master | +5% direct swipe damage | Strong simple capstone |

Damage branch unconditional maximum = 20% + 15% + 5% = 40%; mechanics entry adds another 5% for a full-tree 45% maximum. Conditional Elite/boss maximum = 18%; critical chance increment = 6 pp. This is not a flat +45 damage. No universal boss debuff or implicit area bonus. Critical must use actual source probability and damage rules, not an invented separate roll for every overlapping line.

### 5.3 Collision radius & area (prefix `a`)

| Slot / ID | Display name | Proposed effect per rank / unlock | Role |
|---|---|---|---|
| N1 / b01.a1 | Wider Guard | +3% collision radius | Comfort |
| N2 / b01.a2 | Broad Sweep | +2% collision radius | Coverage |
| N3 / b01.a3 | Arcane Reach | +3% active skill radius where finite | Meteor/eligible effects |
| N4 / b01.a4 | Shockwave Reach | +4% blast radius | Dense packs |
| N5 / b01.a5 | Field Geometry | +3% eligible skill radius | Area control |
| K / b01.a6 | Titan Reach | +5% collision radius | Real wider swipe |

Collision total 30%; eligible skill radius 18%; blast radius 12% here plus chain branch contribution. Freeze arena-wide radius must not be multiplied by infinity or converted into a finite area. Thunder chain distance has a distinct stat. Every tooltip must specify radius, diameter or area unambiguously. Geometry must match VFX.

### 5.4 Swipe mechanics (prefix `m`)

| Slot / ID | Display name | Proposed effect per rank / unlock | Role |
|---|---|---|---|
| N1 / b01.m1 | Edge Training | +1% direct swipe damage | Immediate benefit, even before mechanics unlock |
| N2 / b01.m2 | Quick Recovery | 2% pulse interval reduction per rank, additive bucket | Responsiveness |
| N3 / b01.m3 | Impact Slash | Rank 1 unlocks splash; ranks 2–4 add +2 percentage points to its damage coefficient | Distinct new effect |
| N4 / b01.m4 | Phantom Echo | Rank 1 unlocks Echo; ranks 2–3 add +3 percentage points to secondary damage coefficient | Delayed sweep |
| N5 / b01.m5 | Lingering Edge | Rank 1 unlocks trail; rank 2 adds +0.08 s duration | Area persistence |
| K / b01.m6 | Parallel Swipe | One additional offset line, real collision | Transform starting gameplay |

Entry nodes must give immediate value. B01 moves 5 percentage points of unconditional damage from the damage capstone to Edge Training to avoid an inactive first purchase. The shared full-tree damage budget remains +45%; compare this low-cost entry path against Honed Edge in playtest.

Detailed initial mechanic envelope: Impact starts at 15% of primary noncritical swipe damage, +6 pp from m3 later ranks, maximum 21%; radius 24 world units, internal cooldown 0.25 s. Echo starts 20%, +6 pp at max; delay 0.25 s, cooldown 0.9 s. Trail tick deals 15% primary damage, duration 0.40 s (+0.08 s at rank 2), tick 0.20 s, cooldown 0.40 s, max three zones. Parallel deals 35% damage at an offset initially 43 world units; primary line remains unchanged in candidate B01. These are isolated test values, not changes to existing production mechanic values. Visual and collision widths use the same stat snapshot.

### 5.5 Elemental mastery (prefix `e`)

| Slot / ID | Display name | Proposed effect per rank / unlock | Role |
|---|---|---|---|
| N1 / b01.e1 | Arcane Study | +2% active skill damage | Accessible across active skills |
| N2 / b01.e2 | Meteor Mastery | +5% Meteor damage | Area burst |
| N3 / b01.e3 | Thunder Mastery | +5% Thunder damage | Distributed targets |
| N4 / b01.e4 | Frost Mastery | +5% Freeze duration | Control, not free damage |
| N5 / b01.e5 | Elemental Control | +5% Fire/Toxic damage; +5% Gravity pull strength | Support and existing passive effects only |
| K / b01.e6 | Arcane Conduit | +1 Thunder target; +5% Freeze duration | Real skill differences |

Meteor +35% total, Thunder +30% total, Freeze duration +20%, Fire/Toxic +10% where unlocked/active. Freeze damage remains zero unless an independently approved reaction deals damage. Fire/Toxic/Gravity modifiers cannot activate a locked or unselected card. Toxic Gas remains an Act II unlock; the tree is not a bypass. Use separate conditional tooltip states. No new element and no Ultimate. Reuse existing element-specific clusters if appropriate, splitting budgets rather than multiplying each cluster to full strength.

### 5.6 Chain reaction (prefix `c`)

| Slot / ID | Display name | Proposed effect per rank / unlock | Role |
|---|---|---|---|
| N1 / b01.c1 | First Link | +3% chain damage | Direct explosion value |
| N2 / b01.c2 | Loose Fuse | +2% blast radius | Additional coverage |
| N3 / b01.c3 | Chain Potential | +2.5 pp propagation chance | Reliable propagation |
| N4 / b01.c4 | Domino | +5% chain damage | Stronger later chains |
| N5 / b01.c5 | Conduit Reach | +5% eligible chain search distance | Reach without free damage |
| K / b01.c6 | Cascade Relay | One extra eligible relay target within configured range, at 25% chain damage | Limited new propagation |

Chain damage total 30%; blast radius +10% here plus +12% from area = +22%; permanent propagation +10 pp. Relay once per root in candidate, no relay-to-relay recursion, no additional reward for already dead target. Distinguish blast damage/radius, chain chance and chain search distance in actual implementation. Existing engine may use blast overlap rather than a separate distance for a specific event; do not claim a node effect unless its target path exists.

### 5.7 Utility & progression (prefix `u`)

| Slot / ID | Display name | Proposed effect per rank / unlock | Role |
|---|---|---|---|
| N1 / b01.u1 | Fast Study | +2% run XP gain | Quicker first cards |
| N2 / b01.u2 | Arcane Practice | 2% active cooldown reduction | More skills |
| N3 / b01.u3 | Steady Nerves | 2.5% positive Infection growth reduction | Pressure management |
| N4 / b01.u4 | Opening Momentum | +1 starting run XP | Small early advantage |
| N5 / b01.u5 | Early Insight | +2.5% run XP gain | Tempo |
| K / b01.u6 | Arcane Rhythm | +5% active cooldown reduction | Skill uptime |

XP gain total +15%, starting XP 3, cooldown reduction 15%, Infection positive growth reduction 10%. No direct Gold multiplier in this initial candidate (avoids an optimal compulsory economy-first route), no account level currency and no extra card slot. Preserve existing Gold/XP-related upgrades until migration decision. Utility nodes must compete with direct combat benefit at equal investment; if they are universally optimal or always ignored, rebalance the economy and opportunity cost.

## 6. Modifier and combat balance contract

### 6.1 One source of truth

Create a validated permanent snapshot at run start, then combine with temporary rank effects through the shared stats owner. UI previews use the same calculator with current/next rank. Avoid independently computing effective damage in a renderer, tooltip, shop and combat loop. Existing `RunStats`, `UpgradeRegistry`, `Modifiers`, and `PassiveCombat` are reuse candidates. Preserve exact historical behavior outside authorized candidate tests.

Candidate conceptual arithmetic (not production formula):

```text
P = clamp(sum(permanentDirectDamage), 0, 0.45)
Q = clamp(sum(eligiblePermanentConditionalDamage), 0, 0.25)
startingSwipe = baseSwipe * (1 + P + Q)
effectiveSwipe = applyTemporarySwipeLayer(startingSwipe, runRanks)
criticalSwipe = effectiveSwipe * approvedCriticalMultiplier, if a valid crit occurs
radius = baseRadius * (1 + permanentRadius) * approvedTemporaryRadiusLayer
chainChance = clamp(baseChance + permanentChance + temporaryChance, 0, 1)
cooldown = max(configuredMinimum, baseCooldown * (1 - permanentReduction) * temporaryFactor)
```

Separate flat, percent, probability-point, seconds, target-count and unlock modifiers. Candidate assumes no legacy flat bonus double-applied; migration must establish an equivalent mapping. Temporary formulas remain owned by card/skill specs. Apply caps once after aggregation; don't cap each individual node then multiply all capped outputs. Positive Infection growth resistance does not alter recovery unless explicitly approved. Never apply a reduction twice by changing both base and final cooldown.

### 6.2 Damage and geometry sanity checks

Illustrative normalized test: enemy HP 2.5, base single valid hit 1, no crit/chain; base needs 3 hits; 1.45 unconditional damage needs 2. An HP 1 ordinary enemy remains one-hit. This does not imply every Hard enemy must have HP 2.5 or that a swipe equals a pulse. A full tree is not guaranteed to one-hit all Hard ordinary enemies; test whether this aligns with desired satisfaction and adjust candidate caps, thresholds or baseline HP by approved design, not automatic profile scaling.

Example: crit chance 6% and multiplier 2.2 has expected damage factor 1 + 0.06 × (2.2 − 1) = 1.072 before considering legacy/temporary crit. For base 1, unconditional permanent +45%, 6% crit => expected 1.5544 before conditional/temporary. This is an arithmetic check, not measured DPS. Compare p50/p95 time-to-kill because probability and overkill change real outcomes.

Radius +30% changes circle area by +69% and a long straight capsule's width approximately +30%; do not call either +69% actual kills. When combined with more lines, crowded overlap reduces marginal coverage. Compare unique targets per pulse and unique kills rather than summed collision area. For cooldown 15 s with −15% permanent, proposed raw 12.75 s; configured floor is applied after temporary reduction. No negative cooldown or infinite activation.

### 6.3 Secondary mechanics and coexistence

Permanent completion must not turn into unrestricted geometric duplication or exponential events. Parallel and Echo may both be owned eventually in B01, but ownership is not permission for every mechanic to trigger every other mechanic. Use explicit event lineage, source ID, target set, root ID and bounded queue. Preserve the current combat event infrastructure where possible.

- Primary direct path and Parallel share a per-pulse hit group. If paths overlap, a target gets at most one eligible hit, using primary damage if primary intersects; deterministic order independent of render order.
- Parallel hit may initiate an allowed secondary effect only at configured reduced proc effectiveness. Echo, Trail, Impact and Relay are secondary events, not fresh primary swipes. No secondary can trigger another secondary of the same type. A secondary kill still receives ordinary legitimate death credit once.
- Echo is delayed and may hit a living target again in a different valid event; it must not copy itself or duplicate its original event ID. Clear scheduled work on terminal run and retry.
- Prototype an explicit priority: primary collision and death first; eligible parallel geometry next; scheduled echo/trail/impact in deterministic order within root budget. Legacy Split and extra lines need mapping before coexistence. Do not silently turn the purchased ability off; expose cooldown or proc conditions honestly.
- Initial candidate retains inspected legacy limits for stress comparison: 12 new secondary procs/root, 6 secondary targets, secondary depth 1, chain depth 24, chain events 128, max zones 48. These are existing source declarations, not a final expanded tree budget. Confirm actual call sites and semantics before tuning; defer valid scheduled damage under work budgets rather than accidentally dropping rewards. A designed mechanic proc cap is different from a renderer particle budget.
- No extra hit through invalid map geometry or HUD. Reuse valid path transforms and collision checks. VFX must not imply more hits than allowed.

### 6.4 Target progression benchmarks (PROPOSED)

Compare by actual effective combat power, not purchased-rank percentage alone. Equal Gold investments into the six branches give different strengths; use direct combat, area, boss and utility scenarios. Use zero permanent, approximately 10%, 30%, 60% and 100% of total candidate Gold cost, each with representative rank allocation. Run equal-time/equal-difficulty comparisons with the same seed. Candidate targets:

| Profile | Intended feel | Initial gate |
|---|---|---|
| New | Easy/Normal horde destruction is immediately fun; Hard ordinary targets 2–3 base-strength swipes | Baseline controlled test |
| Early | First 1–3 affordable purchases visibly help preferred style | Measurable relevant metric improvement, no mandatory economy tax |
| Mid | First new mechanic, clear branch identity and faster replay | At least one meaningful coverage/kill-time/skill metric improves |
| Late | Old challenges clearly easier, diverse temporary builds remain useful | No adaptive HP; permanent investment never reduces intended power silently |
| Complete | Very powerful at old difficulties, late Endless still has escalating challenge | No infinite proc chain, no invulnerability, no irrelevant card pool |

Quantitative provisional branch comparison: at equal budget, report relative gain in each primary metric and weighted scenario score; investigate if one branch wins every test or if its cost-adjusted gain exceeds twice the median across the suite. Do not enforce equal scores in each niche; adjust the underlying effect/cost rather than nerfing all branches. For a comparable full-tree run, test whether the first five temporary cards still improve chosen performance metrics by at least 10% versus the same profile without cards (exploratory gate, not promised outcome). If a utility build improves time-to-first-card but not direct DPS, record that as its intended value.

## 7. Gold cost and pacing — candidate B01

Price is based on measured net committed Gold in a representative completed beginner run, not raw kills or an invented income rate. Let G be the median credited Gold from a documented legitimate beginner scenario (mode, map, difficulty, duration, profile, payout policy). Measure G before choosing production prices. Do not recalculate node price from the individual player's earnings, difficulty, or wallet; once calibrated, store stable Gold amounts in a versioned catalog. G=0 or inadequate data blocks calibration.

| Slot | Ranks | Base price / G | Rank growth | Example total if G = 1,000 |
|---|---:|---:|---:|---:|
| N1 | 5 | 0.12 | 1.18 | 861 |
| N2 | 5 | 0.18 | 1.20 | 1,342 |
| N3 | 4 | 0.30 | 1.22 | 1,658 |
| N4 | 3 | 0.45 | 1.25 | 1,717 |
| N5 | 2 | 0.75 | 1.25 | 1,688 |
| K | 1 | 1.50 | 1.00 | 1,500 |
| Total / branch | 20 | — | — | 8,766 |
| Total / six branches | 120 | — | — | 52,596 |

Formula: `cost(slot, ownedRank) = ceil(G × baseFraction × growth^ownedRank)`, zero-based owned rank. Candidate first purchase example is 120 Gold, next N1 rank 142 Gold at G=1000. A fully maxed branch costs 8.766 reference-run incomes; entire tree costs 52.596. These are exact for the example with per-rank ceiling; they are not 52.6 actual gameplay runs. With changing kill rate, rewards, failed runs and duration, actual completion time differs. At a constant G and 10 minutes per credited run, the arithmetic reference is about 526 minutes (8.77 hours), excluding menus/failed attempts; do not present it as observed completion time. Owner has not approved any completion duration.

### 7.1 Price balance process

1. Measure Gold/min and settlement for new, partially upgraded and full profiles on stable seeds. Include real human play where possible and note automation input limitations.
2. Evaluate time to first purchase and first notable/keystone by path, not just total Gold. Check that an accessible early purchase is meaningful before saving for expensive alternatives. Aim to afford at least one early node after a typical credited run; avoid a compulsory grind before first reward.
3. Simulate purchase policies: cheapest available, rush damage, rush radius, rush mechanics, elemental, chain, utility, balanced and random legal. Compare power curves and number of runs to unlock each mechanic. An early utility/economy node must not snowball into the only rational first choice.
4. Calculate price/per-rank marginal benefit in its intended metric, not text stat size. A keystone's cost must reflect meaningful mechanical change; if the effect is too weak, improve it rather than invent more ranks.
5. Model Gold income as dependent on actual measured player power, selected difficulty and run outcome, not fixed G. Evaluate low/median/high observed income and long Endless payouts; never introduce hidden catch-up enemy scaling.
6. Only after owner approval, freeze production catalog and update decision register. Changing cost affects future purchases only unless an approved migration/refund policy says otherwise. Do not retroactively subtract Gold from saved profiles.

### 7.2 Purchase validation

Use validated stable ID, expected current rank and current catalog version. Compute authoritative fresh quote, unmet prerequisites, affordability and rank cap. Buy 1/5/max may be reused; partial buy UX remains existing behavior until reviewed. Never trust DOM values. In one transaction deduct exact Gold, increment ranks and persist purchase state; return committed receipt. If storage write fails, don't show purchased state or spend twice on retry. Reject negative/nonfinite values, unknown ID, stale quote, rank overflow and conflicting write. UI can preview but not mutate actual stats during a run.

## 8. Data and migration

Suggested isolated catalog types (names illustrative):

```ts
type PermanentNode = {
  id: string; branch: string; tier: 'small' | 'notable' | 'keystone';
  maxRank: number; links: string[]; requires: { id: string; minRank: number }[];
  cost: { baseGold: number; growth: number };
  effects: { id: string; unit: string; perRank?: number; unlockAt?: number; condition?: string }[];
  labelKey: string; layout: { x: number; y: number };
};
```

Store only stable purchased ranks and necessary transaction metadata in profile; derive stats from catalog. Validate unique IDs, valid effect units, positive finite cost, reachable nodes, symmetric graph links when intended, no directed prerequisite cycles, requirements within caps, and eventual full-tree completion. Candidate has no permanent exclusion. Save layer must preserve legacy serialized IDs and data until migration is approved. Never infer a purchased rank from displayed node title.

### 8.1 Migration sequence (PROPOSED, owner approval required)

- Snapshot actual schema v1/v2 and legacy rank/allocation fixtures. Include empty, partial, maxed, high difficulty unlock, malformed save, future-version save and a profile holding either existing exclusive keystone. Back up original files. Use copies for lab tests.
- Generate explicit mapping inventory for each legacy Gold node, each passive mechanic/point/rank, purchased Gold totals if available, Account XP, and selected/unlocked difficulty. Map effects by actual runtime semantic, not name. Preserve historical rank provenance.
- Compare effective stats and mechanics before/after on fixtures. Flag any loss of earned power, unlock or legitimate entitlement. Do not choose arbitrary compensation, conversion ratio, Gold refund or reset. Source may not contain historical per-rank purchase prices; never invent them.
- Keep legacy data readable during transition. Do not stack the full legacy Gold tree, full passive graph and candidate B01 together; use an explicitly selected experiment mode or approved mapping. No production save write from balance lab.
- Resolve current exclusive keystone and skill point cap only after a migration policy and coexistence tests. Preserve existing progression until replacement is approved. If migration fails, retain prior valid save and explain error; do not silently write defaults.
- Maintain all earned difficulty access; new difficulty catalog migration belongs to DIFFICULTY and SAVE_SYSTEM. No automatic increase in enemy stats from mapped nodes.

## 9. UI/UX (functional first; PROPOSED)

Reuse existing passive graph rendering where compatible. Show central origin, six labeled branches, thin connections, small/notable/keystone distinctions, and distinct purchased/available/locked/maxed states. Zoom/pan, reset view, inspect node, clear current-selection glow only, no ornate border overload. Mobile touch selection must not accidentally purchase when panning. Do not spend effort generating new asset packs before functional verification.

Node detail: name, owned/max rank, exact next-rank benefit with units, current and projected relevant aggregate, cost, remaining Gold, dependency ranks, mechanic conditions/cooldown/cap. Distinguish inactive card-dependent bonus from a currently effective one. Show branch and overall completion by purchased ranks (and optionally nodes fully maxed); label which metric is used. For candidate 60/120 ranks = 50% rank completion, not 50% Gold expenditure or power. All Gold and stats from real committed profile.

If a node is unaffordable or locked, show actionable reason and highlight actual prerequisite path, not fake glow. Keyboard/touch focus and back behavior must work. Purchases in menu affect next run; never mutate an active snapshot. Refund/respec remains OPEN; do not expose a button with no implemented contract.

## 10. Balance lab and playtest protocol

### 10.1 Scenario matrix

Run candidate with fixed seeds, identical map dimensions, inputs and time windows. Use base, early, 30%, 60%, max profiles; each branch rush at equal Gold, balanced build and current legacy reference. For each profile compare no temporary upgrades, representative early cards, late focused build and late mixed build. Test all existing difficulty IDs plus proposed Hard mapping when approved. Campaign and Endless need separate outcome and spawn assumptions. At least 10 deterministic seeds per automated scenario is a proposed starting sample, not statistical proof of fairness. Human trials assess feel separately.

| Scenario | Primary metrics | Required comparison |
|---|---|---|
| Single stationary ordinary enemy | Valid passes, hits, overkill, TTK | Hard base 2–3 swipes; progressed profile same HP |
| Fast dispersed targets | Unique hits, kills/sec, missed targets | Radius vs damage vs extra line |
| Dense horde | Unique kills/pulse, chain size, proc count | Chain vs area vs mixed |
| Durable Elite | TTK, damage sources, critical variance | Damage vs elemental vs other branches |
| Boss alone | Effective DPS, skill uptime, cast counts | No double attribution, no endless lockdown |
| Boss plus mixed adds | Infection slope, skill targeting, priority threats | No universal dominant path |
| Early economy | Gold/min, time to first node and first card | Utility vs combat without forced economy route |
| Long Endless | Infection, survival, late build value | Time scaling independent of profile |
| Full tree + late cards | Queue depth, procs, frame-time p95, input | No runaway stacking or lost credit |

Log revision, catalog version, seed, profile/ranks, mode, map, difficulty, elapsed time, temporary cards, input trace, actual credited Gold, effective damage per source, normal/elite/boss kills, cooldown availability, infection, memory and frame times. For deterministic headless tests report simulation timings separately from real browser FPS. Existing `npm run balance:passives`, `npm run balance`, Vitest and Playwright are starting points; inspect scripts before running. Do not imply existing scripts test new candidate without adaptation.

### 10.2 Balance gate and iteration order

- Gate A — Integrity: graph reachability, exactly-once purchase/death, no save loss, no invalid stat/cooldown, no unbounded event chain. Any failure blocks candidate regardless of fun.
- Gate B — Early feel: real benefits from initial affordable nodes; no inert/unusable default route. Verify every default entry node actually produces measurable value at its price.
- Gate C — Earned strength: seeded same-condition encounter must improve with appropriate investment without changing enemy stats. Lower TTK or higher coverage is expected for combat branches; utility shows earlier cards or reduced pressure.
- Gate D — Build value: each branch has useful scenario; investigate one dominant allocation, useless nodes, excessive overlap and permanent caps that make temporary choices inert. Compare variance and median rather than best single run.
- Gate E — Economy: report expected and observed acquisition pacing, full-tree Gold cost and progression by different play styles. Verify payout assumptions. No approved absolute completion duration yet.
- Gate F — Performance: full tree plus dense late build meets agreed device budget or documented fallback; cosmetic reduction cannot change outcomes. See [PERFORMANCE](../engineering/PERFORMANCE.md).
- Gate G — Owner sign-off: approve graph, effects, cost, save mapping and difficulty behavior separately. Update decision register and open-item register; don't mark VERIFIED from a diagram or successful build.

Change one modifier bucket or price cohort at a time. If a branch underperforms, determine whether it lacks effect application, appropriate targets, reasonable price, unlock timing, or clear feedback before increasing numbers. If a branch overperforms, examine repeated application, multiplicative stacking and geometry overlap before reducing legitimate strength. Retain enjoyable destruction rather than forcing every run into a fixed outcome. Record baseline and follow-up results.

## 11. Acceptance cases (not executed)

| ID | Test | Expected result |
|---|---|---|
| PST-T01 | Enumerate candidate nodes | 36 purchasable IDs plus origin; 120 ranks |
| PST-T02 | Duplicate ID, unknown effect, invalid rank | Reject catalog |
| PST-T03 | Missing prerequisite, directed cycle | Reject catalog |
| PST-T04 | Complete all branches | Reach every intended node at legal ranks; no exclusion |
| PST-T05 | Purchase N2 with N1 rank 1 | Reject without spending |
| PST-T06 | Purchase N2 with N1 rank 2, enough Gold | One valid purchase and exact receipt |
| PST-T07 | Purchase keystone before both dependencies | Reject |
| PST-T08 | Insufficient Gold / negative input | No mutation |
| PST-T09 | Buy 1/5/max quote and rank cap | Correct summed costs, no overflow |
| PST-T10 | Double-click or stale quote | No duplicate charge or rank |
| PST-T11 | Concurrent purchase from another tab | Fresh quote/transaction prevents lost update |
| PST-T12 | Storage failure | No fake success; preserve prior valid profile |
| PST-T13 | Reload purchased profile | Same ranks, Gold and unlocks |
| PST-T14 | Start new run | Permanent snapshot applied once |
| PST-T15 | Add/remove temporary cards | Temporary stats change independently; reset next run |
| PST-T16 | Max direct damage | +45% candidate unconditional bucket, no double application |
| PST-T17 | Conditional bonus vs normal/Elite | Only eligible enemy receives modifier |
| PST-T18 | Critical probability / multiplier | Correct units, clamp, seeded expected behavior |
| PST-T19 | Radius growth | Collision and visual width agree |
| PST-T20 | Parallel overlap | At most one eligible hit per shared pulse group |
| PST-T21 | Parallel distinct target | Actual extra hit and legitimate reward |
| PST-T22 | Echo delay and cancel | One scheduled echo; no recursive echo; cleanup |
| PST-T23 | Impact/trail overlap and caps | Bounded events; no duplicate death credit |
| PST-T24 | Full tree secondary interactions | Root budgets obeyed; no indefinite loop |
| PST-T25 | Meteor/Thunder modifiers | Actual skill stats match calculator and UI |
| PST-T26 | Freeze and boss status | Explicit cap/eligibility; no infinite lockdown |
| PST-T27 | Toxic modifier before Act II unlock | No forced card grant or cloud activation |
| PST-T28 | Chain chance cap | Never exceeds 100%; no relay self-recursion |
| PST-T29 | Cooldown max reduction + temporary cards | Configured floor respected |
| PST-T30 | Infection resistance | Only approved positive growth path modified |
| PST-T31 | Hard base vs progressed same seed | Same enemy HP; appropriate reduction in TTK/increase in coverage |
| PST-T32 | Equal Gold allocation per branch | Report scenario-dependent advantages and dominance outliers |
| PST-T33 | Full tree vs full tree + early cards | Temporary choices provide measured value |
| PST-T34 | First purchase and keystone pacing | Report measured Gold/min and acquisition path; no inert node |
| PST-T35 | Price candidate arithmetic G=1000 | 8,766/branch and 52,596 total with per-rank ceiling |
| PST-T36 | Old v1/v2 fixture | No unauthorized reset, loss of Gold/rank or difficulty unlock |
| PST-T37 | Existing exclusive passive fixture | Retained until approved mapping; no accidental power stack |
| PST-T38 | Purchase preview vs actual stats | Same authoritative calculator and units |
| PST-T39 | Pan/zoom and touch selection | No accidental purchase; accurate focus |
| PST-T40 | Full build stress and retry | Bounded resources, no stale effects, correct kill accounting |
| PST-T41 | Balance lab isolation | No production save or config overwritten |
| PST-T42 | Refund request before approval | No unapproved refund/reset or fake UI action |

## 12. Required implementation handoff

Report task scope, requirement IDs, exact source paths and revision, baseline observations, chosen candidate variant, changed configs, save fixtures, executed tests and results, unresolved conflicts, and measured limitations. Include a per-node delta and before/after comparison if tuning changes. Keep source evidence separate from experiment result and production decision. Finalized graph, prices, branch count, stat caps, refund/respec, handling of legacy Skill Points, cooldown/secondary budgets and target completion duration remain OPEN. No implementation of Ultimate, new currencies, unapproved monetization, or automatic enemy scaling.

This file is a design and balance specification, not proof that ZOOMBURST is balanced. The current work creates documentation and checks arithmetic/structure only; runtime validation is a separate task.
