# ZOOMBURST — Open Items & Unresolved Requirements

| Metadata | Value |
|---|---|
| Document ID | OIR-001 |
| Version | 0.2.0 |
| Date | 2026-12-11 |
| Language | English |
| Design status | OPEN / PROPOSED / DEFERRED |
| Implementation status | Not asserted |
| Parent | [GAME_DESIGN.md](../GAME_DESIGN.md) |
| Decision authority | [DECISIONS.md](DECISIONS.md) |
| Navigation | [INDEX.md](../INDEX.md) |

## 1. Purpose and scope

This register is the single navigation point for unresolved product decisions, numerical tuning, missing evidence and postponed features. It prevents a coding agent from turning a conversation example, mockup, provisional value or legacy implementation into an approved requirement.

The approved parts of a feature remain valid even when its details are open. For example, Hard enemies must have meaningful durability (DD-011), but a specific HP multiplier is not yet approved. The subsystem specification owns the final algorithm and configuration; this register owns the question, dependency, safe interim behavior and resolution record.

Do not load the entire register for every small change. Read the entries relevant to the task through INDEX. This document does not authorize a full backlog implementation.

## 2. State and priority conventions

| State | Interpretation |
|---|---|
| OPEN | A product decision, rule, parameter or evidence requirement remains unresolved. |
| PROPOSED | A candidate exists but is not authorized as a final design. |
| DEFERRED | Work is explicitly outside the current scope. |
| RESOLVED | An authorized decision and owning specification are recorded. Does not mean implemented. |
| SUPERSEDED | Replaced by a newer decision; keep the historical entry and replacement reference. |

Priority labels below are proposed planning aids, not an owner-approved release schedule:

- P0 — resolve before changing a correctness-critical contract or migrating player data.
- P1 — resolve before completing the affected feature or publishing production tuning.
- P2 — refine during playtest, UX iteration or content expansion.
- D — deferred; not an implementation task.

Priority applies only when the task touches the affected behavior. An unrelated P0 item must not block independent work. IMPLEMENTED and VERIFIED are separate evidence states as defined in DECISIONS and AGENTS.

## 3. Agent handling protocol

1. Identify the affected decision ID and owning subsystem, then locate relevant OI entries.
2. Inspect the current source, configuration, assets, tests and save schema. Record the revision and observed behavior. Do not assume a prior source observation still applies.
3. Preserve approved invariants. Preserve working existing behavior where it does not conflict with approved requirements or the user's explicit task.
4. If the unresolved item affects a correctness-critical contract, do not silently choose a production policy. Report the decision required and continue independent work where possible.
5. If the owner explicitly requests an experiment, isolate parameters and describe them as experimental. Do not commit speculative defaults as approved production rules.
6. Present alternatives with tradeoffs, dependencies, migration impact and test evidence. A recommendation is not approval.
7. When a decision is authorized, update the owning specification and decision register; mark this item RESOLVED with the resolution record. Never erase history or recycle IDs.
8. Report untested behaviors and residual uncertainty. Do not label a source declaration or documentation inventory as a gameplay test.

## 4. Gameplay, timing and match lifecycle

### OI-001 — Swipe sampling and hit semantics

**State:** OPEN | **Priority:** P0 | **Decisions:** DD-002, DD-004, DD-011 | **Owner:** `gameplay/COMBAT.md`

Established: direct mouse/touch attacks, immediate feedback and meaningful Hard durability. Resolve whether a continuous hold applies timed pulses, path-segment collision, or both; how re-entry, fast movement, multiple swipe lines and per-target hit intervals interact. A swipe pass is not automatically one pulse. Determine pointer capture, touch cancellation and coordinate transforms at different resolutions.

Evidence needed: actual input and collision code, frame-rate-dependent behavior, seeded fast/slow swipe tests and hits-to-kill traces. Until resolved, preserve existing input semantics; do not replace them with a new system merely to match a mockup.

### OI-002 — Damage, modifier stacking and hit/death ordering

**State:** OPEN | **Priority:** P0 | **Decisions:** DD-004, DD-010, DD-017 | **Owner:** `gameplay/COMBAT.md`

