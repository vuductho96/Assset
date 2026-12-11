# ZOOMBURST — Natural Build Synergy & Elemental Reactions

| Metadata | Value |
|---|---|
| Document ID | SYN-001 |
| Version | 0.2.0 |
| Date | 2026-12-11 |
| Authority | [GAME_DESIGN](../GAME_DESIGN.md), [DECISIONS](../core/DECISIONS.md): DD-004, DD-017–022, DD-030 |
| Open items | [OPEN_ITEMS](../core/OPEN_ITEMS.md): OI-002–006, OI-018, OI-020–021, OI-036–037 |
| Status | ESTABLISHED natural synergy and initial reaction directions; PROPOSED reaction trial R01; OPEN final rules and tuning |
| Verification | Source-baseline comparison, arithmetic and document review; no runtime test or benchmark |

## 1. Design objective

Builds should feel stronger when existing powers complement each other. The player discovers combinations simply by selecting useful cards and using skills, not by memorizing named recipes or purchasing a separate synergy tree. Gravity gathering enemies for Meteor is already a meaningful combination even without a special multiplier. A few distinctive elemental reactions add depth and visual spectacle. They must produce actual damage or control, rather than fake bonuses attached to visual effects.

The approved initial scope is natural combinations plus Fire + Toxic Gas (Combustion), Freeze + Explosion (Shatter), and Thunder + Chain Reaction (Overload). These are approved directions, not finalized trigger/damage rules. No extra elements, synergy currency, crafting, reaction card slots, mandatory build classes, new rarity or Ultimate. Do not expand this list without an explicit design decision. Preserve user agency and input responsiveness. A synergistic build may legitimately outperform isolated powers; do not secretly scale enemy HP to cancel it. Balance through actual work caps, timing, coefficients and counterplay rather than forcing all builds to identical DPS.

### 1.1 Ownership and dependencies

This module owns reaction eligibility, natural-combination integration, trigger and consume semantics, secondary work and attribution contract. [COMBAT](../gameplay/COMBAT.md) owns hit/death/chain/reward integrity; [SKILLS_AND_STATUS](../gameplay/SKILLS_AND_STATUS.md) owns cast, zones, statuses, targetability and cooldown; [ROGUELITE_CARDS](ROGUELITE_CARDS.md) owns card ranks/eligibility; [CARD_UNLOCK](CARD_UNLOCK.md) owns Act II Toxic Gas unlock; [PERMANENT_SKILL_TREE](PERMANENT_SKILL_TREE.md) owns permanent modifiers and secondary Swipe mechanics; [BUILD_MILESTONES](BUILD_MILESTONES.md) owns in-run transformation; [BUILD_HINT_SYSTEM](BUILD_HINT_SYSTEM.md) consumes a pure compatibility preview. [STAT_TRACKING](../data/STAT_TRACKING.md) owns damage/kill attribution; [PERFORMANCE](../engineering/PERFORMANCE.md), [VFX_SYSTEM](../gamefeel/VFX_SYSTEM.md), [GAME_FEEL](../gamefeel/GAME_FEEL.md) own budgets and presentation. [ECONOMY](ECONOMY.md) owns reward policy. [INDEX](../INDEX.md) and [AGENTS](../AGENTS.md) route implementation.

## 2. Requirements

| ID | Requirement | Status |
|---|---|---|
| SYN-R01 | Natural synergy uses real geometry, positioning and existing mechanics | ESTABLISHED |
| SYN-R02 | Initial special directions: Fire/Toxic, Freeze/Explosion, Thunder/Chain | ESTABLISHED direction |
| SYN-R03 | No new currencies, dedicated synergy tree, mandatory recipes or elements | ESTABLISHED |
| SYN-R04 | Require actual eligible, active ingredients, not card name alone | ESTABLISHED integrity |
| SYN-R05 | Shared damage authority and one death, Gold and XP credit per enemy instance | ESTABLISHED |
| SYN-R06 | Secondary events have root ownership, dedup and bounded work; no recursive runaway | ESTABLISHED |
| SYN-R07 | Distinguish natural complementarity from explicit reaction events | PROPOSED architecture |
| SYN-R08 | Reaction snapshot, target and status rules are explicit and deterministic | PROPOSED technical contract |
| SYN-R09 | Preserve legacy mechanics until approved compatibility/migration plan | ESTABLISHED |
| SYN-R10 | Feedback conveys actual result, respects readability and reduced effects | ESTABLISHED |
| SYN-R11 | Evaluate power and performance with isolated and hybrid builds across modes | ESTABLISHED intent; experimental gates |
| SYN-R12 | Final eligibility, coefficients, consumption, cooldown and budgets remain open | OPEN |

