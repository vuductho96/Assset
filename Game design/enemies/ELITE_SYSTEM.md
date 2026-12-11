# ZOOMBURST — Unique Elite Enemies, Threats & Balance

| Metadata | Value |
|---|---|
| Document ID | ELI-001 |
| Version | 0.2.0 |
| Date | 2026-12-11 |
| Authority | [GAME_DESIGN](../GAME_DESIGN.md): GDD-E02; [DECISIONS](../core/DECISIONS.md): DD-011–016, DD-022 |
| Open items | [OPEN_ITEMS](../core/OPEN_ITEMS.md): OI-011, OI-015, OI-022–025, OI-027, OI-037 |
| Status | ESTABLISHED unique Elite direction; PROPOSED E02 balance experiment; OPEN final roster and stats |
| Verification | Arithmetic and document review only; no gameplay, art or performance verification |

## 1. Design objective

An Elite is a recognizable priority threat inside a horde, not an ordinary zombie with a large HP multiplier and a colored outline. Elites are rarer, noticeably more durable, more rewarding and capable of selected conditional behaviors. They create a decision: continue clearing the crowd or focus on the special enemy before its ability changes arena pressure. Normal enemies remain the main volume of satisfying chain destruction. A strong build should eventually dispatch formerly dangerous Elites quickly; this is earned progression, not a balance failure by itself.

Unique Elites are the approved direction. Random affixes, rare/legendary monster subtiers, procedural modifiers and additional Elite currencies are not approved. Not every Elite needs healing, shields, reproduction and disruption simultaneously. Give each a recognizable primary identity and a limited number of meaningful actions. Avoid mandatory long invulnerability, automatic healing that cannot be interrupted or countered, or overlapping restrictions that remove control indefinitely.

## 2. Requirements

| ID | Requirement | State |
|---|---|---|
| ELI-R01 | Explicit distinct Elite tier, not a generic type/skin heuristic | ESTABLISHED direction |
| ELI-R02 | Minority population, distinguishable from ordinary hordes | ESTABLISHED; ratios OPEN |
| ELI-R03 | Noticeably higher durability and rewards under comparable conditions | ESTABLISHED; multipliers OPEN |
| ELI-R04 | Conditional behavior with distinct identity and understandable counterplay | ESTABLISHED; catalog OPEN |
| ELI-R05 | Bounded cast, healing, buff, shield or summon behavior as applicable | ESTABLISHED integrity; rules OPEN |
| ELI-R06 | Preserve earned power; no reactive HP scaling to build strength | ESTABLISHED |
| ELI-R07 | No random Affix Elite or extra currency by default | ESTABLISHED |
| ELI-R08 | Shared stats, rewards, status and behavior across modes | ESTABLISHED |
| ELI-R09 | Correct tier-specific attribution, including legacy migration | ESTABLISHED integrity |
| ELI-R10 | State cues, silhouettes and approved animations remain readable in dense effects | ESTABLISHED |
| ELI-R11 | Bounded local queries, timers, offspring and effects | PROPOSED contract |
| ELI-R12 | Balance using equal-condition tests and actual reward/pressure metrics | PROPOSED test plan |

## 3. Integration boundaries

[ENEMY_SYSTEM](ENEMY_SYSTEM.md) owns tier, base stats and life/death identity. [ENEMY_BEHAVIORS](ENEMY_BEHAVIORS.md) owns movement and generic state rules. [ENEMY_PACKS](ENEMY_PACKS.md) owns roster and eligibility. [WAVE_DIRECTOR](../modes/WAVE_DIRECTOR.md) admits spawn/summon requests and schedules composition. [DIFFICULTY](../balance/DIFFICULTY.md) owns approved difficulty modifiers. [COMBAT](../gameplay/COMBAT.md) owns damage and accepted death, [SKILLS_AND_STATUS](../gameplay/SKILLS_AND_STATUS.md) owns statuses, [INFECTION](../gameplay/INFECTION.md) owns pressure. [ECONOMY](../progression/ECONOMY.md) owns Gold/XP policy and settlement. [ART_AND_ASSET_STANDARD](../assets/ART_AND_ASSET_STANDARD.md) and [GAME_FEEL](../gamefeel/GAME_FEEL.md) own visuals. [STAT_TRACKING](../data/STAT_TRACKING.md) owns records and attribution. Boss phases are not Elite abilities by default.