Resolve the authoritative base stats, additive and multiplicative modifier order, caps, rounding, critical calculation, hit immunity and simultaneous lethal events. Define whether each effect uses current or captured stats. Separate direct damage, secondary effects and cosmetic feedback.

Acceptance evidence: identical inputs produce reproducible damage under agreed conditions; a target transitions to death once; no duplicate Gold/XP, kill counters or child spawns. Use existing validated stat computation before proposing changes.

### OI-003 — Chain reaction and combo accounting

**State:** OPEN | **Priority:** P0 | **Decisions:** DD-004, DD-021, DD-022 | **Owners:** `gameplay/COMBAT.md`, `data/STAT_TRACKING.md`

Resolve chain identity, propagation chance/distance, target eligibility, depth/event cap, delay, double detonation, combo timeout and threshold semantics. Distinguish largest connected chain from consecutive kill combo. Define source attribution for secondary damage without counting one death twice.

Candidate visual delay is brief; it cannot delay direct input feedback. Do not hardcode prior example chain sizes or permit unlimited recursive reactions. Validate simultaneous sources, pooled instances and restart cleanup.

### OI-004 — Infection calculation and recovery

**State:** OPEN | **Priority:** P0 | **Decision:** DD-003 | **Owner:** `gameplay/INFECTION.md`

Established: living enemy pressure drives Infection; reaching 100% is failure. Resolve population weights, possible decay, safe population thresholds, elapsed time effects, boss contributions and hidden/flying enemy treatment. Clarify units, clamping and warning thresholds. Do not assume an irreversible accumulator or a simple live-enemy percentage.

Inspect active Infection code and config before proposing a change. Test population increase/decrease, burrow states, boss summon, pause and defeat. No false HUD value or undocumented reset at a boss encounter.

### OI-005 — Clock, pause and terminal precedence

**State:** OPEN | **Priority:** P0 | **Decisions:** DD-003, DD-005, DD-007, DD-028 | **Owner:** `gameplay/INFECTION.md`

Resolve whether level-up, pause, focus loss, background tabs and cinematic transitions suspend each timer. Define ordering when final boss death and Infection 100% occur in the same simulation step. Decide which pending kills, rewards and effects are included in the final snapshot.

Maintain one authoritative outcome, one finalization and no combat after finalization. Do not choose victory or defeat precedence by incidental event order in a new implementation. Test simultaneous terminal events, repeat clicks, pause/resume and retry.

### OI-006 — Skill activation, cooldown and status semantics

**State:** OPEN | **Priority:** P1 | **Decisions:** DD-002, DD-016, DD-018, DD-021 | **Owner:** `gameplay/SKILLS_AND_STATUS.md`

Audit Meteor, Thunder, Freeze, existing voice casting and passive effect definitions. Resolve activation/targeting, cooldown floors, cooldown modifiers, duration, refresh/stack rules, immunity, and status interactions with hidden enemies. Confirm manual/touch/keyboard input paths and microphone permission handling.

Do not remove functioning voice casting or make microphone access required for normal play. Ultimate is a separate deferred item. Test status expiry, cooldown UI, repeat casts, focus changes and cleanup.

## 5. Campaign, Endless and content eligibility

### OI-007 — Campaign timing, Act flow and map availability

**State:** OPEN | **Priority:** P1 | **Decisions:** DD-005, DD-006 | **Owner:** `modes/CAMPAIGN.md`

Resolve Act duration, wave-to-boss transition, difficulty gating, replay options and Next Act access. The earlier approximately ten-minute pre-boss phase is a target, not a fixed requirement; the historically inspected source had a different duration. Do not replace actual timers without auditing the current branch.

Each Act has its themed content and final boss. First clear must persist eligibility exactly once. Verify campaign progression after reload and avoid unlocking an Act on failure.

### OI-008 — Map-themed enemy pack membership and mixing

**State:** OPEN | **Priority:** P1 | **Decisions:** DD-006, DD-015 | **Owners:** `enemies/ENEMY_PACKS.md`, `modes/ENDLESS.md`

