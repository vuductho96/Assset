# ZOOMBURST — Design Decision Register

| Metadata | Value |
|---|---|
| Document ID | DDR-001 |
| Version | 0.2.0 |
| Date | 2026-12-11 |
| Language | English |
| Authority | Owner-approved design decisions and change control |
| Design status | Established directions, with explicit open and deferred boundaries |
| Implementation status | Not asserted by this register |
| Parent | [GAME_DESIGN.md](../GAME_DESIGN.md) |
| Navigation | [INDEX.md](../INDEX.md) |

## 1. Purpose and authority

This register records the product decisions that must survive changes in conversation, coding agents, runtime architecture, balancing and visual presentation. It is a compact decision ledger, not the complete mechanics specification. The subsystem documents own the detailed rules. Read only the relevant decision groups for a task after loading the root instructions and routing index.

A decision ID is permanent. Do not rename or recycle it when a mechanic or display label changes. Do not mistake an approved design direction for an instruction to implement every associated feature immediately. Explicit task scope still applies.

This snapshot consolidates the owner's design discussions through December 11, 2026, and the existing GDD V0.2.0. It does not imply that the owner approved every suggestion in the discussion. Where approval covers a concept but not a number, formula, UI layout or implementation method, that distinction is recorded below. Earlier illustrative values are not defaults.

## 2. Status model

| Status | Meaning | Required agent behavior |
|---|---|---|
| ESTABLISHED | Owner-approved rule or design direction | Preserve and implement when in task scope. |
| PROPOSED | Candidate mechanism, architecture or presentation | Evaluate or prototype only within authorized scope; do not silently promote. |
| OPEN | Missing decision, exact behavior or balance value | Preserve existing behavior where possible; identify the unresolved dependency. |
| DEFERRED | Explicitly postponed work | Do not implement or expand it until separately authorized. |
| SUPERSEDED | Historical decision replaced by an approved revision | Retain history and point to replacement; do not apply old behavior. |

IMPLEMENTED and VERIFIED are separate evidence states, not design approvals. IMPLEMENTED requires a source revision and relevant paths; VERIFIED requires actual test evidence, including environment, expected result and observed result. A declaration in configuration, UI mockup, generated asset or successful build is not sufficient runtime evidence.

## 3. Decision summary

| IDs | Subject | Root GDD reference | Owning module family |
|---|---|---|---|
| DD-001–004 | Identity, satisfaction, Infection, shared combat | GDD-P00–P03 | gameplay/, gamefeel/ |
| DD-005–008 | Campaign, Endless, unlocks and boss selection | GDD-M01–M02, GDD-P05 | modes/, bosses/, progression/ |
| DD-009–012 | Gold, permanent power, difficulty and replay | GDD-P04, GDD-R01, GDD-D01 | progression/, balance/ |
| DD-013–016 | Normal enemies, packs, Elites and boss identity | GDD-E01–E02, GDD-B01, GDD-P07 | enemies/, bosses/ |
| DD-017–021 | Cards, rarity, hints, milestones and synergy | GDD-R02–R03 | progression/, ui/ |
| DD-022–026 | Game feel, visual identity, onboarding and optional goals | GDD-P00, GDD-P06, GDD §7 | gamefeel/, ui/, collection/, progression/ |
| DD-027–030 | Records, persistence, presentation and performance | GDD §§7–9 | records/, data/, ui/, engineering/ |
| DD-031–033 | Scope, agent workflow and evidence | GDD §§8–9 | engineering/, core/ |

## 4. Established gameplay and mode decisions

### DD-001 — Satisfaction is the primary design priority

**Status:** ESTABLISHED. **Owner:** [gamefeel/GAME_FEEL.md](../gamefeel/GAME_FEEL.md).

Combat must provide immediate feedback, escalating destruction, visible power development and enjoyable replay. Difficulty is a means of creating rewarding challenges, not a reason to make the player feel weak indefinitely. Ordinary hits and major climaxes should remain distinguishable. Performance, input reliability and readability are part of satisfaction.

