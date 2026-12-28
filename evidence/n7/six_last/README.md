# The last two voters when the strongest is fourth

**Theorem.** Normalize by the strongest ability $M$ and put $t=M^2$. For the [six-observation score](../single/README.md) with quota four, for any first triple $x,y,z$ and $0<c<d<1$,
$$
 V_4(x,y,z,1,d,c)\ge V_4(x,y,z,1,c,d).
$$
The inequality is strict whenever $c$ is informative in fifth position in the second order. Thus every fully informative optimum with strongest fourth ends in a decreasing pair. This removes the separation restriction of the [earlier comparison](../twofold/README.md). The proof uses integer interval checks.

## 1. Values after four votes

Use normalized bias magnitudes. At $0\le v<b$ write
$$
 D(v,b)=2+tv(b-v),\quad K(v,b)=(b+v)/D(v,b),\quad P(v,b)=(b+v)D(v,b)/(4b).
$$
For input $v$ use $P(v,b),K(v,b)$ on confirmation and $P(-v,b),K(-v,b)$ on dissent. At $v\ge b$ use masses $1,0$ and magnitudes $v,0$ respectively. For the strongest voter abbreviate these as $p(v),q(v)$ and $R(v),S(v)$.

Measure the improvement from reversing $cd$ in units $M(d-c)/4$. At a 3–1 tally write $H(r)$ for this difference with signed bias $r$ towards the trailer. By the [two consecutive votes lemma](../suffix/README.md), $H\ge0$ with strictness precisely on $-d<r<c$. At 2–2 write $T(r)$ with $r$ absolute. If $r\ge c$, $T\ge0$ since $c$ would copy before $d$. For $0\le r<c$,
$$
 T(r)=H(r)+H(-r)-(1-b^2/a),\qquad b=r/d,\quad a=c/d.
$$
Indeed, adding the two unanimous-path gains counts the first ballot's gain twice. Subtract the first-gain difference using $(c-r)_+^2/(4c)$.

**Monotonicity.** $H(r)$ is nonincreasing on $[0,\infty)$. In units of $d$, put $L=td^2$ and use subscript $L$ for the update at that scale. For $|b|<a$, set
$$
 W(b)=(1+a^2)(2-Lb^2)+2a(1-Lb^2)-(1+a)b(2-Lb^2-La)-2b^2.
$$
The consecutive-vote formula gives
$$
 H(db)=\frac{(1-Lb^2)^2W(b)}{4aD_L(b,1)D_L(b,a)}
 -\frac{P_L(b,1)(K_L(b,1)-a)_+^2}{a(1-a)}.
$$
For positive $b<a$, $W>0$ by the lemma, and $W'<0$ by $3b^2\le2b(1+a)$. Each $(1-Lb^2)/D_L(b,h)$ decreases for $h\in\{1,a\}$. The subtraction increases. In particular $H(r)\le H(0)=(1+a+a^2)/(8a)<.40$ for $a\ge.72$.

## 2. The four histories

Reflect the first vote to plus. Let $P=P(x/2,y)$ and $v,u$ be the magnitudes on agreement and disagreement. Then $v\ge u$, $v\le3/4$ and $u\le1/2$. Define
$$
 A=P(v,z),\quad B=P(u,z),\qquad
 m=K(v,z),\quad h=K(-v,z),\quad l=K(u,z),\quad s=K(-u,z).
$$
Thus $m$ is largest, $h\le s\le1/2$, $l\le R(1/2)$.

| First three | Mass | Conditional difference through six |
|---|---:|---|
| $+++$ | $PA$ | $q(m)H(S(m))$ |
| $++-$ | $P(1-A)$ | $C(h)=q(h)H(-S(h))+p(h)T(R(h))$ |
| $+--$ | $(1-P)B$ | $J(l)=p(l)H(-R(l))+q(l)T(S(l))$ |
| $+-+$ | $(1-P)(1-B)$ | $J(s)$ |

The least possible live magnitude after four is $S(m)$, attained after $+++-$, where the trailer is favored. If $c\le S(m)$ every conditional comparison after four is nonnegative. Equality then requires and suffices that on every live 3–1 history favoring the leader the magnitude is at least $d$, and on each tied history at magnitude $r<d$ one has $K(-r,d)\ge c$. Otherwise a strictly positive gain occurs by the consecutive-vote lemma or on dissent from $d$ at a tie. Henceforth take $c>S(m)$ and put $H_*=H(S(m))>0$.

Multiply the four masses in the table by $q$ at their respective magnitudes and denote these weights by $w_m,w_h,w_l,w_s$. We have
$$
 w_m\ge w_h,\qquad w_m\ge w_l\ge w_s.
$$
Indeed $P(b,z)q(K(b,z))\ge P(-b,z)q(K(-b,z))$ for $0\le b<z$. Writing $k=K(b,z)$ and $j=K(-b,z)$, use
$P(b,z)k^3-P(-b,z)j^3\ge b k^2\ge b^3$
by the martingale identity. Expanding the difference gives the lower bound $b(1-z)(2-tz-tb^2)/(4z)\ge0$. Copying is immediate.

This proves the comparisons within each pair. For $w_m\ge w_l$ apply the same result to voter two, then multiply by the nondecreasing function $P(b,z)q(K(b,z))/q(b)$ at $v\ge u$. On copying this function is one. For $0\le b\le\min(z,3/4)$ the [integer checker](verify.cpp) verifies the derivative sign after multiplying by $zq(b)^2$.

## 3. Combining the bounds

All decimals are exact. The checker verifies the following bounds, with $J(r)$ used only for $0\le r\le R(1/2)$ and $C(r)$ for $0\le r\le1/2$. A negative tied comparison requires $c>1/8$ since $S(3/4)\ge1/8$. Thus the computation takes $a,d\ge1/8$.

