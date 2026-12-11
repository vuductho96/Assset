# AGENTS.md — ZOOMBURST Development Harness

Version: 0.2.0 | Updated: 2026-12-11

Scope: instructions for coding agents working on ZOOMBURST. This is an operating contract, not a feature backlog or a replacement for subsystem specifications.

## 1. Repository and authority

- Runtime repository: `vuductho96/ZoomBurst`.
- Design/asset repository: `vuductho96/Assset`, design vault folder `ZOOMBURST_DESIGN/`.
- Resolve the actual local checkout, current branch, existing instructions, source paths and asset paths before making changes. Do not assume the two repositories share a filesystem or that a remote asset URL is a local file.
- This document governs the design vault when stored there. For automatic discovery during runtime development, merge these instructions into the runtime repository's applicable `AGENTS.md` rather than replacing existing project instructions. Configure or provide the actual accessible design-vault path and revision. A file stored only in the separate asset repository is not automatically read by the runtime coding agent.
- Respect the explicit task scope, existing applicable agent instructions, approved design decisions and current implementation evidence. If they conflict, identify the conflict and avoid silently choosing a new product behavior.
- `GAME_DESIGN.md` defines game identity. Detailed subsystem documents own their respective mechanics. Runtime configuration owns actual numerical values. No MD, mockup, or code declaration alone proves that a feature works.

## 2. Mandatory context-loading protocol

At the start of a development task:

1. Read this file and the current task request. Read `GAME_DESIGN.md` for cross-system invariants.
2. Read `INDEX.md` when available. Use its task-to-document mapping to locate the owning specification and direct dependencies. Do not load the whole vault by default.
3. Read the relevant approved decisions and open items if they affect the task. Load additional modules only when a concrete dependency or regression risk requires them.
4. Inspect the actual runtime code, tests, configurations, save compatibility and approved asset references affected by the requested change.
5. State the relevant requirement IDs, current behavior, intended change and validation method in a compact task plan before a substantial modification.

The vault is delivered incrementally. The GDD's planned document map is not proof that files exist. If an indexed document is missing, report the missing dependency, use the established root design and inspected source where sufficient, and do not fabricate a specification. Continue with non-blocked work; preserve working behavior where a decision is missing.

### Routing guide (module families; consult actual INDEX when available)

| Task | First read | Add only if relevant |
|---|---|---|
| Swipe, hit detection, chains | gameplay/ combat | Infection, skills/status, feedback, balance |
| Campaign or Endless | modes/ applicable mode | Enemy packs, boss system, spawn, unlocks |
| Gold or permanent tree | progression/ economy and permanent tree | Save, balance, UI |
| Cards, hints or milestones | progression/ owning card module | Card UI, skills, synergy, statistics |
| Enemy or Elite | enemies/ definition and behavior | Pack, spawn, asset standards, difficulty |
| Boss | bosses/ shared system and individual boss | Status, mode, assets, HUD, lifecycle |
| UI or menu | ui/ owning screen and design system | Actual data owner and existing components |
| VFX or feedback | gamefeel/ owning module | Asset standards, combat, performance |
| Missions, bestiary, records | owning progression/collection/records module | Shared stat tracking and save |
| Persistence | data/ save and statistics | All changed persistent data owners |
| Optimization | engineering/ performance | Affected gameplay and effect contracts |

A narrow bug fix needs only enough context to prove the fix and protect dependencies. Cross-system refactors require an explicit scope and broader dependency review.

## 3. Design status and evidence

| Status | Interpretation | Agent action |
|---|---|---|
| ESTABLISHED | Owner-approved design direction or rule | Implement within requested scope; do not invent unresolved details. |
| PROPOSED | Candidate approach or illustration | Do not treat as a binding requirement or default. |
| OPEN | Decision, exact rule or tuning pending | Preserve existing behavior if possible; isolate experiments and report uncertainty. |
| DEFERRED | Explicitly postponed | Do not implement or expand scope. |
| IMPLEMENTED | Specific source evidence exists | Cite revision/path and identify what is actually wired. |
| VERIFIED | Specific test evidence exists | Report environment, scenario, expected and actual results. |