Resolve exact pack membership, map eligibility, initial unlocked content and whether Endless permits cross-pack mixing. Progressive invasion, all-pack mixing and fixed percentage schedules were suggestions, not selected rules. Preserve thematic map identity and shared enemy definitions.

Evidence needed: current enemy registry, map configuration, real assets and owner-approved roster. Never introduce unapproved creatures or assign a pack based solely on an image filename. Locked content cannot spawn through an accidental fallback.

### OI-009 — Random Endless boss encounter policy

**State:** OPEN | **Priority:** P1 | **Decisions:** DD-007, DD-008 | **Owners:** `modes/ENDLESS.md`, `bosses/BOSS_SYSTEM.md`

Random selection of eligible unlocked Campaign bosses is established. Resolve encounter frequency, weighting, repetition policy, simultaneous encounters, map restrictions, and behavior when no boss is eligible. Decide how boss-owned enemies are handled after the encounter.

Do not impose ordered Act rotation, assume uniform randomness is mandatory, or introduce bosses from uncleared Acts. Verify multiple seeded runs, single-eligible and empty-pool cases, correct reward and continued Endless gameplay.

### OI-010 — Wave director and spawn capacity

**State:** PROPOSED / OPEN | **Priority:** P1 | **Decisions:** DD-007, DD-011, DD-013–015 | **Owner:** `modes/WAVE_DIRECTOR.md`

Candidate rhythm includes warm-up, hordes, swarms, mixed enemies, Elite encounters, boss encounters and brief recovery. Exact sequence, scheduling, capacity, wave formation, portal positions and ground/air placement rules are open. Resolve child/summon overflow and backlog policies explicitly.

Do not adopt earlier examples such as a 200-enemy wave or fixed minute-by-minute percentages as defaults. Measure pressure and responsiveness; do not reduce real enemy population silently to solve a rendering bottleneck.

## 6. Economy, permanent progression and difficulty

### OI-011 — Gold entitlement on defeat, exit and interrupted runs

**State:** OPEN | **Priority:** P0 | **Decisions:** DD-009, DD-028, DD-029 | **Owners:** `progression/ECONOMY.md`, `data/SAVE_SYSTEM.md`

Gold buys permanent nodes; no new currency is approved. Keeping all earned Gold after defeat was recommended, not separately confirmed. Resolve defeat, voluntary quit, refresh/crash and interrupted finalization policies; distinguish earned, pending and credited amounts. Define how campaign and Endless outcomes differ, if at all.

Do not remove already committed player Gold or introduce an arbitrary penalty. Audit existing payout behavior. Require a documented entitlement rule and idempotent transaction test before changing payout.

### OI-012 — XP curve, kill rewards and economic tuning

**State:** OPEN | **Priority:** P1 | **Decisions:** DD-009–011, DD-014, DD-025 | **Owner:** `progression/ECONOMY.md`

Resolve enemy base Gold/XP, Elite and boss rewards, level-up curve, difficulty/replay multipliers, combo reward policy and any run cap. Elite rewards must be visibly better; higher difficulty should be worthwhile without making low-difficulty replay pointless. Do not treat previous reward tables as approved multipliers.

Collect Gold/min, XP/min, time to first upgrade, progression rate and reward distribution across comparable runs. Check stacked bonuses and save arithmetic; explain actual credited amounts in the summary.

### OI-013 — Permanent tree graph and node catalog

**State:** OPEN | **Priority:** P1 | **Decision:** DD-010 | **Owner:** `progression/PERMANENT_SKILL_TREE.md`

Resolve final branches, node IDs, graph topology, prerequisites, rank caps, costs, effect IDs, unlock tiers and max power. Candidate directions include Swipe damage, radius/collision, additional lines, elemental power, chain and utility. An economy branch was a suggestion. Completing the entire tree remains the long-term goal; avoid unapproved permanent mutually exclusive choices.

Audit existing permanent registry, purchase validation and saved ranks. Additional swipe lines must affect actual combat rather than be cosmetic. Verify prerequisites, caps, reachable nodes and impact on replay before tuning costs.

