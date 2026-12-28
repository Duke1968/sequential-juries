# Active rotation with no gain after an opening split

**Theorem.** Normalize as in the [copying case](../low/README.md). Suppose
$$
 0<x\le h<1,\qquad h\ge K(x/2,1),\qquad
 z\le K(-K(-x/2,1),h),\qquad 0<w\le z .
$$
Then $(x,h,1,z,w)$ is strictly better than $(x,1,h,z,w)$. More generally, at **any** $z\ge w>0$ with $z\le1$, the baseline difference pays for the entire possible loss after first-pair agreement. This last assertion omits both orders' suffix gains after a split.

## Notation and one posterior contraction

Write $p=x/2$, $d=1-h$, and use the [conditional formulas](../common/README.md) of the model. For second ability $b\in\{1,h\}$ put
$$
 D_b=2+tp(b-p),\quad U_b=(b+p)/D_b,\quad P_b=(b+p)D_b/(4b),
$$
$$
 E_b=2-tp(b+p),\quad M_b=(b-p)/E_b,\quad Q_b=(b-p)E_b/(4b).
$$
Here $U_b,M_b$ are the agreement and split magnitudes. Both third voters are active, including a possible threshold. Call the new and old agreement-then-dissent masses $a,b_0$ and their magnitudes $r,s_0$. Set
$$
 \alpha=1-U_h,\quad \beta=h-U_1,\quad
 H=2-tU_h(1+U_h),\quad H_0=2-tU_1(h+U_1).
$$
Thus
$$
 a=P_h\alpha H/4,\quad r=\alpha/H,\qquad
 b_0=P_1\beta H_0/(4h),\quad s_0=\beta/H_0.
$$
Moreover $a\ge b_0$, $r\ge s_0$ by monotonicity of $P,K$.

Crucially $H_0\le H$. Indeed
$$
 m=(U_1-U_h)/d=2(1-tp^2)/(D_1D_h)\le1/2,
$$
and $U_1(h+U_1)-U_h(1+U_h)=d[m(h+U_1+U_h)-U_h]$. This is nonnegative since
$$
 2(1-tp^2)\frac{h+U_1+U_h}{h+p}
 \ge \frac32\left(\frac23+\frac89\right)>D_1
$$
by $p\le h/2$ and $D_1\le9/4$. In particular
$$
 X=16h b_0\frac{r-s_0}d\le\bar X=\frac32(1+p)[hD_1-1-p],\quad
 Y=16h a\frac{r-s_0}d\le\bar Y=\frac32(h+p)(D_h-h-p).
$$
For $X$ use $b_0\le P_1\beta H/(4h)$, and for both estimates use $r-s_0\le(\alpha-\beta)/H=d(1+m)/H$.

## Two baseline bounds

Scale value differences by $16h/d$. Let $B$ be the scaled new minus old difference through vote three, using half the expected posterior magnitude. If $G_b$ denotes the second posterior's second moment, the one-voter identity gives
$$
 B=4h-4G_1-4h(G_1-G_h)/d.
$$
Write $q=tp^2$, $L=1-q$, $J_b=(1+L)^2-t^2p^2b^2$. Then
$$
 G_b=p^2+(b^2-p^2)L^2/J_b,\quad
 \frac{G_1-G_h}{d}=\frac{4(1+h)L^3}{J_1 J_h}.
$$
Since $J_b\ge L(4-q)$,
$$
 L^2/J_1\le (1-q)/(4-q)\le1/4-3q/16,\qquad
 4L^3/(J_1J_h)\le4(1-q)/(4-q)^2\le1/4-q/8.
$$
Consequently
$$
 B\ge C=3h-1-h^2-3p^2+tp^2[3(1-p^2)/4+h(1+h)/2].
$$

Define $T$ as the scaled **old minus new** difference of mass times posterior magnitude on the history of a split then a third vote agreeing with the second. The posterior favors the side opposite vote one precisely on this history and the agreement-then-dissent history. Hence
$$
 16h(ar-b_0s_0)/d=B+T .
