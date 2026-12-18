# agent-skills

Reusable, empirically refined agent skills built for Claude Code, Codex, and Antigravity — designed around **attention economy** (`writing-for-agents`), **progressive disclosure** (`skill-creator`), and real field usage across software engineering, knowledge systems, and research projects.

## Skills

| Skill | Version | Invocation | Purpose |
|---|---:|---|---|
| [`ambition`](skills/ambition/SKILL.md) | `v2.0` | User-invoked (`/ambition`) | Pre-plan & consultation lens grounded in Rieseberg's *Depth / Altitude / Range*, Amdahl/break-even calibration, real tool execution, and 30-second scannable summaries. |
| [`blind-council`](skills/blind-council/SKILL.md) | `v1.0` | Explicit trigger | Two-round blind multi-model design & dialectical cross-review protocol to eliminate anchoring bias and sycophancy. |
| [`lens`](skills/lens/SKILL.md) | `v1.0` | Model-invoked (explicit & natural language) | External repo/product/article mechanism teardown (`K1–K4` zoom, surgical trace slicing, distinguishing-input comparison) and cross-project subsystem transfer. |

## Shared Building Blocks

- [`shared/learning/`](shared/learning/) — Stdlib-only Python CLI (`ogren.py`) + tests (`test_ogren.py`) managing a deduplicated, tree-structured TOML concept inventory (`[dal.<id>]` / `[kavram.<id>]`) with file locking, atomic writes, Turkish `I/İ` normalization, and non-blocking similarity warnings.

## Version Archive

- [`archive/ambition/`](archive/ambition/README.md) preserves historical snapshots (`v1.0`, `v1.5`) alongside `v2.0` so design shifts and lessons remain auditable.

## Quick Sync / Install

Copy skills and shared tools to your local agent directories:

```bash
# Preview what will be synced
./scripts/sync.sh --dry-run

# Sync to Claude Code, Codex, and Antigravity
./scripts/sync.sh
```

Run tests for the shared learning script:

```bash
pytest -q shared/learning/test_ogren.py
```

## Design Principles

1. **Intentional invocation choice:** Heavy consultation lenses like `ambition` use `disable-model-invocation: true` (zero permanent context load); `lens` is intentionally model-invoked with a narrow object+intent trigger so any normal session can invoke it naturally without slash commands and other skills can reach it on demand.
2. **Evidence before prose:** Own repo/decisions first, real tool execution even during consultation, independent external verifier (neither the model nor the user is the judge).
3. **Merge before pruning:** Preserve idea lineage, synthesize complementary contributions, and avoid arbitrary count caps that cause premature cutting.
4. **Calibrated ambition:** Derive technical ceilings (Amdahl) and break-even points; reserve verification/rollback buffer before choosing what fits today's horizon; *"impossible under this boundary"* is a valid, high-scoring result.
5. **Two-layer output:** Complete evidence and `file:line` citations live in a visible consultation file; chat stays scannable in 30 seconds with the decision at the bottom.

## License

[MIT](LICENSE)
