# Secants for the last four ballots

Use the notation of the [theorem](README.md). At input magnitude $v$, an active voter $h$ gives sign $i\in\{+1,-1\}$ with probability $P_i$, leaves magnitude $K_i$, and adds expected gain $g_h(v)$, where
$$
 D_i(v,h)=2+tiv(h-iv),\quad K_i=\frac{h+iv}{D_i},\quad
 P_i=\frac{(h+iv)D_i}{4h},\quad g_h(v)=\frac{(h-v)_+^2}{2h}.
$$
Copies preserve magnitude, with zero mass on a dummy dissent. A sign $i$ sends margin $m$ to $1+im$. The [implementation](secants.hpp) imports the [single-step interval routines](../six_front/verify.cpp). All arithmetic rounds outward at denominator $2^{24}$.

## 1. Gains through five

In $A,B$ the old fourth vote is active up to the endpoint $v=b$ and both orders reach ballot five. Put $X=v^2$, $a=tX$, $E_h=(2-a)^2-at h^2$ and $F_h=X+(h^2-X)(1-a)^2/E_h$. Here $F_h$ gives the active second moment from the [moment formula](../seven_halffifth/README.md#the-second-moment-cost). For sign $i$ let
$$
 x_i=K_i(v,b),\quad y_i=K_i(v,1),\qquad p_i=P_i(v,b),\quad q_i=P_i(v,1).
$$
Divided differences, written with a dot, are new minus old divided by $\delta=1-b$. Direct subtraction gives
$$
 \dot x_i=\frac{2(1-a)}{D_i(v,b)D_i(v,1)},\qquad
 \dot p_i=-i\,\frac{v(2-t(b+X))}{4b}.
$$
The common gain through five in $A,B$ is
$$
 U=\frac{\sum_i q_i g_b(y_i)-(F_b-X)/2}{\delta}
  =\frac12\left[-1+\frac{F_1}{b}+
   \frac{4(1+b)(1-a)^3}{E_1 E_b}
   -\frac{\sum_i q_i(y_i-b)_+^2}{b\delta}\right].
$$
The first identity compares with stopping after the strongest alone. For the second use $(F_1-F_b)/\delta$ and the clipping correction for $b$. The [six-ballot derivation](../six_late/fifth.md#2-comparing-through-ballot-five) uses twice these units. As there, $F_1$ increases with $X$, $F_b-X$ decreases with $X$, and $F_b-X$ increases in $b$ and decreases in $t$. For the secant term evaluate $a$ at its upper endpoint. Each factor $4(1-a)^3/E_h^2$ decreases in $a$, by differentiation, and the term without $1+b$ is their geometric mean. The checker uses the better lower bound. On boxes touching $b=1$ require $b\ge7/8$ so $y_i\le7/8$ makes the correction zero.

## 2. Last-pair contributions

After five the only live margins are $-1,1$. The final vote remains live precisely after sign $\lambda=+1,-1$, respectively, at $c$. Define
$$
 T_\lambda(k)=g_c(k)+P_\lambda(k,c)\,g_d(K_\lambda(k,c)).
$$
Clip the input at $c$ for evaluating $P,K$, which is valid because $d\le c$. Match signs $i,j$ across orders. Each live history contributes $(N T_\lambda(K)-m T_\lambda(k))/\delta$, with old and new masses $m,N$ and magnitudes $k,K$.
   
| Gain | Paths $(i,j,\lambda)$ |
|---|---|
| $A$ | $(+,-,+),(-,-,-),(-,+,-)$ |
| $B$ | $(+,-,-),(-,-,+),(+,+,-)$ |
| $C$ | $(-,+,+)$ |

Write $x=x_i$, $y=y_i$. While $y\le b$,
$$
 \dot k=\frac{ktjy-1+j\dot x_i(1-kt(1-jx-jy))}{D_j(y,b)},
 \qquad
 \dot m=\dot p_i P_j(x,1)+q_i\frac j4
 \left[(2+t(1-x^2-xy-y^2))\dot x_i+y((2-ty^2)/b-t)\right].
$$
These follow by differencing $KD=h+jv$ and $P_j=1/2+jv[(2-tv^2)/h+th]/4$. On a possible fifth copy the verifier uses direct division, with $\delta$ bounded away from zero.

Let $F$ be the secant of $T_\lambda$ on $(k,K)$. The two enclosures
$$
 \dot m T_\lambda(k)+N\dot k F,\qquad
 \dot m T_\lambda(K)+m\dot k F
$$
are intersected, also with direct division where possible. To bound $F$, take the secant of $g_c$ from the [opening checker](../six_front/README.md). For the product term, put $r=\min(k,c)$, $s=\min(K,c)$. The secants of $P_\lambda,K_\lambda$ on $(r,s)$ are
$$
 L=\lambda[2+t(c^2-r^2-rs-s^2)]/(4c),\qquad
 J=\lambda[1-t\overline K(c-\lambda(r+s))]/\overline D,
$$
where bars average endpoint update quantities. The product secant is $L$ times one endpoint gain plus the opposite probability times $J$ and the secant of $g_d$. Use both orientations. Multiply by the clipping secant, which lies in $[0,1]$ when a copy is possible. Equal inputs permit the corresponding derivative limits.

## 3. Unanimous-history estimate

For active $k<c$,
$$
 -2\le T_+'(k)\le-\tfrac78(1-k/c),\qquad |T_-'(k)|\le2 .
$$
Indeed $|g_d'|\le1$, $0\le K_+'\le1$ and $P_+'\le3/(4c)$. Writing $y=k/c$ gives $c-K_+\le c(1-y)(1+y)/2$. Hence
$$
 P_+'g_d(K_+)\le 3(1-y)^2(1+y)^2/32\le(1-y)/9.
$$
For dissent use $P_-|K_-'|\le(c-k)/(4c)$ by direct differentiation, and $|P_-'|g_d(K_-)\le3/8$. Both continuations extend continuously by zero for $k\ge c$. This also justifies the looser $[-4,4]$ secant bound on boxes touching $c=0$.

For $C$, only a fourth-vote dissent leaves the fifth voter live. When $v\le b$ use the signs $i=-1,j=+1$ and abbreviate $p=p_-$, $q=q_-$, $x=x_-$, $y=y_-$. The gain through five is
$$
 \frac{1-v^2/b}{2}+\frac{qg_b(y)-pg_1(x)}\delta
 =\frac{1-v^2/b}{2}+\dot p_-g_b(y)
 -p\left[\frac{1-y^2/b}{2}+(1-(x+y)/2)\dot x_-\right].
$$
Take the better lower bound wherever both apply. The remaining mass difference $\dot m\ge0$ because dissent becomes more likely at the fourth ballot, the posterior magnitude on dissent increases and the fifth ability falls, raising its confirmation probability. With $c_0$ the chart lower endpoint, add the lower bound
$$
 \dot m\,g_{c_0}(k)+N\left[
   \frac78(-\dot k)_+\left(1-\frac{\max(k,K)}{c_0}\right)_+
   -2(\dot k)_+\right].
$$
At $c_0=0$ use only the negative term. This follows from the derivative bounds in this section. When $v\ge b$ the incumbent stops immediately. Keep the rival's gains from the strongest, from $b$ on dissent, and from $c_0$ on dissent then confirmation. Split boxes crossing $v=b$ into the two cases.

## 4. Verification

For each chart start the effects test in the chart ranges with $v\in[0,3/4]$ and $d\in[0,1]$, enforcing $d\le c$. Test $A$ throughout and $B$ whenever the lower endpoint of $v$ is at most $1/2$. Bisect a longest weighted side in $(v,b,t,c,d)$ using weights $(4,5,1,4,2)$. The combination test starts $u\in[1/4,3/4]$, $z\in[0,1]$ and the chart ranges of $b,t$. Use weights $(4,3,3,1)$ in $(u,z,b,t)$, propagating the less favorable probability endpoint in each mixture. Both children include the midpoint.

The two integer traversals are proof dependencies. The Python tests independently compare exact gains with joint likelihoods.

| Chart | Effects visits | Depth | Combination visits | Depth |
|---|---:|---:|---:|---:|
| 0 | 479,515 | 29 | 213,629 | 24 |
| 1 | 4,028,629 | 34 | 2,517,869 | 37 |
| 2 | 6,367,023 | 31 | 290,543 | 33 |
| 3 | 4,424,587 | 33 | 141,289 | 32 |
| 4 | 17,428,049 | 36 | 470,387 | 32 |
| 5 | 10,394,145 | 36 | 85,595 | 30 |

```sh
c++ -std=c++17 -O3 -ftrapv n7/seven_highfifth/effects.cpp -o /tmp/highfifth-effects
c++ -std=c++17 -O3 -ftrapv n7/seven_highfifth/combine.cpp -o /tmp/highfifth-combine
/tmp/highfifth-effects
/tmp/highfifth-combine
python3 -B -m n7.seven_highfifth.check
```
