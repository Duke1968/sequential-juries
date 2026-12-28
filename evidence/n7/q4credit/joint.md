# Joint estimate for the two opening-agreement histories

Consider the suffixes $A=a1b$, $B=b1a$, $E=1ba$ in units of the strongest
unused ability $c_0$. Let $a=a_0/c_0$, $b=b_0/c_0$, $t=c_0^2$, $k=M/c_0$,
$T=M^2=tk^2$, with $0<a<b<1$, $2b\le k$ and $15(b-a)<8(1-a)$.
Write $V$ for conditional correctness divided by $c_0$ and
$$
 U=\frac{V(B)-V(A)}{b-a},\quad W=\frac{V(E)-V(A)}{1-a},
 \qquad \lambda_l=\left(\frac{5(1-a)}{4(a-l)}-1\right)_+.
$$
Suppose the trailer history $h$ and the opening-agreement tie $J$ both
exist, $J<1$ and the smaller opening-disagreement tie satisfies $r<a$.
For $S_l=U+\lambda_l W$ the estimate is
$$
 S_h(h)+\frac{p_J}{p_h}\min(0,S_h(J))>(1-h)C(h).
 \tag{1}
$$
Here $p$ denotes history mass. Both $W(h),W(J)$ are nonnegative by
[conditional sorting](../suffix/README.md), so (1) also holds for
the common weight $\lambda_r\ge\lambda_h$. The heights of $1000C$
are $80,61,58,55,48,38,20,0$, starting at
$1/16,3/16,6/16,7/16,8/16,9/16,10/16,11/16$ respectively.

## History geometry

For this paragraph work in units of $M$ with
$$
 D(V,z)=2+TV(z-V),\quad K(V,z)=(z+V)/D(V,z),\quad
 P(V,z)=(z+V)D(V,z)/(4z).
$$
Let $V$ now denote the magnitude after opening agreement, $z$ the third
ability, and $s=K(V,z),q=K(-V,z)$. The existence of $J$ ensures $V<z$.
Here $V\le3/4$ even if vote two copies. Thus $s\le K(3/4,1)\le7/8$,
$q\le\min(s,1/2)$. The magnitudes in units of $c_0$ are
$$
 H=K(-s,1),\qquad h=kH,\qquad J=kK(q,1)\ge k/2\ge b.
$$
Since $s\le(z+V)/2$ and $q\ge(z-V)/2$, we have $V\ge s-q$.
Also $s\le K(V,1)$ and $V\le s$ give
$$
 V\ge V_*=\max\left(s-q,\frac{(2s-1)_+}{1-Ts(1-s)}\right).
$$
Use the second term alone to tighten the upper bound on $q$ by
$K(-V_*,1)$ with that replacement. Cancellation gives
$$
 \frac{p_J}{p_h}
 =\frac{q}{s}\left(\frac{D(-V,z)}{D(V,z)}\right)^2
   \frac{(1+q)D(q,1)}{(1-s)D(-s,1)} .
$$
The denominator ratio inside the square decreases with $z$. Substitute
$z=2s-V$ as a lower bound on $z$. The resulting ratio
$$
 F(V)=\frac{1-TVs}{1+TV(s-V)}
$$
decreases on $[0,s]$ since its derivative has numerator
$-T(2s-2V+TsV^2)$. For fixed $V$ it decreases in $s$ and $T$.
Use lower endpoints of $V_*,s,T$ in $F$. In particular this does not
require any ordering between the two history masses.

## Trailer contribution

