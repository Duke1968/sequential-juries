# Moving the unit voter from sixth to third

**Theorem.** Normalize by $p=a_6$, put $t=p^2$, $C=a_7/p$, and suppose $2\le C\le5/2$. On the entire region
$$
 0<x<y<q<1,\qquad q\ge11/20,\qquad 0<e<c<1,
$$
the order $(x,y,1,C,c,q,e)$ strictly improves on $(x,y,q,C,c,1,e)$. This comparison keeps $c,e$ fixed even if $e>q$. It uses a computer-assisted derivative bound. All decimals are rational.

Write $z=q+s_0$, $d=1-s_0$ for $0\le s_0\le1-q$, so $z+d=1+q$. Use a dot for differentiation along this path. Condition on an opening pair, reflecting so its second vote is positive. The incoming normalized magnitude $v$ is at most $3q/4$ on agreement and $q/2$ on a split. Indeed a confirmation leaves at most $(y+x/2)/2$ and dissent at most $y/2$. For either history we prove
$$
 \dot F>.42(z-d),\qquad F=4C[(\rho_{\rm conditional}-1/2)/p-C/4]. \tag{1}
$$
The right side integrates to zero over the exchange. The conditional scores are continuous piecewise rational, including at copying thresholds. Integrating on smooth pieces and averaging the two histories proves strict improvement.

## 1. The derivative through voter five

For signed normalized prior $a$ toward a ballot of ability $b$ use
$$
 D(a,b)=2+ta(b-a),\quad P(a,b)=(b+a)D(a,b)/(4b),\quad K(a,b)=(b+a)/D(a,b).
$$
On an informative ballot $P$ is its probability and $K$ the resulting magnitude. At $|a|\ge b$ copy. The conditional gain in correctness divided by $p$ is $g(b,x)=(b-x)_+^2/(4b)$ at magnitude $x$. The following derivatives use subscripts 1,2 for signed prior and ability.
$$
 P_1=\frac{2+t(b^2-3a^2)}{4b},\qquad P_2=\frac{-a[2-t(b^2+a^2)]}{4b^2},\qquad
 K_1=\frac{2-t(b^2-2ab-a^2)}{D^2},\quad K_2=\frac{2(1-ta^2)}{D^2}.
$$

By the [gain identity](../opening/README.md), $F$ equals the second moment just before $C$ plus the contributions of voters five through seven. The [one-step moment formula](../moment/README.md) bounds the derivative of that second moment below by $z(1-tv^2)/2$ since $v<z$ throughout.

For each sign $i=\pm1$ of vote three let
$$
 u=K(iv,z),\quad P_0=P(iv,z),\quad h=K_2(iv,z),\quad
 k=K(-u,C),\quad W=(C-u)D(-u,C),\quad s=hK_1(-u,C).
$$
Then $\dot u=h$ and $\dot k=-s$. Only dissent by $C$ permits later gains, since confirmation leaves magnitude at least one. The scaled weight through this dissent and its negative derivative are
$$
 B=P_0 W,\qquad A=-\dot B=P_0 h[2+t(C^2-3u^2)]-P_2(iv,z)W .
$$
Here $W=4CP(-u,C)$. The suffix starts at bias magnitude $k$.

At every stage call the negative derivative of a weighted gain its cost. If $k\ge1$ all costs vanish. If $k<c$ the cost of voter five is
$$
 \frac{c-k}{2c}\left[A(c-k)/2-Bs\right]. \tag{2}
$$
Let $j=1$ denote confirmation by voter five and $j=-1$ dissent. On opening agreement retain only $j=i$, since the histories through $C$ are $+++-$ and $++-+$ and the trailer must win the fifth vote. On an opening split the tally after four is tied, so retain both signs. Set
$$
 x_0=K(jk,c),\quad r=jsK_1(jk,c),\quad
 B_1=BP(jk,c),\quad A_1=AP(jk,c)+jsB P_1(jk,c).
$$
Thus $\dot x_0=-r$, $\dot B_1=-A_1$. When $k\ge c$, voter five copies, with zero cost. Then only $j=1$ has mass and one uses $x_0=k,r=s,B_1=B,A_1=A$ if the vote remains live.

## 2. Voters six and seven

If $x_0<d$ the sixth cost is
$$
 m[A_1(d-x_0)/2+B_1(1-m-r)],\qquad m=(d-x_0)/(2d). \tag{3}
$$
On opening agreement, the trailing side needs both last votes, so only confirmation by $d$ permits $e$ to vote. On an opening split the fifth voter has given the lead to the posterior favorite, so only dissent by $d$ permits $e$. Write $\sigma=+1,-1$ respectively. Put
$$
 \begin{aligned}
 u_1&=K(\sigma x_0,d),&P_*&=P(\sigma x_0,d),\\
 D_y&=K_2(\sigma x_0,d)+\sigma rK_1(\sigma x_0,d),&
 D_w&=A_1P_*+B_1[P_2(\sigma x_0,d)+\sigma rP_1(\sigma x_0,d)] .
 \end{aligned}
