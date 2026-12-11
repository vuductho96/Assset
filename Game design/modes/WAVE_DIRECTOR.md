# ZOOMBURST — Enemy Spawn & Wave Director

| Metadata | Value |
|---|---|
| Document ID | WVD-001 |
| Version | 0.2.0 |
| Date | 2026-12-11 |
| Status | ESTABLISHED constraints; PROPOSED scheduling architecture; OPEN numerical balance and overflow policies |
| Design authority | [GAME_DESIGN](../GAME_DESIGN.md); [DECISIONS](../core/DECISIONS.md): DD-001–004, DD-005–008, DD-011–016, DD-022, DD-030 |
| Open decisions | [OPEN_ITEMS](../core/OPEN_ITEMS.md): OI-004–005, OI-007–010, OI-015, OI-022–025, OI-037 |
| Baseline | [IMPLEMENTATION_BASELINE](../core/IMPLEMENTATION_BASELINE.md) |
| Source revision | [c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb](https://github.com/vuductho96/ZoomBurst/commit/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb) |
| Verification | Selected source and test definitions inspected; specification checks only; no runtime test execution |

## 1. Purpose and player experience

The Wave Director controls the arrival of enemies and the rhythm of the battlefield. Its purpose is to create satisfying opportunities for destruction, maintain understandable pressure, and introduce recognizable threats without neutralizing the player's earned power. It is not a second combat engine, enemy AI system, difficulty calculator, or reward service.

In Campaign, scheduling supports the identity of an Act and its final boss. In Endless Survivor, the schedule continues to deliver escalating pressure and randomized eligible boss encounters without a fixed terminal timer. The same enemy definitions, placement rules and spawn machinery should serve both modes.

A well-developed build should visibly destroy hordes more effectively than an undeveloped one under equivalent conditions. The director may account for space, current occupancy, available reservations and time, but must not secretly increase HP or manufacture extra enemies solely because the player's build became stronger. Difficulty must create meaningful challenge while preserving the satisfaction of progression.

### 1.1 Interpretation

- ESTABLISHED: design intent accepted in the decision register.
- OBSERVED: behavior or declaration read from the pinned source revision, not proof of execution.
- PROPOSED: a recommended implementation or scheduling approach requiring scope approval.
- OPEN: unresolved policy or numerical balance. Preserve working behavior unless an authorized change requires a different rule.
- VERIFIED: reserved for executed tests with evidence. None of the tests in this file has been executed during its preparation.

The named phases, conceptual data contracts, capacity equations and diagnostics below are proposed technical tools. They do not establish a fixed wave schedule, enemy count, spawn rate, boss interval or device requirement.

## 2. Requirements and ownership

| ID | Requirement | Status |
|---|---|---|
| WVD-R01 | Use a shared spawn director for Campaign and Endless rather than copying the simulation | ESTABLISHED direction |
| WVD-R02 | Respect mode, Act, map, unlocked pack and boss eligibility; no locked fallback | ESTABLISHED |
| WVD-R03 | Increase pressure by explicit time and difficulty rules, not adaptive build cancellation | ESTABLISHED; curves OPEN |
| WVD-R04 | Validate spawn footprints and movement accessibility, including portal, formation and map geometry | ESTABLISHED integrity constraint |
| WVD-R05 | Account for live enemies, pending requests, reservations, children and summons without duplicate activation | ESTABLISHED integrity constraint; overflow OPEN |
| WVD-R06 | Preserve visible, distinct Normal, Elite and Boss populations and shared definitions | ESTABLISHED; weights OPEN |
| WVD-R07 | Support readable portal arrival and formations, retaining compatible existing assets and lifecycle | ESTABLISHED direction; timing OPEN |
| WVD-R08 | Allow Act final-boss policy and repeated random Endless boss encounters without legacy one-boss assumptions | ESTABLISHED; intervals OPEN |
| WVD-R09 | Integrate pressure and blocked-spawn telemetry with Infection without introducing a second formula | ESTABLISHED; weighting OPEN |
| WVD-R10 | Keep spawning tied to authorized simulation states; clean up or retain pending work under an explicit lifecycle policy | ESTABLISHED integrity constraint; pause policy OPEN |
| WVD-R11 | Bound computational work without silently removing actual enemies or changing configured difficulty for rendering performance | ESTABLISHED principle; budgets OPEN |
| WVD-R12 | Reuse existing director, geometry, tests and tooling after source inspection; preserve save data and approved assets | ESTABLISHED workflow |
| WVD-R13 | Make scheduling and placement reproducible in test scenarios and expose relevant diagnostics | PROPOSED verification contract |

### 2.1 Responsibility boundaries

| Owner | Responsibility |
|---|---|
| [CAMPAIGN](CAMPAIGN.md) | Act selection, Act final-boss role, first-clear outcome and unlock semantics |
| [ENDLESS](ENDLESS.md) | Continuous survival, unlocked content, random boss policy and time escalation |
| Wave Director | Schedule opportunities, consume spawn credit, coordinate reservations, choose valid locations and activate eligible instances |
| [ENEMY_SYSTEM](../enemies/ENEMY_SYSTEM.md), [ENEMY_PACKS](../enemies/ENEMY_PACKS.md) | Shared enemy identity, tier, stats, behavior and pack eligibility |
| [ENEMY_BEHAVIORS](../enemies/ENEMY_BEHAVIORS.md), [ELITE_SYSTEM](../enemies/ELITE_SYSTEM.md) | Locomotion, targeting, conditional behavior, spawn-on-death and summon intent |
| [BOSS_SYSTEM](../bosses/BOSS_SYSTEM.md) | Encounter identity, boss selection integration, boss behavior and accepted death |
| [DIFFICULTY](../balance/DIFFICULTY.md), [BALANCE_AND_PLAYTEST](../balance/BALANCE_AND_PLAYTEST.md) | Difficulty modifiers, numerical curves, tuning and validation |
| [COMBAT](../gameplay/COMBAT.md), [SKILLS_AND_STATUS](../gameplay/SKILLS_AND_STATUS.md) | Hit eligibility, damage, status, child triggers and death credit |
| [INFECTION](../gameplay/INFECTION.md) | Infection formula, clock, terminal precedence and lifecycle |
| [STAT_TRACKING](../data/STAT_TRACKING.md), [ECONOMY](../progression/ECONOMY.md) | Legitimate event attribution, Gold/XP and result accounting |
| [GAME_FEEL](../gamefeel/GAME_FEEL.md), [VFX_SYSTEM](../gamefeel/VFX_SYSTEM.md), [ART_AND_ASSET_STANDARD](../assets/ART_AND_ASSET_STANDARD.md) | Arrival visual feedback, animation metadata and cosmetic limits |
| [PERFORMANCE](../engineering/PERFORMANCE.md), [QA_STANDARD](../engineering/QA_STANDARD.md) | Profiling, stress cases, regression testing and evidence |

## 3. Existing implementation — pinned source observations

Use these observations to avoid rewriting existing systems. Refresh the source revision and inspect actual local changes before implementation. All numbers in this section are historical source values, not a newly approved balance target.

| Source | Observed responsibility |
|---|---|
| `src/spawn/SpawnDirector.ts` | Portal object pool, placement search, reservations, group formations, spawn credit, weighted skin selection, queue and final-boss request |
| `src/spawn/ArenaMap.ts` | Normalized/world coordinate transforms, region polygons, clearance cache, walkability, preferred spawn candidates |
| `src/spawn/cathedral.json` | Imported map configuration; detailed polygon values not newly audited in this module |
| `src/spawn/portalTiming.json` | Two arrays of 30 values, each value 100, named opening and close; consumer and units not verified in this module |
| `src/core/Game.ts`, `src/core/rules.ts` | Simulation lifecycle, entity spawn, infection rate and spawn curve |
| `src/config/balance.ts`, `src/config/difficulty.ts` | Generic stat types, initial population, cap, difficulty modifiers and legacy encounter settings |
| `src/core/GameLoop.ts` | Fixed-step updates with per-frame event budget; observed in baseline audit |
| `tests/unit/spawn.test.ts` | Seeded geometry checks, reservation and spawn accounting, resize, legacy boss and runner behavior tests |
| `tests/e2e/spawn.spec.ts`, `src/ui/SpawnMapEditor.ts` | Paths known from baseline; contents not newly inspected |

### 3.1 Current scheduling and capacity

| Setting | Observed value |
|---|---|
| Run duration | 300 seconds |
| Initial target | 30 enemies |
| Ordinary population cap | 500 |
| Declared stress cap | 1000; not proof that the director uses this value in normal play |
| Final boss window | Last 10 seconds |
| Base rate knots (seconds → enemies/s) | 0→2; 30→5; 60→10; 120→20; 180→35; 240→50 |
| Rate transition | 4-second interpolation before a knot |
| Portal count maximum | 24 |
| Candidate search attempts | Up to 20 candidates per request |
| Portal timeout | 5 seconds |
| Portal timing constants | open .42, interval .08, arrival .16, hold .08, close .32 seconds |
| Portal spacing | 7 world units |
| Normal placement retry | .016 seconds on placement; .15 on failure |
| Legacy boss retry | .35 seconds |

The current director integrates fractional spawn credit using `spawnRate(game.time) * difficulty.spawnMultiplier`, floors the credit to integer demand and admits only the amount fitting its capacity expression. `pending` is the queued amount plus remaining targets in live portals. It counts attempted and blocked demand, selects a desired skin/group size, and may try a smaller formation when placement fails. Existing ordinary spawn rate is set to zero during the legacy boss window. The returned blocked value is conditional on the live population being at cap; attempted/blocked totals and the return value are not interchangeable.

The legacy boss request is guarded by `bossSpawned` and an existing `boss` portal. This is appropriate for one encounter, not a repeatable Endless scheduler. Source test definitions expect ordinary enemies to be cleared without kill rewards at the old final boss transition. That expectation must be reconciled with a deliberate new encounter policy, not accidentally retained or removed by setting duration to Infinity.

### 3.2 Existing skin profiles

| Skin | Statistical type | Group min–max | Portal radius | Formation label | Special flags |
|---|---|---:|---:|---|---|
| normal | normal | 4–8 | 22 | radial | — |
| imp | normal | 3–5 | 21 | arc | — |
| runner | runner | 3–6 | 19 | sequential | — |
| tank | tank | 1–2 | 30 | cluster | — |
| exploder | exploder | 2–4 | 24 | arc | — |
| saint | normal | 1–2 | 26 | cluster | floating; speed factor .95 |
| queen | normal | 1–1 | 36 | single | floating; boss-zone flag; factor .88 |
| boss | tank | 1–1 | 59 | single | boss-zone flag; factor .8 |

These are current skin profiles, not the approved future enemy roster. `queen` has a boss-zone placement flag but is not the same as the unique `boss` skin. Likewise a `saint` skin mapped to the generic normal type is not evidence that the designed Stained Saint Elite behavior exists. The current `cluster` label falls through the circular offset calculation; do not assume a distinct cluster algorithm is implemented. Verify footprints and art scaling against the actual map. Existing `Game.damage` counts non-normal, non-boss statistical types as elite kills; migrate tier classification explicitly when a shared enemy registry is introduced.

Current normal skin shares are .53 normal, .29 imp, .14 saint and .04 queen within the normal group. Other type weights and unlock times determine a non-normal share plus the configured difficulty elite adjustment. The selection code divides each per-enemy share by average batch size to approximate target composition across differently sized groups. This is an existing mechanism worth retaining or testing; raw batch probability is not the same as per-enemy spawn frequency.

### 3.3 Existing geometry

`ArenaMap` defines walkable, forbidden, obstacle, spawn and boss regions. It constructs a clearance grid and falls back to exact polygon clearance near boundaries. Low obstacles may be ignored by floating actors; forbidden regions and map bounds remain relevant. The current map list includes Cathedral, Ruined Arena and Crimson Bridge. This is not proof of their assignment to Campaign Acts or of complete map assets.

The director checks an enclosing portal/formation radius, each formation target, spatial occupancy and other reserved portals. It rejects a fixed canvas region reserved for a corner HUD badge. Candidate scoring penalizes nearby density, recent positions and locations near the swipe point. These are observed placement rules, not authorization to evade the player's attacks adaptively. The HUD exclusion coordinates are legacy layout assumptions; replace them only with audited viewport-aware exclusions if required.

### 3.4 Existing tests and observed lifecycle gaps

The inspected unit test file contains a 12,000-candidate seeded footprint test across three viewport shapes, an activation/accounting test, an integrated budget and obstacle test, a resize reservation test, a legacy unique final-boss test, a timeout defeat test and runner evasion test. They were read, not run. The current pause test explicitly expects pending portals to be cleared. A proposed future freeze-and-resume policy would be a behavior change; do not claim it is already implemented.

## 4. Scheduling model — proposed, not a fixed timeline

A schedule is data associated with a mode and selected map/Act, evaluated against authorized simulation time. It should express the type of encounter and intended pressure, not directly insert unvalidated enemies or mutate combat state. A phase is a scheduling intention; it need not be a blocking state machine. Ordinary waves, an Elite and a boss may overlap when their explicit encounter policy permits it.

| Candidate phase | Design purpose | Candidate scheduling characteristics |
|---|---|---|
| Warm-up | Learn input, gain initial XP and see chains | Simple eligible enemies, readable arrival, build opportunity |
| Horde | Deliver satisfying mass destruction | Larger eligible groups and consistent density |
| Swarm | Create fast bursts of pressure | Higher arrival tempo; speed/formation from approved enemy definitions |
| Mixed | Vary threat and target priority | Multiple eligible types within the map pack; cross-pack mixing OPEN |
| Elite encounter | Introduce a recognizable priority target | Rare explicit Elite opportunity, visible telegraph, surrounding normal pressure |
| Boss encounter | Deliver a signature climax | Campaign-designated or randomly eligible Endless boss, explicit horde policy |
| Recovery | Create breathing room after peaks | Temporary scheduling adjustment, not an automatic Infection reset or free clear |

These phase names are descriptive. There is no requirement to show phase labels to the player, implement seven sequential phases, or use a fixed schedule such as a boss every five minutes. A recovery window is not guaranteed after every boss. Endless escalation can combine phases and repeat; Campaign must retain its Act identity and final boss role. Actual start times, durations, rates, formation distributions and pressure curve remain OI-007–010/OI-015.

### 4.1 Mode policy

Campaign: read the selected Act's eligible pack and designated boss; use its authorized encounter schedule. Once the final encounter is completed legitimately, lifecycle owns victory. Do not continue spawning after terminal acceptance.

Endless: read eligible pack content and the unlocked boss pool; schedule repeated boss opportunities using random eligible selection, not Act order. No fixed 300-second ending. A boss death is an encounter completion, not a run completion or Campaign unlock. Weights, repeats, simultaneous bosses, map restrictions and empty-pool handling remain OPEN. A failed placement is not permission to select a locked boss or invent a substitute.

### 4.2 Difficulty and time modifiers

The schedule may combine a base rate, explicit difficulty rate modifier, elapsed-time escalation and encounter modifier. The formula and units must be declared in a single tuning owner. Density, per-enemy HP, group composition, Elite frequency and reward rate are distinct controls. Do not multiply the same difficulty bonus both in the director and the enemy registry. Snapshot selected difficulty and permanent modifiers through the existing run-stat mechanism; retain existing behavior until a scoped migration resolves conflicts.

Do not use player DPS, current card ranks, permanent damage, kill rate or wallet balance to secretly increase HP or spawn pressure. Spatial occupancy may determine whether a legitimate request can fit. Capacity-induced queuing is not a new difficulty multiplier. If a proposed adaptive pacing rule changes pressure based on player performance, it requires an explicit owner decision rather than being treated as approved.

## 5. Proposed data and runtime contracts

These are conceptual TypeScript-style interfaces, not mandatory file names or a request to add a new parallel engine. Map them to existing owners after inspection.

```ts
interface SpawnSchedule {
  id: string;
  mode: 'campaign' | 'endless';
  packPolicyId: string;
  rateCurveId: string;
  encounterPolicyId: string;
  capacityPolicyId: string;
}
interface SpawnIntent {
  requestId: string;
  runId: string;
  enemyDefinitionId: string;
  count: number;
  reason: 'scheduled' | 'elite' | 'boss' | 'split' | 'summon';
  formationId?: string;
  encounterId?: string;
  parentInstanceId?: number;
  createdAtSimTime: number;
}
interface SpawnReservation {
  reservationId: string;
  requestId: string;
  mapRevision: number;
  portalAnchor: { x: number; y: number };
  targets: Array<{ x: number; y: number; activated: boolean }>;
  state: 'reserved' | 'opening' | 'summoning' | 'closing' | 'completed' | 'cancelled';
}
```

Use stable content IDs rather than names or sprite paths. A selected skin may reference a definition, but should not determine whether that creature is Elite or boss unless a validated registry says so. Validate finite numbers, nonnegative integer counts, eligible content, known formation, valid mode/map, and owner/run identity. Snapshot or resolve configuration consistently with the rest of the run. Avoid duplicating static enemy stats or reward data in spawn requests.

## 6. Spawn credit, backlog and capacity accounting

### 6.1 Ordinary scheduling

Reuse the existing fractional-credit approach where appropriate: accrue scheduled demand over simulation time; convert whole units into eligible requests; maintain the remainder; admit within available capacity. This avoids frame-rate-dependent integer rounding. A catch-up policy for long frames or interrupted runs must be explicit. Do not accumulate wall-clock demand while a simulation is paused. Fixed timestep and event budget behavior belong to PERFORMANCE/INFECTION.

Distinguish at least these concepts: attempted demand; admitted pending; reserved but not yet active; activated live; blocked at admission; rejected placement; cancelled requests. A blocked request is not a dead enemy or an earned reward. A portal can represent multiple future entities; counting the portal as one enemy loses capacity information. A live enemy that dies releases capacity through the authoritative death/removal path, not through its animation completion.

### 6.2 Reservation invariant

For a proposed shared ordinary-enemy capacity C, define L as live entities counted by that capacity, Q as admitted but unreserved queued slots, and R as unactivated reserved slots. At stable transaction boundaries, require `L + Q + R <= C`, subject to explicitly documented separate boss/child reserves. This is an accounting model, not a new cap. Queued requests moved into reservations decrement Q and increment R in the same operation. Activation consumes one R and adds one L. Cancellation returns to Q or releases the slot according to a documented policy. Never count the same pending slot twice.

A boss reserve or a distinct cap may be appropriate, but the owner has not chosen one. The observed ordinary admission expression and boss request path are not proof that every direct spawn or future summon shares a single cap. Audit all entry points, including initial population, debug spawn, children and boss summons. Enforce the chosen cap at admission and activation; record blocked reasons. Do not silently remove a living normal enemy to make room for a boss. Legacy final-window clearing is an observed behavior requiring an explicit migration decision.

### 6.3 Backpressure and retry

A capacity rejection, invalid position, conflicting reservation and unsupported content are different failures. Retrying invalid content indefinitely is not acceptable; surface a diagnostic and resolve the configuration. Transient placement failure may retry or reduce formation size while retaining the same eligible enemy definition. Backlog must be bounded, with an explicit stale request and timeout policy. Do not convert all deferred requests into a single massive spawn immediately after a pause or cleared crowd unless an approved schedule intentionally does so.

If some targets have activated and others fail, handle only the remaining unactivated targets. Requeue/cancel exactly those slots, not the entire batch. Distinguish technical rejected-placement counts from capacity blocked demand consumed by Infection. Whether an expired request is retained, discarded or counted as pressure is OPEN; preserve existing behavior until resolved and add focused tests.

### 6.4 Children and boss summons

A legitimate splitter death or summon ability emits a spawn intent referencing its source instance and encounter. Use the same admission, validation and activation path, or an explicitly equivalent direct-emergence path for effects that should not show portals. Avoid replaying the parent death or summon animation to produce another request. Child identity and reward belong to the shared enemy definition; do not copy the parent's HP or credit by default.

If a child spawn does not fit, policy options include reserved capacity, partial spawn, deferred spawn or a bounded cancellation. None is approved globally. Decide per behavior where necessary, including whether the gameplay promise of splitting requires reserved slots. A boss's summons may have special priority if approved; they do not bypass geometry and capacity silently. On encounter completion, boss-owned pending summons/hazards require an explicit cancellation or retention rule. Already-live summons must not vanish solely because of a rendering budget.

## 7. Portal lifecycle and placement

The existing portal states are REQUESTED, VALIDATING, RESERVED, OPENING, SUMMONING, CLOSING and COMPLETED. Reuse their semantics where possible. A cancelled request may use an explicit CANCELLED state or an equivalent result; current source does not declare that state. The suggested transition contract is:

```text
Intent → Admission → Candidate search → Validation → Reservation
        → Opening → Summoning (activate each slot once) → Closing → Completed
        ↘ Rejected/Deferred                     ↘ Cancel or retry remaining slots
```

A portal is presentation and a reservation owner, not a targetable enemy unless a future mechanic explicitly says so. Opening and closing do not grant Gold/XP. Register an entity in the live registry and spatial index once at its authorized activation point; an animation callback cannot create a second entity. Revalidate placement at activation because nearby enemies may have moved into the area. A cosmetic skip or reduced-quality animation may not change the approved spawn timing or grant rewards.

### 7.1 Geometry validation order

1. Confirm request, eligible enemy and selected map configuration; reject non-finite coordinates and invalid group sizes.
2. Resolve actual gameplay footprint and appropriate ground/air policy, not just the transparent texture's bounding rectangle.
3. Derive formation offsets and an enclosing portal/reservation footprint; test viewport/world bounds and map clearance.
4. Validate portal and each activation target against allowed spawn and walkable regions, forbidden areas, obstacles, dedicated boss regions and HUD exclusion where applicable.
5. Check live occupancy and pending reservations through the existing spatial grid/broadphase. Validate separation between all formation members using their actual footprints when a new formation is introduced.
6. Reserve accepted slots atomically and store sufficient map revision/anchor information for revalidation after resize.
7. Immediately before activation, repeat relevant geometry/occupancy checks and consume the reservation exactly once.

Do not spawn outside the interactive arena, behind an unreachable decorative barrier, or under a permanent UI panel that prevents attacking. Map clearance alone does not prove full path reachability for a complex new map; validate movement paths or reachable components where needed. Ground and flying rules must not be identical by accident: low obstacle traversal may differ, but all entities need fair visibility and a documented targetability rule. Burrowers and phasing enemies use behavior-specific entry/exit rules; invisible spawn immunity is not an implied feature.

### 7.2 Formations and candidate choice

Reuse radial, arc, sequential and single formations as appropriate; cluster behavior must be inspected before treating it as a distinct algorithm. New formations may be introduced as data/config candidates, not as required patterns. Validate full formation clearance, not only center. A narrow bridge may require a smaller group than an open cathedral; use valid formations or bounded partial placement rather than pushing enemies through obstacles.

Candidate search should be bounded and spread arrivals across valid regions, avoiding obvious repeat stacking and unsafe overlap. Existing swipe-distance score is an observed heuristic. Do not strengthen it into an anti-player avoidance system, adapt placement to current damage, or guarantee spawns outside all attack ranges. Preserve satisfying opportunities to destroy a horde. Weighted composition must be tested at the individual enemy level because group sizes affect actual mix. Random selection should support deterministic injected RNG for QA and must not depend on render quality.

### 7.3 Resize and map transitions

Use map-normalized anchors and authoritative world/viewport transforms. Existing `restoreAnchors` rebuilds portal targets for valid reservations and requeues remaining non-boss targets when invalid. Audit its behavior for partially activated groups and boss cancellation; do not reactivate already emitted slots. Revalidate active enemies, reservations and cursor mapping after a viewport change. A portal from a previous map/run cannot activate in a new arena. Map editor/debug state must not accidentally modify a legitimate run or its record eligibility.

## 8. Elite and boss scheduling

Elite eligibility comes from explicit tier metadata and encounter/composition policies, not generic non-normal skins. Elites are rare, identifiable and more challenging and rewarding than ordinary enemies. Their exact frequency, simultaneous count and spawn weights are OPEN. Do not independently apply a probability bonus in both the difficulty calculator and director. In a large horde, use essential telegraphs and preserve Elite visibility; no requirement to give every Elite a unique portal.

Distinguish a boss opportunity, selected eligible boss, pending encounter, entrance, activated instance, death and completed encounter. The legacy `bossSpawned` and `bossDefeated` booleans cannot identify repeated Endless encounters by themselves. A proposed encounter ID and lifecycle record should bind retries to the same intended encounter, preserve exactly-once completion, and allow a subsequent eligible encounter. Do not consume a completed encounter record on a failed portal or announce a boss slain merely because its portal closes.

Campaign schedule refers to its final boss definition. Endless uses the random policy in ENDLESS/BOSS_SYSTEM. Placement failure may defer the encounter; whether another eligible boss can be drawn is OPEN. If there is no eligible boss, do not create a legacy Cathedral Overlord fallback. Define a no-op/defer policy with the mode owner. No forced Act rotation. Ordinary spawn during boss entrance, live boss or recovery, simultaneous boss limit and capacity reservation are separate OPEN policies. Infection does not automatically reset.

## 9. Infection, reward and simulation integration

The director supplies actual live population and clearly defined blocked-demand metrics. INFECTION owns the pressure formula and decides whether pending, hidden, boss or blocked entities contribute. The current source uses population ratio and a blocked-rate term; the current return value from `tick` is conditional on the live population reaching cap. Preserve semantics until reviewed. Do not count one pending portal as multiple pressure sources and then count its activated enemies again without explicit rule.

Activation events can feed bestiary encounter discovery, diagnostics and presentation, subject to legitimate-run policy. Only accepted combat deaths produce kill credit, XP, Gold or chain propagation. Cancellation, map unload, timeout, eviction, debug clearing and portal closing are not combat kills. Stats must distinguish normal, Elite and boss tiers through the registry. Pending requests must not increase kills or awarded rewards. Terminal settlement uses authoritative finalized stats and no spawn may change them afterward.

The director advances with the authorized simulation clock. Pause and Level Up must not create active enemies in an inactive gameplay state. The pinned source's pause tests expect pending portals to clear; future retain/freeze or cancellation/refund semantics must be decided explicitly (OI-005/OI-010). Stop scheduling at accepted terminal outcome; invalidate pending callbacks by run identity or equivalent mechanism; clear reservations, queues, portal objects, encounter handles and timers before retry. Do not let an asynchronous animation callback start an enemy after the result is finalized.

## 10. Performance and diagnostics

Profile current geometry and placement before changing algorithms. The director already has a spatial grid, cached clearance, candidate limit and portal pool. Retain these where correct; avoid repeated full-arena scans or all-pairs reservation checks at high counts without measurement. Bound placement attempts per request and per simulation budget; defer additional work consistently rather than spinning when no valid space exists. Rendering can simplify portal particles, shadows and ornamental animation, but must not delete live enemies, skip real activation, or change difficulty, damage or rewards.

Proposed diagnostics (development only where appropriate): simulation time, requested rate, attempted/admitted/blocked/cancelled counts, queue depth, reserved targets, live count by tier/pack, active portal count, placement attempts and rejection reasons, age of oldest pending request, encounter state/ID, activation latency, spawn CPU time and frame time. Define reset boundaries and whether each counter is cumulative or instantaneous. Use bounded logs and samples; do not collect unlimited per-enemy records in a long Endless run. Debug actions affecting gameplay must retain existing non-legitimate-run safeguards.

Benchmark representative open/narrow maps, high density, multiple formations, long-running waves, child bursts, Elite and boss coexistence, resize, pause/retry and no-valid-position scenarios. Compare seeded inputs and equivalent game configuration before/after. Include p95 frame time, placement cost, queue age, memory trend and actual enemy output. No fixed 2,000 enemy guarantee or achieved FPS is established by this document. See PERFORMANCE for proposed device targets.

## 11. Implementation sequence — suggested migration

1. Refresh the current runtime revision and inspect director, map, game lifecycle, difficulty, registry definitions and existing tests. Record local changes; do not overwrite user work.
2. Add/identify a shared eligibility contract and mode-specific schedule input. Preserve current legacy configuration through a compatibility path until mode integration is authorized.
3. Separate skin/definition/tier and formation/portal data. Retain stable identifiers; do not fabricate enemy or asset mappings.
4. Extract final-boss scheduling from legacy duration assumptions into explicit encounter policy. Integrate with Campaign and Endless lifecycle owners and repeatable encounter IDs.
5. Reconcile all spawn paths, pending/reservation accounting and child/summon cap policy. Keep blocked-pressure semantics unchanged unless intentionally migrated.
6. Add targeted tests for eligibility, geometry, cap, resize, cancellation, boss retries and repeated encounters. Update legacy tests only when an approved rule changes; keep them for regression context.
7. Measure real spawn and gameplay performance, then tune configured rates and encounter cadence through BALANCE_AND_PLAYTEST. Report gaps and unresolved decisions rather than inventing final settings.

## 12. Acceptance test matrix

The following are required verification scenarios for the relevant authorized implementation, not executed results. Expected outcomes involving OPEN policies must be finalized before the test can pass. Existing test cases are reusable evidence of intended coverage, not a guarantee of current success.

| Test ID | Scenario | Expected result | Requirement |
|---|---|---|---|
| WVD-T01 | Select Campaign Act with validated pack | Only eligible Act enemies requested | R01–02 |
| WVD-T02 | Select Endless with locked content | No locked pack or boss through fallback | R02 |
| WVD-T03 | Same seed/configuration/input with different permanent damage | Scheduled rate/eligibility not secretly increased; occupancy effects allowed | R03 |
| WVD-T04 | Advance authorized simulation time in different render frame chunks | Equivalent scheduled demand within defined fixed-step policy | R03, R10, R13 |
| WVD-T05 | Warm-up and later horde schedule fixture | Actual configured phase opportunities occur; no hardcoded example timing | R03 |
| WVD-T06 | Multiple batch sizes with fixed composition weights | Measured per-enemy mix matches configured intent within statistical tolerance | R06, R13 |
| WVD-T07 | Normal, Elite and boss skin/type combinations | Tier derived from registry, not generic skin flag | R06 |
| WVD-T08 | Portal center valid but formation crosses obstacle | Request rejected or smaller valid group chosen | R04 |
| WVD-T09 | Formation members overlap or exceed bounds | No invalid activation | R04 |
| WVD-T10 | Ground vs floating low obstacle | Correct documented movement/placement rule per type | R04 |
| WVD-T11 | Forbidden zone or excluded HUD area | No invalid portal/target | R04 |
| WVD-T12 | Narrow map and large group | Bounded valid fallback; no forced invalid spawn | R04, R11 |
| WVD-T13 | Two portals compete for same space | Reservations prevent invalid overlapping placements | R04–05 |
| WVD-T14 | Request accepted with pending targets | Capacity includes all unactivated targets once | R05 |
| WVD-T15 | Queue moved into reservation then live | Q/R/L conservation under chosen cap | R05 |
| WVD-T16 | Live enemy moves into reserved target before activation | Revalidate and handle only remaining failed slot | R04–05 |
| WVD-T17 | Partial activation then timeout | No duplicated activated slots; remaining slots follow policy | R05, R07 |
| WVD-T18 | Placement failure with no valid candidate | Bounded retry/backlog; visible diagnostic; no infinite loop | R11, R13 |
| WVD-T19 | Ordinary cap reached | Admission blocked according to capacity policy; no silent deletion | R05, R09 |
| WVD-T20 | Parent dies twice via concurrent sources | Child request emitted once; no duplicate reward | R05 |
| WVD-T21 | Child burst at cap | Explicit approved overflow policy, valid geometry and accounting | R05 |
| WVD-T22 | Boss summon burst and encounter completion | Pending/live ownership handled according to chosen policy | R05, R08 |
| WVD-T23 | Portal opening and closing without activation | No Gold/XP or kill credit | R07, R09 |
| WVD-T24 | Resize valid portal after partial activation | Anchor revalidated; already activated slots not replayed | R04–05 |
| WVD-T25 | Resize invalid reservation | Cancel/requeue remaining slots exactly once | R04–05 |
| WVD-T26 | Campaign designated final boss | Correct definition/role, no legacy fixed-boss fallback | R02, R08 |
| WVD-T27 | Endless multiple boss encounters with unlocked pool | Random eligible selection; no forced order; encounter repeats supported per policy | R02, R08 |
| WVD-T28 | Endless empty eligible boss pool | Approved no-op/defer behavior, no locked fallback | R02, R08 |
| WVD-T29 | Boss portal repeatedly fails then succeeds | One intended encounter, one live boss activation and no premature completion | R05, R08 |
| WVD-T30 | Boss slain in Endless | Continue scheduling; no Campaign clear or Infection reset | R08–09 |
| WVD-T31 | Ordinary demand blocked while cap full | Metrics and Infection input match documented semantics | R09 |
| WVD-T32 | Pause/Level Up with pending portals | No active spawning; approved freeze/cancel policy; no wall-clock burst | R10 |
| WVD-T33 | Terminal result while portal is opening | No post-terminal activation or reward mutation | R10 |
| WVD-T34 | Retry, mode switch or map switch | All old queue/reservation/encounter work invalidated | R10, R12 |
| WVD-T35 | Low-quality portal VFX vs full quality | Equivalent gameplay activation/credit under same seed and inputs | R07, R11 |
| WVD-T36 | High-density sustained Endless and repeated retries | Measured bounded placement work and memory; no capacity or accounting corruption | R11–13 |
| WVD-T37 | Debug map editor or forced spawn | Existing legitimate-run exclusion remains effective | R12–13 |
| WVD-T38 | Legacy timed-run compatibility test | Preserve old behavior until authorized migration; then update expectation with traceable reason | R01, R08, R12 |

## 13. Unresolved items and safe behavior

| Open item | Unresolved decision | Safe behavior before resolution |
|---|---|---|
| OI-004–005 | Pressure/blocked spawn contribution, pause and terminal ordering | Preserve existing formula/lifecycle and expose metrics; no new pressure term |
| OI-007 | Campaign duration, final boss cadence and horde policy | Do not treat 300s/10s legacy numbers as new Act settings |
| OI-008 | Endless map eligibility and pack mixing | Do not mix all unlocked packs by default |
| OI-009 | Random boss timing, weight, repeats, empty pool, coexistence | Honor random eligibility; defer numerical policy to mode owner |
| OI-010 | Phase sequence, rates, caps, formations, child/summon overflow and backlog | Use existing validated machinery; test proposed alternatives separately |
| OI-015 | Difficulty balance and modifiers | Use config/RunStats; no adaptive cancellation of player strength |
| OI-022–025 | Enemy roster, Elite and boss behavior particulars | Resolve definitions and assets; no invented creature/ability |
| OI-037 | Performance targets and hardware | Profile; do not claim achieved capacity or FPS without measurement |

## 14. Codex handoff and definition of done

Read AGENTS and INDEX; load only the affected mode, director dependencies and current source. Report the WVD requirement IDs in scope, current commit, inspected entry points, migration/compatibility decisions, config changes, and tests. If a change touches save eligibility, reward settlement, enemy identity or terminal outcomes, include the corresponding owner modules. Run the discovered project test commands (unit spawn cases, relevant E2E scenarios, build) and record real results. Include manual/visual verification where portal placement, map reachability or animation is material. Mark unexecuted tests and unresolved policies honestly. Do not claim the Wave Director is complete because this specification exists.

### Document revision history

- 0.2.0 (2026-12-11): Initial modular Wave Director specification; pinned source inspection of SpawnDirector, ArenaMap, portal timing data and unit spawn tests. Numerical changes and new gameplay implementation are not authorized by this document alone.
