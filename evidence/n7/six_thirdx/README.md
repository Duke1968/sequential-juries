# The first four voters when the strongest votes third

**Theorem.** Any maximizing six-list $(x,y,1,w,c,d)$ for [quota four](../single/README.md), in units of its largest ability $M$, satisfies $x>\max(c,d)$. Thus the four strongest act first. In increasing ranks $1,\ldots,6$ only $346521,346512,356421,356412,456321,456312$ remain, including ties.

**Proof.** The [opening comparison](../six_third_inc/README.md), [weak-opening exclusion](../six_weakop/README.md) and [fourth-position bounds](../six_wtail/README.md) ensure $x<y$, $y>2/3$ and $w>1/2$. Suppose $x<d$.

* If $d>w$, use chart 4.
* If $d<w$ and $c<x$, use chart 5.
* If $d<w$ and $x<c$, the opener is weakest. Use charts 0–3.

Each [chart](certificate.md) proves strict improvement via an explicit comparator, forcing $d<x$. The [second comparison](higher.md) excludes $d<x<c$. Since $w>\max(c,d)$ by the fourth-position bounds, $x,y,w$ have ranks $3,4,5$ in some order with $x<y$. No assumption on the number of informative voters enters these comparisons.

| Chart | Visited boxes | Maximum depth |
|---|---:|---:|
| 0 | 23,951,805 | 41 |
| 1 | 27,055,719 | 30 |
| 2 | 22,361,191 | 30 |
| 3 | 8,000,009 | 27 |
| 4 | 15,362,389 | 32 |
| 5 | 16,599,689 | 43 |

**Reproduction.** Run `bash n7/six_thirdx/run.sh` for both comparisons. Append numbers 0–5 for individual first-comparison charts or `higher` and numbers 0–3 for the second. The proof uses 113,330,802 and 210,206,784 interval visits respectively.

**Obstruction.** With $M=469/500$ and increasing normalized abilities $(3,125,692,893,998,1000)/1000$, $136452$ beats $536412,236451,536421,236415$ by over $0.00036$ each, yet loses to $345621$ by over $0.009$. See [rational checks](check.py).
