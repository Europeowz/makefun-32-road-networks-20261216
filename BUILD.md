# BUILD.md — 32 Road Networks: Fastest Python Shortest Paths

Entry: `main.py` (stdlib only: `os`, `sys`, `heapq`). Built in a single Muse
session on 2026-12-16. No git repo / bundle / submit in this stage.

## Contract (from kit RULES.txt / competition.yaml)

- Read the single file in `/input` (`MAKEFUN_INPUT_DIR` or `/input`), write
  `<id>.out` to `/output` (`MAKEFUN_OUTPUT_DIR` or `/output`). Never stdout.
- Input: `T` maps; each `N M S`, `S` hub indices, `M` lines `u v w`
  (directed, `0 <= w <= 1_000_000`, self-loops and parallel edges allowed,
  zero weights allowed). Output per map: `<reachable count> <sum of
  shortest distances from nearest hub>`, one line per map.
- 0.75 s per test (Python startup included), 1 CPU, Python 3.13
  (`python3 -P -s main.py`), repo ≤ 1 MiB. Scoring: least CPU time among
  entries passing all 14 hidden tests.

## Method

1. **Parse once, fast:** `list(map(int, data.split()))` on the whole input
   file, then walk the int list with an index pointer (no line-by-line I/O).
2. **CSR adjacency via counting sort by start node:** two passes over the
   edge triples into flat `tov` / `wv` arrays with a `head` offset array.
   - Self-loops are dropped while building (a `u -> u` road with `w >= 0`
     can never improve a distance).
   - **Parallel-edge dedup:** when `M > N*N` duplicates are guaranteed, so
     a dict keyed by `u*N+v` keeps only the shortest road per pair before
     building CSR. This collapses e.g. a 20-node / 25,000-road map to ≤ 400
     edges.
   - Fast paths: `S == N` (every node a hub → `N 0`, skip edges) and
     `M == 0` (`S 0`); if every road weight is 0, reachability is a plain
     stack DFS and the sum is 0.
3. **One multi-source Dijkstra per map** (all hubs seeded at distance 0 —
   never one Dijkstra per hub), over `heapq` with **packed heap entries**
   `dist*8192 + node` (single ints, no tuples; `N <= 5000 < 8192`, decode
   with `>> 13` / `& 8191`). Outdated entries skipped by comparing against
   `dist[]`. Reachable count and distance sum are accumulated as nodes
   settle; the loop stops early once all `N` nodes are settled.
   Distances are exact Python ints (sums exceed 2^32 / 10^13, so no floats,
   no 32-bit truncation).
4. Output is `"\n".join(...) + "\n"`, written as bytes; deterministic, so
   repeated runs are byte-identical.

## Validation

Local machine: Python 3.12.3 (grader pins 3.13), run as
`python3 -P -s main.py` with `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR`.
Times below are best of 5 runs, interpreter startup (~25 ms) included.

Public examples (all PASS, byte-identical to `examples/reference/`):

| case | result | best time |
|---|---|---|
| ex1-brief (1 map) | PASS | 27.8 ms |
| ex2-edges (9 maps) | PASS | 33.8 ms |
| p1-practice (20 maps, ~44k lines) | PASS | 88.1 ms |

Fuzz vs an independent naive Dijkstra (heap of tuples, dict-free adjacency):
60 random cases (random / zero-weight / dense / chain / empty / self-loop /
all-hub maps, 1–8 maps each) — 0 mismatches. Large cases also verified
against the same reference: largest, dense N=20, dense N=300, chain — all
MATCH.

Synthetic worst cases (hidden-test shapes from RULES.txt):

| case | best time |
|---|---|
| largest: 5000n/25k roads/10 hubs + 4800n/24k roads | 95.1 ms |
| dense N=20, M=25,000 | 46.7 ms |
| dense N=300, M=25,000 | 56.6 ms |
| chain 4,000 nodes + shortcuts | 43.6 ms |
| zero-heavy: 3,000n/20k roads, w in 0..5 | 50.4 ms |
| grid 70x70 (~4,900 nodes, both ways) | 53.5 ms |
| 32 maps, ~80,000 roads total | 132.6 ms |
| long roads: 5,000n, w in 700k..1M (sums > 10^13) | 59.8 ms |

Every case is far inside the 750 ms cap (worst 132.6 ms locally; graders
run ~1.18x slower per RULES.txt, still ~5x headroom). For comparison the
rules report the reference at 0.15–0.25 s and the flat-arrays/packed-heap
variant at 0.17 s on the slowest hidden test — this entry is in that same
fastest family.

## Baselines

No kit baseline program is shipped for this bounty (kit has no `baselines/`
directory); the comparison above is against the speeds quoted in RULES.txt
(reference 0.15–0.25 s / flat-arrays 0.17 s on the slowest hidden test) and
against the independent naive Dijkstra used for correctness.

## Files

- `main.py` — the entry (stdlib only)
- `LICENSE` — MIT, Copyright (c) 2026 Wz
- `.makefun/owner.json` — `{"wallet": "BaBStLSXxkAQJ5JL6BiM11w79XVqZeKS8Faphem6hjcs"}`
- `BUILD.md` — this file
