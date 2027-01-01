# Published results

Every table below is copied from a batch's own report, which the harness renders
from the recorded artifacts (`run.json` per cell, the grader's JSONL, the
summary). Only aggregates land here: no transcript, no store, no task corpus
(plan 2026-12-30 §8 rule 7).

Each file carries the batch id, the reader model, `n`, the paired coverage and
the report's own caveat lines verbatim. Read the coverage column before the
point estimate: a pair only exists when both arms of that question survived the
caps and the hard protocol codes, and a wide interval at `n=24` is a smoke, not
a verdict.

| file | batch | model | n | what it measures |
|---|---|---|---|---|
| [pilot-core.md](pilot-core.md) | `pilot-core` | `ollama-cloud/glm-5.4` | 92 cells (24 M × 3 arms + 10 C × 2 arms) | the reduced core, as scored and hard-excluded |
| [r4.md](r4.md) | `pilot-core-r4` | `ollama-cloud/glm-5.4` | 72 cells (44 fresh, 48 reused) | the R4 rerun: rotated key, C checkout staged |
| [r5-scaled-files.md](r5-scaled-files.md) | `scaled-files-465`, `scaled-files-10000` | `ollama-cloud/glm-5.4` | 24 M × {FILES-S, ON-S} per tier | the corpus scale tiers: files vs memory as the corpus grows |
| [s3-scale-scorecard.md](s3-scale-scorecard.md) | tiers `10k`, `100k` | embedder `Qwen3-Embedding-0.6B-GGUF` | 100 questions per tier | retrieval quality and latency per engine, no agent in the loop |
| [beam-16-slice.md](beam-16-slice.md) | `beam-bridge-pilot` | `ollama-cloud/glm-5.4` | 48 cells (16 questions × 3 arms) | the public BEAM benchmark, 16-question slice |
| [beam-full-panel.md](beam-full-panel.md) | `beam-full-deepseek` | `ollama-cloud/deepseek-v4.1-flash` | 480 cells (160 questions × 3 arms) | the same bridge on the full panel, second reader |
| [w1-write-phase.md](w1-write-phase.md) | `w1-write-live` | `ollama-cloud/glm-5.4` | 16 sources, 72 reader cells planned (69 ran) | the write phase: agents writing memories instead of reading a mined store |

Store snapshot of the pilot batches: `3ed6caf11e18542a981fd625a0db1babc486fc209fc9f2ec91d98c98566764f6`
(the 467-row source store cut to the 236-row public store, `loci` + `mem-core`
projects). Prices are the §2 snapshot (models.dev ollama-cloud, pulled
2026-12-29), not a bill.
