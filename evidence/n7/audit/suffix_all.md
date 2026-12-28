# Three-voter suffix audit

**Spacing holds including equality.** In [the normalized suffix](../suffix_all/README.md#L11), $A=a1b$, $B=b1a$, $E=1ba$. For $15b\ge7a+8$, $E$ dominates $A$ strictly wherever $a$ learns. Hence an optimal informative $cde$ with $c<e<d$ requires $15e<7c+8d$, using $(a,b)=(c/d,e/d)$.

* [3–1](../suffix/README.md#L24). Re-expanded both consecutive-support factorizations. In the copying case $E'(z)>0$ since at $z=y$ the bracket is $y(1-r^2)+r(1-y^2)>0$. For $-y<r\le0$ first support increases weakly, second strictly. For $r>0$ use the $P$ factorization or divide $Q$ by the smaller final magnitude. Thus switching $a1$ strictly raises $Q$ at $|r|<a$. The last update preserves strictness since $\partial Q'/\partial Q\ge1/2$. For leader-favored $B-A$, $\Psi_j j_x\ge(1+j)/8>27(1+j)/256\ge\Psi_w$.
* [2–2](../suffix_all/README.md#L78). When $r\ge a$, $E$ retains every gain of $A$ conditional on the unit voter's sign. Otherwise $b>(1+a)/2$ activates $E$’s second observation. At $b\le a+1/2$ its dissent leaves magnitude at most $a$ by the slack $a^2(1+a)/4$. Above that threshold omit its last gain.
* [Polynomial reconstruction](suffix_all.py). Under $64ijk$, add $4ksR^2/D$ and $sR(kE-DR)^2/(D^2E)$. Sparse expansion, exact long division and integer Bernstein conversion independently check [interpolation](../suffix_all/coefficients.py#L88). Positive pure-$a$ terms survive equality. Swap also has positive constant.

| Mode | Nonnegative | Positive |
|---|---:|---:|
| Full | 172,938 | 171,220 |
| Short | 52,080 | 49,392 |
| Swap | 317,053 | 313,907 |

[Clipped swap](../suffix_all/clipped.cpp#L21) uses $LB_0-B_0^2/a\le aL^2/4$. Exact rational enclosures starting at $1/3$ passed 4,814 leaves, depth 16. At $b\le1/3$ both last voters copy. For $a\le1/8$, $b\ge1/3$, $(55/64)(63/64)^2/16>1/27$.

`python3 -B n7/audit/suffix_all.py` also verifies both prefix examples and the sharp derivative $(15q-8)/4$.
