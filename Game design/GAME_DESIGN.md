# ZOOMBURST — Game Design

| Metadata | Value |
|---|---|
| Document ID | GDD-001 |
| Version | 0.2.0 |
| Date | 2026-12-11 |
| Language | English |
| Scope | Root game vision, design pillars and cross-system invariants |
| Design status | Established direction; detailed decisions and tuning remain open where identified |
| Implementation status | Not comprehensively audited or runtime-verified |
| Runtime repository | [vuductho96/ZoomBurst](https://github.com/vuductho96/ZoomBurst) |

> **Read this first.** This is the high-level design authority, not an implementation specification, a backlog of features to build simultaneously, or proof of existing functionality. Read the relevant subsystem document before changing code. The modular documentation set is being delivered incrementally; planned files listed here may not exist yet.

## 1. Game vision

ZOOMBURST is a 2D Gothic dark-fantasy action roguelite and horde-survival game in which the player is a destructive supernatural force rather than a controllable character. Holding and swiping a pointer or touch field directly through hordes damages enemies and creates explosions, elemental reactions and cascading destruction. The player controls the battlefield before Infection overwhelms the arena.

The game should be immediately understandable, increasingly spectacular and rewarding to replay. Its depth comes from choosing targets, constructing temporary builds, reaching power milestones, collecting permanent upgrades and learning distinct enemy behaviors—not from complicated controls or memorizing named card combinations.

### Product identity

| Attribute | Direction |
|---|---|
| Genre | Swipe action / horde survival / roguelite |
| Primary platform | HTML5 web |
| Future platform | Mobile adaptation |
| View | Fixed, elevated 2D arena |
| Primary input | Mouse hold/drag and touch swipe |
| Optional input | Voice activation of special skills |
| Avatar | None |
| Defeat | Infection reaches 100% |
| Modes | Campaign and Endless Survivor |
| Permanent resource | Gold |
| Temporary progression | XP, run Level, cards and milestones |
| Art | Mature, semi-realistic Gothic dark fantasy; restrained antique gold UI |

The game is not a twin-stick shooter, avatar-based survivor game or idle game. Inspirations from other games must serve the swipe-first identity.

## 2. Design pillars

### GDD-P00 — Satisfaction first

The primary measure of design success is how satisfying it feels to play. Challenge, progression, presentation and rewards support that goal. Immediate response, readable hit feedback, escalating destruction, visible power growth and memorable combat climaxes are essential. Do not substitute visual noise, excessive grind, manipulative reward schedules or artificial difficulty for enjoyable combat.

A single swipe should feel good; a powerful build should make a dense horde an opportunity for greater destruction. Preserve contrast between ordinary hits, chain reactions and boss climaxes. Performance and accessibility are part of game feel, not optional polish.

### GDD-P01 — The gesture is the weapon

There is no controllable hero, joystick movement, conventional player hitbox or player HP bar. Mouse/touch gestures attack enemies directly. Visual coverage must match actual combat coverage. Special skills supplement the primary interaction rather than replacing it. Voice casting is an optional enhancement; the owner reports that voice skill activation already exists, but its runtime behavior has not been independently verified here.

### GDD-P02 — Infection replaces player health

Living enemies create battlefield pressure. Infection is the primary threat indicator and reaching 100% causes defeat. Special enemies and bosses create danger by manipulating the arena, enemy population, perception or effectiveness of the player's attacks. Exact accumulation, recovery, weighting and simultaneous outcome rules belong in the gameplay specification.

### GDD-P03 — Destruction is contagious

Swipe damage initiates combat; explosions, chains and elemental effects can amplify it. A player should learn to exploit clusters and make destruction propagate across the battlefield. Feedback should communicate causation and impact without delaying input. All damage and death accounting must remain correct under overlapping effects.

### GDD-P04 — Build diversity and lasting power

Permanent and temporary progression are independent. Gold buys permanent skill tree upgrades; XP and Level enable temporary cards. Long-term players should be able to complete the entire permanent tree and feel substantially stronger on replay. Build choices within a run remain meaningful. More power must be visible in coverage, frequency, destruction and new interactions—not just numerical counters.

### GDD-P05 — Each Act changes the problem

Campaign Acts introduce distinct maps, enemy packs and signature bosses. Difficulty should come from varied enemy compositions and behaviors, not merely inflated HP. Campaign completion expands the content available in Endless.

### GDD-P06 — Spectacle remains readable

Mature Gothic artwork, consistent UI components and controlled effects establish a cohesive visual identity. Strong effects must preserve essential enemy and boss telegraphs, Infection warnings and swipe responsiveness. Intentional bounded screen obstruction by a specific boss is an exception, not a default design pattern.

### GDD-P07 — Content scales without rebuilding the game

Use shared enemy, boss, skill, card and asset definitions. New content extends those systems rather than duplicating them. Campaign and Endless reuse behaviors, status effects, base statistics and rewards. Mode, difficulty and elapsed time may use explicit modifiers. Never invent new asset paths or duplicate a registry to support a new screen.

## 3. Player experience and core loops

### Moment-to-moment loop

Read enemies → Swipe → Hit / Kill → Chain reaction and effects → XP and Gold → Repeat.

### Run loop

Select mode, map and difficulty → Enter arena → Fight waves → Level up → Choose temporary upgrades → Reach milestones → Encounter bosses → Finalize result → Review build and rewards.

Campaign ends when the final boss is defeated or Infection reaches 100%. Endless continues after boss defeats until the run ends at the loss condition. Pause, quit, simultaneous outcome precedence and the exact simulation clock policy require separate rules.

### Between-run loop

Review result → Spend Gold on permanent nodes → Unlock content through Campaign → Return stronger → Explore new builds in Endless → Complete skill tree, missions, collection and records.

The long-term incentive is earned power and enjoyable replay, not a requirement to log in daily. Defeat should still feel like a useful learning experience. The exact Gold entitlement after defeat or voluntary quit remains open.

### Emotional rhythm

| Stage | Desired feeling |
|---|---|
| Opening | Clarity and immediate impact |
| Build development | Discovery and visible growth |
| Escalation | Urgency and opportunities for mass destruction |
| Elite / boss | Distinct threats, anticipation and counterplay |
| Victory | Accomplishment and reward |
| Defeat / Endless result | Understandable outcome and motivation to improve |
| Return | Clear upgrade and replay options |

## 4. Game modes

### GDD-M01 — Campaign

Campaign is structured into Acts. Each Act introduces a themed map and enemy ecosystem and ends with its own final boss. Completing the Act unlocks its associated new card, enemy pack and boss content for Endless. Replaying a cleared Act must not duplicate permanent unlock grants.

Act I uses an undead theme and The Infestation King. Act II uses a swamp theme and The Abyssal Burrower. Act II's new card is Toxic Gas; the existing Toxic Cloud definition must be evaluated for reuse rather than creating duplicate mechanics. Act I's new card and future Act rewards are open. The previously discussed approximately ten-minute normal phase is a design target, not a fixed configuration.

### GDD-M02 — Endless Survivor

Endless is the main survival, build experimentation and record-setting mode. Enemy content is organized into map-themed packs drawn from unlocked Campaign content. Enemy behavior, status effects and base rewards are shared with Campaign. Mixing packs across maps remains unresolved.

Each boss encounter randomly selects an eligible unlocked Campaign boss, rather than following Act order. Killing that boss grants encounter rewards and continues the run. It does not complete the run or repeat Campaign unlocks. Encounter timing, random weights, repeats and time scaling require tuning. There is no fixed final victory condition in the current Endless direction.

## 5. Difficulty and enemy design

### GDD-D01 — Difficulty must preserve earned strength

The game has multiple difficulty levels. Easy and Normal should generally support satisfying one-swipe kills on ordinary targets. From Hard onward, ordinary enemies have meaningful HP: the owner's initial Hard target is roughly two to three valid base-strength swipes. Exact measurement must distinguish swipe passes from repeated damage pulses.

Higher difficulty can also raise spawn frequency, enemy density, Elite frequency and behavior diversity. Do not turn difficulty into excessive HP alone. Under equivalent map, difficulty, time and enemy conditions, upgrading permanent power must not automatically increase enemy durability to cancel the player's investment. Endless may escalate independently with elapsed time.

### GDD-E01 — Normal enemies

Normal enemies provide the main volume for combo and chain destruction. Most have simple locomotion; selected enemies may fly, dodge, blink, phase, burrow or produce smaller enemies when killed. Use clear state transitions and counterplay. Not every enemy needs a special ability or a large animation set.

### GDD-E02 — Elites

Elites are rarer, visibly distinct, substantially tougher and more rewarding than normal enemies. Their conditional behavior is more intelligent: examples include healing, buffing, summoning or reproduction. Use understandable state machines rather than unnecessary machine learning. Strong builds must still be able to overpower Elites. Random Affix Elites are not approved for this phase.

### GDD-B01 — Bosses

Bosses are signature climaxes with recognizable skills and counterplay. The Infestation King's approved visual direction includes an exposed green infection core without a front cage. The Abyssal Burrower's signature is a burrowing centipede that invades actual screen space above the HUD and spits a temporary web overlay toward the viewer; it is not a ground trap. Exact boss stats, timings, summon rosters and assets belong in individual boss specifications. Do not expand the mechanic beyond the approved encounter or leave persistent input restrictions.

## 6. Progression and builds

### GDD-R01 — Permanent progression

A Gold-funded, PoE-inspired connected skill tree is the principal long-term progression system. Candidate branches include swipe damage, collision radius, additional swipe lines, chain and elemental power. The detailed node catalog, prerequisites, costs, caps, stacking and respec policy require a standalone specification and source audit. Do not add other currencies or competing permanent combat bonus systems by default.

### GDD-R02 — Temporary cards

Each Level Up offers three eligible random cards where possible. Choose one to increase current-run power. Temporary ranks reset for a new run. Keep only Common, Rare and Epic. Common emphasizes damage, Rare emphasizes propagation/reach, Epic emphasizes special-skill cooldown or activation. Exact classification of existing effects requires a catalog migration, not a second duplicate card registry.

Use simple functional labels and consistent family artwork (e.g. METEOR with damage, radius or cooldown delta). Do not force players to memorize fantasy aliases for each upgrade. Keep internal IDs stable even when visible names change. The current source previously showed 18 declared upgrades; that is not a verified final catalog.

### GDD-R03 — Hints, milestones and synergy

The beginner Hint system provides brief context-aware recommendations without auto-selecting or forcing a build. Build Milestones reward investment in a power family with visible gameplay transformations. Exact mastery counters and thresholds are open. Keep selection as simple as Brotato, depth inspired by Deep Rock Galactic: Survivor, and escalating destruction inspired by Vampire Survivors, without copying their systems wholesale.

Natural synergy arises from effects complementing one another (e.g. Gravity gathering enemies for Meteor). Initial special reaction directions are Fire + Toxic Gas, Freeze + Explosion, and Thunder + Chain Reaction. No new synergy currency, separate tree or recipe-heavy evolution system. Exact reaction rules and coefficients must prevent infinite propagation and duplicate rewards.

## 7. Presentation and supporting systems

| System | Design direction / scope |
|---|---|
| Game Feel | Escalating swipe, hit, death, chain, milestone and boss feedback. Side combo counter; significant announcements temporarily centered. |
| Onboarding | Teach by doing in first Campaign run; concise prompts and beginner card hints. |
| Missions / achievements | Optional combat, progression and build goals; Gold rewards; no mandatory login streak. |
| Bestiary | Map/Act-organized discovery, behavior and kill statistics; reuse approved enemy art and animations. No extra permanent combat bonuses. |
| Records | Personal records, run history and damage-source statistics, separated by relevant mode/map/difficulty. Online competition deferred. |
| Data | Preserve Gold, skill tree and unlocks through updates; version saves and use stable IDs. Detailed persistence and quit/resume policies require specification. |
| Opening / menu | Lightweight skippable opening, title, menu, mode/map/difficulty selection and loading. Presentation layout is a proposal to validate against current approved art. |
| HUD | Readable Infection, XP/Level, time, kills, Gold, combo, skills and boss HP when needed. No hero HP. Preserve play area. |
| Match result | Distinct victory/defeat presentation, first-clear unlock reveal, summary, final build, records and navigation. Finalize rewards once before cosmetic sequence. Exact labels/layout/timing remain open. |

Supporting screens must consume shared data and statistics, not independent copies. Do not redesign approved UI assets merely to add functionality. The initial menu and result wireframes are functional proposals rather than pixel-perfect mandates.

## 8. Engineering and release boundaries

Performance is part of the design: more destruction, not more lag. Prioritize swipe input, correct simulation and essential feedback before cosmetic effects. Use profiling to determine rendering, collision, pooling and event budgets. The discussed 60 FPS standard target, 30 FPS lower-tier target and large-horde/long-session stress tests are proposed test targets, not measured achievements or guaranteed capacity. HTML5 must remain playable; mobile-specific interaction and performance require device testing.

Explicitly deferred: Ultimate design/implementation, sourcing SFX assets, online leaderboard/anti-cheat backend and cloud save. Preserve existing audio and ordinary voice skill casting. Monetization was discussed (HTML5 advertising), but no placement, pricing or implementation is authorized. Shop functionality is unresolved. Do not add speculative features outside the requested scope.

## 9. Rules for Codex and QA

1. Inspect actual game source, current branch, existing assets and tests before implementing. The design vault may be stored in the separate Assset repository; runtime source is ZoomBurst. Do not confuse the repositories.
2. Read only the applicable detailed documents and their dependencies. No requirement to load every MD into context for every task.
3. Treat established design as intent, not proof of implementation. **ESTABLISHED** = approved direction; **PROPOSED** = candidate; **OPEN** = needs decision or playtest; **DEFERRED** = out of current scope. **IMPLEMENTED** and **VERIFIED** require separate source and test evidence.
4. Preserve approved visuals, stable identifiers, player saves and unrelated working systems. Report conflicts between code and design before changing them. Keep tunable numbers in one authoritative runtime configuration, not duplicated UI constants.
5. Do not convert example HP, rewards, skill ranks, timing, spawn ratios, milestone thresholds or mockup numbers into production defaults. Where a decision is missing, record it and preserve working behavior or isolate an explicitly experimental config.
6. Implement a scoped change with requirement IDs, verify actual behavior, run relevant tests, check regressions, and report evidence plus untested areas. Independent QA should check against the specification. A passing build is not sufficient proof of gameplay correctness.

## 10. Planned modular document map

This table is a delivery plan, not a file inventory. The final INDEX and manifest must be verified after the files are created. Filenames may be consolidated where responsibilities are shared; no document should own duplicate balancing rules.

| Folder | Intended modules |
|---|---|
| Root | GAME_DESIGN.md, INDEX.md, AGENTS.md, MANIFEST.md |
| core/ | Decisions, open items, implementation baseline |
| gameplay/ | Combat/swipe/chain, Infection/lifecycle, skills/status |
| modes/ | Campaign, Endless, wave director |
| progression/ | Economy/rewards, permanent skill tree, cards, card unlock, hints, milestones, synergy, missions/achievements |
| enemies/ | Enemy system, behaviors, packs, Elites |
| bosses/ | Shared boss system, Act I and Act II detailed specifications |
| balance/ | Difficulty, balance and playtest |
| gamefeel/ | Game feel, VFX, deferred SFX integration |
| assets/ | Art and asset standards, verified reference mapping when available |
| ui/ | Onboarding, design system, opening/title/loading, menu/selection, gameplay HUD, cards, victory/defeat/summary |
| collection/ | Bestiary and collection mastery |
| records/ | Personal records, history, damage statistics and leaderboard boundary |
| data/ | Stat tracking, saves and migrations |
| engineering/ | Performance, independent QA and deferred features |

## 11. Root design acceptance checklist

- [ ] Direct swipe and no-avatar identity remain intact.
- [ ] Infection is the sole primary loss condition; no conventional player HP introduced.
- [ ] Campaign and Endless share content, with correct unlock eligibility and random Endless bosses.
- [ ] Gold-funded permanent power and temporary XP/cards remain separate.
- [ ] Higher difficulty provides varied challenges without negating earned strength.
- [ ] Normal enemies and Elites are visually and behaviorally distinguishable.
- [ ] Cards are easy to read, with meaningful milestones and bounded synergy.
- [ ] Effects communicate mechanics without compromising input, clarity or performance.
- [ ] Save integrity, statistics and reward accounting are protected.
- [ ] Proposed and deferred features are not implemented as approved requirements.
- [ ] Detailed modules, source paths and actual QA evidence exist for any feature claimed complete.

## 12. Revision history

| Version | Date | Change |
|---|---|---|
| 0.1.0 | 2026-12-11 | Original detailed draft baseline. Retain separately as historical reference. |
| 0.2.0 | 2026-12-11 | Modular root rewrite reflecting subsequent design discussions: satisfaction-first, modes and unlocks, economy, difficulty, enemies, cards, milestones, synergy, presentation, supporting systems and deferred scope. Detailed values moved out of root. |

The 0.1.0 document is not overwritten by this delivery. Before replacing it in a project, preserve the historical file or Git revision. Future modules must capture its boss, input and asset-specific details rather than silently discarding them.
