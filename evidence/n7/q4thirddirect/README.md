# Moving the strongest to fourth against a weakest-first suffix

Normalize by $M=a_7$ and put $t=M^2$. Consider
$$
 A=(x,y,1,w,a,c,b),\qquad E=(x,s,h,1,c,b,a),
 \qquad s=\min(y,w),\quad h=\max(y,w),
$$
with $x\le1/2<y,w$ and $0<a<b<c\le1/2$.
Assume $w\le7/8$ and either $w\le27/32$ or $y-w\ge1/32$.

**Claim.** If $a$ is informative on any live history, $A$ cannot maximize.
The [fixed-prefix result](../q4thirda/README.md) handles the complementary region.

## Necessary conditions

Use the [position bound](../third_halves/README.md) and
[suffix necessity](../suffix_all/README.md). An optimum requires
$\max(y,w)>2/3$, $15b<7a+8c$, and a live tie with magnitude below $a$.
Let $q=x/2$ and use
$$
 D(v,d)=2+tv(d-v),\qquad
 K(v,d)=\frac{d+v}{D(v,d)},\qquad
 P(v,d)=\frac{(d+v)D(v,d)}{4d}.
$$
At magnitude $v<d$, confirmation and dissent use arguments $v,-v$.
At $v\ge d$ the voter copies and preserves the magnitude.

Put $m=K(-q,y)$, $u=K(m,1)$ and $v=K(-m,1)$.
After an opening split the ties arise by dissent from $u$ or $v$ at
ballot four. Since $v\le1/2<w$, the smallest tied magnitude is
$$
 r=\begin{cases}K(-u,w)& w>u,\\ K(-v,w)& w\le u.\end{cases}
$$
Indeed the remaining possible tie, after opening agreement, needs
confirmation by $w$, leaving at least $w/2$. Thus $a>r$ is necessary.
Use the second branch only if the entire box has $w\le u$, and otherwise
use zero as the lower bound when $w=u$ is possible.

## Cancelling the common leading terms

Score in units of $(\rho-1/2)/M$. Write $H_d(V)$ for expected squared
magnitude after an active voter $d$ with squared input $V$.
The [moment identity](../moment/README.md) gives
$$
 H_d(V)=\tfrac14(3V+d^2-t I_d(V)),\qquad
 I_d(V)=V(d^2-V)\left(1-\frac{t(d^2-V)}{4-tVk}\right),
 \qquad k=\frac{t(d^2-V)}{1-tV}\in[0,1].
$$
In the parenthesis substitute $k=1$ for a lower bound and $k=0$
for an upper bound. Write $V_i=K(\pm q,i)^2$ with probabilities
$P(\pm q,i)$. For $(i,j)=(y,1)$ or $(s,h)$, the first three voters
are active and
$$
 \Psi(i,j)=\mathbb E H_j(V_i)
 =\frac{4j^2+3i^2+9q^2}{16}-\frac t4 C(i,j),
 \qquad C(i,j)=\tfrac34 I_i(q^2)+\mathbb E I_j(V_i).
$$

Let $Z$ denote magnitude after $(x,y,1)$ and $B=\mathbb E(Z-w)_+^2$.
Only confirmation by the strongest contributes to $B$, since dissent
leaves at most $1/2$. The four-vote values, taking the public favorite
if still undecided, are
$$
 A_4=\frac{w^2+\Psi(y,1)-B}{4w},\qquad
 E_4=\frac{1+\Psi(s,h)}4 .
$$
Subtraction gives the expression used by the verifier:
$$
\begin{aligned}
64w(E_4-A_4)
 &= (1-w)(12w-4-4w^2-9q^2)\\
 &\quad-3(1-w)y^2+w(y^2-w^2)_+\\
 &\quad+4t[C(y,1)-wC(s,h)]+16B .
\end{aligned}
$$
The first line decreases in $q$ and is concave in $w$. The second line
increases in $w$. At its lower $w$ endpoint, minimize in $y$ by taking
the upper endpoint if $w\le3/4$, otherwise projecting $w$ onto the $y$
interval. All other terms use outward intervals.

## Additional bound when $y\ge w$

Insert $w$ before $y$ in $(x,y,1)$. The increase in expected squared
magnitude before voter $1$ is at least
$$
 H_y(H_w(q^2))-H_y(q^2)\ \ge\
 L\left(H_y'(0)+\frac{9t}{64}(2q^2+L)\right),\qquad
 L=\tfrac14(w^2-q^2)(1-tq^2).
$$
Indeed $H_w(q^2)-q^2\ge L$. Jensen and integration of
$H_y''\ge9t/32$ give the bound. In the
[curvature formula](../moment/README.md) use
$k^3+16-8k+4tV(1-k)\ge9$ and $(4-ktV)^3\le64$.
Here $H_y'(0)=(12-4ty^2+t^2y^4)/16$.
Divide by four and subtract the old fourth gain
$\mathbb E(w-Z)_+^2/(4w)$ for another lower bound on $E_4-A_4$.

## Stopped tails and replay

After four ballots let $m$ be the favorite's signed lead.
For $m=2,-2,0$, respectively, the fifth ballot must dissent, confirm,
or take either sign to keep the vote live. Ballot six must confirm
for $m=\pm2$ and dissent for $m=0$ to allow ballot seven.
Add each live gain $(d-v)_+^2/(4d)$ with its path probability.
The upper bound also takes the minimum with the
[unstopped bound](../early_two/README.md). At each probability interval
take the endpoint favoring the desired bound on the weighted sum.
Thus the comparison includes all copying and stopping thresholds.

Run `sh n7/q4thirddirect/run.sh`. The [verifier](verify.cpp) uses signed overflow traps
and outward integer arithmetic in units of $2^{-26}$. Start with
$x,a,c,b\in[0,1/2]$, $y\in[1/2,1]$, $t\in[0,1]$ and the chart bounds
below. Retain the necessary restrictions above, sharing endpoints.
Bisect unresolved boxes in $(x,y,w,a,c,b,t)$ using weights
$(3,5,6,4,3,2,1)$. Every accepted box proves $E$ strictly better.

| $w$ range | Additional restriction | Visits | Depth |
|---|---|---:|---:|
| $[1/2,3/4]$ | | 8,628,534 | 45 |
| $[3/4,27/32]$ | | 20,669,641 | 37 |
| $[27/32,7/8]$ | $y-w\ge1/32$ | 2,606,173 | 28 |

[Independent checks](check.py) test the through-four difference and
each tail bound against state likelihoods on 500 rational inputs.
The 114 inputs satisfying the direct restrictions also pass the
full score comparison.