**Guardrail:** Do not add friction, constant maximal effects or complicated systems merely to increase feature count. The owner approved satisfaction-first, not a mandatory psychological reward schedule.

**Acceptance signal:** Players can perceive a successful hit immediately and clearly distinguish a small kill from a high-impact chain or boss climax.

### DD-002 — Direct swipe, no controllable hero

**Status:** ESTABLISHED. **Owner:** [gameplay/COMBAT.md](../gameplay/COMBAT.md).

The player attacks enemies directly through mouse hold/drag or touch swipe in a fixed elevated 2D arena. No hero movement, joystick control, conventional player HP bar or avatar-based dodge loop is part of the target identity. Special skills complement direct combat. Voice activation of ordinary skills is an existing user-reported feature; inspect current code before modifying it.

**Open boundary:** Exact hit sampling, pulse interval, collision geometry and input event behavior. Do not assume a swipe pass equals one damage pulse.

### DD-003 — Infection is the loss condition

**Status:** ESTABLISHED. **Owner:** [gameplay/INFECTION.md](../gameplay/INFECTION.md).

Living enemies create Infection pressure. Reaching 100% causes failure. Enemy and boss threats affect the arena, population or the effectiveness of player attacks, not a conventional player health pool.

**Open boundary:** Exact accumulation/recovery formula, hidden enemy weights, pause timing and simultaneous victory/defeat precedence. Do not assume Infection is necessarily irreversible or proportional to lifetime spawns.

### DD-004 — Shared combat and destruction accounting

**Status:** ESTABLISHED direction. **Owners:** [gameplay/COMBAT.md](../gameplay/COMBAT.md), [data/STAT_TRACKING.md](../data/STAT_TRACKING.md).

Swipe, special skills, explosions and chain propagation belong to one consistent combat system. Damage and visible reactions should agree. A lethal event must not award the same enemy kill or reward twice when several effects overlap. Campaign and Endless share enemy, status and base-reward rules.

**Implementation boundary:** Event IDs, queue architecture and exact chain formulas are technical details; inspect and reuse existing working systems first.

### DD-005 — Campaign introduces content by Act

**Status:** ESTABLISHED. **Owner:** [modes/CAMPAIGN.md](../modes/CAMPAIGN.md).

Each Act is themed around a map, enemy pack and final boss. Defeating the final boss completes that Act; reaching Infection 100% fails the run. The Act establishes content reused in Endless. The earlier ten-minute normal phase is a target discussed for design, not an approved universal timer.

### DD-006 — Campaign completion unlocks content for Endless

**Status:** ESTABLISHED. **Owners:** [progression/CARD_UNLOCK.md](../progression/CARD_UNLOCK.md), [enemies/ENEMY_PACKS.md](../enemies/ENEMY_PACKS.md).

Each Campaign Act unlocks an associated new card and access to corresponding enemy and boss content for Endless. Act II's approved example is Toxic Gas. The previously inspected configuration contains Toxic Cloud under an existing internal ID; assess reuse rather than duplicating the effect. Act I's reward card remains open.

Unlocking a card expands eligible choices, rather than permanently equipping an in-run effect. First-clear grants must persist and must not be repeated on replay. Exact pool weights and legacy-save migration policy remain open.

### DD-007 — Endless Survivor is a continuing survival mode

**Status:** ESTABLISHED. **Owner:** [modes/ENDLESS.md](../modes/ENDLESS.md).

Endless supports build experimentation, long survival and personal records. Boss kills are rewarding encounters, not terminal victories. Time-based pressure may escalate independently of player strength. The mode ends at the loss condition under the current design.

**Open boundary:** Wave timings, recovery intervals, spawn caps, cross-pack mixing, quit and pause policy. Do not impose a fixed ending or copy Campaign's terminal boss logic.

### DD-008 — Endless boss selection is random

**Status:** ESTABLISHED. **Owners:** [modes/ENDLESS.md](../modes/ENDLESS.md), [bosses/BOSS_SYSTEM.md](../bosses/BOSS_SYSTEM.md).

