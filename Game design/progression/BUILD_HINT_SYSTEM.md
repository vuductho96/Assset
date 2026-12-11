# ZOOMBURST — Build Hint System & Contextual Guidance

| Metadata | Value |
|---|---|
| Document ID | BH-001 |
| Version | 0.2.0 |
| Date | 2026-12-11 |
| Authority | [GAME_DESIGN](../GAME_DESIGN.md), [DECISIONS](../core/DECISIONS.md): DD-017–021, DD-024 |
| Open items | [OPEN_ITEMS](../core/OPEN_ITEMS.md): OI-016–021, OI-036 |
| Status | ESTABLISHED advisory concept; PROPOSED heuristic H01; OPEN thresholds, settings and final presentation |
| Verification | Specification and cross-reference review only; no runtime experiment |

## 1. Objective and ownership

Help a beginner make a useful choice in seconds without reading a guide, memorizing a recipe, or surrendering agency. The recommendation should explain a real benefit in the current encounter: damage when enemies survive repeated hits, area when targets are dispersed, propagation when a dense horde can be cleared, or a real breakthrough when a card completes a milestone. Experienced players must be able to ignore or disable it. A strong recommendation is an explanation of available opportunity, not a promise of victory or an optimized solution to every possible future wave.

This module owns the advisory evaluator, evidence quality, reason codes and the contract between card offers and recommendation presentation. [ROGUELITE_CARDS](ROGUELITE_CARDS.md) owns rank, random offers and rerolls; [CARD_UNLOCK](CARD_UNLOCK.md) owns eligibility; [BUILD_MILESTONES](BUILD_MILESTONES.md) owns preview of real transformations; [BUILD_SYNERGY](BUILD_SYNERGY.md) owns reaction rules; [COMBAT](../gameplay/COMBAT.md) and [INFECTION](../gameplay/INFECTION.md) own authoritative simulation; [SKILLS_AND_STATUS](../gameplay/SKILLS_AND_STATUS.md) owns cast rules; [STAT_TRACKING](../data/STAT_TRACKING.md) owns shared telemetry; [CARD_UI](../ui/CARD_UI.md) owns layout and [ONBOARDING](../ui/ONBOARDING.md) owns first-run instruction. Read [AGENTS](../AGENTS.md) and [INDEX](../INDEX.md) before implementation.

## 2. Requirements

| ID | Requirement | Status |
|---|---|---|
| BH-R01 | Explain useful offered choices using actual run conditions | ESTABLISHED |
| BH-R02 | Never select, buy, reroll or alter RNG on the player's behalf | ESTABLISHED |
| BH-R03 | At most one recommendation and a concise reason; allow no hint | PROPOSED presentation aligned with DD-019 |
| BH-R04 | No unavailable, capped-without-benefit or locked card recommendation | ESTABLISHED integrity; eligibility owned by card system |
| BH-R05 | Milestone and synergy claims must be supported by real evaluation | ESTABLISHED |
| BH-R06 | No fixed class, rarity bias or guaranteed future upgrade | ESTABLISHED |
| BH-R07 | Use bounded telemetry and respect simulation clock | PROPOSED implementation |
| BH-R08 | Optional disable, accessible reason and localization | ESTABLISHED direction; default OPEN |
| BH-R09 | Preserve identical offers, ranks, combat and settlement with hints off | ESTABLISHED |
| BH-R10 | Verify usefulness, correctness and performance separately | PROPOSED QA contract |

## 3. Existing source and migration boundary

Reference the pinned [baseline](../core/IMPLEMENTATION_BASELINE.md) at revision `c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb`. `src/core/Game.ts` owns offer drawing, selected ranks, reroll, combo and infection. `src/progression/RunStats.ts` computes effective damage, radius, cooldown, cardCount and passive mechanics; legacy extra-choice modifier may produce more than three choices. `src/ui/upgradeCards.ts` renders actual offered cards, names, rarity, rank delta and Reroll/View Build. `src/core/CombatEvent.ts` exposes effective damage/hit metrics and observer callback. `src/skills/SkillManager.ts` stores cast counts, activations, cooldown deadlines and active effect state. The current baseline does not establish a complete contextual hint evaluator or rolling per-enemy exposure telemetry. Re-audit before editing. Do not replace card drawing, create another independent stat formula, or remove extra-choice entitlement as part of a hint task.

