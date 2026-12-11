# ZOOMBURST — Campaign & Act Progression

| Metadata | Value |
|---|---|
| Document ID | CAM-001 |
| Version | 0.2.0 |
| Date | 2026-12-11 |
| Status | ESTABLISHED Act structure, completion and content unlocks; OPEN timing, access and reward tuning |
| Design authority | [GAME_DESIGN](../GAME_DESIGN.md): GDD-P05, GDD-M01; [DECISIONS](../core/DECISIONS.md): DD-003–008, DD-011–016, DD-024, DD-028–029 |
| Open decisions | [OPEN_ITEMS](../core/OPEN_ITEMS.md): OI-005, OI-007–008, OI-011–012, OI-015, OI-018, OI-024–025, OI-027–028, OI-034–036 |
| Implementation evidence | [IMPLEMENTATION_BASELINE](../core/IMPLEMENTATION_BASELINE.md): IBL-01, IBL-04–05, IBL-08, IBL-11–13 |
| Source revision | [c5f2e0f](https://github.com/vuductho96/ZoomBurst/commit/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb), previously inspected; refresh before coding |
| Verification | Document-level validation only; no runtime or asset verification performed for this document |

## 1. Purpose and player experience

Campaign is the structured introduction to ZOOMBURST's world, enemy ecosystems and increasingly expressive destruction. Each Act has a thematic arena, its own enemy pack and a signature final boss. Completing the Act expands the player's available content in Endless Survivor. Campaign is not a separate combat engine, a conventional character action game, or a series of unrelated minigames.

The experience starts with understandable encounters and develops toward satisfying destruction. The boss represents the climax of the Act rather than an arbitrary timed HP sponge. A stronger permanent build should make a previously difficult Act easier under comparable conditions. The player should be encouraged to replay because growth feels tangible, not because prior progress is invalidated.

The first Campaign experience also serves as the natural onboarding path. Teach mechanics through real encounters, not a lengthy mandatory tutorial. Campaign ownership ends at the outcome and content entitlement boundary; other modules own the detailed simulation, progression and presentation.

### 1.1 Scope exclusions

This document does not set numerical enemy HP, damage multipliers, Gold payout, card probabilities, spawn intervals, boss skill coefficients or the final map asset filenames. It does not authorize new Acts, Ultimate, new currencies, mandatory online services, or a replacement renderer. Exact screen art and animation timing belong to their respective modules.

ESTABLISHED denotes approved design intent. OBSERVED denotes evidence at the pinned source revision. PROPOSED denotes a candidate implementation or presentation. OPEN denotes an unresolved decision. A test case described here is not a test that has been executed.

## 2. Requirements and ownership

| ID | Requirement | Status |
|---|---|---|
| CAM-R01 | Campaign contains themed Acts, each with map, enemy pack and final boss | ESTABLISHED |
| CAM-R02 | Accepted defeat of the Act's final boss completes that Act; Infection 100% fails the run | ESTABLISHED; simultaneous precedence OPEN |
| CAM-R03 | First clear unlocks one associated new card and corresponding enemy/boss content for Endless | ESTABLISHED |
| CAM-R04 | Persist completion and content eligibility; repeat clears never grant the same unlock again | ESTABLISHED |
| CAM-R05 | Campaign and Endless reuse enemy, skill, status, reward and boss definitions | ESTABLISHED |
| CAM-R06 | Act II introduces Toxic Gas; evaluate reuse of existing `toxic`/Toxic Cloud | ESTABLISHED; migration OPEN |
| CAM-R07 | Same-condition replay preserves earned permanent strength; difficulty is selected independently | ESTABLISHED |
| CAM-R08 | First Campaign experience teaches mechanics through play | ESTABLISHED; triggers OPEN |
| CAM-R09 | Distinguish Act access, first completion, replay and Endless eligibility | Engineering contract; access rules OPEN |
| CAM-R10 | Central lifecycle settles one outcome and one reward transaction independently of presentation | ESTABLISHED integrity constraint |
| CAM-R11 | Data-driven Act definitions and validated shared content references | PROPOSED implementation contract |
| CAM-R12 | Preserve existing progression and working content during migration; no speculative asset replacement | ESTABLISHED integrity constraint |

| Related specification | Responsibility |
|---|---|
| [COMBAT](../gameplay/COMBAT.md) | Damage, death acceptance, chain accounting and rewards emitted by combat |
| [INFECTION](../gameplay/INFECTION.md) | Simulation clock, terminal evaluation, pause, teardown |
| [SKILLS_AND_STATUS](../gameplay/SKILLS_AND_STATUS.md) | Shared skills, statuses and input restrictions |
| [ENDLESS](ENDLESS.md) | Consumption of unlocked content; random eligible boss encounters |
| [WAVE_DIRECTOR](WAVE_DIRECTOR.md) | Encounter scheduling, spawn budgets, valid placement |
| [ENEMY_PACKS](../enemies/ENEMY_PACKS.md) | Map-themed pack membership and eligibility |
| [ENEMY_SYSTEM](../enemies/ENEMY_SYSTEM.md) | Shared enemy registry and instance lifecycle |
| [ELITE_SYSTEM](../enemies/ELITE_SYSTEM.md) | Elite rarity, conditional behavior and recognition |
| [BOSS_SYSTEM](../bosses/BOSS_SYSTEM.md) | Boss identity, encounter state, defeat and cleanup |
| [INFESTATION_KING](../bosses/act01/INFESTATION_KING.md) | Act I boss art and signature mechanics |
| [ABYSSAL_BURROWER](../bosses/act02/ABYSSAL_BURROWER.md) | Act II boss art and screen invasion mechanics |
| [DIFFICULTY](../balance/DIFFICULTY.md) | Difficulty policy and earned-power benchmarks |
| [ECONOMY](../progression/ECONOMY.md) | Gold and XP amounts, outcome entitlement |
| [CARD_UNLOCK](../progression/CARD_UNLOCK.md) | Card eligibility, legacy Toxic Cloud compatibility |
| [ROGUELITE_CARDS](../progression/ROGUELITE_CARDS.md) | Temporary card catalog, draw and rank rules |
| [PERMANENT_SKILL_TREE](../progression/PERMANENT_SKILL_TREE.md) | Persistent player power and purchases |
| [SAVE_SYSTEM](../data/SAVE_SYSTEM.md) | Durable transactions, schema and migrations |
| [STAT_TRACKING](../data/STAT_TRACKING.md) | Run counters, outcome snapshots and attribution |
| [RECORDS_AND_HISTORY](../records/RECORDS_AND_HISTORY.md) | Comparable records and run history |
| [BESTIARY](../collection/BESTIARY.md) | Discovery state independent of unlock grants |
| [ONBOARDING](../ui/ONBOARDING.md) | Contextual first-run instruction and skip behavior |
| [MAIN_MENU_AND_SELECTION](../ui/MAIN_MENU_AND_SELECTION.md) | Mode, Act, map, difficulty and access display |
| [GAME_OPENING](../ui/GAME_OPENING.md) | Actual loading and match introduction |
| [MATCH_END_AND_SUMMARY](../ui/MATCH_END_AND_SUMMARY.md) | Victory/Defeat, unlock reveal, summary and navigation |
| [ART_AND_ASSET_STANDARD](../assets/ART_AND_ASSET_STANDARD.md) | Approved asset resolution and integration |
| [QA_STANDARD](../engineering/QA_STANDARD.md) | Implementation evidence and regression tests |

Planned dependencies may not yet exist in the incremental vault. Their absence does not authorize an agent to invent final rules.

## 3. Current implementation baseline (OBSERVED)

The inspected runtime has a timed single-arena encounter, not verified Act progression. It uses `Game`, `RunStats`, `SpawnDirector`, a Cathedral map configuration, and a single configured boss named Cathedral Overlord. The relevant source was inspected during preparation of the implementation baseline. These are historical observations, not a claim about the latest local checkout.

| Existing source | Observation and reuse opportunity |
|---|---|
| `src/config/balance.ts` | `duration: 300`, `boss.finalSeconds: 10`, Cathedral Overlord; existing spawn curve and four generic ZombieType definitions |
| `src/core/Game.ts` | `start`, `resetRun`, `bossSpawned`, `bossDefeated`, `activeBoss`, `finish` and terminal check; retain core combat/death logic |
| `src/core/rules.ts` | State transition table and pressure calculation; retain established lifecycle ownership |
| `src/spawn/SpawnDirector.ts` | Portal scheduling, spawn validation, final boss window; ordinary spawn rate suppressed in final window |
| `src/spawn/ArenaMap.ts` and `src/spawn/cathedral.json` | Existing arena/map geometry foundation; inspect before making Act definitions |
| `src/progression/RunSession.ts` | Run lease, ledger, settlement receipt and excluded practice/debug handling |
| `src/progression/Profile.ts` | Versioned profile, Gold settlement, permanent levels and separate Account XP/Skill Points |
| `src/persistence/ProfileStore.ts` | Browser storage, locking, backup, validated write paths |
| `src/config/difficulty.ts` and `src/progression/Difficulty.ts` | Existing tier IDs and upgrade-linked difficulty gates; not an approved new Act access rule |
| `src/config/balance.ts` and `src/ui/upgradeCards.ts` | Eighteen defined cards, existing Toxic Cloud and level-up presentation |
| `src/main.ts` | Existing run start, outcome, HUD and settlement interaction |

Observed terminal logic evaluates Infection >= 100 or elapsed time >= configured duration; victory requires Infection below 100 and `bossDefeated`. The target Campaign instead completes on accepted final boss death, subject to the unresolved same-step precedence policy. The target Endless must not inherit the finite Campaign ending.

Do not set the old timer to an arbitrary large number or simply change the boss display name. The timer, final boss scheduling, result reasons, HUD and record/settlement logic are coupled. Do not delete Cathedral Overlord, the existing map, tests or current progression merely because new Acts have been discussed. Determine the real asset mapping and migration scope first. Existing victory/time-up tests may represent valid legacy behavior and need deliberate updates when the mode contract changes.

## 4. Act catalog and content boundaries

### 4.1 Established thematic content

| Attribute | Act I | Act II |
|---|---|---|
| Theme | Undead / Gothic | Swamp |
| Arena | Themed undead arena; final map identity and asset mapping OPEN | Themed swamp arena; final map identity and asset mapping OPEN |
| Enemy pack | Undead-themed pack; final membership OPEN | Swamp-themed pack; final membership OPEN |
| Final boss | The Infestation King | The Abyssal Burrower |
| New card | OPEN (do not invent one) | Toxic Gas; assess existing `toxic` ID |
| First-clear effect | Associated card and enemy/boss content become eligible in Endless | Associated card and enemy/boss content become eligible in Endless |

Common Zombie, Coffin Imp, Adult Skeleton, Skeleton Child, Crimson Bat and Stained Saint are previously discussed enemy concepts. Exact membership, assets and weights are owned by ENEMY_PACKS and individual approved enemy definitions. Do not assign every historical concept to Act I automatically. Adult Skeleton's split-child mechanic must use the shared enemy definition, not a Campaign-only script.

Act I's king has the exposed green core and skeletal royal silhouette. Act II's natural centipede boss has the signature above-HUD screen invasion and temporary web restriction. Actual animation frames, triggers and values belong to boss specifications. Campaign must not implement competing boss behavior in the Act controller.

No third Act or future reward is approved here. New Acts extend a verified registry and follow the same contract; they are not placeholders advertised as playable content.

### 4.2 Proposed Act definition contract

The following pseudocode describes ownership and references, not a required file name or TypeScript API. Map it to existing architecture after audit.

```ts
interface CampaignActDefinition {
  id: ActId;                         // stable identity, not display text
  displayName: LocalizedText;
  mapId: MapId;
  enemyPackId: EnemyPackId;
  finalBossId: BossId;
  waveScheduleId: WaveScheduleId;
  firstClearGrantId: ContentGrantId;
  accessPolicyId: ActAccessPolicyId;
  availableDifficultyIds: readonly DifficultyId[];
  onboardingProfileId?: OnboardingProfileId;
}
```

The grant record references the associated card, pack and boss; do not store independent copied arrays of stats. The registry may choose a different shape. Illustrative type identifiers above are not observed source symbols or final IDs. A missing Act I reward must remain an explicit unresolved definition rather than a silent fake card. Validate release-ready entries against actual registered IDs, content availability and approved assets. Development drafts can be marked incomplete, but cannot silently appear as completed production Acts.

### 4.3 Data validation and compatibility

- Every Act identity and grant identity must be unique and stable across display renames.
- Map, pack, boss, schedule and access references must resolve. Final boss eligibility must be explicit, never inferred from filename or HP.
- Enforce consistent authored content: a missing enemy asset cannot be replaced by a different enemy without scope and approval. Use diagnostic messages for incomplete development data.
- Keep source-mode definitions shared. Campaign may define encounter context, difficulty and time modifiers; it must not maintain another copy of an enemy's base HP, behavior or reward.
- Do not derive access from list index; reordering Acts in UI must not corrupt saved completion.
- Verify content registry at startup or in development/build validation, with actionable diagnostics identifying the invalid Act and reference.

## 5. Act selection and access

Separate these concepts in data and UI:

| Concept | Meaning |
|---|---|
| Defined | Act has a registered design/content record |
| Available | Required implementation and assets exist and Act is offered by current release |
| Accessible | Profile satisfies the selected access policy |
| Completed | Profile contains a durable accepted Campaign clear for the Act |
| Replayable | Completed Act can be selected again under valid access/difficulty rules |
| Endless eligible | Corresponding content has a committed unlock grant for Endless |

These are conceptual states, not an instruction to persist six redundant flags. Derive availability and eligibility from their authoritative sources; persist durable facts. Completing an Act and accessing the next one are different rules. Exact initial Act access, subsequent Act prerequisites and minimum difficulty for completion remain OI-007. Do not silently require a particular tier, invent a gate based on Skill Points, or assume every Act is immediately playable.

Proposed user flow: Main Menu → Play → Campaign → Act/map selection → difficulty selection → loading → match introduction → gameplay. Selection displays genuine access conditions, completion and applicable rewards. A previously cleared Act should communicate replay without promising another first-clear reward. Next Act navigation is only offered where a defined, accessible next Act actually exists. The selected difficulty must use the authoritative ID, not a UI label converted into a new value.

A failed content load or unavailable Act must not create a legitimate run with an invalid grant. Reject start with a recoverable error; do not substitute another Act or boss silently. No profile unlock is granted at selection, preview, loading or match introduction.

## 6. Campaign run lifecycle

### 6.1 Proposed phase model

```text
Act selection / validation
  -> Acquire run context and load required assets
  -> Match introduction (if enabled)
  -> Normal encounter development / build progression
  -> Final boss encounter
  -> Accepted terminal outcome
  -> Final result and durable settlement
  -> Optional Victory / Defeat presentation
  -> First-clear reveal (if newly committed)
  -> Run Summary and eligible navigation
```

Phases above are not a demand to replace the current State union or add a second state machine. Use the match lifecycle owner in INFECTION. Pause and Level Up are suspension/modal states, not new Acts. Any loading and cinematic clock policy must be consistent with simulation time and OI-005.

### 6.2 Start contract

Validate the selected Act/map/difficulty and compatible content; resolve the run's permanent modifiers from the legitimate starting profile. Capture stable mode, Act, map, pack, boss and difficulty identities and the relevant content/config revision for statistics. Do not bind the run to mutable UI selection after start. New run starts with fresh temporary ranks, XP/Level, Infection, enemy instances, encounter flags, queues, cooldown and statistics as defined by their owning modules.

Reuse existing `RunSession` acquisition and practice/debug exclusions where compatible. A read-only practice run may exercise mechanics but must not write normal progression or silently unlock content. Preserve legitimate profile progress; retry creates a new run identity and does not inherit the previous run's temporary build or pending boss callbacks.

### 6.3 Normal encounter and build development

Introduce the Act's enemy ecosystem through the shared wave director. Early gameplay provides opportunities to understand swipe and chain; later waves add density, speed, selected specials and Elites as configured. Keep each Act's thematic identity. The director owns actual spawn timing, cap, formation, portal constraints and escalation. Campaign specifies which schedule applies, not individual spawn coordinates.

The previously discussed approximately ten-minute normal phase is a design target only. Current source uses 300 seconds total and a final ten-second boss window. Neither number becomes the new Campaign duration by default. A timer may describe progress or schedule the boss, but must not become an unapproved terminal time-up rule. Exact lead-in, maximum encounter time, warning intervals and phase progression are OPEN.

Normal and Elite encounters use the same combat and reward contracts as Endless. The player earns XP and selects temporary upgrades, which disappear on the next run. Campaign-specific card availability prior to an Act's clear is not settled by the Endless unlock rule: decide whether reward cards are previewed in their own Act or are introduced only after clear. Do not globally lock an existing card until migration and mode-specific eligibility are agreed.

### 6.4 Final boss encounter

Schedule the correct Act final boss from the shared registry. Distinguish a spawn request, entrance animation, live boss instance, accepted lethal event and completed encounter. Track encounter identity and its explicit final-boss role. Do not declare victory because an entrance was triggered, a health bar disappeared, the sprite completed its death clip, or an unrelated boss-like enemy died.

Use boss-specific behavior and shared damage/status rules. The boss may summon or disrupt according to its approved encounter definition. Whether ordinary waves continue, are reduced, pause during an entrance or resume afterward is OI-007/OI-010; existing solo final-window behavior is not automatically the target. Infection must not be reset merely because the boss appeared. Boss-owned hazards and input restrictions require clear lifecycle ownership.

Boss visuals, attack telegraphs, actual animation timing and hitboxes are not selected by Campaign. Difficulty modifies approved stats via shared rules, without counter-scaling against earned permanent progression. Elites or summons cannot accidentally qualify as the Act's final boss.

## 7. Outcome resolution

| Event | Target Campaign effect |
|---|---|
| Ordinary enemy or Elite killed | Continue; credit combat event under shared rules |
| Final boss enters or changes phase | Continue; update encounter state |
| Accepted final boss death while Infection below 100 | Act complete; terminal victory |
| Infection reaches 100 without competing final boss death | Terminal defeat; no new Act-clear unlock |
| Final boss death and Infection 100 at the same evaluation boundary | Resolve by approved OI-005 policy; no double outcome |
| Legacy timer reaches 300 seconds | Not an approved target Campaign result by itself |
| Player abandons or closes a run | Apply approved quit/recovery policy; no invented clear |
| Failed loading or invalid setup | No legitimate clear or entitlement |

A single lifecycle owner evaluates terminal candidates, latches one outcome, stops further gameplay and spawning, and captures immutable result inputs. Death events and presentation are separate. Existing legacy behavior requires Infection below 100 for victory, but target simultaneous-event precedence remains OPEN. Preserve or explicitly document existing behavior during migration; do not let incidental callback order choose the final policy.

The terminal cutoff for pending chain events, XP, Gold and statistics must agree with COMBAT and INFECTION. Stop new gameplay before presentation, invalidate stale asynchronous callbacks, clear boss-owned web/slow/silence effects and never allow cosmetic animation to modify the outcome. End-of-match cleanup must preserve the immutable snapshot and receipt even when live objects are destroyed.

## 8. First clear, repeat clear and content eligibility

### 8.1 First-clear transaction (ESTABLISHED entitlement; proposed implementation)

On legitimate Campaign victory, the player gains the Act's completion record and its associated new-card, enemy-pack and boss eligibility for Endless. This is a durable entitlement, not an automatic permanent combat buff. Do not make the player press an optional reveal button to receive an already-earned unlock.

```text
Finalize accepted result with stable run ID
  -> Validate legitimate Campaign victory and matching Act/boss
  -> Read latest durable profile within existing write boundary
  -> Determine whether Act completion/grant already exists
  -> Apply approved run reward and missing first-clear entitlement
  -> Persist consistent profile state and settlement receipt
  -> Return actual newly unlocked IDs to presentation
```

This is a transaction proposal, not a replacement storage implementation. Reuse the existing lock, profile validation and settlement facilities. Either commit consistent changes together or use a documented recoverable journal that cannot leave Gold, completion and unlocks in contradictory states. A receipt should be safe to display again without writing again. Distinguish a failed write from a genuinely committed result; retry the same legitimate transaction rather than fabricate a new win. Do not claim an unlock is saved before storage confirms it.

The Act I reward is unresolved. An incomplete content definition cannot be presented as a fully verified production reward. Implementing the registry and writing an empty, misleading permanent grant are different tasks. Resolve missing data and existing-profile compatibility before shipping the corresponding unlock flow.

### 8.2 Repeat completion

Replaying the same Act on the same or another difficulty may produce legitimate run rewards, records and mission progress according to their owners. It must not duplicate the Act's first-clear card, pack or boss grant. Do not interpret every difficulty-specific first win as another unique card unlock. Difficulty-specific achievements or bonuses are separate and not defined here.

Defeating a boss in Endless, seeing it in a collection, previewing it, or spawning it in a debug run is not a Campaign completion. Do not grant locked content through a fallback enemy or a practice run. A defeated Campaign run may still have legitimate Gold entitlement under the economy policy; no new Act-clear grant is implied.

### 8.3 Eligibility and Toxic Gas

The target Act II reward is Toxic Gas. The existing card declaration is Toxic Cloud with internal ID `toxic`, currently available through the old catalog subject to rank caps. Audit existing proc mechanics, names, permanent passive dependencies and player history before changing access. Prefer reuse and compatible ID mapping if feasible. Do not add a second near-identical card or rename the stable ID just to change public wording.

Existing players may have used Toxic Cloud before Act II exists. Whether they retain eligibility, receive a grandfathered entitlement, or enter a new progression policy is OI-018. Do not silently revoke previously available content or retroactively mark Act II completed. A future migration must explain its behavior and test old profiles; absence of a legacy completion field is not evidence of failure or victory.

Endless reads durable committed grants to determine eligible card, pack and boss definitions. The corresponding map access and cross-pack mixing rules remain OI-007/OI-008. Granting enemy content is not a command to spawn every unlocked enemy in every map. Random boss timing, weights and repeats are ENDLESS/BOSS_SYSTEM responsibilities.

## 9. Progression, onboarding and replay

Campaign is not the permanent progression system. Gold-funded nodes and the temporary in-run card system remain separate. The current runtime also has a separate Account XP/Skill Point passive system; its compatibility or redesign is a progression migration question, not an Act-level rule. Do not alter permanent allocations or currencies during an Act completion simply to satisfy the target skill tree design.

The first Campaign experience provides an opportunity to teach hold/swipe, chain reaction, Level Up, special skills, Infection, Elite threat, boss encounter and post-run permanent upgrade. Show prompts only when relevant to an actual event or reachable mechanic; never require microphone permission. Let onboarding own completion flags and skip/re-enable UX. Do not award a fake kill or card to mark a tutorial step successful.

Replay should preserve the same authored encounter conditions for comparison wherever feasible. A base and upgraded profile should face equivalent configured enemy stats when mode, map, difficulty and time are the same. Stronger builds may finish more easily; this is intended. Do not automatically increase final boss HP because the player purchased permanent damage. Difficulty-specific access, rewards, Hard hit target and numerical balance belong to DIFFICULTY/ECONOMY.

## 10. Result and presentation integration

Proposed presentation: accepted Campaign victory → final boss death/climax visual → Victory → first-clear content reveal if newly committed → Run Summary. Defeat → short Infection-driven defeat presentation → Run Summary. Durable settlement must be independent of optional animations, skip actions and screen transitions.

The result snapshot includes actual run identity, mode, Act, map, difficulty, outcome/reason, survival time, kills, Elite/boss kills, combo/chain metrics, final temporary build, rewards and receipt. The presentation reads accepted facts and committed newly unlocked IDs. If saving fails, communicate failure and provide the approved recovery path; never display a success receipt as if the write succeeded. Exact receipt format and storage schema are owned by SAVE_SYSTEM/STAT_TRACKING.

First clear should communicate the new card and associated pack/boss clearly, using verified artwork and names. On repeated clear, skip redundant unlock reveals. Suggested navigation: Play Again, Skill Tree, Menu, Next Act only if eligible. Actual ordering and timing are UI decisions. Do not present a non-existent Act III or hardcode fictional Gold values. If a result offers a tree purchase hint, use the actual wallet and prerequisite state.

## 11. Implementation sequence for Codex (proposed)

1. Read AGENTS, INDEX, DECISIONS and relevant Open Items. Audit current runtime revision and actual asset locations. Identify mode assumptions, old timer couplings, profile version and tests before any changes.
2. Map the existing single-arena runtime into a mode-aware lifecycle contract with explicit run context. Establish legacy behavior regression fixtures. Do not modify combat math or delete current content to accomplish mode routing.
3. Define validated Act/content references and their availability. Integrate only confirmed map, pack and boss data. Preserve incomplete reward/asset decisions as explicit blockers.
4. Adapt existing spawn director and boss encounter signals to the selected Act. Ensure final boss death is a legitimate simulation event, not a UI callback. Test terminal behavior and cleanup.
5. Design and test durable first-clear entitlements through the current save/settlement infrastructure. Obtain explicit migration decisions for legacy Toxic Cloud and old profiles. Keep IDs stable.
6. Connect mode/Act selection, result, unlock presentation and Endless eligibility to the authoritative data. Implement onboarding only within approved task scope. Preserve UI assets and unaffected behavior.
7. Run build, unit and browser regression tests using actual repo commands. Record source revision, changed paths, requirement IDs, evidence and unresolved questions. No broad rewrite or completion claim based solely on source declarations.

This sequence is a suggested dependency order; it is not permission to implement all modules in a single prompt. A narrowly scoped task should only load and modify the owning modules and necessary dependencies.

## 12. Acceptance and regression matrix

Cases are proposed test fixtures to validate established requirements. OPEN policy cases require an approved expected outcome before being marked passed. Use deterministic simulation fixtures where possible and actual browser checks for presentation, input and persistence.

| Test | Scenario | Expected result / condition | Requirement |
|---|---|---|---|
| CAM-T01 | Select a valid available Act | Correct map, pack, final boss and difficulty context | R01,R09 |
| CAM-T02 | Select unavailable or locked Act | Start rejected with real reason; no silent fallback | R09 |
| CAM-T03 | Registry contains missing boss reference | Validation identifies Act and missing reference | R11 |
| CAM-T04 | Registry contains duplicate stable Act IDs | Reject ambiguous registry before production use | R11 |
| CAM-T05 | Enter Act I | Undead theme and registered Infestation King; no invented substitution | R01,R12 |
| CAM-T06 | Enter Act II | Swamp theme and registered Abyssal Burrower | R01 |
| CAM-T07 | Kill ordinary enemy or Elite | Run continues; no Act completion | R02,R05 |
| CAM-T08 | Final boss entrance animation fires | No completion or first-clear grant yet | R02 |
| CAM-T09 | Accepted final boss death below Infection 100 | One Campaign victory; no wait for legacy timeout | R02,R10 |
| CAM-T10 | Infection reaches 100 before boss death | One defeat; no new first-clear grant | R02,R04 |
| CAM-T11 | Boss death and Infection 100 in same boundary | Approved deterministic precedence; one result only | R02 / OI-005 |
| CAM-T12 | Legacy 300s threshold while boss is alive | No unapproved target-mode time-up result; selected timing policy tested | R02 / OI-007 |
| CAM-T13 | Boss spawns while Infection is nonzero | No automatic Infection reset | R02 |
| CAM-T14 | First legitimate Act II clear | Durable Act completion plus Toxic Gas/associated pack/boss eligibility under approved mapping | R03,R04,R06 |
| CAM-T15 | Repeat same Act on same difficulty | No duplicate first-clear grant | R04 |
| CAM-T16 | Repeat same Act on different difficulty | No duplicate Act-level unlock; distinct records if supported | R04,R07 |
| CAM-T17 | Reload after committed first clear | Completion and eligibility remain consistent | R04,R12 |
| CAM-T18 | Reload before or skip reveal animation | No missing or duplicate committed entitlement | R04,R10 |
| CAM-T19 | Settlement write fails, then retries | No false receipt; same run retried safely; no duplicate reward | R10,R12 |
| CAM-T20 | Debug/practice victory | No legitimate profile unlock or reward writes | R10,R12 |
| CAM-T21 | Defeat with previously earned unlock | Existing permanent unlock remains intact | R04,R12 |
| CAM-T22 | Kill unlocked boss in Endless | Endless continues; no Campaign clear or repeated grant | R03,R05 |
| CAM-T23 | Inspect same enemy across both modes | Same base definition; only explicit mode/difficulty/time modifiers | R05 |
| CAM-T24 | Load old profile with existing Toxic Cloud usage | Approved migration preserves valid data and does not invent clear | R06,R12 / OI-018 |
| CAM-T25 | Retry after boss web restriction | Fresh run; no stale web, timers, cards or encounter flags | R10 |
| CAM-T26 | Compare base and progressed profiles on same seeded Act | No adaptive enemy counter-scaling; real player power gain | R07 |
| CAM-T27 | First-time user completes actual tutorial action | Relevant contextual prompt advances; microphone not required | R08 |
| CAM-T28 | Returning user replays cleared Act | No forced redundant tutorial or first-clear reveal under approved UX | R04,R08 |
| CAM-T29 | Next Act does not exist or is inaccessible | No misleading playable button; valid navigation only | R09 |
| CAM-T30 | Missing map/asset during loading | Recoverable error; no valid result or fake unlock | R09,R12 |
| CAM-T31 | Result viewed twice or menu navigated repeatedly | Snapshot and receipt stable; no additional transaction | R10 |
| CAM-T32 | Existing non-Campaign run and profile regression suite | Preserved behavior or deliberately documented approved migration | R12 |

## 13. Open decisions and release gates

| Open item | Required resolution | Safe behavior until resolved |
|---|---|---|
| OI-005 | Same-boundary terminal precedence, pause/clock and pending-event cutoff | Retain documented current behavior; do not claim target precedence chosen |
| OI-007 | Initial access, next Act prerequisites, difficulty gating, boss timing and replay flow | Do not create unapproved gates or final timing constants |
| OI-008 | Exact themed roster, map eligibility, cross-pack mixing | Keep verified existing content and explicit registry references |
| OI-010 | Spawn budget and encounter scheduling | Reuse validated placement and current budgets until tuned |
| OI-011–012 | Gold on defeat/quit and numerical rewards | Keep economy owner responsible; do not grant additional currencies |
| OI-015 | Final difficulty tiers and access requirements | Preserve existing IDs pending compatibility audit |
| OI-018 | Act I card, legacy Toxic Cloud migration, mode-specific availability | Keep unresolved grant/eligibility visible; do not clone toxic |
| OI-024–025 | Boss mechanics, phase thresholds, actual animation mapping | Use approved concept; no guessed HP, frame counts or substitute assets |
| OI-027–028 | Verified assets and onboarding trigger/skip rules | No fabricated asset references or forced tutorial |
| OI-034–036 | End presentation, storage migration and stat schema | Preserve existing transaction protections and actual receipt data |

No release-ready claim is valid until the implemented Acts have complete approved registry references, terminal rules, durable unlock handling and regression evidence. Unresolved items may block a specific implementation task without blocking documentation or a separately authorized prototype.

## 14. Revision history

| Version | Date | Change |
|---|---|---|
| 0.2.0 | 2026-12-11 | Establish Act progression, shared content contracts, first-clear entitlement, migration boundaries and acceptance matrix; preserve unresolved tuning and access policies. |

Documentation coverage is not implementation or gameplay verification. See [INDEX](../INDEX.md) and the final manifest for vault-wide coverage.
