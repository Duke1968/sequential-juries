# Ten openings when $2a_5\le a_7$

**Theorem.** Every optimal order starts $(a_i,a_j,a_6,a_7)$ with $i<j\le5$. Thus ten pairs and [two suffixes](../suffix_half/README.md) per pair suffice for the maximum. The [last-pair test](../suffix/README.md) restores ties. The result includes equality.

**Proof.** The [ratio theorem](../positions/threshold.md) covers $C=a_7/a_6\ge13/8$. Otherwise normalize by $M=a_7$. Write $H=a_6/M>8/13$. All other nonmaximal abilities are at most $1/2$. The [fourth-place theorem](README.md) gives $(x,y,z,1,c,d,e)$.

[Deleting](../seven_thirdlow/copier.md) any copier gives an optimal six-list. Deletion before fourth would require two distinct nonmaximal abilities above half by the [third-place bounds](../six_wtail/README.md). A later deletion leaves the first four unchanged, with $H$ still present by [informative rank](../six_all/README.md). The [six-list theorem](../six_positions/README.md) gives the claim.

If all seven are informative, [suffix necessity](../suffix_all/README.md) gives $d>e$ and $15e\le7c+8d$. Thus $H\ne e$. The [opening comparison](../seven_fourinc/README.md) excludes $H=x$ and proves $x<y$ for $H=z$. The certificate below strictly excludes $H\in\{y,c,d\}$.

## Certificate

Set $t=M^2$. Informativeness requires $2y>x$ and
$$
 z>K(-x/2,y)=\frac{y-x/2}{2-t(x/2)(y+x/2)}
$$
since the opening split minimizes the incoming magnitude. Use closed relaxations throughout. For the incumbent alone raise $e$ to $\min(e_{\rm hi},d)$ by monotonicity of the last gain $(e-u)_+^2/(4e)$ at magnitude $u$. Use the [unstopped upper bound minus first-decision loss](../seven_deep/README.md) for $(\rho-1/2)/M$. Sort the original endpoints separately. Compare against lower bounds through four for $3456$ and [through six](../six_positions/bounds.md) for $345621,245631,235641$ in zero-based ranks. Every continuation has nonnegative gain. Accept only strict separation.

* Sectors 0 and 1 place $H$ at $c$ and $d$. Take $H\in[8/13,1]$, weak coordinates in $[0,1/2]$ and $t\in[0,1]$.
* For sector $2+j$ with $0\le j<8$, set $y=H$. Use quarter $j\bmod4$ of the weak range for $x$, and split $z$ at $3/8$ (upper piece for $j\ge4$). For $j=3,7$ also cut $c$ into quarters and $y$ at $3/4$. Part $2r+s$ takes quarter $r$ and side $s$ from the left.
* The [verifier](top.cpp) bisects the longest weighted side, retaining endpoints. Weights in $(x,y,z,c,d,e,t)$ order are $(4,5,6,4,3,2,1)$ or, on the refined pieces, $(5,5,6,2,2,1,1)$ with the split lower bound propagated into $z$. It rounds outward on the $2^{-26}$ grid and aborts on overflow or unresolved limits.

Run `sh n7/seven_twohigh/run.sh` at the project root. The [24 traversals](top.tsv) took 411,479,361 visits, with 205,258,905 strictly separated leaves and maximum depth 43. Pruned empty children are omitted. The [27 full scans](top_check.py) test ties and threshold cases independently of the proof.
