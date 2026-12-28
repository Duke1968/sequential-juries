# The strongest voter cannot be sixth

Consider the [six-observation objective](../single/README.md) with quota four. Stop as soon as a side has four votes, or after all six votes, and choose the posterior favorite. Normalize by the strongest ability $M$ and put $t=M^2$.

**Theorem.** For every ordered prefix of three voters and any $0<w,e<1$, replacing the suffix $(w,e,1)$ by $(1,e,w)$ strictly improves the value. This excludes every sixth-place strongest voter on the full domain. The proof uses a four-parameter integer interval certificate. A [separate fifth-position exchange](fifth.md) handles three complementary regions.

## 1. Three conditional comparisons

Use magnitudes in units of $M$ and four times the advantage over chance divided by $M$ as score. At magnitude $u<b$, a voter of ability $b$ leaves magnitude $K(\pm u,b)$ on confirmation or dissent, with respective probabilities $P(\pm u,b)$, where
$$
 D(v,b)=2+tv(b-v),\qquad K(v,b)=(b+v)/D(v,b),\qquad
 P(v,b)=(b+v)D(v,b)/(4b).
$$
For $u\ge b$ the voter confirms with certainty and the magnitude stays $u$. The expected immediate score increment is $g_b(u)=(b-u)_+^2/b$. These formulas follow by [direct integration](../suffix/README.md#two-consecutive-votes-against-the-leader).

After three votes let $A(u),B(u),C(u)$ be the new conditional score minus the old divided by $1-w$ in the following cases.

* $A$ has a 2–1 tally with the leader favored by the posterior.
* $B$ has a 2–1 tally with the trailer favored.
* $C$ has a 3–0 tally.

Put $L=1/10$ for $w<1/2$ and $L=19/100$ otherwise. The [verifier](sixth.cpp) proves
$$
 A(u)>0\ (0\le u\le7/8),\qquad
 B(u)>-L\ (0\le u\le1/2),\qquad
 C(u)>L\min(1,(1-u)/u)\ (0\le u\le7/8),                        \tag{1}
$$
using the first entry in the minimum at zero.

These suffice. Every vote leaves the public favorite on its own side. After two split votes the third gives case $A$. After two agreeing votes let the magnitude be $r$ and the third ability $z$. For $z\le r$ only $C$ occurs. For $z>r$ the two cases are $C$ at $h=K(r,z)$ and $B$ at $s=K(-r,z)$. We have $r\le3/4$, $h\le(1+r)/2\le7/8$, $s\le z/2\le1/2$, and
$$
 \frac{P(-r,z)}{P(r,z)}
 \le\frac{z-r}{z+r}\le\frac{1-r}{1+r}
 \le\min(1,(1-h)/h).
$$
Thus the gain on agreement strictly covers every possible loss on dissent. Summing over the opening pair proves the theorem.

## 2. Remaining gains after vote four

At input $v$ to voter five (ability $e$), write $r=K(v,e),s=K(-v,e),p=P(v,e)$ on the active piece. For final ability $a$, three possible remaining gains are
$$
 \begin{aligned}
 F_a(v)&=g_e(v)+p g_a(r)+(1-p)g_a(s),\\
 G_a(v)&=g_e(v)+(1-p)g_a(s),\\
 H_a(v)&=g_e(v)+p g_a(r).
 \end{aligned}                                                    \tag{2}
$$
At $v\ge e$ use $F_a=H_a=g_a(v)$, $G_a=0$. Here $F$ is used on a tie after four votes, $G$ after 3–1 with the leader favored, $H$ after 3–1 with the trailer favored. In particular, after unanimity and a dissent, only a **confirmation** by voter five leaves the final ballot live.

For fourth ability $b$ write $R_b=K(u,b)$, $S_b=K(-u,b)$ and $p_b=P(u,b)$, with $R_b=u$, $p_b=1$ on copying. Add to $g_b(u)$ the $p_b,1-p_b$ weighted average of the indicated entries.

| Case | Confirmation | Dissent |
|---|---|---|
| $A$ | $G_a(R_b)$ | $F_a(S_b)$ |
| $B$ | $F_a(R_b)$ | $G_a(S_b)$ |
| $C$ | $0$ | $H_a(S_b)$ |

Take $(b,a)=(w,1)$ for the old order and $(1,w)$ for the new. The first test uses this table directly, comparing the unnormalized difference to $1-w$ times the target in (1). This suffices for the fourth-ballot copying piece.

For old cells with $F,G$ the verifier uses
$$
 F_1(v)=(1-v)^2+J_e(v^2),\qquad
 G_1(v)=(1-p)(1+s)^2\quad(v<e),
$$
where $J_e(X)=(e^2-X)_+(1-tX)^2/[(2-tX)^2-t^2Xe^2]$ is the [second-moment increment](../moment/README.md#1-one-observation). Indeed $2T_1|\cdot|(v)=1+v^2$, and $g_e(v)=4(1-p)s$ on the active piece. Both $F_1,G_1$ decrease weakly in $v$ and increase weakly in $e$, since $1-p,s$ have those monotonicities and $J_e$ decreases in $X$ and increases in $e$. Also $J_e$ decreases in $t$ by differentiation, as in [the rotation proof](../five_tail/README.md#2-the-worst-fifth-voter). For $H$ use (2) directly.

## 3. Secants when $u<w$

Write $v,V$ for old and new magnitudes following the same fourth-ballot sign. The three exact normalized differences are
$$
 d=\frac{V-v}{1-w}
   =\frac{2(1-tu^2)}{D(\pm u,w)D(\pm u,1)},\quad
 Q=\frac{p_w-p_1}{1-w}=\frac{u[2-t(w+u^2)]}{4w},\quad
 \ell_w(u)=\frac{g_1(u)-g_w(u)}{1-w}.
$$
Here $\ell_w(z)=1-z^2/w$ for $z\le w$ and $(1-z)^2/(1-w)$ otherwise. It decreases with $z$ and increases with $w$. For a continuation $Z\in\{F,G,H\}$ set
$$
 \mathcal L_Z=\frac{Z_1(v)-Z_w(V)}{1-w}.
$$
Let $f,g$ denote the new values on confirmation and dissent from the table. The normalized improvement is
$$
 \ell_w(u)+Q(g-f)-p_w\mathcal L_{\rm confirm}
                     -(1-p_w)\mathcal L_{\rm dissent}.             \tag{3}
$$
The zero entry has zero loss. In $A,B$ the code may use the direct upper bound on each loss when $w$ is bounded away from 1.

In each loss split at $Z_1(V)$. The last-ability contribution is the sum in (2) with $g_e$ dropped and each $g_a$ replaced by $\ell_w$, including the copying convention. For the input contribution multiply $d$ by an upper bound on $[Z_1(v)-Z_1(V)]/(V-v)$, as follows.

* For $F$, use $2-(v+V)m$. By convexity the secant of $X+J_e(X)$ on $[v^2,V^2]$ is at least
$$
 m=\beta(te^2)+9tv^2/32,\qquad \beta(T)=(12-4T+T^2)/16
$$
  if $v<e$. This follows by integrating the [curvature lower bound](../five_tail/README.md) $9t/32$ from zero. On copying take $m=1$. On a mixed interval one may take the minimum lower bound since $v\le15/16$ and $3/4+9(15/16)^2/32<1$.
* For $G$ use zero when $v\ge e$. Otherwise set $b=\min(V,e)$, $s=K(-v,e)$, $r=K(-b,e)$. Subtracting the two active formulas in (2) gives the following upper bound.
$$
 2-\frac{v+b}{e}
 +\frac{[2+t(e^2-v^2-vb-b^2)](1-r)^2}{4e}
 -\frac{(e-v)[2+t(vb-e(v+b)-e^2)](2-s-r)}
 {4eD(-b,e)}.
$$
  This is the exact negative secant on $[v,b]$. The remaining piece is constant and $G_1$ decreases. All formulas allow limits at equal endpoints. With very small $e$ the code uses the direct alternative or subdivides.
* For $H$ use $2(1-v)$ on copying. On the active interval $z\in[v,\min(V,e)]$ use
$$
 -H_1'(z)\le2(1-z/e)+2P(z,e)(1-K(z,e))K_z(z,e),\qquad
 K_z=\frac{2+t(z^2+2ze-e^2)}{D(z,e)^2}\le1.
$$
  This drops the nonpositive contribution from $-P_z$. If $e$ can vanish, drop $-2z/e$ too. Take the larger bound when the interval can touch both pieces.

## 4. A smooth part of case $A$

The narrowest margins occur near zero input with large $w,e$. On $u\le1/4$, $w\ge3/4$, $e\ge5/8$, all fourth and fifth votes use active formulas and the last vote also does on every live path. Indeed the fourth confirmation reaches at most $5/8$ and dissent at most $1/2$. A fifth confirmation after a fourth confirmation stops, and the other three paths have magnitude at most $3/4$.

Here the checker can bound the same score by a centered first-order expansion. Let $a,b$ be the old and new fourth confirmation magnitudes, $c,d$ the two dissent magnitudes. Write a dot for new minus old divided by $1-w$. Instead of gains use the entire conditional score
$$
 Y_h(v)=\frac{(e+v)^2}{2e}+
 P(-v,e)\left(h+\frac{K(-v,e)^2}{h}\right),\qquad
 Z_h(v)=h+\frac{M_e(v^2)}h,\qquad M_e(X)=X+J_e(X).
$$
Use $Y$ after confirmation, $Z$ after dissent. The first term of $Y$ is the stopped score weighted by fifth confirmation probability. Then
$$
 A=p_1\dot Y+(1-p_1)\dot Z-Q[Y_1(a)-Z_1(c)].
$$

For $r=K(-a,e)$ and $s=K(-b,e)$, put
$$
 j=\frac{2+t(e^2-a^2-ab-b^2)}{4e},\qquad
 k=\frac{2+t(ab-e(a+b)-e^2)}{D(-a,e)D(-b,e)}.
$$
The function named `leading` uses direct subtraction in the form
$$
 \begin{aligned}
 \dot Y&=\dot a\left\{\frac{2e+a+b}{2e}-j(1+r^2)
        -P(-b,e)(s+r)k\right\}+P(-b,e)(s^2/w-1),\\
 \dot Z&=M_e(d^2)/w-1+(c+d)\dot c\,m .
 \end{aligned}
$$
For $B=te^2,C=tc^2,F=td^2$ and $D_*(z)=4-(4+B)z+z^2$,
$$
 M_e(X)=\frac{e^2+(3-2B)X-2tX^2}{D_*(tX)},\quad
 m=\frac{12-4B+B^2-(8+B)(C+F)+(5+4B)CF}{D_*(C)D_*(F)} .
$$
This is the exact secant in the squared input, by expansion. All formulas extend smoothly to $w=1$ on the indicated subbox. Evaluating them with interval values and four first derivatives by the sum, product and quotient rules encloses the gradient on each box. Add its interval dot product with the displacement from a grid midpoint to the midpoint score. The fundamental theorem of calculus gives the enclosure, used only if its lower endpoint is positive.

## 5. Computation and limits

Run `sh n7/six_late/run.sh sixth` for this certificate, or `sh n7/six_late/run.sh` for both certificates. The [C++ checker](sixth.cpp) uses the [outward fixed-point primitives](../five_positions/fifth.cpp) at step $2^{-24}$ with signed overflow traps. On active ballots $K(v,b)$ increases with magnitude and ability and decreases with $t$ for confirmation. Dissent magnitude decreases with magnitude and increases with ability and $t$. Dissent probability decreases with magnitude and $t$ and increases with ability. The inherited enclosures apply these monotonicities to the prior and ability endpoints, allowing equality. The checker intersects with active and copying inequalities, takes both branches on a mixed box, and evaluates weighted averages at the adverse probability endpoint. The dormant formulas with division by zero are avoided on boundary cells.

Use closed boxes in $(u,w,e,t)$ with the ranges of (1), both halves for $w$, and $[0,1]$ for $e,t$. Each unresolved box bisects its widest weighted coordinate with weights $(4,3,3,1)$, keeping both closed halves. The tests include continuous or one-sided enclosures on the boundary. A zero lower bound never suffices.

| Case | $w$ lower half | $w$ upper half | Maximum depth |
|---|---:|---:|---:|
| $A$ | 90,718 | 159,339 | 32 |
| $B$ | 313,581 | 68,108 | 25 |
| $C$ | 3,770 | 4,296 | 23 |

The 639,812 accepted boxes are part of the proof. The [exact diagnostics](check.py) independently verify 960 conditional comparisons and 361 full exchanges including 241 threshold cases. Case $B$ can be negative by itself. For example, take physical input $1/8$ toward the trailer and old suffix $(49/100,3/8,1/2)$. The diagnostics also show a limit to applying this approach to position five. At abilities $(1,5,113,8019,8020,10000)/52000$, both $123465$ and $123564$ beat both $123654$ and $123645$ by over $65/10^6$. An earlier change in the prefix is needed to beat these words with a strongest-fourth order.
