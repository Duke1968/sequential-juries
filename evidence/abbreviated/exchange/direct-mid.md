# Direct comparison at intermediate fourth ability

**Lemma.** Suppose $0<x<w\le z\le y\le1$, $.59\le z\le3/4$, $t\ge1/4$ and $x+w\le .86z$. Then ADO $(z,y,1,w,x)$ strictly improves on $(x,y,1,z,w)$.

As in [the large fourth ability comparison](direct.md), use units $z^2/64$, put $a=x/z$, $c=w/z$, $T=ty^2$, $d=1/z$, and use $U,M,P,Q$ for the rival's two opening magnitudes and probabilities. It suffices here to retain only the baseline of ADO. Further, increasing $w$ in the rival can only increase its value, since fifth-vote gains are nondecreasing. We may therefore set
$$
 c=.86-a=.43(1+u),\qquad u=1-a/.43\in[0,1].
$$
All finite decimals denote rationals.

## Baseline and agreement

Using the two estimates for $f$ in the first section of the large fourth ability comparison, the difference through vote three is at least
$$
 H=(1-a^2)(3-T+T^2/4)+.348T(.24-T/8).
$$
Indeed $tz^2\ge.348T$ and $4a^4/15<.01$.

Conditional on opening agreement, the fourth-vote gain is at most $\tfrac{64}{27}(1-tU(1+U)/2)^2$ as in [the baseline argument](../bitonic/small.md). The fifth gain is at most $\tfrac{16}{27}(2c-1)_+^3$ by [the preceding agreement estimate](direct.md), which uses only $z\le y$ and $k=K(-U,1)\le z$ here. Now $U\ge y/2+x/8$, giving
$$
 \frac{tU(1+U)}2\ge\frac{3T}8+\frac{ty(1-y)}4+\frac{tx(1+y)}{16}
 \ge\frac{3T}8+\frac a5(1/4-T)+.07aT .
$$
For the last two terms use $ty(1-y)/4=(t-T)y/[4(1+y)]$, $y\ge.59$, $a\le.43$ and $z(1+y)/(16y^2)\ge .59/8$. Thus the conditional total after agreement is bounded above by
$$
 A=\tfrac{64}{27}[1-3T/8-(.05-.13T)a]^2+\tfrac{16}{27}(.72-2a)_+^3 .
$$

## A contraction after a split

We show that the combined conditional fourth and fifth gains after an opening split are at most
$$
 G=2.63+.95u-.2u^2 .\tag{1}
$$
Keep the incoming magnitude $M$ fixed. The two new magnitudes after vote three have common mean $(1+M^2)/2$ at all scales. Their support contracts as $t$ increases, since $K(-M,1)$ increases and $K(M,1)$ decreases. The [conditional suffix value](../common/README.md) is convex in the aligned magnitude and pointwise nonincreasing in $t$, the latter by monotonicity in the fifth-gain denominator $2-tk(z+k)$. Hence both changes can only reduce the mean gain by comparison with $t=1/4$. Use this scale in the third vote and both suffix votes.

For the two signs let
$$
 \alpha_\pm=1\pm M(1\mp M)/8,\qquad
 k_\pm=(1\pm M)/(2\alpha_\pm),\quad n_\pm=d k_\pm,\quad
 \beta_\pm=1-k_\pm(z+k_\pm)/8.
$$
The third-vote probabilities are $k_\pm\alpha_\pm^2$. With $q=(1-n)_+$ define
$$
 g_C(n)=16nq^2+8n Cq(1-q/(2C))_+^2 .
$$
The conditional gain in question is the sum of $\alpha_\pm^2 g_{c\beta_\pm}(n_\pm)$ by the suffix identity. The function $g_C$ increases and is convex in $C$, by the positive-part square perspective.

Write $\delta=d-4/3\in[0,.37]$, $m_0=.3925+.1075u$. Then
$$
 \frac{m_0}d\le M\le1/2,\qquad
 1/3\le n_-\le1,\qquad n_++n_-\ge d .