## 4. Existing source gap

At pinned revision `c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb`, `Game.damage` counts a non-normal generic type (except boss skin) as an Elite. `PassiveCombat.swipeBonus` also has a non-normal condition for Elite damage. `SpawnDirector.composition` calculates a non-normal share influenced by difficulty. Current runner, tank and exploder generic archetypes differ in HP, speed and base rewards, but they are not proof of an approved Elite taxonomy. Current saint and queen skins use the generic `normal` type; do not infer that either has a functional healing/summoning state.

The legacy Cathedral Overlord has a heal interruption path; it is a boss-specific observation, not evidence of the Stained Saint heal. Review [IMPLEMENTATION_BASELINE](../core/IMPLEMENTATION_BASELINE.md) and actual source before implementation. The target change needs explicit tier checks across director, passive bonuses, combat stats, UI, run ledger and account reward. Preserve historic aggregate counts and do not claim to reconstruct past unique Elite kills. Do not delete the old systems solely because this module proposes a new contract.

## 5. Elite design card template

Each approved Elite specification must include the following fields before gameplay integration:

| Field | Required content |
|---|---|
| Identity | Stable species ID, display name, tier, approved art reference and pack |
| Role | Primary threat, intended player response, distinction from Normal/Boss |
| Base stats | HP, movement, hit geometry, base Gold/XP, units and reference difficulty |
| Ability | Condition, target selection, tell, release, recovery, cooldown, limits |
| Interactions | Freeze, stun if supported, phase, DOT, hit interruption, immunity/resistance |
| Spawn | Eligible maps/channels, group limit, local/global cap and director policy |
| Visual | Silhouette, animation state mapping, visible cast/heal cue, essential HUD behavior |
| Lifecycle | Owner/death/cancel, pending summons and statuses, cleanup |
| Validation | Seeded scenarios, balance measurements, regression and asset review |

No Elite is release-ready because a master image or a GIF exists. The asset path, animation frames, hitbox, mechanics and approved membership must be confirmed. An Elite may use normal locomotion with a distinctive special, avoiding unnecessary new animations. Generic behavior components should be reusable across species without making every Elite identical.

## 6. Proposed balance experiment E02

All values in this section are candidate **test settings**, not approved production defaults. OI-023 and OI-015 remain OPEN. Compare against a representative ordinary species at the same difficulty, elapsed time and map. Define the normal reference HP `H`, reward `G` and XP `X`; use a designated reference, not the weakest possible species just to inflate the apparent multiplier. Do not multiply an already boosted Elite value twice.

| Parameter | Low-pressure test | Reference test | High-pressure test |
|---|---:|---:|---:|
| Elite HP / reference Normal HP | 3x | 5x | 8x |
| Elite base Gold / reference Normal Gold | 3x | 5x | 7x |
| Elite base XP / reference Normal XP | 2x | 3x | 4x |
| Desired Elite individual share of ordinary+Elite wave arrivals | 2% | 4% | 7% |
| Healing example per successful cast / max HP | 10% | 15% | 20% |
| Heal example minimum interval | 12s | 10s | 8s |
| Heal example max successful casts per lifetime | 1 | 2 | 2 |

The three columns are experimental bundles only; independently vary parameters to identify the actual cause of imbalance. Do not assume they correspond to Easy/Normal/Hard or that a healing cap applies to all Elites. Actual HP and reward rounding must follow the existing stat and Economy authorities. Elite population share excludes bosses and is measured on accepted wave arrivals, not portal requests. Also measure concurrent alive share and mean lifetime; slow-to-kill Elites can accumulate far above their arrival share. Define an active cap through the director before release, not a hidden runtime delete rule.

### 6.1 Why spawn share alone is insufficient