$$
Set $f=1-p$, $g=h-p$. Direct expansion gives
$$
\begin{aligned}
 T&=\frac1d\left[ f\frac{(hE_1+f)^2}{E_1}-g\frac{(E_h+g)^2}{E_h}\right]\\
 &=\bar T+tp\left[\frac{(1+p)(f^2+fg+g^2)}{2E_1}+\frac{g^3}{E_1E_h}\right],\\
 \bar T&=\frac{1+h+h^2+(1+h)p-p^2}{2}-tp^3(1+h)>0.
\end{aligned}
$$

## Agreement gain and discriminant

Write $J(k)$ for the last-vote correction when the posterior magnitude $k$ opposes the majority. Then $J\ge0$, $J(k)=0$ for $k\ge z$, and $-J'(k)\le L_0=(1+t)/24$. For completeness, on an active piece put $n=k/z$, $A=1+n$, $W=w/z$, $T_0=tz^2$, $D=2+T_0 n(1-n)$, $E=WD$ and $q=A/E<1$. Then
$$
 J(k)=zA(E-A)^2/(16E),\quad
 -16J'(k)=-E(1-q)(1-3q)+AWT_0(2n-1)(1-q^2).
$$
Use $E\le2+T_0/4$, $(1-q)(1-3q)\ge-1/3$, $1-q^2\le2(1-n)$ and $2(2n-1)_+(1-n)\le1/4$. Integration and $a\ge b_0$ bound the scaled gain difference below by $-L_0 X$.

For $z\ge r$, a lower bound on the scaled baseline plus agreement gain difference, multiplied by $4z$, is therefore
$$
 Q(z)=4(B-L_0X)z+\frac{16h}d\,[a(z-r)^2-b_0(z-s_0)^2].
$$
For $z<r$, the old fourth-vote gain increases with $z$ and the new one is zero throughout $[0,r]$. Thus the bound $Q(r)/(4r)$ suffices on that interval.

Unless $a=b_0$, the quadratic has positive leading coefficient. One quarter of the negative discriminant is
$$
 4(B-L_0X)(T+L_0X)-XY,
$$
by the identity $(ar-b_0s_0)^2-(a-b_0)(ar^2-b_0s_0^2)=ab_0(r-s_0)^2$. In fact $a>b_0$ by strict increase of the third dissent probability. The scalar inequalities below make the last display strictly positive. This proves the general assertion. For the theorem's range of $z$, every old third-vote posterior following an opening split is at least $z$, so no old gain was omitted.

## A linear comparison

Set $\ell=5/2-11h/8-p+t/2>0$. It suffices to prove
$$
 A=4C-(\ell+4L_0)\bar X>0,\qquad D=\ell\bar T-\bar Y>0 .
$$
These hold on the larger region $1/2\le h\le1$, $0\le p\le h/2$, $0\le t\le1$. Both are concave in $t$, since $\bar X$ increases and $\bar T$ decreases with $t$. Only $t=0,1$ remain.

* $A$ is concave in $p$. At $t=0$, $8 A_{pp}=15h-72p-176<0$. At $t=1$,
$$
 -8 A_{pp}=(99p-32)h^2+(144p^2-240p-71)h+288p^2+72p+112 .
$$
This decreases in $h$ since its derivative is negative at $0,1$. At $h=1$ it is $432p^2-69p+9>0$.
* $D$ decreases in $p$. At $t=0$ the derivative times 16 is convex in $p$ and equals $-19h^2+49h-36$ at $0$ and $-10h^2+45h-36$ at $h/2$, both negative. At $t=1$,
$$
 16D_p=64(h+1)p^3+(66h^2-78h-48)p^2+(6h-16)p-43h^2+53h-32.
$$
The first two terms sum to at most $4p^2$ since $p\le1/2$ and $66h^2-46h-16\le4$. The linear term covers this and the constant is negative.

Write $u=1-h\in[0,1/2]$. Substitution yields the following positive endpoint values.

| Expression | $t=0$ | $t=1$ |
|---|---|---|
| $16A(0)$ | $h(2h+31)$ | $2h^2-h+16$ |
| $128A(h/2)$ | $2h(135u^2+190u+7)$ | $45u^5+u^2(572-544u-105u^2)+147u+13$ |
| $64D(h/2)$ | $(3u+1)(25u^2-8u+3)$ | $3[u^4(22-5u)+7u^3+u(26-21u)+3]$ |

The parentheses are nonnegative on the stated range, with strict positivity of each entry.
