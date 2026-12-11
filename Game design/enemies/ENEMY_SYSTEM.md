# ZOOMBURST — Shared Enemy System & Registry

| Metadata | Value |
|---|---|
| Document ID | ENS-001 |
| Version | 0.2.0 |
| Date | 2026-12-11 |
| Authority | [GAME_DESIGN](../GAME_DESIGN.md): GDD-E01–E02, GDD-P07; [DECISIONS](../core/DECISIONS.md): DD-002–004, DD-011–016, DD-026, DD-030 |
| Open items | [OPEN_ITEMS](../core/OPEN_ITEMS.md): OI-004, OI-008, OI-010–011, OI-015, OI-022–025, OI-027, OI-036–038 |
| Status | ESTABLISHED shared identity and enemy direction; PROPOSED registry architecture; OPEN roster, tuning and asset bindings |
| Verification | Document and pinned source-baseline review only; no executed runtime tests |

## 1. Design purpose

Enemies are the primary material of ZOOMBURST's destruction loop. A player does not move a hero or lose conventional HP. Ordinary enemies fill the arena and create the opportunities for swipe kills, explosions, chain reactions, combinations and temporary build growth. Selected ordinary species complicate movement or attack timing. Elite enemies change target priority, and bosses provide distinctive encounter-level challenges. Infection pressure comes from the living arena population and approved modifiers, not from a second health system.

A visually impressive enemy is not automatically an Elite. A runner can be normal; a slow durable species can be normal; a flying species can be normal. An Elite may walk, fly, summon or heal, but its tier follows its explicit design identity. Treat difficulty, species, behavior, visual skin and tier as independent concepts. This separation is critical because spawn composition, kill statistics, rewards, missions and future bestiary entries all consume the same identity.

The shared system must allow new map-themed packs without copying the combat engine. A species appearing in Campaign and Endless has the same base HP, movement, reward rules, status compatibility and behavior. Explicit encounter, time and difficulty modifiers may alter the effective values. Do not derive a hidden enemy power multiplier from permanent purchases or the current run build merely to cancel player growth.

## 2. Requirements

| ID | Requirement | State |
|---|---|---|
| ENS-R01 | One canonical enemy definition, stable species ID and shared behavior across modes | ESTABLISHED |
| ENS-R02 | Distinguish Normal, Elite and Boss from locomotion, statistical archetype and skin | ESTABLISHED direction |
| ENS-R03 | Ordinary hordes remain numerous, readable and mostly simple | ESTABLISHED |
| ENS-R04 | Spawn only eligible, validated instances through shared placement/capacity accounting | ESTABLISHED integrity |
| ENS-R05 | Resolve hitability, status and collision from gameplay state rather than sprite pixels | ESTABLISHED integrity; policies OPEN |
| ENS-R06 | Apply deterministic, explicit difficulty/time modifiers; no automatic build cancellation | ESTABLISHED |
| ENS-R07 | Accept lethal transition once and issue one legitimate kill/Gold/XP event | ESTABLISHED |
| ENS-R08 | Maintain stable instance identity, ownership and lifecycle across spawn/death/reuse | PROPOSED contract |
| ENS-R09 | Bind animation only to real approved assets and implemented states | ESTABLISHED workflow |
| ENS-R10 | Feed authoritative enemy identity to statistics, missions, collection and records | ESTABLISHED direction |
| ENS-R11 | Keep simulation, rendering and asset data separable; bound long-run work | ESTABLISHED principle |
| ENS-R12 | Audit/migrate current generic types without corrupting existing progression | ESTABLISHED workflow; migration OPEN |

## 3. Responsibility boundaries

| Module | Owns |
|---|---|
| [ENEMY_BEHAVIORS](ENEMY_BEHAVIORS.md) | Locomotion, state transitions, targeting, children and summon intentions |
| [ENEMY_PACKS](ENEMY_PACKS.md) | Map/Act membership and eligibility, composition configuration |
| [ELITE_SYSTEM](ELITE_SYSTEM.md) | Elite identity, conditional ability rules, scarcity, reward tuning |
| [BOSS_SYSTEM](../bosses/BOSS_SYSTEM.md) | Encounter selection, phase and boss-specific abilities |
| [WAVE_DIRECTOR](../modes/WAVE_DIRECTOR.md) | Spawn request, placement, reservation, activation, cap |
| [COMBAT](../gameplay/COMBAT.md) | Damage, event lineage, accepted death and chain accounting |
| [SKILLS_AND_STATUS](../gameplay/SKILLS_AND_STATUS.md) | Skill targetability, status rules and player-action restriction |
| [INFECTION](../gameplay/INFECTION.md) | Pressure formula and match lifecycle |
| [DIFFICULTY](../balance/DIFFICULTY.md) | Explicit scaling and difficulty IDs |
| [ECONOMY](../progression/ECONOMY.md) | Base reward and settlement policy |
| [STAT_TRACKING](../data/STAT_TRACKING.md), [BESTIARY](../collection/BESTIARY.md) | Shared attribution, discovery and progression records |
| [ART_AND_ASSET_STANDARD](../assets/ART_AND_ASSET_STANDARD.md) | Approved animation and asset metadata |