For a simple steady arrival process, estimated living Elite fraction is approximately `p * L_e / ((1-p)*L_n + p*L_e)`, where `p` is Elite arrival share and `L_e`, `L_n` are mean lifetimes. For an illustrative p=4% and lifetime ratio 5:1, the active fraction is 20/(96+20) ≈17.2%, not 4%. With p=7% and ratio 8:1, it is 56/(93+56) ≈37.6%. These are toy estimates, not actual simulated enemy counts; capacity, crowd effects, skills and boss interactions alter them. They explain why high HP and high Elite spawn rate should not be tuned independently without examining active population.

### 6.2 Reward economics

For single-target combat in a simplified model, 5x HP and 5x Gold yield roughly the same raw Gold per unit HP as the Normal reference. A 5x Gold Elite can still be less efficient if healing, travel, invulnerability or lost chain opportunities add time. Conversely a high Gold reward may become highly efficient for a late build that kills Elite and Normal in one pulse. That late-build payoff can be intentional; evaluate Gold/min, active Elite pressure and time to permanent upgrades across the full progression curve rather than forcing equality.

The E02 reference test with 5x HP and two successful 15% max-HP heals can require up to 6.5x reference HP in total effective damage (if both heals fully restore the intended amount), before other effects. Healing must never exceed missing HP, grant XP or reset death state. A 5x Gold reward for 6.5x effective damage is about 0.77 of the Normal Gold/HP ratio in this isolated example. Test actual kill rate, interruptions and horde effects before adjusting reward. Do not add compensation outside the approved Economy path.

### 6.3 Interaction with B01/C01/M01/R01

The previous permanent-tree B01 and card C01, milestone M01 and reaction R01 are proposals, not live defaults. Test base, partially progressed and complete profiles separately. For illustration only, C01 Swipe Damage rank 6 plus B01 +45% gives 3.625x base damage before other mechanics. An Elite with 5x a 1-HP normal reference would take 2 isolated effective hits at that damage if no other modifiers apply, not necessarily two complete Swipe passes. At reference base strength it takes 5 hits. A same-condition Elite becoming easy for the progressed player is expected. Do not increase its HP in response to the selected Card or permanent tree.

## 7. Ability framework and counterplay

Candidate state sequence: moving/ready → condition validated → tell → release/active → recovery → ready. Cooldown, cast count, local ownership and target state are checked by the simulation. Animation maps to these states; no heal or spawn triggered by replaying a clip. Each ability must have an explicit status-interaction policy: e.g. whether Freeze delays movement only, whether an accepted hit interrupts a cast, and what happens to a pending release on owner death. Use the shared clock and combat event authority. An Elite must remain killable under the approved rules.

| Archetype candidate | Primary action | Required counterplay / tuning |
|---|---|---|
| Healer | Restore own HP or selected ally HP | Bounded amount, cast limit/cooldown; visible tell, interrupt or other agreed response |
| Buffer | Temporary nearby enemy enhancement | Bounded radius, targets, duration; clear source cue and expiry |
| Summoner | Request additional eligible units | Director cap, cooldown, owner/child limits and valid positions |
| Reproducer | Conditional offspring | Bounded offspring and lineage; no infinite multiplication |
| Shielded | Temporary defensive phase | Clear defense tell, finite uptime, explicit valid attack sources |
| Evader | Conditional dash/blink | Valid location, limited repetition, not permanent immunity |
| Disruptor | Selected temporary input/skill restriction | Bounded duration, visible tell, common permission gate and recovery |

These are reusable ability categories, not a finalized Elite roster. The approval of unique Elites does not authorize adding every category. Do not add damage to player HP, a permanent card-stack removal mechanic or arbitrary element. Use BE01 only as an implementation candidate. Heal/buff target queries should be bounded and use existing spatial infrastructure; evaluate conditions at meaningful intervals rather than every possible entity pair on every frame.

### 7.1 Heal and buff invariants

For an approved healing cast, validate owner/target alive and eligible at release, clamp to missing HP, reject NaN/negative values, emit actual healed amount, and never turn healing into a kill or reward event. A simultaneous lethal hit and heal must follow documented event ordering; accepted death cannot be reversed by a later heal. If self-heal and ally heal are both proposed, choose target-selection rules and duplicate prevention. Temporary buffs must identify owner, target, stat, expiry and stacking rule. Do not mutate canonical base stats or retain an expired modifier across retry. Buffing a horde is an explicit enemy action, not a hidden adaptive response to player power.

