# S3 — the scale scorecard (retrieval axis, no agent in the loop)

- **Tiers** 10,000 and 100,000 records, built by the scale stage `eval/scale/tiers.py`
- **Model** no agent, no model call in the loop: the embedder is the only model (Qwen3-Embedding-0.6B-GGUF, lemonade-embed, 1024-d)
- **n** 100 fully labelled questions per tier, native top 10 queried once per question, 2 timed latency passes each
- **Coverage** scored 100 / unresolved 0 in every engine row; IVF_PQ recall measured over 3 unseeded builds
- **Source** the scorecard the scale stage wrote (`eval/data/scale/scorecard.md`), generated 2026-12-30T21:50:10Z

- generated: 2026-12-30T21:50:10Z
- embedder: Qwen3-Embedding-0.6B-GGUF (lemonade-embed, 1024-d) — query embedding is inside every latency call
- quality: Hit / Fractional Recall / All-evidence at 3, 5, 10 under the literal cl100k budget of 4096 tokens; native top 10 queried once per question; macro over the fully labelled questions of the tier panel
- latency: native k=5, 1 warming call then 2 timed passes per question, wall-clock around the full retrieval call (query embedding + vector leg + FTS5 + RRF)
- IVF_PQ gate: recall@10 against flat over 3 unseeded builds (min/mean/max); the median build carries the row's quality and latency
- no pass rule is pre-registered for latency, RAM or disk on the tiers: the bench_vector p95 budgets are the synthetic bench's, and the §9 load protocol lists memory and disk as reported per point — so every number below is reported, none is thresholded
- RAM is the process's peak resident set from the moment that row was opened (the RSS high-water mark is reset per point); store MiB is the bytes that row occupies on disk
- engine rows share one canonical SQLite database, one FTS5 lexical index and one set of stored vectors; they differ in where the vectors live and how they are searched

## 10,000 records

| engine | scored | unresolved | Hit@3 | Hit@5 | Hit@10 | FracRec@3 | FracRec@5 | FracRec@10 | AllEv@3 | AllEv@5 | AllEv@10 | recall@3 | MRR | latency k | p50 ms | p95 ms | calls | RAM MiB | store MiB |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sqlite-vec+fts5 | 100 | 0 | 68.00% | 72.00% | 76.00% | 45.43% | 49.76% | 52.42% | 27.00% | 33.00% | 35.00% | 45.43% | 0.6366 | 5 | 25.93 | 40.72 | 200 | 134.5 | 64.7 |
| lance-flat | 100 | 0 | 68.00% | 72.00% | 76.00% | 45.43% | 49.76% | 52.42% | 27.00% | 33.00% | 35.00% | 45.43% | 0.6366 | 5 | 42.11 | 45.17 | 200 | 1052.2 | 90.3 |

## 100,000 records

| engine | scored | unresolved | Hit@3 | Hit@5 | Hit@10 | FracRec@3 | FracRec@5 | FracRec@10 | AllEv@3 | AllEv@5 | AllEv@10 | recall@3 | MRR | latency k | p50 ms | p95 ms | calls | RAM MiB | store MiB |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sqlite-vec+fts5 | 100 | 0 | 69.00% | 74.00% | 77.00% | 44.62% | 48.35% | 50.52% | 26.00% | 29.00% | 31.00% | 44.62% | 0.6409 | 5 | 106.74 | 161.87 | 200 | 986.9 | 495.3 |
| lance-flat | 100 | 0 | 69.00% | 74.00% | 77.00% | 44.62% | 48.35% | 50.52% | 26.00% | 29.00% | 31.00% | 44.62% | 0.6409 | 5 | 200.14 | 215.22 | 200 | 5858.6 | 832.6 |
| lance-ivf-pq | 100 | 0 | 66.00% | 70.00% | 73.00% | 41.71% | 46.23% | 48.73% | 23.00% | 29.00% | 31.00% | 41.71% | 0.6062 | 5 | 106.30 | 159.79 | 200 | 7347.2 | 840.2 |

### 100,000 — IVF_PQ recall vs flat

| build | recall vs flat | p50 ms | p95 ms |
|---|---:|---:|---:|
| 0 | 74.20% | 107.46 | 158.82 |
| 1 | 74.50% | 107.15 | 160.98 |
| 2 | 75.70% | 106.62 | 161.97 |

- min/mean/max recall@10: 74.20% / 74.80% / 75.70% over 3 builds; nprobes engine default