## 4. Pinned implementation baseline

Reference: [IMPLEMENTATION_BASELINE](../core/IMPLEMENTATION_BASELINE.md), revision [`c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb`](https://github.com/vuductho96/ZoomBurst/commit/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb). The observations below refer to source inspected earlier in this documentation sequence, not a fresh runtime benchmark or a guarantee about current HEAD.

### 4.1 Existing statistical archetypes

From [balance.ts](https://github.com/vuductho96/ZoomBurst/blob/c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb/src/config/balance.ts):

| Type | HP | Speed | Gold | XP | Size | Blast scale | Unlock time | Weight |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| normal | 1 | 35 | 1 | 1 | 1 | 1 | 0 | 65 |
| runner | 1 | 85 | 2 | 2 | 0.8 | 1 | 20 | 20 |
| tank | 5 | 18 | 5 | 4 | 1.6 | 1 | 48 | 12 |
| exploder | 2 | 28 | 3 | 3 | 1.2 | 3 | 70 | 16 |

These are existing declarations, not new species assignments, Elite multipliers or approved difficulty curves. The old boss uses its own configuration (Cathedral Overlord, HP 72). Preserve its compatibility until the boss migration is scoped. Current spawn code maps skins onto these generic types; a skin is not a validated species or tier.

### 4.2 Current source seams

- `src/core/Game.ts`: live zombie map, spawn, movement, damage, deletion, XP/Gold counters, chain and death effects. The inspected death path increments `eliteKills` for `z.type !== 'normal' && z.skin !== 'boss'`. That is an old classification heuristic, not the desired taxonomy.
- `src/spawn/SpawnDirector.ts`: existing formation/portal profile, composition, candidate search, pooling, reservations and activation. The director's current weighted non-normal mix is not necessarily a true Elite mix.
- `src/spawn/ArenaMap.ts`: map geometry and clearance, low obstacles for floating entities, viewport conversion.
- `src/core/CombatEvent.ts`: combat event roots, target deduplication and secondary budgets. `src/core/PassiveCombat.ts`: some non-normal conditional bonuses and special interactions. Audit those checks, not just the UI label, when migrating tier semantics.
- `src/progression/RunSession.ts` and `Profile.ts`: old ledger stores elite count and boss boolean; preserve old historical aggregates rather than retroactively labeling all prior kills with newly invented species IDs.
- `src/skills/SkillManager.ts`: existing global Freeze and separate boss freeze deadline; new status compatibility must integrate with this path.

Potentially affected areas include render sprite selection, debug tools, skill target filters, reward factors, population counts, passive Elite damage bonuses, tests and profile validation. Inventory actual call sites at the implementation revision. Do not claim all assets, behaviors or future campaign content have already been integrated.

## 5. Proposed domain model E01 (not production schema)

Use typed data or extend the existing registry if feasible. The following is a conceptual ownership contract, not a requirement to create new files with these exact names.

```ts
type EnemyTier = 'normal' | 'elite' | 'boss';
type EnemyId = string; // immutable persistent identity
type EnemyDefinition = {
  id: EnemyId;
  labelKey: string;
  tier: EnemyTier;
  base: { hp: number; moveSpeed: number; hitRadius: number; gold: number; xp: number };
  archetype?: string; // optional legacy compatibility, not tier
  locomotion: 'ground' | 'air' | 'burrow';
  behaviorIds: readonly string[];
  statusPolicyId: string;
  spawnProfileId: string;
  assetSetId: string;
  flags: readonly string[];
};
type EnemyInstance = {
  runId: string; instanceId: number; definitionId: EnemyId;
  spawnOriginId: string; encounterId?: string; parentInstanceId?: number;
  hp: number; maxHp: number; x: number; y: number;
  stateId: string; alive: boolean; stateEnteredAt: number;
};
```

Use stable IDs independent of localized names, art file names and mutable spawn weights. Pack membership is owned by the pack registry and refers to IDs; avoid duplicating the same membership list in several files without validation. Boss metadata may extend a shared enemy definition, but encounter ownership stays with the Boss module. Do not duplicate HP between a boss enemy definition and a separate unsynchronized boss config. If the current engine uses boss-specific configuration, wrap/bridge it until migration is approved.

### 5.1 Validation before enabling a definition

A definition must have a unique ID, recognized tier, positive finite HP and hit radius, valid movement bounds and finite non-negative rewards. Behavior IDs, status policy, spawn profile and asset set must resolve. Validate all required state clips or a deliberately approved procedural fallback. Confirm that the pack and map have a valid footprint for the species. Child and summon references must resolve to eligible definitions and have bounded depth or a finite terminating reproduction policy. Missing data is a content error, not authority to invent a replacement monster.

For a development-only placeholder, explicitly label it and exclude it from release, discovery and legitimate progression if it would distort content. Do not silently use a different real species as a fallback. Existing approved fallback behavior is preserved until an authorized change.

## 6. Effective stats and progression

Resolve base stats from the canonical definition, then apply the explicitly selected difficulty, mode and elapsed-time policy once. Capture or recompute those factors according to the documented spawn/update rules; avoid deriving the same multiplier in both `SpawnDirector` and `Game.spawn`. Existing optional player-selected horde progression is a separate migration question, not proof that adaptive enemy scaling is approved.

Proposed calculation interface: `resolveEnemyStats(definition, encounterContext) → effectiveStats`. The context should contain stable mode/map/difficulty/time band and authorized encounter modifiers, not a player's permanent damage or current card ranks. The chosen policy must record whether an already spawned enemy retains its initial HP or changes across a wave boundary. Candidate default for tests is snapshot at activation; this is not yet a balance decision. A visual size modifier is independent of hit radius unless an explicit mechanical change requires both.

Hard ordinary enemies should take approximately two to three valid base-strength swipes under an agreed test protocol. The Combat module distinguishes passes from pulses; do not multiply all HP by three without testing actual hit sampling. Elite and Boss tuning is separate. When a player improves damage, radius or chain power, equivalent seeded encounters should be easier; stronger builds killing old enemies rapidly is a success signal.

## 7. Instance lifecycle and identity

Proposed conceptual states: requested → reserved → arriving → active → dying/removed. Behavior states (walking, frozen, casting, etc.) are nested within authorized live-state processing, not replacement for lifecycle. Reservation does not create a killable enemy or grant discovery unless the collection policy explicitly defines an encounter event there. Activation happens exactly once when the director validates the footprint and commits a live instance. An arrival effect may precede activation but cannot decide reward or HP by itself.

An accepted lethal event transitions the instance out of live processing exactly once. Mark non-alive/remove it from active collision before notifying downstream consumers; use the existing `Game.damage` authority. Capture a death payload with species, tier, source, run/instance identity, location and valid parent/encounter ownership. Queue any eligible death-triggered effects and children through shared systems, not a render callback. Death animation may remain on screen as a cosmetic object without counting as a living enemy. Despawn, cancellation, debug clearing or a failed portal must not impersonate a legitimate death.

A proposed event contract is `EnemyActivated`, `EnemyHit`, `EnemyDeathAccepted`, `EnemyRemoved` with run ID and instance ID. Reuse existing event infrastructure rather than add duplicate event buses. IDs must not be reused within a run while any delayed event can still reference them. Pooled object reset clears HP, status, ownership, timers, target lists, previous state and visual flags. Run changes invalidate old asynchronous references. The accepted death path is the only authority for kill and reward credit.

## 8. Collision, status and animation

Use world-space hit geometry, not the visible bounding rectangle of a sprite. A floating enemy can visually overlap scenery while still requiring an approved collision projection and valid air placement. A burrow or phase state can alter hitability only through an explicit source-specific policy; do not conflate hidden art with immunity. Swipe, direct skills, explosions, damage-over-time and existing statuses must consult consistent rules. Distinguish target filtering from damage resistance and movement suppression.

Maintain separate animation mapping for idle, walk/run/fly, special, hit/death as required. Simple ordinary enemies do not require every possible animation. If an approved clip is missing, document the gap and resolve the asset or state design instead of silently freezing or adding an unwanted attack. Preserve clean alpha, pivots, orientation and scale across clips. Rendering interpolates and follows state; it does not advance gameplay timers or issue kills.

## 9. Infection, rewards and downstream statistics

Infection counts living pressure through the shared formula and approved eligibility rules. Do not add a second infection counter inside an enemy or pack. Whether hidden/flying/summoned entities use special weights is OPEN. The baseline counts live instances; any change must be traced to INFECTION and tested. Boss-specific pressure belongs to the encounter contract.

Base Gold and XP come from the enemy definition and the Economy modifier path. Do not give automatic double reward for being both runner and Elite. Count Normal, Elite and Boss via explicit tier, with separate behavior tags for analytics. If the same enemy appears in two modes, its canonical discovery ID remains the same; record scope can still distinguish mode/map/difficulty. For legacy profiles keep historical totals labeled as legacy if species-level reconstruction is unavailable. Do not infer past bestiary kills from generic lifetime kills.

## 10. Migration and implementation sequence

1. Audit live code at task revision; enumerate `type`, `skin`, boss flags and all non-normal checks, reward and save consumers.
2. Build a compatibility mapping for existing archetype/skin pairs. Mark unconfirmed identities as unresolved. Confirm approved asset and pack assignment before enabling new species.
3. Introduce or extend canonical definitions with explicit tier, preserving old base behavior and save compatibility in the first scoped change.
4. Move tier-dependent rewards, passive conditions, spawn composition and stats together under tests. Do not change existing difficulty unlocks by accident.
5. Integrate behavior modules, then eligible pack membership and Elite tuning one species at a time.
6. Record actual test evidence; update baseline only after verifying runtime. Existing player progression, art and history are not disposable test data.

## 11. Acceptance test matrix (NOT EXECUTED)

| ID | Scenario | Expected | Requirement |
|---|---|---|---|
| ENS-T01 | Duplicate species ID | Validation rejects ambiguity | R01 |
| ENS-T02 | Same species in two modes | Same base stats/status/behavior/reward | R01 |
| ENS-T03 | Normal runner | Does not increment Elite counter | R02 |
| ENS-T04 | Normal durable tank | Durability alone does not imply Elite | R02 |
| ENS-T05 | Elite using normal archetype | Explicit tier counted as Elite | R02 |
| ENS-T06 | Boss kill | Boss attribution, not ordinary Elite | R02 |
| ENS-T07 | Unknown behavior/asset | Clear validation error; no silent release fallback | R09 |
| ENS-T08 | Negative HP/reward or NaN | Invalid definition rejected | R01 |
| ENS-T09 | Unreachable spawn footprint | Director rejects request | R04 |
| ENS-T10 | Locked pack request | No active enemy created | R04 |
| ENS-T11 | Two activations for one reservation | Only one live instance | R08 |
| ENS-T12 | Arrival animation only | No kill, XP or Gold | R07 |
| ENS-T13 | Several attacks lethal same step | One death, one reward | R07 |
| ENS-T14 | Cancel portal or remove debug entity | No legitimate death credit | R07 |
| ENS-T15 | Cosmetic corpse remains | Not live, no collision or pressure | R05 |
| ENS-T16 | Active state invisible due to culling | Gameplay eligibility unchanged | R05 |
| ENS-T17 | Freeze plus movement | Existing status semantics respected | R05 |
| ENS-T18 | Hidden target hit by several skill types | Each follows explicit status policy | R05 |
| ENS-T19 | Same seeded encounter, stronger permanent profile | No hidden HP increase | R06 |
| ENS-T20 | Hard base swipe test | Compare measured passes, not pulse count | R06 |
| ENS-T21 | Spawn after elapsed-time band change | Exactly one configured modifier applied | R06 |
| ENS-T22 | Reuse pooled enemy | No inherited status or ownership | R08 |
| ENS-T23 | Delayed event from previous run | Cannot mutate new run | R08 |
| ENS-T24 | Parent and child killed | Distinct identities and legitimate credits | R07 |
| ENS-T25 | Renamed localized label | Collection identity remains stable | R10 |
| ENS-T26 | Import old profile | Existing Gold, upgrades, history preserved | R12 |
| ENS-T27 | Old aggregate Elite history | No invented species history | R12 |
| ENS-T28 | Passive Elite damage check | Uses approved tier semantics | R02 |
| ENS-T29 | Reduce VFX quality | Same collision, HP, kills and rewards | R11 |
| ENS-T30 | Repeated retry and long run | No unbounded per-enemy stale references | R11 |

## 12. Open decisions and release gate

OI-022 owns final roster, behavior and targetability; OI-008 owns pack membership; OI-023 owns Elite tuning; OI-015 owns difficulty values; OI-027 owns actual asset mappings. Registry E01 is a proposed implementation contract. No production node, spawn weight, HP multiplier, resistance or asset path is approved by this document. Do not mark a species implemented because art exists. Release only after source mapping, valid assets, placement tests, death/reward integrity and runtime review. Follow [AGENTS](../AGENTS.md) and [QA_STANDARD](../engineering/QA_STANDARD.md).