### 7.2 Summon and defensive invariants

A summon is an intent, not direct allocation. Route it through director and pack eligibility; maintain owner counters for reserved/active offspring according to approved policy. Resolve whether existing children persist after owner death; canceled pending requests cannot become kills. A shield must distinguish reduced damage, specific attack immunity and full targetability change. Render communicates what is actually active. Do not add blanket immunity for all Elites or automatically make bosses follow Elite shield rules. Disruption uses common skill permission; never permanently freeze the OS pointer or disable pause/exit.

## 8. The Stained Saint — concept-specific integration note

Known prior visual concept: a floating saint-like Elite, with a central blood orb that appears to pull/support the body. The self-healing animation was directed to close armor from the lower slit beneath the orb, not with external side panels. Hover/idle, move, death and heal clips were discussed. Exact source files, silhouette, duration, cast timing and pack assignment are not verified in this batch. Do not silently bind the old `saint` skin to this character, generate replacement assets or change the armor motion.

Candidate mechanical interpretation: hover/move as its ordinary state; under an approved HP/condition rule, enter heal tell, close armor, release one bounded heal, then reopen/recover. The existing Cathedral Overlord interruption code may provide a reusable pattern, but an interruptible Saint heal is a proposal until selected. If heal is not interrupted by damage, define a fair alternative counterplay and a finite number of successful casts. No automatic shield or invulnerability is implied by closed armor. E02 healing values above can be trialed, not committed as final.

The blood orb, armor state and actual heal event should correspond visibly. Show healing amount only when real HP is restored, distinguish interruption or failed target, and avoid visually completing a full heal when it was rejected. Do not play the death clip twice after several overlapping damage sources. The death event removes the Saint from pressure and reward eligibility before cosmetic body remains. Preserve its approved visual identity while making cast state readable amid Meteor, chain and poison effects.

## 9. Readability, statistics and performance

Use silhouette, scale and unique movement as primary recognition. Optional outline, aura or HP cue should supplement rather than replace art. Avoid requiring a permanent large health bar over every Elite or using color alone. Keep cues visible under reduced effects and avoid flooding the center announcement on every Elite hit. Boss health bar remains encounter-specific. Validate at desktop and mobile candidate viewport sizes, dense hordes and high VFX settings.

Track requested/accepted spawn counts by tier, simultaneous live Elite count, lifetime, cast attempts/releases/interruptions, effective heal, child count, kill count, Gold/XP and actual time-to-kill. Separate primary ability work from cosmetic emissions. Do not automatically label all legacy non-normal kills as a newly named Elite. If existing passive bonuses use legacy type semantics, migrate in an explicitly reviewed scope and retest numerical effects. No changes to historical Gold, skill points or records without approved migration.

Use bounded timers and local queries; no unbounded per-Elite history. Pooling reset includes health, pending casts, heal counts, ownership, buffs, disruption, child handles and state deadlines. On terminal/retry invalidate any delayed action. Lower VFX quality may simplify visuals but cannot reduce healing/ability duration or grant extra hit eligibility. See [PERFORMANCE](../engineering/PERFORMANCE.md).

## 10. Balance and verification plan

Run same seeded map/difficulty/time scenarios at base, 10%, 30%, 60% and complete permanent progression (progress measure as defined by the approved tree), plus representative Swipe, elemental and chain builds. Include comparable budget investment and no-upgrade controls. Test isolated Elite, normal horde with one Elite, several Elite archetypes, capped spawn, late Endless and boss overlap where allowed. Compare time-to-kill, hits and Swipe passes, kill rate, Infection trajectory, accepted/live tier shares, effective healing, Gold/min, cast interruption frequency, frame-time percentiles and input responsiveness. Use current existing balance tooling where suitable; no test result is implied by this plan. Tune individual parameters before declaring a whole difficulty too easy/hard.

