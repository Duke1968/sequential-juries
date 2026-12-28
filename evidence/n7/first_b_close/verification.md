# Verification record

Both verification gates passed before the exchange proof. Both
standalone release verifiers were compiled with Clang C++17, optimization
level 3 and signed overflow traps. Each ran from its initial boxes
through the complete tree, without checkpoints or skipped regions.

| Verifier | Accepted boxes | Maximum depth | Elapsed seconds |
|---|---:|---:|---:|
| [First voter below fifth](bca.cpp) | 52,636,478 | 46 | 740.81 |
| [High ratio](high.cpp) | 96,024,388 | 41 | 1,254.00 |

The high-ratio verifier accepted 31,734,432 boxes for its upper
\(\beta\) band. The cumulative count before its last panel was
54,398,026. The last panel added 41,626,362. Both traversals use the
full strict-comparison test described in the [proof](README.md).

The [diagnostics](check.py) passed 220 exact comparisons, including
12 fifth-vote threshold equalities and 40 high-ratio endpoints.
These counts are separate from the proof. The [runner](run.sh)
reproduces the diagnostics and both complete traversals. Wall time
depends on hardware and concurrent jobs.
