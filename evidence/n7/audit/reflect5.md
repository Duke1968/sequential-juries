# Second–fourth exchange for five voters

**Conditional conclusion.** [BP, 3–14](../../abbreviated/bitonic/unrestricted.md#L3) eliminates **12430** strictly. After centering and sorting there are $\binom42=6$ assignments. [Steps 1–2](../../abbreviated/README.md#L18) preserve $x<y,z>w$, first forcing $w<y$, then $w=p$. Now $y<z$ forces $(x,y,z)=(q,r,Y)$. Otherwise the order is 13420 or 23410. Since each step preserves or increases $(V-V_{\rm ADO})_+$, this proves the [gap input](../pair/gap.md#L20) assuming the rotations and earlier exchanges.

## Domain and integration

1. Use [R, 3–7](../../abbreviated/bitonic/reserve.md#L3) at $2q+r\le1.5Y$. Otherwise $r>Y/2$, $q>Y/4$, and $2x+\min(y,z)>1.5\max(y,z)$ persists.
2. For $Y\le.5$, [X, 3–26](../../abbreviated/bitonic/inactive.md#L3) applies throughout. For $t\le.25$ use AQ. Otherwise [BA, 14–42, 46–118](../../abbreviated/bitonic/wider-reserve.md#L14) handles $q\le.35Y$ by the split at $d=4/3$, concavity in $x/z$ and the affine lower support of the ADO gain. This leaves $a=x/(2y)>.175$.
3. Along $y+z=r+Y$, $z$ decreases and $K(M,1)$ increases. Assign equality to copying. Fifth gains are $C^1$ at activation. At copying use continuity from [A, 67](../../abbreviated/common/README.md#L67). Both $\kappa(y-z)$ in [AQ, 5–18](../../abbreviated/bitonic/fullw.md#L5) and $k[(w-z/2)_+-(w-y/2)_+]$ in BP are antisymmetric. Integrating gives strict improvement to DADO.

## Local checks

For mass $q=zR$, $n=k/z$, $T=tz^2$, $W=w/z$, write $\partial=\partial_z-\partial_y$. Then
$$
z\partial(n,R,T,W)=(\nu-n,\eta-R,2T,-W),\quad
\nu=\partial k,\quad \eta=\partial q .
$$
Differentiating $z^2RhE(1-h/E)_+^2/16$ for $h=1\pm n$, $E=W(2\pm Tn(1\mp n))$ gives [AQ, 43–46](../../abbreviated/bitonic/fullw.md#L43) and [AF, 154–168](../../abbreviated/bitonic/halfw.md#L154). Keep the opening weight derivative separately. The [N, 82–84](../../abbreviated/bitonic/straddling.md#L82) baseline bound uses $(1-s)^{-2}\ge1+2s$, $s=i(4j-i)/[16(4-i)]$.

* **Small scale.** [AF, 169–190](../../abbreviated/bitonic/halfw.md#L169) uses $R(1-\nu)\le1.37v$. For $j=ty^2\le1/4$, $M_y=(1-ja^2)/[2(1-\delta)^2]$. Multiplying its $a,j$ derivatives by $2(1-\delta)^3$ gives $j(1-ja^3),a(1-a\delta)$. Thus $M_y\le480/841$ and $R(1-\nu)/v\le(33/32)^2+(480/841)(33/16)/4<1.37$. [Split endpoints, 27–37, 127–147](../../abbreviated/bitonic/split-endpoints.md#L27) require $x\ge z/2$, supplied by $x>w\ge z/2$ before extending $W$.
* **Large scale.** [BB, 56–142](../../abbreviated/bitonic/agreement-all.md#L56) gives the capped agreement bound. At $W\le.5$, use [BC, 41–95](../../abbreviated/bitonic/four-all.md#L41) for nonpositive split fifth sum and [BK, 83–97](../../abbreviated/bitonic/w-small-gains.md#L83) with [BL, 24–76](../../abbreviated/bitonic/w-small-all.md#L24) otherwise. Only the local $W$ bound enters. [BM, 24–52](../../abbreviated/bitonic/agree-fifth.md#L24) includes the opening weight. For $W\ge.5$, extend only the conditional split terms to $1$. Their positive reciprocal coefficients give convexity. [BN, 36–71](../../abbreviated/bitonic/endpoint-confirm.md#L36) and [BO, 21–63, 93–179](../../abbreviated/bitonic/endpoint-dissent.md#L21) sum to $3.87-.16t$. [BP, 62–90](../../abbreviated/bitonic/unrestricted.md#L62) closes both endpoints, using the local comparison at $W=.5,a\le.25$.

[Independent checker](reflect5.py) tests rank implications, derivative identities and endpoint slacks. For polynomial $P$ of degree $d$ on $[L,H]$ it tests coefficients of $(1+s)^d P((L+Hs)/(1+s))$, bisecting if needed and checking denominators separately. Intermediate inequalities and external inputs require separate analytic review.

Run `.venv/bin/python3 -B n7/audit/reflect5.py`. Passed 345 checks and 326 rational intervals, maximum bisection depth three.

