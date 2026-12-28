# Independent review of the late-position certificate

**Finding.** The proof and directed bounds in [verify.cpp](verify.cpp) agree on the claimed domain. I found no gap at a copying threshold, a cell boundary or either ratio endpoint.

* **State coverage.** I enumerated the reachable vote margins through ballot five and checked the live signs at the strongest turn. Across \(6!\cdot2^4=11{,}520\) permutations and possible charges on ballots two through five, greedy cap consumption left caps dominating the actual final voters. Charging a lower ability-cell endpoint can only reduce the required cap. The half-open ability cells make strict comparison with this endpoint valid.
* **Upper bound.** For dissent, the remaining gain equals \(P(-k,b)[K(-k,b)+g(a,K(-k,b))]\), which decreases with \(k\) and increases with \(b\). For confirmation I checked both derivative inequalities in §2. The endpoint bound on \(B_+\) uses monotonicity of the entire product even when its denominator factor decreases.
* **Lower bound.** The unrestricted comparison uses the raised scale \(\min(T,1/C'^2)\) at the true ratio \(C'\). Only the all-confirmation path can suppress ballot five. Its penalty uses the original probability and abilities. The directed moment, weight and posterior calculations cover both lower comparisons.
* **Reproduction.** Both workspace gates passed. Running **python3 -B n7/late_close/check.py** confirmed 21,600 exact comparisons, 30 likelihood checks and both four-ballot obstructions. This review inspected the interval code without independently rerunning its full traversal.
