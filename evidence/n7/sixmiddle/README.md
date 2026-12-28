# An active third vote with no lower bound on the first ability

Use the [six-observation notation](../sixsort/README.md) with $C\ge2$, $tC^2<1$ and $0<d<c\le1$. **Theorem.** Suppose
$$
 0<x<y\le1,\qquad y\ge11/20,\qquad K_t(x/2,y)\le z<y.
$$
Replacing $x,y,z,C,c,d$ by $x,z,y,C,c,d$ strictly improves correctness. Thus the initial order cannot be optimal. No sorting of the new opening pair is needed for this exclusion.

## Elasticity of the unanimous continuation

Use $H_i,D,k,r,n$ and $J_i$ from the [tail bounds](../sixsort/tails.md). Wherever $0<u\le7/8$ and $r<1$, the derivative formula there and $-J_0'\ge7J_0/[4(1-r)]$ imply
$$
 \frac{uH_0'(u)}{H_0(u)}
 \ge \frac74\frac{u(1-n)}{cD-C+u}-\frac{u(1+n)}{C-u}.
$$
Put $X=u/C$ and $S=tC^2$. Then $D=2-SX(1+X)$,
$n=S(1-X)(1+2X)/D\le(1+2X)/(2+X)$ by increasing $S$ to one, and $cD-C+u\le u[1-S(1+X)/2]$ since $c\le C/2$. Moreover
$$
 (1-n)(2+X)D-[2-S(1+X)]D=X(1-S)[2+S(1+X)^2]\ge0.
$$
Consequently the first ratio after $7/4$ is at least $2/(2+X)$. Using $X\le u/2$ gives
$$
 \frac{uH_0'(u)}{H_0(u)}\ge
 \frac{2-3u}{2-u}+\frac{3}{4+u}=:\phi(u).
$$
This function decreases and is concave through $7/8$ by differentiation. Thus $\phi(u)\ge2(1-y)=:\gamma$ for $u\le7y/8$, by checking $\phi(7y/8)$ at $y=1/2,1$. The ratio $H_0(u)/u^\gamma$ is nondecreasing, including across inactive pieces by continuity. For $0<a_0<a\le7/8$, concavity of $s^\gamma$ gives
$$
 H_0(ya)-H_0(ya_0)\ge\gamma\frac{a-a_0}{a}H_0(ya). \tag{1}
$$

## Exchange

Set $v=x/(2y)$, $w=z/y$, $T=ty^2$ and use $K,P$ with parameter $T$ for the two middle ballots. Thus $0<v<1/2$, $1/2<K(v,1)\le w<1$, and $0\le T\le1/4$. We use the [active exchange estimates](../sixsort/middle.md) which come from the [full-box identities](../topfive/middle.md) and [integer checks](../sixsort/verify.py) on these ranges. At $w=K(v,1)$ use the active expressions, with zero probability of dissent after agreement. The strict moment bound holds there by the same positive coefficients.

* All four final magnitudes increase, matching the sign of vote two and whether vote three confirms or dissents. In $W$ the moment gain divided by $y^2-z^2$ exceeds $.06(1-1.5T)$.
* On either sign of vote two, the old minus new probability of that sign followed by confirmation is in $[0,\Delta]$ where $\Delta=(1-w^2)/(8w)$. The total probability of opening agreement increases by at most $4v\Delta/(1+w)$.
* First change magnitudes at the old probabilities. The only possible loss is on split-confirmation, at most $(y-z)/256$ and only if $t>1/5$. This follows as in the cited exchange since the old split mass is at most $1/2$ and the magnitude increases by at most $(y-z)/2$ in the original units. Dividing by $y^2-z^2$ gives a bound $5t/[256y(1+w)]$.

Then change probabilities at the new magnitudes. All subsequent losses are given after division by $y^2-z^2$.

**Opening agreement.** The dissent probability increases, hence contributes no loss. For confirmation put
$$
 a_0=K(K(v,1),w),\quad a=K(K(v,w),1)\le A=(2+w+v)/4,
 \qquad p_a=\frac{1+v}4\left(1+\frac{16(1+v)}{33w}\right).
$$
The old joint probability is at least $p_a$ because $K(v,1)\ge16(1+v)/33$ and $P(r,b)\ge(1+r/b)/2$ for $0\le r\le b$.

We have $a-a_0\ge(1-w)(1/4-T/2)$. Indeed integrate the derivative of $K(K(v,1),h)-K(K(v,h),1)$ from $w$ to one. For $0\le r\le h\le1$, $r\le3/4$, the [posterior derivatives](../topfive/middle.md) give
$$
 1/2-13T/32\le\frac{2(1-9T/16)}{(2+T/4)^2}\le K_b(r,h)\le1/2,
 \qquad K_v(r,1)\le1/2+11T/64 .
$$
For the last estimate subtract $1/2$, obtaining numerator $T(3r^2-1)-T^2r^2(1-r)^2/2$ over $D(r,1)^2\ge4$. These bounds imply the claimed difference.

Credit the gain (1) against the loss of at most $\Delta H_0(ya)$ before normalization. Using the upper bound on $H_0$, monotonicity of $a^2(1-ya/2)$, and $(1-2t)(1/4-T/2)\ge m:=1/4-(1+y^2)t/2$, the resulting net loss is at most $\max(0,L)$ where
$$
 L=\left(\frac{1-2t}{8w}-\frac{p_a\gamma m}{(1+w)A}\right)
      \frac{5A^2}{16}(1-yA/2).
$$

**Opening split.** Put $r_*=K(-v,w)$, $b=K(r_*,1)$, $e=K(-r_*,1)$. The probability loss before normalization is at most
$$
 \Delta\left[(H_2(yb)-H_2(ye))_++\frac{4v}{1+w}H_2(ye)\right].
$$
This follows by using the split-dissent value as baseline. We have $0\le b-e\le r_*$ since $K(r_*,1)\le(1+r_*)/2$ and $K(-r_*,1)\ge(1-r_*)/2$. Also $(w-v)/2\le r_*\le w/2$ by the formula and monotonicity of $K$. Both reciprocal denominators of $r_*$ and $e$ are at most $1/(2-3T/4)\le.5+.21T$ by convexity. Hence
$$
 b-e\le(w-v)(.5+.21T),\qquad
 (1-2t)e\le(1-(w-v)/2)(.5-.79t).
$$
Use $b\le3/4$, $H_2'\le.27$ and the linear upper bound on $H_2$. The normalized loss is at most
$$
 M=\frac{.27(w-v)(.5+.21T)+\dfrac{4v}{1+w}\dfrac{25}{96}(1-(w-v)/2)(.5-.79t)}{8wy}.
$$

## Four global sign checks

For $j=0,1$ the remaining margin
$$
 .06(1-1.5T)-\frac{5t}{256y(1+w)}-M-jL
$$
is affine in $t$. At $t=0,1/4$ substitute $w=l+(1-l)h$, $l=16(1+v)/33$. This covers every admissible $w$. The denominators contain only positive constants and positive factors $y,w,1+w$ after cancelling $A$. For the numerator on $[0,1/2]\times[0,1]\times[11/20,1]$ in $v,h,y$, use the [box substitution](../topfive/middle.md) on each axis. Explicitly, on $[a/d,b/d]$ replace every degree-$i$ monomial by $(a+bq)^i[d(1+q)]^{N-i}$ for the degree $N$ in that axis. The resulting coefficients including all endpoint terms are strictly positive. In order $(t,j)=(0,0),(0,1),(1/4,0),(1/4,1)$ their counts are $18,100,36,150$. This proves strict improvement.

Run `python3 n7/sixmiddle/verify.py` with SymPy for these exact coefficient tests, in addition to the cited sixsort checks. The independent rational profiles in [check.py](check.py) are diagnostics.
