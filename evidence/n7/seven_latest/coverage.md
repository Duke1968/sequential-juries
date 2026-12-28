# Reproduction

From the repository root run `python3 scripts/verify.py`, `.venv/bin/python3 -B n7/core/verify.py`, then `sh n7/seven_latest/run.sh`. The first two gates passed before the proof. The third command reproduces the two C++ traversals and independent rational diagnostics. No stored boxes or numerical solver are needed.

Each entry gives visited boxes / maximum depth, including internal boxes. Modes 0, 1, 2 respectively cover an opening split, agreement with copying third, and agreement with active third.

| Chart | Mode 0 | Mode 1 | Mode 2 |
|---|---:|---:|---:|
| Direct 0 | 2,734,985 / 29 | 245 / 11 | 479,487 / 31 |
| Direct 1 | 10,956,249 / 29 | 1,751 / 12 | 1,004,383 / 28 |
| Direct 2 | 23,475,093 / 33 | 5,383 / 16 | 3,190,255 / 29 |
| Direct 3 | 149,639,113 / 37 | 61,231 / 20 | 80,100,625 / 35 |
| Secant | 968,541 / 31 | 14,483 / 20 | 9,603,505 / 46 |

Total 282,235,329 visits, depth at most 46. The upper chart combines the [secant bounds](secant.md) and direct recursion. Both programs split closed boxes at an integer midpoint until the strict lower bound passes or the third-voter activity condition excludes the box. Failure to certify within the depth or visit budget aborts. Depth and visit counts are reproducibility data, without evidentiary weight apart from the arithmetic and coverage arguments.

[Independent diagnostics](check.py) passed 180 exact exchanges, 540 conditional inequalities and 480 terminal secant comparisons. The global claim relies on the two deterministic interval proofs.
