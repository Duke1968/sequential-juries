# The increasing tail with the runner-up fourth

**Theorem.** A maximizing six-list $346512$ ties $346521$ and its fifth voter always copies. The reverse implication need not hold.

Use $(x,y,1,w,c,d)$ in [normalized units](README.md). Now $c<d<x<y<w$, $y>2/3$. The minimum tied magnitude $R$, [reversal](reversal.md) and [insertion](insertion.md) bounds use $x<y$, $d<\min(x,w)$ and $w>1/2$. None requires $w<y$. At $c\le R$ reversal is weakly favorable, strictly if the fifth voter is informative on any live history.

For $c>R$ the [checker](third.cpp) reuses the [dyadic certificate](certificate.md) with the new weak chain. Its inherited direct rivals now have ranks $354621,254631,234651$. It also tests $345621,245631,235641$ by the same [stopped bounds](../six_positions/bounds.md). Any strict improvement suffices. The four successive quarters of $d$ passed with $4\,453\,511$, $82\,735\,727$, $106\,687$ and $9\,015$ visits, maximum depth 63. This is a computer-assisted proof.

**Checks.** At $(2,17,92,98,99,100)/260$ and $(1,2,80,81,82,83)/400$ precisely these two words win, with five and four informative voters respectively. At $(57,58,137,177,178,192)/1127$ the six-vote winner is $345621$. Prepending ability $56/1127$ to the sorted input makes $3465120$ the unique seven-voter winner. See [six-voter tests](check.py) and [full tests](../core/verify.py).
