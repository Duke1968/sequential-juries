# Maximum fourth, the remaining two suffix cases

**Verified, including both new traversals.** No defect found.
[final_three](../positions/final_three.md) 3–20 uses
[sorting](suffix_base.md), [spacing](suffix_all.md),
[moments](moment.md) and [prefix mass inequalities](half_open.md).
See [q4_suffix](q4_suffix.md) for the $2b_0\le M$ case.
The other two cases require no position theorem. The high case
uses only the active inequality of t4leader and has its own traversal.

## Common comparison

Last-pair sorting sends $abc,bac,cab$ to $acb,bca,cba$
respectively, strictly if the sixth voter observes somewhere.
In units of the largest suffix ability $c_0$ put
$a=a_0/c_0,b=b_0/c_0,k=M/c_0,t=c_0^2,T=M^2$ and
$A=a1b,B=b1a,E=1ba$. For conditional reliability $V$ in those
units write
$$
 U=(V(B)-V(A))/(b-a),\quad W=(V(E)-V(A))/(1-a),\quad
 S_l=U+\lambda_l W,\quad
 \lambda_l=[5(1-a)/(4(a-l))-1]_+.
$$
A positive average for one common $l<a$ implies some fixed rival
wins. If $a$ always copies, descending suffices. Otherwise spacing
removes $15(b-a)\ge8(1-a)$, including equality. On informative
ties $U>0$. On aligned 3–1 histories $U,W\ge0$, and on trailer
or copying ties $W\ge0$.

Histories $h,r,R,J$ mean $+++-,+--+,+-+-,++--$ respectively.
The fourth voter always acts. In $M$ units confirmation after
three votes reaches at most $7/8$ and after an opening split
at most $3/4$. Dissent magnitude decreases in incoming magnitude,
so in suffix units $h\le r\le R\le k/2\le J$. Omit absent paths.
$h$ always exists, and if $r$ is absent so is $R$. The prefix-only
proof [paths](../suffix_half/paths.md) 28–43 gives
$p_h\ge p_r\ge p_R$. The stronger condition $J\ge1$ is unavailable.
From the two maxima, $T\ge t$ and $k>1$,
$$
 h\ge(1/16)/(1-105t/128),\quad r,R\ge(1/8)/(1-21t/32).
$$
The latter bound holds for $J$ since $J\ge1/2$.
Also $th^2\le1/4$ and $tJ^2\le4/9$ by
$c_0J\le3M/(4+M^2/2)\le2/3$.

## Shared secants and rounding

[suffix_ordered](../suffix_ordered/verify.cpp) 9–59 carries
endpoint intervals and the divided difference. For $f/g$ use
$([f]-(f/g)_{\rm old}[g])/g_{\rm new}$ with positive denominators.
For $[f_+^2]$ multiply $[f]$ by the sum of positive endpoint parts,
including zero in this factor when clipping is possible. Signed floor
uses negative remainders, ceiling negates floor, products take all
corners or the two nonnegative extremes. The capped ratio computes
the minimum with 1, avoiding singular boundary divisions. Physical
denominators are positive. Both replays use $2^{-24}$ rounding
and signed 64-bit overflow traps. The leader uses equivalent
primitives and monotone corners [first_d_below](../first_d_below/verify.cpp)
6–54. Splits share endpoints. Counter or resolution exhaustion fails.

* Trailer, [joint.cpp](../eight7middle/joint.cpp) 18–46 and
  [trailer.cpp](../strong_suffix/trailer.cpp) 10–43.
  Set $u=(a-h)/(1-h),v=(b-h)/(1-h)$. The script expands the
  two-confirmation mass and terminal positive square in
  [q4credit/joint](../q4credit/joint.md) 62–105 independently.
  The terminal bonus of $A$ is covered by the gain after initial
  unit confirmation in $E$, by two-vote probability sorting and
  monotone confirmation. Thus the correction
  $[5/4-u/(1-u)]_+[-R(u)]_+$ to the secant is valid for all
  $t$, with $R$ the rational function in that link. Dropping the
  correction on boxes crossing $5/9$ is safe. The second evaluation
  uses $v[R]+\max(R(u),\eta R(u))$ plus the terminal secant,
  $\eta=\min(1,u/(1-u)-1/4)$. The only ambiguous coefficient
  of $[R]$ after removing $(1-h)^2$ is bounded below by
  $2-5th^2+7t^2h^4>0$. This justifies clipping it and bounding
  $v/(h+(1-h)v)$ at least $v$ and greatest $h$. A wide-box
  sentinel cannot pass. The supplemental [split.cpp](../eight7middle/split.cpp)
  9–25 uses only the first form, taking the bonus when
  $a<K_1(h)$ and $R(u)<0$ throughout.