### OI-014 — Respec, refunds and purchase UX

**State:** OPEN | **Priority:** P0 for save/economy changes | **Decisions:** DD-009, DD-010, DD-028 | **Owner:** `progression/PERMANENT_SKILL_TREE.md`

Refund/respec was proposed, not approved. Resolve availability, full/partial refund, historical purchase cost vs current price, dependencies, confirmation and multi-buy behavior. Inspect existing buy quantities and quotes before replacing them.

Do not grant free currency, reset ranks or invalidate dependent nodes without an authorized policy. Test insufficient funds, concurrent/repeated purchase input, changed prices and old saves.

### OI-015 — Difficulty tiers and earned-power benchmarks

**State:** OPEN | **Priority:** P1 | **Decisions:** DD-011, DD-012 | **Owners:** `balance/DIFFICULTY.md`, `balance/BALANCE_AND_PLAYTEST.md`

Hard ordinary enemies should require roughly two to three valid base swipes. Higher difficulty adds density, spawn rate, Elites and behavior complexity, not HP alone. Resolve tier count/names, enemy HP, movement, spawn and reward modifiers; define test swipe conditions. Nightmare/Inferno labels and illustrative hit/multiplier tables are not final.

Use identical map/difficulty/time/content and seeded test conditions for base and progressed profiles. Never adapt enemy strength to cancel purchased upgrades or current build power. Time-based Endless escalation remains compatible with the design.

## 7. Cards, milestones and elemental interactions

### OI-016 — Final card catalog and legacy migration

**State:** OPEN | **Priority:** P1 | **Decisions:** DD-017, DD-018 | **Owner:** `progression/ROGUELITE_CARDS.md`

Established taxonomy: Common damage, Rare propagation/reach, Epic special cooldown/activation; simple family labels and one primary change. No Legendary tier. Resolve how each previously observed 18-card declaration maps to the target catalog, including rate, critical, radius, passive effects and skill upgrades. Determine rank caps, deltas and inactive-skill eligibility.

Preserve internal IDs unless migration is explicitly required. Do not remove working Reroll/View Build or introduce duplicate effect families. Re-read current source; historical card declarations are not a confirmed current catalog or runtime behavior.

### OI-017 — Card pool weighting and selection edge cases

**State:** OPEN / PROPOSED | **Priority:** P1 | **Decisions:** DD-017, DD-019 | **Owner:** `progression/ROGUELITE_CARDS.md`

Resolve rarity probabilities, eligibility, duplicate offers, exhausted pool handling, multiple queued level-ups and reroll rules. Smart Card Pool weighting based on build investment was proposed, not approved. Beginner Hint must not alter offer probabilities by itself.

Keep three choices when eligible without a modal deadlock when fewer are available. Test maxed cards, locked effects, rerolls, rapid selections and empty pools. Preserve random choice and player agency.

### OI-018 — Campaign reward cards and Toxic Gas compatibility

**State:** OPEN | **Priority:** P0 for unlock migration | **Decision:** DD-006 | **Owner:** `progression/CARD_UNLOCK.md`

Act II Toxic Gas is established. Act I and future reward cards remain unspecified. Earlier code declared Toxic Cloud with internal ID `toxic`; resolve whether to retain that ID/display name and how existing players who already had access transition to Campaign gating. Do not duplicate the effect, silently revoke prior access or create new reward cards without approval.

Verify first clear, repeated clear, reload, locked offers and legacy profile behavior. Unlocking means card eligibility, not equipping a permanent effect.

### OI-019 — Build Hint logic

**State:** OPEN | **Priority:** P2 | **Decision:** DD-019 | **Owner:** `progression/BUILD_HINT_SYSTEM.md`

Resolve measurement windows for hits-to-kill, population distribution, Infection slope, skill uptime, build investment and recommendation scoring. Determine default visibility, toggle persistence, localization and handling of no reliable recommendation. One concise hint and at most one marked offered card are the proposed UI approach.

Do not invent a hint based solely on rarity or recommend unavailable cards. Test no telemetry, equal scores, beginner vs returning profile and milestone-ready choices. No automatic choice or hidden RNG manipulation.