H01 below is an isolated test candidate, not a production requirement. It can work with the legacy offer shape as well as C01 without modifying either. All card IDs remain stable. B01/C01 balance is still proposed; obtain actual deltas from the selected runtime ruleset, not copied numbers from either document.

## 4. Player experience

When the offer session opens, all offered cards remain equally selectable. A single card may display a subtle Recommended marker and a one-line explanation. It is not the selected card; selection glow/focus is owned by CARD_UI. Keyboard focus must not jump to the recommendation, and touch input must not auto-confirm. The hint belongs to the current offer session and updates only when a valid new offer snapshot is created. Entering and leaving View Build does not recompute it or consume randomness. Reroll replaces the offer snapshot and permits a fresh evaluation against the same paused simulation telemetry.

Suggested presentation examples (English / Vietnamese localization candidates):

| Reason | English | Vietnamese |
|---|---|---|
| DAMAGE_PRESSURE | Normal enemies are surviving your hits. More damage can help. | Quái thường đang sống sót sau nhiều đòn. Tăng sát thương sẽ hữu ích. |
| AREA_COVERAGE | Enemies are spread out. Cover more area. | Quái đang phân tán. Tăng phạm vi tấn công. |
| DENSE_HORDE | Dense groups are ideal for larger explosions. | Quái tập trung đông. Tăng phạm vi nổ. |
| SKILL_UPTIME | Your frequently used skills need shorter cooldowns. | Giảm hồi chiêu cho kỹ năng bạn thường dùng. |
| MILESTONE_READY | This rank unlocks the next Meteor breakthrough. | Rank này mở đột phá tiếp theo của Meteor. |
| NATURAL_SYNERGY | Gravity can gather targets for your Meteor. | Gravity có thể gom mục tiêu cho Meteor. |
| REACTION_AVAILABLE | This choice enables an approved reaction with your build. | Lựa chọn này mở khả năng phản ứng với Build hiện tại. |
| BASIC_START | Improve your starting Swipe damage. | Tăng sát thương Swipe hiện tại. |

Final microcopy should fit the available space. Do not use “best card”, guaranteed kill, guaranteed reaction, exact DPS gain without a defensible model, or claim a skill is on cooldown forever. If a reason is not reliably supported, omit it. Beginner guidance is optional; no persistent warning or tutorial replay simply because the player picked another card. No daily tasks or extra progression attached to following hints.

## 5. Inputs, ownership and privacy

### 5.1 Snapshot contract (PROPOSED)

The evaluator is a pure read-only operation. It does not receive mutable Game, random generator, wallet, or DOM references. Use plain immutable snapshots or an adapter over existing classes. Suggested TypeScript interface; names need not replace existing source:

```ts
type HintContext = {
  runId: string; offerSessionId: string; offerRevision: number;
  gameTime: number; modeId: string; difficultyId: string;
  offers: readonly OfferPreview[];
  telemetry: Readonly<HintTelemetry>;
  activeEffects: readonly string[];
  ownedRanks: Readonly<Record<string, number>>;
  hintsEnabled: boolean;
};
type OfferPreview = {
  cardId: string; oldRank: number; nextRank: number;
  eligible: boolean; effectiveDeltas: readonly StatDelta[];
  milestonePreview?: { milestoneId: string; activatesNow: boolean };
  synergyPreview?: { reactionId: string; availableAfter: boolean; availableBefore: boolean };
};
type HintResult = {
  offerSessionId: string; offerRevision: number; cardId: string;
  reasonCode: string; confidence: number; args: Readonly<Record<string, string | number>>;
} | null;
```

The result is advisory only. Before rendering, verify that run ID/offer revision matches and the card ID still belongs to the visible hand. Do not use the result to bypass real selection validation. No network service, LLM call, microphone transcript, player name or persistent personal profiling is required. The optional user setting belongs to SAVE_SYSTEM, not combat. A missing setting uses a documented migration default only once approved.

### 5.2 Required evidence and aggregation

