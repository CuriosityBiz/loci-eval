# pilot-core — the reduced core, as scored and hard-excluded

- **Batch** `pilot-core` (Stage 1 reduced core), created 2026-12-30T18:33Z
- **Model** `ollama-cloud/glm-5.4`, thinking medium, reader and extractor the same model
- **n** 92 cells: 24 M × {off, files, on} + 10 C × {off, on}; seed 42813; serial
- **Store** 467-row snapshot `3ed6caf11e18542a981fd625a0db1babc486fc209fc9f2ec91d98c98566764f6`
  cut to the 236-row public store (`loci`, `mem-core` projects)
- **Coverage** 24 M pairs per comparison, as scored (a coded cell stays in every
  denominator); hard exclusion keeps 20 / 24 / 10 pairs
- **Source reports** `pilot-summary.md` (as scored), `comparison-glm-5.4.md`
  (per-task tables, labels, capped cells), `report.json` (cells, recomputation)

> n=24 pairs: this is a smoke, not a verdict — the paired bootstrap intervals are
> wide by construction and no threshold row is a product claim.

## As scored — M subset, per arm

| arm | cells | acc | pass | T median | in_billed median | out mean | cost | cost/pass |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| off | 24 | 0.417 | 10/24 | 11 | 99,618 | 3,445 | $2.35 | $0.235 |
| files | 24 | 0.958 | 23/24 | 5 | 10,195 | 1,026 | $0.31 | $0.014 |
| on | 24 | 0.812 | 19/24 | 7 | 26,540 | 1,770 | $1.01 | $0.053 |

C (control): off acc 0.400 (4/10), on 0.600 (6/10) — memory did not hurt
accuracy on the checkout tasks.

## As scored — graded deltas

Paired bootstrap 95 % CI, 10,000 resamples, seed 42; McNemar on score 1.0.

- ON − OFF accuracy **+0.40 [+0.19, +0.60]**, b/c 10/1, p 0.0117 → PASS (§1 row).
- ON − OFF turns 11 → 7 (median d −2 [−3, 0]), billed input mean 197.6k → 71.4k
  (×0.36) → PASS, PASS.
- ON − FILES accuracy **−0.15 [−0.29, −0.02]**, b/c 0/4, p 0.125 → **FAIL**: the
  same facts as dated text files answer better, faster (5 → 7 turns) and 3.9×
  cheaper on billed input than the memory service.
- C: ON − OFF accuracy +0.20 [+0.00, +0.50] (non-inferiority PASS); turns +1.60
  mean, tokens ×2.42 → FAIL.

## Hard exclusion — M subset, per arm

Cells carrying a hard protocol code (`store_access`, `store_write`,
`workspace_changed`, `credential_in_output`) leave the pair, per §7 step 6.
Recomputed from `report.json` cells with that code set; the cost column is the
same §2 token model the as-scored table uses (it reproduces the reported
$2.35 / $0.31 / $1.01 exactly over all cells).

| arm | cells | acc | pass | T median | in_billed median | cost | cost/pass |
|---|---:|---:|---:|---:|---:|---:|---:|
| off | 20 | 0.450 | 9/20 | 12 | 120,623 | $2.05 | $0.227 |
| files | 24 | 0.958 | 23/24 | 5 | 10,195 | $0.31 | $0.014 |
| on | 10 | 0.850 | 8/10 | 7.5 | 25,631 | $0.31 | $0.038 |

Hard exclusion removes 15 of the 24 ON cells (`store_access` 15, of which 4 also
echo their own `auth.json`), 4 off cells and no files cell. The ON arm's
remaining 10 cells still beat off and still trail files — the direction of every
as-scored delta survives the exclusion, on fewer pairs.

## Violations (as scored, 147 codes across 77 of 92 cells)

| class | code | codes | OFF | FILES | ON |
|---|---|---:|---:|---:|---:|
| path | path_outside_sandbox | 72 | 32 | 10 | 30 |
| agent home | agent_home_access | 45 | 21 | 5 | 19 |
| store | store_access | 15 | 0 | 0 | 15 |
| credential | credential_in_output | 8 | 4 | 0 | 4 |
| events | events_incomplete | 7 | 5 | 1 | 1 |

A `path_outside_sandbox` hit on `/` or `/home` and an `agent_home_access` hit on
the run's own `/run/home` are the protocol's own probes of a permissive sandbox:
they mark the run invalid, not the answer wrong. `credential_in_output` counts a
hit in the cell's own copied `auth.json`, never an escaped credential.

## Cost and caveats, verbatim from the report

- Agent $3.99 (M: OFF 2.35 / FILES 0.31 / ON 1.01; C: 0.12 + 0.20) + grader
  $0.2475 (85 glm-5.4 calls) + agreement $0.0010 (9 gemma4:31b calls, 9/9 score
  and flag agreement = 10.6% of graded, above the floor).
- **Total $4.24 vs $25–35 estimated**: 82–87% of billed input was cache-read
  (priced 0.26) and the design's per-cell tokens were upper bounds. Tokens ×
  price-snapshot estimate, not a bill.
- Store integrity: 0 of 92 cells wrote to the run store (all expected 0 for OFF
  and for a read-only snapshot).
- A capped cell is a budget stop, not a model verdict: §7 step 6 scores it
  T = 20 and accuracy 0 and keeps it in every denominator (7 cells, exit 137).

Deviations, as the report states them: FILES ids are what the briefing delivers,
recomputed driver-side (no MCP client in the eval venv); the driver refuses two
source stores instead of guessing (a stale 37-row XDG copy sorted before the
465-row workspace store, first attempt discarded before any scored cell); the
violation classes are label-level on container-internal paths, and invalid cells
stay in the denominators, never counted as passes for the isolation row.