### OI-020 — Mastery and milestone thresholds

**State:** OPEN | **Priority:** P1 | **Decision:** DD-020 | **Owner:** `progression/BUILD_MILESTONES.md`

Resolve power families, contribution per card, milestone thresholds, transformation effects and reset behavior. A mastery counter is a candidate; 5/10/15 are illustrations. Meteor widening, fragmentation and shower illustrate the intended breakthrough, not a finalized sequence.

Validate progress, one-time triggers, actual gameplay transformation, effect geometry and performance. Do not add permanent mastery or additional card aliases merely to implement milestones.

### OI-021 — Elemental reaction rules and proc budgets

**State:** OPEN | **Priority:** P0 for reaction implementation | **Decision:** DD-021 | **Owner:** `progression/BUILD_SYNERGY.md`

Initial approved directions: Fire + Toxic Gas, Freeze + Explosion, Thunder + Chain Reaction; natural Gravity/Meteor, Gravity/Toxic and extra swipe/Fire Trail combinations. Resolve trigger eligibility, consumption/refresh, proc chance, area, coefficients, cooldown and attribution. Define whether secondary reactions can trigger other reactions, with explicit depth/work budgets and deterministic processing.

No new elements or recipe tree required. A single cloud must not recursively ignite itself forever. Test overlaps, simultaneous death, frozen targets, pooled effects, budget exhaustion and repeat cleanup. Limit cosmetic output without discarding valid damage or rewards.

## 8. Enemy and boss behavior

### OI-022 — Enemy state and targetability contracts

**State:** OPEN | **Priority:** P1 | **Decisions:** DD-013–015 | **Owners:** `enemies/ENEMY_SYSTEM.md`, `enemies/ENEMY_BEHAVIORS.md`

Resolve normal roster, behavior combinations, movement parameters, evade trigger/cooldown, phase vs teleport semantics, burrow targetability, flying collision and child spawning. Distinguish render layers from actual collision. Reuse behavior/data across modes.

Normal enemies remain mostly simple; no mandatory complex AI. Require actual animation/state mapping and tests for valid emergence, no permanent unreachable enemies and one split event per death.

### OI-023 — Elite catalog, recognition and ability tuning

**State:** OPEN | **Priority:** P1 | **Decision:** DD-014 | **Owner:** `enemies/ELITE_SYSTEM.md`

Resolve unique Elite membership, HP/reward/spawn ratios, size and recognition cues, healing/buff triggers, reproduction limits and telegraphs. The Stained Saint visual/armor healing concept is a known prior design; confirm actual approved reference and state timing. Random Affix Elite architecture was not approved.

Elite remains a minority even at high difficulty; stronger builds may kill Elites rapidly. Test readability, healing limits, spawn accounting and rewards. Do not invent mandatory shield or healing on every Elite.

### OI-024 — Infestation King encounter specification

**State:** OPEN | **Priority:** P1 | **Decision:** DD-016 | **Owner:** `bosses/act01/INFESTATION_KING.md`

Preserve approved undead king identity and exposed round infection core (no bars or cage). Resolve exact master/animation files, summon composition, phase triggers, possible interruption, infection influence, HP and death timing. Earlier animation durations and low-HP threshold are not final gameplay values.

Review approved art, then match actual animation frame events to mechanics. Test Campaign finalization and continuing Endless encounter. Do not silently substitute a different existing boss or duplicate boss code by mode.

### OI-025 — Abyssal Burrower signature and acid spawns

**State:** OPEN | **Priority:** P1 | **Decision:** DD-016 | **Owner:** `bosses/act02/ABYSSAL_BURROWER.md`

Preserve natural swamp centipede identity, head-first burrow/emerge and screen-edge close-up spitting web toward the viewer above the HUD. Web is a screen/lens overlay, not a ground trap or cursor-sized decoration. Resolve actual approved assets, entry edge sampling, web duration (five seconds previously discussed), input suppression/allowed skills, acid pool spawn species/count, counterplay and cleanup. Broodling ratio was not approved.

