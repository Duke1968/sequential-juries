# Three local inequalities for the constant term

Use the notation of [the assembly](assembly.md) with the exact denominator $A^0 A$ in $W_*$. Here $J$ denotes the lower bound in [the moment argument](moments.md). Put
$$
 F=E-W_*,\qquad F_i=F^{(i)}(0)/i!,\qquad
 M_*=\frac3{40}h^5+\frac{21}{100}h^3p^2,
$$
where we differentiate in $t$ at fixed $p,h$. We show for $1/2\le h\le1$, $0\le p\le h/2$ that
$$
\begin{aligned}
 G_*&=F_2-M_*\ge p^2/125,\\
 A_*&=F_0-M_*+pJ/2-2h^3/5+11hp^2/10\ge p^2/125+1/200,\\
 B_*&=F_0+F_1+M_*+pJ/2-4h^3/5+3hp^2/10\ge 1/500+3(2p/h)^2/1000-p^2/125.
\end{aligned}\tag{1}
$$
Use $t^2 F_2\ge (2t-1)(M_*+p^2/125)$. The excess over the target before adding the remainder is at least
$$
 (1-t)(A_*-p^2/125)+t(B_*+p^2/125)
 \ge .002+.003(2p/h)^2 .
$$

For checking the algebra below, take three terms of each factor in $F$. For $v=(b+j)/(2+tj(b-j))$ use $v_i=(b+j)(-j(b-j)/2)^i/2$ and for a quotient use
$$
 (a/b)_i=(a_i-\textstyle\sum_{k=1}^i b_k(a/b)_{i-k})/b_0.
$$
For either sign $j=\pm p$, write $U_j=v(h)$, $V_j=v(1)$,
$$
 I_j=(1+j)(2h-1-j+tj h(1-j)),\qquad
 \kappa_j=\frac{2(1-tj^2)}{(2+tj(h-j))(2+tj(1-j))}.
$$
Then $X,Y$ are $I_j(1+\kappa_j)$ and $w_A,w_S$ are $I_j[\kappa_j(h+U_j+V_j)-U_j]$, in that order. Write $u=h-1/2$, $e=1-h$.

## Curvature at zero

Write $16384G_*=\sum g_i p^i$. The constant and linear parts satisfy
$$
\begin{aligned}
 320g_0={}&4587+36870u+103680u^2-40960u^3-418560u^4\\
 &-398976u^5-75520u^6+17920u^7+16640u^8+2560u^9,\\
 32g_1={}&45+7404u+25896u^2+31184u^3+10944u^4\\
 &+4160u^5+6016u^6+(1792-256u)u^7 .
\end{aligned}
$$
Both are positive. The first expression is at least $4587+36870u-76032u^2$, positive at both endpoints and concave. Next,
$$
 25g_2=23184+31248e+e^2[144052-473959e+410300e^2-129150e^3+(22200-5000e)e^4].
$$
The bracket exceeds $-20000$ by completing the square after replacing $410300-129150e$ by $345725$. Thus $25g_2\ge23184$. With $k=h-3/4$,
$$
 -512g_3=1411153+3232k-k^2(3151088+3125760k+826624k^2-294912k^3-110592k^4)
$$
gives $g_3\ge-2800$ since $|k|\le1/4$.

All higher odd terms help, since
$$
 g_5=2(334+2252e-706e^2-1217e^3+367e^4),\quad
 g_7=4(415-110h-173h^2),\quad g_9=606.
$$
The high even terms after removing $p^4$ decrease in $p^2$ since
$$
 g_6=-10663h^3-4655h^2-8421h-11589,\qquad g_8=3(3591h+2927),
$$
so $g_6+2g_8p^2<0$. At $p=h/2$ the resulting lower bound satisfies
$$
 16(g_4+g_6h^2/4+g_8h^4/16)
 =40866+1059e+(106256-195866e)e^2+(80270-5865e)e^4\ge40866.
$$
This leaves $23184/25-2800p+2500p^2$, decreasing up to $1/2$ where its value exceeds $16384/125$.

## First endpoint

