# ZOOMBURST — Endless Survivor

| Metadata | Value |
|---|---|
| Document ID | END-001 |
| Version | 0.2.0 |
| Date | 2026-12-11 |
| Status | ESTABLISHED continuous survival, unlocked content and random bosses; OPEN scheduling, eligibility refinements and balance |
| Design authority | [GAME_DESIGN](../GAME_DESIGN.md): GDD-M02; [DECISIONS](../core/DECISIONS.md): DD-003–004, DD-006–008, DD-009–015, DD-017–022, DD-027–030 |
| Open decisions | [OPEN_ITEMS](../core/OPEN_ITEMS.md): OI-004–005, OI-008–012, OI-015–021, OI-022–025, OI-031, OI-034–037 |
| Implementation evidence | [IMPLEMENTATION_BASELINE](../core/IMPLEMENTATION_BASELINE.md): IBL-01–05, IBL-08, IBL-11–14 |
| Source revision | [c5f2e0f](https://github.com/vuductho96/ZoomBurst/commit/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb), previously audited; refresh before implementation |
| Verification | Specification and document checks only; no new runtime tests or GitHub writes |

## 1. Purpose and experience

Endless Survivor is the main long-term survival and build-experimentation mode of ZOOMBURST. Campaign introduces individual enemy ecosystems and signature bosses; Endless gives players a reason to return after clearing them. The player tries to survive longer, create stronger combinations, defeat more bosses and improve personal records while collecting rewards for permanent progression.

The desired emotional trajectory is not a monotonically increasing health bar. Early waves give a build room to develop; larger hordes make chain reactions satisfying; elites and boss encounters create recognizable peaks in pressure; temporary upgrades and permanent investment give the player increasingly expressive ways to destroy enemies. Later pressure may become overwhelming, but difficulty must not cancel a player's purchased strength through adaptive scaling.

Endless does not have a controllable hero, player HP, fixed final victory or an approved automatic time limit. Infection at 100% ends survival. Boss deaths are intermediate achievements, not terminal victories. Campaign completion remains the source of permanent content eligibility.

### 1.1 Status and boundaries

ESTABLISHED means approved design intent. OBSERVED means evidence from the pinned source audit. PROPOSED means a technical or presentation candidate. OPEN means the owner has not decided a rule or numerical value. A written test is not an executed test. Do not treat illustrative encounter schedules, boss weights, population sizes, damage multipliers or recovery durations as approved values.

This module owns Endless mode policy; it does not own damage formulas, enemy AI, boss art, detailed spawn scheduling, card mechanics, save schema or record ranking formulas. It must not create a second combat engine or second set of enemy definitions.

## 2. Requirements and ownership

| ID | Requirement | Status |
|---|---|---|
| END-R01 | Continuous survival until Infection reaches 100%; no fixed timer victory or time-up defeat | ESTABLISHED |
| END-R02 | Campaign first clears unlock corresponding enemy pack, boss and new card eligibility | ESTABLISHED |
| END-R03 | Preserve map-themed packs; locked content cannot enter through fallback | ESTABLISHED; exact map eligibility OPEN |
| END-R04 | Select bosses randomly from eligible unlocked Campaign bosses, never mandatory Act order | ESTABLISHED; weights, repetition, timing OPEN |
| END-R05 | Boss death yields encounter credit and continues Endless; never repeats Campaign unlock | ESTABLISHED |
| END-R06 | Use shared enemy, boss, status, skill and base reward definitions across modes | ESTABLISHED |
| END-R07 | Escalate through time/configuration, not adaptive scaling that cancels build strength | ESTABLISHED; curves OPEN |
| END-R08 | Temporary cards, levels, status, encounter and mastery state reset each new run | ESTABLISHED |
| END-R09 | Collect actual run statistics, boss encounters and comparable personal records | ESTABLISHED; metrics/schema OPEN |
| END-R10 | One terminal result and reward settlement; never grant duplicated rewards on boss kill, result or retry | ESTABLISHED integrity constraint; payout policy OPEN |
| END-R11 | Respect shared spawn capacity, valid placement, effect budgets and responsive input | ESTABLISHED principle; implementation/tuning OPEN |
| END-R12 | Preserve existing progression, content IDs, assets, settings and working systems during migration | ESTABLISHED integrity constraint |

| Specification | Owns |
|---|---|
| [CAMPAIGN](CAMPAIGN.md) | Act completion and durable content unlocks |
| [WAVE_DIRECTOR](WAVE_DIRECTOR.md) | Scheduling, population budgets, portals, formation, backlog and placement |
| [COMBAT](../gameplay/COMBAT.md) | Hit and death processing, chain and combo accounting |
| [INFECTION](../gameplay/INFECTION.md) | Pressure formula, simulation clock, outcome and teardown |
| [SKILLS_AND_STATUS](../gameplay/SKILLS_AND_STATUS.md) | Shared active skills, passive effects and disruption |
| [ENEMY_SYSTEM](../enemies/ENEMY_SYSTEM.md) | Shared enemy definitions and instance lifecycle |
| [ENEMY_PACKS](../enemies/ENEMY_PACKS.md) | Roster, map eligibility, pack selection rules |
| [ELITE_SYSTEM](../enemies/ELITE_SYSTEM.md) | Elite identity and encounter threat |
| [BOSS_SYSTEM](../bosses/BOSS_SYSTEM.md) | Boss registry, behavior phases, encounter identity and cleanup |
| [DIFFICULTY](../balance/DIFFICULTY.md) | Difficulty settings and power comparison |
| [BALANCE_AND_PLAYTEST](../balance/BALANCE_AND_PLAYTEST.md) | Numerical tuning and controlled playtests |
| [ECONOMY](../progression/ECONOMY.md) | Reward amount and entitlement |
| [PERMANENT_SKILL_TREE](../progression/PERMANENT_SKILL_TREE.md) | Persistent power and Gold spending |
| [ROGUELITE_CARDS](../progression/ROGUELITE_CARDS.md) | Temporary card choices and ranks |
| [CARD_UNLOCK](../progression/CARD_UNLOCK.md) | Card eligibility and legacy catalog migration |
| [BUILD_MILESTONES](../progression/BUILD_MILESTONES.md) | Temporary mastery and evolution |
| [BUILD_SYNERGY](../progression/BUILD_SYNERGY.md) | Interactions and secondary proc rules |
| [STAT_TRACKING](../data/STAT_TRACKING.md) | Damage, event attribution and immutable summary snapshot |
| [SAVE_SYSTEM](../data/SAVE_SYSTEM.md) | Durable profile, migrations, transaction integrity |
| [RECORDS_AND_HISTORY](../records/RECORDS_AND_HISTORY.md) | Local records and ranking categories |
| [BESTIARY](../collection/BESTIARY.md) | Discovery and enemy mastery |
| [MISSIONS_ACHIEVEMENTS](../progression/MISSIONS_ACHIEVEMENTS.md) | Optional goals and claims |
| [MAIN_MENU_AND_SELECTION](../ui/MAIN_MENU_AND_SELECTION.md) | Mode/map/difficulty selection |
| [GAMEPLAY_HUD](../ui/GAMEPLAY_HUD.md) | Live timer, pressure, encounter and skill display |
| [MATCH_END_AND_SUMMARY](../ui/MATCH_END_AND_SUMMARY.md) | Terminal presentation and post-run actions |
| [GAME_FEEL](../gamefeel/GAME_FEEL.md) | Combat and encounter feedback |
| [PERFORMANCE](../engineering/PERFORMANCE.md) | Profiling, scalability and soak tests |
| [QA_STANDARD](../engineering/QA_STANDARD.md) | Independent verification evidence |

## 3. Existing source versus target mode

The pinned source audit in IBL-01–05 found a single timed arena, `balance.duration = 300`, `boss.finalSeconds = 10`, and the existing boss `Cathedral Overlord`. The current `Game` concludes when Infection reaches 100 or time reaches the configured duration; victory requires Infection below 100 and a defeated boss. The current `SpawnDirector` requests the boss near the end and stops regular spawn credit in the final window. These are observations, not Endless requirements.

`src/core/Game.ts` currently tracks `bossSpawned`, `bossDefeated`, `activeBoss` and a one-use boss heal flag. `src/spawn/SpawnDirector.ts` checks one boss window. `src/progression/RunSession.ts` records boss completion as a boolean in its ledger. Those fields are valid for the existing timed run but cannot, on their own, represent multiple boss encounters in Endless. `src/progression/Profile.ts` currently uses a versioned profile and validates sequential settlement. `src/progression/RunStats.ts` combines legacy permanent modifiers, a passive snapshot and temporary card ranks. Preserve these foundations when possible.

Before coding, inspect the latest branch and existing mode support. Do not globally delete the 300-second timer, globally change the meaning of `bossDefeated`, or remove the old boss to introduce Endless. Introduce an explicit mode-specific outcome policy and encounter scheduler through the smallest compatible change. Determine where legacy timed content belongs before retiring it. The current five difficulty IDs are not automatically replaced by names from illustrative design discussions.

| Existing source path | Audit focus before change |
|---|---|
| `src/core/Game.ts` | Start/reset, current terminal predicate, boss flags, accepted deaths, infection and combo |
| `src/core/rules.ts` | State transitions, spawn curve, infection and combo helpers |
| `src/spawn/SpawnDirector.ts` | Timed boss window, portal lifecycle, spawn capacity and valid positions |
| `src/config/balance.ts` | Legacy time, cap, boss, enemy and card configuration |
| `src/config/difficulty.ts` | Existing preset IDs and configured modifiers |
| `src/progression/RunSession.ts` | Run lease, ledger and idempotent settlement |
| `src/progression/Profile.ts` | Schema, validation, migration and record aggregation |
| `src/persistence/ProfileStore.ts` | Storage, backup, locks and transactional updates |
| `src/main.ts` | Menu routing, run startup, HUD, result presentation and settlement |

These paths are from the previous source audit, not a fresh audit at the time this document is written. If a path has moved, update implementation evidence rather than recreating a duplicate module.

## 4. Run entry and content snapshot

### 4.1 Mode selection

A user selects Endless Survivor, an eligible map and a difficulty. The selection UI must reflect actual entitlement, not simply display every asset found on disk. The starting content set for a brand-new profile, initial Endless access, exact map unlocking rules and difficulty gating are OPEN. Do not assume that a player without Act clears has access to every boss or that the mode must be permanently disabled until Act I is completed.

Capture the selected mode, map, difficulty, durable progression and eligible content when starting the run. A run-start snapshot is a PROPOSED engineering contract for consistent simulation and records; it is not an instruction to introduce a second save system. If an existing compatible run context exists, extend it. Do not permit profile changes from a different tab to silently alter a running build, boss pool or reward multiplier.

The new run begins with a fresh temporary card state, Level/XP, mastery, combo, Infection, elapsed gameplay time, enemy instances and encounter counters according to the shared starting rules. Existing persistent power is applied from the selected profile. Exact starting quantities and ready-state timers follow the relevant approved configuration, not this document.

### 4.2 Content ownership

| Content | Eligibility authority | Runtime owner |
|---|---|---|
| Map | Campaign/initial access policy (OPEN) | Arena map registry |
| Enemy pack | First-clear entitlement + map policy | Enemy pack registry/director |
| Boss | Unlocked Campaign boss + approved eligibility constraints | Boss registry/director |
| New card | Campaign card entitlement | Temporary card pool |
| Permanent modifier | Profile allocation/purchase snapshot | Shared stat computation |

A file, sprite, bestiary encounter or prior Endless boss kill is not a substitute for a Campaign unlock. Avoid circular dependencies: an unlocked boss may appear in Endless; defeating that boss in Endless does not clear the original Act. Discovering a creature in a collection does not automatically grant its pack.

## 5. Enemy packs and thematic composition

Enemy content is grouped by Campaign map theme. Act I's undead direction and Act II's swamp direction are established prior content concepts, but their exact approved roster and asset paths require validation. The same enemy ID has the same base HP, speed, status behavior, reward definition and animation references in either mode. Mode, difficulty and time may supply explicit modifiers; do not create `endless_zombie` and `campaign_zombie` copies with independent balance or behavior merely to support two modes.

### 5.1 Eligibility resolution (PROPOSED interface)

Resolve packs from profile entitlements, selected map, approved content definitions and explicitly configured restrictions. Then validate enemy IDs against the shared registry before passing the pool to the director. A locked pack, missing registry entry or invalid placement cannot become eligible through a generic random fallback.

The exact policy for using packs from other unlocked maps is OPEN (OI-008). Three possible policies discussed for future review are map-local content only, explicitly configured mixed packs, or time-dependent cross-pack invasion. None is selected here. Keep the choice explicit and configurable; do not install fixed mixing ratios or silently turn the mode into a random collection of every enemy.

If an eligible pack contains child spawns or boss summons, validate their referenced definitions and eligibility under the parent encounter's approved contract. Do not grant unrelated pack access through a summoned child. A child may be a legitimate part of a parent definition without becoming independently eligible for ordinary spawning; the owner registry must distinguish these cases.

### 5.2 Composition and fairness

Normal enemies provide dense, satisfying destruction. Elites are recognizable priority threats with higher durability and more intelligent conditional behaviors. Bosses are signature encounters. The director should balance composition, pressure and valid placement rather than simply multiplying all HP.

Avoid spawn positions outside valid arena space or directly inside UI-only areas. Distinguish ground, air, underground and portal states through shared rules. An unreachable enemy must not silently become a permanent source of unavoidable Infection. Any overflow, deferred spawn or child-spawn capacity behavior belongs to WAVE_DIRECTOR and must be measurable.

## 6. Endless timeline and escalation

There is no approved fixed terminal duration. Elapsed simulation time can control difficulty escalation, wave composition, boss opportunities and reward modifiers, but it must not be used as an automatic end-of-run condition. The timeline is independent from the profile's current permanent power and chosen temporary build.

A candidate encounter rhythm is warm-up → ordinary hordes → larger swarms → elite/mixed threats → boss encounter → recovery opportunity → continued escalation. This is a PROPOSED vocabulary, not a scripted sequence or mandatory interval. Peaks and recovery should create variation without automatically resetting Infection, granting free damage or deleting enemies. Define what ordinary waves do during boss encounters through the director and boss contract; do not inherit the legacy final-window suppression automatically.

### 6.1 Scaling policy

- Approved difficulty and elapsed-time parameters may influence HP, speed, population, spawn rate, elite frequency, composition or boss intensity where explicitly defined.
- Do not read the player's damage, purchased nodes, current card levels or mastery to increase enemy strength simply to neutralize improvement. Existing passive modifiers that deliberately affect risk or unlock higher difficulty must be evaluated separately; do not silently remove them.
- Compare base and progressed builds under equivalent mode/map/difficulty/time/content/seed and encounter conditions. A stronger build should gain a real advantage.
- Treat growth functions and caps as explicit, finite, unit-labelled configuration. Prevent numeric overflow, invalid probabilities or negative intervals during prolonged runs.
- If rendering falls behind, reduce optional VFX according to PERFORMANCE; do not invisibly reduce actual enemy HP, population, spawn pressure or rewards to improve FPS.

No final escalation coefficients, maximum density, boss cadence or recovery duration are approved. Design them through BALANCE_AND_PLAYTEST, not by copying example numbers into source. The previously audited cap of 500 and stress cap of 1000 describe the legacy configuration only.

### 6.2 Clock and long runs

Use the authoritative gameplay clock described in INFECTION. UI transitions, pause and level-up must follow the agreed clock policy. A boss scheduler must not use an independent wall-clock timer that spawns threats while combat is paused. Rendering frames, voice reconnect timers and simulation time have distinct responsibilities.

At an arbitrary elapsed time beyond the old 300-second boundary, an otherwise valid Endless run continues. Long-running timer math, queues, records, proc limits and memory use need soak testing. No artificial victory at a chosen benchmark duration is approved.

## 7. Random boss encounters

### 7.1 Core rule (END-R04)

At each boss opportunity, select randomly from eligible Campaign bosses unlocked by the player. Do not force Act I, then Act II, then Act III order. A random draw may happen to produce that order; the implementation must not require it. Do not assume random means uniform, shuffle-bag, weighted sampling or no repeats. Repetition, weights, map restrictions, cadence, simultaneous encounters and empty-pool behavior remain OPEN (OI-009).

The two prior signature boss concepts are [The Infestation King](../bosses/act01/INFESTATION_KING.md) and [The Abyssal Burrower](../bosses/act02/ABYSSAL_BURROWER.md). Use their shared boss definitions and approved assets once validated. Do not treat the existence of their design names as proof that their runtime implementations or art files are ready. Do not introduce an unapproved third boss to fill a pool.

### 7.2 Selection contract (PROPOSED pseudocode)

```text
onBossOpportunity(runContext, directorState):
    if runContext.mode != ENDLESS or not runContext.isPlayable:
        return
    pool = resolveUnlockedCampaignBosses(runContext.entitlementSnapshot)
    pool = applyApprovedEligibilityPolicy(pool, runContext, directorState)
    pool = validateSharedBossReferences(pool)
    if pool is empty:
        return configuredEmptyPoolOutcome()  // OPEN; never substitute locked boss
    selection = approvedRandomPolicy(pool, runContext.randomSource)
    encounter = reserveUniqueEncounter(selection, directorState)
    requestEncounterThroughSharedDirector(encounter)
```

This is a conceptual separation of responsibilities, not a requirement to copy function names. A failed portal placement should not create duplicate active encounters or rewards. Reserve an encounter only according to the agreed capacity policy. Distinguish boss opportunity, chosen boss, requested spawn, actual spawn and defeated instance. If an opportunity is retried, define whether to retain or redraw the selection; do not accidentally bias probabilities through repeated failed placement. The specific retry policy is OPEN.

Use injectable randomness for testability where compatible with the existing random source. A seeded test is not proof that all distributions are fair; verify membership, selection policy, observed counts and reproducibility separately. A single-eligible pool may legitimately select the same boss at every eligible opportunity if the eventual repeat policy permits it. A zero-eligible pool must not crash, loop indefinitely or spawn locked content. The actual fallback experience requires owner approval.

### 7.3 Encounter lifecycle (PROPOSED interface)

Keep the encounter state separate from the run's terminal state. Candidate states: scheduled, reserved, entering, active, defeated, cleaned, cancelled. Use stable boss ID for content and unique encounter/instance ID for a specific appearance. Reusing a boss type must not reuse a settled encounter ID or its one-use ability state.

Shared boss AI should use its configured telegraph, attack, recovery and phase transitions. Endless does not rewrite the signature mechanic merely because it is a different mode. Boss-specific tuning and ordinary spawn behavior during the encounter are OPEN. Cursor-disrupting effects require clear feedback and bounded duration; cleanup must restore the appropriate ability state while respecting any other active restrictions.

On accepted boss death, credit the combat kill and configured encounter rewards once, increment the boss encounter count, emit feedback, clean boss-owned temporary state under the approved ownership policy, and continue gameplay. Do not set Campaign completion, grant its card/pack a second time, reset Infection, clear every ordinary enemy, or automatically show a terminal Victory screen.

If Infection reaches 100 during a boss encounter, survival ends. If a boss death and terminal pressure coincide, apply the shared event-order/settlement decision in INFECTION (OI-005). Neither event can create Campaign victory in Endless. Whether a same-tick boss reward is credited depends on the approved accepted-event ordering and payout policy; do not invent it here.

## 8. Build development and replay

Endless is a sandbox for discovering combinations across the unlocked card pool and persistent progression. Use the same Level Up selection, Build Hint, mastery and elemental synergy systems as Campaign. The temporary build is confined to the current run. A Campaign unlock adds eligibility, not an automatically selected permanent card effect. Act II's Toxic Gas should be reconciled with existing `toxic` / Toxic Cloud rather than implemented as a duplicate card.

A later run can start stronger through permanent Gold investment. Do not add an Endless-only currency, a mandatory class system or a second permanent tree. Existing Gold Mutation Lab and Account XP Passive Tree overlap the design goal; migration requires separate approval and must preserve earned profile data.

Build milestones should enhance gameplay and effects at real thresholds, but the milestone numbers and card scaling remain OPEN. Do not force a fixed build path or use rarity alone as a recommendation. Additional Swipe, area damage, crowd control and chain propagation should remain readable even when several strong effects coexist. Skill and voice input stay responsive at high density; Ultimate is deferred.

## 9. Rewards, results and records

Boss kills, elite kills and ordinary kills feed the shared event/reward ledger. Reward amounts, defeat entitlement, voluntary exit and interrupted run policy are owned by ECONOMY and SAVE_SYSTEM (OI-011). The audited legacy source settles earned Gold on defeat, forfeits pending Gold on abandon and adds victory bonus only to wins; these are OBSERVED rules, not a new Endless payout approval. Do not trigger a Campaign victory bonus on every boss defeat. Avoid separate boss UI rewards that bypass the combat ledger.

### 9.1 Run result

At Infection 100%, stop gameplay through the central terminal transition, settle the run exactly once according to approved policy, persist eligible profile progress, then present the result. `Run Complete` is a proposed Endless result label; the final copy and presentation timing are OPEN. Unlike Campaign, there is no Next Act button required for an Endless result. Candidate navigation includes Play Again, Skill Tree, Records and Main Menu, using the actual screen contract.

The result should show actual survival duration, total kills, elites, boss kills, max combo, max chain, Level, final build, milestone progress and earned/credited Gold. Include damage breakdown and new personal records when their data is available. Never invent a statistic, unlock, reward or record badge. A zero-boss or zero-damage run must still produce a valid result. Do not require a user to watch an animation to receive a committed reward.

### 9.2 Record model (PROPOSED contract)

| Field | Purpose |
|---|---|
| Stable run ID | Deduplicate settlement and associate history |
| Mode/map/difficulty IDs | Comparable record categories |
| Gameplay duration | Survival record independent from menu/pause time policy |
| Kills by tier | Normal/elite/boss summaries with shared classification |
| Encounter results | Boss ID, encounter ID, accepted spawn/defeat and timing as needed |
| Combo and chain maxima | Distinct metrics with shared definitions |
| Final build/milestones | Explain the run's actual temporary progression |
| Damage attribution | Inspect effective build contribution; metric definition OPEN |
| Gold receipt | Actual earned/credited balance and transaction status |
| Content/schema revision | Migration and record comparability (candidate metadata) |

Keep aggregate counters and bounded history rather than retaining an unbounded per-frame/per-hit log for every run. Exact history limit, ranking ties and damage metric are OPEN (OI-031, OI-036). Use existing record and receipt infrastructure, extend schema with tested migration. Do not manufacture historical multiple-boss counts from a legacy boolean. Global ranking, anti-cheat service and cloud saves are deferred; debug/practice exclusion should remain intact unless explicitly changed.

## 10. UI and feedback integration

Menu selection shows mode, selected map, difficulty, actual access and existing profile balance. Gameplay HUD prioritizes elapsed survival time, Infection, Level/XP, kill/Gold counters and skill readiness; show boss health only while relevant. Do not display the legacy remaining five-minute countdown as the Endless objective. A timer count-up presentation is a logical proposal, not a finalized visual mockup.

A boss arrival and defeat should be meaningful, short-lived announcements without blocking normal input beyond explicitly designed boss mechanics. Keep central combat messages for meaningful events; do not show Victory for each boss encounter. Preserve contrast between normal kill feedback and boss climax, and keep screen invasion effects and cooldown information visible and readable. Performance tiers reduce cosmetic intensity, never real skill range or encounter rewards.

Collection and mission progress subscribe to shared accepted events. Do not implement separate counters in the HUD, result screen, bestiary and records. Pause, tab visibility, touch cancellation and retry must use shared lifecycle rules. An old boss announcement, delayed hazard, queued portal or microphone callback may not leak into the next run.

## 11. Implementation sequence for Codex (PROPOSED)

1. Read AGENTS, INDEX, GAME_DESIGN, DECISIONS and the relevant OPEN_ITEMS. Refresh the runtime audit and compare the current mode model with IBL-01–05, IBL-11–14.
2. Identify existing run context, outcome policy, encounter scheduling, registry and profile contracts. Reuse them; if a breaking migration is needed, document the reason and approval dependency.
3. Isolate the legacy timed terminal predicate from the target Endless survival predicate. Add a regression fixture for the original timed behavior where still supported. Do not change Campaign outcome semantics in an unrelated task.
4. Implement eligibility resolution and validate unlocked content references with a small testable pool. Do not build unavailable bosses or introduce substitute content to complete the test.
5. Implement random encounter selection using explicitly approved eligibility and repeat policy, shared spawn/AI contracts, unique encounter instances and idempotent death handling. Keep unresolved configuration out of production defaults.
6. Integrate shared temporary progression, time escalation and performance accounting. Test equal-condition replay with different permanent strengths.
7. Extend result snapshots, ledger and records only with a reviewed migration. Test duplicate events, interrupted save, debug/practice and retries.
8. Wire UI to real state and approved assets. Test menu access, boss feedback, continuing gameplay and terminal result. Profile large hordes and long-running state before claiming readiness.
9. Perform independent QA, record source revision, commands, expected/actual results and evidence. Report any blocked policy or missing asset. No broad rewrite solely because this design exists.

## 12. Acceptance and regression test matrix

All cases below are specifications, not executed results. Cases involving OPEN policy must remain pending until the corresponding policy is resolved; a test fixture may demonstrate a candidate without authorizing production behavior.

| Test ID | Scenario | Expected result |
|---|---|---|
| END-T01 | Start eligible Endless run | Correct mode/map/difficulty and profile snapshot; fresh temporary state |
| END-T02 | Start locked map or invalid pack reference | No unauthorized spawn or misleading successful selection; approved error/access behavior |
| END-T03 | Profile has only Act I cleared | No Act II boss/card/pack via ordinary eligibility |
| END-T04 | First clear Act II then start Endless | Corresponding eligible content available per approved map/pool policy |
| END-T05 | Reload after Campaign first clear | Unlock entitlement persists without duplicate grant |
| END-T06 | Repeat Campaign clear | No duplicate permanent content entitlement |
| END-T07 | Two or more eligible bosses, seeded opportunities | Random policy applied; no mandatory Act-order traversal |
| END-T08 | Single eligible boss | Only eligible boss can be selected; configured repetition policy applies |
| END-T09 | Empty eligible pool | No crash, infinite loop or locked fallback; approved no-boss handling (OPEN) |
| END-T10 | Invalid boss placement or failed reservation | No duplicated encounter, reward or uncontrolled request loop |
| END-T11 | Map-restricted pack or boss candidate | Only approved eligibility rules are applied; restrictions OPEN |
| END-T12 | Defeat first Endless boss | Credit accepted kill once; run continues; no Campaign completion or terminal victory |
| END-T13 | Same boss appears again when policy permits | New encounter ID and fresh local state; previous kill credit not reused |
| END-T14 | Multiple damage events defeat one boss in same step | One accepted death/encounter credit |
| END-T15 | Boss ends while cursor disruption active | Owned effects cleaned per shared policy; no permanent lockout |
| END-T16 | Infection reaches 100 during boss fight | Single terminal Endless result, no Campaign victory |
| END-T17 | Boss lethal event and Infection terminal event coincide | Shared approved ordering; no duplicate result or unlock (OPEN ordering) |
| END-T18 | Survive beyond legacy 300-second boundary | Run continues unless actual terminal condition occurs |
| END-T19 | Pause or level-up during encounter scheduling | Shared clock policy; no unauthorized spawn advancement (OPEN details) |
| END-T20 | Compare base and progressed builds with equal conditions | No enemy scaling that cancels earned permanent power |
| END-T21 | Compare early and late time under configured escalation | Only approved explicit time-based pressure modifiers apply |
| END-T22 | Compare same enemy in Campaign and Endless | Shared base definition, statuses, behavior and rewards; explicit modifiers only |
| END-T23 | High density, multiple chains and boss effects | Valid capacity/accounting, responsive input, no duplicate deaths or silent difficulty reduction |
| END-T24 | Level-up after card unlock | Eligible pool reflects entitlement; no duplicate Toxic Gas/Toxic Cloud |
| END-T25 | Retry with completed temporary build | Permanent progression retained; cards, mastery, counters, hazards and timers reset |
| END-T26 | Finish run and reload result | Exactly one eligible settlement; actual receipt and history reconcile |
| END-T27 | Voluntary quit or interrupted settlement | Approved entitlement and recovery policy; never double pay (OPEN) |
| END-T28 | Debug-tainted or read-only practice run | Preserve existing eligibility exclusion; no legitimate record claim |
| END-T29 | Legacy profile with boolean boss history | Migration preserves actual data without fabricated encounter history |
| END-T30 | Different maps/difficulties or modes | Records remain separated by approved comparable categories |
| END-T31 | No boss kills or no damage | Result and analytics valid; no divide-by-zero or false achievement |
| END-T32 | Long run and multiple retries | Bounded runtime memory/event retention, no stale encounter or UI/voice callback |
| END-T33 | Reduce cosmetic quality during stress | Same simulation and reward outcome under equivalent inputs |
| END-T34 | Boss death presentation followed by continued gameplay | No terminal Victory modal, no unapproved forced pause/reset |

## 13. Open decisions and deferred scope

| Decision | Reference | Safe boundary |
|---|---|---|
| Starting Endless access, map availability, pack mixing and roster | OI-008 | Do not allow locked content or assume a cross-pack policy |
| Boss cadence, random weights, repetition, concurrency, map restrictions, empty pool | OI-009 | Random eligible selection only; no mandatory Act order |
| Spawn scheduling, backlog, capacities, recovery intervals | OI-010 | Preserve valid placement and shared pressure accounting |
| Defeat/quit/interruption reward entitlement | OI-011 | Keep earned, pending and credited amounts distinct |
| Gold/XP amounts, late-run reward curves | OI-012 | No invented coefficients or new currency |
| Difficulty tiers and time-based scaling | OI-015 | Never adapt to cancel earned player strength |
| Card catalog, mastery and synergy tuning | OI-016–021 | Reuse shared system, no new duplicate card or recipe |
| Boss-owned summons and cleanup, exact signature behavior | OI-009, OI-024–025 | Shared boss contracts, explicit effect ownership |
| Result copy, analytics, record rules and history size | OI-031, OI-034, OI-036 | Actual data only, no dummy values |
| Pause/clock, simultaneous terminal ordering | OI-005 | One shared terminal policy |
| Persistence migration and storage behavior | OI-035 | Protect profile, no fabricated history |
| FPS, device targets, soak and memory budgets | OI-037 | Benchmark before claiming performance |

Ultimate, new monetization mechanics, online rankings, cloud synchronization, extra currencies and unapproved Acts are outside this specification. The game may expand later through approved content and schema changes, not speculative additions in an Endless implementation task.

## 14. Revision history

| Version | Date | Change |
|---|---|---|
| 0.2.0 | 2026-12-11 | Initial dedicated Endless module: eligibility, random bosses, survival lifecycle, progression, records and acceptance matrix. Existing source observations reused from the pinned audit. |

Before reporting implementation complete, follow [AGENTS](../AGENTS.md), the task route in [INDEX](../INDEX.md), and [QA_STANDARD](../engineering/QA_STANDARD.md). Document verification does not establish gameplay verification.