Design approval and implementation status are separate axes. A feature may be ESTABLISHED but not implemented; source may be implemented but not verified. Never infer status from a filename, a generated screenshot, a UI label or a successful build.

Numbers in mockups and design examples are not defaults. Do not hardcode illustrative HP, spawn percentages, milestone ranks, rewards, timers or FPS capacity. Reuse audited runtime values unless the task explicitly requests tuning. Make experimental parameters configurable and label them.

When a user correction changes an approved decision, record the changed rule, reason and impacted modules. Reuse confirmed corrections, but do not elevate an unconfirmed inference to a permanent rule.

## 4. Core game invariants

Preserve these across all changes; consult the GDD for full context.

- Direct swipe combat; no controllable hero, joystick or conventional player HP. Infection reaching 100% is the primary defeat rule.
- Campaign and Endless share enemy/boss/status/reward definitions. Campaign unlocks new content; Endless selects eligible unlocked Campaign bosses randomly and continues after their deaths.
- Gold funds permanent skill tree progression; XP and Level drive temporary run upgrades. Permanent power must be perceptible on replay. Do not automatically scale enemy HP to negate the player's earned upgrades under equivalent encounter conditions.
- Only Common, Rare and Epic card tiers in the target design. Functional labels, meaningful upgrades, optional contextual hints and milestones; preserve stable internal IDs.
- Normal enemies create readable hordes; Elites are rarer, identifiable, tougher, smarter and better rewarding. Boss mechanics follow their individual specs.
- Satisfaction first: responsive input, escalating destruction and visible power growth. Cosmetic detail cannot change authoritative combat, rewards or difficulty.
- Mature Gothic presentation; reuse approved assets and UI components. Do not invent an asset path, redesign an approved visual or treat an illustration as final art.
- Ultimate implementation and SFX sourcing are deferred. Preserve existing ordinary voice casting and audio behavior. No new online leaderboard backend, cloud save, monetization or unapproved currencies.

## 5. Execution protocol

### A. Analyze and inspect

Identify the actual objective, acceptance conditions, affected systems and the smallest coherent change. Inspect branch status, existing implementation, configuration ownership, references and current tests. Identify incomplete work or local edits and preserve them. Establish a reproducible baseline for bugs or performance issues where possible.

### B. Plan and implement

- Prefer targeted edits over speculative architecture rewrites. Reuse existing abstractions if they satisfy the requirements.
- Maintain a single authoritative source for enemy, boss, card, skill, asset and progression definitions. Share definitions across modes; use explicit configuration for mode-specific modifiers.
- Separate gameplay simulation, presentation and persistence. UI consumes actual state, events or finalized snapshots; it must not invent stats, duplicate counters or award rewards independently.
- Keep stable content IDs separate from display names. Do not rename/delete existing IDs without compatibility analysis and a migration plan.
- Use bounded queues, effects and spawning. Prevent duplicate death, reward, unlock and reaction processing. Cosmetic quality changes must not delete valid simulation events.
- Keep timing units, coordinate spaces, collision geometry and pause behavior consistent. Verify cleanup of timers, effects, listeners and input locks on end, retry and navigation.
- Respect existing dependencies and coding conventions. Introduce a new library or major framework only when necessary and justified within task scope.

### C. Protect approved assets and data

Resolve exact approved reference paths and intended animation state mapping before integration. Verify file existence, dimensions, alpha, frame timing and pivot where relevant. Do not silently replace assets or generate new artwork. Report missing assets and use a clearly marked temporary fallback only if authorized or already supported by the project.

Preserve Gold, permanent ranks, unlocks and player profile data. Version schema changes, validate old/new data and test migration on copies/fixtures. Never silently reset a valid save or write defaults over an unreadable save. Purchases, payouts and unlocks must be idempotent or transactionally safe. Do not use real player data destructively for tests.

### D. Validate, correct, report

