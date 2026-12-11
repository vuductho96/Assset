# ZOOMBURST — Build Milestones & In-Run Power Evolution

| Metadata | Value |
|---|---|
| Document ID | BM-001 |
| Version | 0.2.0 |
| Date | 2026-12-11 |
| Authority | [GAME_DESIGN](../GAME_DESIGN.md), [DECISIONS](../core/DECISIONS.md): DD-017–022 |
| Open items | [OPEN_ITEMS](../core/OPEN_ITEMS.md): OI-016–021, OI-026, OI-037 |
| Status | ESTABLISHED evolution concept; PROPOSED experiment M01; OPEN final families, thresholds and effects |
| Verification | Candidate rank arithmetic and document review only; no gameplay benchmark |

## 1. Design intent

The player should begin a run with a clear, readable attack and progressively build toward spectacular destruction. Repeated investments in a power family should eventually change how that power works, not merely increase a number or play a larger decorative animation. A milestone is an automatic consequence of an actual in-run build, not a new item, currency, permanent node, recipe, class selection or additional level-up modal. The owner approved the combination of simple selection, deep growth and late-run destruction satisfaction; exact rules are open under OI-020.

Make focused investment satisfying without making hybrid builds worthless. A player may specialize in Meteor, direct Swipe, Chain, Freeze or another available effect; nobody is required to follow a predefined route. No Ultimate system is introduced here. A milestone is not an Ultimate, and it must not consume a voice command, Ultimate meter or special input. Permanent Skill Tree power makes the starting run easier; temporary milestones make each run unique and reset completely on retry.

### 1.1 Ownership

This module owns family membership, mastery computation, milestone eligibility, rank contribution, once-only activation and milestone preview. [ROGUELITE_CARDS](ROGUELITE_CARDS.md) owns offers, selected ranks, XP-driven level-up and stable card IDs. [PERMANENT_SKILL_TREE](PERMANENT_SKILL_TREE.md) owns starting modifiers and permanent mechanics. [BUILD_SYNERGY](BUILD_SYNERGY.md) owns elemental reactions, not milestones. [BUILD_HINT_SYSTEM](BUILD_HINT_SYSTEM.md) reads the actual preview; [CARD_UI](../ui/CARD_UI.md) presents it; [COMBAT](../gameplay/COMBAT.md) and [SKILLS_AND_STATUS](../gameplay/SKILLS_AND_STATUS.md) own the runtime mechanics; [GAME_FEEL](../gamefeel/GAME_FEEL.md) and [VFX_SYSTEM](../gamefeel/VFX_SYSTEM.md) own feedback. [STAT_TRACKING](../data/STAT_TRACKING.md) and [RECORDS_AND_HISTORY](../records/RECORDS_AND_HISTORY.md) consume completed milestones. Consult [INDEX](../INDEX.md) and [AGENTS](../AGENTS.md).

## 2. Requirements

| ID | Requirement | Status |
|---|---|---|
| BM-R01 | Repeated temporary investment leads to meaningful gameplay and visual evolution | ESTABLISHED |
| BM-R02 | No separate currency, mandatory build class, recipe or extra selection UI | ESTABLISHED |
| BM-R03 | Mastery and thresholds are data-driven, distinct from run Level and permanent rank | PROPOSED architecture |
| BM-R04 | Only committed valid card rank changes contribute; offers and rerolls do not | ESTABLISHED integrity |
| BM-R05 | Show accurate progress and actual next-rank breakthrough preview | ESTABLISHED direction |
| BM-R06 | Apply each unlocked milestone once; reset in every new run | ESTABLISHED |
| BM-R07 | Evolution affects real geometry, damage, targeting or behavior, not cosmetics alone | ESTABLISHED |
| BM-R08 | No invalid activation of a locked or unowned passive; no duplicate card IDs | ESTABLISHED |
| BM-R09 | Shared combat lineage, bounded procs, one death/reward and accurate attribution | ESTABLISHED |
| BM-R10 | Threshold reachability validated against eligible catalog and rank caps | PROPOSED technical gate |
| BM-R11 | Preserve temporary card usefulness at every permanent progression tier | ESTABLISHED intent |
| BM-R12 | Final effects, thresholds, family membership and stacking require approval and test | OPEN |

## 3. Source audit and non-equivalence

