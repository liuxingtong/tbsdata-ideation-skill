# Source ledger: used, verified, rejected

Entry rules — a source must satisfy all of them before anything is built:

* real decision records, not a generator's output presented as data;
* downloadable today without credentials, and at most about 50 MB;
* the objective is a scalar a deterministic script can recompute from the raw files;
* enough material for 4 to 12 variants;
* a licence string that can be quoted in `provenance.json`.

**Verify a source by downloading it.** The "size" column below is bytes actually received.

## 1. Built into a package

| source | data | the decision | result |
|---|---|---|---|
| Nexperia lithography instances (IEEE TSM 36(4) 2023, DOI 10.1109/TSM.2023.3304517; mirror `github.com/paatrickd/Lithography_scheduling_problem_instances`) | **all ten** workbooks, 292 to 823 orders, 3.5–15 MB each (69.9 MB total); staged at `handoff/algo/stages/c/_shared/raw-nexperia/` | order the jobs on 12 machines, with reticles and pods moved between machines at 300 s each | **39/39** on the nine-machine variant (292 + 392 orders); four more packages built from the other eight workbooks |
| Amazon Last Mile (2018 routes) | 4 routes cut out of a 843 MB distance matrix, 0.3 MB each | stop order for one van, 600 s per late second | 28/39: `novel`, `difficult`, `agentic` failed → family closed |
| Toolathlon traces (CC-BY-4.0, gated on HF) | 108 recorded runs, 1.4 MB jsonl | re-plan one recorded agent run into dependency waves | 30/39: `difficult` failed again ("a small precedence heuristic") → family closed |
| Steel coil storage with a gantry crane (Zenodo 8110281, CC-BY-4.0) | 2,489,798 B; four small scenarios, 22 places each, plus `timesEmpty` / `timesLoaded` matrices | order crane moves and choose storage places in a two-layer stack, minimise energy in kWh | dropped: the objective is 90 % fixed cost per move, so a greedy matches the reference |

The Nexperia mirror carries **no licence file and no DOI** (`GET /repos/.../license` returns
404). It is published by the first author as anonymous real fab data; ship it with attribution
and say "no formal licence grant" in `provenance.json` rather than claiming CC. Instance 1 is
internally different from the other nine (`timeLimit=30`, `alpha=1` versus `120` and `0.5`), so
do not mix it with them in one package's anchor table without saying so.

## 2. Verified, worth building, not built yet

| source | size | why it is not a textbook exercise | risk |
|---|---|---|---|
| TU Wien industrial inspection lab (TLSP) | 780,049 B: 30 instances, 4 XML files each | RCPSP with task merging, equipment-group calendars and technician qualifications | may be judged an RCPSP variant; licence not stated on the page |

The record 8110281 also lists 502-place layouts, but the shipped zip carries only the 22-place
small set, so a larger scale-up would have to be synthesised — which defeats the point.

## 3. Rejected — do not retry

| source | why |
|---|---|
| offshore wind post-failure maintenance (Zenodo 23656320, CC-BY-4.0) | audited 2026-12-09: 517 files, 34 instance JSONs, real ERA5 metocean, weather windows and spare lead times do bind. Killed on three numbers: (1) the archive carries **one job sample** (the same 15 jobs in all 20 real instances; variants are one scalar apart — a lead time, a penalty, a scenario draw); (2) the cheapest honest greedy (one improvement step) lands within 0–28.6 % of a three-seed SA on four of five arms, so `difficult` cannot pass; (3) the summer arm has `trivial/reference = 10.97`, outside any admissible anchor window, and the crew coupling never binds (measured overtime 0.0 in every plan). The archive also ships the authors' optima in `exact_*.json` |
| deep-aisle shuttle warehouse (Zenodo 18229759, CC-BY-4.0) | audited 2026-12-09: 1,077,248 B, 13 tables, parses with `pyodbc` + the 64-bit Access driver. Rejected because **capacity never binds**: the homogeneity-constrained minimum is 561–587 lanes of 700 at every one of 131 periods (≥113 free), so a one-line greedy attains the per-period floor and reshuffles can be held at 0. No cost, distance, time or published optimum exists in any table. Also: the column named `Q` is a label and `item_WEEK` is the quantity — a decoder written to the header would have been silently wrong |
| CVRPLIB X, Taillard job shop | named benchmarks with published optima → `novel` fails (measured) |
| train shunting benchmark | PDF only, no instance data |
| shipyard block assembly, one industrial case | metadata record, zero files |
| ANTAQ vessel turnaround | 5.5 GB archive, over budget |
| container stowage (figshare) | the authors describe it as a synthetic instance generator |
| SatQKD ground-station scheduling | 403 on download, and partly generated |
| SatNOGS observation archive | API 404 / host unreachable |
| OCSR-MCS-LA coil yard | the instances **include the optimum**, which hands over the bar |
| hospital surgery scheduling (Zenodo 7147921) | aggregate parameters, not per-decision records; also a known class |
| textile label workshop (Zenodo 4106746) | 3 machines, 7 jobs — too small to have tension |

## 4. Five questions before building

1. What does the agent decide? One sentence, not "optimise something".
2. Which coupling is specific to this operation and absent from the textbook version?
3. Can the decode be written as one deterministic function, with the tie-breaks stated?
4. Is the objective a scalar that can be recomputed from the raw files, and is it flat (many
   zeros, or a mean-based rule that scores as well as a real plan)?
5. What differs between variants? If only constants change, how many tasks can you honestly make?