## 3. Source baseline and collision risks

Pinned source revision `c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb` in [IMPLEMENTATION_BASELINE](../core/IMPLEMENTATION_BASELINE.md), not a live guarantee. Relevant files inspected during this design sequence:

| Source path | Observed behavior/declaration | Integration concern |
|---|---|---|
| `src/core/CombatEvent.ts` | Root ID, remaining proc allowance, secondary depth, shared or separate target sets, effective damage observer | Reuse, not independent reaction damage engine |
| `src/core/Game.ts` | Valid hit and lethal checks, chain events, poison zone creation on death, calls PassiveCombat.death | Ensure only one death/reward and one authorized trigger |
| `src/core/PassiveCombat.ts` | Parallel/Echo/Split/Trail, conditional frozen-death area, burn/death, contagion, gravity collapse, zone modifiers | Similar concepts are not proof of approved target reactions |
| `src/config/passiveTree.ts` | Combustion: Meteor burn-zone death bursts; Overcharge: extra Thunder jumps; Absolute Zero: freeze/shatter; Pandemic and Event Horizon | Naming and ownership conflicts; do not overwrite or double-execute |
| `src/config/passiveBalance.ts` | Secondary/proc/zone caps and mechanics coefficients | Baseline declarations; verify actual call sites |
| `src/skills/SkillManager.ts` | Meteor impact scheduling, Thunder unique target set, Freeze timing, optional shock duration | Do not recast skills or duplicate cooldowns through reactions |
| `src/progression/RunStats.ts` | Effective permanent+temporary stat pipeline and caps | Use actual snapshots, not reapply multipliers |
| `src/config/balance.ts` | Toxic Cloud, Fire Trail, Gravity Well, Lightning Chain, blast configuration | Keep stable card IDs; Toxic unlock is owned elsewhere |

Legacy Combustion is a permanent Meteor/burn-zone effect. Target Combustion is Fire + Toxic Gas cloud ignition. They are not equivalent. Legacy frozen-death Shatter may already execute under certain passives, but target Shatter specifically involves an explosion killing a frozen target in candidate R01. Legacy Overcharge adds Thunder jumps; target Overload is a chain interaction. Avoid changing legacy meaning solely to match a display name. Assign experimental IDs such as `r01.combustion`, `r01.shatter`, `r01.overload`, retain old internal IDs, and reconcile overlap with a documented migration before production. No new player-facing card IDs. If legacy passive effect and target reaction would respond to the same trigger, select one approved owner for that semantic effect; do not double it by default. A distinct existing effect may coexist only after combined budget and balance review. The B01/C01/M01/R01 experiments must not stack full legacy tree and proposed tree together.

## 4. Natural combinations — no artificial bonus required

| Combination | Actual causal mechanism | Validation |
|---|---|---|
| Gravity + Meteor | Pull changes enemy positions; Meteor hits more targets inside its real impact footprint | Compare same Meteor radius/damage with and without Gravity; log occupancy at impact |
| Gravity + Toxic Gas | Pull increases time spent in a real gas zone; valid ticks deal damage | Measure residence time and unique ticks, not fake +poison multiplier |
| Additional Swipe + Fire Trail | Real extra paths can leave valid ember zones if eligible; overlap controlled | Render and collision agree; zone budget, cadence and overlap rules honored |

