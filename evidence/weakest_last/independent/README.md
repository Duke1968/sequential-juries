# Independent integer certificate

Run `python3 -B weakest_last/independent/check.py` from the workspace root.
Only the Python standard library is needed. Ranks start at zero.

**356784021** uniquely wins for both profiles. Each check covers
362,880 words, including 40,320 ending in zero. The table gives the
unique best weakest-last choice and a rigorous lower bound for the
gap over every other word in units of \(10^{-40}\).

| Abilities | Weakest-last | Gap numerator |
|---|---|---:|
| (1,2,4,25,28,29,34,35,37)/50 | 356784210 | 747738215255466716237466979982692 |
| (1247,1456,2931,18031,24592,25414,28417,30341,30886)/100000 | 356784120 | 792658308778370349457791186813575 |

## Enclosures

Reflect signals, votes and states simultaneously. Correctness is
invariant, so double the joint masses on first-positive histories.
For ability \(a=A/D\), the resulting initial masses are
\((2D\pm A)/(4D)\). For subsequent voters and incoming masses \(x,y\), put
\(z=\operatorname{clip}_{[-1,1]}((x-y)/(a(x+y)))\).
Integrating each signal density from \(-z\) to 1 gives
\((1+z)/2\pm a(1-z^2)/4\). Both increase in \(z\)
since \(a<1\). Evaluate the lower and upper corners
\((x_L,y_U),(x_U,y_L)\), allowing the entire probability interval
at zero total mass. Complement in reverse order for negative votes.
Each probability and joint-mass product rounds outward by integer
floor or ceiling on the \(10^{-40}\) grid.

A majority fixes the verdict. Before a majority, if every possible
posterior bias reaches the maximum remaining ability in the same
direction, all remaining voters copy almost surely and that sign
reaches a majority. When every history's verdict is fixed, assign the
common enclosure to every permutation of the remaining ranks.
The checker counts distinct words and requires strict separation from
every competitor, globally and within the weakest-last class.
