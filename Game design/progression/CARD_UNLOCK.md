# ZOOMBURST — Campaign Card Unlocks & Eligibility

| Metadata | Value |
|---|---|
| Document ID | CU-001 |
| Version | 0.2.0 |
| Date | 2026-12-11 |
| Status | ESTABLISHED unlock direction; PROPOSED integration contract; OPEN legacy migration, initial pool and further rewards |
| Authority | [GAME_DESIGN](../GAME_DESIGN.md), [DECISIONS](../core/DECISIONS.md): DD-005, DD-006, DD-007, DD-009, DD-017–018 |
| Open decisions | [OPEN_ITEMS](../core/OPEN_ITEMS.md): OI-016, OI-017, OI-018 |
| Source baseline | [IMPLEMENTATION_BASELINE](../core/IMPLEMENTATION_BASELINE.md), revision [c5f2e0f](https://github.com/vuductho96/ZoomBurst/commit/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb) |
| Verification | Documentation and reference checks only; runtime and migration tests not executed |

## 1. Objective and scope

Campaign is not merely a sequence of harder maps. Each completed Act introduces a new gameplay possibility that becomes available in future Endless Survivor runs. This rewards exploration and gives the player a meaningful reason to return to Endless with a wider range of builds. The new card is an additional eligible choice, not a permanent damage bonus, an equipped skill, a guaranteed offer or an extra currency.

The design should be understandable without a separate crafting interface or complicated unlock tree. The player completes a Campaign Act, learns what has been unlocked, and can discover that power through the ordinary random Level Up system in a later Endless run. Existing permanent upgrades and temporary ranks remain separate.

This module owns durable card entitlement and the interpretation of those entitlements by the run's card pool. It does not own the card's damage formula, unlock presentation layout, Campaign victory condition, enemy pack definitions or storage implementation.

### 1.1 Dependency and ownership map

| Concern | Owner |
|---|---|
| Legitimate Act completion and terminal lifecycle | [CAMPAIGN](../modes/CAMPAIGN.md), [INFECTION](../gameplay/INFECTION.md) |
| Endless content selection | [ENDLESS](../modes/ENDLESS.md) |
| Card definitions, ranks, rarity, weighting and rerolls | [ROGUELITE_CARDS](ROGUELITE_CARDS.md) |
| Permanent and temporary modifier separation | [PERMANENT_SKILL_TREE](PERMANENT_SKILL_TREE.md), [ECONOMY](ECONOMY.md) |
| Enemy and boss entitlement mapping | [ENEMY_PACKS](../enemies/ENEMY_PACKS.md), [BOSS_SYSTEM](../bosses/BOSS_SYSTEM.md) |
| Durable save, migration and settlement | [SAVE_SYSTEM](../data/SAVE_SYSTEM.md) |
| Statistics, first-clear evidence | [STAT_TRACKING](../data/STAT_TRACKING.md) |
| Unlock reveal and results | [MATCH_END_AND_SUMMARY](../ui/MATCH_END_AND_SUMMARY.md) |
| Offer display and hint | [CARD_UI](../ui/CARD_UI.md), [BUILD_HINT_SYSTEM](BUILD_HINT_SYSTEM.md) |
| Actual card mechanics and reactions | [SKILLS_AND_STATUS](../gameplay/SKILLS_AND_STATUS.md), [BUILD_SYNERGY](BUILD_SYNERGY.md), [BUILD_MILESTONES](BUILD_MILESTONES.md) |

## 2. Requirement register

| ID | Requirement | Status |
|---|---|---|
| CU-R01 | Each legitimate first Campaign Act clear unlocks its associated new card for Endless. | ESTABLISHED |
| CU-R02 | Act II grants Toxic Gas; assess reuse of existing `toxic` ID and Toxic Cloud implementation. | ESTABLISHED reward; compatibility OPEN |
| CU-R03 | Act I and future reward cards remain unspecified; do not invent an assignment. | OPEN / mandatory guardrail |
| CU-R04 | Unlock grants eligibility only. A rank or active effect must arise from the actual in-run upgrade selection. | ESTABLISHED |
| CU-R05 | A first-clear grant persists and is not repeated on replay, reload, result redraw or a later Endless boss kill. | ESTABLISHED |
| CU-R06 | Locked cards must not enter the Endless offer or reroll pool through another pathway. | ESTABLISHED; legacy exceptions OPEN |
| CU-R07 | Mode, rank caps and other valid pool conditions compose with entitlement; unlock does not bypass normal selection rules. | ESTABLISHED direction |
| CU-R08 | Unlock does not add a currency, paid gate or secondary progression system. | ESTABLISHED |
| CU-R09 | Card, pack, boss and first-clear state must be consistent with the durable settlement outcome. | ESTABLISHED integrity; transaction design PROPOSED |
| CU-R10 | Preserve all valid existing player progress and stable IDs; no silent legacy entitlement revocation or fabricated Campaign clears. | ESTABLISHED guardrail; migration OPEN |
| CU-R11 | UI and build guidance reflect authoritative eligibility, actual newly granted rewards and selected ranks. | ESTABLISHED direction |
| CU-R12 | Extend future Acts through validated data mappings, not copied reward code. | PROPOSED implementation contract |
| CU-R13 | QA must establish unlock, persistence, reroll, failure and migration behavior before release. | ESTABLISHED workflow |

## 3. Source evidence — existing code is the starting point

The following facts concern the pinned revision, not an assertion about the latest branch or browser runtime. They are grounded in the source audit already recorded in IMPLEMENTATION_BASELINE and the prior card specification. Reopen the actual current code before implementing.

| Pinned source | Observed behavior / relevant gap |
|---|---|
| [balance.ts](https://github.com/vuductho96/ZoomBurst/blob/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb/src/config/balance.ts) | Contains 18 card declarations including `toxic`, named Toxic Cloud, Epic, max rank 5, +18 percentage points per rank in its description. |
| [Game.ts](https://github.com/vuductho96/ZoomBurst/blob/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb/src/core/Game.ts) | Level-up pool filters by rank below max; reroll filters by rank and excludes current offers. `choose` checks state and membership of offered cards. Death handling uses `rank('toxic')` and creates a toxic zone on qualifying deaths. No Act entitlement check in inspected offer paths. |
| [RunStats.ts](https://github.com/vuductho96/ZoomBurst/blob/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb/src/progression/RunStats.ts) | Existing card count is 3 + passive choices; stats derive from rank and permanent layers. Preserve behavior pending resolution of the target three-choice design. |
| [passiveTree.ts](https://github.com/vuductho96/ZoomBurst/blob/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb/src/config/passiveTree.ts) | Pandemic keystone description requires Toxic Cloud. Event Horizon requires Gravity Well. Gating a card can change the usefulness of previously purchased passives. |
| [Profile.ts](https://github.com/vuductho96/ZoomBurst/blob/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb/src/progression/Profile.ts) | Profile schema version 2, migration and duplicate-settlement guards; current ledger does not encode Campaign Act completion. |
| [ProfileStore.ts](https://github.com/vuductho96/ZoomBurst/blob/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb/src/persistence/ProfileStore.ts) | Existing browser-storage transaction, backup and Web Locks handling; reuse safe persistence paths. |
| [RunSession.ts](https://github.com/vuductho96/ZoomBurst/blob/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb/src/progression/RunSession.ts) | Existing run lease, ledger capture, practice/debug exclusion and settlement result. |
| [upgradeCards.ts](https://github.com/vuductho96/ZoomBurst/blob/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb/src/ui/upgradeCards.ts) | Offer UI, reroll and View Build are present; presentation is not a source of eligibility. |

### 3.1 Current versus candidate Toxic values

| Property | Observed source | Candidate C01 from ROGUELITE_CARDS |
|---|---|---|
| ID | `toxic` | Preserve `toxic` |
| Display | Toxic Cloud | Toxic Gas |
| Rarity | Epic | Epic |
| Maximum rank | 5 | 5 |
| Chance increase/rank | 18 percentage points | 15 percentage points (PROPOSED) |
| Base zone radius | 34 source units | Not finalized here |
| Base duration | 1.3 s | Not finalized here |
| Tick interval | 0.36 s | Not finalized here |
| Base tick damage | 1 | Not finalized here |

These values describe source and candidate tuning, not an approved redesign. Existing toxic effects may also be influenced by permanent passive stats and proc context. The unlock must not change those formulas by accident. Reuse ID, implementation and art references where appropriate, subject to asset inspection.

## 4. Act reward catalog

| Campaign Act | Final boss concept | New card reward | Endless eligibility | Status |
|---|---|---|---|---|
| Act I — Undead theme | The Infestation King | TBD | Associated Undead pack and boss | Reward ID OPEN |
| Act II — Swamp theme | The Abyssal Burrower | Toxic Gas (`toxic` reuse candidate) | Associated Swamp pack and boss | Toxic Gas reward ESTABLISHED; legacy handling OPEN |
| Future Act | Not defined | Not defined | Associated content after approved mapping | Out of current content scope |

The Act labels and theme descriptions are design concepts; resolve actual registered IDs and map/asset bindings during implementation. Do not create a dummy Act I card, use an arbitrary existing card as a reward or fabricate a future Act. In particular, an Act I configuration missing its reward must not be presented as a fully completed release-ready reward catalog. A prototype with a clearly documented incomplete reward mapping may be authorized separately.

### 4.1 Proposed data contract (not a required file/class layout)

```ts
// Illustrative names; use actual stable IDs and project types.
interface ActCardGrant {
  actId: string;
  cardId: UpgradeId;
}
interface CardEntitlement {
  cardId: UpgradeId;
  origin: 'campaign-clear' | 'legacy-preserved';
  actId?: string;
}
interface EligibilitySnapshot {
  mode: RunMode;
  entitledCardIds: ReadonlySet<UpgradeId>;
  // Additional mode policy is resolved outside this structure.
}
```

Use one canonical mapping from Act to card; do not independently duplicate the same mapping in results, profile migration and the offer screen. The `legacy-preserved` origin is only an illustrative option; it is not authorization to grant legacy entitlements without approval. If entitlement can be completely derived from completed Acts plus a small legacy exception set, prefer that over redundant mutable fields. If persisted grants are needed for durable compatibility after catalog changes, preserve grant provenance separately from completion evidence.

Registry validation should reject unknown Act or card IDs, unintended duplicate reward IDs, unknown dependency references and invalid mode rules. A display rename must not change the entitlement ID. Disabled or unfinished Act configurations must be visibly incomplete and excluded from production release. Never infer a card ID from localized display text.

## 5. First-clear transaction and lifecycle

### 5.1 Preconditions

- Run is a legitimate Campaign run with an authoritative Act ID captured when the run started.
- The terminal outcome qualifies as an Act clear under CAMPAIGN and INFECTION, including the eventual approved simultaneous victory/defeat rule.
- The profile/run lease is valid, and the run is not debug-tainted or read-only practice.
- The Act and its grant mapping resolve against approved content data.
- Settlement is permitted and has not already been applied to the same run.

These conditions refer to authoritative game and persistence state, not the player's currently selected menu tab, a boss animation, text on the results screen or an untrusted UI event.

### 5.2 Proposed transaction sequence

1. Resolve the terminal outcome once. Freeze its run ID, mode, Act ID, difficulty, legitimate status and statistics in a settlement request.
2. Read and validate the current profile under the existing transaction/lease protection; do not trust a stale starting-profile copy for the final first-clear check.
3. Check whether the run was already settled. Return the existing receipt if recoverable, or safely reject the duplicate without awarding anything again.
4. Determine whether the Act has already been legitimately completed. If not, calculate the difference between currently owned entitlements and the Act's approved reward mapping.
5. Apply completion, card entitlement, associated pack/boss eligibility and ordinary approved settlement changes in one durable logical transaction. If data is derived, persist its authoritative source rather than multiple independent copies.
6. Validate and commit the profile. Record a receipt with what actually changed. If save fails, keep the request recoverable and report the failure; do not expose an uncommitted unlock as durable.
7. Build the first-clear presentation from the committed receipt; subsequent legitimate runs read the committed eligibility state.

The existing `RunSession`/`ProfileStore` mechanism is the preferred integration point to inspect first. This contract does not require a new save service. The exact ordering of visual animations relative to save completion belongs to the result specification; no animation callback may itself award content.

### 5.3 Result cases

| Outcome | Act completion | New entitlement | Result behavior |
|---|---|---|---|
| First legitimate Campaign clear, reward not owned | Set once | Grant mapped card once | Reveal actual newly unlocked card and content |
| Repeat Campaign clear, same or other difficulty | Preserve | None for same Act | Ordinary result; no duplicate first-clear reward |
| First clear with card already owned via approved legacy policy | Set once | No duplicate card | Reveal only actual changes; explain already-owned item if useful |
| Campaign defeat or abandoned run | No new clear | None | Preserve all prior entitlements |
| Endless boss defeat | No Campaign clear | None | Encounter reward under Endless rules; run continues |
| Debug/practice clear | No legitimate clear | None | No durable unlock, Gold or record credit |
| Storage error before commit | No unconfirmed durable claim | None until successful commit | Recoverable error and retry |
| Reload after successful commit | Persisted clear | Persisted card | Do not issue reward again |

Gold settlement policy is independent and owned by ECONOMY. A defeat may settle earned Gold under an approved policy without unlocking a card. A legitimate clear must not require buying the reward card with Gold, Skill Points or another payment.

## 6. Runtime eligibility and pool integration

### 6.1 Distinct layers

| Layer | Meaning |
|---|---|
| Card definition | Static mechanical identity, rarity, rank cap, effect binding |
| Entitlement | Durable permission to include a card in a mode's pool |
| Mode policy | Whether that definition is permitted in Campaign, Endless or another explicitly authorized mode |
| Current rank | Temporary ownership of card power in the active run |
| Eligible offer | Definition currently legal to draw under all applicable rules |
| Offered choice | A member of the current random selection, not a granted rank |

A newly unlocked card starts with zero selected ranks in the next run just like other temporary upgrades. Merely possessing entitlement must not spawn toxic clouds, activate Pandemic, increase damage, add mastery points, or show an equipped-card icon in the HUD.

### 6.2 Proposed filtering protocol

For each Level Up or reroll, construct the legal candidate pool from the same authoritative evaluator:

```text
registered definitions
  ∩ mode-allowed definitions
  ∩ base-available or entitled definitions for that mode
  ∩ ranks below approved caps
  ∩ applicable gameplay prerequisites
  − excluded offers for the current draw/reroll
  = legal candidate pool
```

Draw distinct cards according to the approved weighting rule in ROGUELITE_CARDS. No separate reward-card rarity, guaranteed first offer, duplicate slot or hidden weighting bonus is approved. The initial base pool for new profiles and exact availability during Campaign remain OPEN; do not assume that a card must be usable during its own Act or that all reward cards are restricted identically in both modes.

A mode-specific entitlement snapshot captured at run start is a proposed way to keep a run internally consistent. A player who clears an Act sees its effects in a subsequent Endless run; no mid-run injection of rewards from another session is required. If save changes from another browser tab, obey the existing run lease and snapshot policy. Do not accept arbitrary caller-provided card IDs as proof of eligibility.

### 6.3 Guard every path

- Initial Level Up draw and consecutive level-ups use the same evaluator.
- Reroll's fresh pool, any retained/reused prior offers and reroll-availability indicator must all respect eligibility and max rank.
- Card selection must validate current state, actual offer membership and valid rank; reject a stale or locked choice without applying a rank.
- Build View displays selected ranks and permitted context; it must not make an unowned effect active.
- Debug/test helpers may override eligibility only in explicit tainted or isolated testing contexts, never in legitimate settlement.
- Hints and milestone suggestions consume actual eligible offered choices. They do not insert a reward card or alter its draw weight.
- Save import and migration validate durable IDs. A raw unknown string must not become a grant or crash the renderer.

If legal candidates are fewer than three, follow the short-pool contract in ROGUELITE_CARDS. An empty eligible pool must not softlock the run. Do not silently unlock a locked card to fill an empty slot. The legacy extra-choice modifier remains a separate migration decision; do not alter it under the guise of entitlement work.

### 6.4 Probability illustration — unlock broadens choice, not necessarily power

Under candidate C01, there are six cards in each rarity and per-card weights Common 5, Rare 3, Epic 2. Assume all 17 other cards are eligible and only Toxic Gas is locked. Before unlock the sum of weights is 58, and Toxic Gas has zero selection probability. After unlock the sum is 60; the first draw chance of Toxic Gas is 2/60, approximately 3.33%, before any permanent rarity modifier. The first-draw Epic share changes from 10/58 (17.24%) to 12/60 (20%). Later draws without replacement have different denominators. These are illustrations, not production probabilities; actual pool, rarity modifier, rank caps and gating may change them.

This is also a balance concern: expanding the pool can reduce the probability of existing preferred cards. More content should create interesting builds, not make a previously enjoyable build effectively impossible to find. Evaluate unlock progression at equal permanent power using actual seeded offers and measured build performance. Do not fix dilution by secretly forcing Toxic Gas to appear.

## 7. Toxic Gas compatibility and downstream mechanics

Act II's unlock should enable the existing poison-zone card family if the current source confirms compatibility. Treat Toxic Cloud and Toxic Gas as two labels for one candidate mechanical identity, not two separate cards. The safe migration is to retain the internal `toxic` ID unless actual evidence requires a formal mapping. Do not introduce `toxicGas`, `poisonCloud`, or an additional rank counter merely for the new display label.

Audit at least these surfaces before changing entitlement or display naming: card registry, selection and reroll, toxic zone creation, `RunStats` and passive modifiers, Pandemic and other poison-related nodes, skill status rendering, card artwork, hints, milestones, reaction triggers, result history and any tests or persisted records that refer to the ID. Distinguish actual selected rank from an unlocked card. Existing poison nodes may retain their purchased ranks while an active toxic-dependent effect has no applicable run card; that dormant relationship must be communicated or otherwise handled through an approved compatibility policy.

The approved Fire + Toxic Gas reaction belongs to BUILD_SYNERGY. The unlock does not itself enable free combustion, bypass proc budgets or create a poison status whenever Fire is active. A qualifying actual effect is required. Natural Gravity + Toxic Gas synergy must similarly depend on active effects. Any C01 tuning of toxic chance, damage, duration, radius or maximum rank remains a separate playtest proposal.

## 8. Legacy migration — mandatory decision before gating rollout

The historical source offered `toxic` as an ordinary card without the new Act II condition. There may already be players with poison-specialized permanent nodes, although current stored data does not establish every player's actual prior card usage. Do not infer usage, ownership or Act completion from account XP, prior generic victories, level, kill count or Gold.

| Candidate policy | Consequences | Approval status |
|---|---|---|
| Preserve Toxic Gas eligibility for verifiable pre-gating profiles | Avoids loss of previously available build capability; different onboarding path for legacy players | PROPOSED, preferred conservative option to evaluate |
| Require everyone to clear Act II | Consistent new progression but removes existing access and can weaken prior purchases | OPEN; do not implement silently |
| Explicit transitional entitlement/compensation | Can handle selected legacy dependencies but adds rules and UI | OPEN; no compensation amount or conversion approved |

A legacy entitlement, if approved, is not a Campaign victory and must not unlock the Swamp Pack, Abyssal Burrower or a First Clear record by itself. A legitimate later Act II clear still grants its other actual content. If the existing player already owns Toxic Gas, that receipt should show no duplicate card grant. Fresh profiles must be distinguishable from migrated legacy profiles using actual schema/provenance evidence rather than arbitrary account-age guesses.

### 8.1 Migration safety procedure

1. Inspect current schema version, decoder, migration chain, storage keys, import/export and backup behavior. Do not assume the pinned version is still current.
2. Inventory old profile states, purchased poison nodes, valid card IDs and any recorded prior content entitlements. Document what is not knowable from saved data.
3. Obtain an explicit owner decision on legacy eligibility and incompatible dependencies before enforcing the gate.
4. Design a versioned deterministic transformation on copies of real-format fixtures. Preserve Gold, lifetime totals, account XP, paid nodes, passive allocations, settings, records and stable IDs.
5. Validate migrated output. If entitlement migration cannot be completed, use existing recoverable error/backup behavior rather than reset the profile.
6. Test repeated migration, import of an older profile, import of a newer unsupported schema, corrupted data, and reload after commit. A migration must never accidentally grant rewards twice or create an invalid claim.
7. Document any intentionally changed functionality and evidence of approval in the decision register. Do not delete legacy fields or rewrite historical results without authorization.

Until that policy is approved, implement only isolated registry/eligibility tests or a separately authorized prototype. Preserve existing production access. No final Act II gating release claim is permitted while OI-018 remains unresolved.

## 9. Presentation and player communication

The First Clear reveal is a short reward moment integrated with Campaign result, not a separate shop or paid gate. Show the actual card family art/name, concise effect description and the fact that it is now eligible in Endless. Candidate copy (not approved final localization):

> NEW CARD UNLOCKED — TOXIC GAS
>
> Enemies may leave a damaging poison cloud when defeated.
>
> Now available in Endless Survivor level-up choices.

Show the actual new pack and boss in the same unlock sequence if granted. Reuse approved art and the shared card component. Do not promise an immediate guaranteed Toxic Gas offer or an active poison effect. If the player already owns the card, do not label it as a newly granted item. Do not play the reward sequence for a repeat clear with no new content. Skipping an animation cannot skip persistence, and replaying it cannot repeat the grant.

For locked-card preview surfaces, show a clear source such as “Complete Campaign Act II” only when the card's identity and unlock mapping are approved and the relevant UI is in scope. A separate full card collection is not authorized here. No lock icon or purchase button should appear inside ordinary legal Level Up options. On save failure, distinguish “unlock pending” from “unlocked”; provide retry through existing settlement UI. Exact presentation timing, reveal layout and localization remain owned by UI specifications.

## 10. Balance and extensibility plan

Content unlocks should increase build diversity without a new rarity tier or power-creep requirement. Each future Act should introduce a distinct eligible option, not a strictly superior replacement of an existing card. Future rewards require explicit approval, source registry validation and a mechanic/asset review. Do not infer Act III or a new element from an empty data slot.

Compare seeded scenarios for baseline and expanded pools with equivalent permanent upgrades. Measure first appearance distribution, offered rarity mix, useful-offer rate, ability to complete target build milestones, typical damage by family, Gold/minute, enemy pressure and late-run performance. Include new-player, legacy and post-Act-II profiles. Test interactions with rarity weighting, reroll, maxed ranks and existing passive dependencies. Track pool size before/after unlock; distinguish increased selection diversity from actual mechanical power. No numeric drop rate target or guaranteed build outcome has been approved.

## 11. Implementation sequence for Codex

1. Read this module, CAMPAIGN, ROGUELITE_CARDS, ECONOMY, SAVE_SYSTEM and OI-018. If future modules are missing, record the dependency and avoid inventing their policies.
2. Audit actual current source/branch, identify every offer and grant path and map stable IDs. Record the pinned baseline differences and tests already present.
3. Resolve Act I mapping, Campaign mode availability and legacy migration with the owner when relevant to the release scope.
4. Implement a validated data mapping and shared eligibility evaluator using the existing architecture where possible. Keep actual mechanics unchanged during entitlement work.
5. Extend the authoritative settlement/profile path and migration in a backward-compatible, testable manner. Preserve ordinary Gold settlement and existing legitimate run exclusion rules.
6. Wire normal draw, reroll, selection, hints and unlock presentation to the authoritative source. Do not add an independent UI-only gate.
7. Run unit, migration, integration and browser tests. Verify current and legacy behavior, first-clear and repeat-clear cases, failure recovery and real offer legality. Record exact commands, results and untested environments under QA_STANDARD.
8. Update relevant decision status only when approval or actual test evidence exists. Do not report completed Campaign integration based solely on a new registry or passing isolated unit test.

## 12. Acceptance test matrix

All cases below are specifications, not executed results. Cases depending on OPEN policy must be parameterized or blocked until the decision is approved.

| Test ID | Scenario | Expected result | Requirement |
|---|---|---|---|
| CU-T01 | Fresh profile, Act II incomplete, Endless unlocked-card filtering | Toxic Gas absent from eligible pool under approved new-profile policy | R02,R06 |
| CU-T02 | Fresh profile, legitimate first Act II victory | Durable clear and mapped card/pack/boss entitlement | R01,R02,R09 |
| CU-T03 | Next Endless after successful clear | `toxic` eligible at rank zero, not auto-selected | R04,R07 |
| CU-T04 | Repeat Act II on same difficulty | No duplicate card or first-clear event | R05 |
| CU-T05 | Repeat Act II on another difficulty | No duplicate Act-level entitlement | R05 |
| CU-T06 | Campaign defeat before boss kill | No new Act completion or entitlement | R01,R05 |
| CU-T07 | Abandon Campaign | No new unlock; prior ownership preserved | R05,R10 |
| CU-T08 | Endless boss defeated | No Campaign clear or duplicate unlock; run continues | R05 |
| CU-T09 | Practice/debug victory | No durable first-clear entitlement | R09 |
| CU-T10 | Reload after successful settlement | Unlock remains eligible; reward not duplicated | R05,R09 |
| CU-T11 | Multiple settlement callbacks for same run | One transaction effect only | R05,R09 |
| CU-T12 | Storage failure before commit | No confirmed unlock; recoverable failure | R09,R10 |
| CU-T13 | Retry failed settlement | Successful commit grants at most once | R05,R09 |
| CU-T14 | Skip/replay reward animation | Durable state unchanged by presentation | R05,R11 |
| CU-T15 | Reroll before Act II clear | No locked Toxic Gas in fresh or reused offers | R06 |
| CU-T16 | Reroll after Act II clear | Eligible Toxic Gas may appear according to actual weights | R06,R07 |
| CU-T17 | Attempt selection of a locked or stale card ID | Reject without rank or XP side effect | R06,R07 |
| CU-T18 | Toxic Gas at max rank | Excluded from draw even when entitled | R07 |
| CU-T19 | Fewer than three legal cards | Handle short pool without unlocking anything | R06,R07 |
| CU-T20 | Empty pool | No deadlock and no fabricated card | R06,R07 |
| CU-T21 | Card display renamed | Stable ID and entitlement still resolve | R02,R10 |
| CU-T22 | Unknown card ID in Act registry | Validation rejects invalid mapping | R12 |
| CU-T23 | Duplicate reward card mapped unintentionally | Registry validation reports conflict | R12 |
| CU-T24 | Act I reward unspecified | Mark incomplete; no invented card grant | R03 |
| CU-T25 | Legacy profile with poison-related passive | Approved migration preserves progression and handles eligibility explicitly | R10 |
| CU-T26 | Legacy entitlement without Act II clear | Does not fabricate clear/pack/boss grant | R09,R10 |
| CU-T27 | Legacy player later clears Act II | Grant only newly earned content | R05,R10,R11 |
| CU-T28 | Old profile imported twice | Deterministic migration; no extra grant or Gold | R05,R10 |
| CU-T29 | Corrupt/future unsupported profile | Existing safe recovery; no silent reset | R10 |
| CU-T30 | Entitled Toxic Gas, rank zero, Pandemic purchased | No toxic effect merely from entitlement | R04,R10 |
| CU-T31 | Actual Toxic Gas selection | Existing poison mechanic and status apply once via shared rank | R02,R04 |
| CU-T32 | Fire + Toxic Gas reaction | Only qualifying real effects trigger approved reaction, not entitlement | R04,R07 |
| CU-T33 | Hint or mastery UI before unlock | No recommendation of locked card or free mastery | R06,R11 |
| CU-T34 | Gold wallet unchanged except normal settlement | No purchase fee or extra currency | R08 |
| CU-T35 | Equal-seed eligible pool comparison | Correct documented weighting, no forced reward offer | R07,R13 |
| CU-T36 | Concurrent tab or stale profile write | Existing lease/transaction protects grants and balance | R09,R10 |
| CU-T37 | New run after previous rank-five Toxic Gas build | Rank resets; entitlement survives | R04,R05 |
| CU-T38 | Invalid mode/Act mismatch in settlement | No unintended Campaign unlock | R01,R09 |

## 13. Open decision checklist and release boundary

| Open item | Needed before release | Interim rule |
|---|---|---|
| OI-018 — Act I/future reward mapping | Approved stable card ID per implemented Act | No fabricated grant; document incomplete registry |
| OI-018 — Existing Toxic Cloud access | Owner-approved legacy policy and migration tests | Preserve current access; no silent gate rollout |
| OI-018 — Campaign availability | Explicit base pool, Act-specific and post-clear policy | Do not extrapolate Endless gating to Campaign |
| OI-016 — Toxic Gas card tuning/name | Approved catalog and source/asset compatibility | Keep stable ID; C01 remains candidate |
| OI-017 — Pool weighting/empty pool | Tested selection/reroll rules | Reuse valid existing behavior where safe; never leak locked cards |
| OI-021 — Elemental reaction | Approved triggers and proc budgets | No entitlement-triggered effect |

**Definition of done:** approved mappings for release content; authoritative first-clear grants; durable profile consistency; eligible initial draws and rerolls; compatibility with old profiles; no duplicate effects or currency; and documented executed QA evidence. The presence of this Markdown is not evidence that any of those runtime conditions are already satisfied.

Follow [AGENTS](../AGENTS.md), [INDEX](../INDEX.md), and [QA_STANDARD](../engineering/QA_STANDARD.md). Keep new design decisions in DECISIONS and pending issues in OPEN_ITEMS instead of silently revising authority inside code.
