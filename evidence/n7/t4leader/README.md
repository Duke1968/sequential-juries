# Paying for the tie after two agreements and two dissents

Use units of $M=a_7$, $t=M^2$, and the notation
$$
 D(v,h)=2+tv(h-v),\quad K(v,h)=(h+v)/D(v,h),\quad
 P(v,h)=(h+v)D(v,h)/(4h),\quad g(h,v)=(h-v)_+^2/(4h).
$$
Take the fixed prefix $(x,y,z,1)$, and suffixes $A=(a,C,b)$,
$B=(b,C,a)$ and $E=(C,b,a)$ with $a<b\le1/2<C$.
For a history after four write $V$ for its conditional value in units
of $M$, and
$$
 U=\frac{V(B)-V(A)}{b-a},\qquad
 W=\frac{V(E)-V(A)}{C-a}.
$$
These are invariant under the unit change in the
[one-high suffix proof](../q4suffix/README.md).
If $r$ is the magnitude at $+--+$ and $r<a$, put
$$
 \lambda=\left(\frac{6(C-a)}{5(a-r)}-1\right)_+,\qquad S=U+\lambda W .
$$

**Claim.** If $x,y\le1/2<z$ and $\max(z,C)\ge8/13$, the combined
contribution to $S$ from $++-+$ and $++--$ is nonnegative.
This supplies the missing comparison for $J$ in the fixed-mixture
argument. The trailer and two opening-split ties retain their original
bounds, and the other leader histories have nonnegative $S$.
If $r$ is absent or $r\ge a$, the [conditional sorting result](../suffix/README.md#the-tied-case)
applies on all ties, including $J$.

## Conditioning on the first three ballots

Condition on $++-$ when present, and let $d$ be its magnitude.
At fourth dissent the history $++-+$ favors the 3–1 leader, with
magnitude $k=K(-d,1)$ and mass $p=P(-d,1)$. Fourth confirmation
gives tie $J=K(d,1)\ge1/2$, with mass $1-p$.
Both $W$ are nonnegative by conditional sorting. At $J$ both
$a,b$ copy. For $J\ge C$ all three copy. Otherwise let
$q=P(-J,C)$ and $s=K(-J,C)$. Only a dissent by $C$
leaves the last voter live. Thus
$$
 U(J)=-q\frac{g(b,s)-g(a,s)}{b-a}\ge -q/4 .
$$
The sign matters even though the first voter copies.
It suffices to prove $pS(k)\ge (1-p)q/4$ when $J<C$.

## Leader with $k<a$

This part applies for **every** $0\le d\le1/2$.
Put $s_h=K(-k,h)$, $p_h=P(-k,h)$ and
$$
 F(u,e)=g(C,u)+P(-u,C)g(e,K(-u,C)).
$$
Starting $(h,C,e)$ at the leader yields gain $g(h,k)+p_h F(s_h,e)$.
Indeed only a dissent by $h$ continues, and only a subsequent dissent
by $C$ reaches a tie. Let
$$
 P_*=\frac{k[2-t(k^2+ab)]}{4ab},\qquad
 K_*=\frac{2(1-tk^2)}{D(-k,a)D(-k,b)}.
$$
They equal $(p_b-p_a)/(b-a)$ and $(s_b-s_a)/(b-a)$.
For $u\in[s_a,s_b]$ the function $g(b,K(-u,C))$ is nondecreasing
and at most $b/4$. Hence
$$
 \partial_u F(u,b)\ge-H,\qquad
 H=\frac{C-s_a}{2C}+\frac{(2+tC^2)b}{16C}.
$$
Also $F(s_b,b)-F(s_b,a)\le(b-a)Z$ for
$$
 Z=P(-s_b,C)\frac{(1-K(-s_b,C)^2/b^2)_+}{4},
$$
using the increasing derivative in the last ability. Splitting the
difference of the two products at $p_aF(s_b,a)$ gives
$$
 U(k)\ge
 \frac{1-k^2/(ab)}4 + P_* g(C,s_b) - p_a(K_*H+Z).
$$
The active check proves that $p$ times this lower bound strictly
exceeds $(1-p)q/4$. In particular this case does not require a
lower bound on $\lambda$.

## Leader with $k\ge a$

Here $A$ stops immediately. Thus $U(k)\ge0$ and
$W(k)\ge(C-k)^2/[4C(C-a)]$. We obtain a lower bound on $r$ using
both opening outcomes. Write $v=K(x/2,y)$, $m=K(-x/2,y)$.
When the opening split is present and $X=x/2$,
$$
 v+m=\frac{4y(1-tX^2)}{4(1-tX^2)-t^2X^2(y^2-X^2)}
 \le120/239<126/250 .
$$
Indeed $t^2X^2(y^2-X^2)/(4(1-tX^2))\le1/240$.
Now $d=K(-v,z)\ge(z-v)/2$, and $m\le1/4$. Thus
$$
 K(m,z)\le (m+z)/2\le \min(5/8,d+63/250),\qquad
 r\ge r_*:=K(-\min(5/8,d+63/250),1).
$$
We also have $v\le3/8$, hence $d\ge1/16$;
if $C<8/13$ then $d\ge25/208$.

For $r_*<k$ put $\Delta=k-r_*$ and $u=C-k$. Since $r_*\le r<a\le k$,
$$
 \frac{\lambda}{C-a}
 \ge\frac6{5(a-r)}-\frac1{C-a}
 \ge\frac6{5\Delta}-\frac1u .
$$
Therefore the required bound follows from
$$
 p u(6u-5\Delta)>20C\Delta\cdot(1-p)q/4 .
$$
The copy check verifies this strict inequality. Equality at $k=a$
is included here.

## Replay

Run `sh n7/t4leader/run.sh`. The [verifier](verify.cpp)
uses outward intervals of unit $2^{-24}$ from
[the exchange arithmetic](../first_d_below/verify.cpp), with trapped
signed overflow. Bisect a longest weighted side of $(d,t,C,a,b)$
with weights $(7,2,5,5,5)$ and shared midpoint. Initially $t\in[0,1]$,
$C\in[1/2,1]$, $d\le1/2$. Intersect with $J\le C$. For the active
check take $d\ge0$ and $1/4\le a\le b\le1/2$, imposing $a\ge k$.
The lower endpoint follows from $k\ge1/4$. The copy check takes
$d\ge1/16$ with the additional disjunction $C\ge8/13$ or $d\ge25/208$,
and does not use the last two coordinates. Guards cause failure.

| Leader | Visits | Leaves including discarded boxes | Maximum depth |
|---|---:|---:|---:|
| $k\ge a$ | 681 | 341 | 17 |
| $k<a$ | 2,713 | 1,357 | 14 |
