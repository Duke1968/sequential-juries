# A weak opening triple before the strongest

If $2a_6>a_7=M$ and an optimal order starts $(x,y,z,M)$ in physical units, then
$$
 2\max(x,y,z)>M.
$$
This includes all ties. If $2a_6\le M$, a weak triple is unavoidable.

**Reduction.** The [ten-opening theorem](../seven_twohigh/top.md) settles $2a_5\le M$ and the [ratio theorem](../positions/threshold.md) settles $8M\ge13a_6$. In both cases $z=a_6$. Otherwise a weak opening triple requires exactly three or four abilities at most $M/2$. An optimum containing a copier has an informative subsequence starting a [six-voter representative](../six_positions/seven.md). Its strongest voter has at least one of ranks 4 and 5 earlier, both above half here. Thus all seven must be informative.

Normalize by $M$ and suppose the order is $(x,y,z,1,c,d,e)$ with $x,y,z\le1/2$. Put $t=M^2$. As in the [original traversal](../seven_twohigh/top.md#certificate), require $2y\ge x$ and $z\ge K(-x/2,y)$ where $K(v,b)=(b+v)/(2+tv(b-v))$. [Suffix necessity](../suffix_all/README.md) gives $d>e$ and $15e\le7c+8d$.

**Coverage.** Take $L=[0,1/2],\ U=[1/2,1],\ H=[8/13,1]$. Start $x,y,z\in L$, $t\in[0,1]$. At least two suffix voters exceed half and $\max(c,d)>8/13$. The following five closed products cover all possibilities.

| $c$ | $d$ | $e$ | Visits | Depth |
|---|---|---|---:|---:|
| H | U | L | 5,602,105 | 41 |
| U | H | L | 2,387,224 | 36 |
| L | H | U | 408,632 | 33 |
| H | U | U | 1,167,425 | 36 |
| U | H | U | 996,408 | 33 |

The [verifier](verify.cpp) calls the unrefined [integer comparison](../seven_twohigh/top.cpp) unchanged on these domains. The upper bound ignores stopping then subtracts a lower bound on lost gains, raising the last ability to $\min(d,e_{\rm hi})$ only for that bound. Lower bounds use $3456$ through four and $345621,245631,235641$ through six. Every accepted box requires strict separation. The $2^{-26}$ grid uses outward rounding and trapped signed overflow. Weights in $(x,y,z,c,d,e,t)$ are $(4,5,6,4,3,2,1)$.

Run `sh n7/weak_triple/run.sh`. An independent [likelihood check](check.py) compares 185 profiles including 175 with seven informative voters and 82 at the half boundary.