Do not make a new bonus event just because two cards are owned. Natural Gravity synergy requires actual movable targets and real position overlap; immune or hidden entities follow status rules. Additional Swipe ownership does not necessarily mean every Echo/Split/Parallel can create Fire Trail. B01 proposes reduced secondary effectiveness, shared pulse hit groups and no recursive secondary copying. For first isolated natural trial, allow at most one extra ember strip per eligible moving primary-plus-Parallel group, with existing trail cadence and a shared zone budget; this is proposed and requires ownership review against M01.fire side strip. Echo, Split, Impact, Trail or child events do not generate further Fire Trail by default. Do not implement extra strip if it conflicts with an existing M01 transform; choose one shared geometry/zone producer.

## 5. Reaction definitions and common rules

R01 is an explicitly experimental candidate to evaluate with C01 and B01, then M01 separately. It is not an authorization to modify live balance. Exact trigger, damage, status consumption, chance, cap and cooldown remain OI-021. First trial uses deterministic eligible triggers instead of adding random chance; this helps QA isolate the mechanism. All time units are simulation seconds. All area units use authoritative world-space geometry. Use the post-modifier, noncritical attack-strength snapshot before target-specific mitigation or overkill clipping for coefficients (unless a rule explicitly states otherwise). This is distinct from effective HP removed in statistics. Do not apply elemental bonus a second time to an already modified value.

### 5.1 Proposed reaction event context

```ts
type ReactionId = 'r01.combustion' | 'r01.shatter' | 'r01.overload';
type ReactionTrigger = {
  runId: string; eventId: number; rootId: number;
  originEffectId: string; gameTime: number;
  kind: 'fireContact' | 'lethalHit' | 'chainResolved';
  targetInstanceId?: number; zoneInstanceId?: number;
  parentDamageSnapshot: number;
};
type ReactionAccepted = {
  reactionId: ReactionId; runId: string; rootId: number; triggerEventId: number;
  instanceId: number; originEffectId: string;
  targetIds: readonly number[]; damage: number; procDepth: number;
};
```

Adapt existing CombatEvent and zone identity rather than impose this exact type. Root ownership is retained through every secondary; no new independent root just to evade limits. Each pooled zone/enemy receives a unique logical instance identity; pool object reference is not a stable ID. A trigger key includes run ID, reaction ID and relevant source/zone/death/root identity. The event queue, not render callbacks or card UI, owns execution. Pure preview for hints checks ingredient availability, not actual trigger prediction or RNG consumption.

### 5.2 R01 default safety envelope (PROPOSED)

- Special reactions are terminal for *special-reaction* generation in R01. Damage can still kill and legitimately reward targets. Whether ordinary death explosions occur for reaction kills must follow a specifically configured shared combat policy; initial R01 trial permits no new propagation from reaction-origin kills beyond already accepted work, to isolate the reaction. Do not change ordinary kills outside this experiment. Avoid relying on `proc=0` alone if existing Game.damage still schedules a normal chain; audit actual call path and use an explicit policy.
- Global root secondary limit shared with existing events; do not grant each reaction an independent budget. Baseline declarations: `newProcs=12`, `secondaryTargets=6`, `secondaryDepth=1`, `chainDepth=24`, `chainEvents=128`, `blastTargets=128`, `chainTargets=96`, `maxZones=48`, `poisonZones=4`. These are source values, not a proven runtime capacity or final rules. Proposed first trial: at most one activation of each special reaction per root; at most two accepted special reactions total/root; max six affected new targets per reaction and a shared remaining secondary-target allowance. Clarify whether legacy `secondaryTargets` is per-event or shared in actual source before applying. Do not silently weaken existing ordinary events.
- Event acceptance checks prerequisites, unique trigger, status and zone validity, cooldown, target budget, root budget and lifecycle before committing a reaction. No spending cooldown or consuming a cloud if a reaction is rejected by mechanical budget or stale trigger. Once accepted, finish or explicitly cancel according to authoritative lifecycle; frame/render budget cannot silently discard accepted damage or award. No new reaction after terminal result.
- For deterministic ordering within a tick, use existing simulation order and stable event IDs; candidate tie order for multiple reactions from the same event is Combustion → Shatter → Overload, subject to source audit. Do not reorder ordinary direct hits to prioritize spectacle. Stable sorting of eligible target candidates by distance then instance ID avoids render order bias. Ignore dead, invalid or already credited targets according to shared hit group. Avoid new RNG in VFX or hints.

