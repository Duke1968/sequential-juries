# Maximal fifth ability after a split and confirmation

Use the assumptions of the [agreement estimate](agreement-all.md), with $t\ge1/4$. Evaluate the split derivatives at $W=1$. The bound applies to this conditional endpoint even when $w=z$ would violate $w\le x$.

## Expansion for both split histories

Put $m=M\le40/87<.46$. With $\sigma=+1$ for dissent, $-1$ for confirmation, use $D,k,n,h,e,\ell$ of [the split endpoint formula](split-endpoints.md). Write
$$
 A=D^2/4,\quad B=-\sigma e/8,\quad C=-\sigma[2+t(1-3m^2)]/8,
 \quad l=tk^2,\quad L=2(1-l),\quad E=L-lh/n .
$$
Let $F_\sigma$ include both fourth and fifth gains. Since $(1-\delta)\ell=(1+txm/2)/2$, the exact derivative gives
$$
 (1-\delta)F_\sigma=(1-\delta)X+(1+txm/2)Y ,
$$
$$
 X=A[n^2 E+4nh-2nh^2+(3-h)nh^2/E-lh(1-h^2/E^2)],
$$
$$
 Y=B[nE+4nh+3nh^2/E+l(1+2n)h(1-h^2/E^2)/n]
     -C[hE+2h^2+h^3/E] .
$$
Write $X+Y=P+Qh+Rh^2$. Substituting $E=L-lh/n$ gives
$$
 \begin{aligned}
 P&=L(A+B),\\
 Q&=2Al+2B(1+2l)-2C(1-l),\\
 R&=A(-4-l+2h)-4B-2C+l(B+C)/n\\
  &\quad+[(3-h)A+3B]n/E-Ch/E
         +lh[A-B(1+2n)/n]/E^2 .
 \end{aligned} \tag{1}
$$

## Confirmation

**Lemma.** For $\sigma=-1$, $(1-\delta)F_-\le2.4-.16t$.

We have $1\le A\le81/64$, $1/8\le B\le.27$, $C\ge.25$. Since $n\ge1/2$, $h\le.5$, $l\le n^2$ and $\sqrt l\le1/(2-m)<.65$, we have $E=2-l(1+n)/n\ge2-.65-.65^2>.92$. Thus $X\ge0$ and $X\ge Y$. For the latter compare $X/(nA)$ to $.27$ times the square bracket multiplying $B$, divided by $n$. The term $(n-.27)E$ and the terms in $h^2/E$ are favorable. From $4h-2h^2-.27\cdot4h\ge1.92h$ it remains to pay at most
$$
 \frac{l}{n^2}[n+.27(1+2n)]h\le1.81h .
$$
As $\delta\ge txm/2$, the weighted expression is at most $X+Y$.

First
$$
 P\le2.5-.71t+.10t^2,\qquad Q\le1.81t.
$$
Indeed $Al=t(1+m)^2/4$ and
$$
 1/4-B/A=\frac{t(1-3m^2)+t^2m^2(1-m)^2/2}{8A}\le t(1-3m^2)/8.
$$
Consequently the upper bound on $P$ has linear coefficient $-.875+1.25m-2.375m^2\le-.71$ and quadratic coefficient bounded by
$$
 m^2(1-m)^2/2+(1+m)^2(1-3m^2)/16<.10 .
$$
For this last sign expand around $.31$. The constant is below $.0993$, the absolute linear coefficient below $.003$ and the quadratic and higher terms together are at most $-.25(m-.31)^2$. For $Q$ use $2B+C\le3A/4$, giving $Q/t\le.375+2.25m+1.875m^2\le1.81$.

Finally $R\le-2.4$. To check this put $v=\sqrt l$ and use $n/E\le(1-h/2)/L$. This is equivalent for $h>0$ to $h\le2(1-2l)/(2-3l)$, which follows from $h\le1-v$ and $v\le2/3$. Use $l/n\le v$, $E\le2$, $B(1+2n)/n\ge3B$ in (1). If $v\le v_0$, put $L_0=2(1-v_0^2)$, $s=v_0^2/(2-v_0-v_0^2)^2$. We obtain
$$
 \begin{aligned}
 R\le A&[-4-v_0^2+3/L_0+h(2+s-(2.5-h/2)/L_0)]\\
 +B&[-4+v_0+3/L_0-h(3s+1.5/L_0)]
 +C[-2+v_0-h/2] .
 \end{aligned}
$$
For the last term of (1) use $A-3B>0$. The replacement of $-l+(3-h)(1-h/2)/L$ by its value at $v_0$ follows by convexity in $l$ and checking zero, since $(3-h)(1-h/2)\ge1.875>L_0$.

* For $v\le.6$ take $v_0=.6$, $h\le.5$, $A\ge1$, $B\ge.125$, $C\ge.25$. Each multiplier is negative and substitution gives $R\le-2.498+.19h<-2.4$.
* For $v\ge.6$ take $v_0=.65$, $h\le.4$. Then $m\ge1/3$ by $v\le1/(2-m)$, so $B\ge2/9$ and $A\ge1.19$. For the latter use $A\ge1+tm(1-m)=1+4Alm(1-m)/(1+m)^2$ and $4m(1-m)/(1+m)^2\ge.46$. Substitution gives $R<-2.6$.

Completing the square gives $X+Y\le2.5-.71t+(.10+1.81^2/9.6)t^2\le2.4-.16t$, checking the convex difference at $t=.25,1$.
