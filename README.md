# loci-eval

Usefulness evaluation for [loci](https://github.com/CuriosityBiz/loci) and
[mem-core](https://github.com/CuriosityBiz/mem-core): does an agent with memory
answer better, faster and cheaper than the same agent with memory off, or with
the same facts handed to it as files?

Three arms, one task, one grader:

| arm | what the agent gets |
|---|---|
| `off` | an empty workspace |
| `files` | the same facts as dated markdown files in the workspace |
| `on` | a loci store, reached through the `loci_recall` tool |

The instrument is four pieces that share one launcher, one sandbox and one
statistics module:

- `eval/usefulness/` — the agentic harness: per-cell sandbox, pi launcher,
  suite driver, blind grader, paired report (plans 2026-12-30 §4/§7).
- `eval/bridge/` — the BEAM bridge: the same three arms over the public BEAM
  100K slice, its own panel, rubric grader and report.
- `eval/scale/` — the scale stage: pinned corpus fetch, nested distractor
  tiers (465 / 10k / 100k) and the per-tier engine scorecard.
- `eval/` — the original retrieval harness (`run_eval`, layers 1–7, chunking,
  metrics) and the long-history temporal slice.

`results/` holds the published report tables — batch id, model, n, coverage and
the report's own caveat lines — and nothing else: no transcripts, no stores, no
task corpus. Aggregates only (plan 2026-12-30 §8 rule 7).

## Layout

```
eval/            retrieval harness + eval/usefulness, eval/bridge, eval/scale
eval/usefulness/container/   the per-run sandbox image (Containerfile + script)
tests/eval/      offline tests for everything above
docs/plan/       the eval plan, the testing-strategy review, the container appendix
results/         the published tables
```

## What it needs

- Python 3.14 (`uv sync`). mem-core is a pinned dependency — the same commit the
  eval container builds (`fa88f447`), so imports stay `mem_core.*` and
  `eval.usefulness.*`.
- For a live cell: `podman` (enforced isolation; `--isolation bwrap` falls back
  and is labelled `unenforced`, never pooled with container rows), the private
  audited corpus at `eval/data/usefulness/tasks.json` (git-ignored), a loci
  store to snapshot, and `OLLAMA_API_KEY` for grading.
- Nothing of that is needed for the tests: `tests/eval` runs offline, no
  network, no model call, no container.

## Run it

```sh
uv sync
uv run pytest tests/eval -q          # offline; the whole gate
uv run ruff check eval tests         # lint
uv run mypy eval                     # types

# one cell: one task, one arm
uv run python -m eval.usefulness.run run \
  --model ollama-cloud/glm-5.4 --task m-01-9cbe97e0 --condition off \
  --thinking medium --isolation container

# one suite: the reduced core, M x {off, files, on} + C x {off, on}
uv run python -m eval.usefulness.run suite \
  --model ollama-cloud/glm-5.4 --pilot-core --seed 42813 \
  --thinking medium --isolation container --batch-id pilot-core

# the retrieval harness, no agent in the loop
uv run python -m eval.run_eval --model fake --variant layer1 \
  --dataset eval/data/qa_pairs.json --corpus eval/data/corpus.json
```

The full protocol (order `freeze → sandbox → seeded order → run → verify → cap
→ grade → report`, the caps, the thresholds) is in `eval/usefulness/README.md`
and the plan.

## Docs

- Eval plan: [`docs/plan/2026-12-30-loci-usefulness-eval.md`](docs/plan/2026-12-30-loci-usefulness-eval.md)
- Testing-strategy review: [`docs/plan/2026-12-31-eval-testing-strategy-review.md`](docs/plan/2026-12-31-eval-testing-strategy-review.md)
- Container appendix: [`docs/plan/container.md`](docs/plan/container.md)
- Harness cheat sheet: [`eval/usefulness/README.md`](eval/usefulness/README.md)
- Published tables: [`results/`](results/)

## History

Extracted from mem-core with `git filter-repo` over `eval/`, `tests/eval/` and
`docs/plan/`; paths are unchanged so the imports and the plan's references stay
valid. The product itself lives in mem-core and loci.

Apache-2.0.
