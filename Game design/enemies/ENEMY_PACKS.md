# ZOOMBURST — Map-Themed Enemy Packs & Content Eligibility

| Metadata | Value |
|---|---|
| Document ID | ENP-001 |
| Version | 0.2.0 |
| Date | 2026-12-11 |
| Authority | [DECISIONS](../core/DECISIONS.md): DD-005–008, DD-013–016, DD-026 |
| Open items | [OPEN_ITEMS](../core/OPEN_ITEMS.md): OI-007–010, OI-022–025, OI-027 |
| Status | ESTABLISHED themed packs and Campaign unlock direction; PROPOSED pack registry; OPEN memberships, weights and mixing |
| Verification | Document/source-baseline comparison only; no runtime or asset validation |

## 1. Design objective

Campaign Acts introduce a different visual and mechanical ecosystem. Enemies belonging to a map are organized into a pack so the same content can appear in Endless after the corresponding Campaign Act has been cleared. Content expansion should require defining new species, their map eligibility and assets, not copying the entire simulation. The pack controls what may spawn, not an alternate HP, damage, status or reward table for the same species.

Preserve map identity. The owner has approved themed packs and random eligible Campaign bosses in Endless, but has not selected a cross-pack mixing schedule. Do not make all unlocked species appear everywhere, impose an order of invasions, or assign a percentage by minute without approval. The pack being unlocked and the pack being eligible on a particular map are separate facts. Boss eligibility is also distinct from the ordinary enemy pool; see the Endless and Boss modules.

## 2. Requirements

| ID | Requirement | State |
|---|---|---|
| ENP-R01 | Group content by stable map/Act-themed pack IDs | ESTABLISHED |
| ENP-R02 | Campaign clear unlocks associated pack/boss/card eligibility for Endless once | ESTABLISHED |
| ENP-R03 | Share canonical species definitions, status rules and base rewards across modes | ESTABLISHED |
| ENP-R04 | Filter by unlock, mode, map and request type before sampling | ESTABLISHED integrity; exact map policy OPEN |
| ENP-R05 | Do not silently mix packs or create unapproved Acts or species | ESTABLISHED |
| ENP-R06 | Distinguish direct wave members from child/summon-only content | PROPOSED contract |
| ENP-R07 | Use explicit tier, normalized configured weights and director placement | PROPOSED contract; weights OPEN |
| ENP-R08 | Separate boss selection from ordinary enemy composition | ESTABLISHED |
| ENP-R09 | Keep first-clear grants, legacy compatibility and persistent IDs safe | ESTABLISHED integrity |
| ENP-R10 | Bestiary, selection UI and collection consume the same definitions | ESTABLISHED direction |
| ENP-R11 | Validate dependencies, assets and reachable spawn geometry before release | ESTABLISHED workflow |
| ENP-R12 | Permit new content through data extensions with reproducible tests | PROPOSED architecture |

## 3. Ownership and dependencies

| Module | Responsibility |
|---|---|
| [CAMPAIGN](../modes/CAMPAIGN.md) | Act completion, final encounter, first-clear transaction |
| [ENDLESS](../modes/ENDLESS.md) | Eligible content pool and random boss policy |
| [CARD_UNLOCK](../progression/CARD_UNLOCK.md) | Card eligibility from clear, Toxic Gas alias |
| [ENEMY_SYSTEM](ENEMY_SYSTEM.md) | Shared definition, ID, tier and lifecycle |
| [ENEMY_BEHAVIORS](ENEMY_BEHAVIORS.md) | Child/summon intentions, movement states |
| [ELITE_SYSTEM](ELITE_SYSTEM.md) | Elite scarcity, identity and abilities |
| [WAVE_DIRECTOR](../modes/WAVE_DIRECTOR.md) | Composition execution, reservations, placement and capacity |
| [BOSS_SYSTEM](../bosses/BOSS_SYSTEM.md) | Eligible boss pool and encounter identity |
| [DIFFICULTY](../balance/DIFFICULTY.md) | Numerical modifiers, not duplicated base definitions |
| [SAVE_SYSTEM](../data/SAVE_SYSTEM.md) | Unlock persistence, migration and idempotence |
| [BESTIARY](../collection/BESTIARY.md) | Discovery presentation and shared species records |
| [ART_AND_ASSET_STANDARD](../assets/ART_AND_ASSET_STANDARD.md) | Actual approved asset IDs and state metadata |