At the pinned [implementation baseline](../core/IMPLEMENTATION_BASELINE.md), revision `c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb`, `src/config/balance.ts` contains 18 existing cards; `src/core/Game.ts` owns ranks, weighted offers, reroll, XP and `choose`; `src/progression/RunStats.ts` derives card and permanent modifiers. `src/config/passiveTree.ts` and `src/core/PassiveCombat.ts` contain permanent notable/keystone mechanics such as Parallel Swipe, Echo, Impact, Combustion, Overcharge and Event Horizon. Those are not evidence of a completed in-run family mastery system. Existing passive mechanics may have reusable execution code, but their permanent entitlement must not be converted or duplicated silently. A legacy Account XP level is not run mastery. Do not alter permanent save fields in a milestone task.

`SkillManager` currently schedules one Meteor object and a Thunder chain with a target set. Multiple delayed impacts or new propagation must respect real scheduling and current cast snapshot policy. `CombatEvents` has root and secondary context, target dedup and bounded proc work; use it rather than a parallel damage path. Source tests exist but were not run for this document. Audit live branch before changes; retain working legacy behavior outside a scoped experiment.

## 4. Mastery terminology and contract

| Concept | Meaning |
|---|---|
| Run Level | XP-driven level-up count; not a power family counter |
| Temporary Card Rank | Number of valid committed choices for a stable card ID in this run |
| Family Mastery | Candidate sum of approved contributions to one power direction |
| Milestone | Defined threshold and real mechanical transformation |
| Permanent Rank | Gold-funded starting investment; separate progression and no mastery contribution by default |
| Reaction | Runtime interaction between eligible active effects; does not grant mastery by itself |

### 4.1 Candidate M01 contribution rule

M01 assumes the C01 catalog as a test ruleset only; do not silently replace the live 18-card catalog. Each committed rank contributes one mastery point to its primary family, except the shared skill cooldown card, which contributes to none in this initial candidate. Passive rank 1 must actually activate the mechanic before it contributes. This rule intentionally prevents one universal cooldown card from simultaneously advancing Meteor, Thunder and Freeze. All mastery starts at zero, including a fully completed B01 permanent tree. No mastery points from kills, cast count, XP, gold, rare card status, reroll, unlock or reaction count. A changed catalog requires new reachability validation. If an approved future contribution rule changes, version it and preserve compatibility for history rather than silently rewriting old records.

| Family ID (proposed) | Stable C01 members | Attainable max with all ranks eligible | Candidate thresholds |
|---|---|---:|---|
| swipe | power (6), rapid (5), radius (5) | 16 | 4 / 8 / 12 |
| explosion | blastPower (6), critical (5), blastRadius (5) | 16 | 4 / 8 / 12 |
| chain | chain (3), double (4) | 7 | 3 / 6 |
| meteor | meteorOverload (5), meteorExpansion (5) | 10 | 3 / 6 / 9 |
| thunder | superconductor (5), thunderCascade (4) | 9 | 3 / 6 / 9 |
| freeze | absoluteZero (4) | 4 | 2 / 4 |
| lightning | lightning (4) | 4 | 2 / 4 |
| toxic | toxic (5) | 5, or 0 when locked | 2 / 4 when eligible |
| gravity | gravity (4) | 4 | 2 / 4 |
| fire | fire (4) | 4 | 2 / 4 |
| none | arcaneHaste (5) | 0 mastery | none |

Total C01 ranks = 84; mapped mastery = 79; no rank contributes twice. Chain/Explosion are separate to avoid giving the same choice two thresholds. Fire/Lightning are passive families and not substitutes for active Meteor/Thunder. These family IDs are new experimental metadata, not changes to existing card IDs. The previous example 5/10/15 is not a universal rule; it would be impossible for most passive families. Maximum ranks are upper bounds, not a guarantee of seeing those ranks before a run ends. Campaign content availability may reduce attainability; mark a family unavailable when its defining effect is locked. If no eligible ranks can reach a threshold, reject that configuration or omit that milestone with an explicit reason, never display impossible progress.

### 4.2 State and event shape (PROPOSED)

```ts
type MilestoneDefinition = {
  id: string; familyId: string; threshold: number;
  effectId: string; requiredActiveEffects: readonly string[];
  parameters: Readonly<Record<string, number>>;
};
type MasteryState = {
  runId: string; rulesetId: string;
  points: Readonly<Record<string, number>>;
  activated: ReadonlySet<string>;
};
type MilestonePreview = {
  familyId: string; pointsBefore: number; pointsAfter: number;
  nextThreshold?: number; activates: readonly string[];
};
```

