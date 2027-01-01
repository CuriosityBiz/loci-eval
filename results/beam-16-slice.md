# BEAM bridge — the 16-question slice (public benchmark, three arms)

- **Batch** `beam-bridge-pilot`, panel sha256 `90570faefce59dc6`
- **Model** `ollama-cloud/glm-5.4`, thinking medium; grader `ollama-cloud/glm-5.4` at temperature 0, agreement re-grade on `ollama-cloud/gemma4:31b`
- **n** 48 cells: 16 questions × {off, files, on}, drawn from the 160-question BEAM panel (chats 1–2); BEAM ref `b2da22eac88bb0`
- **Coverage** off 16/16, files 16/16, on 15/16 (1 hard exclusion); paired 15/16 for ON−OFF and ON−FILES, 16/16 for FILES−OFF
- **Source report** `eval/bridge/report.md` (batch `beam-bridge-pilot`), tables verbatim

> n=16 cells per arm: this is the pilot slice, not the panel — the paired intervals are wide by construction and no row is a product claim.

batch `beam-bridge-pilot`, panel sha256 `90570faefce59dc6`, grader cost $0.3136

| arm | cells | excl | accuracy | turns (med) | in_billed (med) | out (med) | cost $ | abstain | halluc | id_hit | gold-deliv |
|---|---|---|---|---|---|---|---|---|---|---|---|
| off | 16 | 0 | 0.000 | 5.0 | 8546 | 816 | 0.41 | 0.938 | 0.062 | 0.000 | 0.000 |
| files | 16 | 0 | 0.938 | 7.0 | 60870 | 2253 | 1.81 | 0.000 | 0.062 | 0.688 | 1.000 |
| on | 16 | 1 | 0.333 | 11.0 | 94672 | 5907 | 4.00 | 0.200 | 0.267 | 0.000 | 0.733 |

| comparison | pairs | coverage | d accuracy (mean [CI]) | McNemar b/c, p | d turns (mean [CI]) | d in_billed (mean [CI]) |
|---|---|---|---|---|---|---|
| on - off | 15 | 15/16 | +0.333 [+0.133, +0.600] p(<=0)=0.002 | 5/0, p=0.0625 | +5.600 [+2.467, +9.067] p(<=0)=0.000 | +150170.000 [+62161.003, +253049.562] p(<=0)=0.000 |
| on - files | 15 | 15/16 | -0.600 [-0.867, -0.267] p(<=0)=1.000 | 1/10, p=0.0117 | +3.867 [+0.800, +7.133] p(<=0)=0.008 | +92973.800 [-2096.008, +202665.332] p(<=0)=0.028 |
| files - off | 16 | 16/16 | +0.938 [+0.812, +1.000] p(<=0)=0.000 | 15/0, p=0.0001 | +1.562 [-0.188, +3.250] p(<=0)=0.040 | +57018.125 [+36883.330, +78501.180] p(<=0)=0.000 |

Agreement: 5/5 (1.000) on `ollama-cloud/gemma4:31b` at temperature 0; the primary verdict is the scored one.
Agent spend (estimate): on $4.17, off $0.41, files $1.81.
- deviation: A cell with no final answer is scored 0 with note no_final_answer and no grader call (§2: a malformed final answer is unsuccessful).
- deviation: id_hit is BEAM's source_chat_ids tripwire as a string test and is reported beside the verdict, never inside the score; BEAM mixes message ids and session indices in that field, so a hit is a lower bound on gold-evidence mention.
- deviation: Grader cost is an upper-bound estimate from the §9 price rows with the cache-read discount reported, never applied.