## 4. Current source inventory (observed, not target roster)

See [IMPLEMENTATION_BASELINE](../core/IMPLEMENTATION_BASELINE.md), pinned revision `c5f2e0fb41ce0ad0435a85f90c560bab2537a0eb`. `ArenaMap.ts` declares Cathedral, Ruined Arena and Crimson Bridge. These names and geometry do not establish Campaign Act membership or an approved swamp map. Do not infer an Act from a backdrop name.

`SpawnDirector.ts` currently uses these skin profiles:

| Skin key | Generic statistical type | Group min–max | Formation | Floating flag | Boss-zone flag |
|---|---|---:|---|---|---|---|
| normal | normal | 4–8 | radial | no | no |
| imp | normal | 3–5 | arc | no | no |
| runner | runner | 3–6 | sequential | no | no |
| tank | tank | 1–2 | cluster | no | no |
| exploder | exploder | 2–4 | arc | no | no |
| saint | normal | 1–2 | cluster | yes | no |
| queen | normal | 1–1 | single | yes | yes |
| boss | tank | 1–1 | single | no | yes |

The boss-zone flag affects placement; it does not make queen the final boss. Generic normal shares currently normal .53, imp .29, saint .14, queen .04 before type mix. The composition algorithm derives non-normal share from unlocked generic type weights and difficulty Elite modifier, and samples batch weights inversely to average group size. These are old source observations, not approved pack or Elite probabilities. The `boss` skin follows the separate old final-window path. Existing spawn code already validates ground, reservations and formations; reuse it with an eligible pack pool instead of replacing placement wholesale.

## 5. Content plan and evidence levels

The following inventory records discussed concepts, not verified files or a release roster. Pack IDs and labels below are provisional technical examples. Do not enable a species based on this table alone.

| Content | Concept role | Membership / evidence |
|---|---|---|
| Act I / Undead Pack | Undead-themed map ecosystem | Act/boss direction established; exact map/roster OPEN |
| Common Zombie | Ordinary walker, horde volume | Prior approved art concept; candidate Undead member, asset binding unverified |
| Coffin Imp | Ordinary small mover | Prior approved art concept; candidate Undead member |
| Adult Skeleton | Splitter, produces small skeletons after accepted death | Prior behavior concept; exact child count and pack binding OPEN |
| Skeleton Child | Fast/chaotic small mover | Prior child concept; direct-wave eligibility OPEN |
| Crimson Bat | Flying ordinary candidate | Prior concept; tier, map and asset binding OPEN |
| Stone Gargoyle / Evil Cloud | Distinct movement candidates | Prior concepts; no finalized tier or membership |
| The Stained Saint | Distinct hovering healing Elite concept | Prior art/ability concept; candidate Undead affiliation, not a verified skin mapping |
| The Infestation King | Act I final boss | Prior established identity; actual file/runtime integration OPEN |
| Act II / Swamp Pack | Swamp-themed ecosystem | Act/boss direction established; exact map/roster OPEN |
| The Abyssal Burrower | Act II final boss | Prior established identity; acid-spawn roster OPEN |
| Toxic Gas | Act II card reward | Established card unlock; reuse existing `toxic` ID; not a species |
| Act III+ | Not designed | Do not create as filler |

Keep proposed roster entries unassigned until owner approval and asset validation. For example the current `saint` skin is not proven to be The Stained Saint Elite; its old statistical type is `normal`. A filename or a visual resemblance is insufficient evidence to merge species. Likewise do not equate the legacy `boss` with The Infestation King just because both belong to an undead setting.

### 5.1 Minimum roster evidence for release

For each species collect: stable ID, approved display name, tier, behavior specification, pack assignment, actual asset set path and clip metadata, spawn profile and targetability rules. Record source revision and evidence. For every map record its stable ID, approved art, world transform, walkable/forbidden/boss regions, accessible formation sizes and pack mapping. A boss requires its own encounter specification. Record whether a child is direct-wave eligible or reachable only through an approved parent. No invented asset paths or placeholder portraits may be marked approved.

## 6. Proposed pack registry P01

