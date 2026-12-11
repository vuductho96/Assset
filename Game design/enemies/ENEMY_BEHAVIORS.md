# ZOOMBURST — Enemy Behaviors, State Machines & Counterplay

| Metadata | Value |
|---|---|
| Document ID | ENB-001 |
| Version | 0.2.0 |
| Date | 2026-12-11 |
| Authority | [DECISIONS](../core/DECISIONS.md): DD-002–004, DD-013–016, DD-022 |
| Open items | [OPEN_ITEMS](../core/OPEN_ITEMS.md): OI-004–006, OI-010, OI-022–025, OI-027 |
| Status | ESTABLISHED behavior categories; PROPOSED state contract; OPEN per-species rules |
| Verification | Static documentation review; no animation or runtime verification |

## 1. Purpose and scope

Most enemies should be simple moving targets that sustain rapid chains and satisfying destruction. Variety comes from how selected species move, escape, enter and interact with the arena. Do not burden every ordinary enemy with attack, idle, hit, stun, cast and death clip requirements. A walker can be useful with a walk loop and death treatment; a blinker needs a clear disappear/reappear representation. Preserve an understandable silhouette and recognizable timing. A species should have a reason for each special state.

The player attacks with a pointer field, not a hero. AI must therefore be designed around arena position, valid navigation, neighboring enemies, selected telegraphs, current HP, simulation clock and optional pointer interaction. It must not chase a nonexistent character. Do not invent player HP, contact damage or a conventional character combat system.

This module owns movement and state behavior; [ENEMY_SYSTEM](ENEMY_SYSTEM.md) owns identity and lifecycle, [ELITE_SYSTEM](ELITE_SYSTEM.md) owns Elite ability selection, [WAVE_DIRECTOR](../modes/WAVE_DIRECTOR.md) owns placement/capacity, [SKILLS_AND_STATUS](../gameplay/SKILLS_AND_STATUS.md) owns effect and action-permission semantics, [COMBAT](../gameplay/COMBAT.md) owns damage/death, [INFECTION](../gameplay/INFECTION.md) owns the game clock. Boss signatures remain in their own specifications.

## 2. Requirements

| ID | Requirement | State |
|---|---|---|
| ENB-R01 | Ordinary enemies predominantly use simple locomotion; specials selected per species | ESTABLISHED |
| ENB-R02 | Movement follows valid arena geometry and approved ground/air footprint | ESTABLISHED integrity |
| ENB-R03 | Explicit readable state transitions and bounded special actions | ESTABLISHED direction |
| ENB-R04 | Distinguish dodge, blink, phase, burrow and flying targetability | ESTABLISHED direction; exact policy OPEN |
| ENB-R05 | Freeze/status handling consistent with common skill system | ESTABLISHED integrity |
| ENB-R06 | Spawn-on-death children and summons use director capacity and unique identities | ESTABLISHED integrity |
| ENB-R07 | Player disruption is temporary, telegraphed and restricted to in-game action | ESTABLISHED direction; abilities OPEN |
| ENB-R08 | No death/Gold/XP from fake disappear, animation or canceled spawn | ESTABLISHED |
| ENB-R09 | Animation follows simulation state and actual approved assets | ESTABLISHED workflow |
| ENB-R10 | Timers/callbacks obey lifecycle and reset, including pooled instances | PROPOSED contract |
| ENB-R11 | Bound queries and behavior work; preserve mechanics at low render quality | ESTABLISHED principle |
| ENB-R12 | Reuse existing movement/runner dodge before introducing new behavior code | ESTABLISHED workflow |

## 3. Existing behavior baseline

The pinned revision in [IMPLEMENTATION_BASELINE](../core/IMPLEMENTATION_BASELINE.md) already has `Game.move`, `Game.spawn`, spatial queries, `ArenaMap.walk`, runner dodge configuration (chance .30, cooldown 3.2, distance 45), a Freeze movement gate, boss healing interruption, portal placement and state logic. Existing generic `runner` dodge is not proof of a separate approved runner species. The inspected `tests/unit/spawn.test.ts` includes a test expecting runner evasion of swipe while remaining susceptible to skill damage. It was read, not executed.

`SpawnDirector.ts` includes floating portal profiles for saint and queen, but this does not establish a full air locomotion, Elite or heal implementation. `ArenaMap.ts` uses low-obstacle metadata and exact/approximate clearance queries. Reuse geometry and inspect actual collision semantics before adding movement behaviors. Existing death effects, passive status gates and chain event lineage already exist; do not create competing state ownership. Exact behavior-to-animation bindings are not audited.

## 4. Proposed state architecture BE01

