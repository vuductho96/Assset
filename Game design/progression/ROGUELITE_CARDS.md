# ZOOMBURST — Roguelite Cards & Temporary Upgrade Balance

| Metadata | Value |
|---|---|
| Document ID | RC-001 |
| Version | 0.2.0 |
| Date | 2026-12-11 |
| Status | ESTABLISHED card design; OBSERVED source baseline; PROPOSED candidate C01; OPEN final catalog, tuning and compatibility |
| Authority | [GAME_DESIGN](../GAME_DESIGN.md), [DECISIONS](../core/DECISIONS.md): DD-006, DD-009–010, DD-017–021 |
| Open decisions | [OPEN_ITEMS](../core/OPEN_ITEMS.md): OI-016–021 |
| Source evidence | [IMPLEMENTATION_BASELINE](../core/IMPLEMENTATION_BASELINE.md), pinned source revision [c5f2e0f](https://github.com/vuductho96/ZoomBurst/commit/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb) |
| Verification | Document consistency and candidate arithmetic; no runtime or balance simulation executed for this document |

## 1. Objective

A player should be able to understand three random upgrade choices in seconds, pick one, and return to destroying enemies. Choices should develop the player's current build rather than force a class, recipe or predetermined path. Investing repeatedly in a mechanic must lead to visibly stronger destruction and eventually meaningful build milestones. Permanent upgrades provide a stronger starting position; temporary cards remain the main source of growth inside a run. The complete Permanent Skill Tree must not make the card system irrelevant.

The player explicitly requested functional names, three rarity groups, simple choices, build guidance and meaningful evolution. Use recognizable shared art and a clear delta instead of creating a new fantasy name for every variation. The candidate C01 below invests in balance in the same spirit as the preceding Permanent Skill Tree B01. C01 is a proposal for an isolated balance lab, not an approved production catalog or instruction to overwrite source values. No new card mechanic, new element or Legendary tier is authorized by this specification.

### 1.1 Ownership

This document owns temporary card definitions, rank application, eligible pool construction, offer selection, reroll integration and balance. [ECONOMY](ECONOMY.md) owns Run XP and reward accounting; [PERMANENT_SKILL_TREE](PERMANENT_SKILL_TREE.md) owns starting modifiers; [CARD_UNLOCK](CARD_UNLOCK.md) owns durable eligibility; [BUILD_HINT_SYSTEM](BUILD_HINT_SYSTEM.md) owns guidance; [BUILD_MILESTONES](BUILD_MILESTONES.md) owns mastery and transformations; [BUILD_SYNERGY](BUILD_SYNERGY.md) owns reactions. [CARD_UI](../ui/CARD_UI.md) owns presentation; [COMBAT](../gameplay/COMBAT.md) and [SKILLS_AND_STATUS](../gameplay/SKILLS_AND_STATUS.md) own actual effects. [INFECTION](../gameplay/INFECTION.md) owns time and lifecycle. Use the routing rules in [INDEX](../INDEX.md) and [AGENTS](../AGENTS.md).

## 2. Requirement register

| ID | Requirement | Status |
|---|---|---|
| RC-R01 | Run XP/Level produces temporary card choices; no Gold purchase required for normal Level Up. | ESTABLISHED |
| RC-R02 | Three distinct eligible random choices where possible; choose exactly one. | ESTABLISHED; extra-choice legacy conflict OPEN |
| RC-R03 | Common emphasizes damage; Rare emphasizes reach/propagation; Epic emphasizes special activation/cooldown; no Legendary. | ESTABLISHED taxonomy; detailed mappings OPEN |
| RC-R04 | Use functional family labels, shared art, one primary delta and current-to-next rank. | ESTABLISHED |
| RC-R05 | Exclude maxed, locked and invalid cards; handle insufficient offers without deadlock. | ESTABLISHED intent; edge rules PROPOSED |
| RC-R06 | Preserve stable IDs, existing capabilities and player entitlements pending approved migration. | ESTABLISHED guardrail |
| RC-R07 | Card modifiers change actual combat stats via shared computation and reset on a new run. | ESTABLISHED |
| RC-R08 | Campaign reward cards become eligible for Endless after the required clear; Act II Toxic Gas is the known reward. | ESTABLISHED; legacy gating OPEN |
| RC-R09 | Contextual hints are advisory, never select a card or silently alter random weights. | ESTABLISHED |
| RC-R10 | Build milestones and elemental interactions consume real rank/effect events, not UI guesses. | ESTABLISHED direction |
| RC-R11 | Cards remain valuable at full permanent progression; no adaptive enemy scaling cancels earned power. | ESTABLISHED |
| RC-R12 | Card effects, secondary events and cooldowns remain bounded; feedback reflects actual behavior. | ESTABLISHED guardrail |
| RC-R13 | Tune using measured outcomes under controlled conditions; distinguish source values, proposals and verified results. | ESTABLISHED workflow |

## 3. Source baseline — preserve before changing

The pinned baseline is historical evidence, not a claim about the latest main branch. Re-read the current files before implementation. Existing functionality is significant: do not rebuild the card engine just to change naming and rarity.

| Source file | Observed responsibility |
|---|---|
| [balance.ts](https://github.com/vuductho96/ZoomBurst/blob/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb/src/config/balance.ts) | 18 card definitions, ranks and legacy combat values |
| [Game.ts](https://github.com/vuductho96/ZoomBurst/blob/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb/src/core/Game.ts) | checkLevel, drawOffers, choose, reroll; filtering by max rank |
| [RunStats.ts](https://github.com/vuductho96/ZoomBurst/blob/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb/src/progression/RunStats.ts) | Combines permanent and temporary modifiers; cardCount = 3 + passive choices |
| [upgradeCards.ts](https://github.com/vuductho96/ZoomBurst/blob/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb/src/ui/upgradeCards.ts) | Displays offers, rarity, name, rank, description, theme, Reroll and View Build |
| [rules.ts](https://github.com/vuductho96/ZoomBurst/blob/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb/src/core/rules.ts) | XP requirement = round(12 × 1.23^(level−1)) at the inspected config |
| [SkillManager.ts](https://github.com/vuductho96/ZoomBurst/blob/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb/src/skills/SkillManager.ts) | Active cast and cooldown application |
| [passiveTree.ts](https://github.com/vuductho96/ZoomBurst/blob/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb/src/config/passiveTree.ts) | Existing Prepared Mind, Expanded Choices and mechanic nodes |
| [CombatEvent.ts](https://github.com/vuductho96/ZoomBurst/blob/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb/src/core/CombatEvent.ts) | Root context, hit deduplication and proc budget |

### 3.1 Legacy catalog (OBSERVED, not C01)

| ID | Current name | Rarity | Max rank | Current declaration / effect |
|---|---|---|---:|---|
| `radius` | Cursor Expansion | Common | 8 | +15% field radius/rank |
| `power` | Destruction Power | Common | 6 | +1 damage per pulse/rank |
| `rapid` | Rapid Pulse | Common | 9 | Interval ×0.88/rank, floor 34 ms |
| `blastRadius` | Mega Blast | Common | 8 | +20% explosion radius/rank |
| `blastPower` | Blast Power | Rare | 6 | +1 damage per explosion/rank |
| `chain` | Chain Master | Rare | 3 | +10 percentage points chain chance/rank, clamp 100% |
| `critical` | Critical Blast | Rare | 5 | +12 percentage points chance/rank for triple blast damage |
| `double` | Double Detonation | Rare | 5 | +14 percentage points chance/rank of secondary explosion |
| `lightning` | Lightning Chain | Epic | 4 | 2 targets/rank, interval 1.4 s |
| `toxic` | Toxic Cloud | Epic | 5 | +18 percentage points chance/rank to leave poison on death |
| `gravity` | Gravity Well | Epic | 4 | Pull while held every 3.1 s; strength scales with rank |
| `fire` | Fire Trail | Epic | 4 | Ember damage 1/rank per pulse |
| `arcaneHaste` | Arcane Haste | Rare | 8 | Skill cooldown ×0.9/rank, floors 7/6/10 s |
| `meteorExpansion` | Meteor Expansion | Rare | 4 | +20% base Meteor radius/rank |
| `meteorOverload` | Meteor Overload | Common | 4 | +30% base Meteor damage/rank |
| `thunderCascade` | Thunder Cascade | Rare | 4 | +5 maximum Thunder targets/rank |
| `superconductor` | Superconductor | Common | 4 | +25% base Thunder damage/rank |
| `absoluteZero` | Absolute Zero | Epic | 4 | +0.5 s Freeze/rank, card duration ceiling 5 s |

Observed count: 6 Common, 7 Rare, 5 Epic. Source rarity weights are per card: Common 5, Rare 3, Epic 2; Rare and Epic also receive `rareWeight`. These are not fixed rarity percentages per offer. `drawOffers` samples without replacement from the eligible array. Existing `reroll` replaces offers from a fresh pool when possible and can retain old offers to fill the display. Existing `canReroll`, `rerollsRemaining`, passive first-level bonus, and `3 + passive choices` must be checked together; a field name is not proof that all paths enforce it consistently.

`checkLevel` currently consumes the XP threshold, increments level, draws offers, sets LEVEL_UP and emits a feedback event. Choosing a card increments its rank, clears offers, resumes play and checks for another level. Preserve surplus XP. Existing `RunStats` reads some upgrade values using array indexes; change these consumers to stable-ID lookups with parity tests before reordering definitions. An ID or display label change must not create a second effect.

### 3.2 Migration conflict register

| Gap | Safe disposition |
|---|---|
| Current fancy names vs simple target labels | Preserve internal IDs; update display metadata and localization only when scoped. |
| Source rarity differs from target roles | Prototype proposed mapping, do not change offer probability indirectly without measuring. |
| Legacy power +1/rank and permanent flat bonuses | Compare effective stats across legacy and B01+C01; avoid double counting or surprise nerfs. |
| Expanded Choices grants more than three cards | Preserve legacy entitlement; owner must approve retirement, replacement or migration. B01+C01 tests use exactly three as target. |
| Prepared Mind affects rerolls | Audit actual count/first-level behavior; do not silently remove or promise an unused extra reroll. |
| Toxic is currently offered by max-rank filtering | Add unlock authority only with an approved migration; no duplicate `toxicGas` ID. |
| Existing passives depend on card IDs | Preserve Event Horizon/Gravity, Pandemic/Toxic and effect linkage; verify inactive mechanics are handled. |
| Same names in permanent and temporary progression | Keep separate namespaces; e.g. permanent Absolute Zero and temporary `absoluteZero` rank are not the same purchase. |

## 4. Player experience and rarity

The card shows a family and a functional modifier: **METEOR — +Damage**, **METEOR — +Radius**, **SKILLS — −Cooldown**. One art identity per family where practical. A rarity label is visible, not color alone; use Common neutral gray/silver, Rare blue, Epic purple as presentation direction, with green for positive rank change. Use a single primary delta, an accurate current-to-next rank, and at most a concise optional contextual hint. Do not show a large unrelated paragraph, mandatory build class, hidden recipe or multiple currencies.

| Rarity | Functional role | Illustrative presentation |
|---|---|---|
| Common | Direct damage, reliable damage improvement | SWIPE +Damage; METEOR +Damage |
| Rare | Coverage, targets, propagation, additional explosion | SWIPE +Radius; THUNDER +Targets |
| Epic | Special mechanic activation, skill cooldown, meaningful duration | TOXIC GAS Activate; SKILLS −Cooldown |

Common is not a low-quality outcome. For an isolated high-HP enemy, a Common damage card may beat a Rare radius card or Epic proc. Rarity is a description of effect type and offer weight, not a strict power ranking. `rapid` and `critical` are candidate Common throughput effects; Freeze duration is candidate Epic special uptime. These classifications are explicit C01 exceptions/interpretations of the general direction, pending approval. No new rarity.

## 5. Candidate C01 — catalog and power envelope (PROPOSED)

C01 keeps all 18 legacy IDs to isolate tuning from content creation. It tests a reclassified and retuned version against the exact baseline and B01. It does not authorize a live migration. All numbers in this section are candidate values for a controlled experiment, not confirmed design. Do not insert values into production configs without review of measured results.

### 5.1 Candidate catalog

| Stable ID | Family / primary delta | C01 rarity | Max | Proposed effect |
|---|---|---|---:|---|
| `power` | SWIPE / +Damage | Common | 6 | +25% starting swipe damage per rank, additive in temporary bucket |
| `rapid` | SWIPE / +Pulse Rate | Common | 5 | Interval ×0.92 per rank, existing 34 ms minimum |
| `radius` | SWIPE / +Radius | Rare | 5 | +10% starting collision radius per rank |
| `blastPower` | EXPLOSION / +Damage | Common | 6 | +25% starting explosion damage per rank |
| `blastRadius` | EXPLOSION / +Radius | Rare | 5 | +12% starting blast radius per rank |
| `chain` | CHAIN / +Propagation | Rare | 3 | +8 percentage points per rank, final probability clamp |
| `critical` | EXPLOSION / +Crit Chance | Common | 5 | +8 percentage points per rank, retain 3× blast crit in first trial |
| `double` | EXPLOSION / +Second Blast | Rare | 4 | +10 percentage points per rank, retain secondary recursion restrictions |
| `lightning` | LIGHTNING CHAIN / Activate or +Targets | Epic | 4 | Rank 1 activates; 2 targets per rank, 1.4 s interval, existing radius/damage baseline |
| `toxic` | TOXIC GAS / Activate or +Trigger Chance | Epic | 5 | Rank 1 activates; 15 percentage points per rank, existing radius/duration/damage baseline; Act II eligibility |
| `gravity` | GRAVITY WELL / Activate or +Pull | Epic | 4 | Rank 1 activates; relative pull strength 1 + 0.15 × (rank−1); existing interval/radius/duration |
| `fire` | FIRE TRAIL / Activate or +Damage | Epic | 4 | Rank 1 activates; pulse damage factor 1 + 0.35 × (rank−1), preserve existing tick/duration |
| `arcaneHaste` | SKILLS / −Cooldown | Epic | 5 | All active skill cooldowns ×0.92 per rank, existing configured floors |
| `meteorExpansion` | METEOR / +Radius | Rare | 5 | +10% starting Meteor radius per rank |
| `meteorOverload` | METEOR / +Damage | Common | 5 | +25% starting Meteor damage per rank |
| `thunderCascade` | THUNDER / +Targets | Rare | 4 | +4 targets per rank; actual chain still requires eligible unique targets |
| `superconductor` | THUNDER / +Damage | Common | 5 | +22% starting Thunder damage per rank |
| `absoluteZero` | FREEZE / +Duration | Epic | 4 | +0.35 s per rank; apply existing approved-for-test duration bounds and boss rules |

Counts: 6 Common, 6 Rare, 6 Epic; 84 total rank purchases across 18 IDs. (A purchase here means one in-run choice, not a Gold transaction.) With toxic locked, the eligible catalog is smaller. Catalog rank total is not a required attainable level or a target for every run. It does not include milestone thresholds or any future card. No split of Arcane Haste into three new IDs is assumed; the shared cooldown card has a clear single functional delta. If individual skill cooldown cards are desired later, open a catalog decision rather than quietly adding them.

Rank 0 means a passive activation effect is absent. Damage or radius cards modifying an already available active skill do not unlock that skill; the existing skill buttons are available by current runtime rules. For a passive, rank 1 must activate the actual mechanic and rank 2+ must improve a truthful measurable parameter. UI must say Activate at rank 0 and show the actual improvement thereafter. Existing effect families are not renamed internally. Candidate `gravity` and `fire` rank math replaces, rather than stacks on, the legacy rank scaling in an isolated test. If that changes an existing mechanic significantly, document the difference and compare playtests.

### 5.2 Candidate formulas and stacking

Use one typed runtime stat calculation with explicit units and modifier ownership. `S0` denotes the starting value after the permanent layer for the current mode/profile, not raw base and not a legacy-plus-B01 double stack. Card increments in the same bucket are additive; different mechanic buckets combine only as specified. Do not apply a percentage twice in RunStats and the skill manager.

```text
swipeDamage = S0_swipeDamage × (1 + 0.25 × rank(power))
swipeRadius = S0_swipeRadius × (1 + 0.10 × rank(radius))
pulseInterval = max(0.034 s, S0_interval × 0.92^rank(rapid))
blastDamage = S0_blastDamage × (1 + 0.25 × rank(blastPower))
blastRadius = S0_blastRadius × (1 + 0.12 × rank(blastRadius))
chainChance = clamp(S0_chainChance + 0.08 × rank(chain), 0, 1)
blastCritChance = clamp(S0_blastCritChance + 0.08 × rank(critical), 0, 1)
secondBlastChance = clamp(S0_secondaryChance + 0.10 × rank(double), 0, 1)
meteorDamage = S0_meteorDamage × (1 + 0.25 × rank(meteorOverload))
meteorRadius = S0_meteorRadius × (1 + 0.10 × rank(meteorExpansion))
thunderDamage = S0_thunderDamage × (1 + 0.22 × rank(superconductor))
thunderTargets = S0_thunderTargets + 4 × rank(thunderCascade)
cooldown(skill) = max(skill.minimumCooldown, S0_cooldown(skill) × 0.92^rank(arcaneHaste))
freezeDuration = clamp(S0_freezeDuration + 0.35 s × rank(absoluteZero), 0, chosenDurationLimit)
```

The freeze duration limit and boss-specific limit must be selected from inspected baseline rules for the experiment and reported; the final policy remains OPEN. Legacy `RunStats` uses different ordering and multiplicative buckets, including card-duration and overall duration caps. Do not confuse these formulas with existing source. `S0` for chance must use the correct blast-specific probability, not a direct Swipe critical modifier. C01 does not add new universal crit bonuses. If B01 conditional damage applies, test conditional and unconditional layers separately to avoid multiplying multiple conditional effects on every target.

### 5.3 Arithmetic sanity checks (not gameplay measurements)

| Case | Arithmetic | Implication |
|---|---|---|
| B01 permanent Swipe +45%, C01 Power rank 6 | 1.45 × 2.50 = 3.625× base | Meaningful in-run power; test ordinary Hard targets and Boss |
| B01 collision radius +30%, C01 Radius rank 5 | 1.30 × 1.50 = 1.95× radius, 3.8025× circle area | Coverage may dominate dense hordes; not 3.8× guaranteed kills |
| B01 blast radius +22%, C01 Blast Radius rank 5 | 1.22 × 1.60 = 1.952× radius, 3.810304× circle area | Must test explosion/chain interactions and hit workload |
| C01 Rapid rank 5, no permanent interval change | 100 ms × 0.92^5 ≈ 65.9 ms, ~1.52× pulse frequency | Damage throughput depends on contact time, caps and target availability |
| Base chain chance 0.70, B01 +0.10, C01 Chain rank 3 | min(1, 0.70 + 0.10 + 0.24) = 1 | Last rank can have reduced/no incremental gain; use effective previews |
| C01 Critical rank 5, zero other blast crit, 3× multiplier | 1 + 0.40 × (3−1) = 1.8× expected blast damage | Variance/overkill/secondary overlap mean actual kills differ |
| B01 skill cooldown −15%, C01 Haste rank 5, Meteor base 15 s | max(7, 15 × 0.85 × 0.92^5) ≈ 8.40 s | Nearly 1.79× casts per unit time if always used, not guaranteed DPS |
| B01 elemental damage +35%, C01 Meteor damage rank 5 | 1.35 × 2.25 = 3.0375× base damage | Keep milestone and combustion multipliers separate and bounded |

These examples intentionally show that individually reasonable percentages may create extreme combined coverage and event volume. Test maxed radius + additional Swipe + chain + elemental combos; do not use the arithmetic as evidence of balanced gameplay. Compared with legacy flat +1 per power rank, C01 is a smaller damage increase at base strength. Preserve legacy behavior outside isolated experiments; the target is satisfying progression, not a mandatory nerf. Adjust temporary ranks/values upward if actual evidence shows that C01 weakens fun excessively.

## 6. Offer pool, sampling and progression

### 6.1 Eligibility contract

Construct eligible offers from a validated registry and a run snapshot, not from the UI. Include only IDs present in the current registry, enabled by the mode/approved unlocks, below max rank and with a valid effect consumer. A card that modifies a currently available active skill is eligible even if that skill has never been cast. Activation cards at rank 0 are not filtered out merely because the mechanic is not active yet. A hypothetical dependent upgrade for an unavailable passive is ineligible until the required activation or other explicit prerequisite is met. Do not invent new prerequisites for existing cards. `toxic` eligibility belongs to CARD_UNLOCK; an unapproved gating change must not ship.

Candidate no-benefit policy (OPEN): if a card's only effect is already at the final cap, exclude it or show a real additional benefit from an approved design. Do not award a meaningless rank or pretend a clamped value increased. If a card can partially reach a cap, show the actual delta and retain eligibility while it is positive. Evaluate caps against the actual current run modifiers. Do not auto-grant an alternate card or convert it to Gold. Milestone contribution may complicate no-benefit filtering; resolve in BUILD_MILESTONES before excluding a card that genuinely advances an approved milestone. Avoid filtering an entire power family due to one capped card.

### 6.2 Weighted sampling without replacement

C01 first comparison keeps legacy per-card base weights 5/3/2, reclassified by candidate rarity, with no new smart weighting. Compare legacy rareWeight on/off separately; B01 must not accidentally inherit extra probability through a second layer. Weighting is per eligible card, not per rarity tier. With all 18 candidate cards eligible and equal legacy bonus disabled, the first draw has Common 30/60 = 50%, Rare 18/60 = 30%, Epic 12/60 = 20%. If Toxic is locked, first-draw weights become 30/58, 18/58, 10/58. The second and third draws have different denominators; these percentages are not probabilities of at least one Epic in a hand. Maxing cards, unlocks and reclassification naturally shift the distribution.

```text
eligible = validated eligible definitions in stable registry order
while eligible is nonempty and offers.length < approvedChoiceCount:
    total = sum(positive finite weight(card) for eligible)
    choose one card using seeded weighted draw in [0,total)
    append its stable ID; remove that ID from eligible
return immutable offer snapshot
```

Handle non-finite or zero weights explicitly: reject invalid config in validation rather than permit an out-of-bounds index. Inject the run's random source; render and hints must not consume offer RNG. Stable order plus fixed seed makes reproducible tests possible. Do not use repeated random retries to guarantee unique offers if the pool is exhausted. At most three distinct offers in target C01. Existing extra-choice entitlement stays in legacy branch until resolved. No fixed guarantee of one card per rarity, no forced class, no pity timer, no purchased rarity or dynamic recommendation weight unless separately approved. Reroll rules must not use a second independent eligibility implementation.

### 6.3 Level-up and selection lifecycle

Conceptual states: XP accrual → threshold reached → valid eligible pool → pending offer session → one choice → committed rank/event → another queued Level Up if applicable → return to PLAYING. Keep a unique offer-session token and validate selection against the exact visible snapshot. Disable duplicate clicks after commit. A stale offer or a second input from the same modal cannot change another rank. On invalid action, show a truthful reason and preserve the valid session. Prefer the existing state machine and clock ownership; pause/cast behavior follows INFECTION and SKILLS_AND_STATUS. UI must not mutate XP or stats.

Surplus XP stays available for subsequent levels; do not overwrite it with zero. No XP is consumed twice on reroll or modal re-render. If one or two eligible cards remain, present those only. If none remain, do not open an empty modal, invent a reward, generate an unapproved card or loop forever. Candidate policy is to preserve surplus XP and resume gameplay with a truthful maxed-pool indicator while waiting for approved exhausted-pool behavior; whether Level continues to count, whether the player receives other rewards and how to avoid repeated per-frame rechecks remain OPEN. An explicit exhausted flag/cache can prevent wasted work until eligibility changes. Do not alter existing legacy behavior in unrelated work.

### 6.4 Reroll and View Build

Keep existing controls pending scoped audit. Baseline comparison uses one standard reroll per offer session; any extra entitlement must be separately accounted for and verified before migration. Do not charge Gold or introduce reroll tokens. Proposed C01 reroll: prefer eligible IDs not in the current hand; fill remaining slots from still-eligible old IDs if needed, without duplicates; disable if no new alternative exists. Consume reroll only on successful replacement, never on a rejected action or re-render. Do not change rank or level. A reroll cannot bypass unlocks or max ranks. Show correct remaining count. View Build is read-only navigation within the same session: show owned temporary ranks, functional family and approved milestone progress; return to the same offer snapshot, without consuming RNG or changing XP. The full C01 reroll policy is OPEN pending compatibility testing.

## 7. Build progression, milestones and synergy

Cards are not an independent class tree. Any build can combine Swipe, Chain, Meteor, Thunder, Freeze, Toxic Gas, Gravity and Fire Trail when eligible. No recipe screen, no new currency, no extra tier. Early choices should offer clear direction but not lock the player into it. Mid-run choices should reinforce a strategy or repair weaknesses. Late-run choices should deliver increasingly spectacular destruction, with the build milestones owner defining actual mechanics and thresholds.

Emit a committed card event only after rank mutation succeeds. Proposed event shape (adapt to existing event architecture):

```ts
type CardSelected = {
  runId: string;
  offerSessionId: string;
  cardId: string;
  familyId: string;
  previousRank: number;
  newRank: number;
  level: number;
  gameTime: number;
};
```

Consumers: shared stats invalidation, mastery evaluator, feedback, current-build summary and analytics. Do not grant mastery merely on offer, reroll, preview or UI render. Do not hardcode 5/10/15 thresholds in this module. If a card unlocks a family, only actual effect activation and approved contribution rules determine progress. UI may preview a breakthrough only when the milestone evaluator returns true for that choice. Card rank, family mastery, run Level and permanent node rank are distinct quantities.

Natural combinations (Gravity + Meteor, Gravity + Toxic, Additional Swipe + Fire Trail) work because real effects overlap. Special reactions (Fire + Toxic Gas, Freeze + Explosion, Thunder + Chain) are owned by BUILD_SYNERGY; no duplicate implementation in card code. Existing similarly named permanent passives do not prove equivalence. Provide source IDs and configured effect strength, not fake bonus DPS. Secondary effects retain root ownership, target sets and proc limits. Damage/death/reward attribution remains centralized. Never use a permanent node plus temporary card to trigger the same secondary event twice unless explicitly configured as a new distinct event.

### 7.1 Beginner hints

Pass the actual eligible offer snapshot, current ranks, available skills, and relevant telemetry to the hint service. Possible reasons: enemies require multiple hits → damage; crowd is dense → chain or blast; enemies dispersed → radius; casts often unavailable → cooldown; milestone near → truthful breakthrough. Only display a recommendation if evidence supports it; do not equate Epic with recommended. Disable hints without altering RNG, offers or game outcome. Keep the hint optional and concise. The heuristic, scoring and toggle behavior belong to BUILD_HINT_SYSTEM.

## 8. Balance protocol (C01 versus baseline)

### 8.1 Isolate experiments

Compare legacy source as pinned or re-audited, legacy with display-only taxonomy changes, C01 card changes without permanent changes, and C01+B01. Keep legacy save fixtures separate. Do not compare a stronger enemy configuration against a weaker one and attribute differences to cards. Include the current extra-choice/reroll entitlements in a compatibility run. Use the same seed, map, difficulty, time, input path, spawn schedule and build selection policy for controlled comparisons. When measuring random builds, use matched seeds across variants but note that changed pools consume RNG differently; log both offer history and combat random stream where practical.

| Scenario | Required comparison | Primary metrics |
|---|---|---|
| New player, ordinary horde | Baseline vs first 1/3/5 cards | Kill time, hits per target, infection slope, time to next level |
| Hard normal enemies | Base vs damage cards, same HP | Actual swipes and pulses separately, survival, Gold/min |
| Sparse vs dense packs | Radius vs chain vs raw damage, equal number of picks | Unique hits, unique kills, overlap, event load |
| Elite and Boss | Direct damage vs active skills vs chain | TTK, cast availability, overkill, interruption/status uptime |
| Elemental build | Meteor/Thunder/Freeze with and without haste | Actual casts/min, effective damage, useful targets |
| Hybrid build | Gravity+Meteor, Fire+Toxic, Freeze+Explosion, Thunder+Chain | Incremental synergy value and bounded proc work |
| Full permanent B01 | Zero cards vs first five cards vs late build | Relevant performance gain, card value, no hidden enemy scaling |
| Max ranks | All reachable card effects at configured caps | Cooldown floors, probability clamps, finite calculations, stress |
| Locked/limited pool | Fresh vs Act II clear vs legacy entitlement fixture | Eligibility, reroll validity, no empty modal deadlock |
| Long Endless | Early/mid/late elapsed time with evolving build | Infection, event queue, memory, frame times, build diversity |

Run one deterministic directed build per specialization first, then a randomized batch. Suggested initial sample: 30 paired seeds per comparable scenario for screening, expand to 100+ where variance or decisions warrant; these are proposed test sizes, not statistical guarantees. Report sample size, seed IDs, configuration revision, effect caps, input model, mean/median/p95 where meaningful and outliers. No claim of live balance based on a spreadsheet alone. Use real engine tests, not an unrelated simplified simulator as final evidence.

### 8.2 Candidate review gates

- Hard base-strength target remains about two to three swipes per ordinary enemy under defined conditions; do not redefine swipe as damage pulse to meet the number. Permanent and card investment can reduce that requirement. Do not increase enemy HP based on the player's build.
- A Common damage card must be useful in its intended context. A Rare coverage card should outperform it in some dense/sparse geometry scenario, and an Epic activation should create a meaningful distinct mechanic. None must win universally.
- At full B01 progression, first five relevant temporary cards should still deliver a measurable gain; the earlier PST exploratory gate is at least 10% in a selected performance metric against the same profile without cards. Treat it as a diagnostic, not a requirement that every card adds 10% DPS. If this fails, investigate caps, overkill, skill usage and baseline before changing values.
- Investigate any card/family that dominates every equal-pick scenario or gives disproportionately greater benefit per rank. Do not force identical DPS across damage, radius, freeze and utility. Record when a strong synergy is intended fun rather than a defect.
- A rank at cap must not misrepresent benefit. A rank increase must never inadvertently reduce expected intended power, unless an explicit approved tradeoff is displayed. Permanent+temporary effects must not double apply the same stat.
- No infinite secondary reaction, uncontrolled zone growth, unbounded event queues or duplicate Gold/XP. Use [PERFORMANCE](../engineering/PERFORMANCE.md) for profiling and visual quality policy; never fix FPS by dropping valid damage or silently deleting enemies.

### 8.3 Tuning order

1. Correct eligibility, ID bindings, rank application, and actual effect bugs before measuring balance.
2. Establish base damage/HP and pulse definitions; do not tune multiple unknown layers simultaneously.
3. Test per-rank deltas and cap interactions, then cost/opportunity of one card pick.
4. Test offer distribution and exhausted-pool behavior. Change weights only when distribution is the observed problem.
5. Combine with B01 permanent profiles; verify no legacy modifier overlap.
6. Introduce approved milestone and synergy rules incrementally, test each in isolation and combination.
7. Re-test early, late and long runs and compare human playtest feedback. Preserve the pleasure of a powerful build.

## 9. Data, UI and lifecycle boundaries

Suggested definition fields (PROPOSED): stable ID, family ID, localized display keys, rarity, max rank, effect ID, value/unit, activation flag, required unlock/prerequisite, artwork reference, validator and status. Use typed schema and explicit effect handlers, not arbitrary executable strings or parallel copies in UI. Store only ranks/offer state in the ephemeral run; durable profile stores eligibility, not temporary power. Existing snapshot policy must be audited for active-run resume; no new resume system implied. Preserve history/final build labels using stable IDs and versioned definitions so a rename does not corrupt records.

At level-up, preview actual current and next effective values from shared stats computation (including caps). If a card only activates a mechanic, show Activate and a short factual behavior rather than a fake percentage. For a max target count, label maximum, not guaranteed struck targets. For chance, use percentage points, not relative percent. Show next rank in green only as appropriate; selection glow belongs only to the current selection. Use approved art paths; no new asset generation required for each rank. Make cards accessible with pointer/touch and supported keyboard focus. No autoplay. Modal must capture intended card inputs without leaving swipe stuck active after resume. Cooldowns, infection and enemies follow shared gameplay state; do not implement a second clock.

Clear pending offers, temporary ranks, offer token, rerolls, temporary mastery and card-specific scheduled work on new run/end as owned by the respective systems. Stats snapshot for summary must be taken before cleanup. Campaign/Endless share definitions and temporary application. A campaign unlock changes future eligibility, not the current run's already committed card choice unless the approved unlock policy explicitly allows that. Debug/practice runs respect existing settlement exclusion; temporary rank acquisition cannot grant durable Gold or unlock by itself.

## 10. Acceptance test catalog (NOT EXECUTED)

Every row is a test design, not a pass report. Use the actual current source and agreed config variant. Where a policy is OPEN, test the selected candidate in an isolated branch and record the policy; no production acceptance claim until approved.

| Test ID | Scenario | Expected evidence |
|---|---|---|
| RC-T01 | Registry loaded | 18 baseline IDs accounted for, no duplicate or unknown effect ID |
| RC-T02 | Invalid max rank/value/weight | Validation rejects unsafe definitions with actionable error |
| RC-T03 | Existing ID name change | Same actual rank/effect lookup, no duplicate mechanics |
| RC-T04 | Catalog reordering | Stable-ID effect results unchanged for display-only change |
| RC-T05 | XP threshold not reached | No offer session or rank mutation |
| RC-T06 | Exact XP threshold | One valid level increment and offer session |
| RC-T07 | Surplus XP | Successive eligible selections retain remaining XP |
| RC-T08 | Eligible pool >=3 | Three distinct actual eligible IDs in target C01 |
| RC-T09 | Maxed card | Cannot be offered or selected |
| RC-T10 | Locked Toxic on fresh fixture | Excluded under approved gating test policy |
| RC-T11 | Act II clear | Toxic ID eligible, not automatically ranked |
| RC-T12 | Legacy Toxic entitlement | Migration preserves or explicitly resolves prior access |
| RC-T13 | Activation card at rank zero | Eligible when unlocked, applies actual effect at rank one |
| RC-T14 | Active skill not yet cast | Relevant skill card remains eligible under existing availability |
| RC-T15 | One or two remaining cards | Only distinct available choices, no fake filler |
| RC-T16 | Exhausted pool | No empty blocking modal or repeated selection loop |
| RC-T17 | Fully capped effect | Actual benefit/milestone checked; no misleading tooltip |
| RC-T18 | Fixed RNG seed | Reproducible offer sequence for same config and inputs |
| RC-T19 | Weighted draw batch | Empirical first-draw distribution consistent with per-card weights within reported uncertainty |
| RC-T20 | Hint toggle | Same offer sequence and eligibility; no random draws by hint |
| RC-T21 | Rapid double click | Exactly one rank commit and one event per offer session |
| RC-T22 | Stale selection after reroll | Rejected, no XP/rank loss or extra choice |
| RC-T23 | Invalid ID / unoffered ID | Rejected, current valid session preserved |
| RC-T24 | Reroll valid | New alternatives where available, no duplicates, correct remaining count |
| RC-T25 | No reroll alternatives | Disabled/rejected without consuming reroll |
| RC-T26 | View Build back navigation | Same hand and ranks, no RNG or XP consumption |
| RC-T27 | Expanded Choices legacy profile | Existing entitlement preserved pending migration; C01 fixture separate |
| RC-T28 | Prepared Mind fixture | Actual first-level reroll behavior audited and not silently lost |
| RC-T29 | Power and radius | Real damage/collision match stats and next-rank preview |
| RC-T30 | Rapid Pulse maximum | Effective interval respects floor and actual input sampling |
| RC-T31 | Chain chance near cap | Clamp, correct probability-point delta, bounded propagation |
| RC-T32 | Critical and Double | Correct source-specific chances, no recursive secondaries |
| RC-T33 | Lightning and Thunder | Passive vs active separate; no duplicated target damage inside one context |
| RC-T34 | Toxic/Fire/Gravity ranks | Actual activation and rank scaling match selected config |
| RC-T35 | Cooldown floor | All three skills respect individual floor under B01+C01 |
| RC-T36 | Freeze duration | Normal/boss limits respected; correct status expiry |
| RC-T37 | Permanent + card combination | Single effective stat path, no legacy double stacking |
| RC-T38 | Milestone at selected rank | One real rank event, no milestone from preview/reroll |
| RC-T39 | Synergy under overlapping kills | No infinite proc or duplicate Gold/XP/death |
| RC-T40 | End run / retry | Final build snapshot retained; all temporary ranks and sessions cleared for next run |
| RC-T41 | Pause, focus loss, touch cancel | No accidental selection/cast or stuck Swipe on resume |
| RC-T42 | Full-tree early card comparison | Report measured gain, overkill and controlled conditions; no adaptive HP |
| RC-T43 | Maxed radius + chain + extra Swipe | Measure frame time and event counts; no lost valid rewards or input |
| RC-T44 | Long Endless and repeated retries | No unbounded memory, stale cards, offer sessions or timers |
| RC-T45 | Result and records | Stable ID/rank snapshot matches final actual build, no durable temporary upgrades |
| RC-T46 | Functional UI labels | Real delta, correct rarity/rank and no new Legendary or forced recommendation |

## 11. Delivery checklist for Codex

Read current `balance.ts`, `Game.ts`, `RunStats.ts`, passive allocation/effects, current `upgradeCards.ts`, relevant tests and any newer balance reports. Record actual revision. Compare all 18 IDs and effects to this baseline; do not assume main is unchanged. First deliver a scoped audit and compatibility mapping, then a reversible display/data separation and stable-ID lookup refactor only if the task calls for it. Run baseline tests before experiments. Keep C01 separate from production config and legacy saved profiles; use fixtures. Resolve unlock/extra-choice/reroll migration before switching live behavior. Use [BALANCE_AND_PLAYTEST](../balance/BALANCE_AND_PLAYTEST.md) and [QA_STANDARD](../engineering/QA_STANDARD.md) for evidence and independent verification.

Handoff must include actual tested config, per-card old/new value mapping, offer distribution, maxed/locked cases, measured B01 interaction results, visual evidence if UI changed, regression tests, and explicit remaining decisions. Relevant commands from the historical repo include `npm test`, `npm run test:e2e`, `npm run balance`, `npm run balance:passives`, `npm run build`; confirm current package scripts first. A passing build is not evidence of balanced gameplay. Do not claim this document implements the catalog or authorizes a live migration.

## 12. Outstanding decisions and revision record

OI-016 catalog/rank values/taxonomy, OI-017 weights/rerolls/edge cases, OI-018 Act I reward and Toxic migration, OI-019 hint policy, OI-020 mastery thresholds, OI-021 reaction coefficients remain OPEN. C01 card values, sample size and gates are author-proposed to support the requested balance work. The final migration, branch ordering, presentation and all tuning require evidence and owner review. Ultimate and additional elements remain deferred/out of scope per [DEFERRED_FEATURES](../engineering/DEFERRED_FEATURES.md). No code or assets modified.

| Version | Date | Change |
|---|---|---|
| 0.2.0 | 2026-12-11 | Initial modular card specification; source-based catalog, isolated C01 balance candidate, weighted selection, compatibility and acceptance cases. |
