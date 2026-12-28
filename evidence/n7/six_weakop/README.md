# A restriction on the first pair when the strongest is third

**Theorem.** For the six-vote, quota-four objective $B_4$ of the [weak-voter reduction](../single/README.md), every maximizing order $(x,y,1,z,c,d)$ in units of $M=a_7$ satisfies
$$
\max(x,y)>2/3.
$$
Thus $a_7/a_6\ge3/2$ forces the strongest fourth by the [position theorem](../six_positions/README.md). The proof uses integer intervals and allows equality at every artificial cutoff.

**Proof.** Assume $\max(x,y)\le2/3$. The position theorem excludes $y\le x/2$ and $\max(x,y,z,c,d)\le8/13$. Write $b=\max(z,c,d)$.

* If $b\le1/4$, posterior magnitudes immediately before and after the strongest are respectively at most $1/2$ and at least $1/4$. Everyone later copies. Prepend $z$ to $(x,y,1)$. For the [one-step second moment](../moment/README.md) $H_h$ at squared input, Jensen and strict increase give
$$
\mathbb E H_y(K_x^2)\ge H_y(H_x(z^2/4))>H_y(H_x(0)),
$$
where $K_x$ is the random magnitude after $(z,x)$. Through the strongest, expected magnitude equals $(1+\text{incoming second moment})/2$. No earlier stop is possible. Later gains are nonnegative.
* If $z\ge13/16,\ d\le7/8$, [exchange](exchange.md) voters three and four.
* Otherwise use [direct comparison](direct.md) on $b\ge1/4$.

**Verification.** Run `bash n7/six_weakop/run.sh` using Python with SymPy and a C++17 compiler. Append `swap`, `direct` or `mid` to run one certificate. [Exact tests](check.py) and [symbolic identities](ident.py) check the reductions separately.