A lightweight state machine with optional composition is enough; no machine learning or complex navigation planner is required for ordinary mobs. Use the existing movement system wherever adequate. Represent lifecycle separately from behavior, status and rendering. A conceptual entity can have a primary movement state, an active ability phase and status instances, but do not permit contradictory transitions (e.g. dead and casting). A single transition owner validates eligibility and emits render events.

```ts
type BehaviorContext = {
  runId: string; now: number; dt: number;
  instanceId: number; speciesId: string;
  position: Point; hp: number; maxHp: number;
  // Read-only snapshots or bounded queries to existing authorities.
};
type Intent =
  | { kind: 'move'; destination: Point }
  | { kind: 'beginAbility'; abilityId: string }
  | { kind: 'requestSpawn'; speciesId: string; count: number }
  | { kind: 'transition'; state: string }
  | { kind: 'none' };
```

Behavior issues intents; movement applies clearance, spawn director admits requests, combat applies damage, status system applies restrictions. This is a proposed interface, not a demand to duplicate the Game class. Use the simulation clock for gameplay deadlines. Event ordering between accepted death, status expiry, ability release and terminal transition must follow existing authority or a documented approved rule. Do not use an animation end event or wall-clock timeout as an unguarded gameplay trigger.

### 4.1 State transition rules

- Arrival completes only after authorized activation; visual animation alone does not create a live target.
- Ordinary movement selects a valid destination, moves and reselects on arrival, blockage or configured interval. Avoid unnecessary per-frame random target selection.
- Special ability phases conceptually include ready, tell, active/release, recovery. Not all abilities require a distinct animation for each phase.
- Status may suppress movement or ability progression according to explicit policy. Freeze is not automatically a full clock pause.
- Accepted death preempts live behavior; delayed casts, teleports and summoning cannot continue unless an explicit accepted death effect owns them.
- An enemy must not remain permanently unreachable merely because an animation is unavailable or a destination failed.

## 5. Ordinary behavior library

### 5.1 Walker and runner

Walkers are the main horde volume. Use simple valid wandering, directional movement and occasional retargeting. Runner differs by speed and, when selected, a simple evade or dash. Keep movement readable across viewport sizes; animation speed should convey pace but cannot determine displacement. Do not let normal runner speed turn into invisible teleportation. When a destination becomes invalid after resize, reuse map correction or request a valid reachable point. Never respawn and re-credit the same unit.

Recommended test cases include narrow maps, obstacle avoidance, dense crowds, very low frame rate and freeze mid-move. A valid fast swipe should still hit a target that does not successfully evade; do not rely only on checking the last pointer point. See COMBAT for sweep geometry.

### 5.2 Flying/floating

Flying is locomotion, not a tier or an immunity. An enemy may pass approved low obstacles while still respecting boundaries, forbidden zones and configured air constraints. Separate apparent height/shadow from collision projection. Decide whether the target position represents a floor anchor or air hit center and maintain consistency between rendering, collision and spawn footprint. All enabled attack types should follow an explicit targetability rule. Do not make an otherwise ordinary flying enemy permanently immune to Swipe by default.

### 5.3 Evade and dash

A short dodge can make selected fast enemies distinct. Reuse the existing runner mechanism first. Candidate states: move → detect eligible swipe threat → bounded evade/dash → recover → move. Trigger probability, cooldown, distance, path and repeated-dodge handling are OPEN. Validate destination and swept movement to prevent clipping through solid geometry. A failed dodge must not loop indefinitely or grant free invulnerability. Distinguish a successfully moved target from an explicit i-frame mechanic; a skill may still damage an evading target under the current runner semantics. Do not implement a global all-damage immunity just to reproduce an existing swipe evade.

### 5.4 Blink/teleport

Blink changes location, unlike a normal fast dash. Candidate phases: visible tell → disappearance → relocation to a validated destination → visible arrival → recovery. Exact targetability during transit, cooldown, maximum displacement and timing OPEN. Validate destination before committing or define a bounded retry/fallback that remains valid. If no destination exists, retain/recover at a valid point rather than disappear forever. A blink keeps the same instance ID, HP, status ownership and reward eligibility. It is not death or new discovery.

### 5.5 Phase

Phase may change collision or targetability without moving to a new point. It must have a visibly distinct cue and an explicit attack-source compatibility table. Do not automatically block poison ticks, Freeze or explosions merely because the sprite becomes translucent. Decide whether existing statuses persist, tick, pause or expire normally during phase. Always bound duration and prevent chained reapplications from locking the enemy in permanent immunity.

### 5.6 Burrow and emerge