**For $d\le.8$** we use
$$
 J(r)\ge-\alpha(r)q(r)H(S(r)),\qquad
 C(r)\ge\gamma(r)q(r)H_*.
$$
The entries give $100\alpha$ on consecutive intervals ending at the listed right endpoints. Set $\alpha=0$ through $.24$.

| $d$ | $a$ | .30 | .35 | .375 | .40 | .425 | .45 | .475 | .50 | .525 | .55 | .575 | .60 | .625 | .65 | .675 | .70 | .75 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ≤.57 | all | 0 | 12 | 15 | 21 | 30 | 36 | 41 | 44 | 49 | 53 | 57 | 61 | 65 | 68 | 71 | 73 | 75 |
| [.57,.8] | ≤.72 | 0 | 16 | 20 | 26 | 32 | 36 | 41 | 45 | 48 | 51 | 55 | 58 | 62 | 64 | 65 | 67 | 68 |
| [.57,.6] | ≥.72 | 0 | 15 | 24 | 30 | 36 | 40 | 46 | 50 | 55 | 59 | 62 | 65 | 69 | 73 | 75 | 76 | 78 |
| [.6,.8] | ≥.72 | 18 | 39 | 46 | 50 | 56 | 61 | 65 | 70 | 75 | 80 | 85 | 89 | 92 | 96 | 99 | 99 | 99 |

We have $C\ge0$ for $d\le.88$, directly for $d\le1/2$ as $R(r)\ge1/2$. Set $\gamma=0$ except in row three for $r\ge.15$ and row four for $r\ge.08$. There $C(r)/q(r)\ge.11,.24$ respectively, allowing $\gamma=.27,.60$ by the bound $H_*<.40$.

Since $H(S(l)),H(S(s))\le H_*$, it suffices that
$$
 w_m+\gamma(h)w_h>\alpha(l)w_l+\alpha(s)w_s.
$$
For $\alpha(l)+\alpha(s)<1$ this follows from the weight inequalities. The checker covers all remaining cases in $(x/2,y,z,t)$.

**For $d\ge.8$**, $J(s)\ge0$ and $J(l)\ge-.99q(l)H(S(l))$. If $C(h)\ge0$, $w_m\ge w_l$ suffices. Otherwise the checks require $d>.88$, $a>.72$, $h>.38$ and give $C(h)\ge-.99q(h)H(S(h))$. Here $J(l)\ge0$. Indeed $z>v\ge u$ and
$$
 l+h\le l+s=z\left[1+\frac{t^2u^2(z^2-u^2)}{4(1-tu^2)-t^2u^2(z^2-u^2)}\right]\le16/15
$$
by $u\le1/2$. Thus $l<.687$, covered by the last check. Use $w_m\ge w_h$.

This proves strict improvement whenever $c>S(m)$.

## 4. Reproducing the interval inequalities

[The verifier](verify.cpp) bisects closed boxes with shared endpoints, directed integer rounding at scale $2^{26}$ and overflow trapping. Probability and magnitude extrema use the [monotone update signs](../five_last/last.md). The derivative test takes 3,507 visits. The four weight comparisons take 1,355, 463, 2,867 and 42,155 visits. The continuation tests in $(r,a,d,t)$ use 16,611,788 visited boxes after the input cap, maximum depth 46. These computations are part of the proof.

To check $J$ or $C$, divide by $q$ or $p$ respectively, leaving $T$ plus the other terms. The checker first uses §1. For $b\ge a$ it uses $T(db)\ge0$. When $a\le b<1$,
$$
 H(-db)=\frac{(1-b)^2+P_L(-b,1)(a-K_L(-b,1))_+^2/a}{1-a}.
$$
This follows by conditioning on dissent. For $|b|<a$, if $K_L(b,1)\ge a$ the exact clipped formula replacing the subtraction in §1 is
$$
 H(db)=\frac{(a-b)U(b)}{4aD_L(b,a)(1-a)},\qquad
 U(b)=4(1-a)(1+b)-(a^2-b^2)(1+L^2b^2)-2Lb[(a-b)^2+2b(1-ab)] .
$$
It follows by factoring $4aD_L(b,a)(1+b)^2-(a+b)(D_L(b,a)+a+b)^2$.

For $0\le b<a$ put $D_j=D_L(b,j)D_L(-b,j)$ and $F_j=(j^2-b^2)(1-Lb^2)^2/D_j$. These are the [moment increments](../moment/README.md). With $p_\pm=P_L(\pm b,1)$, $k_\pm=K_L(\pm b,1)$, conditioning directly on the stronger ballot gives
$$
 (1-a)T(db)=\sum_\pm p_\pm(a-k_\pm)_+^2/a-F_a .
$$
Hence one may keep only the dissent term for a lower bound. When $k_+\ge a$, even dropping both terms suffices if $\alpha U(b)D_L(-b,a)\ge4a(a+b)(1-Lb^2)^2$ by cancellation of $a-b$. A further exact expression is
$$
 aT(db)=F_1+\frac{4a(1+a)(1-Lb^2)^3}{D_1D_a}-a+b^2
 -\sum_\pm p_\pm(k_\pm-a)_+^2/(1-a).
$$
To obtain it use $(a-k)_+^2=(a-k)^2-(k-a)_+^2$ and take the divided difference of $F_1,F_a$. In each loss term restrict $a$ to at most the upper endpoint for $k$ or take zero. The forms agree at copying equality.

Run `sh n7/six_last/run.sh` from the project root. [Exact diagnostic tests](check.py) independently evaluate state likelihoods, including copying thresholds.