$$
These are $D_y=-\dot u_1$ and $D_w=-\dot{(B_1P_*)}$.

We have $D_y>0$. Indeed $h\le2/(2-.75\cdot1.75/4)^2<.75$ and $0<K_1(-u,C)\le1/2$, by $tC^2<1$ and $3u^2<C^2$ for $u\le7/8$. Also $K_1(\pm k,c)\le.75$, by
$$
 K_1(a,b)=1/2+\frac{t(3a^2-b^2)-t^2a^2(b-a)^2/2}{D(a,b)^2},
$$
using $|a|\le b\le1$, $D\ge3/2$. Thus $|r|\le.375$ even on copying by $c$, and $D(\sigma x_0,d)^2 D_y\ge 1.5-.375(2+2t)>0$.

The seventh cost, when $e>u_1$, is
$$
 \frac{e-u_1}{2e}\left[(e-u_1) D_w/2-B_1P_*D_y\right].
$$
If positive then $D_w>0$ and both factors increase with $e$. Using $e\le c$ gives an upper bound including the inactive case
$$
 \frac{(c-u_1)_+}{2c}\left[(c-u_1)_+ D_w/2-B_1P_*D_y\right]_+. \tag{4}
$$
If instead $x_0\ge d$, voter six copies. This is possible only on the high branch $j=1$, since the low magnitude is at most $1/2<d$. Here $r\ge0$, so the total cost after voter five is at most $(A_1)_+ g(c,x_0)$ on agreement and zero on a split. These arguments make no comparison between $e$ and $d$.

## 3. Reproducing the certificate

Run `sh n7/dmove/run.sh`. The [verifier](verify.cpp) uses integer interval arithmetic and signed overflow traps. For each history it sums (2)–(4) with the copying alternatives, maximizing over any unresolved branch conditions. It accepts a closed box only if the sum of the two upper costs for $i=\pm1$ is strictly below the lower bound on
$$
 (.08-tv^2/2)z+.42d .
$$
This proves (1). The agreement calculation takes **528 boxes**, maximum depth 19. The split calculation takes **730,751 boxes**, maximum depth 31.

* Start with $(v,z,d,t,C,c)$ in $[0,\nu]\times[.55,1]^2\times[0,.25]\times[2,2.5]\times[9/16,1]$ for $\nu=3/4,1/2$ respectively. Since $k\ge (2-7/8)/2=9/16$, a smaller $c$ always copies and can be replaced by $9/16$ with $e$ unchanged. Enforce $t\le1/C^2$, $z+d-1\ge\max(.55,v/\nu)$ by endpoint propagation. Discard only empty boxes.
* Use multiples of $2^{-24}$ and round outwards. On an active vote intersect the prior and ability ranges with $|a|\le b$. For $a\ge0$, $P(a,b)$ increases in $a,t$ and decreases in $b$, with $P(-a,b)=1-P(a,b)$. The magnitude $K(a,b)$ increases in $a,b$ and decreases in $t$, while $K(-a,b)$ decreases in $a$ and increases in $b,t$. Use $0\le K(-a,b)\le b/2$, $a\le K(a,b)\le b$. These follow directly from the formulas in §1. For $K(-u,C)$ move $u$ to its endpoint first at the actual $t,C$, then $C$ and finally $t$. This avoids using monotonicity in $u$ at enlarged corners where $tC^2>1$. The enlarged denominators stay positive. Restrict $K_1(-u,C)$ to $[0,1/2]$ and $D_y$ to nonnegative values.
* If a range for $k$ straddles one, restrict to $k\le1$ for live costs. The copying alternative at $k=1$ includes zero. When $c$ copies impose $k\ge c$ and use $\min(c,k)$ as the upper ability for $e$. When $d$ copies use $\max(x_0,d)$ as its input in the gain bound. At all thresholds use the one-sided formulas. The scores agree at the threshold since the excluded vote has mass zero and the certain vote leaves the prior unchanged. The functions are piecewise rational with finitely many pieces. On smooth active pieces $s>0$, $|r|<1$, $D_y>0$ also rule out an interval of threshold contact for the fifth, sixth, or seventh voters.
* Bisect unresolved boxes in the widest coordinate after multiplying widths by $5,4,6,8,3,7$, respectively. Use both closed halves at the rounded-down midpoint. Failure to certify by the depth or visit limits halts the program with an error.

The independent [rational diagnostics](check.py) differentiate the entire stopped tree using dual numbers at 240 profiles, including 32 with $e>d$. They also compare 120 seven-voter orders by direct state likelihoods. Neither test enters the proof.
