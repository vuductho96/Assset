# ZOOMBURST — Gold, XP & Reward System

| Metadata | Value |
|---|---|
| Document ID | ECO-001 |
| Version | 0.2.0 |
| Date | 2026-12-11 |
| Status | ESTABLISHED progression direction; OBSERVED legacy economy; OPEN payout and numerical tuning; PROPOSED migration and transaction extensions |
| Design authority | [GAME_DESIGN](../GAME_DESIGN.md), [DECISIONS](../core/DECISIONS.md): DD-009–012, DD-014, DD-025–029 |
| Open decisions | [OPEN_ITEMS](../core/OPEN_ITEMS.md): OI-011–015, OI-029–030, OI-035–036, OI-042 |
| Source baseline | [IMPLEMENTATION_BASELINE](../core/IMPLEMENTATION_BASELINE.md) |
| Pinned source | [c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb](https://github.com/vuductho96/ZoomBurst/commit/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb) |
| Verification | Source inspection and document validation; no runtime or balance tests executed |

## 1. Purpose and player experience

The economy converts destruction into persistent power without turning the game into currency management. Every legitimate run should produce understandable progress according to its approved payout policy. The player should perceive that an upgraded profile is genuinely stronger when replaying equivalent encounters. The eventual objective is to develop the entire permanent tree, not to accumulate currencies with no meaningful use.

Two target progression channels are established: Gold buys permanent power; run XP increases the temporary Level and enables card choices. Campaign content unlocks are eligibility flags, not a third currency. Optional missions and achievements provide additional Gold opportunities. Do not introduce premium gems, stamina, tickets or a separate progression market merely to increase engagement.

This document owns reward sources, Gold entitlement, run XP and accounting semantics. It does not own the exact node graph, card effect formulas, kill validation, enemy behavior, storage technology or presentation. Numerical examples in this document demonstrate arithmetic only. They do not authorize tuning changes.

### 1.1 Reading order

Read [AGENTS](../AGENTS.md), [INDEX](../INDEX.md) and this module first for an economy task. Then load the owners affected by the requested change. For example, reward settlement requires the Save System and Stat Tracking; a price change also requires the Permanent Skill Tree. Audit the actual game repository (`vuductho96/ZoomBurst`), not the design/asset repository. Do not replace existing implementations just because a proposed interface appears below.

### 1.2 Status conventions

- ESTABLISHED: accepted design direction or integrity requirement.
- OBSERVED: declaration or control flow inspected at the pinned source revision, not a runtime test result.
- PROPOSED: candidate architecture, tuning procedure or presentation; implementation requires task scope and unresolved policy decisions.
- OPEN: owner decision or measured playtest still required. Preserve existing behavior until an authorized change resolves it.
- VERIFIED: only an actually executed test with recorded evidence. None of the cases in this specification has been executed here.

## 2. Requirements

| ID | Requirement | Status |
|---|---|---|
| ECO-R01 | Use Gold for persistent upgrades and run XP/Level for temporary card progression; content unlock is eligibility | ESTABLISHED |
| ECO-R02 | Reward legitimate enemy deaths once, independent of overlapping attacks or cosmetic presentation | ESTABLISHED |
| ECO-R03 | Elites grant meaningfully greater rewards than comparable normal enemies; bosses have explicit encounter rewards | ESTABLISHED direction; amounts OPEN |
| ECO-R04 | Keep base rewards shared across modes, with explicit difficulty/time/mode modifiers where approved | ESTABLISHED; factors OPEN |
| ECO-R05 | Keep earned, pending, projected and committed Gold distinct; the wallet changes only through validated transactions | ESTABLISHED integrity |
| ECO-R06 | Run payout rules distinguish victory, defeat, voluntary exit and interruption; do not silently change legacy entitlements | ESTABLISHED safeguard; final policy OPEN |
| ECO-R07 | Temporary XP, Level and ranks reset for a new run; XP overflow and offer eligibility are consistent | ESTABLISHED; curve and exhaustion behavior OPEN |
| ECO-R08 | Permanent purchases preserve stable node IDs, validate actual cost and prerequisites, and are atomic with Gold deduction | ESTABLISHED |
| ECO-R09 | Full-tree completion remains a long-term reachable goal; no unapproved compulsory exclusive end-state | ESTABLISHED |
| ECO-R10 | Optional missions/achievements and approved collection rewards use idempotent claims; no attendance pressure | ESTABLISHED direction; amounts OPEN |
| ECO-R11 | Use a shared reward/statistics pipeline and durable receipts; no duplicate settlement or stale result mutation | ESTABLISHED |
| ECO-R12 | Preserve existing Gold, ranks and account/passive progress during any approved economy migration | ESTABLISHED; conversion policy OPEN |
| ECO-R13 | Balance from comparable measured runs; no adaptive enemy scaling to cancel earned power or unapproved reward inflation | ESTABLISHED principle; thresholds OPEN |
| ECO-R14 | Result UI reads real settlement and committed wallet data and exposes failure/exclusion honestly | ESTABLISHED integrity |

### 2.1 Responsibility boundaries

| Owner | Responsibility |
|---|---|
| [COMBAT](../gameplay/COMBAT.md) | Authoritative death transition, chain and combo events, source identity |
| [INFECTION](../gameplay/INFECTION.md) | Terminal condition, result ordering and gameplay clock |
| [CAMPAIGN](../modes/CAMPAIGN.md), [ENDLESS](../modes/ENDLESS.md) | Act clear, encounter semantics, mode identity and eligible content |
| [WAVE_DIRECTOR](../modes/WAVE_DIRECTOR.md) | Spawn accounting; spawning does not create kill rewards |
| [ENEMY_SYSTEM](../enemies/ENEMY_SYSTEM.md), [ELITE_SYSTEM](../enemies/ELITE_SYSTEM.md), [BOSS_SYSTEM](../bosses/BOSS_SYSTEM.md) | Shared enemy IDs and base reward definitions; encounter ownership |
| [PERMANENT_SKILL_TREE](PERMANENT_SKILL_TREE.md) | Node prices, prerequisites, ranks, effects and authorized refunds |
| [ROGUELITE_CARDS](ROGUELITE_CARDS.md), [CARD_UNLOCK](CARD_UNLOCK.md) | Temporary choices, eligibility, rank limits and unlock state |
| [MISSIONS_ACHIEVEMENTS](MISSIONS_ACHIEVEMENTS.md), [BESTIARY](../collection/BESTIARY.md) | Objective and discovery predicates, reward entitlement definitions |
| [STAT_TRACKING](../data/STAT_TRACKING.md), [SAVE_SYSTEM](../data/SAVE_SYSTEM.md) | Shared events/snapshots, durable transaction and migration guarantees |
| [DIFFICULTY](../balance/DIFFICULTY.md), [BALANCE_AND_PLAYTEST](../balance/BALANCE_AND_PLAYTEST.md) | Modifier configuration, comparable scenarios and tuning evidence |
| [GAMEPLAY_HUD](../ui/GAMEPLAY_HUD.md), [MATCH_END_AND_SUMMARY](../ui/MATCH_END_AND_SUMMARY.md), [RECORDS_AND_HISTORY](../records/RECORDS_AND_HISTORY.md) | Read-only presentation and historical comparison of authoritative values |

## 3. Current source baseline (OBSERVED)

All observations refer to the pinned revision above. Re-read the live branch before editing. Existing code, its README and test definitions provide evidence of intent/control flow, not an assertion of passing tests.

| Source path | Observed economy responsibility |
|---|---|
| `src/config/balance.ts` | Enemy base Gold/XP, combo thresholds and bonus cap, XP curve, temporary cards |
| `src/config/permanent.ts`, `src/progression/UpgradeRegistry.ts` | Gold-funded Mutation Lab definitions, costs, effect aggregation and economy limits |
| `src/config/difficulty.ts`, `src/progression/Difficulty.ts` | Difficulty unlocks, reward shares, risk and reward multiplier |
| `src/progression/RunStats.ts` | Gold/XP/victory modifiers and combined permanent/temporary/passive stats |
| `src/core/Game.ts`, `src/core/rules.ts` | Live enemy deaths, combo bookkeeping, XP threshold and card offers |
| `src/progression/Profile.ts`, `src/progression/RunSession.ts` | Run ledger, integer reward calculation, settlement, profile counters and receipts |
| `src/persistence/ProfileStore.ts` | Browser storage, locks, revision checks, Gold purchases and settlement |
| `src/progression/passive/Account.ts`, `Allocation.ts`, `src/config/passiveBalance.ts` | Separate Account XP, Skill Points, connected graph and exclusivity |
| `src/main.ts`, `src/ui/ProgressionViews.ts` | Run start, purchase/settlement routing and displayed totals |
| `tests/unit/progression.test.ts`, `tests/unit/passive-tree.test.ts` | Test definitions for purchase, rewards, migration, duplicate settlement and passive point allocation |

### 3.1 Current reward declarations — not target balance

| Runtime type | HP | Gold | XP | Note |
|---|---:|---:|---:|---|
| normal | 1 | 1 | 1 | Base type; multiple skins use it |
| runner | 1 | 2 | 2 | Existing non-normal type |
| tank | 5 | 5 | 4 | Existing non-normal type |
| exploder | 2 | 3 | 3 | Existing non-normal type |
| Cathedral Overlord | 72 | 60 | 20 | Legacy single boss, not the new boss catalog |

The existing death path checks alive status and map membership, rejects invalid damage, applies effective damage tracking, removes the dead entity, then increments kill/XP/Gold counters. It increments `eliteKills` for non-normal, non-boss types. The target tier system must not assume this is the intended Elite classification: e.g. a runner is not automatically an Elite. Resolve actual enemy IDs, tier tags and reward tables in the shared registry.

`RunStats` declares a Gold multiplier `(1 + mods.gold) * (1 + mods.golden) * difficulty.rewardMultiplier` and XP multiplier `(1 + mods.experience) * (1 + p.xpGain)`. Inspect the spawn-to-death path for their exact application before editing; never apply the same multiplier again during settlement. Base enemy rewards are not guaranteed to equal credited rewards in every profile.

Difficulty currently derives `rewardMultiplier = (1 + mods.hordeGold * preset.rewardShare) * (1 + preset.extraReward)`. Current preset IDs are normal, infested, outbreak, apocalypse and extinction; do not equate them with Easy/Normal/Hard or introduce a difficulty migration in an economy-only task.

### 3.2 Combo and Level declarations

| Existing combo threshold | Existing Gold multiplier |
|---:|---:|
| 10 | 1.10 |
| 25 | 1.25 |
| 50 | 1.50 |
| 100 | 2.00 |
| 250 | 3.00 |
| 500 | 5.00 |

The legacy ComboSystem accumulates a count and base Gold for the active combo, updates its expiry on kill, and settles bonus as `round(comboBase * (tierMultiplier - 1))`, or zero below the first tier. The current base timeout is 1.5 simulation seconds; passives can modify it. `balance.combo.maxGoldPerRun = 4500` limits cumulative **combo bonus** in `Game.settleCombo`, not the whole run wallet credit. Do not misinterpret this as a universal 4,500 Gold cap for Endless. Audit the final settlement order and any other currency limits separately.

The current `xpNeeded(level)` returns `round(12 * 1.23^(level-1))`. `Game.checkLevel()` uses the current level's threshold, subtracts it, increments Level, draws eligible unmaxed cards and enters LEVEL_UP. It checks again after a card is chosen, allowing remaining XP to trigger further choices. When all cards are maxed, the inspected implementation does not open a new choice. Existing passives can modify the initial XP, number of offers and first reroll. The target three-card direction and eligibility policy must be reconciled without discarding paid/earned progression. Exact future XP curve and exhaustion handling remain OPEN.

### 3.3 Current settlement and entitlement

`Profile.runRewards` calculates integer amounts:

```text
base    = max(0, floor(ledger.baseGold + 1e-8))
combo   = max(0, floor(ledger.comboGold + 1e-8))
victory = won ? max(0, floor((base + combo) * victoryRate + 1e-8)) : 0
total   = base + combo + victory
```

The currently declared base victory bonus is 20% plus a permanent modifier. This is not an approved new Campaign or Endless bonus. README and settlement code describe defeat crediting earned base/bonus without victory bonus; abandonment forfeits pending Gold. The owner has not finalized future defeat/quit entitlement (OI-011). Preserve the legacy behavior until the task explicitly changes it under an agreed policy.

`applySettlement` rejects a tainted ledger, wrong profile ID, incorrect next sequence number, already recorded run ID, invalid numeric fields, invalid difficulty and inconsistent skill counts. It updates wallet, lifetime Gold, settlement sequence, bounded receipts, statistics and Account XP in one transaction draft. The store owns actual persistence. A run ID is not a secure server-side anti-cheat token; local browser storage is not trusted competitive evidence.

`RunSession.settle` distinguishes idle, saving, saved, excluded and error. It keeps the ledger for retry after an error; practice/debug runs without legitimate leases are excluded. A completed animation is not proof of a committed payout. Do not bypass the lease, locks or receipt path to make UI totals appear faster.

### 3.4 Two persistent progression economies — critical design gap

Existing source includes both a Gold-funded Mutation Lab (README/test declarations: 25 nodes across five trees) and a distinct passive account with Account XP, earned Skill Points, maximum 45 points, prerequisites and mutually exclusive keystones. `Profile.ts` stores both `permanentUpgrades` and `passives`; `RunStats` combines both with temporary card ranks. `Account.ts` calculates account XP from time, kills, elites, boss, victory and difficulty. Source declares a minimum account reward of 1 for a valid settled run, subject to account XP cap.

This is not the same as the accepted design direction of a Gold-funded permanent tree that can eventually be completed. Neither deleting the second economy nor declaring it an approved permanent feature is safe. See section 10 for required reconciliation. Until resolved, preserve existing account XP, node allocations, purchased ranks and modifier behavior. Do not manufacture an exchange rate, re-award historical kills, or silently zero a profile.

## 4. Target economy and reward lifecycle

### 4.1 Distinct values

| Value | Scope | Meaning |
|---|---|---|
| Run XP | Current run | Progress toward next temporary Level; not spendable Gold |
| Level / card rank | Current run | Acquired temporary power; reset on next run |
| Base Gold earned | Current run | Sum of legitimate death/approved encounter grants before terminal settlement |
| Combo bonus | Current run | Additional earned amount under approved combo policy |
| Pending / projected Gold | Current run | Not yet committed; may change with policy or remaining combo |
| Credited Gold | Durable transaction receipt | Exact amount committed to wallet |
| Wallet Gold | Profile | Available balance for authorized permanent purchases |
| Content unlock | Profile | Eligibility flag, not spendable balance |
| Lifetime earned/spent | Profile | Historical accounting counters; not available balance |
| Legacy Account XP / points | Existing profile | Compatibility data pending an explicit migration decision |

Use explicit field names and units. Do not label `baseGold + comboGold` as wallet balance. A displayed projected payout must be identifiable as pending. Never expose a spend action against an unsettled run balance.

### 4.2 Reward source rules

- Normal kill: grant base configured Gold and XP once on the authoritative lethal transition. Repeated hit callbacks, death animations, pooled entity reuse and VFX must not issue grants.
- Elite kill: same death path with tier-specific base reward. Elite value should be recognizable and justified by rarity/durability/behavior. Exact values and whether an encounter bonus is added are OPEN.
- Boss kill: base kill reward plus any explicitly approved encounter bonus, distinguished by reward source. Do not count boss XP or Gold twice as both a kill and an implicit victory bonus. Campaign final boss may initiate clear; Endless boss kill is an encounter only.
- Child/summon: parent and legitimately activated children have independent entity IDs and definitions. Grant only for actual qualifying deaths; do not grant on spawn/despawn. Summon farming and any reward scaling require explicit design. No hidden reward suppression by renderer.
- Chain/secondary effect: the lethal source may affect statistics, combo and approved modifiers, but must not create another base kill reward. Use one combat event lineage.
- Mission/achievement: Gold reward associated with stable claim/goal ID and an approved repeatability rule. Collection rewards, if enabled, follow the same accounting contract. No claim from merely opening a screen.
- Act first clear: grant actual content eligibility exactly once. Extra Gold first-clear bonus is not established. Repeat clear follows ordinary payout rules, not repeated unlock rewards.

### 4.3 Proposed reward event contract

This is a conceptual mapping to existing systems, not a demand to introduce a new class hierarchy. Reuse Game, RunStats and RunSession if their contracts suffice.

```ts
// PROPOSED shape; adapt names to inspected runtime types.
type RewardReason = 'enemy-death' | 'combo-bonus' | 'encounter-bonus' |
  'terminal-bonus' | 'mission-claim' | 'collection-claim';
interface RunRewardEvent {
  eventId: string;
  runId: string;
  reason: RewardReason;
  sourceId: string;
  enemyInstanceId?: number;
  encounterId?: string;
  simulationTime: number;
  goldDelta: number;
  xpDelta: number;
}
```

A canonical death event key must be unique per run and actual entity lifetime. A combo bonus event is keyed to the completed combo, not to every threshold announcement. Encounter/claim IDs are scoped appropriately. Avoid retaining an unbounded set of every historical hit in Endless; use existing live entity lifecycle, transaction sequence and bounded/aggregated diagnostics where safe. Durable receipt deduplication must remain sufficient to reject old or replayed transactions even after a bounded recent-ID list rotates.

## 5. Reward modifiers and arithmetic

### 5.1 Calculation ownership

Enemy definitions own base rewards, RunStats or an audited shared calculator owns approved modifier application, Combat owns the valid death, Economy owns settlement policy, Save owns the durable transaction. UI never derives a second independent reward formula. Prefer a single explicit calculation sequence with named stages: base, reward modifier, combo, outcome, rounding/limits, settlement. This sequence is PROPOSED; current arithmetic remains authoritative until an approved migration.

For any new multiplier, document its input stage, additive/multiplicative bucket, scope, units, limits and rounding point. Decide whether it affects Gold, XP, both, combo base or encounter bonus. In particular, never apply difficulty reward again to a sum whose per-kill amounts already include difficulty. Do not multiply account XP, run XP and Gold by a common arbitrary modifier. Check whether a passive already supplies the same benefit.

### 5.2 Arithmetic illustration (legacy formula, not new configuration)

If a hypothetical finalized ledger has 101.8 base Gold, 30.4 combo Gold and a 20% victory rate, the observed `runRewards` floors base to 101 and combo to 30. A victory floors 131 × 0.20 to 26, giving 157 total; a defeat under existing semantics gives 131. If wallet was 500, victory receipt balance would be 657. No additional multiplier is applied to that credited total. These numbers illustrate existing rounding only; neither this reward size nor the victory rate is newly approved.

When inspecting a future balance proposal, compare full arithmetic traces, not just resulting totals. Include zero reward, fractional modifiers, exact boundaries, cap saturation and maximum supported value. Reject NaN, Infinity, negative grants where inappropriate, invalid IDs and arithmetic outside the profile's safe range. Preserve the existing documented rounding unless the change explicitly specifies a migration.

### 5.3 Combo rules

Combo and chain are different measurements. Chain is causally linked destruction; combo is consecutive qualifying kills under a timing rule. Existing combo bonus settles at combo expiry or finalization. Do not issue another bonus at each displayed tier. A larger combo may increase Gold without changing the number of base kills. Distinguish active combo estimated bonus from settled bonus in UI. The current cap, thresholds, duration and bonus curve are OPEN for the new modes. Endless must not inherit the old five-minute tuning silently.

## 6. Run XP and Level progression

Run XP exists only to fuel temporary choices. It is not an account currency and cannot purchase a permanent node. The existing threshold function is a measured baseline for future tuning, not the final difficulty curve.

- On legitimate reward, add configured run XP through the same progression path used by real kills. Do not add XP for a cosmetic particle, portal or reward animation.
- On threshold crossing, calculate the required XP for the old Level, subtract it once, increment Level, and present an eligible choice. Use the Card module for pool filters, rank caps and selection. Avoid concurrent modal creation from multiple deaths in one tick.
- Carry excess XP to subsequent thresholds rather than losing it arbitrarily. Existing code checks again after selection. Explicitly define whether further kills during a paused choice are prohibited; use Infection/Match Lifecycle as authority.
- If fewer than three choices are eligible, or all are exhausted, the Card module must specify fallback/continuation. Do not endlessly open an empty modal, create arbitrary new currency, or award an unapproved permanent bonus.
- New run starts with fresh temporary Level/XP/ranks and approved starting modifiers only. Preserve permanent Gold and unlocks. Existing starting-XP effects need compatibility review.
- XP per minute is a useful pacing metric, not an instruction to make all builds equally strong. Faster kills should create meaningful build growth. Check snowballing through actual playtest rather than automatically scaling enemy HP to match player XP.

## 7. Mode-specific entitlement and settlement

| Outcome | Established target | Existing / unresolved payout |
|---|---|---|
| Campaign final boss defeated | Act clear; first clear unlock once | Legacy victory bonus exists; new bonus value/policy OPEN |
| Campaign infection reaches 100% | Defeat; no Act clear | Legacy base+combo credited; target defeat entitlement OPEN |
| Endless boss defeated | Continue playing; no Act first clear | Encounter reward only unless separately approved; no terminal payout implied |
| Endless infection reaches 100% | Terminal survival result | Terminal payout and label OPEN; use approved result policy |
| Voluntary quit | End or abandon under lifecycle policy | README says pending Gold forfeited; final policy OPEN |
| Refresh/crash/tab closure | Recover only supported durable state | Interrupted settlement/active-run recovery policy OPEN |
| Debug/tainted or practice run | Preserve legitimate progression safeguards | Existing settlement excludes these runs; display exclusion honestly |

### 7.1 Exactly-once finalization contract

Conceptual sequence (PROPOSED integration of established integrity requirements):

1. Lifecycle establishes a single immutable outcome and stops further reward-generating gameplay. Resolve simultaneous boss death and Infection 100% through the lifecycle owner, not an economy-specific tie breaker.
2. Finalize legitimate pending combo/rewards under agreed rules. Freeze a run snapshot and ledger with stable run/profile IDs, mode/map/difficulty, result, actual counters and policy revision when required. Do not let presentation mutate the ledger.
3. Validate eligibility, finite arithmetic, sequence and prior receipt. Calculate entitlement once using the shared calculator. Include authorized first-clear unlocks and aggregated stats in the durable transaction or a recoverable idempotent protocol.
4. Commit through the Save owner. Mark saved only on confirmed write/receipt. If write fails, preserve the pending snapshot, show error and support the existing safe retry path. If write outcome is uncertain, reconcile actual storage before retry; do not blindly add the Gold again.
5. Present Victory/Defeat/Run Summary. Optional cinematic, skip, navigation and result redraw cannot alter settlement. If presentation appears while saving, show pending status; never claim success before confirmation.
6. On retry/new run, issue a distinct run identity, clear ephemeral reward counters, combo and XP. A stale callback must not mutate the new run or display an old receipt as the current result.

Persistence technology, atomicity/recovery strategy, backup behavior and run lease details belong to SAVE_SYSTEM. Current localStorage + Web Locks infrastructure should be audited and extended, not replaced casually. No secure online economy is claimed.

## 8. Permanent purchase and optional reward claims

Gold is committed profile currency. The Skill Tree owns the graph and cost curve. Existing Mutation Lab quotes buy 1/5/max through the registry; purchase verifies current rank/count/cost against a fresh quote, checks dependencies and deducts Gold in a transaction. Preserve that foundation where compatible.

Required purchase behavior: identify node by stable ID; check current profile revision, prerequisites, rank cap and wallet; calculate cost with the approved rounding; verify requested quantity; atomically update node and wallet (or use documented recoverable equivalent). On stale quote or concurrent purchase, reject/requote rather than charging the obsolete amount. A failed save must not leave a false UI level or spend. Show real available/locked/maxed states and actual remaining wallet. Buying permanent power affects subsequent runs under existing snapshot semantics; any mid-run application would be a separate decision.

Refund/respec is OPEN (OI-014). Do not assume refunds exist, calculate Gold compensation from current prices, reset tree nodes, or allow disconnected dependent allocations. A full-tree completion objective must be reconciled with existing exclusivity rules before modifying them.

Optional claim contract: objective owner determines completion from shared stats; economy validates claim ID, entitlement, repeatability and amount; save commits claim state and wallet update together. Repeated screen opens, duplicate taps or reload must not pay twice. A repeatable objective needs a stable cycle/instance ID; no default daily reset, attendance streak or expiring mission is approved. Preserve existing feature behavior if a claim system is not yet present; this document does not authorize implementing the mission catalog.

## 9. Player-facing economy and balance

HUD shows run Gold and Level/XP from authoritative runtime state, not independently incremented DOM counters. Distinguish pending reward from profile balance if both appear. Run Summary should show base/combo/approved bonus, final credited Gold, previous/new balance and save state. If excluded, say so. If result credits nothing under an authorized rule, explain without presenting it as a save error. If save fails, show pending/error rather than a falsely incremented wallet. Permanent tree screen may highlight an affordable node based on actual requirements and committed balance, not a forced spend prompt.

Higher difficulty should be economically worthwhile without making lower difficulty replay pointless. Measure comparable runs with base, intermediate and advanced permanent profiles, and representative Swipe, Chain, elemental and hybrid builds. Use recorded seeds, map, mode, time, reward policy and actual player input. Include successful and failed runs, not only best-case clears. Measure gross earned Gold/min, credited Gold/min, run XP/min, time to first affordable meaningful node, time/cost to complete the tree, distribution of rewards by source and outcome, and any cap saturation.

For the full-tree estimate, use the approved rank/cost catalog and reachable prerequisites. Simulate actual purchases and report cumulative Gold required, typical credited Gold/min and expected runs under explicitly stated assumptions. Avoid presenting example completion hours as a promise. Review extreme combo farming, repeated boss summons, rapid abandonment, low-difficulty speed clears and long Endless runs. Prefer transparent configured tuning over adaptive cancellation or undisclosed reward penalties. No paid currency, ad rewards, shop pricing or monetization changes are approved here.

## 10. Existing dual-tree migration — PROPOSED review gate

Do not execute a migration merely because the documents define one target direction. Inventory Gold Mutation Lab nodes/ranks, Account XP, Skill Points and allocations, exclusivity, costs, effects, difficulty prerequisites, UI routes, serialized profile fields, and version-1-to-version-2 migration. Record existing save fixtures and derived stats for representative profiles. Keep a backup and prove old saves can still be opened. Inspect `Profile.decodeProfile`, `legacyAccount`, `repairAllocation`, `ProfileStore.applyPassives` and current purchase logic before any schema change.

Prepare alternatives for owner approval, such as consolidating into a Gold tree with a defined preservation mapping, or retaining legacy progression during a staged transition. Alternatives are not approved designs. Compare preservation of previously paid Gold and allocated benefits, full-tree reachability, handling of mutually exclusive mechanics, difficulty unlocks, economy inflation, UI clarity, rollback and compatibility. Do not choose conversion ratios from thin air. Do not recompute Account XP from historical statistics if the profile already contains a valid account; that can double-credit progress.

Once a policy is approved, use a versioned, deterministic and idempotent migration with clear mapping of stable IDs. Preserve wallet and historical receipts; no duplicate compensation on reload. If data cannot be mapped safely, surface the blocker and preserve the original profile rather than overwriting it. Verify pre/post expected entitlements and actual combat stat snapshots. Test corrupted, future-version and mixed old/new profiles, partial writes, rollback and replay. Document any unavoidable behavior change and obtain approval before release. Do not remove legacy tests until the replacement policy is covered by equivalent regression tests.

## 11. Acceptance test matrix — not executed

Run relevant cases against the actual runtime and chosen policy. For OPEN items, establish the expected result before implementation; these tests do not choose a policy.

| Test ID | Scenario | Expected evidence | Requirement |
|---|---|---|---|
| ECO-T01 | Single legitimate normal kill | Configured Gold and XP credited to run once | R01–02 |
| ECO-T02 | Two attacks kill same entity in same step | One kill, one XP/Gold grant | R02 |
| ECO-T03 | Chain, skill and DOT overlap | Valid death attribution; no duplicate base reward | R02, R11 |
| ECO-T04 | Portal, despawn or cosmetic death | No unauthorized reward | R02 |
| ECO-T05 | Parent splits; children killed later | Separate legitimate instance accounting | R02–03 |
| ECO-T06 | Elite versus comparable normal | Approved higher base reward; tier identity not inferred from skin | R03 |
| ECO-T07 | Campaign and Endless same enemy definition | Shared base rewards; only approved modifiers differ | R04 |
| ECO-T08 | Boss killed in Endless twice in separate encounters | Two distinct valid encounter credits; run continues; no Act unlock replay | R03, R06 |
| ECO-T09 | Campaign first clear and replay | Unlock once; repeat payout follows policy | R06, R11 |
| ECO-T10 | Difficulty reward modifier | Exactly one application at documented stage | R04, R13 |
| ECO-T11 | Combo below first tier | No bonus under configured legacy/approved policy | R05 |
| ECO-T12 | Combo passes multiple thresholds | One final bonus, not sum of UI announcements | R05, R11 |
| ECO-T13 | Terminal while combo active | Final combo processed once; total reconciles | R05–06 |
| ECO-T14 | Bonus cap reached | Only designated bonus component capped; no accidental total cap | R05, R13 |
| ECO-T15 | Fractional rewards and exact boundaries | Shared rounding; UI and receipt identical | R05, R14 |
| ECO-T16 | XP exactly reaches threshold | One Level increment and valid selection | R07 |
| ECO-T17 | XP exceeds multiple thresholds | Carry remainder, no lost or duplicate choices | R07 |
| ECO-T18 | All cards maxed / no eligible card | Approved continuation; no empty-modal loop | R07 |
| ECO-T19 | New run | Temporary XP/Level/ranks reset, committed profile preserved | R01, R07 |
| ECO-T20 | Campaign Victory | Exact authorized payout and clear receipt | R06, R11 |
| ECO-T21 | Campaign Defeat / Endless loss | Approved entitlement; no first-clear reward | R06 |
| ECO-T22 | Quit, crash or refresh | Policy-specific outcome; committed wallet never silently erased | R06, R12 |
| ECO-T23 | Debug/tainted/practice run | Excluded from legitimate settlement as intended | R11, R14 |
| ECO-T24 | Repeated settlement or result redraw | Same receipt/rejection, no extra wallet or counters | R11 |
| ECO-T25 | Storage failure, then retry | Real error state, one successful commit at most | R11, R14 |
| ECO-T26 | Commit succeeds but callback interrupted | Reconcile receipt before retry; no double payout | R11 |
| ECO-T27 | Stale result callback after new run | No mutation of new run's ledger or UI | R11, R14 |
| ECO-T28 | Valid permanent purchase | Exact deduction and rank update persist together | R08 |
| ECO-T29 | Insufficient Gold, max rank or missing prerequisite | No mutation/deduction | R08 |
| ECO-T30 | Concurrent purchase, stale quote, changed price | Requote/reject safely, no overspend | R08 |
| ECO-T31 | Full-tree reachability and completion-cost audit | Every intended node reachable under approved target policy | R09 |
| ECO-T32 | Mission or collection claim repeated/reloaded | One authorized claim receipt and Gold grant | R10–11 |
| ECO-T33 | Invalid or huge reward / malformed ledger | Rejected or explicit approved limit; no partial mutation | R05, R11 |
| ECO-T34 | Old profile with both permanent systems | Approved mapping preserves entitlements, wallet and valid progress | R12 |
| ECO-T35 | Migration replay, corrupt and future save | Idempotent mapping or safe refusal; original retained | R12 |
| ECO-T36 | Same seeded difficulty across base/advanced profiles | Measured earned power and reward pacing; no adaptive cancellation | R13 |
| ECO-T37 | Long Endless run with many encounters | No unbounded reward bookkeeping or settlement corruption | R11, R13 |
| ECO-T38 | Run Summary and wallet after reload | Base, bonus, total and balance match committed receipt | R14 |

## 12. Unresolved decisions and safe behavior

| Open item | Required decision | Safe behavior until resolved |
|---|---|---|
| OI-011 | Defeat, quit, refresh/crash and interrupted payout | Preserve observed legacy policy; protect committed Gold |
| OI-012 | Base rewards, XP curve, combo bonus/cap, difficulty and replay payout | Preserve source values; isolate experiments and measure |
| OI-013–014 | Tree costs, full completion, legacy points/exclusivity, refunds | No migration or reset; prepare approval alternatives |
| OI-015 | Difficulty naming, scaling and reward rates | Do not map legacy IDs to new tiers automatically |
| OI-029–030 | Mission and collection threshold/claim/reward policy | Do not invent amounts or extra combat progression |
| OI-035–036 | Save/migration and statistics definitions | Use existing receipt/profile infrastructure; validate actual data |
| OI-042 | Monetization | No ad rewards, premium currencies or new shop economy |

## 13. Codex handoff and definition of done

Identify ECO requirement IDs in the task, affected owner files and source revision. Record the existing reward flow and exact policy before editing, including rounding and modifier application. Make a scoped change; preserve unrelated code, profiles, existing legitimate-run protections and approved assets. Run relevant existing unit tests (`npm test`), E2E (`npm run test:e2e`), build (`npm run build`) and balance scripts (`npm run balance`, `npm run balance:passives`) when applicable; discover current commands first. Include test environment, actual results and any unexecuted cases. For economy changes, provide at least one trace from a legitimate kill to the displayed/committed receipt and a save reload; for migration, include before/after fixture mapping and rollback behavior. Do not report verified balance or full-tree completion based solely on declarations. Independent QA must reproduce critical entitlement and duplicate-payment cases. Use [QA_STANDARD](../engineering/QA_STANDARD.md) and update decisions only after explicit approval.

### Document revision history

- 0.2.0 (2026-12-11): Initial modular economy specification; source inspection of legacy reward calculation, death processing, XP/offer logic and baseline persistence/passive systems. No runtime changes, commits, payouts or numerical tuning performed.