## 6. Combustion — Fire + Toxic Gas

### 6.1 Intent and ingredient validation

A real fire contact ignites an active Toxic Gas cloud, creating a localized destructive burst. Toxic Gas refers to existing stable card `toxic`; new profiles in target Endless mode must unlock it from Act II and actually select its first rank. Campaign availability and legacy entitlement migration follow CARD_UNLOCK. Ownership of `toxic` without an active cloud does not allow ignition. A poison-colored visual, expired cloud or an enemy with unrelated poison status is not sufficient.

R01 starts with actual Fire Trail zone/tick contact as the fire ingredient. Meteor impact alone is not assumed to ignite until an explicit fire tag/compatibility rule is approved; a real Meteor burn zone may be added to a later test if existing passive entitlement and overlap semantics are audited. Do not treat every explosion or red visual as Fire. A contact is actual geometric overlap of eligible active zones at a simulation tick, not pixel overlap. Use broadphase for candidates, exact circle/segment geometry where appropriate. Avoid scanning every fire zone against every toxic cloud per frame without spatial pruning.

### 6.2 Proposed R01 rules

| Parameter | R01 trial |
|---|---|
| Trigger | First eligible fire contact with active primary toxic cloud |
| Consumption | One accepted ignition consumes that cloud; no later poison ticks from it |
| Radius | 1.20× actual toxic cloud radius at acceptance |
| Damage | 0.80× effective noncritical toxic tick damage snapshot, plus 0.40× effective noncritical fire tick damage snapshot |
| Candidate cooldown | 0.35 s per originating fire-zone lineage, plus global/root policy |
| Targets | Up to six eligible living targets within radius, constrained by shared budget |
| Attribution | reaction `r01.combustion`, root retained; ingredient IDs in metadata |
| Follow-up | No new special reaction; no new toxic cloud from ignition event in R01 |

Damage uses actual source tick values after relevant modifiers. Example with toxic tick = 2 and fire tick = 3: 0.8×2 + 0.4×3 = 2.8 nominal burst damage per eligible target before target-specific mitigation. The circle area increases by 44%, not a guaranteed 44% kill increase. Consumption sacrifices remaining poison ticks, so an ignition may be worse than sustained poison against durable enemies; compare remaining cloud lifetime and effective total damage in Playtest. This is intentional tradeoff investigation, not proof of balanced reaction. Alternative non-consuming ignition or partial consumption remains OPEN. If no valid target in burst area, R01 proposes reject/no consume rather than destroy a useful cloud for cosmetic feedback; define exactly when target snapshot is taken and test moving targets. Accepted event and cloud-consume action must commit together to avoid double ignition when two fire sources touch it simultaneously.

## 7. Shatter — Freeze + Explosion

### 7.1 Intent and eligibility

Frozen targets shattered by real explosive kills release a bounded ice burst into neighboring enemies. This makes crowd control complement damage without turning Freeze itself into an unconditional damage skill. Existing Freeze affects movement and newly arriving entities according to current SkillManager; bosses may use a separate duration. Query actual frozen state at lethal hit, before deletion, and respect targetability. A merely slowed, visually blue or already thawed enemy is not frozen. No trigger from nonlethal blast in initial R01. Direct Swipe kill of a frozen enemy is not the target reaction unless it is also an explicitly eligible explosion event; existing passive frozen-death effect needs separate ownership reconciliation.

### 7.2 Proposed R01 rules

| Parameter | R01 trial |
|---|---|
| Trigger | Valid ordinary explosion/chain lethal hit on currently frozen target |
| Snapshot | Freeze status and effective explosion damage at lethal event |
| Radius | 0.75× actual parent explosion radius |
| Damage | 0.35× parent effective noncritical explosion damage |
| Cooldown | Root-limited; no additional global cooldown in first trial |
| Targets | Up to six new living neighbors, constrained by shared budget; exclude dead source |
| Status | No added Freeze or slow in initial trial |
| Attribution | `r01.shatter`, parent explosion root retained |
| Follow-up | Cannot create another Shatter or trigger another special reaction |

