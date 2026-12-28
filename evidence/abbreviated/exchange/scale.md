# First–fifth exchange with the second ability above the fourth at small scale

**Lemma.** Suppose $0<x<w\le z\le y\le1$, $z\ge.59$, $t\le1/4$. Then $(w,y,1,z,x)$ strictly improves on $(x,y,1,z,w)$. Use I, Q and Z below this range of $z$.

Use $X\in[x,w]$, $W=x+w-X$, $U=K(X/2,y)$, $M=K(-X/2,y)$, $P=P(X/2,y)$ and $Q=1-P$. The baseline in [the derivative estimate](../active/marginal.md) gains at least $(.0725-.014/4)X>103X/1600$ per unit increase in $X$. At any point with $K(M,1)\ge z$ use the estimates of [the copying case](inactive.md), which cost at most $11W/200$. Elsewhere we bound the extra fourth-vote cost by $X/200$ and the combined fifth-vote cost by $.059W$. Integrate on each smooth piece, including a break at $K(M,1)=z$ if encountered. Continuity suffices since $103/1600>1/200+.059$ and $\int X\,dX=\int W\,dX$ over the path. All finite decimals denote exact rationals.

## Fourth vote after a confirming third vote on a split

Set $a=X/(2y)$, $b=(1-a)/2$, $p=P(M,1)$, $k=K(M,1)$, $D=1-k/z>0$ and $J=(9-3a^2)/32$. Then $M\ge yb$, $yP'\le J$ and
$$
 Q|M'|=(1-a)/4-P'M\ge .105(1-a)
$$
by differentiating $QM=y(1-a)^2/4$ and using $M\le y(1-a)/(2-a(1+a)/4)$. Indeed $.145(2-a(1+a)/4)-J=(46a^2-29a+7)/800>0$.

The [fourth-vote slope formula](../active/marginal.md) gives
$$
 -\frac1z\frac{d}{dX}\frac{QpzD^2}4
 =\frac D4\left[P'pD-Q|M'|\left(\frac{1+M}z-p_M(1+k/z)\right)\right].
$$
Here $D\le(9+8a)/33$ since $(1+M)/z\ge1+b$. Also, writing $L=(1+M)/z$,
$$
 pD/z=L[2+tM(1-M)-L]/4\le (1-b^2)(1+b/4)/4.
$$
Indeed $L\ge1+\max(M,b)$, the bracketed product decreases in $L$, and $M(1-M)$ increases up to $1/2$. For $M\ge b$ use that $(1-M^2)(1+M/4)$ decreases for $M\ge1/4$.
Further
$$
 L-p_M(1+k/z)\ge1+b-(9-3b^2)(3+b)/32.
$$
Use $k/z\le L/2$, $p_M\le(9-3M^2)/16$. If $M<b$, the excess $L-1-b\ge b-M$ absorbs the error since $1-p_M/2\ge23/32$ and $3(b+M)(3+b)/32\le21/64$.

Thus the cost divided by $z$ is at most $a/100\le X/(200z)$. In fact if the bracket in the slope formula is positive, substituting the three bounds and subtracting $a/100$ gives, after multiplication by $4505600$,
$$
 -1053+673a+7316a^2-29288a^3+3057a^4+1639a^5-200a^6<0.
$$
Bound the tail starting at the cubic by $-27200a^3$ and maximize $a^2(7316-27200a)$.

## Geometry of the three fifth-vote histories

Use $s=1-K(-M,1)/z$, $v=1-K(M,1)/z$, $n_A=K(-U,1)/z$. Then
$$
 0<v\le 2/5,\qquad s\le3/4,\qquad
 s-v\ge7Q/8,\qquad n_A+v\le9/16. \tag{1}
$$
Indeed $v\le(9+8a)/33$, $M\le1/2$ and $M/z\ge b\ge Q$. For the last two assertions use
$$
 K(j,1)=(1+j)/2-\frac{tj(1-j^2)}{2[2+tj(1-j)]}.
$$
At $j=M,-M$ the two ratios $(1-j^2)/[2+tj(1-j)]$ sum to at most 1 by multiplication. For $j=M,-U$ both ratios are at most $1/2$ since $U\ge1/4>t/(2-t)$. Now $U+M\ge y$ gives (1).

