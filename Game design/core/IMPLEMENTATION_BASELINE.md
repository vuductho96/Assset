# ZOOMBURST — Implementation Baseline and Design Gap Audit

| Metadata | Value |
|---|---|
| Document ID | IBL-001 |
| Version | 0.2.0 |
| Audit date | 2026-12-11 |
| Language | English |
| Runtime repository | [vuductho96/ZoomBurst](https://github.com/vuductho96/ZoomBurst) |
| Inspected branch | main |
| Inspected revision | [c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb](https://github.com/vuductho96/ZoomBurst/commit/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb) |
| Design repository destination | vuductho96/Assset/ZOOMBURST_DESIGN |
| Evidence level | Source inspection only; no runtime execution |
| Authority | Observed implementation, not new design approval |
| Related documents | [GAME_DESIGN](../GAME_DESIGN.md), [AGENTS](../AGENTS.md), [INDEX](../INDEX.md), [DECISIONS](DECISIONS.md), [OPEN_ITEMS](OPEN_ITEMS.md) |
| Related requirements | DD-032–033; OI-038; subsystem decisions referenced below |

## 1. Purpose and boundaries

This baseline prevents a coding agent from treating the new design vault as a greenfield specification. The runtime already contains substantial combat, progression, persistence, rendering, input, spawn, audio, voice and QA infrastructure. A task should extend or adapt the appropriate existing owner rather than create a second competing implementation.

The audit resolved the `main` head to the revision above, listed the tracked source/test tree (the returned tree was not truncated), and inspected selected files at that pinned revision through the GitHub connection. This was not an exhaustive line-by-line audit. No local working tree, unpublished change, actual visual asset, browser session, save file or performance measurement was examined. The asset repository is separate from the runtime repository. No Git write or runtime change was performed.

### Evidence vocabulary

| Label | Meaning |
|---|---|
| OBSERVED | Relevant declaration, control flow or data structure directly read at the pinned revision. |
| PATH-ONLY | File existence established by repository tree; its full behavior has not been examined. |
| DOCUMENTED | Behavior asserted by the runtime README or documentation; not independently tested here. |
| GAP | Observed implementation differs from an established design direction. |
| UNCONFIRMED | Inspected evidence does not establish whether a feature exists elsewhere or works at runtime. |
| VERIFIED | Requires actual execution and recorded expected/actual results. None assigned in this audit. |

A source declaration is evidence of a declaration, not a successful in-game outcome. A test case's presence is evidence of intended coverage, not a passing result. A filename is not proof that a feature is complete. Recheck all relevant paths against the current working revision before coding; this document must not be used as a live mirror of the repository.

## 2. Runtime architecture and entry points

The package declares TypeScript, Vite, Vitest and Playwright. The README describes a single-player Canvas 2D incremental roguelite, with offline shell caching and optional browser speech recognition. The current README/package use the spelling ZOMBURST/zomburst; the design vault uses ZOOMBURST. This is an observed naming difference, not authorization to rename package IDs, storage keys, assets or deployments.

| Owner | Existing runtime paths | Evidence / responsibility |
|---|---|---|
| Application orchestration | `src/main.ts` | OBSERVED: profile/session wiring, UI routing, run start, HUD, result settlement, settings and combat announcements. |
| Simulation | `src/core/Game.ts`, `src/core/rules.ts`, `src/core/GameLoop.ts` | OBSERVED: game state, combat, level-up, timer, infection, spawn integration, fixed-step frame loop. |
| Combat events | `src/core/CombatEvent.ts`, `src/core/PassiveCombat.ts`, `src/core/EventQueue.ts` | OBSERVED first two: event lineage, target sets, bounded procs and passive effects; queue PATH-ONLY except integration references. |
| Input | `src/input/PointerInput.ts` | PATH-ONLY; inspect coordinate mapping and release/cancellation before changing input. |
| Balance and difficulty | `src/config/balance.ts`, `src/config/difficulty.ts`, `src/progression/Difficulty.ts` | OBSERVED: stats, presets, unlock conditions and modifiers. |
| Gold mutation upgrades | `src/config/permanent.ts`, `src/progression/UpgradeRegistry.ts` | Config inspected; registry present and previously inspected in discussion. Refresh full registry at task start. |
| Account passive tree | `src/config/passiveTree.ts`, `src/config/passiveBalance.ts`, `src/progression/passive/Account.ts`, `src/progression/passive/Allocation.ts`, `src/progression/passive/Modifiers.ts` | OBSERVED graph, account progression, cap, allocation/exclusivity and modifier integration; Modifiers.ts full implementation PATH-ONLY. |
| Shared derived stats | `src/progression/RunStats.ts` | OBSERVED: combines existing permanent upgrades, passives, in-run ranks and selected difficulty. |
| Skills | `src/config/skills.ts`, `src/skills/SkillManager.ts`, `src/skills/SkillTargeting.ts` | Config OBSERVED; manager/targeting PATH-ONLY with integration references. |
| Arena and spawn | `src/spawn/SpawnDirector.ts`, `src/spawn/ArenaMap.ts`, `src/spawn/cathedral.json`, `src/spawn/portalTiming.json` | Director OBSERVED; map and JSON PATH-ONLY. |
| Persistence and settlement | `src/persistence/ProfileStore.ts`, `src/progression/Profile.ts`, `src/progression/RunSession.ts` | OBSERVED: versioned profile, transactions, validation, backup, run lease and settlement. |
| Rendering and VFX | `src/rendering/CanvasRenderer.ts`, `src/rendering/AtlasShader.ts`, `src/rendering/CombatLayers.ts`, `src/rendering/VfxManager.ts`, `src/config/vfx.ts` | PATH-ONLY; integration in main/game inspected. Do not assume measured efficiency or final art. |
| Presentation | `src/ui/upgradeCards.ts`, `src/ui/ProgressionViews.ts`, `src/ui/PassiveTreeView.ts`, `src/ui/SkillHud.ts`, `src/ui/presentation.css` | Card renderer OBSERVED; other UI files PATH-ONLY with main references. |
| Voice and audio | `src/voice/VoiceManager.ts`, `src/voice/VoiceCommandRouter.ts`, `src/voice/WebSpeechProvider.ts`, `src/audio/AudioManager.ts`, `src/config/voice.ts` | PATH-ONLY; README and skill configuration document current inputs; actual recognition/audio quality untested. |
| Engineering tools | `src/ui/BalanceLab.ts`, `src/ui/SpawnMapEditor.ts`, `src/ui/VfxPreview.ts`, `src/ui/debug.ts`, `src/progression/passive/BalanceScenarios.ts` | PATH-ONLY; inspect and reuse tooling when appropriate. |

All paths in this table are runtime-relative, not design-vault paths. The links and file names refer to the pinned audit revision. Do not import code from the design repository or create duplicate modules simply because the design file has a different name.

## 3. Observed combat and current match lifecycle

### IBL-01 — Timed single-arena lifecycle versus target modes

Evidence: `src/core/rules.ts`, `src/core/Game.ts` (start/reset, finish and tick), `src/config/balance.ts`, `src/spawn/SpawnDirector.ts`.

Current state type: `MAIN_MENU`, `PLAYING`, `PAUSED`, `LEVEL_UP`, `VICTORY`, `GAME_OVER`, `RESULTS`. The transition table already constrains valid navigation. `Game.start` constructs a new RunStats snapshot; reset clears ranks, run counters, boss flags and passive state. The present balance declares `duration: 300` seconds and `boss.finalSeconds: 10`. The boss is named Cathedral Overlord and the director attempts one boss spawn in the final window, suspending ordinary spawn rate in that window. The inspected terminal check in Game.ts ends on Infection >= 100 or the time limit, with success requiring Infection < 100 and `bossDefeated`.

**Gap (DD-005–008):** the approved target has Campaign Acts ending on final boss defeat and an Endless mode continuing after random unlocked bosses. The inspected runtime is a timed, single-boss flow. Neither a complete Campaign unlock graph nor an Endless boss pool is established by these inspected sources. Do not claim they are absent from all unpublished work; audit the current branch before adding them.

**Safe extension:** retain the state transition guards, cleanup, simulation clock and settlement contracts. Introduce mode-specific encounter and terminal policy through the existing Game/SpawnDirector owners. Decouple single-run `bossSpawned`/`bossDefeated` booleans from repeatable encounters with explicit compatibility handling. Do not merely set duration to Infinity: boss scheduling, ending conditions, result UI and records all depend on time. Keep OI-007–010 unresolved parameters explicit.

### IBL-02 — Existing Infection formula

Evidence: `src/core/rules.ts` function `infectionRate`; `src/core/Game.ts` tick; `src/progression/RunStats.ts` getter `infectionGrowth`.

Current formula, transcribed as a historical source observation:

```text
ratio = population / cap
pressure = max(0, (ratio - safe) / (1 - safe))
rate = (ratio > safe
        ? growth * pressure^2
        : -decay * (1 - ratio / safe))
       + blockedRate * blocked
```

The current config uses `safe=0.25`, `growth=7.5`, `decay=2.3`, `blocked=0.16`, warnings at 30 and 65. Game applies the run's infection-growth modifier to positive rates and clamps Infection into 0–100. Thus recovery exists in the inspected code; the target design does not yet lock a new recovery or weighting formula. Do not confuse this with a cumulative count of all enemies ever spawned.

**Preserve:** existing formula until the Infection task explicitly changes it. Review hidden enemies, boss weighting, blocked spawn rate, pause behavior and simultaneous end conditions before tuning OI-004–005. Document any deliberate deviation and add tests at boundary values.

### IBL-03 — Combat and feedback foundations

`balance.ts` declares base cursor radius 24, damage 1, interval 0.1 s and minimum interval 0.034 s; blast radius 35, damage 1, chance 0.7 and delay 0.08 s. These are current config values, not future production targets. `RunStats` derives field radius, damage, pulse interval, explosion radius/damage, chain chance, gold/XP, cooldowns and other modifiers.

`CombatEvent.ts` exposes root IDs, source IDs, skill identifiers, depth, remaining proc budget and a target set. The `hit` method rejects a previously recorded target within the same context and exposes an optional observer. `Game.ts` routes direct damage, explosions, passive effects and boss healing interruption. `PassiveCombat.ts` contains actual traces for additional lines, echo, split, trail and other conditional effects. Inspect and reuse those paths before adding new swipe geometry or another event bus.

`GameLoop.ts` uses requestAnimationFrame, a fixed simulation step of 1/60 s, clamped interval 0.1 s and a shared frame event budget from config (85). A moving average frame time/FPS is calculated. This does not prove 60 FPS or adequate input latency on any particular device.

**Safe extension (DD-002–004, DD-022, DD-030):** separate UI/visual response from damage events, preserve event and death accounting, test fast pointer movement and repeated input. A swipe pass is not the same unit as a pulse; benchmark the Hard 2–3-swipe target under defined input conditions. Do not copy example HP or damage values from design conversation into balance.ts.

## 4. Enemy, spawn, boss and difficulty inventory

### IBL-04 — Generic enemy types and current boss

`src/config/balance.ts` declares four generic statistical types. The inspected `Game.spawn` uses the type's configured HP and the boss configuration for boss skin; no Hard HP multiplier appears in that initialization.

| Type | Base HP | Speed | Gold | XP | Weight |
|---|---:|---:|---:|---:|---:|
| normal | 1 | 35 | 1 | 1 | 65 |
| runner | 1 | 85 | 2 | 2 | 20 |
| tank | 5 | 18 | 5 | 4 | 12 |
| exploder | 2 | 28 | 3 | 3 | 16 |

Units and rendering scale must be checked in the runtime. Weights are not direct percentages. Other code transforms spawn selection. Boss configuration declares HP 72, radius 41, speed 22, Gold 60, XP 20, heal duration 1.05 and heal fraction 0.2. `Game.damage` can interrupt healing and sets `bossDefeated` on boss death; non-normal non-boss deaths increment `eliteKills`.

`SpawnDirector` already has portal states, formation selection, valid ground/boss zone checks, occupancy checks, pending counts and spawn retries. It derives elite probability from generic type weights and difficulty elite adjustment. Preserve these systems when migrating toward distinct Normal/Elite/Boss definitions. A skin, statistical type and behavior tag are not automatically the same thing.

**Gap (DD-013–016):** the desired themed pack/behavior registry and named bosses The Infestation King and The Abyssal Burrower need explicit content integration and asset validation. Generic non-normal types currently count as elite in the inspected death path; this is not necessarily the approved Normal/Elite taxonomy. Do not assume existing skins or all generated art are integrated; the asset registry and animation clips were not inspected. Do not change elite rewards or roster blindly.

### IBL-05 — Difficulty identities and dependence on upgrades

Source: `src/config/difficulty.ts` and `src/progression/Difficulty.ts`.

| Current ID | Display | Spawn bonus | Density | Elite increment | Risk |
|---|---|---:|---:|---:|---:|
| normal | Normal | 0 | 0 | 0 | 1.00 |
| infested | Infested | 0.25 | 0 | 0.01 | 1.08 |
| outbreak | Outbreak | 0.50 | 0.15 | 0.04 | 1.16 |
| apocalypse | Apocalypse | 1.00 | 0.30 | 0.10 | 1.30 |
| extinction | Extinction | 2.00 | 0.30 | 0.10 | 1.50 |

Current difficulty unlocks are tied to permanent horde nodes H01/H02/H03 and H05. `difficultyFor` computes `spawnMultiplier`, required ranks, missing prerequisites, reward multiplier and, for Extinction, density/elite values that can depend on aggregate horde modifiers. `selectedDifficulty` falls back to Normal if requested tier is not unlocked.

**Gap / caution (DD-011–012):** target difficulty concept uses Easy/Normal/Hard language and ordinary enemies requiring about 2–3 base swipes at Hard. The current IDs differ and base normal HP is 1. Do not automatically map Infested or Outbreak to Hard. Existing Extinction density/elite dependence on purchased modifiers must be reviewed against the approved principle of not negating earned power. The design explicitly rejects player-power-based enemy HP scaling; it does not automatically authorize removing all existing opt-in horde progression. Preserve existing IDs, unlocks and progression until a migration is approved. Gold/min and comparable encounter tests are required.

## 5. Progression audit — two permanent systems already coexist

### IBL-06 — Gold-based Mutation Lab

`src/config/permanent.ts`, `src/progression/UpgradeRegistry.ts`, `src/persistence/ProfileStore.ts`, `src/progression/RunStats.ts`. README and unit test declarations describe 25 nodes across five prerequisite trees. The ProfileStore purchase path reads the registry, requotes the expected count/cost, updates purchased level and deducts Gold. RunStats applies aggregate modifiers at run start; temporary card ranks are separate. This is a functioning source architecture to inspect before replacement, not verified gameplay.

### IBL-07 — Account XP and separate passive Skill Points

`src/progression/passive/Account.ts` defines `PassiveAccount {level, xp, earnedPoints, allocated}` and derives points from account level. `passiveBalance.maxPoints` is 45. Settlement applies account XP derived from time, kills, elites, boss, victory and difficulty. `Allocation.ts` enforces connected paths, prerequisites, point budget and mutually exclusive keystones; validates and repairs allocation, and checks refundable paths. Profile stores both `permanentUpgrades` and `passives`; `main.ts` starts a run with both Gold-upgrade ranks and a compiled passive snapshot.

**High-priority gap (DD-009–010, OI-012–014):** target design says Gold purchases the permanent Skill Tree and long-term goal is to complete the entire tree. Current code includes a distinct account-level/point-budget tree with exclusive keystones, alongside Gold-funded Mutation Lab. The point cap and exclusivity are not equivalent to unrestricted completion. Do not silently keep two competing advancement economies as final design, and do not immediately delete either system, change IDs or zero Account XP.

**Required reconciliation proposal before a migration:**
1. Inventory all permanent nodes, passives, effect IDs, dependencies, difficulty prerequisites and affected UI.
2. Explain whether Gold and Account XP are retained, unified or migrated; show how full-tree completion and exclusive mechanics would work.
3. Design a reversible, versioned mapping of previously purchased levels and allocated passives, including existing wallet, account progress and refunds. Do not invent exchange rates or compensation.
4. Verify derived stats before/after on old profile fixtures; validate no unintended loss of progression or double spending.
5. Obtain owner approval of the policy before implementing migration. Preserve original saves and backups. This baseline does not choose the migration.

### IBL-08 — Roguelite catalog and offer behavior

Current `balance.ts` contains 18 declarations. Stable IDs are critical; several current rarity assignments differ from the approved functional taxonomy. `Game.ts` filters the candidate pool by current rank < max, draws offers and validates selection. In the inspected initial pool filter, no Campaign-unlock check is present. `RunStats.cardCount` is `3 + this.p.choices`; thus the current passive tree can affect offer count. Card renderer displays actual offers, names, rarity, rank transition, description, Reroll and View Build.

| ID | Existing label | Rarity | Max rank |
|---|---|---|---:|
| radius | Cursor Expansion | Common | 8 |
| power | Destruction Power | Common | 6 |
| rapid | Rapid Pulse | Common | 9 |
| blastRadius | Mega Blast | Common | 8 |
| blastPower | Blast Power | Rare | 6 |
| chain | Chain Master | Rare | 3 |
| critical | Critical Blast | Rare | 5 |
| double | Double Detonation | Rare | 5 |
| lightning | Lightning Chain | Epic | 4 |
| toxic | Toxic Cloud | Epic | 5 |
| gravity | Gravity Well | Epic | 4 |
| fire | Fire Trail | Epic | 4 |
| arcaneHaste | Arcane Haste | Rare | 8 |
| meteorExpansion | Meteor Expansion | Rare | 4 |
| meteorOverload | Meteor Overload | Common | 4 |
| thunderCascade | Thunder Cascade | Rare | 4 |
| superconductor | Superconductor | Common | 4 |
| absoluteZero | Absolute Zero | Epic | 4 |

Count: 6 Common, 7 Rare, 5 Epic. No Legendary declaration in this catalog.

**Gap (DD-006, DD-017–020):** functional family labels, Common damage / Rare reach-propagation / Epic cooldown-special, beginner hints, milestones and Campaign eligibility need reconciliation. Do not create duplicate `toxicGas` mechanics simply because the current label is Toxic Cloud. Decide legacy entitlement for already-available toxic before gating it behind Act II. Inspect `choices` and reroll passives before imposing exactly three options; preserve existing progress and seek resolution rather than secretly disabling nodes. Some RunStats getters reference the upgrade array by positional index: do not reorder catalog without updating consumers and tests. A full new card catalog is not approved by this baseline.

## 6. Special skills and elemental interactions

### IBL-09 — Existing skill configuration

| Skill ID | Input key | Base cooldown / minimum (s) | Other declared values |
|---|---|---|---|
| meteor | 1 | 15 / 7 | radius 120, damage 12, duration 0.45 s |
| thunder | 2 | 12 / 6 | radius 100, damage 5, targets 20, duration 0.8 s |
| freeze | 3 | 20 / 10 | arena targeting, damage 0, duration 3 s |

The config supports keyboard/button/voice input and English/Vietnamese aliases. README documents opt-in microphone, suspension on pause and upgrade selection, and offline keyboard/button alternatives. Voice recognition runtime and browser permissions were not tested. Preserve regular Voice Casting; the separate Ultimate design is deferred.

### IBL-10 — Existing passive effects overlap proposed synergy

`PassiveCombat.ts` implements conditional frozen-death area damage and other death effects, Meteor burn handling, gravity collapse and zone damage scaling. `CombatEvent.ts` already names attack sources including combustion, pandemic, contagion and relay. The passive config already contains caps for secondary depth, new procs, chain depth, targets and zones. Unit test names describe Combustion, Shatter, Contagion, Pandemic, Void implosion, Thunder bounces and chain relay.

**Important distinction:** existing names/effects do not prove that the precise proposed Fire + Toxic Gas cloud ignition, Freeze + Explosion or Thunder + Chain Reaction rules exist as approved. Existing Shatter has conditions based on passive stats/mechanics, and the target special reaction may require a different trigger. Inspect exact source and test behaviors rather than duplicating `Combustion` or creating an independent proc queue. Natural Gravity + Meteor may already arise from normal geometry; avoid adding a fabricated damage bonus.

**Safe extension (DD-021, OI-021):** map each target reaction to existing source events, conditions, ownership, visual and caps. Reuse event lineage; distinguish passive-triggered mechanics from automatic cross-element reactions. Resolve cloud consumption, damage attribution and repeat rules before changing semantics. No infinite loop or duplicate death reward.

## 7. Persistence, result settlement and statistics

### IBL-11 — Existing profile and transaction infrastructure

`Profile.ts` declares PROFILE_VERSION = 2; decode accepts versions 1 and 2 with validation, and rejects future/corrupt data. Version 1 can initialize passive progression from legacy statistics. Profile contains wallet, permanent upgrades, passives, progression, statistics, settings and settled run IDs/number. `ProfileStore.ts` defines primary `zomburst.profile` and backup `zomburst.profile.backup`, loads browser storage and uses Web Locks in write paths. It validates purchases and difficulty selection. README documents Export Profile, import/reset confirmation and read-only practice when safe writes unavailable.

`RunSession` claims a run lease, builds a RunLedger and attempts settlement. Debug-tainted and practice runs are excluded. Repeated settlement is guarded by status; Profile's applySettlement checks profile ID, sequential run number, recent receipt IDs and validity. Main has a result saving status and a leave-without-saving confirmation path. This is important existing infrastructure; don't replace it with a second localStorage record or independent Gold counter.

### IBL-12 — Existing payout and records policy

README explicitly documents defeat settling earned Gold, victory percentage bonus, and abandonment forfeiting pending Gold. `permanent.ts` declares base victory bonus 0.20, recent receipts 24. Tests include defeat settlement and rejection of ineligible ledgers. This is current source/documentation behavior, not confirmation that the owner approved the future defeat/quit policy (OI-011). Preserve it absent an authorized change.

RunSession currently records base/combo Gold, victory rate, difficulty, kills, elite kills, boss boolean, best combo, longest chain, time and skill casts including voice. Current Profile settlement aggregates account XP and Gold. CombatEvents records aggregate hits/damage/procs and exposes an observer. The complete target of map/mode-specific records, per-source damage breakdown, immutable rich run history, multiple bosses per Endless run, missions, bestiary and unlock tracking is not established by this selected audit.

**Migration guard:** `boss: boolean` is not an adequate count for repeating Endless bosses. Do not reinterpret historical false/true as a detailed encounter history. Extend schema with explicit defaults and unknown historical data where necessary. Preserve already-settled receipts and save compatibility. New UI must read a single authoritative finalized snapshot, not create new rewards on rendering. Verify repeated result rendering, refresh, multiple tabs, recovery after failed write and old profiles.

## 8. Presentation, art and performance observations

### IBL-13 — Existing UI and feedback

`main.ts` renders current results with Victory/Overrun/Time Up, boss information, settlement and temporary upgrade summary. It also updates boss HP/arrival panel and Infection labels; combat announcements include Boss Slain, Boss Incoming, Boss Healing and Healing Interrupted. `upgradeCards.ts` already provides rank transition, rarity, current descriptions, reroll and build controls. PassiveTreeView, progression UI, skill HUD and presentation styles are present in the tree.

Do not interpret the new design's wireframes as a mandate to replace these components. Inspect actual screen renders, screenshots and approved art first. Current display name, visual polish, first-time onboarding, menu completeness, Victory/Defeat sequence and mobile layout remain UNCONFIRMED. No asset file paths are certified by this audit. The approved above-HUD web overlay for the Act II boss must be implemented and tested explicitly if not already present.

### IBL-14 — Performance infrastructure and measurement limits

`balance.ts` declares current population cap 500 and stressCap 1000. SpawnDirector uses capacity checks and a portal pool. CombatEvent lineage and passive config include bounded budgets. GameLoop fixed-step and frame timing described in IBL-03 are existing foundations. Rendering, shader, layer and VFX manager modules are present; their pooling, batching, memory behavior and actual performance were not audited end to end.

Do not interpret cap or stressCap as measured throughput, or substitute 2,000 as a production cap. Before changing limits, run a reproducible baseline with identical browser/device/resolution, seed, input, population and active effects. Measure frame-time distribution, input responsiveness, queue depth, dropped/deferred work, memory and cleanup. Reducing cosmetic particles is acceptable within design scope; reducing actual damage or silently removing living enemies to improve FPS is not.

## 9. Build and test entry points

From the inspected `package.json` and README (Node.js 20+ recommended by README):

```sh
npm install
npm run dev
npm run build
npm run preview
npm test
npm run test:e2e
npm run balance
npm run balance:passives
```

`npm run build` invokes `tsc --noEmit && vite build`; `npm test` invokes Vitest under `tests/unit`; `npm run test:e2e` invokes Playwright. Balance scripts are `scripts/balance.ts` and `scripts/passive-balance.ts` as declared by package.json. Check current dependency lockfile and repository instructions before install; prefer the project's existing reproducible setup. Do not run installs or tests on the asset repository.

| Test path | Evidence from audit |
|---|---|
| `tests/unit/progression.test.ts` | Read test declarations: registry validation, purchase quotation, modifier separation, direct cursor/explosion/skill behavior, rank reset, difficulty, Gold settlement, legacy and malformed save checks. |
| `tests/unit/passive-tree.test.ts` | Read test declarations: graph/budget/exclusivity/refund, migration, account XP, passive effects, bounded proc behavior and benchmark scenarios. |
| `tests/unit/game.test.ts`, `skills.test.ts`, `spawn.test.ts`, `voice.test.ts` | PATH-ONLY; inspect contents before asserting coverage. |
| `tests/e2e/game.spec.ts`, `phase02.spec.ts`, `phase03.spec.ts`, `phase5.spec.ts`, `passive-tree.spec.ts`, `spawn.spec.ts`, `vfx.spec.ts` | PATH-ONLY; test execution and current pass/fail status unknown. |

None of these commands were executed for this baseline. Test presence must not be reported as test success. Existing test names may describe old requirements; if an approved design changes them, update tests deliberately and retain unaffected regressions. Do not delete tests merely to pass a build.

## 10. Gap register and task routing

These are audit findings, not a mandate to implement all changes at once.

| Gap ID | Finding | Priority recommendation | Owning design module |
|---|---|---|---|
| BG-01 | Timed single boss vs Campaign/Endless lifecycle and random boss eligibility | High | `modes/CAMPAIGN.md`, `modes/ENDLESS.md`, `bosses/BOSS_SYSTEM.md` |
| BG-02 | Gold Mutation Lab plus separate capped/exclusive Account XP passive tree vs full Gold-funded completion | Critical before schema/tree refactor | `progression/PERMANENT_SKILL_TREE.md`, `progression/ECONOMY.md`, `data/SAVE_SYSTEM.md` |
| BG-03 | Existing difficulty IDs, prerequisite model and no observed normal HP scaling at spawn vs proposed Hard rule | High | `balance/DIFFICULTY.md` |
| BG-04 | Existing 18 card definitions, positional index dependencies, extra choices and Toxic Cloud eligibility vs new taxonomy | High | `progression/ROGUELITE_CARDS.md`, `progression/CARD_UNLOCK.md`, `ui/CARD_UI.md` |
| BG-05 | Existing conditional elemental/passive effects overlap target synergy; exact reaction triggers unconfirmed | High | `progression/BUILD_SYNERGY.md`, `gameplay/COMBAT.md` |
| BG-06 | Generic enemy tier accounting, one boss identity vs target shared themed packs/unique Elites | High | `enemies/ENEMY_SYSTEM.md`, `enemies/ENEMY_PACKS.md`, `enemies/ELITE_SYSTEM.md` |
| BG-07 | Settlement schema and records cover existing run model; multi-boss/mode/map and richer stats need reconciliation | Critical before persistence changes | `data/STAT_TRACKING.md`, `data/SAVE_SYSTEM.md`, `records/RECORDS_AND_HISTORY.md` |
| BG-08 | Visual references and asset mapping not verified; UI source exists | High before art integration | `assets/ART_AND_ASSET_STANDARD.md`, applicable `ui/` module |
| BG-09 | Existing fixed-step, proc budgets and stress caps; no measured performance results | High before capacity optimization | `engineering/PERFORMANCE.md` |
| BG-10 | Existing defeat/abandon payout differs in authority from still-open future policy | High before result changes | `progression/ECONOMY.md`, `ui/MATCH_END_AND_SUMMARY.md` |
| BG-11 | ZOMBURST runtime naming vs ZOOMBURST design naming | Low unless branding task | `ui/UI_DESIGN_SYSTEM.md`, `data/SAVE_SYSTEM.md` |

Priority is a recommendation based on dependency and regression risk, not an owner-approved roadmap. Do not mark any item resolved until its required behavior and migration decision are documented.

## 11. Codex pre-change audit checklist

- [ ] Record actual runtime repository, branch, commit and working tree status; preserve unrelated local changes.
- [ ] Read AGENTS, INDEX route, relevant Decision and Open Item IDs and the owning subsystem specification.
- [ ] Reopen source at the actual revision; verify whether baseline paths and behavior are still current.
- [ ] Trace the existing owner from config to simulation, rendering/UI, save and tests. Identify compatibility boundaries.
- [ ] Classify each requirement as present, partial, conflicting, missing or not established, with concrete source evidence.
- [ ] Check actual approved asset registry and paths if visuals are involved. Do not certify files by name alone.
- [ ] Identify open decisions and irreversible migrations; do not invent values or compensation.
- [ ] Run suitable baseline tests and record actual outputs; if unavailable, record blocker.
- [ ] Implement only the requested change, using shared registries and transactions.
- [ ] Verify the changed and preserved behaviors with actual results, including retry/pause/save or stress cases where relevant.

## 12. Baseline refresh template

```markdown
### Baseline refresh — YYYY-MM-DD
- Runtime repository / branch / revision:
- Working tree and environment:
- Task and DD/OI/BG IDs:
- Inspected source paths and symbols:
- Observed behavior and data contracts:
- Runtime test commands / conditions / expected / actual:
- Approved asset references actually resolved:
- Gaps or conflicts with design:
- Proposed scoped changes and migration impact:
- Unverified areas and blockers:
- Evidence status (source observed / runtime verified):
```

This document does not close OI-038 in full. It supplies a pinned source baseline, while complete asset verification, current local code inspection, runtime QA and benchmark evidence remain outstanding. The next subsystem specifications should use it to identify existing owners, not copy its historical numeric values as final targets.

## 13. Revision history

| Version | Date | Notes |
|---|---|---|
| 0.2.0 | 2026-12-11 | Initial pinned main-branch source audit; dual permanent systems, timed encounter, card catalog, save and performance gaps recorded. No runtime execution. |