Verify actual screen layering, resize, pause, death, end and retry; no OS pointer intervention, permanent swipe lock or uncontrolled spawns. Do not equate head animation duration to exact ability timing.

## 9. Presentation, accessibility and supporting features

### OI-026 — Combat feedback tiers and visual budgets

**State:** OPEN | **Priority:** P2 | **Decisions:** DD-001, DD-022, DD-030 | **Owners:** `gamefeel/GAME_FEEL.md`, `gamefeel/VFX_SYSTEM.md`

Resolve announcement thresholds, effect lifetimes, visual tiers, damage number aggregation, screen shake and any hit-stop behavior. Gameplay feedback should be immediate, with escalating spectacle for larger events. Centered major announcements and side combo tracking are established directions, not an exact layout. Reduced effects must not alter simulation or input. Compare real recordings of ordinary hits, chains, Elites and boss deaths; no mandatory new VFX assets without evidence they are needed.

### OI-027 — Art registry, animation and reference coverage

**State:** OPEN | **Priority:** P1 for content integration | **Decisions:** DD-016, DD-023, DD-032 | **Owner:** `assets/ART_AND_ASSET_STANDARD.md`

The actual asset paths, approved master images, GIF/MP4 sources, sprite sequences, atlas metadata, frame timing, pivots, collision mapping and provenance require inspection. Do not infer that a reference exists from a previously discussed filename. Prior white-background and 3-second/30fps animation targets are production guidance, not universal runtime values. Preserve approved source images and existing working UI assets.

Require verified file references per character/state before claiming a content spec is production-ready. Record missing assets explicitly. This document does not include or verify the actual asset inventory.

### OI-028 — Onboarding triggers and accessibility

**State:** OPEN | **Priority:** P2 | **Decision:** DD-024 | **Owner:** `ui/ONBOARDING.md`

Integrated Campaign onboarding is established. Resolve trigger conditions for swipe, chain, first card, special skills, Infection, Elite, boss and first permanent purchase. Decide skip/re-enable and persistence, mouse/touch variants and accessibility settings. Do not artificially grant an unavailable skill or milestone merely to complete a tutorial. New players should experience early satisfying combat; returning players should not be interrupted repeatedly.

### OI-029 — Missions, achievements and claim rules

**State:** OPEN | **Priority:** P1 for reward claims | **Decision:** DD-025 | **Owner:** `progression/MISSIONS_ACHIEVEMENTS.md`

Resolve objective IDs, counters, thresholds, scope, repeatability, hidden reveal, reward amounts and automatic vs manual claims. Earlier counts, survival times and Gold examples are illustrative. No attendance-based daily pressure, mandatory streak or expiring objectives in the initial design. Use the shared statistics pipeline; test repeated claims and save reload. No mission should require locked or unavailable content without explaining eligibility.

### OI-030 — Bestiary reveal and mastery policy

**State:** OPEN | **Priority:** P2 | **Decision:** DD-026 | **Owner:** `collection/BESTIARY.md`

Resolve whether encounter or kill reveals identity, behavior, animation and counts, and exact mastery tiers/rewards. Unknown silhouette, first encounter and first kill are proposed reveal stages. Bronze/Silver/Gold/Master counts are examples. Collection may reward Gold, not an independent permanent combat bonus. Use the shared registry and real stats; avoid duplicating the enemy database or spoiling unrevealed content.

### OI-031 — Records, history and damage analytics

**State:** OPEN | **Priority:** P1 | **Decision:** DD-027 | **Owner:** `records/RECORDS_AND_HISTORY.md`

Resolve record categories, mode/map/difficulty grouping, tie policy, fastest boss timer, run-history retention and display of final builds. Decide raw vs effective damage, overkill handling and attribution of secondary reactions. A history snapshot should remain readable when card names and balance change. No global competitive integrity claim from local saves. Verify metric consistency across summary, history and achievements.

### OI-032 — Opening, menu, loading and responsive UI

**State:** PROPOSED / OPEN | **Priority:** P2 | **Decisions:** DD-023, DD-029 | **Owners:** `ui/UI_DESIGN_SYSTEM.md`, `ui/GAME_OPENING.md`, `ui/MAIN_MENU_AND_SELECTION.md`