The owner explicitly selected random encounters instead of Act-order rotation. Select from eligible unlocked Campaign bosses. Reuse the same boss identity, animations and behavior; explicit difficulty/time modifiers may adjust strength and rewards.

**Open boundary:** Probability weights, repeats, encounter frequency, simultaneous boss limits, map restrictions and empty-pool handling. Random does not automatically mean uniform sampling or sampling without replacement.

**Acceptance signal:** No mandatory Act order, no locked boss spawn, no Campaign unlock duplication and no Endless termination when a boss dies.

## 5. Economy, permanent progression and difficulty

### DD-009 — Gold and Level are separate progression channels

**Status:** ESTABLISHED. **Owner:** [progression/ECONOMY.md](../progression/ECONOMY.md).

Gold funds permanent upgrades. XP advances Level and temporary card choices within a run. Card unlock is eligibility, not a currency. Do not add premium gems, stamina, tickets or competing currencies by default. Optional missions and achievements can reward Gold.

**Open boundary:** Gold payout after defeat or voluntary quit, exact reward multipliers, XP curve and other approved sinks if any. Keeping all Gold after defeat was proposed, not separately confirmed.

### DD-010 — Completing the permanent tree is a long-term goal

**Status:** ESTABLISHED. **Owner:** [progression/PERMANENT_SKILL_TREE.md](../progression/PERMANENT_SKILL_TREE.md).

A connected, PoE-inspired permanent tree lets players earn power over multiple runs. The owner wants to grind toward unlocking the entire tree and obtain effects that make enemy destruction faster and more satisfying. Candidate directions include damage, collision radius, additional swipe lines, chain and elemental upgrades. The tree is a dedicated system, not part of the run-card catalog.

**Guardrail:** Do not introduce a mandatory permanent class choice that prevents completion of the tree, or distribute new permanent combat bonuses through unrelated collection screens.

**Open boundary:** Node graph, prerequisites, prices, rank caps, stacking, unlock tiers, refund/respec policy and final completion cost.

### DD-011 — Hard introduces meaningful ordinary-enemy HP

**Status:** ESTABLISHED direction. **Owner:** [balance/DIFFICULTY.md](../balance/DIFFICULTY.md).

Easy and Normal generally favor rapid ordinary kills. At Hard and above, ordinary enemies should have meaningful durability; the owner's initial Hard target is roughly two to three base-strength swipes. Increase Elite frequency, enemy density, spawn rate and composition complexity as difficulty rises. Avoid relying exclusively on health inflation.

**Open boundary:** Full tier list, exact HP and spawn multipliers, reward rates and how a valid test swipe is measured. Nightmare/Inferno and earlier multiplier tables were illustrative. Elite frequency increases must remain consistent with the Elite identity as a minority threat.

### DD-012 — Earned strength must be preserved on replay

**Status:** ESTABLISHED. **Owners:** [balance/DIFFICULTY.md](../balance/DIFFICULTY.md), [balance/BALANCE_AND_PLAYTEST.md](../balance/BALANCE_AND_PLAYTEST.md).

Under equivalent mode, map, difficulty, elapsed time and encounter conditions, permanent or temporary power upgrades must not cause enemy stats to scale automatically to cancel that growth. A progressed player should be able to overpower enemies that were difficult earlier. Endless escalation based on elapsed time is compatible with this principle.

**Acceptance signal:** Compare an unupgraded and progressed profile under the same controlled encounter. The stronger profile demonstrates real combat advantage without a hidden compensating increase in enemy health.

## 6. Enemy and boss decisions

### DD-013 — Normal enemies are numerous and mostly simple

**Status:** ESTABLISHED. **Owners:** [enemies/ENEMY_SYSTEM.md](../enemies/ENEMY_SYSTEM.md), [enemies/ENEMY_BEHAVIORS.md](../enemies/ENEMY_BEHAVIORS.md).

