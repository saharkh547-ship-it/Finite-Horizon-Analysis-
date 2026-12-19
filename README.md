# Reproducibility package: finite-horizon TI budgeted uncertainty in max-plus systems

Environment used: Python 3.12.3, Linux, one Intel Xeon 2.10 GHz core. Standard library only
(random, itertools, time, statistics, json); no third-party packages. Run each script from this
directory (they import `study.py`). All instance generation is seeded.

| Script | Reproduces | Approx. runtime | Expected key output |
|---|---|---|---|
| study.py | core routines (support enumeration, TV DP, stack-based cycle recorder `ncycles`, exact optimal-walk enumeration) | - | (importable module) |
| cex_check.py | Proposition 5.3 and Table 1 (3-node, Gamma=1) | <1 s | 56 walks; per-support maxima 13/18/23/21/15; one-cycle 12/18/22/21/14; TV = 18 |
| unit_single_source.py | Proposition 5.5 (4-node unit-weight, single source) | <1 s | J_TI = 7; best one-cycle 6; two optimal walks, each recording two cycles |
| ref_check.py | Proposition 5.6 (3-node, Gamma=2) | <1 s | J_TI = 11, TV = 10, one-cycle max 10; two optimal walks |
| search_min.py | Remark 5.4 (60,000-trial search, seed 3) | ~4 s | smallest key (n,m,K,Gamma) = (3,4,6,1); minima over all keys found: n=3, m=4, K=6 |
| multi_min.py | Table 2 columns "Ties (all)" / "Ties (minimal)" | ~10 s | general-small 433/123; general-large 203/48; unit-small 1023/482; unit-large 300/126 |
| extra_runs.py | Table 3 (seeds 21, 22, 31) | ~1 min | failures: 1 / 18 / 1 of 3000 / 3000 / 2500 |
| final_study.py | Table 2 (gaps, one-cycle failures, bound violations), Table 4 (scaling), E1 table; writes results.txt | ~1-2 min | e.g. general-small: 1500 inst., 1299 with TI>TV, 26 no one-cycle optimum, 0 violations |

Notes
* "One-cycle" always means the stack-based criterion of `ncycles` in study.py: scan the node sequence,
  keep a stack of the current simple path; when the next node is already on the stack, pop back to it
  and record the closed cycle (up to rotation); a walk is one-cycle if at most one distinct cycle is recorded.
* A "maximizing subset" is any S, |S| <= Gamma, attaining the optimum; "inclusion-minimal" means no proper
  subset also attains it (checked against the full list of maximizing subsets).
* Timing columns of Table 4 depend on the machine and vary between runs; all counts and values are deterministic.
* `study.py` also contains a preliminary `__main__` block (guarded by `if __name__ == "__main__":`) that draws 1500 general-weight and then 1500 unit-weight
  all-nodes-active instances from a single seed-7 random stream and prints strict-gap, no-one-cycle-optimum and tie counts. It is not imported by any other script,
  and no table or statement in the paper depends on it; because both families share one random stream, its unit-weight counts (e.g. 1150 strict gaps) differ
  slightly from Table 2, where each family has its own seeded stream (1158). Run `python3 study.py` only if you wish to see that preliminary output.

Checksums: `SHA256SUMS.txt` covers the eight Python scripts and `README.md` (it does not list itself).
Publish the contents of `reproducibility_package.zip` (not a wrapper archive containing both the zip and loose copies).