Example: parent noncritical explosion damage 8 and radius 60 → Shatter damage 2.8, radius 45, candidate six-target nominal upper sum 16.8 before HP/mitigation/availability. The dead parent does not receive additional damage or reward. The original killing event remains the owner of that kill; ice burst owns only its own actual damage and kills. Boss freeze immunity/duration overrides must be respected; boss death outcome follows mode lifecycle, so no post-terminal burst. If actual blast effective damage is capped by overkill in stats, do not mistakenly derive a weaker reaction from the credited damage; use the declared noncritical attack snapshot, not effective HP removed. Compare alternative parent damage definitions before production.

## 8. Overload — Thunder + Chain Reaction

### 8.1 Intent and eligibility

Thunder and death-chain mechanics combine to produce an additional electric propagation. Thunder's ordinary unique-target chain is not the same as Lightning Chain passive, and Overcharge's permanent additional bounces are not automatically Overload. Avoid granting a free extra Thunder cast, resetting cooldown or counting a new cast. In R01 the parent is an eligible ordinary chain explosion causally rooted in an active Thunder kill, after it has resolved a valid hit. If Thunder fails to kill or the death chain never propagates, no Overload. Explicitly decide later whether passive Lightning, shock status or other electric sources qualify; they are not automatic R01 ingredients.

### 8.2 Proposed R01 rules

| Parameter | R01 trial |
|---|---|
| Trigger | First qualifying chain explosion rooted in active Thunder, after a valid hit |
| Reach | Actual chain explosion radius ×1.25 |
| Damage | 0.35× effective noncritical parent chain explosion damage |
| Targets | Up to two new reachable living targets outside that explosion's already-hit set; shared root allowance |
| Cooldown | Once per root; no new independent cast or cooldown reset |
| Status | No automatic shock/Freeze status unless separately approved |
| Attribution | `r01.overload`, Thunder/chain lineage retained |
| Follow-up | No recursive Overload, no special reaction generation |

Prefer nearest reachable unique targets in deterministic order. Reuse spatial query and chain event infrastructure. If no new target exists, omit reaction rather than fake arcs. Verify whether current chain context preserves the originating Thunder skill through a separate root metadata field: `CombatEvent.skill` may become `chain` on child context. Use lineage metadata rather than string equality on the current event. Example parent damage 10 → each of at most two new targets takes nominal 3.5, total <=7 before mitigation and HP. The additional arc does not add a cast or increase `thunderTargets` displayed for the primary cast. If legacy Overcharge or M01 thunder branching already targets these enemies under the same group, apply approved dedup and caps rather than adding overlapping hits. Reaction count is separate from ordinary chain size/combo; metric definitions belong to STAT_TRACKING and remain OPEN.

## 9. Event order, attribution and budget integration

### 9.1 Acceptance and execution contract

1. Ordinary authoritative combat resolves valid hit/contact; capture immutable trigger facts (source, root, zone/target instance, status, geometry, effective damage snapshot).
2. Determine eligible reaction definition from actual active ingredients, not card label. Check lifecycle and dedup key.
3. Determine valid target snapshot or scheduled targeting rule, apply mechanical caps, check root and zone budgets. A rejected trigger is not an accepted event.
4. Commit accepted reaction ID, root debit and any zone/status consumption atomically within simulation. Queue actual damage through existing combat engine. Emit feedback only for actual committed execution/appropriate contact.
5. Each target hit validates alive state and hit-group rules at execution. Apply damage centrally. Death processing removes/credits once, even if simultaneous attacks race logically. Accepted scheduled work may become irrelevant if target died or run ended; do not retarget or transfer rewards without explicit rule.
6. Update shared metrics, optional first-reaction notification and bounded cosmetic effects. Clear root contexts when pending count reaches zero, including canceled events and terminal cleanup.

Never increase gameplay proc budgets because a renderer skipped particles. If the event queue defers valid work due to frame budget, maintain deterministic order and avoid creating unlimited backlog; evaluate explicit gameplay mechanic caps separately. Avoid silently deleting accepted work to meet FPS. If configured simulation semantics cap eligibility, log rejection reasons in debug. Debug/practice runs cannot grant permanent rewards under existing settlement rules. No new reward for simply igniting cloud or seeing reaction. Real kills only; mission discovery event may count once under future mission specification, not a bonus by default.