Most normal enemies walk or run with uncomplicated behavior. Selected species may fly, evade, burrow, blink, phase or split into smaller enemies. Normal hordes provide the main opportunity for large combos and chain kills. Not every enemy requires advanced AI or a large animation library.

**Guardrail:** Avoid making the majority of normal enemies continually evade damage or interrupt the player. Child spawning, hidden targetability and precise status interactions require explicit rules.

### DD-014 — Elites are recognizable, rare and smarter

**Status:** ESTABLISHED. **Owner:** [enemies/ELITE_SYSTEM.md](../enemies/ELITE_SYSTEM.md).

Elites stand out visually, appear less frequently, have noticeably higher HP and give better rewards than ordinary enemies. Their behavior can use simple conditions and special actions such as healing, buffing, reproduction or summoning. Use their distinct identity and meaningful counterplay; do not make them merely ordinary sprites with more HP.

**Boundary:** Unique Elites are the current direction. Random Affix Elites were suggested but not approved. Exact size, durability, spawn ratios, reward multipliers and ability conditions remain open. State-machine architecture is a reasonable technical approach, not a reason to replace current AI unnecessarily.

### DD-015 — Map-themed packs share definitions across modes

**Status:** ESTABLISHED. **Owner:** [enemies/ENEMY_PACKS.md](../enemies/ENEMY_PACKS.md).

Group content according to Campaign map themes. Unlocked packs supply Endless enemies. The same enemy's base HP, behavior, status effects and reward definition must not diverge merely because it appears in another mode. Use explicit configured modifiers instead.

**Open boundary:** Whether and when packs mix across maps, final pack membership and exact spawn weights. Progressive cross-pack invasion was proposed but not explicitly selected.

### DD-016 — Boss visual identity and signature behavior

**Status:** ESTABLISHED visual/concept direction; tuning OPEN. **Owners:** [bosses/act01/INFESTATION_KING.md](../bosses/act01/INFESTATION_KING.md), [bosses/act02/ABYSSAL_BURROWER.md](../bosses/act02/ABYSSAL_BURROWER.md).

Act I: The Infestation King has a skeletal royal identity, heavy armor, burgundy cape and an exposed green infection core with outer rim; no front cage or bars over that core.

Act II: The Abyssal Burrower is a natural swamp-centipede-inspired boss. Its screen invasion is an actual viewport-layer encounter: the head enters from an edge or corner, above the HUD, faces the viewer and spits a temporary web onto the screen before retreating. This is not a web placed on the ground or merely around the cursor. Keep head animation and web effect separate. Restrictions on swipe must be bounded, visible and fully cleared on end/retry.

**Open boundary:** Exact boss skills, HP, phase thresholds, timings, summon types, input exceptions and actual asset mapping. Previous animation targets and a five-second web duration need individual specification and validation. Do not fabricate asset paths or claim the boss is wired in runtime.

## 7. Roguelite card and build decisions

### DD-017 — Simple, temporary Level Up choices

**Status:** ESTABLISHED. **Owners:** [progression/ROGUELITE_CARDS.md](../progression/ROGUELITE_CARDS.md), [ui/CARD_UI.md](../ui/CARD_UI.md).

Offer three eligible random upgrade choices where possible. Choose one and improve the current run. Temporary cards and their milestones reset when a new run starts. The presentation should emphasize the target mechanic, rank change and primary effect, not a unique fantasy alias for every upgrade variant.

Existing internal IDs must be retained or explicitly migrated. Preserve existing Reroll and View Build capabilities pending a scoped audit. Exact pool size, weighting and insufficient-choice handling belong to the card specification.

### DD-018 — Three rarity groups with functional roles

**Status:** ESTABLISHED taxonomy direction. **Owner:** [progression/ROGUELITE_CARDS.md](../progression/ROGUELITE_CARDS.md).

Common emphasizes damage; Rare emphasizes chains, propagation and reach; Epic emphasizes special-skill cooldown or activation. Do not add Legendary in the current target design. Use the same family identity/artwork where practical, with the functional delta and rarity distinguishing the choice. The owner does not want players memorizing many upgrade names.