Derive points from the authoritative rank snapshot in M01, not two separately incremented counters. Store activation IDs per run; recompute/validate active modifiers against the rank snapshot. Reconciliation must not replay feedback or award anything. `CardSelected` from ROGUELITE_CARDS is the only normal activation trigger after successful rank commit. Use an idempotent key such as `(runId, offerSessionId, cardId, newRank)`; validate selected rank and actual active effect. Do not implement active-run resume merely to persist mastery. Summary records milestone ID, ruleset, activation level and simulation time as immutable run data; new run starts fresh. Preserve old history labels through versioned presentation if the catalog changes.

## 5. Candidate M01 transformation catalog

All following values are experimental, chosen for a staged comparison with B01/C01. The transform should be noticeable while each tier has bounded extra work. “Once” means once per defined parent event/cast, not once per frame or per VFX particle. Unless explicitly indicated, effects at later tiers extend or replace the earlier effect; they are not duplicate independent triggers. Scale coefficients against the relevant effective noncritical snapshot, not multiply both base and already modified damage. Fixed world units below refer to the same simulation space as real hitboxes. No candidate is approved for production. Implement and measure a small vertical slice first, then extend only after owner review.

| Milestone ID | Threshold | Candidate real transformation | Initial bound / balance concern |
|---|---:|---|---|
| M01.swipe.1 | 4 | Every 6th eligible primary pulse emits short side sweep | 1 extra segment, 20% primary noncritical damage, share hit group |
| M01.swipe.2 | 8 | Side sweep extends in length and covers wider angle | Replace sweep geometry, not another simultaneous line; 1 segment |
| M01.swipe.3 | 12 | Side sweep alternates between two sides on successive eligible pulses | Still 1 segment per trigger; reduce cadence from every 6th to 4th pulse only if tested |
| M01.explosion.1 | 4 | Lethal explosion reaches a small outer ring | Outer annulus up to 1.15× radius; 20% parent damage, no overlap credit |
| M01.explosion.2 | 8 | Ring expands through clustered targets | Outer bound 1.25× radius; replace previous ring, 25% coefficient |
| M01.explosion.3 | 12 | Outer ring has limited delayed rebound | One rebound per eligible root, max 6 new targets, no ring recursion |
| M01.chain.1 | 3 | One eligible chain can relay to a nearby target just outside ordinary range | 1 relay per root, 30% parent blast damage, use existing relay infrastructure |
| M01.chain.2 | 6 | Relay can reach one further unique target | Total 2 relays/root, explicit reach cap; no recursive relay creation |
| M01.meteor.1 | 3 | Impact gains a real outer shockwave | Ring to 1.20× radius, 25% cast damage, exclude main-hit targets |
| M01.meteor.2 | 6 | Add two small fragments after main impact | 2 fragments, each 0.30× radius and 20% damage, distinct targets within cast group |
| M01.meteor.3 | 9 | Evolve fragments into short meteor shower | Replace fragment schedule with 4 timed small impacts, each 0.30× radius and 15% damage; bounded cast group |
| M01.thunder.1 | 3 | After final ordinary strike, seek one extra reachable target | 1 extra target, 35% strike damage, no repeat target |
| M01.thunder.2 | 6 | Last strike branches into two bounded arcs | Replace one extra target with two; 30% each |
| M01.thunder.3 | 9 | Branch reach expands with visible fork | 2 arcs, +20% branch reach; no recursive branching |
| M01.freeze.1 | 2 | First eligible thaw emits a small frost pulse | 1 pulse per cast, 20 world-unit radius, candidate 0.5 s slow only after slow semantics approved |
| M01.freeze.2 | 4 | Frost pulse expands to nearby surviving enemies | 35 world-unit radius, same duration/cap; no stacking freeze lock |
| M01.lightning.1 | 2 | Passive zap can jump once beyond nearest targets | 1 extra unique target per passive activation, 30% parent damage |
| M01.lightning.2 | 4 | Jump reaches farther | +20% extra-jump range, same target cap |
| M01.toxic.1 | 2 | Cloud has an outer low-intensity poison rim | 1.20× radius, outer-only 25% tick; no duplicate tick on overlap |
| M01.toxic.2 | 4 | Rim grows gradually during cloud lifetime | Final 1.35× radius; replace earlier rim; same bounded cloud count |
| M01.gravity.1 | 2 | Pull gains an outward warning then stronger inward final pulse | Final pulse only, 1.15× pull force; no damage added by default |
| M01.gravity.2 | 4 | Final pulse reaches wider | +15% final pulse reach; no duplicate zone or indefinite hold |
| M01.fire.1 | 2 | Primary trail gains one short side ember strip | 1 strip per eligible trail event, 25% tick, shared zone budget |
| M01.fire.2 | 4 | Ember strip reaches farther from trail | +20% strip reach, no second strip; no recursive child trails |

