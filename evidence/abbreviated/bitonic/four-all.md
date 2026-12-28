# Fourth-vote terms of the exchange at unrestricted scale

Use the assumptions and notation of the [agreement bound](agreement-all.md). Let $V_4$ denote the value through vote four, using the public posterior favorite for a tied tally. Then
$$
 \frac{16}z[(V_4)_z-(V_4)_y]+2b<2. \tag{1}
$$
Consequently ADO or DADO eliminates 12430 whenever the fifth vote adds no gain in the rival order. In fact the fifth voter in DADO can only improve on the comparison in (1). The same local result applies when the combined derivative of fifth gains is nonpositive.

## Split bound

Set
$$
 p_0=(1+a)/2,\quad q_0=(1-a)/2,\qquad
 \delta=ty^2 a(1+a)/2,\qquad Q=q_0(1-\delta),\quad
 p_0\le P=1-Q\le9p_0/8.
$$
Put $d=1/z$, $m=q_0 b$, $s=m/(1-\delta)=M/z$ and $c=3-t+t^2/4$. On a split let $T$ be the conditional fourth gain differentiated by $(16/z)(\partial_z-\partial_y)$. The [split moment argument](halfw.md) uses the expected squared third magnitude $\mu$. With $i=4tM^2$,
$$
 4\mu\ge1+M^2(c+9i/64),\qquad 2\mu'\ge M(c+18i/64).
$$
Indeed $4\mu=1+M^2 C(i,t)$ with $C$ from the [large-scale reserve](wider-reserve.md). The quotient $(C(i,t)-c)/i$ increases in $i$ since its derivative numerator is at least $(16-8t+t^3)(14+4t)-64c\ge0$ for $i\le1$.

As $2(1-\delta)M_y=1+txM/2$, differentiating the conditional value $z/4+\mu/(4z)$ less the third value $(1+M^2)/4$ gives
$$
 \frac{Q(T-1.25)}{q_0}\le
 (1-\delta)(4d-d^3-1.25-cds^2)+(1+txM/2)(4-cd)s
 -\frac{9t}{16d}[(1-\delta)s^4+2(1+txM/2)s^3].
$$
For $d>1.8$ we have $T\le4d-d^3\le1.368$, sufficient directly in (1) with the agreement bound and opening cost below. For $d\le1.8$ the right side is at most
$$
 4d-d^3-1.25-cdm^2+(4-cd)m-tr/d,\qquad r=9m^3(2+m)/16. \tag{2}
$$
To see this, use $1\le2M_y\le1+2.5\delta$. Indeed $(2M_y-1)/\delta=(2/(1+a)-\delta)/(1-\delta)^2$ increases in $\delta$, with the result at $\delta=a(1+a)/2$ following by multiplication on $0\le a\le1/2$. It remains to use
$$
 4d-d^3-1.25+2.25dm^2-2.5m(4-2.25d)_+\ge0.
$$
For $d\ge16/9$ this is immediate. Otherwise the expression is concave in $d$ at fixed $m$, so check $16/9$ and $\max(1,2m)$ since $m\le d/2$. At $1$ with $m\le.5$ it is at least $.125$. At $2m$ it is $-1.25-2m+11.25m^2-3.5m^3$, increasing for $.5\le m\le8/9$.

Put $X=m(1+m)$. Use $1/d\ge2-d$ in (2), drop $-(d-1)^3$ and maximize the resulting quadratic in $d-1\ge0$. Thus
$$
 Q(T-1.25)\le q_0[1.75+f(m,t)],\qquad
 f=m-3m^2+t(X-r)-t^2X/4+(1-cX+tr)_+^2/12 . \tag{3}
$$

## Price available for the split

The weight change on fourth gains costs at most $a^2/3$ by the [half-ability proof](halfw.md). Its argument for this cost uses only $u\le.75$ and applies to every $t\le1$. More explicitly, the derivative there is affine in $t$. At $t=0$ it is at most $2/3$. At $t=1$ it is nonpositive for $n\le1/4$ since $e\le1$ and $3-3u^2\ge21/16$. Above $1/4$ its coefficient of $t$ is nonpositive as shown there.

Insert the agreement lemma and (3) into (1). It suffices that
$$
 f(m,t)<E(a,t)=-1.75+
 \frac{1.5-2a^2/3}{1-a}-\frac{1+a}{1-a}t\,[g(a)+g(a)_+/8] .
 \tag{4}
$$
This expression increases in $a$ on $[.175,.5]$. On any affine piece with $h=g+g_+/8$, the derivative numerator is
$$
 1.5-4a/3+2a^2/3-t[(1-a^2)h'+2h].
$$
The bracket is positive and increasing on each piece. At $t=1$ checking the right endpoints gives positive values.

### $m\le5/16$

Since $2ab=x/z\ge.35$, we have $a\ge.0875/(m+.0875)\ge a_*=7/32$. Thus $E(a,t)\ge.128+.168t$. Bound
$$
 (1-cX+tr)_+\le U=1-2.25m-1.83m^2
$$
using $r\le.42m^2$. We need
$$
 F-t(X-r-.168)+t^2X/4>0,\qquad F=.128-m+3m^2-U^2/12 .
$$
In fact $F\ge.0446-.625m+2.6m^2>0$. This suffices for $m\le.14$. Above $.14$ put $h=m-.28$, $|h|\le.14$. Expansion gives
$$
 XF-(X-r-.168)^2\ge .00196-.00683|h|
 +h^2[.627+4.932\min(h,0)+5.02h^2-.77|h|^3-3.6h^4-1.98|h|^5-.32h^6]>0 .
$$
The bracket is positive by minimizing the quadratic in $\min(h,0)$ at $-.14$. This proves (4) by completing the square.

### $m\ge5/16$

Here $f$ decreases in $m\le.9$. Indeed the derivative of the nonsquared part decreases in $m$, and at $5/16$ it increases in $t$ to a negative value at $1$. The argument of the positive part decreases by $r'<2.25(1+2m)$. Thus replace $m$ above $.4125$ by $.4125$, since $a\ge.175=.0875/(.4125+.0875)$. Put $h=m-5/16\in[0,.1]$. Then
$$
 E(a,t)\ge E(.0875/(m+.0875),t)\ge .129-1.12h+t(.168+.98h).
$$
For the last inequality check $t=0,1$. Multiplying the slacks by $m(m+.0875)$ gives cubics with positive coefficients at $0$, and at $1$ a cubic bounded below by $.00008+.004h-.033h^2$.

Since $1-cX+tr\le.12$, it suffices to prove
$$
 A+tB+t^2X/4>0,\qquad
 A=.129-1.12h-.0012-m+3m^2,\quad B=.168+.98h-X+r.
$$
Indeed multiplication gives
$$
 AX-B^2\ge.0034-.0245h+h^2(1.03-1.13h^3-3.78h^4-2.06h^5-.32h^6)>0 ,
$$
discarding positive cubic and quartic terms. This proves (4) and finishes (1).

For the consequence about a zero fifth gain, integrate (1), using the copying estimate in [the inactive proof](inactive.md) with fifth gains set to zero wherever the active hypothesis fails. Outside the assumptions $q\ge.35Y$ and $2q+r\ge1.5Y$ use the two direct reserve comparisons, or the small-scale result for $t\le1/4$. For $Y\le1/2$ use R and X.