* Tie, [split.cpp](../eight7middle/split.cpp) 41–77 and
  [tie.cpp](../strong_suffix/tie.cpp) 7–46.
  Set $u=(a-l)/(1-l),v=(b-a)/(1-a),w=[5(1-u)/4-u]_+=u\lambda_l$.
  Relative to the unit voter the two-vote gain of $d,1$ is
  $(d^2-l^2)(1-tl^2)^2/[4D_d(l)D_d(-l)]$,
  $D_d(l)=2+tl(d-l)$. Add on both first outcomes $j$ the
  final gain following unit dissent
  $(1-j)[eD_1(-j)-1+j]_+^2/[16eD_1(-j)]$. The code differences
  products with new probabilities and old child values. For $W$
  first omit the nonnegative extras for $E$, then restore both
  dissent paths and the confirmation gain as in
  [bounds](../q4suffix/bounds.md) 26–39. When $w=0$ use
  $U$ alone. Otherwise subdivide for upper endpoint $u=1$.
* For $a_U>7/8$ the direct descending secant
  [lines 62–96](../suffix_ordered/verify.cpp) is used only for
  $a_L\ge1/2$. A second dissent leaves at most $1/2$,
  hence terminal activity or its limit. Unit dissent gives at
  most $1/2<b$. On unit confirmation clip the remaining slack
  at zero. Its normalized slope floor is
  $-(1-K_a(l))/(1-a)=-1-u(1+tla)/[(1-u)D_a(l)]$.
  The supplemental guard subdivides for $t_U>7/16,b_U>15/16$
  jointly, and the high tie guard for $D_1(-j)_L<1/4$.

## One weak and two high

[eight7middle](../eight7middle/README.md) 3–37,89–118 assumes
$a\le k/2<b$. If $r$ is absent or $r\ge a$, all ties copy
at $a$ and conditional sorting suffices. Otherwise $h\le r<a$.
Write $G(l)=(1-l)C(l)$ with heights $1000C=80,61,58,55,48,38,20,0$
starting at $1,3,6,7,8,9,10,11$ sixteenths. Closed slabs use
left heights. The adjacent slab verifies each lower step value.

For $a\le J<1$, forcing $b$ to copy in $B$ gives a lower bound
even if $J<b$. Indeed the subsequent value at $v$ is, up to a
constant, $(1+v^2)/4+P_1(-v)g(a,K_1(-v))$.
Use $g(a,s)=\max_{0\le z\le1}\{az(2-z)/4-zs/2\}$.
Supports have curvature $1/2-z/4+3tvaz(2-z)/8$ and slope
at least $v/2-3a/16$ for $v\ge a$. Jensen applies since mean
magnitude is at least $J$. Thus for $Y=K_1(-J),p=P_1(-J)$,
$U(J)\ge-p[g(b,Y)-g(a,Y)]/(b-a)$.
Extra observation after successive dissents in $E$ gives
$W(J)\ge pP_b(-Y)g(a,K_b(-Y))/(1-a)$ when $Y<b$.
Otherwise both differences are nonnegative.

[Joint](../eight7middle/joint.cpp) 51–105,107–123.
For magnitude $V$ after opening agreement in $M$ units, third
confirmation and dissent yield $s,q$ with $V<z$ for third ability
$z$. Take $H=K_1(-s)$ in these units, $h=kH,J=kK_1(q)$.
By [q4_suffix](q4_suffix.md) 54–59,
$V\ge\max(s-q,(2s-1)_+/(1-Ts(1-s)))$ and
$$
 p_J/p_h\le(q/s)
 \left(\frac{1-TVs}{1+TV(s-V)}\right)^2
 \frac{(1+q)D_1(q)}{(1-s)D_1(-s)}
$$
using $z\ge2s-V$. The fraction in parentheses decreases with
$V,s,T$ for $V\le s$. Both lower-end substitutions for $V$
are at most $s_L$. The cut $J\le1$ bounds $k$ from above.
The new restriction $u\le k(1/2-H)/(1-h)\le v$ in trailer
coordinates bounds $k$ below and above by $x/(1/2-(1-x)H)$ at
$x=u,v$. Both arguments increase the ratio. Guards skip singular
limits. The cut $a\ge k/[8(1-21T/32)]$ follows from $r<a$.
There is no $b\le J$ cut.

Set $D=D_b(-Y)$ and
$P_*=\min(1,\lambda_h[aD-b+Y]_+^2/[8aD(1-a)])$.
Convexity of gain in ability gives a loss at most
$p(1-Z)(1+Z-2P_*)_+/4$ for $Z=\min(1,Y/b)$.
The constrained quadratic peaks at $\max(P_*,Z_L)$.
Lowering either parameter weakens the bound. Use
$(1-J)/(1-h)\le1-u$ since $J\ge a$. This certifies
$p_h S_h(h)+p_J\min(0,S_h(J))>p_h G(h)$.
If $J$ is absent or at least one, use the ordinary trailer bound.