Freeze slow is deliberately blocked pending status rules; M01.freeze entries are design candidates only, and should not be shown as active if unavailable. Candidate does not add a new element. Existing B01 Parallel/Echo/Trail, permanent Relay, legacy passive Shatter/Combustion and C01 card effects can overlap with these concepts. Before enabling a candidate, inspect ownership and merge into an existing mechanic where possible; never execute a second copy merely because the name is different. Avoid irreversible tradeoffs in the permanent tree; temporary specialization is achieved by choices and availability, not forced classes.

### 5.1 Meteor worked example

At C01 `meteorOverload` rank 2 + `meteorExpansion` rank 1, mastery = 3, so M01.meteor.1 would be reached. At ranks 3+3, mastery = 6, unlock fragments; at 5+4, mastery = 9, replace the fragment schedule with shower. Active Meteor remains the same skill ID, keyboard/voice command and button. It is not an extra skill or second cooldown. Assuming effective cast damage D and radius R, shockwave ring reaches 1.20R and deals 0.25D only outside the main footprint. Ring area relative to original circle is 1.20²−1 = 0.44. Two fragments each with 0.30R have combined geometric disk area at most 0.18 of main circle before overlap; four have at most 0.36. Four × 0.15D = 0.60D nominal summed fragment coefficient, not guaranteed damage on one target. M01 shares a per-cast target group for extra impacts, so a target already credited by the main hit is not hit again by these children in the first trial. Real effective damage depends on geometry, movement, target HP, event scheduling and target availability. Do not show calculated area or summed coefficients as measured DPS.

### 5.2 Interaction with active effects and modifier order

Use current run stats to derive base card-modified values, then apply the milestone's explicit transform to eligible event snapshots. A delayed impact keeps the approved cast snapshot; selecting a new milestone while a prior cast is in flight does not retroactively upgrade that cast unless a separately approved live-stat policy says so. B01/C01 are independent experimental layers; do not stack full legacy modifiers on top of B01. Additional swipe segments share hit groups with existing primary/Parallel as required by COMBAT; Echo has a distinct bounded delayed event. Freeze pulse must not bypass boss duration cap or status immunity. Gravity and toxic overlap naturally; fire ignition belongs to BUILD_SYNERGY, not the fire milestone itself. Extra events should be tagged with actual family and milestone ID and default to no additional special-reaction generation until the reaction policy explicitly allows them.

## 6. Selection, activation and presentation sequence

1. Draw eligible card offers using existing card authority. Build pure previews of actual rank deltas and family progression.
2. On accepted selection, validate session, card, unlock, cap and rank. Commit rank once.
3. Recompute mastery and newly crossed thresholds. Validate required effect activation. Apply approved gameplay transform atomically before resuming simulation.
4. Publish one `MilestoneActivated` event per new milestone in deterministic order (threshold ascending, stable ID as tie-break). Consume no RNG for visual presentation.
5. Update build view and summary from the same state. Display one compact center announcement and real transformed skill preview when appropriate; combine simultaneous announcements into one short presentation if necessary without losing the underlying records.
6. Resume normal combat as per INFECTION. Clear pending presentation and scheduled child work on terminal/reset. No bonus Gold/XP solely for milestone unless explicitly added to mission rules later.

Suggested HUD/build-view text: `METEOR · 4/6` with “Next: Fragments”; selecting the threshold-reaching card may show `METEOR 5 → 6 · Fragments unlocked`. Those are examples under M01 only. A player not pursuing Meteor should not see ten permanent progress bars competing with Infection. Use compact current-family display or View Build; actual layout belongs to UI. Show MAX only when all approved family milestones reached; rank max and mastery max differ. No claim of breakthrough when milestone implementation is disabled or pending. Accessibility: announce concise text, respect reduced effects and avoid color-only meaning. No additional modal required.

## 7. Balance and performance protocol

Run controlled experiments: legacy baseline; C01 only; B01+C01; B01+C01+one M01 family; then multiple families; finally approved reaction experiment (R01). Keep enemy HP, map, difficulty, time and seed comparable. Compare equal numbers of chosen ranks across specialized, mixed and utility builds. Measure actual effective damage, unique kills, time-to-kill, Infection slope, Gold/min, casts, frame time p95, queue depth, secondary proc budget, targets per event, active zones and missed input. Record rank count and simulated time at milestones; a late-run threshold with negligible chance of reaching it is not a good evolution mechanic. Evaluate Campaign and Endless separately; do not force Campaign length to fit a milestone.

