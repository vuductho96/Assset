# ZOOMBURST — Infection & Match Lifecycle

| Metadata | Value |
|---|---|
| Document ID | INF-001 |
| Version | 0.2.0 |
| Date | 2026-12-11 |
| Status | ESTABLISHED loss condition and mode outcomes; OPEN pressure tuning and clock/terminal policy |
| Design authority | [GAME_DESIGN](../GAME_DESIGN.md), [DECISIONS](../core/DECISIONS.md): DD-003–008, DD-028–030 |
| Open decisions | [OPEN_ITEMS](../core/OPEN_ITEMS.md): OI-004–005, OI-007–010; related economy, save and statistics items |
| Implementation evidence | [IMPLEMENTATION_BASELINE](../core/IMPLEMENTATION_BASELINE.md): IBL-01–02 and relevant lifecycle/persistence observations |
| Source revision | [c5f2e0f](https://github.com/vuductho96/ZoomBurst/commit/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb) — previously inspected, not a fresh runtime audit |
| Verification | Document consistency checked; runtime tests not executed |

## 1. Purpose

Infection is the primary threat in ZOOMBURST. The player is a destructive force, not a character with conventional health. The arena becomes increasingly difficult to control when living enemies accumulate. The player manages pressure by destroying enemies and developing a stronger build.

This module owns Infection state, its relationship with population pressure, the match clock, simulation suspension and terminal outcome contracts. It does not own the exact enemy roster, spawn composition, card formulas, boss skills, Gold entitlement or screen artwork. Those systems contribute to or consume its state through explicit contracts.

Infection must support Satisfaction-first gameplay: a threatening horde is also an opportunity for satisfying chain destruction. Stronger permanent progression should improve control of the same encounter rather than cause an invisible increase in enemy strength.

### Status semantics

ESTABLISHED means approved design intent. OBSERVED means evidence from the pinned source revision, not runtime verification. PROPOSED means technical candidate. OPEN means a decision or tuning value is unresolved. A proposed implementation contract must not silently become a new player-facing rule.

## 2. Requirements and ownership

| ID | Contract | Status |
|---|---|---|
| INF-R01 | No player HP; living enemy pressure drives Infection; 100% causes failure | ESTABLISHED |
| INF-R02 | Infection is authoritative simulation state, bounded to 0–100; UI reads actual value | ESTABLISHED direction / engineering contract |
| INF-R03 | Define eligible pressure sources, units, growth, recovery and modifiers explicitly | OPEN — OI-004 |
| INF-R04 | Campaign final boss defeat completes Act; Endless boss defeat does not end run | ESTABLISHED |
| INF-R05 | Maintain a consistent simulation-clock and suspension policy | ESTABLISHED constraint; details OPEN — OI-005 |
| INF-R06 | Resolve competing terminal conditions once, by a documented rule | ESTABLISHED constraint; precedence OPEN — OI-005 |
| INF-R07 | Finalize statistics, reward entitlement and eligible unlocks once; presentation cannot alter result | ESTABLISHED integrity constraint |
| INF-R08 | Retry/end/quit remove stale entities, queues and input restrictions | Engineering contract |
| INF-R09 | Infection, warning UI, records and results use consistent live/final data | ESTABLISHED direction |
| INF-R10 | Difficulty and time may raise pressure; do not counter-scale earned player power | ESTABLISHED |

| Module | Responsibility and boundary |
|---|---|
| [COMBAT](COMBAT.md) | Accepted hits, lethal events, population changes, chain queue and combat attribution |
| [SKILLS_AND_STATUS](SKILLS_AND_STATUS.md) | Skill timing, Freeze and input disruption; supplies defined effects |
| [CAMPAIGN](../modes/CAMPAIGN.md) | Act and final boss identity, completion entitlement |
| [ENDLESS](../modes/ENDLESS.md) | Continuing survival and repeatable boss encounter rules |
| [WAVE_DIRECTOR](../modes/WAVE_DIRECTOR.md) | Spawn rate, population cap, queued spawn and blocked-spawn inputs |
| [ENEMY_SYSTEM](../enemies/ENEMY_SYSTEM.md) | Instance identities, tiers, life state and pressure eligibility |
| [ENEMY_BEHAVIORS](../enemies/ENEMY_BEHAVIORS.md) | Burrow/phase/fly/evade/summon states |
| [BOSS_SYSTEM](../bosses/BOSS_SYSTEM.md) | Encounter identity, death and boss-owned hazards |
| [DIFFICULTY](../balance/DIFFICULTY.md) | Difficulty/time modifiers and comparison methodology |
| [ECONOMY](../progression/ECONOMY.md) | Reward amount and outcome-specific payout |
| [CARD_UNLOCK](../progression/CARD_UNLOCK.md) | First-clear content eligibility |
| [STAT_TRACKING](../data/STAT_TRACKING.md) | Counters and immutable result snapshot |
| [SAVE_SYSTEM](../data/SAVE_SYSTEM.md) | Durable transaction, recovery, migration |
| [GAMEPLAY_HUD](../ui/GAMEPLAY_HUD.md) | Live display, warning and modal input |
| [MATCH_END_AND_SUMMARY](../ui/MATCH_END_AND_SUMMARY.md) | End presentation, summary and navigation |
| [PERFORMANCE](../engineering/PERFORMANCE.md) | Time step, work budgets and stress verification |

Some dependencies are planned files. Missing specifications do not authorize inventing their rules.

## 3. Source baseline and migration boundaries

The following observations are drawn from the existing Implementation Baseline and the prior inspection of the pinned revision, not new execution results. Re-inspect the current local branch before editing.

| Source | Observed responsibility |
|---|---|
| `src/core/rules.ts` | State transition table; `infectionRate(population, blockedRate, cap)` |
| `src/core/Game.ts` | Run reset, boss flags, infection update, finish and results transition |
| `src/config/balance.ts` | Run duration, population caps, infection growth/decay and warning thresholds |
| `src/progression/RunStats.ts` | Infection growth modifier from resistance and selected difficulty risk |
| `src/core/GameLoop.ts` | Fixed-step simulation and frame event budget |
| `src/spawn/SpawnDirector.ts` | Portal scheduling, blocked spawn, final boss window |
| `src/progression/RunSession.ts` | Run lease, settlement status and ledger |
| `src/progression/Profile.ts` / `src/persistence/ProfileStore.ts` | Versioned save and settlement validation |
| `src/main.ts` | HUD Infection and outcome/settlement views |

### 3.1 Current formula (OBSERVED)

At the inspected revision, the code computes:

```text
ratio = population / cap
pressure = max(0, (ratio - safe) / (1 - safe))
baseRate = (ratio > safe)
    ? growth * pressure^2
    : -decay * (1 - ratio / safe)
rate = baseRate + blockedRate * blocked
if rate > 0: rate *= runStats.infectionGrowth
infection = clamp(infection + rate * dt, 0, 100)
```

| Parameter | Observed value | Meaning |
|---|---:|---|
| cap | 500 | Ordinary configured population cap |
| stressCap | 1000 | Separate stress configuration; not the cap argument observed in the normal Infection calculation |
| safe | 0.25 | Population ratio at which base pressure crosses zero |
| growth | 7.5 | Positive pressure coefficient |
| decay | 2.3 | Low-population recovery coefficient |
| blocked | 0.16 | Blocked-spawn rate coefficient |
| warning | 30 | Existing HUD warning threshold |
| danger | 65 | Existing HUD danger threshold |
| duration | 300 s | Existing timed encounter duration |
| boss.finalSeconds | 10 s | Existing final boss window |

`Game.ts` passes `zombies.size`, blocked count divided by the current simulation step, and the ordinary cap into the Infection calculation. `RunStats` applies resistance and difficulty risk to positive pressure. The current code includes recovery: it is not a lifetime enemy-count meter. The source snapshot also includes a debug Infection enable/disable switch; do not treat debug runs as legitimate records.

Illustrative characterization with blocked rate zero and positive multiplier 1 (mathematical evaluation of observed formula, not measurements or new tuning):

| Population | Ratio | Rate (percentage points/s) |
|---:|---:|---:|
| 0 | 0 | -2.3 |
| 125 | 0.25 | 0 |
| 250 | 0.50 | 0.8333… |
| 375 | 0.75 | 3.3333… |
| 500 | 1 | 7.5 |

At the safe ratio, a positive blocked-spawn rate can still create positive pressure. At zero population the value cannot fall below zero. At full population and positive multiplier 1, rising from 0 to 100 at a constant rate of 7.5 would take about 13.33 simulation seconds; actual gameplay is not a constant-rate case.

### 3.2 Current result rule (OBSERVED)

The inspected implementation uses a timed single-arena encounter. The terminal check occurs when Infection reaches 100 or elapsed time reaches the configured duration. Success requires Infection below 100 and `bossDefeated`. The current boss is Cathedral Overlord; the director suppresses ordinary spawn rate during the final boss window.

This is not the target Campaign/Endless design. Do not claim that completing the final boss immediately ends the existing runtime, or that repeatable randomized boss encounters already work. Do not solve the migration by setting duration to Infinity: director scheduling, timer presentation, record categories, boss flags and result settlement are coupled to the legacy rule.

### 3.3 Preserve before extending

Retain working transition guards, pressure formula, bounded event queue, profile lease and settlement protections while auditing the change scope. Separate mode outcome policy from common Infection updates. Reuse the existing Game/SpawnDirector/RunSession owners where feasible. The user has not approved a new numeric Infection curve or a universal ten-minute timer.

## 4. Infection state and pressure sources (INF-R01–03, INF-R10)

### 4.1 Authoritative state

The simulation owns a finite numeric Infection value in percentage points. UI display may round the value for readability, but the terminal check uses the authoritative unrounded value. Never use a progress-bar animation or displayed integer to decide failure. A temporary visual interpolation must not conceal an actual terminal event.

Fresh runs begin from a clean state; zero Infection is the observed current reset behavior. Do not reset Infection at a boss encounter, level-up or mode transition within the same run unless a separately approved mechanic explicitly changes it. Do not restore old Infection to a new run by retaining global UI state.

### 4.2 Population accounting

Proposed technical contract: the enemy registry/lifecycle supplies a consistent pressure snapshot at a defined simulation phase. The snapshot should distinguish live instance count, pending spawn count and blocked attempts, rather than treat all portal reservations as live enemies. The current formula counts live entries in `zombies`; future weighting is OPEN. Do not quietly change how despawned, hidden or pending entities are counted.

| Entity situation | Required treatment or decision |
|---|---|
| Normal live enemy | Contributes according to the active pressure rule |
| Elite or boss | Exact relative weight and additional modifiers OPEN |
| Flying enemy | Live-state eligibility and any weight difference OPEN |
| Burrowed, phased or otherwise temporarily untargetable | Pressure during hidden state OPEN; do not equate invisibility with death |
| Frozen/stunned/shielded enemy | Still a live instance; any state-specific pressure modifier OPEN |
| Pending spawn/portal reservation | Distinguish from a live instance; existing blocked-attempt term is separate |
| Parent killed and children spawned | Remove parent once; count actual live children according to timing policy |
| Summoned enemy | Use normal lifecycle and configured eligibility; no double count from summon event |
| Dead enemy with remaining visual animation | Cosmetic representation must not create a new live instance |
| Pooled entity reused | New instance identity and clean state; no inherited death or pressure flag |

Do not traverse every entity in a new UI loop solely to calculate the meter. Reuse authoritative population or registry counters where correctness is established. If weighted pressure is introduced, define update points for spawn, death, state transitions and teardown; test consistency against an independent recount.

### 4.3 Recovery and modifiers

Recovery currently exists and should remain until an explicitly approved change. The target game may retain recovery, tune it or introduce specified effects; OI-004 remains open. No immediate meter reduction per kill, guaranteed recovery interval or permanent immunity has been approved.

Difficulty and elapsed time may affect spawn pressure and configured risk. Do not introduce a multiplier that reads permanent tree strength or current run damage and increases enemy pressure to negate improvement. A player returning to Hard with stronger upgrades should be able to control the arena better under equivalent conditions. Existing permanent resistance may legitimately improve Infection control; inspect existing modifier caps before changing them.

Treat Infection values, population counts, rates and durations as separate units. Validate configuration (finite values, valid positive cap and safe fraction) at load/initialization. Exact rejection/fallback UX is a technical proposal to be aligned with the project; do not silently produce NaN or infinite pressure.

## 5. Mode-specific outcome contracts (INF-R04)

| Event | Campaign | Endless Survivor |
|---|---|---|
| Ordinary/Elite death | Continue | Continue |
| Non-final encounter cleared | Continue if such an encounter exists | Continue |
| Final Act boss defeated | Complete Act, subject to simultaneous terminal policy | Not applicable as a terminal victory |
| Random eligible boss defeated | Not a replacement for the Act's designated boss | Award encounter progress/reward and continue |
| Infection reaches 100 | Defeat | Survival ends |
| Elapsed time reaches a wave boundary | Director may transition encounter | Director may escalate or schedule encounters |
| Elapsed time reaches legacy 300 s | Not an approved target-mode terminal rule | Must not create a fixed victory/time-up ending |
| Player quits | Separate abandon policy OPEN | Separate abandon policy OPEN |

Campaign unlock entitlement is tied to the first qualifying Act clear, not to every boss-death event. Endless selects bosses randomly from unlocked Campaign bosses; defeating one must not grant a Campaign completion or duplicate card unlock. Boss pool, repeat/weight and timing rules belong to ENDLESS and BOSS_SYSTEM.

A boss encounter is not necessarily a separate match state. Proposed architecture: track encounter identity and phase orthogonally to the match lifecycle. One run can contain multiple encounter instances; boolean `bossDefeated` alone is insufficient for Endless accounting. Preserve compatibility with legacy records and counters when extending this model.

## 6. Match lifecycle and clock (INF-R05)

### 6.1 Existing state model

The inspected state enum is `MAIN_MENU`, `PLAYING`, `PAUSED`, `LEVEL_UP`, `VICTORY`, `GAME_OVER`, `RESULTS`. Do not assume the conceptual states below are already implemented or require renaming all enums.

| Conceptual phase | Responsibility |
|---|---|
| Selection/loading | Resolve mode, map, difficulty, profile snapshot and assets; no active run time |
| Match introduction | Present arena/objective; exact start boundary OPEN |
| Playing | Authoritative simulation and input |
| Paused / Level Up | Suspend according to explicit clock policy; prevent unwanted arena actions |
| Encounter | Boss/horde scheduling within playing; not inherently a pause |
| Finalizing | Lock outcome, resolve accounting boundary and submit settlement |
| Presentation / Results | Read finalized snapshot and settlement receipt/status; no combat progression |
| Teardown | Release old run ownership and cancel stale callbacks before next run |

### 6.2 Clock domains

Distinguish wall-clock time (browser time and diagnostics), simulation time (active gameplay), and presentation time (UI/cinematic animations). Do not use `Date.now()` or an animation callback to advance Infection, cooldowns or wave progression independently of the simulation. Existing fixed-step code should remain the starting point.

The following matrix is a PROPOSED consistent policy for OI-005, not approved final behavior. Preserve existing functioning semantics until the relevant change is approved and tested.

| Situation | Simulation / Infection / spawns | Skill, status and chain timing | Presentation / input |
|---|---|---|---|
| Normal play | Advance by accepted simulation delta | Advance on simulation clock | Arena input accepted |
| Explicit pause | Suspend | Suspend gameplay timers | Menu interactive, arena attack blocked |
| Level-up selection | Suspend | Suspend gameplay timers | Cards interactive, arena attack blocked |
| Loading and pre-match intro | Not yet active | Not yet active | UI/skip actions only |
| Active boss telegraph/web | Continue unless a specific approved pause rule exists | Continue, subject to defined disruption | Block only the intended input capability |
| Hidden/background tab or focus loss | Exact pause/catch-up policy OPEN | Follow same chosen gameplay clock | Cancel stale held input |
| Finalized outcome | Stop | No new gameplay events | Cosmetic presentation and navigation only |

Explicitly resolve what happens to a held mouse button or touch on entering and exiting a modal. Proposed safe approach: cancel the active gesture and require a fresh intentional input before applying damage. Voice recognition callbacks should not cast after pause, result or run replacement. Optional microphone access must not gate normal controls.

Long browser frame gaps and inactive tabs must not unexpectedly apply large Infection increases in a single callback. Audit `GameLoop.ts` fixed step, clamped delta and event budget; any change to simulation-time semantics affects fairness and records. Do not silently skip accepted combat events or use cosmetic FPS as a difficulty modifier.

## 7. Terminal resolution and settlement (INF-R06–07)

### 7.1 One outcome authority

Only the match lifecycle owner may commit a terminal outcome. Combat reports accepted boss death, Infection reports pressure and the mode policy determines whether a given event is terminal. UI cannot declare victory based on an animation. Two simultaneous callbacks cannot create two outcomes.

OI-005 explicitly leaves same-step final-boss death versus Infection 100 precedence OPEN. Existing legacy behavior requires Infection below 100 for success. The target modes need a deliberate decision rather than inheriting priority accidentally from call ordering.

| Candidate precedence | Consequence |
|---|---|
| Defeat wins tie | Strict interpretation of 100% threshold; consistent with legacy success condition |
| Campaign victory wins tie | Rewards a final simultaneous lethal hit; requires explicit exception to the threshold |
| Ordered event cutoff | Result depends on accepted event order; requires deterministic timing and clearly defined boundary |

These are choices for the owner, not a license to implement any one. Until resolved, keep legacy behavior in legacy flow and report the decision gap for new mode integration. QA must assert the chosen rule, not accept either result randomly.

### 7.2 Finalization sequence (PROPOSED engineering contract)

1. Collect accepted simulation events for the agreed terminal evaluation boundary.
2. Evaluate mode-specific terminal candidates and choose exactly one outcome using the approved policy.
3. Lock run identity and outcome; stop ordinary spawn, swipe, skills and future gameplay events.
4. Resolve eligible pending accounting according to the approved cutoff. Final combo settlement and delayed lethal events must not be counted twice or silently added after the snapshot.
5. Capture one immutable result snapshot with actual metrics and build state.
6. Submit eligible rewards/unlocks/profile statistics through the existing settlement owner. Reuse run/transaction identity for retry; do not create a second reward transaction.
7. Present the outcome and eventual settlement receipt. If persistence fails, retain the recoverable result and expose truthful status; do not claim credited Gold before successful save.
8. Allow skip of cosmetic effects without changing the result, and guard next-run navigation according to the save policy.

The current `RunSession` supports saving/saved/excluded/error states and a retained ledger for settlement retry. It excludes tainted/practice runs. Preserve these protections. Gold on defeat/abandon is an economy decision: current source documents defeat settlement and abandon forfeiture, but the final target policy remains OPEN. This module does not grant a payout by itself.

### 7.3 Result data (conceptual, not a replacement schema)

```text
FinalRunSnapshot:
  runId, modeId, mapId, difficultyId, contentRevision (if available)
  outcome, terminalReason, elapsedSimulationTime
  finalInfection, maxInfection (if tracked)
  kills, eliteKills, bossKills, finalLevel, combo, chain
  finalCardRanks, achievedMilestones, damageBreakdown (if implemented)
  firstClearEntitlement, rewardInputs, recordEligibility
SettlementReceipt:
  same runId, settlementStatus, creditedGold, resultingBalance
  durableUnlocks, recordedAchievements/records (where supported)
```

Use actual available fields, evolve via the STAT_TRACKING and SAVE_SYSTEM owners, and do not invent historic data. Result UI may show earned versus credited Gold separately. Missing or unmeasured metrics must not be fabricated as zero when zero implies a real measurement.

## 8. HUD and feedback integration (INF-R09)

Infection is continuously visible during play. Warning and danger presentation must communicate urgency without making the battlefield unreadable or introducing conventional HP. Existing thresholds 30 and 65 are baseline observations; earlier mockup percentages and colors are illustrative. Define thresholds once in the actual config used by HUD and onboarding.

Proposed UI behavior: numeric value and label, a proportional bar, clear warning text/icon, restrained danger animation and reduced-flash support. Avoid warning spam on repeated crossings; hysteresis or cooldown is a proposal requiring tuning. Screen web from Act II is the intentional above-HUD exception and must expire/clean up under the correct lifecycle policy. Infection continues during that active attack unless a separately approved mechanic changes it.

Presentation on Campaign victory/failure or Endless end consumes the locked outcome and final snapshot. The phrase Run Complete for Endless remains a presentation proposal. A skipped intro, hidden tab or slow frame must not cause an unlock or result twice.

## 9. Cleanup, retry and navigation (INF-R08)

Each new run owns its entities, spawn reservations, pending damage, cooldowns, status timers, temporary cards, input sessions and feedback. Reset/release at the actual lifecycle boundary, not only when the canvas is visually cleared.

- Cancel old portal scheduling, enemy behavior timers, boss hazards and web overlays.
- Clear or invalidate old chain/secondary events, zones, echo/swipe traces and delayed callbacks according to terminal cutoff.
- Restore pointer capabilities and discard old held gestures; reset skill and voice state as appropriate.
- Reset run time, Infection, temporary ranks, milestones and counters; preserve durable progression and selected settings.
- Release the old run lease when safe. Prevent double-click Retry, concurrent starts and old asynchronous results affecting the new run.
- Unregister or reuse listeners and visual objects without accumulating per-run resources. Ensure teardown is idempotent even after partial load or storage error.

A generation/run token on asynchronous work is a proposed protection; integrate with existing architecture rather than introducing an unrelated event bus. Do not erase a pending legitimate settlement merely to simplify retry. Define quit behavior and error recovery with the save/economy modules.

## 10. Codex implementation workflow

1. Read AGENTS, GDD, decision/open-item entries, baseline and relevant dependencies; locate current source revision and changes since the pinned audit.
2. Characterize current pressure calculation and lifecycle in tests before refactoring. Identify mode, spawn, state and settlement coupling; preserve legacy behavior where outside task scope.
3. Document decisions needed for OI-004 and OI-005 and avoid changing unrelated tuning. If implementing modes, replace only necessary coupling with explicit policies and preserve stable IDs.
4. Add targeted test fixtures for pressure boundaries, same-step terminal events and asynchronous settlement/teardown. Separate deterministic simulation tests from visual/browser checks.
5. Execute relevant project commands discovered from package.json (`npm test`, `npm run test:e2e`, `npm run build` were observed previously). Report actual output, environment and failures; do not claim tests passed because source files exist.
6. Record before/after evidence and unresolved decisions. Independent QA must test the actual game, especially late-run queues, modal input and repeatable Endless encounters.

## 11. Acceptance and regression cases

Tests below are required verification candidates. Where a rule is OPEN, characterize the current behavior first and assert the approved target only after resolution.

| Test ID | Scenario | Expected result / verification | Trace |
|---|---|---|---|
| INF-T01 | New run after previous defeat | Fresh Infection/time; no old pressure or terminal latch | R02,R08 |
| INF-T02 | Observed formula, empty arena, no blocked spawn | Baseline negative rate; value clamps at zero | R03 |
| INF-T03 | Population equals safe ratio; blocked rate zero | Baseline zero base rate | R03 |
| INF-T04 | Increasing population above safe ratio | Characterize increasing pressure with equal modifiers | R03 |
| INF-T05 | Blocked-spawn rate at otherwise safe population | Baseline contribution measured separately from live count | R03 |
| INF-T06 | Drop population after horde destruction | Recovery/pressure reduction matches configured policy, not visual kill count | R03 |
| INF-T07 | Positive versus negative rate with resistance | Baseline positive-only modifier behavior preserved or deliberately changed | R03,R10 |
| INF-T08 | Fractional Infection near 100 | Real value controls failure; rounded display cannot decide | R01,R02 |
| INF-T09 | Invalid/NaN config or out-of-range input | Safe validation; no non-finite meter state | R02,R03 |
| INF-T10 | Burrow/phase/fly/Freeze state transition | Pressure eligibility follows approved policy; no accidental live-count drift | R03 |
| INF-T11 | Parent death, children spawn and overlapping attacks | Live population and rewards counted once per instance | R03,R07 |
| INF-T12 | Campaign final boss death below threshold | Target Campaign completes; no legacy countdown requirement | R04 |
| INF-T13 | Endless boss defeat followed by later boss | Run continues; no Act unlock duplicate; time/statistics continue | R04 |
| INF-T14 | Endless reaches legacy 300s with Infection below 100 | No fixed-time terminal result in target Endless | R04 |
| INF-T15 | Infection 100 in each mode | Exactly one failure/end result, no conventional player HP check | R01,R06 |
| INF-T16 | Final boss and Infection threshold in same step | Deterministic chosen precedence; no double settlement | R06 / OI-005 |
| INF-T17 | Pause during active Infection growth and pending chain | Clock, pressure and pending events follow selected suspension policy | R05 |
| INF-T18 | Level-up selection during pressure | UI input separated; clock and cooldown policy consistent | R05 |
| INF-T19 | Focus loss/background tab, held input and return | No ghost swipe or accidental large time jump outside chosen policy | R05 |
| INF-T20 | Boss web active then terminal/retry | Restrictions removed; no old timer changes new run | R08 |
| INF-T21 | Multiple finish callbacks / double click Continue | One immutable outcome, one reward transaction | R06,R07 |
| INF-T22 | Settlement fails, retry with same ledger | Truthful error status; successful retry at most once | R07 |
| INF-T23 | Skip victory/defeat presentation | Same final result and eligible unlocks as full presentation | R07,R09 |
| INF-T24 | Delayed proc or spawn callback after finalization | No new gameplay, kills or reward credit outside approved cutoff | R06,R08 |
| INF-T25 | Same scenario base vs progressed tree | Progressed player can reduce pressure through earned strength; no compensating enemy scaling | R10 |
| INF-T26 | Reduced effects vs full effects, same deterministic inputs | Same Infection, outcome, combat and rewards | R02,R10 |
| INF-T27 | Repeated retry/quit/return to menu | No stale listeners, leases, counters or growth over repeated runs | R08 |
| INF-T28 | Result summary, records and profile receipt | All actual values reconcile; no fake credited Gold | R07,R09 |

Record each test as NOT RUN, PASS, FAIL or BLOCKED, with revision, fixture, actual result and evidence. This document has not executed any of the above tests.

## 12. Open decisions and non-goals

| Item | Decision remaining |
|---|---|
| OI-004 | Final pressure formula, weights, recovery, blocked spawn treatment, warning thresholds and boss effects |
| OI-005 | Clock behavior across modals/focus/background, terminal precedence and pending event cutoff |
| OI-007–010 | Campaign duration/transition, Endless schedule, random boss pool details and wave pacing |
| Economy / save | Defeat/quit entitlement, settlement recovery, active-run resume and profile migration |
| Statistics | Effective metrics, survival clock definition, record comparability and final snapshot schema |
| Performance | Device-specific simulation budget, cap and timing verification |

Out of scope: introducing hero HP, new currency, Ultimate, acquiring SFX, global leaderboard, redesigning approved art, or independently rebalancing every enemy. Do not hardcode a candidate rule simply because a linked module has not yet been delivered.

**Definition of done:** every approved lifecycle rule has a single runtime owner, every unresolved behavior is explicitly documented, all applicable tests have actual evidence, and save/record integrity and pointer responsiveness survive mode changes and repeated runs.