Return to units of $c_0$, replacing $T$ by $t$ in the posterior formulas.
Set $w=1-h$, $u=(a-h)/w$, $v=(b-h)/w$.
Use the [trailer expansion](../thirdlast/README.md#4-the-two-31-histories)
with $f(y,z)=yR(y)+G(y,z)$, where $G$ is the positive-part-square term
there. The gain of suffix $x1b$ at $x=a$ over choosing the leader is
$Q(h)+w^2 f(u,v)$ with $Q(x)=P(h,x)(1+K(h,x))^2/4$.
The gain for $E$ is at least $Q(h)+P(h,1)g(b,K(h,1))$,
where $g(b,s)=(b-s)_+^2/(4b)$. This latter bonus is at least
$w^2G(u,v)$, since the [two-vote lemma](../suffix/README.md) gives
$$
 P(h,a)P(K(h,a),1)\le P(h,1)P(K(h,1),a)\le P(h,1)
$$
and $K(K(h,a),1)\ge K(h,1)$. Extend $P$ by copying as necessary.
Thus $V(E)-V(A)\ge w^2u(-R(u))_+$, including when $a\ge K(h,1)$.
With $[G]=(G(v,u)-G(u,v))/(v-u)$ and $[R]=(R(v)-R(u))/(v-u)$, obtain
$$
 \frac{S_h(h)}w\ge
 \frac{vR(v)-uR(u)}{v-u}+[G]
 +\left(\frac54-\frac{u}{1-u}\right)_+(-R(u))_+.
 \tag{2}
$$
The verifier also bounds (2) in the form
$v[R]+\max(R(u),\ell R(u))+[G]$, where
$\ell=\min(1,1-5/4+u/(1-u))$.

For its divided difference, write
$$
 D_y=(h+wy)(2+thwy)=z_0+z_1 y+z_2y^2,\quad
 R(y)=\frac{Ny^2+B_1y-B_0}{16D_y},
$$
$$
 N=(1+th)^2w,\quad B_1=2(h^3t(t-2)+3h+2),\quad
 B_0=4(1+h)(1-th^2).
$$
Then
$$
 16D_uD_v[R]=z_0(N(u+v)+B_1)+z_1 B_0+z_2 B_0(u+v)
                 +(z_1N-z_2B_1)uv.
$$
All terms are nonnegative. Indeed the last coefficient divided by $w^2$
is $2-5th^2+2t^2h^2+2t^2h^3+4t^2h^4-t^3h^4\ge 2-5th^2+7t^2h^4>0$.
In $v[R]$ use the lower bound for $v/(h+wv)$ at the least $v$
and largest $h$. The other terms use the ordinary
[secant rules](../thirdlast/README.md#5-reproducing-the-two-certificates).

## Tie loss

Both smaller voters would copy first at $J$. Put $Y=K(-J,1)$,
$p=P(-J,1)$. If $Y\ge b$ all three suffixes have the same value.
Otherwise, unit dissent gives
$$
 U(J)=p\,\frac{g(a,Y)-g(b,Y)}{b-a},\qquad
 W(J)=\frac{p(b-Y)(aD-b+Y)_+^2}{16abD(1-a)},
 \qquad D=2-tY(b+Y).
$$
Indeed the last expression is $pP(-Y,b)g(a,K(-Y,b))/(1-a)$.
By the increasing derivative of $g$ in the ability, with
$Z=\min(1,Y/b)$ and
$P_*=\min(1,\lambda_h(aD-b+Y)_+^2/(8aD(1-a)))$,
$$
 -\min(0,S_h(J))\le p(1-Z)(1+Z-2P_*)_+/4 .
$$
For an upper bound use the lower endpoint of $P_*$ and maximize
the quadratic over $Z\in[Z_L,1]$ at $\max(Z_L,P_{*,L})$.
Use $(1-J)/w\le1-v$ in $p/w$. This controls the possible negative
term explicitly. An [exact example](../q4suffix/obstruction.py)
demonstrates the danger of omitting this tie.

## Verification

[The verifier](joint.cpp) bisects $(s,q,k,T,u,v)$ with weights
$(6,2,4,2,5,5)$. The initial box is
$[0,7/8]\times[0,1/2]\times[1,2]\times[0,1]^3$ split into
fourteen closed sixteenths in $s$. Intersect with $q\le s$,
$J\le1$, $u\le v\le u+8(1-u)/15$ and
$$
 k\ge\frac{v}{1/2-(1-v)H},\quad
 v\le\frac{k(1/2-H)}{1-h},\quad
 \frac{k/8}{1-21T/32}\le a\le b\le k/2 .
$$
The first two follow by solving $b=h+(1-h)v\le k/2$.
The first fraction increases in $v,H$. The third uses $r<a$
and the bound $3/4$ before the strongest on the split branch.
At any indeterminate endpoint of a clipped ratio the true interior
ratio is bounded by the corresponding one-sided interval rules.
The test needs a strict lower bound in (1), with the same credit
function as the tie check. Boxes spanning a step use the higher
left-hand credit.

Run `sh n7/q4credit/joint.sh` from the root. An optional slab index from
0 through 13 selects one interval. The $2^{-24}$ outward integer
calculation with signed overflow traps used 22,969,144 visits and
11,299,382 accepted boxes, with maximum depth 41. Limits abort on
unresolved boxes. The [separate likelihood test](joint_check.py)
checked 180 exact profiles, including 148 negative tie terms and 127
profiles with at least two high voters among the first three.