Resolve approved art, opening length, skip behavior, title text, exact menu routing, map selection, locked states, settings and responsive layouts. The five-second opening timeline and wireframes were presentation candidates, not final assets. Reuse approved UI, avoid heavy ornamental borders, and display actual asset progress or an indeterminate loading state. Verify current UI before replacement. Shop economy remains separate and unresolved.

### OI-033 — Gameplay HUD, level-up layout and modal behavior

**State:** OPEN | **Priority:** P1 | **Decisions:** DD-002, DD-003, DD-017–019, DD-029 | **Owners:** `ui/GAMEPLAY_HUD.md`, `ui/CARD_UI.md`

Resolve layout at target viewports, warning thresholds, pause/selection control, hitbox-safe UI areas, status indicators, skill cooldown, microphone state and accessibility settings. No player HP bar. Preserve the actual current card functionality and existing approved UI; only active selection should receive the corresponding selection emphasis. Exact font, spacing and colors require real assets and viewport testing. Ensure HUD does not capture unintended swipe input.

### OI-034 — Victory, Defeat, unlock presentation and summary

**State:** PROPOSED / OPEN | **Priority:** P1 | **Decisions:** DD-005–008, DD-028–029 | **Owner:** `ui/MATCH_END_AND_SUMMARY.md`

Resolve transition timings, skip and navigation behavior, presentation after first vs repeated clear, Endless result label (Run Complete proposed), result tabs and affordable-node hint. Keep Campaign victory distinct from an Endless boss encounter. Show actual credited Gold, unlocked content, statistics and final build; never use example numbers as game data. Gold entitlement is OI-011, not a presentation decision. Persist results once before optional cinematics, and verify retry teardown.

## 10. Persistence, evidence and performance

### OI-035 — Save storage, versioning and recovery

**State:** OPEN | **Priority:** P0 | **Decision:** DD-028 | **Owner:** `data/SAVE_SYSTEM.md`

Resolve current storage adapter/schema, transaction boundaries, save frequency, migration mapping, recovery after malformed data or interrupted writes, import/export and active-run resume policy. Local-first storage and no active-run resume initially were proposed, not fully approved. Cloud sync is deferred. Preserve Gold, node ranks, unlocks and profile progress. Do not replace a valid save with defaults on read failure or silently discard unknown IDs. Test old fixtures, repeated reward events, write failures and reloads.

### OI-036 — Shared event and statistics schema

**State:** OPEN | **Priority:** P0 | **Decisions:** DD-004, DD-025–028 | **Owner:** `data/STAT_TRACKING.md`

Resolve stable run/entity/event IDs, attribution rules, counters, clock basis, deduplication and snapshot finalization. Define which counters are session-only and which aggregate into lifetime statistics. Damage records must distinguish direct, secondary and overkill according to the selected metric. All screens and claims consume one authoritative source; do not introduce a separate counter per UI component. Require reconciliation tests and persistence compatibility before schema change.

### OI-037 — Performance budgets and test environment

**State:** PROPOSED / OPEN | **Priority:** P1 | **Decision:** DD-030 | **Owner:** `engineering/PERFORMANCE.md`

Resolve supported hardware/browser/resolution matrix, frame-time percentiles, input latency, spawn/effect limits, memory and loading budgets. Candidate targets discussed: 60 FPS standard, 30 FPS lower-tier, stress scenarios 100–2,000 enemies and 60–120 minute soak. None are measured achievements or fixed production caps. Profile actual runtime before selecting optimization architecture. Visual reduction must not change damage/reward semantics. Record baseline and after-change evidence on comparable scenarios.

### OI-038 — Implementation and verification baseline

**State:** OPEN (evidence) | **Priority:** P0 before major refactor | **Decisions:** DD-032–033 | **Owners:** `core/IMPLEMENTATION_BASELINE.md`, `engineering/QA_STANDARD.md`