A selected creature may enter the ground, move or wait beneath it, then reappear. Candidate state sequence: move → burrow tell → underground → valid emerge tell → active. Head-first animation belongs to the Abyssal Burrower boss specification, not all ordinary enemies. For normal burrowers the approved visual clip and timing determine representation. Validate the emergence footprint, account for reserved positions, and define a no-valid-location recovery. Same instance identity and HP persist. Hidden states may still count toward Infection depending on OI-004; do not remove them from the population simply because they are not rendered. Targetability and Freeze behavior remain OPEN.

### 5.7 Split on death

The adult skeleton producing smaller skeletons is a prior content concept. Child roster, count, spawn timing, inheritance and rewards require a species specification. An accepted parent death may issue exactly one split request; each admitted child is a separate instance. Do not spawn children on a non-lethal hit, a cosmetic death animation replay, a debug clear or a portal cancellation. Respect director capacity and geometry, even if a death occurs near an obstacle or screen edge. A bounded retry or partial admission policy must be agreed; do not delete existing live enemies or grant rewards for denied children. Keep a parent reference only as long as needed for attribution; do not keep the entire dead object alive in memory.

Skeleton child movement can be fast, chaotic and playful in silhouette/motion while remaining within mature Gothic visual direction. Chaotic movement is a locomotion candidate, not a requirement for frame-dependent random jitter or motion across forbidden areas. Use readable directional changes and stable hitboxes. Do not require children to recursively split unless separately approved.

### 5.8 Summoner/reproducer

Selected Elite or boss may spawn additional enemies while alive. Condition, cast timing, child pool, local/total offspring cap, interval and whether a cast is interruptible are OPEN. A summon intent routes through the same eligibility and spawn capacity as the wave director. Tie pending requests to owner/encounter identity so cancellation and terminal cleanup are possible. Decide whether accepted summons persist after owner death; do not assume they disappear for free or credit their removal as kills. Distinguish an active cast from a death-triggered split.

## 6. Targetability policy worksheet

Complete this table per species/behavior before implementation. Entries marked OPEN must not become implicit invulnerability. Current behavior is retained where an authorized migration has not changed it.

| State | Swipe | Active skill | Blast/chain | Existing DOT | Infection |
|---|---|---|---|---|---|
| Ordinary active | Normal combat rules | Normal combat rules | Normal combat rules | Status rules | Live pressure |
| Floating active | Explicit projection | Explicit projection | Explicit projection | Status rules | OPEN weight |
| Evade movement | Existing runner rule or approved behavior | Existing runner skill interaction or explicit rule | OPEN if modified | OPEN if modified | Live pressure |
| Blink transit | OPEN | OPEN | OPEN | OPEN | OPEN weight |
| Phase | OPEN | OPEN | OPEN | OPEN | OPEN weight |
| Underground | OPEN | OPEN | OPEN | OPEN | OPEN weight |
| Frozen active | Not automatic immunity | Skill/status rules | Skill/status rules | Status rules | OPEN weight if changed |
| Dead/cosmetic corpse | No | No | No | No new damage | Not live |

Targetability checks must use gameplay state at hit resolution, not renderer visibility. Repeated status applications require the shared expiry/stacking policy. Avoid separately toggling several boolean immunity flags without ownership and reset rules.

## 7. Enemy disruption of player actions

Selected enemies were discussed with frost cursor slow, web-related movement or Swipe restriction, temporary silence and exceptional loss of temporary card stacks. These are content candidates, not a mandatory list of abilities to implement. Only the boss screen-web signature is established in direction; its exact timing and skill availability remain open. See SKILLS_AND_STATUS and [ABYSSAL_BURROWER](../bosses/act02/ABYSSAL_BURROWER.md).

A disruption must affect in-game action only, not the operating system cursor, browser accessibility, pause or exit controls. Distinguish reducing effective aim/trace speed from suppressing Swipe damage, and from blocking active skill casts. Voice, keyboard and button skill inputs must share the same permission check. Every adopted ability needs a tell, active interval, bounded recovery, source ownership, clear UI cue and expiry. Multiple sources must not clear each other's active restrictions incorrectly or create a permanent lock. Use explicit overlap policy. If a card penalty is ever approved, it may only affect run-local state through the card authority; no permanent tree ranks, Gold, unlocked content or saved records can be removed. Do not implement this exceptional mechanic without a separate design decision.

## 8. Animation and implementation mapping

| Behavior | Minimal candidate clips | Optional, only if needed |
|---|---|---|
| Walker | walk; accepted death treatment | idle, hit effect |
| Runner | run; death | evade/dash |
| Flyer | fly/hover; death | turn, special |
| Blinker | move; vanish/arrival representation; death | separate tell |
| Burrower | move; burrow; emerge; death | underground indicator |
| Splitter | movement; death | child spawn effect |
| Healer/Summoner | movement/hover; special; death | interruption/recovery |