## 11. Acceptance test matrix (NOT EXECUTED)

| ID | Scenario | Expected | Requirement |
|---|---|---|---|
| ELI-T01 | Normal runner killed | No Elite credit | R01 |
| ELI-T02 | Explicit Elite with generic normal stats | Tier recognized correctly | R01 |
| ELI-T03 | Boss killed | Not counted as ordinary Elite | R01 |
| ELI-T04 | Elite encountered in both modes | Identical base rules | R08 |
| ELI-T05 | Requested vs accepted groups | Track individual population share | R02 |
| ELI-T06 | Long Elite lifetime | Active population measured/capped by policy | R02 |
| ELI-T07 | Base comparison Normal vs Elite | Higher durability and reward under approved stats | R03 |
| ELI-T08 | Complete permanent profile on same encounter | No adaptive HP compensation | R06 |
| ELI-T09 | Candidate unapproved affix | Not enabled | R07 |
| ELI-T10 | Valid heal below max HP | Clamped real healed amount | R05 |
| ELI-T11 | Heal at full HP | No extra HP or reward | R05 |
| ELI-T12 | Repeated heals | Respect chosen cooldown and lifetime limits | R05 |
| ELI-T13 | Lethal hit before heal release | No resurrection | R05 |
| ELI-T14 | Interruptible cast hit | Approved interruption and recovery | R04 |
| ELI-T15 | Non-interruptible ability | Clear bounded alternative counterplay | R04 |
| ELI-T16 | Freeze during tell | Explicit shared status policy | R05 |
| ELI-T17 | Buff expires | Modifier removed, base definition unchanged | R05 |
| ELI-T18 | Overlapping buffs | Defined stacking and ownership | R05 |
| ELI-T19 | Summon at cap | No unauthorized spawn or live deletion | R11 |
| ELI-T20 | Reproduction repeated | Bounded lineage and offspring | R11 |
| ELI-T21 | Owner dies with pending summon | Approved cancel/persist policy | R05 |
| ELI-T22 | Shield expires | Targetability restored | R05 |
| ELI-T23 | Disruption overlaps another status | Bounded owned permissions and recovery | R05 |
| ELI-T24 | Several lethal sources | Single Elite reward and stat credit | R09 |
| ELI-T25 | Legacy aggregate history | No invented per-species counts | R09 |
| ELI-T26 | Legacy Elite damage passive | Retest explicit tier migration | R09 |
| ELI-T27 | Saint heal animation | Approved lower-slit armor motion, actual heal sync | R10 |
| ELI-T28 | Saint asset not located | Gap reported; no silent replacement | R10 |
| ELI-T29 | Large effects overlap Elite | Essential cues remain visible | R10 |
| ELI-T30 | Reduced effects setting | Same damage, status and rewards | R10 |
| ELI-T31 | Pause during cast | No unauthorized release | R11 |
| ELI-T32 | Retry during heal/offspring | Old-run actions cannot execute | R11 |
| ELI-T33 | Pool reuse | No prior cast/buff/owner state | R11 |
| ELI-T34 | Long session with multiple Elites | No unbounded query or timer growth | R11 |
| ELI-T35 | Seeded low/reference/high E02 trial | Actual stats recorded, not asserted | R12 |
| ELI-T36 | Same Gold invested in different builds | Compare actual strengths, not equalize DPS | R12 |
| ELI-T37 | Strong build clears old Elite instantly | Legitimate progression; verify accounting | R06 |
| ELI-T38 | Reward and pressure sensitivity test | Report measured trade-offs and open issues | R12 |

## 12. Release gate

OI-023 owns final Elite catalog, ratios, rewards, abilities and timing. OI-015 owns difficulty; OI-011 owns rewards; OI-022 owns behavior targetability; OI-027 owns approved art. E02 is an experimental numerical envelope, not a production patch. Verify actual assets, explicit tier migration, ability counterplay, population and reward balance before release. Do not label the candidate Saint behavior implemented or the E02 values balanced without executed evidence. Follow [AGENTS](../AGENTS.md) and [QA_STANDARD](../engineering/QA_STANDARD.md).
