# Ordering the opening pair when the strongest votes third

**Theorem.** Any maximizing [six-list at quota four](../six_positions/README.md) with the strongest third has an increasing first pair.

Measure abilities in units of the strongest ability $M$ and put $t=M^2$. Suppose the list starts $x,rx,1$ with $r<1$. For $r\le1/2$ the second ballot always copies and [deferral](../six_positions/README.md) excludes the list. The [weak opening bound](../six_weakop/README.md) requires $x>2/3$. We prove strict exclusion on the larger range $x\ge3/5,\ 1/2\le r<1$.

## 1. Through three or four observations

Compare $(x,rx,1,w,c,d)$ with $(rx,x,1,w,c,d)$. Score expected normalized posterior magnitude at stopping. Write $\delta=1-r$ and $\dot Y=(Y_{\rm new}-Y_{\rm old})/\delta$. Use the [opening formulas](../six_front/README.md#1-opening-secants) with $r$ in place of the ratio and $T=tx^2$ in place of the scale. Multiply both posterior magnitudes and their secants by $x$. Thus $Q,P$ are the old and new agreement probabilities, $L=(Q-P)/\delta$, and $u_i,v_i$ the respective after-pair magnitudes with $i=+1$ for agreement and $i=-1$ for a split. Write $\ell_i=(v_i-u_i)/\delta$. Both $\ell_i$ and $L$ are nonnegative.

Let $J_k$ denote expected squared magnitude after $k$ observations. The [pair moment inequality](../six_fourinc/moment.md) gives
$$
 \dot J_2\ \ge\ F=\frac{x^2(1+r)}{16}
 \left(1-\frac{T(1+(1-T)r^2)}4\right).
$$
The parenthesis decreases in $T,r$. All after-pair magnitudes are at most $3/4$. The strongest ballot is active, so the expected magnitude after three has secant $\dot J_2/2\ge F/2$.

Alternatively, write $H(X)$ for the second moment after voting with ability one given squared magnitude $X$. Use the [convexity and derivative bounds](../six_sec_order/interval.md) with $z=1$. Put $s=H'(u_+^2)$ and $f=H'(u_-^2)$. Then
$$
 \dot J_3\ge s F-(s-f)(1-Q)\ell_-(v_-+u_-).
$$
Indeed $\delta\dot J_3$ equals
$$
 P[H(v_+^2)-H(u_+^2)]+(1-Q)[H(v_-^2)-H(u_-^2)]
 -\delta L[H(u_+^2)-H(v_-^2)] .
$$
Use the two tangents for the increases. In the last bracket the slope is at most $s$ since $v_-\le x/2\le u_+$. The same decomposition with $H(X)=X$ gives the bound. The fourth ballot yields expected magnitude
$$
 \frac{w^2+J_3-\mathbb E[(U_3-w)_+^2]}{2w},
$$
where $U_3$ is the random magnitude. The correction includes all copying histories.

## 2. Remaining gains

Fix opening outcome $i$ and third-ballot sign $j$. Put $u=u_i,\ v=v_i$. Write $a=K(ju,1), b=K(jv,1)$ and $p=P_t(ju,1), q=P_t(jv,1)$ using scale $t$. For old and new opening probabilities $A,B$ on this path the mass is $m=Ap$, with new value $Bq$. With bars denoting endpoint means, subtraction gives
$$
 \dot a=j\ell_i\frac{1-t\bar a[1-j(u+v)]}{\overline{D}},
 \qquad
 \dot p=\frac{j\ell_i}4[2+t(1-u^2-uv-v^2)],\qquad
 \dot m=B\dot p-iLp.
$$
Here $\overline D$ averages $D(ju,1)$ and $D(jv,1)$. The vote margin toward the posterior favorite is $g=1$ after a split and $g=1+2j$ otherwise.

* After three ballots add $m\dot R+\dot m R_{\rm new}$ on each path for remaining gain $R$. Use the [weighted recursion](../six_front/README.md#2-propagating-weighted-secants) initialized with $m/a=A D(ju,1)^2/4$.
* For the four-ballot test deduct from the numerator secant the correction $\dot m(b-w)_+^2+2m\dot a\,\xi$ on each path, where $\xi$ lies between $(a-w)_+$ and $(b-w)_+$. Apply the [clipped fourth-ballot formulas](../six_sec_order/interval.md#last-branches) with input $a,b$ and secant $\dot a$. The clipped input secant lies between zero and $\dot a$ and equals $\dot a$ when both inputs are active. For sign $e$ skip $1+eg=4$. Otherwise propagate the remaining gains as above, using the fourth-ballot mass and an upper bound $mD(e\min(a,w),w)^2/(4w)$ on mass divided by output magnitude. This also holds on a copying path since the output is at least $w$ on confirmation and dissent has zero mass.

Accept a strictly positive lower bound on the total score secant. When $c<d$ a second test multiplies that bound by $\delta$ and adds the [final reversal gain](../six_front/README.md#3-optional-exchange-of-the-final-pair) under the new opening. A positive sum suffices.

## 3. Full cover

First try the [direct stopped-score bounds](../six_positions/bounds.md) with lower comparisons $345621,235641,346521,245631$ in increasing ranks $1,\ldots,6$. This test uses half the magnitude on both sides. Sort lower and upper endpoints separately. The four-ballot prefix of $345621$ alone also bounds its score below. If inconclusive, apply §2. Use the four-ballot test only on $w\ge1/4$.

Run `sh n7/six_third_inc/run.sh`. The [integer checker](verify.cpp) bisects $(x,r,t,w,c,d)$ over $[3/5,1]\times[1/2,1]\times[0,1]^4$, rounding $3/5$ down. Chart $2k+j$ uses $k/4\le w\le(k+1)/4$, $k=0,\ldots,3$. For $j=0$ intersect with $c\ge d$, for $j=1$ with $c\le d$. Split a widest interval with weights $(4,3,1,2,2,1)$. Shared endpoints include copying thresholds and $r=1$ by limits. Directed integer divisions use denominator $2^{24}$, lifted exactly to $2^{26}$ for direct bounds. Compile with signed overflow traps.

All eight charts passed in 82,228,838 visits. Of 41,114,423 leaves, 19,818,523 used direct bounds, 6,123,874 the secant through three, and 15,172,026 the secant through four.

| Chart | Visits | Maximum depth |
|---:|---:|---:|
| 0 | 917,565 | 28 |
| 1 | 8,045,205 | 36 |
| 2 | 2,941,029 | 30 |
| 3 | 7,964,501 | 33 |
| 4 | 9,773,141 | 34 |
| 5 | 9,221,573 | 32 |
| 6 | 23,314,041 | 30 |
| 7 | 20,051,783 | 28 |

The [likelihood diagnostic](check.py) tests the moment inequalities and candidate scores at 192 rational inputs. Uniform coverage requires the traversals. The [independent audit](audit.md) checked the clipping, normalization, and limiting cases.