At fixed $p$,
$$
\begin{aligned}
 4800\,\partial_h^2 A_*={}&120p^3+(13080u^2+2277u-19493/2)p^2\\
 &+(180u^2+4140u+2565)p-4200u^3-10800u^2-10395u-1095/2\\
 \le{}&-5200p^2+2565p-1095/2<0.
\end{aligned}
$$
It suffices to check $h=1,1/2,2p$ on the indicated domain. At $h=1$,
$$
 3840 A_*=126+546p+p^2(-6852/5-852p+3270p^2+90p^3)
 \ge126+546p-1427p^2>40
$$
by completing the square. At $h=1/2$,
$$
 3840 A_*=1221/4-1077p/4+p^2(18699/20-288p+4725p^2/2+90p^3)>200
$$
since $p\le1/4$. On $p=h/2$,
$$
 3840 A_*=\frac{385521}{1280}+\frac{25633}{64}u-\frac{2385}{32}u^2
 -\frac{8709}4u^3-\frac{16619}{16}u^4+\frac{5083}{20}u^5+218u^6
 \ge300+400u-1424u^2>140.
$$

## Second endpoint

Locally write $61440 B_*=\sum b_i p^i$, $\ell=h/2$ and $Q(p)=(61440B_*-b_0)/p$. We show that $Q$ lies above its chord. In fact its difference from the chord is $-p(\ell-p)$ times
$$
 b_3+b_4(p+\ell)+\sum_{i=5}^7 b_i\frac{\ell^{i-2}-p^{i-2}}{\ell-p}.
$$
Here $b_5=60(132-71h^2-26h)$, $b_6=30(1459h+1195)$, $b_7=2340$ are positive. Bound each quotient by $(i-3)\ell^{i-4}(p+\ell)$ by retaining its first term $\ell^{i-3}$ and bounding each remaining term by $p\ell^{i-4}$. With $D=b_4+2\ell b_5+3\ell^2 b_6+4\ell^3 b_7$ this gives an upper bound $b_3+(p+\ell)D<0$ since
$$
\begin{aligned}
 16D&=366840u^3-52980u^2-935790u-174555<0,\\
 64(b_3+\ell D)&=994800u^4+479760u^3-2894928u^2-2953188u-56187<0.
\end{aligned}
$$
Thus it suffices to bound $b_0$, $b_0+p b_1$ and the value at $\ell$ from below.

First,
$$
 b_0/6=26+971e+2274e^2-6403e^3+5180e^4-1483e^5+270e^6-40e^7
 \ge26+971e-40e^2
$$
by $2274-6403e+4438e^2>-40$. Further,
$$
 b_1=-17853/16+43407u/4+17349u^2/4+5982u^3+3717u^4+780u^5-180u^6.
$$
For $u\ge1/8$ this is positive. Otherwise $e>3/8$ and $b_0>2000$ covers the possible loss of at most $560$.

Finally at $p=\ell$,
$$
 9830400 B_*=53331-662080e+e^2[8528905-16946550e+12776805e^2
 -2239316e^3-1165345e^4+417450e^5].
$$
The bracket exceeds $8528905-16946550e+11350000e^2$, hence exceeds $4200000$ up to $e=1/4$ and $2800000$ thereafter. Completing the square in the first range and using $2800000e>662080$ in the second gives $9830400 B_*>26000$. For the sharper bound at $\ell$, the bracket exceeds $6000000$ up to $e=.16$. Adding $9830400\,h^2/500$ to the expression for $9830400B_*$ thus gives the lower bound
$$
 72991-701402e+6000000e^2>49152
$$
by completing the square. For $.16\le e\le1/4$ use $4200000e>662080$ and beyond that use the preceding estimate. Hence $B_*(\ell)+\ell^2/125\ge.005$.

Finally put $x=p/\ell$. The chord comparison for $Q$ yields
$$
 61440 B_*(p)\ge (1-x^2)b_0+(1-x)p b_1+x^2\,61440 B_*(\ell).
$$
The first two terms together are at least $(1-x^2)61440/500$ by the bounds on $b_0$ and $b_0+p b_1$. Adding $61440p^2/125$ proves the last part of (1).