Discover and run the repository's real build/lint/typecheck/test commands; do not guess scripts. Use targeted unit tests for pure rules and browser interaction for visual/input/runtime behavior when available. Fix defects introduced by the change and rerun relevant checks. Document pre-existing failures separately. If a tool, asset, device or test environment is unavailable, report that limitation and do not claim verification.

## 6. Acceptance and independent QA

Select checks that apply to the task; a small label change does not require a complete release test suite. Any change crossing a subsystem boundary needs its integration checks.

| Area | Required evidence when affected |
|---|---|
| Combat | Actual input, correct hit/damage/death, no duplicate kill/reward, pause and retry behavior. |
| Progression | Valid/invalid purchase or selection, persistence/reset boundaries, stable IDs, caps and unlock eligibility. |
| Modes and spawn | Correct map/pack eligibility, random unlocked Endless boss, valid positions, correct terminal outcome. |
| Enemy/boss state | Correct transitions, counterplay, actual animation mapping, bounded spawn/cast and cleanup. |
| UI | Real data binding, navigation, selection/disabled states, no blocked arena input or overflow at tested viewports. |
| Effects | Visible effect matches real mechanic; readability, reduced-effect behavior and cleanup. |
| Saves/stats | Reload, old-schema fixtures, idempotent commit, consistent run/profile totals. |
| Performance | Repeatable measured before/after scenario, environment, population/effect load, frame time and memory; no unmeasured FPS claims. |

For visual changes inspect the actual rendered screen when possible, not just CSS or a screenshot of a design reference. For performance, compare equivalent conditions and disclose hardware/browser and measurement method. For input, test the supported pointer/touch paths available in the environment.

Independent QA should review the actual diff, relevant specification and reproducible test evidence without accepting the implementation agent's conclusion as proof. Record requirement ID, reproduction steps, expected/actual, severity and pass/fail/blocked. Correct regressions before marking complete. Compilation alone does not verify gameplay.

## 7. Git and change discipline

- Check the current branch, remote and working-tree status. Do not erase unrelated changes, run destructive reset/clean, force-push or rewrite history without explicit authorization.
- Keep changes scoped and reviewable. Avoid unrelated formatting churn, generated binary artifacts or duplicated assets.
- Commit/push only when the task requests or authorizes it. Distinguish local edits, local commit, remote push and verified remote contents. Report actual commit SHA/branch only after verifying them.
- If the design vault is copied into the runtime repo, maintain its relative paths and reconcile existing root instructions. Pin the external vault revision if referencing it separately.
- Never expose credentials, tokens, private configuration or player save data in logs/docs. Preserve existing ignore rules.

## 8. Documentation and handoff

Maintain the owning specification when an approved requirement changes. Keep INDEX links and the final manifest accurate as modules are added. Do not duplicate formulas across documents. Keep unresolved questions in the open-items register once available. Historical source observations must be dated/revisioned and refreshed before relying on them.

Use the following compact completion report (omit sections that truly do not apply):

```text
Task / objective:
Requirement IDs and design files read:
Runtime revision and observed baseline:
Changed files and implemented behavior:
Preserved behavior / compatibility:
Tests run (command or scenario → actual result):
Independent QA evidence or pending verification:
Open decisions, blockers and untested paths:
Git status / commit SHA / remote verification (if requested):
```

## 9. Definition of done

- [ ] Requested requirements are satisfied or explicitly marked blocked; unrelated features were not expanded.
- [ ] Approved game identity, visuals and stable data are preserved.
- [ ] Relevant source, integration and regression checks were executed where possible, with actual outcomes recorded.
- [ ] Defects introduced by the change were fixed or disclosed, with unresolved risks visible.
- [ ] Implementation and verification claims are supported by evidence; no fake success, invented paths or unmeasured performance claims.
- [ ] Relevant design documentation and index were updated if the task changed them.

**Operating principle:** understand the objective → retrieve targeted knowledge → inspect reality → implement narrowly → verify → correct → record confirmed lessons.
