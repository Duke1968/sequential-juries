# A strongest fourth voter requires an increasing opening triple

**Theorem.** For the six-voter quota-four objective, every maximizer with the strongest fourth has its first three abilities in strictly increasing order. This includes final-pair ties. The proof uses computer-assisted inequalities.

By the [opening theorem](../six_fourinc/README.md) and [last-pair theorem](../six_last/README.md), consider $(x,y,z,1,c,d)$ in [normalized units](README.md) with $x<y$ and $c>d$. Exchanging an increasing last pair cannot decrease value and leaves the opening unchanged. The [agreement-copying exclusion](README.md) leaves only
$$
 K(x/2,y)<z<y.
$$
The proof below includes the lower equality and allows either order of $z,d$. The [separated rule](../single/README.md#exact-selection-and-ties) already handles $\max(y,c)\le8/13$.

## 1. The first four votes

Compare the challenger to $(x,z,y,1,c,d)$. Through three votes use $y$ as the unit of ability and posterior magnitude. Write
$$
 j=x/(2y),\quad r=z/y,\quad T=ty^2,\quad \delta=1-r.
$$
Use the formulas $D(v,h)=2+Tv(h-v)$, $K(v,h)=(h+v)/D(v,h)$, $p(v,h)=(h+v)D(v,h)/(4h)$ for signed inputs. All second and third ballots are active up to boundary equality, since $0<j<1/2$ and $K(j,1)\le r<1$.

Starting at $j$, let $J(a,b)$ be the expected squared output after two active ballots of abilities $a,b$. The [symbolic certificate](pair.py) gives
$$
 \frac{16[J(r,1)-J(1,r)]}{1-r^2}\ge
 F(j,T)=1-\frac T4[2-T+(10-4T)j^2]. \tag{1}
$$
At the strongest voter in the original normalization, expected half magnitude is $(1+B)/4$ from squared input $B$. In the exchange comparison alone we use **magnitude**, doubling this payoff. By (1) its increase through four, divided by $\delta$, is bounded below by
$$
 y^2(1+r)F(j,T)/32.
$$
The lower bound uses the upper endpoints of $j,T$ because $F$ decreases weakly in both, and $F\ge3/8$.

**Certificate for (1).** The one-ballot expected squared output at squared input $X\le b^2$ is
$$
 \frac{b^2+(3-2Tb^2)X-2TX^2}{4-(4T+T^2b^2)X+T^2X^2}.
$$
At each sign $\epsilon$ substitute $X=K(\epsilon j,a)^2$, multiply both numerator and denominator by $D(\epsilon j,a)^4$ and weight the fraction by $p(\epsilon j,a)$. Sum the two fractions. All denominators are positive in the physical domain. Write $J(r,1)=P/Q$ and $J(1,r)=A/B$ with the unreduced common denominators thus obtained, using $4a$ just once per sum. The integer polynomial
$$
 W=64\,\frac{PB-QA}{1-r^2}-4FQB
$$
has only odd powers of $r$ and even powers of $j$. The script verifies exact divisibility and parity. Substitute in $W/r$
$$
 j^2=\frac{u}{4(1+u)},\qquad r^2=\frac{1+4v}{4(1+v)},\qquad T=\frac{w}{1+w}.
$$
For nonnegative $u,v,w$ these cover the required ranges up to endpoint limits. The polynomial check may include formal parameters outside the active region. No sign assertion about the physical denominator is needed there. Clearing the three positive denominators gives 2,250 positive coefficients and no negatives. The script implements each replacement $s=u/[m(1+u)]$ at degree $n$ by expanding $s^k$ as $m^{n-k}u^k(1+u)^{n-k}$ after clearing. For $r^2$ first apply $s\mapsto(1+3s)/4$.

## 2. Propagating the exchange through the last two gains

Use dots for new minus old divided by $\delta$. Let $e,i\in\{+1,-1\}$ encode confirmation or dissent on votes two and three. After vote two write
$$
 V=K(ej,1),\qquad U=K(ej,r),\qquad
 \dot V=-2(1-Tj^2)/[D(ej,1)D(ej,r)].
$$
For its confirmation probability the divided increment is $j[2-T(r+j^2)]/(4r)$. For the conditional third confirmation probability it is
$$
 \frac14\left\{\dot V[2+T(1-V^2-VU-U^2)]-
 \frac Vr[2-T(r+V^2)]\right\}.
$$
Both follow by expanding $p$. With $a=K(iV,r),b=K(iU,1)$, the magnitude increments satisfy
$$
 \dot D=T\left[i\left(\frac{V+U}2+\frac{1+r}2\dot V\right)-(V+U)\dot V\right],
 \qquad
 \dot a=\frac{2+2i\dot V-(a+b)\dot D}{D(iV,r)+D(iU,1)}.
$$
These follow by subtracting the denominator formulas and $KD=h+iv$. When $\delta$ is bounded away from zero one may intersect the resulting interval with the direct quotient $(b-a)/\delta$.

Return to units of $M$. At vote four the magnitudes are $ya,yb$ with divided increment $y\dot a$. The margin toward the favorite is $1$ for $e=-1$ and $1+2i$ for $e=1$. Compute the expected additional magnitude from live votes five and six with the [weighted gain recursion](../six_fourinc/README.md#remaining-gains), passing through vote four without adding its gain. At every split with confirmation probability $p$ and child values $G_\pm$ use
$$
 Wp_0\dot G_+ + W(1-p_0)\dot G_-+
 W\dot p(G_{+,1}-G_{-,1}),
$$
where subscripts $0,1$ denote old and new, and $W$ is the old path probability. This identity includes zero-probability branches by continuity. Apply it also at the first two splits using the formulas above. Adding the resulting weighted gain increment to the lower bound through four gives a sufficient test for strict improvement.

## 3. Coverage and reproduction

Run `sh n7/six_midcopy/active.sh` with a SymPy environment. The [verifier](active.cpp) starts with $(j,y,r,c,d,t)$ in $[0,1/2]\times[0,1]\times[1/2,1]\times[0,1]^3$. Intersect with $r\ge K(j,1)$ in opening units, $d\le c$ and $\max(y,c)\ge8/13$. Compare the [six direct rank alternatives](README.md#3-comparisons) first. For boxes still unresolved use the exchange lower bound. Both methods require strict margins. Otherwise split the largest weighted width with weights $(5,6,4,5,3,2)$, including the integer midpoint in both children. The exchange grid is $2^{-24}$ with exact conversion to the finer $2^{-26}$ grid for direct comparisons. All bounds round outwards, signed overflow traps are enabled, and any unresolved box aborts.

The active traversal passed with 33,449,315 visits and maximum depth 36. Independent [rational checks](active_check.py) verify 240 opening secants and complete likelihood comparisons, including 99 cases with $d>z$. The diagnostics concern sampled profiles only. The theorem uses the polynomial and interval certificates together with the [copying traversal](README.md#4-reproduction).