Put $A=W/z$, $B=1/A$. We always have $9/40\le Q\le1/2$ since $Q=b[1-ty^2a(1+a)/2]$. We bound all costs of the fifth vote per unit $W$.

## Opening agreement

If $A\le1/2$ the cost is zero. Otherwise we bound it by
$$
 P[.047-.04v-.029(B-1)].\tag{2}
$$
Write $n=n_A$, $L=tU(1+U)/2$, $H=tz^2(1-n)/2$, $\alpha=1-L$, $\beta=1+nH$ and $l=(1+n)/(2A\beta)$. First
$$
 L\ge H,\qquad 2L\ge(1+3n)H.
$$
Indeed $z^2(1-n)\le z(z-(1-U)/2)$, and $z\le\min(2U,1)$ suffices for the first comparison. For the second use $U(1+U)/z^2\ge3/4$ and $(1+3n)(1-n)/2\le2/3$. Thus $\alpha^2\beta^3\le1-H$ by logarithmic differentiation of $(1-rL)^2(1+rnH)^3/(1-rH)$ for $0\le r\le1$. Its logarithmic derivative is at most $-(2L-H)/(1-rL)+3nH\le0$.

Consequently $n\alpha^2\beta^2\le N:=2Al-1\le n$. As in [the weak-fourth argument](small-z.md), $Wz t\le1/4$ ensures the magnitude change helps. Also $\beta\le33/32$, so at $l<1$ the cost divided by $P$ is at most
$$
 Nl(1-l^2)/4+l(1-l)^2/20.
$$
Add $.04\min(2/5,9/16-N)+.029(2l/(1+N)-1)$ and check the result is at most $.047$. At fixed $l$ it is convex in $N$ on either side of $13/80$, so take $0,13/80,2l-1$, extending the upper endpoint to $2l-1$ if necessary. At zero the sum increases to $.045$ at $l=1$. At the other two endpoints put $u=l-3/4\in[-1/4,1/4]$ and use $9/16-N$ in the minimum at $N=2l-1$. The respective slacks above $.046$ (i.e. $.046$ minus the sum) are
$$
 \frac{93753}{15872000}-\frac{15089}{2380800}u+\frac{101}{1280}u^2-\frac3{320}u^3,
 \qquad \frac9{64000}+\frac7{400}u+\frac{49}{80}u^2+\frac65u^3+\frac12u^4 .
$$
Both exceed $-.001$ by bounding the cubic and completing squares. This proves (2).

## Opening split

Let $d=s,v$ respectively, $n=1-d$, $k=nz$, $\alpha^2=P(\mp M,1)/k$, $\beta=1-tk(z+k)/2$, $l=Bd/2$, $r=l/\beta$. The fifth correction is
$$
 Qk\alpha^2\,d\beta W(1-r)_+^2/8.
$$
If $l\ge1$ its cost is zero. For $l<1$, four times its cost divided by $W$ is at most
$$
 Qn l(1-l^2)+\frac9{64}nd(1-l)^2+T_d,\tag{3}
$$
$$
 T_s=Qn(1-l)(1-3l)_+/16,\qquad
 T_v=\frac{Qn}{16}\min(1/3,16l^2/9)+\frac{9Q}{128}d(1-l)^2.
