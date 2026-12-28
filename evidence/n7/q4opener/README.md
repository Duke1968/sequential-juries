# One strong opener and one strong suffix voter

**Theorem.** Write $(x,y,z,1,c,d,e)$ in units of $M=a_7$. If $x>1/2$, $y,z\le1/2$ and exactly one of $c,d,e$ exceeds $1/2$, the order cannot maximize reliability.

**Proof.** With any copier, the informative subsequence [begins like one of six orders](../six_positions/seven.md). Its first pair increases and the strongest votes third or fourth. The first voter $x$ is informative, so the second informative voter would be $y$ or $z$, a contradiction.

Otherwise apply the [opening comparison](../seven_fourinc/README.md) on the following new domain. The [rank restriction](../positions/threshold.md) permits assuming $\max(x,c,d,e)>8/13$. Put $r=y/x$, $t=M^2$. Informativeness requires
$$
r>1/2,\qquad z>x(r-1/2)/(2-tx^2(r+1/2)/2).
$$
The [last pair](../suffix/README.md) requires $d>e$. If $c<e<d$, [spacing](../suffix_all/README.md) requires $15e<7c+8d$.

For $s=0,1,2$ use the respective sectors below. Take $x,\max(c,d)$ in eighths $i,j=4,\dots,7$ respectively, starting at $i/8,j/8$. Set $r\in[1/2,1]$, all weak coordinates in $[0,1/2]$, and $t\in[0,1]$. Add $xr\le1/2$ to the [earlier traversal](../seven_fourinc/coverage.md) by lowering each upper endpoint to at most the upward rounding of half divided by the other lower endpoint. Use closed boxes throughout.

| Sector | Visits | [Swap](../seven_fourinc/exchange.md) | [Direct](../seven_fourinc/direct.md) | Depth |
|---|---:|---:|---:|---:|
| $e\le d\le c$ | 10,423,716 | 1,297,591 | 3,914,275 | 29 |
| $e\le c\le d$ | 5,283,163 | 406,878 | 2,234,651 | 27 |
| $c\le e\le d$ | 7,022,179 | 527,412 | 2,983,654 | 27 |

Each accepted box proves strict improvement by reversing the pair or using a fixed rival. Both estimates allow arbitrary suffix abilities below one. This proof uses integer intervals. Run `sh n7/q4opener/run.sh` from the root, optionally with panel $16s+4(i-4)+j-4$. The 576 exact likelihood checks are diagnostics.