**Open boundary:** Classification of every current upgrade, additional mechanics, exact effect values, caps and probabilities. The current 18 declared source cards are a migration baseline, not the approved final catalog. Epic need not always be the strongest choice in a specific run.

### DD-019 — Beginner Build Hints

**Status:** ESTABLISHED concept. **Owner:** [progression/BUILD_HINT_SYSTEM.md](../progression/BUILD_HINT_SYSTEM.md).

Provide short contextual help so beginners understand useful upgrade directions. Use actual current build and combat conditions, not arbitrary recommendations. Do not force selection or introduce fixed classes. The recommended presentation is one brief hint and at most one marked available card, with an option to disable hints.

**Open boundary:** Heuristic thresholds, default/toggle implementation, scoring, localization and smart offer weighting. A hint is not authorization to manipulate card RNG. Smart Card Pool remains proposed.

### DD-020 — Build Milestones transform gameplay

**Status:** ESTABLISHED concept. **Owner:** [progression/BUILD_MILESTONES.md](../progression/BUILD_MILESTONES.md).

Repeated investment in a power direction should lead to meaningful gameplay and VFX breakthroughs. The owner approved a simple Level Up experience inspired by Brotato, deeper progression inspired by Deep Rock Galactic: Survivor, and mass-destruction satisfaction inspired by Vampire Survivors. Do not copy those games' exact systems.

Meteor evolving from one impact into wider or multiple impacts is an illustrative direction. A mastery counter and thresholds such as 5/10/15 are proposed implementation examples, not confirmed defaults. Show truthful progress when an actual milestone rule is defined.

### DD-021 — Natural elemental synergy with a limited initial reaction set

**Status:** ESTABLISHED direction. **Owner:** [progression/BUILD_SYNERGY.md](../progression/BUILD_SYNERGY.md).

The owner approved effects that combine naturally and a small set of distinctive reactions instead of a separate recipe-based upgrade system. Natural examples: Gravity gathers enemies for Meteor or keeps them in Toxic Gas; additional swipe lines may complement Fire Trail. Initial special reactions: Fire + Toxic Gas (Combustion), Freeze + Explosion (Shatter), Thunder + Chain Reaction (Overload).

**Guardrail:** No new currency, dedicated synergy tree or mandatory memorization. Prevent unbounded reaction recursion, duplicate death/reward accounting and unreadable effects. Exact coefficients, eligibility, trigger order, consumption, cooldowns and budgets remain open. These reactions are not confirmed runtime features.

## 8. Game feel, presentation identity and supporting progression

### DD-022 — Escalating visual feedback and responsive combat

**Status:** ESTABLISHED direction. **Owners:** [gamefeel/GAME_FEEL.md](../gamefeel/GAME_FEEL.md), [gamefeel/VFX_SYSTEM.md](../gamefeel/VFX_SYSTEM.md).

The owner approved a satisfying destruction hierarchy: hits, ordinary kills, multi-kills, chain reactions, mass destruction and boss climaxes. Swipe width, additional lines and elemental feedback must reflect real mechanics. Maintain a side combo counter and use the center of the screen for significant transient announcements. Avoid continuously displaying large announcements or shaking the screen for every kill.

Visual clarity, reduced-effects options and reliable input take priority over cosmetic quantity. Exact effect thresholds, particle budgets, shake values and presentation durations remain open. SFX sourcing is explicitly deferred (DD-031).

### DD-023 — Mature Gothic art and reusable approved assets

**Status:** ESTABLISHED direction. **Owners:** [assets/ART_AND_ASSET_STANDARD.md](../assets/ART_AND_ASSET_STANDARD.md), [ui/UI_DESIGN_SYSTEM.md](../ui/UI_DESIGN_SYSTEM.md).

Use a mature dark-fantasy 2D visual identity, with restrained antique gold accents and legible interface elements. Maintain consistent approved silhouettes, proportions and camera perspective. Do not default to chibi art, excessive gold borders, or a controllable hero in the title screen.

