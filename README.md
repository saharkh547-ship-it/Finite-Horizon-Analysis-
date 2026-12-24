# Reproducibility package: finite-horizon TI budgeted uncertainty in max-plus systems

Environment used: Python 3.12.3, Linux. Standard library only. Run each script from this
directory (most import `study.py`). All instance generation is seeded.

| Script | Reproduces | Expected key output |
|---|---|---|
| study.py | core routines (support enumeration, TV DP, stack-based cycle recorder, optimal-walk enumeration) | importable module |
| cex_check.py | Proposition 6.4 and Table 5 | 56 walks; maxima 13/18/23/21/15; one-cycle 12/18/22/21/14; TV = 18 |
| revision_checks.py | Theorems 3.5 and 4.1 and Lemma 4.3 (random tests), Propositions 4.2, 6.3 and 6.5 | values 7 vs 6 and 9 vs 8; 0 violations in 4000 and 3000 instances |
| final_study.py | Tables 6 and 8; writes results.txt | general-small: 1500 instances, 1299 with TI > TV, 26 without one-cycle optimum, 0 violations |
| multi_min.py | Table 6, tie columns | 433/123, 203/48, 1023/482, 300/126 |
| extra_runs.py | Table 7 (seeds 21, 22, 31) | failures 1/3000, 18/3000, 1/2500 |
| search_min.py | Remark 6.6 (60,000 trials, seed 3) | minima found: n = 3, m = 4, K = 6 |

Supplementary checks not cited in the paper: `unit_single_source.py`, `ref_check.py`.

"One-cycle" means the stack-based criterion of Section 6. A "maximizing subset" is any S with
|S| <= Gamma attaining the optimum; it is inclusion-minimal if no proper subset also attains it.
Timings in Table 8 depend on the machine; counts and values are deterministic.
