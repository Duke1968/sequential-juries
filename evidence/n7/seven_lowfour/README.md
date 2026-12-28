# A low fourth voter after the strongest votes second

**Theorem.** Normalize abilities by their maximum $M$ and let $t=M^2$. Any maximizing order $(x,1,z,w,c,d,e)$ has $w>1/2$.

Use the [second-position restrictions](../seven_adjacent/README.md). Otherwise $x>1/4$, $z>5/6$, $d>e$, $w>K(-U,z)$ and $\max(w,c,d)>3/8$, with the same spacing condition if $c<e<d$. Here $K(v,h)=(h+v)/(2+tv(h-v))$ and $U=K(x/2,1)$.

Let $H,J,L,O$ sort $w,c,d,e$ decreasingly. The principal rival is
$$
 (\operatorname{asc}(x,z,H),1,J,L,O).
$$
The [insertion inequality](insertion.md) controls its score through four relative to the incumbent through three. The incumbent's fourth ballot copies on unanimity since $K(U,z)\ge1/2$ by $U\ge1/2$ and $z\ge5/6$. No continuation gain is then possible.

The [verifier](verify.cpp) establishes strict improvement by the principal or an auxiliary fixed rival on every remaining box. It uses [direct comparisons](coverage.md) without exchanging adjacent votes. The integer traversal is a proof dependency. Run `sh n7/seven_lowfour/run.sh` at the repository root. The independent [rational checks](check.py) compare four bounds against exact branch probabilities on 622 examples.

There are 572,724,458 nonempty visits. The insertion column counts leaves settled by the new comparison. Every other accepted leaf uses a direct rank-prefix comparison from the previous proof.

| Fourth ability | Tail | Visits | Insertion | Depth |
|---|---|---:|---:|---:|
| $[0,1/4]$ | $e<d<c$ | 150,905,946 | 69,630,279 | 47 |
| $[0,1/4]$ | $e<c<d$ | 9,552,225 | 4,664,987 | 36 |
| $[0,1/4]$ | $c<e<d$ | 4,136,141 | 2,024,297 | 36 |
| $[1/4,1/2]$ | $e<d<c$ | 310,743,153 | 144,589,629 | 49 |
| $[1/4,1/2]$ | $e<c<d$ | 73,459,595 | 35,762,360 | 45 |
| $[1/4,1/2]$ | $c<e<d$ | 23,927,398 | 11,714,861 | 42 |