Reuse approved assets and components. Visual examples, reference images, proposed UI placements and animation generation prompts are not automatically production assets. Verify actual file paths, alpha quality, state mapping and playback metadata before integration.

### DD-024 — Teach through the first Campaign experience

**Status:** ESTABLISHED concept. **Owner:** [ui/ONBOARDING.md](../ui/ONBOARDING.md).

The owner approved integrated first-run onboarding instead of a lengthy standalone tutorial. Teach swipe, chain reaction, first Level Up, special skills, Infection, Elite encounter, boss encounter and permanent upgrades through gameplay. Prompts should be concise, contextual and non-repetitive. Ordinary play must not depend on optional voice permission.

**Open boundary:** Exact tutorial triggers, skip/re-enable UX, first-run spawn setup and milestone accessibility. Do not guarantee a reward or successful action without the underlying game condition being met.

### DD-025 — Missions and achievements support voluntary discovery

**Status:** ESTABLISHED direction. **Owner:** [progression/MISSIONS_ACHIEVEMENTS.md](../progression/MISSIONS_ACHIEVEMENTS.md).

Optional combat, progression, challenge and build-discovery objectives provide extra goals. Gold is the principal economic reward. Cumulative milestones and hidden achievements are compatible with the concept. Do not require daily attendance, login streaks or expiring tasks in the initial design.

Mission progress and achievement conditions must use shared authoritative statistics. Exact thresholds, repeat rules, reward amounts and claim UX are open. Examples such as killing 5,000 enemies or surviving 20 minutes are not production targets.

### DD-026 — Bestiary records discovery, not a second permanent skill tree

**Status:** ESTABLISHED direction. **Owner:** [collection/BESTIARY.md](../collection/BESTIARY.md).

Organize enemy and boss discovery by Act or pack. Use existing approved master art and animations, behavior information and actual encounter/kill statistics. The owner approved the collection concept including long-term discovery and mastery. Collection may provide Gold rewards, but do not introduce a parallel permanent combat-stat bonus system outside the permanent skill tree by default.

**Open boundary:** Discovery/kill reveal conditions, mastery thresholds, exact rewards and final UI. Bronze/Silver/Gold/Master counts discussed earlier were illustrative.

## 9. Records, data, presentation and engineering

### DD-027 — Records and run analysis

**Status:** ESTABLISHED direction. **Owner:** [records/RECORDS_AND_HISTORY.md](../records/RECORDS_AND_HISTORY.md).

The owner approved personal records, run history and damage-source statistics. Record results by relevant mode, map and difficulty, and preserve final build information so players can understand and improve their runs. Damage breakdown is also useful for balance analysis. Online competitive systems are deferred.

**Open boundary:** Metric definitions (including overkill and synergy attribution), retention count, tie rules and exact record categories. All screens must read the same underlying result/statistics data.

### DD-028 — Preserve player progression across changes

**Status:** ESTABLISHED integrity constraint; detailed storage proposal OPEN. **Owners:** [data/SAVE_SYSTEM.md](../data/SAVE_SYSTEM.md), [data/STAT_TRACKING.md](../data/STAT_TRACKING.md).

Protect Gold, permanent ranks, Campaign unlocks and profile progress. Temporary run upgrades reset for a new run. Stable IDs and controlled save migrations must prevent loss of purchases or unlocks when display names or balance values change. Do not credit the same finalized result or claimed reward twice.

The conversation proposed local-first storage, versioned schema, important-event persistence, import/export and no active-run resume in the initial phase. The exact storage adapter, transaction design, resume policy, quit payout and migration behavior must be audited and specified before implementation. The user moved on to presentation without separately resolving those details.

### DD-029 — Complete opening-to-result presentation flow