$$
To verify (3), assume $r<1$ and use $|k'|\le1/8$, $\alpha^2\beta\le1$ by [the fifth-vote secant](../bitonic/fifth-secant.md), $3/4\le\beta\le1$. Differentiating the factor after $Qk\alpha^2$ gives the following terms in the scaled cost,
$$
 Qn\alpha^2\beta^2 r(1-r^2)(1-W\beta'/\beta)
 +Qn\alpha^2\beta k'(1-r)(1-3r)/2 .
$$
For $s$, $\alpha\le1$ and $-W\beta'\le1-\beta$ by $(1+2n)/8\le n(1+n)$ since $n\ge1/4$. For $v$, $\beta'\ge0$. Thus the first term is bounded by $Qn l(1-l^2)$ in both cases. For the second use $l\le r\le4l/3$ and $(3r-1)(1-r)\le\min(1/3,r^2)$. The weight cost from $Q$ is bounded by the second term of (3) using $zP'\le9/32$. That from $k\alpha^2$ is nonpositive for $s$, and for $v$ use $p_M |M'|\le9/64$. This proves (3).

## Combining the histories when $A\le1/2$

Write $q=Q$, $h=7q/8$, $l=Bv/2$, $r=Bs/2$. Our target for the sum in (3) is $.236$. If $r\ge1$, only the $v$ term can remain, bounded by
$$
 .385/2+(9/64+9/256)4/27+1/96<.236
$$
since $\max l(1-l^2)<.385$ and $\max l(1-l)^2=4/27$ on $[0,1]$, and $v\le l$.

If $r<1$, then $r-l\ge h$ and $v\ge hl/(1-l)$ by $s-v\ge h$. Thus the two leading terms of (3) sum to at most
$$
 qF(l),\qquad F(l)=l-l^3+.385-h[l^2(1+l)+.385/(1-l)].
$$
With $u=l-.3$, expansion about $.3$ gives
$$
 F(l)\le329/500-4669q/8000+(73/100-1159q/800)u-u^2.
$$
Indeed the coefficient subtracted on $u^2$ is $.6+l+h[1.6+l+.385/(.49(1-l))]>1$ since $q\ge9/40$. Completing the square therefore gives
$$
 qF(l)\le31649q/40000-177987q^2/160000+1343281q^3/2560000<.184 .
$$
The derivative has negative discriminant and the upper endpoint suffices. The other terms of (3) sum to at most
$$
 \frac{2-h}{48}+\frac q{96}+\frac q{48}+\frac{q(1-3h)_+}{16}<.052
$$
by $v\le l$, $s\le r$, $r\ge h$, and maximizing the quadratic on its positive part.

## Combining the histories when $A\ge1/2$

Now $1\le B\le2$. In (3) use $l-l^3\le l-27d^3(B-1)/32$ by the tangent to $B^3$ at $3/2$. Use $(1-l)(1-3l)_+\le(1-2l)^2$. With $l=Bd/2$, $q=Q$ define the resulting two bounds including opposite linear terms,
$$
\begin{aligned}
 R(d)&=\frac{1-d}{4}\,[q(l-27d^3(B-1)/32)+9d(1-l)^2/64],\\
 S(d)&=R(d)+q(1-d)(1-2l)^2/64+d/50,\\
 V(d)&=R(d)+q(1-d)l^2/36+9qd(1-l)^2/512-d/50-(1-q)d/25.
\end{aligned}
$$
By (1)–(3) the total cost per unit $W$ is bounded by
$$
 S(s)+V(v)+(1-q)[.047-.029(B-1)]-7q/400. \tag{4}
$$
For fixed $s,v$ this is convex in $B$ and affine in $q$. The following bounds verify the four endpoints by completing squares. For either $S(1/2+u)$ or $V(1/4+u)$ the three entries in its column give $a,b,c$ for an upper bound $a+b|u|-cu^2$.

| $q$ | $B$ | $S$ | $V$ | (4) below |
|---|---|---|---|---|
| $9/40$ | 1 | $.0225,.011,.034$ | $-.0015,.027,.066$ | $.058$ |
| $9/40$ | 2 | $.0233,.001,.030$ | $.0018,.027,.105$ | $.040$ |
| $1/2$ | 1 | $.0316,.008,.063$ | $.0087,.005,.104$ | $.056$ |
| $1/2$ | 2 | $.0369,.016,.075$ | $.0178,.016,.197$ | $.057$ |

For an explicit check rule, for either quartic $f$ at its given center $d_0$ take
$$
 a\ge f(d_0),\quad b\ge|f'(d_0)|,\quad
 -c\ge f''(d_0)/2+u_+ f'''(d_0)/6+u_*^2\max(0,f^{(4)})/24.
$$
Here $f'''(d_0)>0$ by direct differentiation, and $(u_+,u_*)=(.25,.31)$ for $S$, $(.15,.25)$ for $V$ bound $u,|u|$ respectively by (1). For example in the last row the shifted $S$ equals
$$
 1887/51200-97u/6400-7u^2/64+7u^3/64+9u^4/128 .
$$
For the last column add the two bounds $a+b^2/(4c)$ to the affine terms of (4). All are below $.059$. This completes the exchange.