The design repository and runtime repository are separate. Historical source observations and user reports do not replace current branch inspection. Resolve actual revision, source/config paths, available tests, current asset registry and known regressions. Record implementation evidence separately from runtime verification. Preserve unrelated working behavior. The document inventory is incomplete during incremental delivery; planned references are not missing runtime assets by themselves.

## 11. Deferred and unapproved expansion

| ID | State | Related decision | Scope boundary and safe action |
|---|---|---|---|
| OI-039 | DEFERRED | DD-031 | Ultimate: earlier voice-triggered System-style concepts are historical. Do not implement Ultimate mechanics or UI now; preserve existing ordinary voice casting. |
| OI-040 | DEFERRED | DD-031 | SFX sourcing: owner will find assets later. Preserve current audio; technical integration contract only, no acquisition or generation. |
| OI-041 | DEFERRED | DD-027, DD-031 | Global/friend leaderboards, remote result verification, anti-cheat backend and cloud save. Local statistics and integrity remain in scope. |
| OI-042 | OPEN / DEFERRED | DD-009, DD-031 | Monetization and shop: prior HTML5 ad idea does not authorize placement, pricing, rewarded ads, new currency or purchase systems. Resolve separately. |
| OI-043 | PROPOSED / not approved | DD-015, DD-018, DD-031 | Future Acts, new elements, Affix Elites and recipe-heavy evolution systems are not current implementation requirements. Do not fill roster or mechanics gaps with invented content. |

Owning module: `engineering/DEFERRED_FEATURES.md`. Reopening any item requires explicit owner direction. Deferred implementation must not be hidden inside a refactor, generic optimization or UI change.

## 12. Suggested resolution order

This is an engineering dependency recommendation, not a release roadmap:

| Sequence | Resolve when needed | Why |
|---|---|---|
| A | OI-038, OI-035, OI-036 | Establish actual source and protect progression before changes. |
| B | OI-001–006, OI-011 | Agree combat, time, terminal and accounting contracts before changing gameplay semantics. |
| C | OI-007–010, OI-012–018, OI-022–025 | Define eligible content, shared registries, difficulty and progression configuration. |
| D | OI-019–021, OI-026–027, OI-037 | Tune build transformations, reactions, feedback and performance with evidence. |
| E | OI-028–034 | Complete supporting screens, onboarding, records and result presentation against actual data. |

Independent tasks can proceed in parallel when their own contracts are known. Do not treat this sequence as an instruction to implement every item.

## 13. Resolution record template

```markdown
### OI-XXX — Resolution
- Previous state:
- Date / owner approval reference:
- Related DD IDs:
- Decision and rationale:
- Exact rule / parameter / unit / scope:
- Owning module and requirement IDs:
- Affected runtime paths and config (verified):
- Save migration / asset / compatibility impact:
- Alternatives rejected and why:
- Implementation evidence (or not implemented):
- Verification environment, scenarios, expected and actual results:
- Residual open items:
- New state:
```

Use the template only for genuine resolutions. Do not mark RESOLVED merely because a value exists in a source file. If a trial is requested, document it separately as experimental with conditions and results; do not change the state until the owner authorizes the decision.

## 14. Register acceptance checklist

- [ ] The open register distinguishes approved intent from unapproved details.
- [ ] Every entry has a stable OI ID, related decision and owning module.
- [ ] No example threshold, reward, damage value, timer or FPS target becomes a production default.
- [ ] No deferred topic is authorized by this register.
- [ ] Critical persistence, death/reward and result-ordering questions identify compatibility and verification needs.
- [ ] Historical source observations are labeled as such; no implementation status inferred from discussion.
- [ ] Resolution requires owner authority and traceable changes; runtime verification remains separate.
- [ ] Planned module paths are checked against INDEX; absent planned files remain visible during incremental delivery.

## 15. Revision history

| Version | Date | Notes |
|---|---|---|
| 0.2.0 | 2026-12-11 | Initial register, OI-001 through OI-043; aligned to GDD, AGENTS, INDEX and DD-001–033. |

The register consolidates outstanding questions from the design discussion. Priorities and suggested resolution order are authoring recommendations. No runtime audit or production tuning was executed by creating this document.