**Status:** ESTABLISHED product scope; individual presentation details PROPOSED. **Owners:** [ui/GAME_OPENING.md](../ui/GAME_OPENING.md), [ui/MAIN_MENU_AND_SELECTION.md](../ui/MAIN_MENU_AND_SELECTION.md), [ui/GAMEPLAY_HUD.md](../ui/GAMEPLAY_HUD.md), [ui/MATCH_END_AND_SUMMARY.md](../ui/MATCH_END_AND_SUMMARY.md).

The owner explicitly requested game opening, menu, in-game UI and end-of-match presentation. The candidate flow is opening/title → menu → mode/map/difficulty → loading and match introduction → gameplay → outcome → unlocks/summary → retry, upgrade or menu. Preserve existing approved UI art. The gameplay HUD must communicate Infection, XP/Level, time, rewards, kills, combo and skill availability without introducing player HP.

Campaign success and failure require distinct presentation; Endless boss kills continue the run. The proposed Endless terminal label is Run Complete. Summary can show actual run stats, final build, damage breakdown, rewards, unlocks and next actions. Finalization must be independent of cosmetic animation and idempotent.

**Open boundary:** Exact screen layouts, cinematic duration, navigation order, result labels, transitions and Gold entitlement on defeat/quit. Do not hardcode mockup data or treat wireframes as final art. Verify with the current UI before changing it.

### DD-030 — Optimization is part of gameplay quality

**Status:** ESTABLISHED principle; benchmark targets PROPOSED. **Owner:** [engineering/PERFORMANCE.md](../engineering/PERFORMANCE.md).

More destruction must not mean less responsive control. Target HTML5 first, with mobile adaptation later. Protect simulation correctness and input before decorative effects. Profile bottlenecks before rewriting architecture; use appropriate spatial indexing, pooling, batching, asset loading and bounded event processing where evidence supports them.

Previously discussed 60 FPS standard, 30 FPS lower-tier, 100–2,000 enemy stress scenarios and 60–120 minute soak runs are proposed test targets, not measured performance or an approved hard enemy cap. No device matrix or measured results are available in this register. Reduced visual quality must not secretly change actual combat, reward or difficulty outcomes.

## 10. Scope and agent workflow

### DD-031 — Explicitly deferred work

**Status:** DEFERRED. **Owner:** [engineering/DEFERRED_FEATURES.md](../engineering/DEFERRED_FEATURES.md).

- Ultimate system: the owner explicitly postponed this. Earlier voice activation and Slime-inspired System interface ideas are historical concepts, not current implementation instructions. Preserve ordinary existing voice-cast skills.
- SFX assets: the owner will source them later. Preserve existing sound behavior and technical integration boundaries; do not acquire or generate new sounds on this task's authority.
- Online/global leaderboard, anti-cheat backend and cloud save: later-phase direction only.
- Monetization: historically discussed HTML5 advertising; no implementation plan, ad placement, pricing or reward-ad rule has been approved. Shop economy is unresolved.

Do not invent future Acts, new elements, extra currencies, random Affix Elites or unrelated systems to fill perceived gaps in the design.

### DD-032 — Modular documentation is the coding-agent context strategy

**Status:** ESTABLISHED workflow. **Owners:** [../AGENTS.md](../AGENTS.md), [../INDEX.md](../INDEX.md), [engineering/QA_STANDARD.md](../engineering/QA_STANDARD.md).

The owner rejected putting every rule into one large GDD because a coding agent may miss critical details. Maintain a compact root design, a decision register, and independently readable owning modules. Route tasks through INDEX and load only relevant dependencies. Keep English Markdown as the handoff format for Codex. Preserve approved requirements, source identifiers, historical revisions and asset references.

Do not assume a document in the separate Assset repository is automatically visible to the ZoomBurst runtime agent. Resolve both checkouts and merge applicable AGENTS instructions without overwriting unrelated existing rules.

### DD-033 — Evidence before implementation claims

**Status:** ESTABLISHED workflow. **Owners:** [core/IMPLEMENTATION_BASELINE.md](IMPLEMENTATION_BASELINE.md), [engineering/QA_STANDARD.md](../engineering/QA_STANDARD.md).