### 9.2 Statistics contract

Track `damageSourceId` (actual event), `rootSourceId` (original causal power), `reactionId` where relevant, and `parentEventId` or equivalent. Report damage by mutually exclusive immediate source bucket; root contribution may be a separate view, never added to immediate total. Effective damage = actual HP removed when using existing CombatEvents observer, distinct from nominal/raw hit. Count accepted trigger, actual hit, kill and blocked/rejected reason separately. A root's total includes children in root view, while immediate-source chart shows each exactly once. Kills by source reconcile with total kills, including unknown/legacy sources if unavoidable. Reaction activation does not grant additional XP/Gold; legitimate unique kills go through existing reward ledger. No fake cast increments. Records and Run Summary must use immutable finalized snapshot; no stats changes when opening UI. Avoid unbounded per-hit history in Endless; aggregate counters, bounded debug traces and use stable IDs.

## 10. Player presentation and hints

Do not require a synergy recipe page. Show natural outcomes visually: enemies visibly pull toward Meteor, cloud ticks occur within gas, additional lines have true collision. Special reactions should have distinguishable effect silhouette/color/sound hook: brief gas ignition flash, icy fragment burst, electric branching arc. Reuse approved existing VFX where possible; no generated asset or sourced SFX in this phase. Align visible radius and duration with actual effect. Reduce flashes, particles and shake according to settings without reducing damage. Central announcement is optional for first real reaction or major milestone, not every secondary kill; prioritize boss warning and Infection visibility. Build Hint can say an available choice enables a possible reaction only when the approved compatibility evaluator returns true, not predict a guaranteed trigger. Avoid duplicate milestone and reaction labels flooding center. No claim of “Combustion unlocked” if R01 is disabled or only legacy Combustion exists.

## 11. Balance protocol and test design

Compare baseline, C01-only, B01+C01, one R01 reaction at a time, then combined R01 and M01. Use fixed map/difficulty/seed/time/input, equal selection count, and comparable enemy populations. For each pair measure isolated ingredient A, isolated B, combined natural interaction, combined special reaction; isolate actual incremental effect `combined − natural-only` rather than adding isolated DPS and calling difference a proof. Enemy positions and kills create nonlinear outcomes, so log damage/kill rate and Infection slope plus actual exposure. Use zero/partial/full permanent profiles and early/late builds. Include Act II locked vs unlocked, sparse normal, dense horde, Elite, boss, mixed types, moving/hidden/frozen targets and long Endless. Test no-hit/no-target cases, simultaneous contacts, repeated pool reuse, chain budget near cap and reduced VFX. Record effective damage by source, kill and reward reconciliation, nominal vs effective damage, accepted/rejected triggers, proc depth, queue backlog, active zones, p95 frame times, input responsiveness and memory. No measured results here.

Proposed review gates: zero duplicate rewards, bounded reaction lineage, no uncontrolled zones, no false UI claims, no input regression at representative load, no production save writes by experiment, meaningful benefit in appropriate encounter without one recipe dominating every scenario. Combustion consumption tradeoff and Shatter/Overload hit caps should be tuned based on actual incremental value; if too weak, adjust coefficient/target cap in isolation, not by adding uncontrolled triggers. If an interaction is overwhelmingly strong, inspect overlaps/duplicate multipliers before reducing player power. Preserve normal play and avoid compensating enemy HP. Test performance in the combined worst-case scenario rather than relying on isolated synthetic effects.

## 12. Acceptance test matrix (NOT EXECUTED)