Candidate review gates: every supported family has at least one reachable transformation under relevant catalog; first transformation is noticeable under representative conditions; hybrid build stays useful; no automatic growth without real choices; no irreversible permanent cap change; no unlimited cross-generation. Compare per-rank marginal benefit and late-run contribution of other cards. If a milestone trivializes all other builds or adds disproportionate workload, tune coefficient, cadence, target budget or threshold in isolation. Never undo the earned power by adaptive enemy HP. Test reduced effects with identical seed/input/outcomes. No measured FPS or validated balance claimed.

## 8. Acceptance test matrix (NOT EXECUTED)

| ID | Scenario | Expected |
|---|---|---|
| BM-T01 | New run with complete permanent tree | Zero mastery, no active temporary milestone |
| BM-T02 | One valid rank | Exactly one eligible contribution |
| BM-T03 | Shared arcaneHaste choice | No family contribution in M01 |
| BM-T04 | Offer/reroll/View Build | No mastery mutation |
| BM-T05 | Rejected duplicate selection | No duplicate activation |
| BM-T06 | Rank reaches threshold exactly | Transform activates once |
| BM-T07 | Rank below threshold | Preview progress only |
| BM-T08 | Rank after final milestone | No duplicate effect |
| BM-T09 | Locked toxic | No mastery/transform/offer |
| BM-T10 | Toxic rank 1 activates | Actual activation; correct mastery |
| BM-T11 | Changed catalog with unreachable threshold | Validation fails or milestone omitted explicitly |
| BM-T12 | All C01 ranks | 79 mastery total, 5 non-contributing ranks |
| BM-T13 | Multiple crossed thresholds in test fixture | Ordered once-only activation |
| BM-T14 | Stale preview | Cannot mutate authoritative state |
| BM-T15 | Meteor ranks 2+1 | Actual ring transform at 3 |
| BM-T16 | Meteor ranks 3+3 | Two fragments in candidate |
| BM-T17 | Meteor ranks 5+4 | Shower replaces fragment schedule |
| BM-T18 | Ring overlaps main impact | No second credit to shared target |
| BM-T19 | Fragments overlap each other | Shared target rule and bounded work |
| BM-T20 | Thunder last strike branches | Unique target cap and no recursion |
| BM-T21 | Parallel plus milestone side sweep | Real geometry; shared pulse group |
| BM-T22 | Permanent Relay + chain milestone | Single approved owner; no duplicate relay |
| BM-T23 | Freeze status not approved | Candidate disabled, no false UI unlock |
| BM-T24 | Freeze against boss | Boss cap and status rules respected |
| BM-T25 | Toxic cloud + rim | No duplicate tick on same cloud/target |
| BM-T26 | Fire strip + existing trail | Shared zone/work cap |
| BM-T27 | Gravity final pulse | Actual displacement matches geometry |
| BM-T28 | Delayed cast crosses level-up | Approved cast snapshot consistent |
| BM-T29 | Pause while scheduled effect | Simulation clock policy respected |
| BM-T30 | Terminal result during effect | No post-result damage/credit |
| BM-T31 | Retry | Old activation IDs, effects and mastery cleared |
| BM-T32 | Reduced VFX | Identical actual outcome |
| BM-T33 | Hint preview true/false | Matches actual activation result |
| BM-T34 | Result/history | Stable milestone ID and activation time |
| BM-T35 | B01/C01/M01 combined stress | Bounded event work, no duplicate reward |
| BM-T36 | All eligible cards capped | No forced fake mastery choice |
| BM-T37 | Same difficulty before/after progression | No adaptive enemy HP compensation |
| BM-T38 | Multiple localized announcements | Concise, readable, no blocked Swipe |

## 9. Implementation handoff

Audit live source and current card IDs. Start with pure catalog reachability and mastery preview tests, then one real Meteor evolution slice in an isolated experiment, including shared cast context and actual hit geometry. Reuse existing feedback and effect registries. Verify source attribution and runtime cleanup before adding other families. Freeze entries are blocked until slow/thaw semantics are approved. Record actual results and defects under [QA_STANDARD](../engineering/QA_STANDARD.md); include test environment and source revision. OI-020 remains open until the owner approves families, thresholds and transforms after playtest. No source, save, art or production balance modified by this document.