| Signal | Measurement candidate | Caveats |
|---|---|---|
| Direct normal damage deficit | Ordinary targets surviving an eligible primary hit; sample encounters with observed direct damage and current HP | Exclude invalid or blocked hits under actual shield, evade and phase rules. Freeze alone does not invalidate hits. Separate boss/Elite and secondary hits. |
| Multi-hit pressure | Direct hits-to-kill for attributable normal deaths, or normal survivor ratio | Selection bias: deaths by chain/skill cannot represent pure Swipe TTK. Do not equate pulse with swipe pass. |
| Population pressure | Alive population/cap and actual Infection slope | Do not infer pressure from particles or count portals as living enemies. |
| Local clustering | Neighbor count per sample using existing spatial grid and current explosion radius | Avoid O(N²); include hit-eligible entities only. |
| Coverage gaps | Eligible enemies outside typical active swipe footprint, sampled while player attacks | Avoid interpreting low input activity as weak radius. |
| Skill opportunity | Cast counts, accepted/rejected cooldown attempts, cooldown duty fraction | A skill not used is not proof that cooldown is the bottleneck. |
| Build direction | Owned card ranks, actual effect activation, permanent modifiers | No automatic class assignment; distinguish active skill availability from passive ownership. |
| Milestone | Pure evaluator preview of actual selection | No guessing from level or card label. |
| Synergy | Actual pre/post effect compatibility from synergy evaluator | Availability is not guaranteed occurrence; no reaction with a locked ingredient. |

Collect telemetry via existing events and bounded rolling buckets, e.g. 1-second buckets spanning the last 12 simulation seconds (H01 proposal). Freeze aggregation during pause/level-up. For pressure slope, compute difference over valid sampled gameplay duration, not wall-clock time. An empty arena, zero elapsed time, invalid ratio or incomplete sample is unknown, not a zero score. Avoid retaining individual target histories without a bounded cap; aggregate survival counts at hit time and only track detailed traces in QA. Discard stale data after reset, map changes or a significant build change if it cannot be interpreted under the current stats. Reuse the existing spatial grid; sample bounded representatives deterministically, not by consuming run RNG.

## 6. H01 recommendation candidate

### 6.1 Eligibility and evidence gating

1. Obtain actual offer snapshot after the card system draws choices. Never request additional draws.
2. Skip if disabled, session stale or no eligible offer. Reject non-finite deltas; skip zero-benefit offers except a verified milestone contribution.
3. Calculate normalized evidence scores in [0,1] only for measurements meeting minimum sample conditions. Treat missing evidence as unavailable. Use pure preview of proposed rank and real clamps.
4. Map each offered card to relevant reasons. A general cooldown card should only receive uptime evidence when useful for one or more skills. Toxic/Gravity/Fire rank 1 is an activation, not an assumed effect at rank 0.
5. Select at most one reason per card. Combine only distinct supporting evidence with explicit bounds. Do not count both density and neighbor count twice as independent bonuses.
6. Apply confidence and tie rules. Return null if no reliable explanation. Do not adjust offers, costs, stats or enemy state.

### 6.2 Candidate thresholds and scores (not production defaults)

Use `clamp01(x)` and simulation seconds. Values below define a reproducible initial trial, not a promised correct heuristic. Tune with actual logs and player observation.

| Reason | Candidate evidence gate | Candidate score |
|---|---|---|
| DAMAGE_PRESSURE | >= 12 valid primary normal hits in window; survivor fraction >= 0.35 | 0.45 + 0.45 × clamp01((fraction−0.35)/0.45) |
| DENSE_HORDE | >= 4 crowd samples; median neighbors within actual blast radius >= 4 | 0.45 + 0.40 × clamp01((neighbors−4)/8) |
| AREA_COVERAGE | >= 4 active swipe samples; coverage deficit >= 0.45 | 0.45 + 0.40 × clamp01((deficit−0.45)/0.45) |
| SKILL_UPTIME | >= 2 accepted casts or distinct cooldown rejects of affected skill(s); cooldown duty >= 0.60 | 0.45 + 0.35 × clamp01((duty−0.60)/0.40) |
| MILESTONE_READY | Evaluator says next rank triggers real transformation now | 0.85 |
| REACTION_AVAILABLE | Approved reaction newly enabled, both ingredients reachable in current run | 0.65 |
| NATURAL_SYNERGY | Real complementary effect newly activated and current state offers meaningful opportunity | 0.60 |
| BASIC_START | First few choices, sparse evidence, available unconditional Swipe damage improvement | 0.45 |