This is a mapping guide, not an asset production order. Reuse approved actual clips with metadata; one clip may serve several phases only if the behavior remains readable. Avoid arbitrary frame durations. Asset clip time is not authoritative for damage, spawn or healing. If a visual is sped up for performance, gameplay timing remains unchanged. Record frame event alignment under the approved skill/ability timeline. Preserve original art and source files.

## 9. Performance and lifecycle

Use existing spatial queries rather than pairwise scans for local behaviors. Ordinary navigation should have low overhead; condition checks can be staggered in simulation time if they preserve rules. Special actions use bounded retries and per-owner timers; do not start independent intervals for every enemy. Pool only after measuring allocation pressure and reset all mutable state. Lower render quality may reduce particles, not hitability or status duration. During inactive gameplay states, no new live behavior work should advance unexpectedly. Pause/cancel semantics for existing portals are governed by WAVE_DIRECTOR and INFECTION. Terminal/retry invalidates old casts, split requests, delayed relocation and status ownership. Long run memory must not grow with every historical death.

## 10. Acceptance test matrix (NOT EXECUTED)

| ID | Scenario | Expected | Requirement |
|---|---|---|---|
| ENB-T01 | Ordinary walker in open map | Simple valid movement | R01 |
| ENB-T02 | Walker crosses blocked area | Cannot enter forbidden footprint | R02 |
| ENB-T03 | Runner crossing fast swipe | Shared sweep/evade policy applied | R04 |
| ENB-T04 | Evade succeeds | Same ID, no death credit | R08 |
| ENB-T05 | Evade destination invalid | Bounded failure/recover | R03 |
| ENB-T06 | Skill hits existing evading runner | Existing skill interaction preserved | R12 |
| ENB-T07 | Flying over allowed low obstacle | Correct approved air clearance | R02 |
| ENB-T08 | Flying outside arena | Rejected even if sprite fits | R02 |
| ENB-T09 | Blink to invalid point | No permanent disappearance | R04 |
| ENB-T10 | Successful blink | HP/status/ID retained | R04 |
| ENB-T11 | Blink then death | No subsequent arrival | R10 |
| ENB-T12 | Phase becomes transparent | Not automatically immune | R04 |
| ENB-T13 | Phase expiry | Targetability restored as specified | R04 |
| ENB-T14 | Burrow enters underground | Explicit hit/pressure policy | R04 |
| ENB-T15 | Emergence obstructed | Bounded valid recovery | R02 |
| ENB-T16 | Freeze during move | Common status rules | R05 |
| ENB-T17 | Freeze during cast | Explicit approved cast policy | R05 |
| ENB-T18 | DOT active before hidden state | Documented tick/expiry behavior | R05 |
| ENB-T19 | Adult splitter lethal twice | One split request | R06 |
| ENB-T20 | Adult non-lethal hit | No death-triggered children | R06 |
| ENB-T21 | Split at cap | No overflow or reward fabrication | R06 |
| ENB-T22 | Child spawn near wall | Valid footprint only | R02 |
| ENB-T23 | Child killed | Own identity and legitimate reward | R08 |
| ENB-T24 | Summon cast while owner dies | Approved cancellation, no orphan timer | R10 |
| ENB-T25 | Unlocked roster excludes summon | Request denied with diagnostic | R06 |
| ENB-T26 | Slow/cursor disruption ends | Input restored; OS unchanged | R07 |
| ENB-T27 | Silence with voice/keyboard/button | Consistent action permission | R07 |
| ENB-T28 | Overlapping restrictions | Expiry ownership respected | R07 |
| ENB-T29 | Card penalty candidate not approved | No change to card or profile | R07 |
| ENB-T30 | Missing animation | Explicit asset gap, no silent immunity | R09 |
| ENB-T31 | Render frame rate reduced | Gameplay timers unchanged | R09 |
| ENB-T32 | Pause/level-up mid-state | No unauthorized gameplay advance | R10 |
| ENB-T33 | Retry during teleport/summon | No old-run work in new match | R10 |
| ENB-T34 | Reuse instance with prior debuff | All mutable fields reset | R10 |
| ENB-T35 | Large ordinary horde | Bounded queries; no all-pairs AI | R11 |
| ENB-T36 | Reduce cosmetic effects | Same damage/reward outcomes | R11 |

## 11. Release gate

BE01 is a candidate implementation contract. OI-022/023 own species behavior and timings, OI-004 owns pressure, OI-006 owns status semantics, OI-010 owns overflow, OI-027 owns assets. Confirm actual enemy specs and clip metadata, test each chosen behavior independently and in a mixed horde, and verify cross-mode parity before enabling it. Use [PERFORMANCE](../engineering/PERFORMANCE.md) and [QA_STANDARD](../engineering/QA_STANDARD.md). No test listed above has been executed in this documentation batch.