```ts
type PackMember = {
  enemyId: string;
  channels: readonly ('wave' | 'split' | 'summon')[];
  weight?: number; // weight within approved composition policy, not percent
  availabilityRuleId?: string;
};
type EnemyPackDefinition = {
  id: string;
  labelKey: string;
  campaignActId: string;
  members: readonly PackMember[];
  mapPolicyId: string;
  bossIds: readonly string[];
};
```

This is a candidate contract. Do not duplicate enemy base stats in the membership object. Membership references the canonical registry. Map policy defines eligibility; Act progression defines entitlement. A boss ID may be linked for content/unlock navigation, but normal wave sampling never draws it. Choose stable IDs independent of display labels. If one species belongs to multiple approved packs, keep one definition and validate each reference. Persist unlocks using existing or migrated stable IDs; derive eligibility consistently instead of having UI and director infer independently.

### 6.1 Validation

Reject duplicate pack/member IDs within a pack, missing Act/species/map-policy references, unknown channels, invalid non-finite weights and impossible required footprints. If a species is summon-only it need not have a direct wave weight. If direct pool is empty, identify content configuration failure or intentional no-spawn phase. Never fall back to a locked pack simply because no eligible member exists. Ensure reachable child and summon references are authorized and bounded. Expose validation at build/QA time, not only when a rare enemy is selected mid-run.

## 7. Eligibility and composition flow

Candidate sequence:

1. Resolve current run's stable mode/map/Act/difficulty and legitimate unlock snapshot.
2. Determine authorized pack(s) using the approved map policy. Campaign can introduce its own content before the player earns Endless access.
3. Resolve requested spawn channel (ordinary wave, split, summon or independent boss encounter). Filter out unavailable definitions, incompatible map geometry and inappropriate tiers/channels.
4. Apply configured time/difficulty composition policy to the remaining eligible candidates. Use existing seeded RNG and weighted selection; weights are relative.
5. Route selected species and formation to SpawnDirector reservation/activation. Revalidate at commit if the lifecycle or relevant geometry changed.
6. Emit actual activation and discovery/statistics events only once, using the canonical enemy ID.

Do not treat an eligible but currently crowded location as a permanent species eligibility failure. Placement failure and unsupported content have different remedies. Director may use an approved smaller formation or bounded retry without changing species to unauthorized content. If no boss is eligible, use the unresolved Endless fallback policy; do not invent a forced Act I boss.

### 7.1 Weight semantics

Define whether a weight is per individual or per formation. A group of eight ordinary enemies and a group of one Elite have very different effects on actual population. If desired individual shares are `p_i` and fixed average batch sizes `b_i`, formation-sampling weights proportional to `p_i / b_i` can approximate those shares; capacity, map validation and partial admissions can change observed ratios. This is an implementation option already reflected in legacy batch weighting, not a requirement to use fixed averages. Measure actual accepted live count by tier/species, not only requests. Preserve the intended minority Elite population even when group sizes differ.

### 7.2 Cross-pack policy options (OPEN)

| Option | Meaning | Main validation question |
|---|---|---|
| Map-native only | A map selects its authorized native pack | Does replay provide enough variety? |
| Explicit authored mixed maps | Selected maps list several permitted packs | Does composition retain map identity? |
| Time-based invasion | Approved pack additions appear during escalation | Does the new pressure feel coherent and fair? |

These are options, not a selected policy. For implementation that does not change content eligibility, retain existing behavior. For new Campaign/Endless functionality, confirm OI-008 before enabling cross-pack mixing. Random boss selection is not automatically constrained to ordinary pack membership; any boss/map compatibility filtering must follow approved encounter policy and not impose Act order.

## 8. Unlock, migration and UI integration

A legitimate first clear records Act completion and associated content unlocks through a single durable progression transaction. Repeated clears cannot grant the same reward again. Boss defeat in Endless does not emulate Campaign clear. Opening the selection menu or seeing an asset does not unlock content. Campaign card eligibility remains distinct from owning a run-local rank. Toxic Gas reuses the existing `toxic` card identity after the approved migration; do not couple its proc implementation to pack selection.

An existing player may have access to legacy arena skins without Campaign unlock records. Preserve valid progress, inventory and existing access until a migration policy has been reviewed. Do not fabricate Act clears to reconcile saves. A compatibility grant, legacy map route or other migration may be chosen separately; no default is approved here. Keep unknown legacy IDs safe under schema validation. Never delete earned Gold, permanent nodes or recorded results to force the new content model.

