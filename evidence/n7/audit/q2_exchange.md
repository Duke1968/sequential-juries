# Two weak voters, decreasing suffix

[Enumeration](q2_exchange.py) removes $9+12+3$ distinct words from [36 ending in $h10$](../positions/two_weak.md), conditional on [replays](runs.tsv). Normalize by $M$, $t=M^2$. Let $H_h(X)$ denote [output second moment](moment.md).

* [Fourth](../q2early/README.md) $xyz1cde$, $x<y>z$. Above $z=K(x/2,y)$ both [exchanged prefixes](v3positions.md) are active. The four eighths retain $jy\ge1/4,ry\ge1/2$ for $j=x/(2y),r=z/y$. See [polynomial](q2_middle.py). Below, both $x,z$ orientations compare sorted three through six against $e=d$, freezing both at $\max(d_U,1/32)$ for $d_L<1/32$. Equality belongs to both. For $x<y<z<c$ the ten ordered eighth products use [promotion mode zero](v3finish.md) with $K(x/2,y)\le3y/4<z$, $e\le d\le x$. All three fifth abilities dominate $d$, validating [terminal bounds](q4_finish.md).
* [Opening](../q2open/verify.cpp) $xy1wcde$, $x>y$. [Position](../third_halves/README.md) permits discarding $\max(x,w,c)\le2/3$. Sixteen eighth products try [reversal](thirdinc.md). The [moment residual](../six_fourinc/moment.md) has 25 positive coefficients after $r^2=(s+1/4)/(1+s),T=z/(1+z)$. Weighted secants allow arbitrary $c$. Otherwise four midpoint permutations stay fixed. [Old](../q2open/old.hpp) adds moment increments divided by $w$, then
$$
 w-1+x^2/(4w)-(u-w)_+^2/w
$$
at third output $u$. A copied fourth continues at $(u,m+1)$ through [Engine](../u3weak/verify.cpp#L18). Dissent disappears continuously. [Derivative hulls](centered.md) cover crossings and rival third copies.
* [Third](../q2top/low.cpp) $x\le y\le w,\ x\le c$. $a_+\in[4/11,\min(3w/4,w/2+c/4)]$, $a_-\in[1/8,4/9]$ imply $a_U<w_L$ per slab. Both leads use Old from index two with $W+a^2/W$, gradient $F_2'-G_3'+\lambda$ in $w$. For the first four rows $p\le3(1+tw^2/8)/4$ gives
$$p<(10/13,4/5,4/5,13/16)$$
respectively. [Pair monotonicity](last_pair.md) permits frozen incumbent and dropped rival tails through $d=1/16,1/128$ respectively for opening and third. At $w\ge7/8$ both fourth inputs satisfy $u\le(1+a)/2\le7/8$. [Endpoint secants](upper_exchange.md) retain both signs until quota. The positive-price penalty follows from
$$
 (A b^2-B b(1-b))(4A+B)+B^2(1-b)
 =((2A+B)b-B)^2+ABb^2
$$
with $A=Cq,\ B>0$. Strictness requires $w<1$.

Outward signed grid arithmetic uses $2^{26}$ for centers and $2^{24}$ for path secants, guarded positive denominators, shared midpoints and `-ftrapv`. [Checker](q2_exchange.py) passed identities, 108 conditional probes and 72 rank probes via `.venv/bin/python3 -B n7/audit/q2_exchange.py`. Central full01 traversals were queued at review.
