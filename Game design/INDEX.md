# ZOOMBURST — Design Vault Index & Context Routing

| Metadata | Value |
|---|---|
| Document ID | IDX-001 |
| Version | 0.2.0 |
| Date | 2026-12-11 |
| Language | English |
| Scope | Navigation, specification ownership, dependency routing and coverage verification |
| Runtime repository | [vuductho96/ZoomBurst](https://github.com/vuductho96/ZoomBurst) |
| Design repository target | [vuductho96/Assset](https://github.com/vuductho96/Assset), `ZOOMBURST_DESIGN/` |

> This index is a routing contract, not a feature specification. It defines the intended module paths for incremental delivery. A planned path is not evidence that the file exists, and a completed document is not evidence that its features are implemented. Check the actual checkout before reading or reporting coverage.

## 1. Agent entry point

Read [AGENTS.md](AGENTS.md) and [GAME_DESIGN.md](GAME_DESIGN.md) at the start of a development task, then use this index to identify the owning specification. The design vault may be stored separately from runtime source. Resolve its accessible local path or pinned Git revision before proceeding. Merge applicable instructions into the runtime repository's AGENTS.md; do not overwrite existing agent instructions. Relative paths in this index are relative to the vault root, not the runtime root.

### Context-loading sequence

1. Identify the user's actual objective, scope and requested outcome.
2. Locate the matching task in Section 3. Read the owning document first, followed by mandatory direct dependencies for that task.
3. Consult the decision register and open-items register for affected rules once those files exist. Do not load unrelated modules merely because they appear in the manifest.
4. Inspect the actual runtime code, configuration, tests, assets and save data contracts affected by the task. Refresh historical observations against the current revision.
5. Record the relevant requirement IDs and source paths; identify conflicts and missing decisions before a substantial edit.
6. Implement only within the authorized task scope. Verify the actual result using the QA contract in AGENTS.md and the engineering QA module when delivered.

If a planned document is missing, record its path and status. Use established GDD requirements and verified existing behavior for non-blocked work. Do not manufacture missing requirements, automatically create a new subsystem or assign production numbers based on examples. If the missing specification is essential, mark that portion blocked and explain the unresolved decision.

## 2. Authority and ownership

| Source | Owns | Does not own |
|---|---|---|
| Current explicit owner decisions | Product approval and scope changes | Evidence of runtime implementation |
| GAME_DESIGN.md | Game vision, invariants, cross-system intent | Exact balancing values, individual feature algorithms |
| AGENTS.md | Agent execution, Git discipline and verification | New product behavior |
| core/DECISIONS.md | Traceable approved decisions and revisions | Unapproved examples or speculation |
| core/OPEN_ITEMS.md | Unresolved and deferred issues | Permission to implement them |
| Owning subsystem MD | Detailed rules, interfaces, acceptance criteria | Unrelated subsystems' duplicated formulas |
| Runtime configuration | Actual active parameters and their units | Authority to silently override approved design |
| Runtime source / test evidence | Observed implementation and verified behavior | Unapproved design decisions |
| INDEX.md / MANIFEST.md | Navigation, inventory, coverage | Gameplay or numeric tuning |

Resolve disagreements explicitly. A source declaration, mockup, animation or compile success is not runtime verification. Use separate design and implementation status axes: ESTABLISHED / PROPOSED / OPEN / DEFERRED versus IMPLEMENTED / VERIFIED with evidence. Do not assume IMPLEMENTED or VERIFIED merely from the presence of a specification.

## 3. Task routing matrix

Read the root documents once per task. The table names the primary owner and direct dependencies to read when relevant to the requested change. All paths below are planned unless present in the actual checkout. Dependencies are not recursive instructions to load the whole vault.

| Task / change | Primary owner | Read additionally when affected |
|---|---|---|
| Swipe input, touch, radius, extra lines, hit detection | `gameplay/COMBAT.md` | `progression/PERMANENT_SKILL_TREE.md`, `gamefeel/GAME_FEEL.md`, `ui/GAMEPLAY_HUD.md` |
| Damage, explosions, chain, combo, kill ownership | `gameplay/COMBAT.md` | `progression/BUILD_SYNERGY.md`, `data/STAT_TRACKING.md`, `gamefeel/GAME_FEEL.md` |
| Infection, loss, pause, timing, terminal result | `gameplay/INFECTION.md` | Applicable mode, `ui/MATCH_END_AND_SUMMARY.md`, `data/STAT_TRACKING.md` |
| Meteor, Thunder, Freeze, voice activation, status | `gameplay/SKILLS_AND_STATUS.md` | `gameplay/COMBAT.md`, `progression/ROGUELITE_CARDS.md`, `ui/GAMEPLAY_HUD.md` |
| Campaign Act flow, completion, unlock eligibility | `modes/CAMPAIGN.md` | `progression/CARD_UNLOCK.md`, `enemies/ENEMY_PACKS.md`, `bosses/BOSS_SYSTEM.md`, `data/SAVE_SYSTEM.md` |
| Endless rules, random unlocked bosses, survival | `modes/ENDLESS.md` | `modes/WAVE_DIRECTOR.md`, `enemies/ENEMY_PACKS.md`, `bosses/BOSS_SYSTEM.md`, `balance/DIFFICULTY.md` |
| Spawn rate, portals, waves, valid placement, cap | `modes/WAVE_DIRECTOR.md` | Applicable mode, `enemies/ENEMY_PACKS.md`, `enemies/ENEMY_BEHAVIORS.md`, `gameplay/INFECTION.md`, `engineering/PERFORMANCE.md` |
| Gold, XP, payout, reward sources | `progression/ECONOMY.md` | `data/SAVE_SYSTEM.md`, `data/STAT_TRACKING.md`, `progression/PERMANENT_SKILL_TREE.md` |
| Permanent skill tree, costs, node requirements, modifiers | `progression/PERMANENT_SKILL_TREE.md` | `progression/ECONOMY.md`, `data/SAVE_SYSTEM.md`, affected combat/skill and UI owners |
| Level-up selection, card rarity, ranks, pool, reroll | `progression/ROGUELITE_CARDS.md` | `progression/CARD_UNLOCK.md`, `ui/CARD_UI.md`, `progression/BUILD_MILESTONES.md` |
| Unlock new card after Campaign clear | `progression/CARD_UNLOCK.md` | `modes/CAMPAIGN.md`, `progression/ROGUELITE_CARDS.md`, `data/SAVE_SYSTEM.md` |
| Beginner recommendations or contextual guidance | `progression/BUILD_HINT_SYSTEM.md` | `progression/ROGUELITE_CARDS.md`, `progression/BUILD_MILESTONES.md`, `data/STAT_TRACKING.md`, `ui/CARD_UI.md` |
| Mastery, milestones, evolution, new power geometry | `progression/BUILD_MILESTONES.md` | `progression/ROGUELITE_CARDS.md`, affected combat/skill owner, `gamefeel/GAME_FEEL.md` |
| Natural synergy and special elemental reactions | `progression/BUILD_SYNERGY.md` | `gameplay/COMBAT.md`, `gameplay/SKILLS_AND_STATUS.md`, `data/STAT_TRACKING.md`, `engineering/PERFORMANCE.md` |
| New ordinary enemy, registry or base stats | `enemies/ENEMY_SYSTEM.md` | `enemies/ENEMY_BEHAVIORS.md`, `enemies/ENEMY_PACKS.md`, `assets/ART_AND_ASSET_STANDARD.md` |
| Evasion, flying, burrow, blink, splitting or summoning | `enemies/ENEMY_BEHAVIORS.md` | `enemies/ENEMY_SYSTEM.md`, `gameplay/SKILLS_AND_STATUS.md`, `modes/WAVE_DIRECTOR.md` |
| Map-themed pack, enemy eligibility and composition | `enemies/ENEMY_PACKS.md` | `modes/CAMPAIGN.md`, `modes/ENDLESS.md`, `modes/WAVE_DIRECTOR.md` |
| Elite recognition, HP, reward, behavior and abilities | `enemies/ELITE_SYSTEM.md` | `enemies/ENEMY_SYSTEM.md`, `enemies/ENEMY_BEHAVIORS.md`, `balance/DIFFICULTY.md` |
| Shared boss encounter / death lifecycle | `bosses/BOSS_SYSTEM.md` | Applicable mode, individual boss document, `gameplay/INFECTION.md`, `gameplay/SKILLS_AND_STATUS.md` |
| Infestation King encounter or art | `bosses/act01/INFESTATION_KING.md` | `bosses/BOSS_SYSTEM.md`, `assets/ART_AND_ASSET_STANDARD.md`, `modes/CAMPAIGN.md` |
| Abyssal Burrower, screen web or acid spawn | `bosses/act02/ABYSSAL_BURROWER.md` | `bosses/BOSS_SYSTEM.md`, `gameplay/SKILLS_AND_STATUS.md`, `ui/GAMEPLAY_HUD.md`, `gamefeel/VFX_SYSTEM.md` |
| Difficulty levels, earned power, enemy modifiers | `balance/DIFFICULTY.md` | `balance/BALANCE_AND_PLAYTEST.md`, applicable mode, `progression/PERMANENT_SKILL_TREE.md` |
| Numerical tuning, damage/gold per minute, playtest | `balance/BALANCE_AND_PLAYTEST.md` | Parameter's owning module, current runtime config, `data/STAT_TRACKING.md` |
| Swipe/hit/kill feel, chain tiers, announcements | `gamefeel/GAME_FEEL.md` | `gameplay/COMBAT.md`, `gamefeel/VFX_SYSTEM.md`, `ui/GAMEPLAY_HUD.md` |
| Particles, screen shake, effect layers, reduced effects | `gamefeel/VFX_SYSTEM.md` | `gamefeel/GAME_FEEL.md`, `assets/ART_AND_ASSET_STANDARD.md`, `engineering/PERFORMANCE.md` |
| Audio events, existing SFX regression | `gamefeel/SFX_SYSTEM.md` | `engineering/DEFERRED_FEATURES.md`, relevant gameplay event owner (asset sourcing deferred) |
| Master artwork, GIF/MP4 conversion, sprite/atlas binding | `assets/ART_AND_ASSET_STANDARD.md` | Individual enemy/boss spec, `gamefeel/VFX_SYSTEM.md` |
| First-time experience and tutorial | `ui/ONBOARDING.md` | `modes/CAMPAIGN.md`, `progression/BUILD_HINT_SYSTEM.md`, `data/SAVE_SYSTEM.md` |
| Mission, achievement, claim and cumulative progress | `progression/MISSIONS_ACHIEVEMENTS.md` | `data/STAT_TRACKING.md`, `progression/ECONOMY.md`, `data/SAVE_SYSTEM.md` |
| Bestiary, discovered enemies, collection mastery | `collection/BESTIARY.md` | `enemies/ENEMY_SYSTEM.md`, `enemies/ENEMY_PACKS.md`, `data/STAT_TRACKING.md` |
| Records, history, damage breakdown, local ranking | `records/RECORDS_AND_HISTORY.md` | `data/STAT_TRACKING.md`, `data/SAVE_SYSTEM.md`, `ui/MATCH_END_AND_SUMMARY.md` |
| Shared statistics, source attribution, run snapshots | `data/STAT_TRACKING.md` | `gameplay/COMBAT.md`, `progression/BUILD_SYNERGY.md`, `data/SAVE_SYSTEM.md` |
| Saves, schema versions, migration, import/export | `data/SAVE_SYSTEM.md` | Affected persistent data owners, `data/STAT_TRACKING.md` |
| Common components, layout, transitions, responsive UI | `ui/UI_DESIGN_SYSTEM.md` | Owning screen, `assets/ART_AND_ASSET_STANDARD.md` |
| Opening, title, actual loading progress, intro | `ui/GAME_OPENING.md` | `ui/UI_DESIGN_SYSTEM.md`, applicable mode, `engineering/PERFORMANCE.md` |
| Main menu, mode/map/difficulty selection, settings | `ui/MAIN_MENU_AND_SELECTION.md` | `ui/UI_DESIGN_SYSTEM.md`, applicable mode, `balance/DIFFICULTY.md`, `data/SAVE_SYSTEM.md` |
| HUD, Infection bar, boss HP, skills, pause | `ui/GAMEPLAY_HUD.md` | `ui/UI_DESIGN_SYSTEM.md`, `gameplay/INFECTION.md`, `gameplay/SKILLS_AND_STATUS.md` |
| Card artwork/labels, selected glow, hints and milestone UI | `ui/CARD_UI.md` | `ui/UI_DESIGN_SYSTEM.md`, `progression/ROGUELITE_CARDS.md`, `progression/BUILD_HINT_SYSTEM.md`, `progression/BUILD_MILESTONES.md` |
| Victory, defeat, new unlock, Endless result and retry | `ui/MATCH_END_AND_SUMMARY.md` | `gameplay/INFECTION.md`, applicable mode, `data/STAT_TRACKING.md`, `data/SAVE_SYSTEM.md` |
| Frame time, input, memory, rendering, load, soak test | `engineering/PERFORMANCE.md` | Affected simulation/asset/effect modules, `engineering/QA_STANDARD.md` |
| Independent QA, regression, release evidence | `engineering/QA_STANDARD.md` | Owning specification(s) for the tested task, AGENTS.md |
| Ultimate, SFX sourcing, online features, monetization | `engineering/DEFERRED_FEATURES.md` | `core/OPEN_ITEMS.md`; do not implement without new authorization |

## 4. Planned document inventory and single ownership

The following tree is the intended delivery layout. Consolidation is deliberate: tightly coupled mechanics and screens share a single owning module, reducing contradictory requirements. If a later split is necessary, update this index and manifest and avoid duplicate normative rules.

| Folder | Expected modules | Count |
|---|---|---:|
| Root | `AGENTS.md`, `GAME_DESIGN.md`, `INDEX.md`, `MANIFEST.md` | 4 |
| core | `DECISIONS.md`, `OPEN_ITEMS.md`, `IMPLEMENTATION_BASELINE.md` | 3 |
| gameplay | `COMBAT.md`, `INFECTION.md`, `SKILLS_AND_STATUS.md` | 3 |
| modes | `CAMPAIGN.md`, `ENDLESS.md`, `WAVE_DIRECTOR.md` | 3 |
| progression | `ECONOMY.md`, `PERMANENT_SKILL_TREE.md`, `ROGUELITE_CARDS.md`, `CARD_UNLOCK.md`, `BUILD_HINT_SYSTEM.md`, `BUILD_MILESTONES.md`, `BUILD_SYNERGY.md`, `MISSIONS_ACHIEVEMENTS.md` | 8 |
| enemies | `ENEMY_SYSTEM.md`, `ENEMY_BEHAVIORS.md`, `ENEMY_PACKS.md`, `ELITE_SYSTEM.md` | 4 |
| bosses | `BOSS_SYSTEM.md`, `act01/INFESTATION_KING.md`, `act02/ABYSSAL_BURROWER.md` | 3 |
| balance | `DIFFICULTY.md`, `BALANCE_AND_PLAYTEST.md` | 2 |
| gamefeel | `GAME_FEEL.md`, `VFX_SYSTEM.md`, `SFX_SYSTEM.md` | 3 |
| assets | `ART_AND_ASSET_STANDARD.md` | 1 |
| ui | `ONBOARDING.md`, `UI_DESIGN_SYSTEM.md`, `GAME_OPENING.md`, `MAIN_MENU_AND_SELECTION.md`, `GAMEPLAY_HUD.md`, `CARD_UI.md`, `MATCH_END_AND_SUMMARY.md` | 7 |
| collection | `BESTIARY.md` | 1 |
| records | `RECORDS_AND_HISTORY.md` | 1 |
| data | `STAT_TRACKING.md`, `SAVE_SYSTEM.md` | 2 |
| engineering | `PERFORMANCE.md`, `QA_STANDARD.md`, `DEFERRED_FEATURES.md` | 3 |

**Expected baseline: 48 Markdown documents**, including root files. This is a delivery target, not a statement that these files have been created. Future approved additions may extend it. Individual enemy specs and verified asset references are content extensions, not counted in this baseline.

### Delivery status at this snapshot

- PRESENT — `AGENTS.md`
- PRESENT — `GAME_DESIGN.md`
- PRESENT — `INDEX.md`
- PLANNED — `MANIFEST.md`
- PLANNED — `core/DECISIONS.md`
- PLANNED — `core/OPEN_ITEMS.md`
- PLANNED — `core/IMPLEMENTATION_BASELINE.md`
- PLANNED — `gameplay/COMBAT.md`
- PLANNED — `gameplay/INFECTION.md`
- PLANNED — `gameplay/SKILLS_AND_STATUS.md`
- PLANNED — `modes/CAMPAIGN.md`
- PLANNED — `modes/ENDLESS.md`
- PLANNED — `modes/WAVE_DIRECTOR.md`
- PLANNED — `progression/ECONOMY.md`
- PLANNED — `progression/PERMANENT_SKILL_TREE.md`
- PLANNED — `progression/ROGUELITE_CARDS.md`
- PLANNED — `progression/CARD_UNLOCK.md`
- PLANNED — `progression/BUILD_HINT_SYSTEM.md`
- PLANNED — `progression/BUILD_MILESTONES.md`
- PLANNED — `progression/BUILD_SYNERGY.md`
- PLANNED — `progression/MISSIONS_ACHIEVEMENTS.md`
- PLANNED — `enemies/ENEMY_SYSTEM.md`
- PLANNED — `enemies/ENEMY_BEHAVIORS.md`
- PLANNED — `enemies/ENEMY_PACKS.md`
- PLANNED — `enemies/ELITE_SYSTEM.md`
- PLANNED — `bosses/BOSS_SYSTEM.md`
- PLANNED — `bosses/act01/INFESTATION_KING.md`
- PLANNED — `bosses/act02/ABYSSAL_BURROWER.md`
- PLANNED — `balance/DIFFICULTY.md`
- PLANNED — `balance/BALANCE_AND_PLAYTEST.md`
- PLANNED — `gamefeel/GAME_FEEL.md`
- PLANNED — `gamefeel/VFX_SYSTEM.md`
- PLANNED — `gamefeel/SFX_SYSTEM.md`
- PLANNED — `assets/ART_AND_ASSET_STANDARD.md`
- PLANNED — `ui/ONBOARDING.md`
- PLANNED — `ui/UI_DESIGN_SYSTEM.md`
- PLANNED — `ui/GAME_OPENING.md`
- PLANNED — `ui/MAIN_MENU_AND_SELECTION.md`
- PLANNED — `ui/GAMEPLAY_HUD.md`
- PLANNED — `ui/CARD_UI.md`
- PLANNED — `ui/MATCH_END_AND_SUMMARY.md`
- PLANNED — `collection/BESTIARY.md`
- PLANNED — `records/RECORDS_AND_HISTORY.md`
- PLANNED — `data/STAT_TRACKING.md`
- PLANNED — `data/SAVE_SYSTEM.md`
- PLANNED — `engineering/PERFORMANCE.md`
- PLANNED — `engineering/QA_STANDARD.md`
- PLANNED — `engineering/DEFERRED_FEATURES.md`

Snapshot count: **3 present / 48 expected**. Status must be recomputed from the actual checkout as delivery proceeds; do not treat this dated count as current after new files are added.

## 5. Coverage map from GDD to detailed specifications

| Root requirement | Coverage owner(s) | Critical integration |
|---|---|---|
| GDD-P00 Satisfaction first | gamefeel/GAME_FEEL.md; balance/BALANCE_AND_PLAYTEST.md | Input, performance, progression |
| GDD-P01 Gesture is weapon | gameplay/COMBAT.md; gameplay/SKILLS_AND_STATUS.md | HUD, touch, voice fallback |
| GDD-P02 Infection replaces health | gameplay/INFECTION.md | Spawn, boss effects, terminal outcome |
| GDD-P03 Destruction contagious | gameplay/COMBAT.md; progression/BUILD_SYNERGY.md | Stats and reaction budgets |
| GDD-P04 Build diversity / lasting power | progression/PERMANENT_SKILL_TREE.md; progression/ROGUELITE_CARDS.md; progression/BUILD_MILESTONES.md | Economy and persistence |
| GDD-P05 Distinct Acts | modes/CAMPAIGN.md; enemies/ENEMY_PACKS.md; bosses/BOSS_SYSTEM.md | Unlock eligibility |
| GDD-P06 Readable spectacle | gamefeel/VFX_SYSTEM.md; ui/UI_DESIGN_SYSTEM.md | Performance and accessibility |
| GDD-P07 Shared content | enemies/ENEMY_SYSTEM.md; bosses/BOSS_SYSTEM.md; assets/ART_AND_ASSET_STANDARD.md | Registries and stable IDs |
| GDD-M01 Campaign | modes/CAMPAIGN.md | Card unlock, packs, save, result |
| GDD-M02 Endless | modes/ENDLESS.md; modes/WAVE_DIRECTOR.md | Random eligible bosses, escalation |
| GDD-D01 Earned strength | balance/DIFFICULTY.md | No player-power-based adaptive negation |
| GDD-E01 Normal enemies | enemies/ENEMY_SYSTEM.md; enemies/ENEMY_BEHAVIORS.md | Packs, spawn, collision |
| GDD-E02 Elite enemies | enemies/ELITE_SYSTEM.md | Readability, intelligence, rewards |
| GDD-B01 Bosses | bosses/BOSS_SYSTEM.md; individual boss specs | Animation mapping, cleanup, counterplay |
| GDD-R01 Permanent progression | progression/PERMANENT_SKILL_TREE.md; progression/ECONOMY.md | Stable nodes, Gold, migrations |
| GDD-R02 Temporary cards | progression/ROGUELITE_CARDS.md; progression/CARD_UNLOCK.md; ui/CARD_UI.md | Eligibility, ranks, resets |
| GDD-R03 Hints/milestones/synergy | progression/BUILD_HINT_SYSTEM.md; progression/BUILD_MILESTONES.md; progression/BUILD_SYNERGY.md | Readable evolution and bounded reactions |
| GDD §7 Presentation/support | ui/, collection/, records/, progression/MISSIONS_ACHIEVEMENTS.md, data/ | Shared source of truth |
| GDD §8 Engineering boundaries | engineering/PERFORMANCE.md; engineering/DEFERRED_FEATURES.md | Profile before optimization |
| GDD §9 Agent/QA rules | AGENTS.md; engineering/QA_STANDARD.md | Source/test evidence |

## 6. Integration boundaries

- Combat owns hit, damage, death and propagation semantics. Statistics observes authoritative events; UI and VFX never create a second kill or payout.
- Infection owns pressure and terminal outcome rules. Mode owners determine what a boss death means. Result presentation consumes an immutable finalized snapshot; it cannot change the outcome or credit Gold again.
- Enemy and boss registries own shared definitions; modes and difficulty supply explicit modifiers. Wave Director owns scheduling and placement, not new creature definitions.
- Economy owns currency sources and sinks; Skill Tree owns permanent node rules; Cards own temporary effects. Save owns durable transactions and migrations. Balance owns the tuning process, not duplicated competing formulas.
- Hints observe eligible choices and current build; they must not silently change RNG. Milestones transform actual behavior; synergy owns reactions. Card UI renders the underlying state.
- Asset standards own technical art integration; individual enemies/bosses own identity and state mapping. No invented file paths. The intentional Abyssal Burrower above-HUD web effect is a specific exception, not permission to obscure ordinary gameplay.
- UI design system owns reusable presentation; screen owners compose components and bind real data. Performance owns measured budgets and optimization policy, not permission to alter difficulty or damage to save FPS.

## 7. Example routing scenarios

**Task A — Add one permanent swipe line.** Read permanent tree, combat and game feel. Inspect existing node registry, modifier aggregation, hit detection and VFX. Load save module if persistent schema changes. Test actual extra geometry, overlapping-target accounting, save reload and visible line consistency. Do not modify unrelated card rarity or enemy HP.

**Task B — Make Toxic Gas available after Act II.** Read card unlock, Campaign, cards and save. Inspect existing toxic/Toxic Cloud IDs and pool eligibility. Preserve IDs; do not create a duplicate mechanic. Verify first-clear transaction, repeat clear, reload and eligible next Endless run. Any existing-player migration policy remains an explicit decision.

**Task C — Fix a boss web overlay that blocks swipe after death.** Read the individual Abyssal Burrower spec, boss system, skills/status and HUD. Inspect timer ownership and terminal cleanup. Test overlay layering, expiry, death, resize, pause and retry; preserve unrelated boss mechanics and existing art.

**Task D — Improve late-run FPS.** Read performance, combat, VFX and affected spawn/skill modules. Measure current bottleneck in equivalent conditions before choosing a fix. Verify no lost input, missing hits, duplicate rewards or changed enemy density. Report actual frame times and memory; do not claim a target is achieved without evidence.

## 8. Documentation coverage verification

Before declaring the design vault complete, enumerate actual Markdown files against Section 4 or the final MANIFEST.md. Verify exact path spelling and case, non-empty content, valid version/status, meaningful rules and acceptance criteria for each owner. Check references resolve where files are declared present. During incremental delivery, planned unresolved paths are expected, but must be listed as missing rather than hidden.

The final manifest should record the expected list, actual count, missing/unexpected paths, relevant Git revision and verification date. Compare the coverage map to the original decisions; check that deferred scope is not presented as approved implementation. Review duplicate ownership, contradictions and unfinished placeholders separately from file presence. A successful inventory check is documentation verification only, not gameplay QA.

For a remote delivery, verify the committed branch/tree, not just local files or an attempted push. Report the actual commit SHA after confirmation. A failed permission or network request is a blocker, not a successful commit.

### Suggested delivery order

1. Root GDD, AGENTS, INDEX (this stage).
2. Decision register, open items and implementation baseline.
3. Gameplay contracts, modes and spawning.
4. Progression, cards, hints, milestones and synergy.
5. Enemies, packs, elites, individual bosses, difficulty and tuning.
6. Game feel, assets and presentation/UI.
7. Missions, collection, records, statistics and save integrity.
8. Performance, independent QA, deferred scope and final manifest/coverage audit.

Delivery order is not a command to implement all features in that sequence; implementation priority depends on the actual runtime and the owner's task.

## 9. Revision history

| Version | Date | Change |
|---|---|---|
| 0.2.0 | 2026-12-11 | First modular routing index aligned to GDD and AGENTS v0.2.0. Defines planned paths and incremental coverage checks. |