For **physical** $b_0\le1/2$, [q4credit/tie](../q4credit/tie.cpp)
selects the $5/4$ macros in [q4suffix](../q4suffix/verify.cpp)
2–15,86–130. Its physical truncation is $tb^2\le1/4$.
Above that seam [split.cpp](../eight7middle/split.cpp) 27–39,79–125
retains $ta^2\le1/4\le tb^2$. The six bins for copying $R$
use $s_j=j(1-a)/12$. At dissent magnitude $s\in[s_j,b)$,
$$
 aD_b(-s)-b+s=2a-b+s(1-2tab)+tas(b-s)
 \ge2a-b+s_j[1-2tab]_+
$$
since $tab=a_0b_0\le1/2$. Use the same quadratic with $D\le2$
and $p\le\min(s,(1-a)/2)\le(j+1)(1-a)/12$ in bin $j$.
This gives the code's loss $L(r)$. The tie test proves
$S_l(l)+G(l)>\max(G(l)/2,L(l))$. Use $S_r$ throughout.
This can only improve the trailer and copying $J$ bounds.
An informative $R$ interpolates between $U(R)>0$ and $S_R(R)$.
A copying $R$ costs at most $L(r)$. Since $G$ decreases and
$p_R\le p_r\le p_h$, both split losses are covered strictly.

## All three high

[strong_suffix](../strong_suffix/README.md) 3–40 assumes $k/2<a$,
so $h$ and all existing split ties are informative. Now set
$G(l)=0$ for $l\ge1/2$. Use $S_r$ if present, else $S_h$.
The trailer earns strictly over $G(h)$ and each informative split
tie loses less than $G(l)/2$ by interpolation. A present $J<a$
contributes positively since $J\ge1/2$. The high tie shortcut for
zero coefficient there uses strict $U>0$. At $J\ge1$ all copy.

For $a\le J<1$ use the different history $++-+$ to pay the loss.
In $M$ units take $d$ after $++-$, $A=a_0/M,B=b_0/M,C=c_0/M$,
$\ell=K_1(-d)$, $p=P_1(-d),J_*=K_1(d),q=P_C(-J_*)$.
The copying bound gives $U(J)\ge-q/4$. Here $d\le1/2$,
$\ell\le1/2<A\le J_*<C$. For $s_x=K_x(-\ell),p_x=P_x(-\ell)$
the leader gains are $g(x,\ell)+p_x F(s_x,e)$,
$F(s,e)=g(C,s)+P_C(-s)g(e,K_C(-s))$.
On $[s_A,s_B]$ the last gain is nondecreasing in $s$ and at
most $B/4$, so $-F_s\le(C-s_A)/(2C)+(2+TC^2)B/(16C)$.
The cost in last ability per unit is bounded by
$P_C(-s_B)[1-(K_C(-s_B)/B)^2]_+/4$.
Differencing at $p_A F(s_B,A)$ gives
[leader.cpp](../strong_suffix/leader.cpp) 18–26. Lines 5–17,28–44
cover $d,T,C,A,B$ with lower bounds $0,0,1/2,1/4,1/2$ and
upper bounds $1/2,1,1,3/4,1$. The $3/4$ follows from $J_*$.
The successful test is $pU(\ell)>(1-p)q/4$. Both $W$ values
are nonnegative. This proves the common mixture inequality.

## Replay

`.venv/bin/python3 -B n7/audit/final_three.py --source --replay tmp/n7/independent_audit/full01`
passed 20 identities, 299 rational profiles, 31 cases $J=a$, eight
$J=b$, 153 trailer bounds and 327 point-box acceptances.
Direct likelihoods also confirm both single-rival obstructions
and the opening-reversal example. These diagnostics complement
the fresh uniform traversals.

| Traversal | Visits | Accepted | Depth |
|---|---:|---:|---:|
| Middle, supplemental trailer | 604722 | 295070 | 29 |
| Middle, supplemental tie | 17986391 | 8991647 | 29 |
| Middle, joint | 119321758 | 58189025 | 48 |
| High, leader | 19331 | 9666 | 23 |
| High, trailer | 345932 | 172031 | 21 |
| High, tie | 35827664 | 17913486 | 30 |

Both drivers passed hash, exit and log checks including all 14
joint slabs and five additional records. Joint axes
$(s,q,k,T,u,v)$ use 14 sixteenths through $7/8$, $q\le1/2$,
$1\le k\le2$ and weights $(6,2,4,2,5,5)$. Trailer and tie
slabs start at $2/32,4/32$ and end at 1. Their weights are
$(4,3,2,6)$ and $(7,7,4,1)$ with last weight 2 on high ties.
The leader uses $(7,2,5,5,5)$. The separate
[q4_suffix verifier](q4_suffix.py) also confirmed 14 q4credit
joint slabs, two q4credit tie records and two t4leader records.