Bestiary may display unknown silhouettes, discovered species and pack grouping under its own rules. The runtime registry remains the source for identity and approved animations. The collection must not guess species from generic type kills. Selection UI must not show a locked pack as playable; show a truthful requirement. Unlock presentation occurs after successful persistence, not before a failed transaction. Assets may be loaded per selected map and eligible encounters, with missing-file handling and no runtime discovery of arbitrary directories.

## 9. Testing and expansion workflow

For a new content pack, first approve its design and real assets. Register species and behavior once. Validate maps and placement. Configure tier composition and spawn channels. Add the Act reward link, verify Campaign availability before first clear, and verify Endless ineligible/eligible states before/after clear. Compare base behavior/rewards across modes. Run long-session, boss, child and partial-capacity cases. Update index/registry manifest and collection routing only after actual evidence. New pack balance is not assumed correct because registry validation passes.

## 10. Acceptance test matrix (NOT EXECUTED)

| ID | Scenario | Expected | Requirement |
|---|---|---|---|
| ENP-T01 | Duplicate pack or member ID | Invalid configuration rejected | R01 |
| ENP-T02 | Unknown species reference | Diagnostic; no silent replacement | R11 |
| ENP-T03 | Same species in Campaign and Endless | Same canonical base definition | R03 |
| ENP-T04 | Campaign Act before first clear | Own approved content can appear | R02 |
| ENP-T05 | Endless before corresponding clear | Locked content excluded | R04 |
| ENP-T06 | Legitimate first clear | Unlock persisted once | R02 |
| ENP-T07 | Replay completed Act | No duplicate unlock | R09 |
| ENP-T08 | Endless boss death | Does not grant Campaign clear | R08 |
| ENP-T09 | Open menu, view card or asset | No automatic grant | R09 |
| ENP-T10 | Reload after clear | Eligibility matches stored state | R09 |
| ENP-T11 | Failed save | No misleading confirmed unlock | R09 |
| ENP-T12 | Legacy profile without Act data | Preserve existing progress; migration explicit | R09 |
| ENP-T13 | Child-only species | Excluded from ordinary wave selection | R06 |
| ENP-T14 | Valid parent split | Child goes through same capacity/geometry | R06 |
| ENP-T15 | Locked summon reference | Rejected by policy | R04 |
| ENP-T16 | Invalid boss footprint | Encounter handles failure without unauthorized substitution | R08 |
| ENP-T17 | Empty ordinary pool | Explicit no-spawn state/error, no locked fallback | R04 |
| ENP-T18 | No eligible boss | Follow approved fallback; no forced Act order | R08 |
| ENP-T19 | Candidate pack mixing not approved | No automatic mixed schedule | R05 |
| ENP-T20 | Invalid formation near wall | Director rejects/retries correctly | R11 |
| ENP-T21 | Weighted batches different sizes | Measure accepted individual tier distribution | R07 |
| ENP-T22 | High difficulty | Explicit mix; minority Elite identity maintained | R07 |
| ENP-T23 | Species localized name changes | Persistent ID and records unchanged | R10 |
| ENP-T24 | Unseen species in bestiary | Follows discovery rules without fabricated stats | R10 |
| ENP-T25 | New valid pack definition | No duplicated combat engine | R12 |
| ENP-T26 | Missing animation reference | Content not marked release-ready | R11 |
| ENP-T27 | Map resize during reservation | Correct geometry revalidation | R11 |
| ENP-T28 | Retry after unlock change | New run gets correct eligible snapshot | R09 |
| ENP-T29 | Same seed and eligible set | Reproducible sampling in QA harness | R12 |
| ENP-T30 | Asset filename resembles approved species | No automatic identity binding | R11 |

## 11. Open decisions

OI-008 owns exact membership and mixing. OI-007 owns initial Act access and clear policy; OI-009 owns random boss rules; OI-010 owns director composition and caps; OI-022/023 own species/Elite rules; OI-024/025 own boss summons; OI-027 owns asset verification. P01 and sample roster mappings are proposals. No new Act, fixed spawn weight, map assignment or asset binding is authorized by this file alone. Follow [AGENTS](../AGENTS.md) and [QA_STANDARD](../engineering/QA_STANDARD.md).