$$
Use $dM\ge1/2-a/4$ and add the posterior formulas for the sum. Since $k_-\ge1/4$ and $k_+\ge(1+.3925\cdot .59)/(2+1/16)>.59$,
$$
 c\beta_-\le .42(1+u),\qquad c\beta_+\le .395(1+u).
$$

We also use
$$
 n_+\ge n_0=.84+.049u+.48\delta,\quad
 \alpha_-^2\le E=.909-.03u+.125\delta,\quad \alpha_+^2\le1.064 .\tag{2}
$$
For the first two put $M=m_0/d$ by monotonicity. In $n_+$ the numerator $d+m_0$ increases and its denominator $2+M(1-M)/4$ decreases with $d$, so the slope exceeds $.48$. The derivative of $\alpha_-^2$ in $d$ is at most $M(1+2M)/(4d)\le.125$ since $M\le3/8$ in this substitution. At $d=4/3$ put $j=3m_0/4=.294375+.080625u$. Then $n_+>.841$ and $\alpha_-^2<.908$ at $u=0$. Their derivatives in $u$ satisfy
$$
 \frac{.1075(7/4+j/2+j^2/4)}{[2+j(1-j)/4]^2}>.048,\qquad
 -\frac{.080625(1-j(1+j)/8)(1+2j)}4<-.029 .
$$
This proves (2).

## Two linear upper bounds

Put $v=1/2-n$. On $1/3\le n\le1$, direct expansion gives
$$
\begin{aligned}
 2.14+3v-g_{.42}(n)
 &=1/420-4v/21+184v^2/25+268v^3/21+100v^4/21,\\
 2.85+2v-g_{.84}(n)
 &=89/4200-25v/42+268v^2/25+218v^3/21+50v^4/21 .
\end{aligned}
$$
Both are positive. For $v\le0$ the quadratics absorb the cubics by $v\ge-1/2$, and for $v\ge0$ the first three terms have negative discriminants. By convexity in $C$,
$$
 g_{c\beta_-}(n_-)\le2.14+.71u+(3-u)(1/2-n_-).
$$
If $n_+\ge1$, only this term can contribute. At $n_-\ge1/3$ the displayed bound slightly exceeds $2.63$ at $u=0$, but $\alpha_-^2\le E<.96$ suffices for (1).

Otherwise $q=1-n_+\le.16$. The formula
$$
 g_C(n_+)/q=8C+(8-8C)q+(2/C-8)q^2-2q^3/C
$$
is at most $3.85$ at $C=.395$ by monotonicity up to $.16$, and at most $6.45$ at $C=.79$ by dropping the cubic and completing the square. Thus $g_{c\beta_+}(n_+)\le (3.85+2.6u)(1-n_+)$.

Using $n_-\ge d-n_+$ leaves an upper bound
$$
 E[2.14+.71u+(3-u)(1/2-d+n_+)]+1.064(3.85+2.6u)(1-n_+).
$$
This decreases in $n_+$, so substitute $n_0$. It then decreases in $\delta$, since the square bracket is at most $4$ and has derivative $-.52(3-u)$. At $\delta=0$ the result equals
$$
 2.618864+.9500534u-.2056046u^2+.00147u^3
 \le2.63+.95u-.2u^2 ,
$$
proving (1).

## Comparison

Since $A\le64/27+16(.72)^3/27<2.63\le G$ and $P\ge p=1/2+.147a$, the required difference is at least
$$
 H-pA-(1-p)G .
$$
This is concave in $a$ for fixed $T$. Indeed $H_{aa}\le-4.5$, the second derivative of $(1-p)G$ is at least $-.2/.43^2$ since $G$ decreases in $a$, and $(pA)_{aa}\ge-.1$. For the last estimate note $p(.72-2a)_+^3$ is convex by differentiation, and the negative part of the remaining second derivative is at most $4\cdot .147\cdot .05\cdot64/27$.

At $a=0,.43$ respectively, substitution gives the following lower bounds by rounding each term down,
$$
 .014-.028T+.039T^2,\qquad .018+.102T+.024T^2.
$$
The first has negative discriminant and the second has positive coefficients. This proves strict improvement.
