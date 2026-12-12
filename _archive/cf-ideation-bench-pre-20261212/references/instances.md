# Instance inventory: sid space, probing, selection

## 1. The sid is the download id

```
https://galgos.inf.puc-rio.br/cvrplib/en/download/instance/<sid>
```

The response is a CVRPLib `.vrp` text file (`DIMENSION`, `CAPACITY`, `NODE_COORD_SECTION`,
`DEMAND_SECTION`). The id space also contains non-CVRP instances (VRPTW, PDPTW); skip anything
without `NODE_COORD_SECTION`.

Family map measured on 2026-12-09:

| sid range | family | customers | note |
|---|---|---|---|
| 20–100 | classic A / E / CMT sets | 51–76 | too small to carry difficulty |
| 140–260 | mixed Golden / X / Brussels | 397–15,001 | take only X |
| 175–245+ | **X** (`X-n181-k23` onward) | 181–1,001 | 100 instances, little used |
| 286–385 | **XL** (2026 set-21) | 1,328–9,000+ | this lane's main source, 100 instances |
| 341–374 | large XL | 4,340–8,960 | nearly exhausted |

## 2. Probe before measuring (cheap)

```python
import sys; sys.path.insert(0, "tools/tb200b")
import pipe_d as P
for sid in range(286, 350):
    try:
        inst = P.parse_vrp(P.download(str(sid)))
        print(sid, inst["id"], len(inst["points"]))
    except BaseException as exc:      # non-CVRP downloads raise SystemExit
        print(sid, "skip", str(exc)[:40])
```

`P.download` caches to `.scratch-d/xl/<sid>.vrp`; a second call does not touch the network.

## 3. Measure (`pool`)

```powershell
python tools/tb200b/pipe_d.py pool --ids 287,288,289
```

Each row in `handoff/algo/pool-d.json`:

| field | meaning |
|---|---|
| `start` | longest route of the shipped starter (Clarke-Wright + total-distance search) |
| `reference` | longest route of the reference (same construction + bottleneck balance) |
| `gate` | `floor(start + 0.40*(reference-start))` |
| `routes` | route count Clarke-Wright used |
| `gap_pct` | `(start-reference)/start`: how much room the task has |
| `margin_pct` | `(gate-reference)/gate`: how close the gate sits to the reference |

Cost per instance on a shared machine: n≈1,500 about 1–3 min; n≈3,000 about 2–5 min;
n≥5,000 about 5–15 min. A crash skips one instance, it does not stop the batch.

## 4. Selection

```powershell
python tools/tb200b/pipe_d.py plan --tier 2000 --window 800 --min-gap 2 --min-margin 1.3
```

`plan` excludes every instance already used by a package (it reads each package's
`provenance.json`), sorts by `margin_pct`, and puts the top three in the hidden split and the next
three in the public split. Feed its `sids_public` / `sids_hidden` straight into `build`.

| `gap_pct` | quality |
|---|---|
| ≥ 8% | good: the gate asks for 60% of a real gap, a plain heuristic fails |
| 3–8% | usable |
| 1–3% | marginal, `essential_difficulty` at risk |
| < 1% | do not use: the gate hugs the reference and the story is thin |
| 0 | degenerate, `build` refuses it |

## 5. Inventory snapshot (2026-12-09)

| item | count |
|---|---|
| measured instances | 60 |
| unused by any package | 39 |
| `margin ≥ 4%` under the old engine | 4 (n = 5,174 / 5,902 / 6,034 / 8,207) |
| `margin 1–2%` | 13 |
| degenerate or `margin < 1%` | 22 |
| unused in the 1,300–2,800 band | about 20 (six consumed by D-11) |

The old margins understate what the current engine can do on **capacity-saturated** instances: a
"rare-move rescue" added on 2026-12-09 raised XL-n6034 from `ref == start` to `ref = 2,923` and
XL-n5174 from 2,818 to 2,157. It does **not** rescue instances where Clarke-Wright already balances
the route lengths well: re-pooling twelve unused instances with the patched engine produced margins
of 0.3–1.5% (best: XL-n4635 at 1.5%), so those are genuinely flat rather than mis-measured.
Re-pool before concluding, but expect most of the remaining XL stock to be flat.

## 6. Memory and size

The grader runs 2 CPUs / 4,096 MB and builds an n×n distance matrix as a Python list of lists;
n=9,000 is already near the limit. **Do not exceed about 4,500 customers** unless you have
confirmed the grading memory. Build-time switches already applied in `pipe_d.py`: neighbour-pair
Clarke-Wright above 4,000 customers, `heapq.nsmallest` for k-nearest, and a hybrid balance scan
(full scan when a route averages ≤40 customers, neighbour-granular otherwise, with a fallback to
the routes that still have slack).
