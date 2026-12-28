# Swapping fifth with seventh alone can lose

The ordered physical strengths
\[
 \frac12\left(10^{-7},10^{-5},1/2000,1/50,\;520/1000,510/1000,1,999/1000,998/1000\right)
\]
give a strict counterexample to this proposed universal swap. The [exact check](obstruction.py) uses signed posterior bias in physical units and majority stopping. It gives the following strict inequalities for accuracy.

* Exchanging positions five and seven decreases accuracy by more than $3169/10^6$.
* Keeping the first four voters and sorting the remaining five decreasingly increases accuracy by more than $31006/10^6$.

Thus this profile is excluded from the search for a late optimum by the second exchange. It illustrates why the first swap by itself cannot prove universal exclusion.