| ID | Scenario | Expected |
|---|---|---|
| SYN-T01 | Gravity + Meteor | More targets only when actual positions overlap |
| SYN-T02 | Gravity + toxic | Actual residence/ticks, no fake multiplier |
| SYN-T03 | Additional Swipe + Fire Trail | Approved real paths; bounded zones |
| SYN-T04 | Secondary Echo creates another trail | Rejected under initial trial |
| SYN-T05 | Locked toxic | No active ingredient/reaction eligibility |
| SYN-T06 | Toxic owned, no cloud | No ignition |
| SYN-T07 | Fire touches live cloud | One eligible ignition, correct snapshot |
| SYN-T08 | Fire visual only | No reaction |
| SYN-T09 | Two fires same cloud | One accepted consumption and burst |
| SYN-T10 | Cloud expired or pooled reused | Correct instance identity; no stale ignition |
| SYN-T11 | Root budget exhausted | Reject/no cloud consumption or cooldown spend |
| SYN-T12 | No valid target for ignition | No consume in R01 trial |
| SYN-T13 | Cloud consumed | No future toxic ticks |
| SYN-T14 | Ignition overlaps another cloud | No recursive ignition |
| SYN-T15 | Meteor without approved fire tag | No R01 ignition |
| SYN-T16 | Frozen enemy killed by explosion | One Shatter, correct snapshot |
| SYN-T17 | Frozen target nonlethal hit | No Shatter |
| SYN-T18 | Thawed target killed | No Shatter |
| SYN-T19 | Direct Swipe kills frozen enemy | No R01 Shatter; preserve scoped legacy rule |
| SYN-T20 | Legacy passive Shatter + R01 | Single approved owner for overlapping effect |
| SYN-T21 | Ice burst kills frozen neighbor | No recursive Shatter |
| SYN-T22 | Boss terminal kill | No post-result burst/reward |
| SYN-T23 | Thunder rooted qualifying chain | One Overload, <=2 extra targets |
| SYN-T24 | Thunder with no chain hit | No Overload |
| SYN-T25 | Lightning passive without active Thunder | No R01 Overload |
| SYN-T26 | Chain root metadata changes skill tag | Correct causal Thunder detection |
| SYN-T27 | No new target available | No fake arc or cast increment |
| SYN-T28 | Legacy Overcharge/M01 branch overlap | Unique target policy and bounded work |
| SYN-T29 | Reaction lethal plus ordinary attack same tick | One death/Gold/XP |
| SYN-T30 | Multiple eligible reactions same root | Deterministic ordering and shared cap |
| SYN-T31 | Rejected trigger replay | No duplicate activation or consume |
| SYN-T32 | Accepted event target later dies | No duplicate damage/kill or phantom reward |
| SYN-T33 | Pause with pending reaction | Clock and resume policy respected |
| SYN-T34 | Retry/reset | No pending zones, roots or timers carried over |
| SYN-T35 | Low VFX vs high VFX | Identical game outcome for same seed/input |
| SYN-T36 | Hint preview when locked ingredient | No false availability claim |
| SYN-T37 | Immediate vs root damage report | Separate views, no sum duplication |
| SYN-T38 | Boss/Elite/sparse/dense scenarios | Actual caps, targetability and reward rules |
| SYN-T39 | 500/1000+ late build stress | Bounded events, measured responsiveness |
| SYN-T40 | Long Endless soak | No unbounded root/zone/telemetry growth |
| SYN-T41 | B01/C01/M01/R01 test profile | No double application or live-save mutation |
| SYN-T42 | Mode comparison | Shared base reaction logic, explicit modifiers only |

## 13. Implementation handoff and unresolved decisions

Re-audit actual source and current gameplay branch. First implement pure eligibility/dedup tests with current combat event ownership. Prototype one reaction at a time (Combustion is a useful zone-lifecycle vertical slice; Shatter and Overload validate lethal/chain lineage). Compare source before/after and record actual evidence. Resolve OI-021: eligible fire sources, cloud consumption, Shatter source/trigger, Overload source and target rules, whether ordinary explosion propagation after reaction kill is allowed, root and target budget semantics, timing/ordering, coefficient definitions, boss behavior, legacy entitlement mapping and UI text. The R01 values are authored trial choices, not owner-approved defaults. Do not alter production balance, save or asset merely because this specification exists. Use [QA_STANDARD](../engineering/QA_STANDARD.md) for actual test and independent verification. Ultimate and SFX sourcing remain deferred. No code or asset modified.