Audit current source, tests, configuration, save compatibility and relevant assets before changing code. Identify affected decisions and requirements. Implement a scoped change, verify the actual output, correct detected defects and record reusable confirmed lessons. Independent QA should check behavior, not simply repeat the implementer's claims.

Documentation inventory verification, successful commits, code declarations, passing compilation and actual gameplay verification are distinct results. Never report a feature as verified without evidence; list untested scenarios and blockers. This register is not a runtime audit.

## 11. Conflict and revision rules

When two documents or an older discussion disagree:

1. Identify the precise decision ID and affected feature.
2. Check whether a later explicit owner instruction changes that decision or merely explores a possibility. Record the approval basis. Do not treat a candidate example as a replacement.
3. If a newer approved rule supersedes an older one, keep the stable decision ID, preserve old wording in revision history, state the effective replacement, and identify dependent modules that need updates.
4. If no clear approval exists, classify the issue OPEN and preserve compatible existing behavior where possible. Avoid silently choosing numbers, removing a feature, or changing save data.
5. Review runtime conflicts separately from design conflicts. Inspect source and tests; a discrepancy is not authorization for a broad refactor.
6. Verify changed behavior and relevant regressions before marking implementation or QA evidence complete.

### Known examples of superseded or unapproved alternatives

| Topic | Do not use as current authority | Current decision |
|---|---|---|
| Endless boss order | First cycle follows Act order | Random eligible unlocked bosses, DD-008 |
| Card naming | Unique fantasy name for every upgrade | Functional family labels and delta, DD-017–018 |
| Card rarity | Legendary as an additional tier | Three groups only, DD-018 |
| Permanent progression | Automatic enemy scaling with tree power | Earned power remains visible, DD-012 |
| Extra currency | Gems, energy or tickets | Gold and in-run XP/Level, DD-009 |
| Cross-pack spawning | Fixed example percentages by minute | Map-themed packs; mixing OPEN, DD-015 |
| Elite modifiers | Random Affix Elite as mandatory architecture | Distinct Elite identity; affixes unapproved, DD-014 |
| Milestone ranks | Example 5/10/15 as hardcoded levels | Milestone concept established; thresholds OPEN, DD-020 |
| Ultimate | Build-dependent Ultimate or System overlay implementation | Deferred, DD-031 |
| SFX production | Generate a full sound pack now | Owner sources later, DD-031 |
| UI mockups | Example values and decorative wireframes as final assets | Reuse verified art, actual data and scoped UI spec, DD-023/029 |

## 12. Decision change record template

Use this for a later approved change; do not fill approval or test evidence speculatively.

```markdown
### Decision change: DD-XXX / revision N
- Date:
- Previous decision:
- Updated decision:
- Approval basis (owner instruction):
- Reason:
- Design status:
- Affected modules and requirement IDs:
- Source/config/save/asset compatibility impact:
- Implementation evidence (revision and paths, or not audited):
- Verification evidence (test environment and results, or not verified):
- Remaining open items:
```

## 13. Register verification checklist

- [ ] Every established decision traces to an owner instruction or approved design direction, not merely an assistant proposal.
- [ ] No illustrative numeric value has been promoted to a production default.
- [ ] Deferred topics are clearly excluded from implementation scope.
- [ ] Mode, enemy, card, progression and result rules are consistent with root GDD.
- [ ] Each decision has a stable ID and an owning module.
- [ ] Planned module links are checked against INDEX; missing modules are tracked during incremental delivery.
- [ ] Source and runtime status remain separate from design status.
- [ ] Later approved changes are logged and reflected in affected documents.

## 14. Revision history

| Version | Date | Notes |
|---|---|---|
| 0.2.0 | 2026-12-11 | Initial modular decision register, DD-001 through DD-033, consolidated against GDD V0.2.0 and the design discussions. |

The links to subsystem documents follow the planned INDEX paths. Some are intentionally unresolved until the remaining modules are delivered. This register does not mark those planned files as present. The final MANIFEST must verify actual file coverage and any missing dependencies.
