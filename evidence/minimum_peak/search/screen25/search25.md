## n=25 numerical status

No witness emerged from 98,304 Sobol trials at zero scale. The baseline is ABCEFG H^7 I F A^10 with I at 14. At I=H a necessary first-order test for the proposed infinitesimal split is that the derivative for slot 14 exceeds that for slot 13, allowing exceptional derivative ties. An independent comparison moves the first A to the terminal group. This moves I to position 13 and gives an eligible early-strongest rival.

| Script | Profiles | Strictly favored slot 14 over 13 | Also won the A comparison |
|---|---:|---:|---:|
| sob25.py | 32768 | 8515 | 0 |
| sobdup25.py | 16384 | 5942 | 0 |
| sobdiff25.py | 16384 | 2377 | 0 |
| sobV25.py | 16384 | 2651 | 0 |
| sobfinite25.py | 16384 | 466 | 0 |
| sob27.py as positive control | 16384 | 4091 | 4 |

The variants respectively add a second initial A for one fewer H, decouple the terminal D cluster and insert the displaced A after three Ds, vary the final F independently, or use a finite I−H and an actual swap. The n=27 control adds H and A and tests 15 versus 14. Its first 16,384 Sobol vectors coincide with the baseline. SLSQP experiments also varied initial A multiplicity, interspersed weak voters, terminal heterogeneity and tail length. No exhaustive inference follows.

Build and run in this directory on macOS after the repository verification gate.

```sh
for unit in tail25 sl25 tail
do
  c++ -std=c++17 -dynamiclib -fPIC -O3 -ffast-math -march=native -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1" "$unit.cpp" -o "$unit.so"
done
for name in ctail25 sob25 sobdup25 sobdiff25 sobV25 sobfinite25 sob27
do
  ../../../.venv/bin/python3 -B "$name.py" > "$name.log"
done
```

ctail25 compares the terminal polynomial shortcut with direct recursive scores and gradients on five words. The largest observed discrepancy was below 2e−17. The Sobol logs use [FAIL] for a prospective late winner in the local comparison. Positive-control output is expected.
