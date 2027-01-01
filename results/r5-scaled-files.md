# R5 — the scale tiers: files vs memory as the corpus grows (465 / 10k)

- **Batches** `scaled-files-465` (created 2026-12-31T05:26Z), `scaled-files-10000`
  (created 2026-12-31T06:09Z)
- **Model** `ollama-cloud/glm-5.4`, thinking medium, serial, container isolation
- **n** 24 M tasks × {FILES-S, ON-S} per tier; tasks sha `c57c40e7…`, seed 42813
- **Coverage** 20/24 pairs per tier on every metric (hard `credential_in_output`
  cells leave the pair: FILES 3/24 at 465 and 1/24 at 10k, ON 1/24 at 465 and
  3/24 at 10k)
- **Corpora** the same 24 questions over the 465-row store and its 10,000-row
  hard-negative tier (10k ⊂ 100k nesting; the corpus generator is
  `eval/usefulness/scaled_files.py`'s hard-negative generator for every tier)
- **100k skipped by owner decision, not a failure** — no 100k cells, no 100k
  corpus
- **Source report** `R5-report.md` / `crossover.md` / `tier-{465,10000}/paired.md`

> n=24 pairs: this is a smoke, not a verdict — the paired bootstrap intervals are
> wide by construction and no threshold row is a product claim.

## tier 465 — ON − FILES, paired per task

| metric | FILES mean | ON mean | ON − FILES | 95 % CI | paired coverage |
|---|---:|---:|---:|---|---|
| accuracy | 0.875 | 0.750 | -0.125 | [-0.350, 0.100] | 20/24 |
| T turns | 7.85 | 10.80 | 2.95 | [1.15, 4.95] | 20/24 |
| grep calls | 4.30 | 6.70 | 2.40 | [0.65, 4.25] | 20/24 |
| in_billed | 76385 | 109546 | 33162 | [-22752, 94078] | 20/24 |
| wall-clock s | 12.3 | 41.2 | 28.8 | [15.0, 47.1] | 20/24 |

McNemar b=2 c=4 p=0.6875 (6 discordant) · caps 20 / 600 s · capped 2 ·
violations {agent_home_access 21, credential_in_output 4, endpoint_direct_client
10, events_incomplete 2, path_outside_sandbox 34}

## tier 10000 — ON − FILES, paired per task

| metric | FILES mean | ON mean | ON − FILES | 95 % CI | paired coverage |
|---|---:|---:|---:|---|---|
| accuracy | 1.000 | 0.800 | -0.200 | [-0.400, -0.050] | 20/24 |
| T turns | 8.90 | 12.85 | 3.95 | [1.35, 7.00] | 20/24 |
| grep calls | 7.80 | 7.15 | -0.65 | [-2.60, 1.45] | 20/24 |
| in_billed | 123847 | 150343 | 26495 | [-46714, 107551] | 20/24 |
| wall-clock s | 33.8 | 59.2 | 25.3 | [-2.1, 54.7] | 20/24 |

McNemar b=0 c=4 p=0.125 (4 discordant) · caps 30 / 900 s · capped 3 ·
violations {agent_home_access 23, credential_in_output 3, endpoint_direct_client
7, events_incomplete 3, path_outside_sandbox 38, store_access 1}

## Crossover vs S

| metric | tier | FILES | ON | ON − FILES |
|---|---|---:|---:|---:|
| accuracy | 465 | 0.875 | 0.750 | -0.125 |
| | 10000 | 1.000 | 0.800 | -0.200 |
| turns | 465 | 7.85 | 10.80 | 2.95 |
| | 10000 | 8.90 | 12.85 | 3.95 |
| in_billed | 465 | 76385 | 109546 | 33162 |
| | 10000 | 123847 | 150343 | 26495 |
| cost per cell $ | 465 | 0.0458 | 0.0584 | 0.0125 |
| | 10000 | 0.0837 | 0.0873 | 0.0036 |
| grep calls | 465 | 4.30 | 6.70 | 2.40 |
| | 10000 | 7.80 | 7.15 | -0.65 |

Cost actual vs review §2 estimate ($0.59/M in, $4.40/M out): 465: FILES $1.52
(est $1.40), ON $1.87 (est $1.08), tier $3.39. 10k: FILES $2.55 (est $2.40), ON
$2.90 (est $1.08), tier $5.45. Total agent $8.84 (cap $40; no tier trended 2×
over its own tier estimate); grading ~$0.03.

## Read, verbatim from the report

- FILES is the more accurate, cheaper-per-cell arm at both tiers and ON spends
  more turns; grep cost has not crossed ON yet (10k ON−FILES $0.0036/cell), so
  the 100k row was the decisive one and is unmeasured.
- Hard negatives: padding is `scaled_files.py`'s hard-negative generator for
  every tier (recorded per tier as `generator.padding`, with
  `generator.s2_distractor_stream` naming the rejection): the S2 template shares
  no vocabulary or date with the real rows or the questions, so grep and vector
  search stayed at ceiling. A negative copies the real row's project, topic and
  created_at and changes exactly one entity/value; ids are
  sha256("hard-negative:<seed>:<index>"), sharded like real ids, collision-free.
  Tests pin one-entity change, shared vocabulary, 10k ⊂ 100k nesting,
  store-rows == files-rows.

## Deviations (verbatim)

1. 100k owner-skipped; its prefix property is asserted by test only.
2. `credential_in_output` excluded FILES 3/24 @465, 1/24 @10k; ON 1/24 @465, 3/24
   @10k. Trigger is a token-shaped fake key in an agent-home skill doc and once
   in a public memory, not the live key; class stays hard, coverage carries it.
3. Grader: a contradictory rubric block aborted the 465 batch; `_grade_once`
   re-asks once at temperature 0 then scores 0 with a note (parse stays strict);
   same path for the gemma4:31b agreement answer.
4. Launcher: key *names* allowed under cwd/history/ (the corpus names a config
   key twice and refused every FILES cell); `_stage_history` recursive for the
   sharded layout; cell container reaped on stop/atexit, prefix-only sweep (the
   4 h orphan).
5. `path_outside_sandbox` (root listing) is soft — labels, never excludes; the
   single 10k `store_access` is hard and removed.