H01: add up to 0.08 for positive Infection slope only when relevant pressure evidence exists, not to milestone/recipe reasons by default. Multiply reason score by evidence confidence (candidate 0.75–1 for adequate measurements; 1 for confirmed deterministic preview). Candidate threshold 0.45 and tie epsilon 0.05. If top two different cards are within tie epsilon, omit recommendation unless one has a deterministic milestone preview and the other is purely heuristic. No rarity preference. A stable ID is acceptable for deterministic logging, but never use alphabetical order to present a false meaningful advantage. A fallback BASIC_START may be used only under onboarding policy; otherwise no data means no hint.

Example: survivor fraction 0.60 with 20 valid hits produces 0.70 before confidence (0.45+0.45×0.25/0.45). A density reason with median 8 neighbors yields 0.65. At confidence 1 both, difference 0.05 is a near tie: H01 may abstain according to the precise inclusive epsilon rule (<= 0.05). Use floating-point tolerance for this rule; do not rely on binary rounding. If an available Meteor card reaches an actual milestone, 0.85 makes the deterministic opportunity a stronger candidate. Never claim this proves optimal DPS.

### 6.3 Mapping to stable C01 card IDs

| Card(s) | Evidence / reason | Restrictions |
|---|---|---|
| power, rapid | DAMAGE_PRESSURE or BASIC_START | `rapid` only if cadence still improves; respect floor |
| radius | AREA_COVERAGE | Actual positive collision radius delta |
| blastPower, critical | DAMAGE_PRESSURE only if blast contributions support it | Do not claim direct Swipe damage increase |
| blastRadius, chain, double | DENSE_HORDE | Actual eligible propagation/secondary chance and effective radius |
| meteorOverload, meteorExpansion | Dense or damage need with actual Meteor use; milestone | Distinguish Meteor damage vs radius |
| thunderCascade, superconductor | Distributed or durable targets and actual Thunder use | Additional targets require reachable unique targets; no guaranteed chain length |
| arcaneHaste | SKILL_UPTIME | Any affected cooldown must have positive delta |
| absoluteZero | Control/pressure context (separate trial) or milestone | Do not claim raw damage; actual duration cap and boss rule |
| lightning, toxic, gravity, fire | Activation, synergy or family milestone | Must be eligible; toxic respects Act II unlock; no recommendation based solely on Epic |

Where no mapping is supported, omit the reason. No smart card pool weighting is part of H01. A later smart pool experiment is a separate OI-017 decision and must not be silently coupled to hints.

## 7. Edge cases, lifecycle and UI integration

- Level-up pauses the selected simulation clock per INFECTION. Hint generation must not advance simulation, cast skills, settle combo, consume RNG or delay a visible card list. A late computation cannot replace a new session's recommendation.
- A re-render, View Build, settings toggle or localization change reads the same offer snapshot. Toggling hints can show/hide the result but cannot change what is offered. Reroll uses a new revision; discard prior result.
- If fewer than three eligible cards remain, evaluate only actual offers; one available choice may have no need for recommendation. At all ranks capped there is no fake choice.
- A card may be useful in a future build despite no current evidence; H01 is advisory, not an eligibility filter. Do not lock users into a particular school.
- Boss-only arena invalidates normal hit samples for a boss-specific recommendation. No recommendation should claim guaranteed benefit against a shield, burrow or immunity with unresolved semantics. Freeze against a boss may have distinct caps.
- Settings may allow hints to be hidden entirely; default-on for new profiles is PROPOSED. Returning profiles and existing settings require explicit migration. No telemetry should be persisted beyond the approved stats/history design.
- Localize reason codes through text resources. Use a label/icon and readable contrast, not just glow/color. Long translation should wrap within card panel; do not move controls or cover actual rank change. Voice and pointer focus must not be stolen.

## 8. Balance and evaluation

Compare H01 against no hint and a simple unconditional damage fallback under the same seeded offered hands, not against different random pools. Sample new, partial and complete permanent progression (B01 only in isolated candidate tests), normal early encounters, Hard multi-hit pressure, sparse and dense groups, Elite/boss phases, locked/unlocked toxic, and late Endless. Log only test-relevant reason, confidence, actual chosen card, effective preview delta and evidence counters; avoid PII. Measure recommendation coverage, invalid recommendation count, stale-session count, tie abstention, decision time, user understanding, diversity of chosen builds and actual short-window outcomes. Choosing a different card is not a failure.

Proposed gates: zero impossible or stale recommendations; identical seeded offer sequences and same-input combat results with hints on/off; no measurable simulation advancement; bounded computation performed only when relevant offer is created; compare p95 frame/offer-open latency rather than claiming a universal time cap. Investigate systematic bias toward one family or rarity. Do not tune thresholds to maximize choice acceptance at the expense of truthful advice. User comprehension needs human playtest, not only unit tests. No H01 result has been measured yet.

## 9. Acceptance test matrix (NOT EXECUTED)

| ID | Scenario | Expected |
|---|---|---|
| BH-T01 | Hints disabled | No label; unchanged hand/RNG |
| BH-T02 | Empty hand | null, no exception |
| BH-T03 | Locked toxic in pre-clear profile | Never recommended/offered |
| BH-T04 | Maxed card in malformed snapshot | Rejected; no invalid marker |
| BH-T05 | Fully capped delta, no milestone | No positive claim |
| BH-T06 | Real partial cap delta | Explain actual improvement |
| BH-T07 | Rank reaches approved milestone | Correct specific preview |
| BH-T08 | Rank below milestone | No breakthrough claim |
| BH-T09 | Reroll then stale result | Old result not shown |
| BH-T10 | View Build and return | Same snapshot, same hint |
| BH-T11 | Toggle midway | Only presentation changes |
| BH-T12 | Dense horde and blast radius option | Evidence-supported reason |
| BH-T13 | Spread-out enemies and radius | Coverage reason if samples valid |
| BH-T14 | Low sample count | Abstain or documented onboarding fallback |
| BH-T15 | Elite hits only | No false normal damage deficit |
| BH-T16 | Evaded or immune hit | Not a valid normal damage sample |
| BH-T17 | Many invalid cooldown attempts | Dedup/count defined, no spam bias |
| BH-T18 | Cooldown at floor | No false positive uptime delta |
| BH-T19 | Skill unused | No unjustified cooldown claim |
| BH-T20 | Gravity + Meteor active | Natural benefit only if opportunity exists |
| BH-T21 | Fire without toxic | No guaranteed Combustion claim |
| BH-T22 | New reaction available | Conditional explanation, not guarantee |
| BH-T23 | Equal scores/near tie | Deterministic abstention per policy |
| BH-T24 | Same hand different rarity labels | No implicit rarity preference |
| BH-T25 | Level-up with no elapsed game time | No fake slope or divide-by-zero |
| BH-T26 | Retry after large battle | Empty new-run telemetry |
| BH-T27 | Legacy 4-card entitlement | Actual visible hand evaluated; no lost choice |
| BH-T28 | EN/VI long copy | No overlapping card controls |
| BH-T29 | Keyboard and touch selection | Marker does not force selection |
| BH-T30 | Identical seed hints on/off | Identical offers and gameplay for identical picks |
| BH-T31 | 500/1000+ stress scenario | Bounded sampling and no all-pairs scan |
| BH-T32 | Corrupt/NaN telemetry | Safe abstention |

## 10. Implementation handoff

Audit actual card offer and stat preview interfaces. Add a bounded telemetry adapter and pure evaluator; test using fixture snapshots; integrate only the presentation marker after correctness tests. Add settings persistence only within approved migration scope. Run project unit/browser tests and provide independent evidence per [QA_STANDARD](../engineering/QA_STANDARD.md). Keep H01 thresholds, reason weights, settings default and confidence/tie behavior in explicit experiment config pending OI-019. Never report H01 verified from this file alone. No code, runtime balance or asset modified.
