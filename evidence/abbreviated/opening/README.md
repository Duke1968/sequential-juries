# Strict improvement by sorting the opening pair

Normalize as in the [common lemmas](../common/README.md), with $t=c^2$, and write $V=(\rho-1/2)/c$ on normalized abilities. For $0<x<1$ and $0<W\le Z\le1$, define
\[
 \Delta=V(xY,Y,h,Z,W)-V(Y,xY,h,Z,W).
\]
We prove both claims by scalar inequalities.

* **Strongest third (§3).** If $h=1$ and $0<Y\le1$, then $\Delta>0$. For $x\ge1/2$ we also obtain $\Delta\ge Y^2(1-x^2)/100000$.
* **Strongest first (§4).** If $Y=1$ and $0<h\le1$, then $\Delta>0$.

## 1. Conditional estimates

Keep $f,b,L,H$ from the common lemmas. After an opening agreement or disagreement the respective values at magnitude $u<h$ are
\[
 f(u)=\frac{h^2+u^2}{4h}+q e(-s),\qquad b(u)=pL(r)+qL(s),
 \qquad e(j)=L(j)-|j|/2 ,
\]
where $p=P(u,h)$, $q=1-p$, $r=K(u,h)$, $s=K(-u,h)$. For $u\ge h$ the values are $u/2,L(u)$. We use the common tally inequality
\[
 b(u)-f(u)\ge (Z-r)_+^2/(16Z)\qquad(0\le u\le\min(h,1/2)). \tag{1}
\]
All derivative arguments are on smooth pieces and extend across the finitely many switches by continuity.

### Agreement

The common curvature identity gives $L''(j)\ge1/(4Z)$ on $0<j<Z$. At $n=Z/(2W)<1$,
\[
 L'(0)=\frac{(1-n)[3n-1-tZ^2(1+n)/2]}{16n},
\]
and $L'(0)=0$ for $n\ge1$. Thus $L'(0)\le1/16$ by $(1-n)(3n-1)\le n$, and $L'(0)\ge0$ when $Z\le4/5$ since $n\ge1/2$.

A supporting line $\alpha j+\gamma$ at $-s$ has $\alpha\le L'(0)$ and $\gamma\ge0$ by $L(j)\ge|j|/2$ and the slope bounds. Replacing $L(-s)$ by that line in $f=pr/2+qL(-s)$ gives a minorant with second derivative
\[
 (1-2\alpha)/(4h)+3t\gamma u/(2h)\ge7/(32h).
\]
Taking their supremum proves convexity of $f(u)-7u^2/(64h)$ on $[0,h]$. Moreover $f$ stays convex beyond $h$ since it lies above $u/2$ and touches it at $h$.

For $h=1$ we can use $f(u)-u^2/8$ on $[0,3/4]$. It suffices to show $L'(-s)\le0$ for $s\ge1/8$. If $s\ge Z/2$ use convexity and $L(-Z/2)\ge5Z/16>L(0)$. Otherwise, on the active correction piece, write
\[
 D=2-tj(Z+j),\quad D_2=D+(Z-j)D',\quad v=(Z-j)/D,\quad G(v)=v(W-v)^2/W .
\]
At $j=-s$, $D'\le0$, $0<D_2=2+t(2Zs+s^2-Z^2)\le5/2$, $G'\ge-W/3$. Therefore
\[
 16Z H'=2DD'G-D_2G'\le 5W/6,\qquad H'\le5/96<s/(2Z).
\]

We also need an upper slope at $j=-s$ for any $h$. For $s<Z$ and active correction,
\[
 16Z H'=[(Z+s)D'-D](W-v)^2/W+2(Z+s)(1-v/W)D_2/D .
\]
The first term is nonpositive by $(Z+s)(2s-Z)\le2s^2\le1/2$. Hence $D_2/D\le1+t/4$ and
$1-v/W\le1-v/Z=(Z-s)(1+tZs)/(ZD)$ give
\[
 H'(-s)\le\frac{Z-s}{8Z}(1+t/2)(1+t/4)\le\frac{Z-s}{8Z}(1+t).
\]
Writing $j_0=(Z-s)_+$, we have on all pieces
\[
 e'(-s)\le\frac{(5+t)j_0}{8Z},\qquad e(-s)\ge\frac{j_0^2}{4Z},\qquad
 4hq|s'|=(h-u)\frac{2-t(h^2+2hu-u^2)}{2-tu(h+u)}\le h-u . \tag{2}
\]

### Disagreement

Put $T=\max(h/2,Z)$. For $1/4\le h\le1$, $0<u<h$, we claim
\[
 \alpha=\frac{L(r)-L(s)}{r-s}\ge
 \begin{cases}
 h/(6T),& h\ge1/2\ \text{or}\ Z\le4/5,\\
 h/(8T),&\text{otherwise}.
 \end{cases} \tag{3}
\]
Since $r+s-h=h t^2u^2(h^2-u^2)/[(2+tu(h-u))(2-tu(h+u))]\ge0$, replace $r$ by $h-s$ using convexity.

If $s\ge Z$ the secant slope is $1/2$. For $s<Z\le h-s$, bounding $W$ by $Z$ and $D(s)$ by $2$ gives $e(s)\le(Z-s)(3-s/Z)^2/32$. Hence for $Z\le h/2$ the slope is at least $1/2-9/64>1/3$. For $h/2\le Z\le h-s$, write $j=s/h$, $z=Z/h$. We need
\[
 (16z-16/3)(1-2j)-z(z-j)(3-j/z)^2\ge0 .
\]
The second derivative is $-18+2j^3/z^3<0$. The endpoint $z=1/2$ follows above. At $z=1-j$, dividing by $32z(1-2j)$ gives $(8z-3)/(96z^2)>0$.

Now suppose $h-s\le Z$. A positive difference $H(s)-H(h-s)$ is greatest at $W=Z$ by the ratio argument in the common tally comparison. Put $l=h/Z$, $j=s/Z$, $\tau=tZ^2$ and
\[
 K_y=2-\tau y(1+y),\quad J(y)=\frac{(1-y)(K_y-1+y)^2}{K_y}.
\]
Thus $16H(s)/Z=J(j)$ at $W=Z$. For $0\le y\le1$, set $n=(1-y)/K_y\le1/(2+y)$. Differentiation gives
\[
 J'(y)+2y=(1-y)(2-3n)+\tau[3y^2-1+(1+2y)(1-y)n^2].
\]
The right side decreases in $n$ since $2(1+2y)n\le2$. Substituting $1/(2+y)$ gives an affine function of $\tau$. Its endpoint values at $0,1$ satisfy
\[
 \frac{(1-y)(1+2y)}{2+y}\ge(1-y)\max(1/2,y^2),
\qquad
 \frac{3y^4+10y^3+6y^2-1}{(2+y)^2}\ge-\frac{1-y}{4}+y^2.
\]
For the second, clearing $4(2+y)^2$ leaves $y^2(8y^2+23y+5)$. It follows that $J'+2y\ge0$ when $\tau\le2/3$, and always
\[
 J'+2y\ge-(1-y)/4+(1-y)y^2.
\]
Average on $[j,l-j]\subset[0,1]$. The mean of $y$ is $l/2$, so the mean of $-J'$ is at most $l+(1-l/2)/4$. This is at most $2l$ for $l\ge1/4$ and at most $4l/3$ for $l\ge6/11$. For $1/2\le l\le6/11$, the subtracted mean of $(1-y)y^2$ is at least $(1-l)l^2/4\ge5/176$, exceeding $(1-l/2)/4-l/3\le1/48$. Therefore the secant slope of $L$ is at least $l/4-2l/16=l/8$, improving to $l/4-(4l/3)/16=l/6$ if $l\ge1/2$ or $\tau\le2/3$. This proves (3).

Since $r'>0>s'$ and $pr+qs=(h^2+u^2)/(2h)$, differentiation yields
\[
 b'=\frac{u\alpha}h+pr'[L'(r)-\alpha]+q(-s')[\alpha-L'(s)]\ge\frac{u\alpha}h. \tag{4}
\]

For $1/4\le h\le1/2$, $Z\le4/5$, put $T_*=\max(3h/4,Z)$. We sharpen (4) to
\[
 b'\ge5u/(24T_*). \tag{5}
\]
Indeed $r-s\ge u(1-th^2/2)\ge7u/8$ by clearing the two denominators, whose product is $4-4tu^2-t^2u^2(h^2-u^2)$. This product exceeds $2$, and $u^2(h^2-u^2)\le1/64$, so $r+s\le h(1+1/128)$. Hence $pr'-qs'=1-p'(r+s)\ge2/5$ by $p'\le9/(16h)$. Also
\[
 pr'=\frac{h+u}{4h}\frac{2-t(h^2-2hu-u^2)}{2+tu(h-u)}\ge\frac{u}{2h}\frac{7/4}{33/16}\ge\frac u{3h}.
\]
For $r<Z$ each slope difference in (4) is at least $(r-s)/(8Z)$ by $L''\ge1/(4Z)$, so $b'\ge(1/6+7/160)u/Z$. For $r>Z$, $L'(r)=1/2$, giving
\[
 b'\ge\frac uh(2\alpha/3+1/6)\ge u\left(\frac1{9T}+\frac1{6h}\right)\ge\frac{5u}{24T_*}.
\]

## 2. Opening-pair inequalities

For $x\le1/2$, the descending opening gives $f(Y/2)$. The ascending one leaves mean magnitude $Y/2+\epsilon$ with $\epsilon=Yx^2/8$. Its disagreement mass $Q$ and magnitude $M$ satisfy $QM=Y(1-x/2)^2/4>\epsilon$. Any supporting slope $\lambda$ of $f$ at $Y/2$ therefore gives
\[
 \Delta\ge\lambda\epsilon+Q[b(M)-f(M)].
\]
For $\lambda>0$ use (1) or copying, since $M\le Y/2$. For $\lambda\le0$ we have $h\ge1/2$ since otherwise $Y=1$ and the slope is $1/2$. Now (3)–(4) and (1) give $b(M)>b(0)\ge f(0)\ge f(M)-\lambda M$, again yielding $\Delta>0$.

Henceforth $1/2\le x<1$, $\lambda=tY^2$. Write $P,U,m$ for the agreement probability and two magnitudes of the ascending pair, measuring those magnitudes in units of $Y$. Write $P_d,v,d$ for the descending pair. With
\[
 E=8-\lambda(1+x^2),\quad F=8-\lambda x(2+x),\quad G=8-\lambda(2x+1),\quad B=8+\lambda(2x-1)
\]
the vote formulas give
\[
 U=\frac{2(2+x)}{8+\lambda x(2-x)},\quad
 v=\frac{2(2x+1)}B,\quad m=\frac{2(2-x)}F,\quad d=\frac{2(2x-1)}G,
\]
\[
 \delta=P_d-P=\frac{(1-x^2)E}{32x},\quad
 a=\frac{P_d v-PU}{\delta}=\frac{2(x^2+x+1)}{(1+x)E},\quad
 R=\frac{1-P_d}{\delta}=\frac{(2x-1)G}{(1-x^2)E}.
\]
In particular $\delta>0$ and $C=R(m^2-d^2)\ge0$. Indeed
\[
 m-d=\frac{2(1-x)[24-\lambda(2x^2+7x+2)]}{FG},\qquad
 v-a=\frac{2x(x+2)[8-\lambda(2x^2+x+2)]}{(1+x)BE}\ge\frac5{54}.
\]
Here $x(x+2)/(1+x)\ge5/6$, $B\le9$ and the square bracket in $v-a$ is $E-\lambda(x^2+x+1)\ge E/2$. Thus $a<v<U\le3/4$. Also $m$ decreases with $x$ by the conditional vote formula, while $a=2[x+1/(1+x)]/E$ increases. Hence
\[
 \frac14\le m\le\frac49,\quad a\le\frac12,\quad
 a-m\le\frac{8-5\lambda}{(8-2\lambda)(8-3\lambda)}\le\frac18,\qquad
 a+m\ge\frac{2+1/(1+x)}4\ge\frac58. \tag{6}
\]

**Key ratios.** Suppose $a>m$. Set $A=a^2-m^2$, $k=C/A$, $j=(v-a)^2/A$. Then
\[
 k\ge \max\{12/5,\,2+3\lambda/2\},\qquad j\ge3/2-4\lambda/3. \tag{7}
\]
We give the algebra to make both inequalities directly checkable. Set $J=(a-m)(1+x)EF/2$. Expansion gives
\[
 J=(8-5\lambda)(2x^2-1)
       +\lambda(1-x)(2x^3+4x^2-4x-3)
 \le(8-5\lambda)(2x^2-1)
\]
since $2x^3\le2$, $4x^2\le4x$. Thus $x>1/\sqrt2$. From monotonicity of $a,m$ and their values at $x=1$,
\[
 (a-m)/m\le q_0=\frac{8-5\lambda}{2(8-2\lambda)}\le\frac12 .
\]
Now $m+d\ge 2(1+x)/F$ since $8-\lambda(2x^2-x+2)=G+\lambda(1-x)(2x-1)$. Consequently
\[
 \frac C{m(a-m)}
 \ge\frac{(1+x)(2x-1)(24-11\lambda)}{(2-x)J}
 \ge\frac{2(24-11\lambda)}{8-5\lambda}.
\]
The last step uses $(1+x)(2x-1)-2(2-x)(2x^2-1)=(1-x)(3+2x-4x^2)\ge0$.

Similarly
\[
 \frac{(v-a)^2}{m(a-m)}
 =\frac{x^2(x+2)^2}{(1+x)(2-x)}
 \frac{[8-\lambda(2x^2+x+2)]^2F^2}{B^2 E J}
 \ge\frac{9(8-5\lambda)(8-3\lambda)^2}{2(8+\lambda)^2(8-2\lambda)} .
\]
Indeed $F$ and $F/E=1-\lambda(2x-1)/E$ are minimized at $x=1$, and
\[
 2x^2(x+2)^2-9(1+x)(2-x)(2x^2-1)
 =(1-x)(18+27x-10x^2-20x^3)\ge0.
\]
Dividing both bounds by $2+q_0$ yields
\[
 k\ge\frac{4(8-2\lambda)(24-11\lambda)}{(8-5\lambda)(40-13\lambda)},\qquad
 j\ge\frac{9(8-5\lambda)(8-3\lambda)^2}{(8+\lambda)^2(40-13\lambda)} .
\]
The first bound is at least $12/5$ since $(24-11\lambda)/(8-5\lambda)\ge3$ and $q_0\le1/2$. To verify the two affine bounds in (7), subtract them and clear respectively twice and six times the displayed denominators. With $w=\lambda-1/2$, the resulting numerators are
\[
 \frac{181}8-\frac{601}4w+w^2(1071/2-195w),\qquad
 \frac{3571}8-\frac{7115}4w+w^2(22365/2-3865w-104w^2).
\]
The brackets are at least $438$ and $9200$ on $|w|\le1/2$. The resulting quadratic lower bounds have negative discriminants. This proves (7).

## 3. Strongest third

Both comparisons start from the identity
\[
 \frac{\Delta}{\delta}=
 b(Ym)+R[b(Ym)-b(Yd)]-\frac{P_d f(Yv)-P f(YU)}{\delta}. \tag{8}
\]
Here $h=1$. Since $Yv$ is a convex combination of $YU,Ya$ with weights $P/P_d,\delta/P_d$, convexity of $f(u)-u^2/8$ gives
\[
 \frac{\Delta}{\delta}\ge b(Ym)-f(Ya)+Y^2\left(\frac{(v-a)^2}{8}+\frac C{12T}\right). \tag{9}
\]
Here (3)–(4) give the last term. For $a\le m$ the first difference is nonnegative by (1), (3) and (4).

Suppose $a>m$. In (2) with $h=1$, $u\le1/2$, the ratio bounding $4q|s'|$ is at most $1-t/2$ since $2u-u^2\ge u(1+u)$. As $q'\le0$,
\[
 f'(u)\le u/2+\frac{D_0}{4Z}(Z-s)_+,\qquad
 D_0=5/8-3\lambda/16\ge(5+t)(1-t/2)/8 .
\]
We claim
\[
 f(Ya)-b(Ym)\le Y^2 A(1/4+\eta/T),\qquad \eta=(9-3\lambda)/100. \tag{10}
\]
For $Z\le1/2$, $(Z-s)_+\le Zu$ since $s\ge(1-u)/2$, so (1) and $D_0/8\le2\eta$ suffice. Otherwise put $d_0=Z-1/2$. Using $r(Ym)\le(1+Ym)/2$, (1) and integration give an upper bound
\[
 Y^2A\left(\frac14+\frac{D_0}{16Z}\right)
 +\frac{4D_0Y(a-m)d_0-(d_0-Ym/2)_+^2}{16Z}.
\]
The last numerator is greatest at $d_0=Ym/2+2D_0Y(a-m)$. Since $(a-m)/(a+m)\le1/5$, the resulting coefficient of $Y^2A/Z$ is at most
\[
 D_0/8+(D_0^2/4-D_0/16)/5=9D_0/80+D_0^2/20\le\eta .
\]
The last inequality follows by convexity in $\lambda$ and evaluation at $0,1$. This proves (10).

Reserve $Y^2(v-a)^2/120$ in (9). By (7) and (10), the remainder multiplied by $T/(Y^2A)$ is at least
\[
 T\left[\tfrac7{60}(3/2-4\lambda/3)-1/4\right]
 +(2+3\lambda/2)/12-\eta\ge (3-\lambda)/1800>0
\]
using $T\le1$. The same reserve holds for $a\le m$. Finally $\delta\ge3(1-x^2)/16$ and $v-a\ge5/54$ give the stated quantitative bound.

## 4. Strongest first

Here $Y=1$, $\lambda=t$ and $x>1/2$, so $R,C>0$.

### The third voter herds on descending agreement

Suppose $h\le v$. Both agreement branches herd, so the subtracted term in (8) is $a/2$. Set $H_0=\max(h,m)$. When $h<m$ we use the following reductions.

* If $Z\le4/5$, raising $h$ to $m$ preserves $b(m)=L(m)$ and can only raise $b(d)$. Indeed $L(|j|)$ is convex by $L'(0)\ge0$. At input $d$ the possible signed posteriors $-s,r$ expand outward with ability and have fixed mean $d$. The chord on the larger interval dominates the function on the smaller one, including a herding point.
* If $Z>4/5$, all magnitudes at input $d$ lie in $[0,m]$ with mean at most $(m^2+d^2)/(2m)$ by the common vote formula. The chord through $0,m$ has slope at least $m/(8Z)$ by (3) for ability $m$ and $u\uparrow m$. Hence $b(m)-b(d)\ge(m^2-d^2)/(16Z)$.

By Jensen, with $g=(H_0^2+m^2)/(2H_0)$,
\[
 b(m)\ge L(g)\ge g/2+(Z-g)_+^2/(4Z). \tag{11}
\]
Equations (3)–(5) and the reductions above give $R[b(m)-b(d)]\ge B_0>0$ with
\[
 B_0=\begin{cases}
 C/(12\max(H_0/2,Z)),&H_0\ge1/2,\\
 5C/(48\max(3H_0/4,Z)),&H_0<1/2,\ Z\le4/5,\\
 C/(16Z),&H_0<1/2,\ Z>4/5.
 \end{cases}
\]
We need only $a>g\ge m$. Then $A>0$, and (7) implies
\[
 5C/12>A,\qquad C/3>a^2-(1/4+m^2)^2,\qquad
 C/4>A-(4/5-a)^2. \tag{12}
\]
For the first, $(24-11t)/(8-5t)>3$. For the second,
$12a^2\le108/(8-2t)^2\le2+3t/2\le k$ by convexity and endpoints, and
\[
 (1/4-m^2)^2-(1-4a^2)A=(1/4+m^2-2a^2)^2 .
\]
For the third, $A\le7/64$ by (6), since $a-m\le1/8$ and $a\le1/2$. Thus $A-C/4\le2A/5<(3/10)^2$.

In either of the first two cases of $B_0$, if the maximum is its first argument, (11) gives
\[
 4H_0\Delta/\delta\ge(H_0-a)^2-A+5C/9>0 .
\]
If the maximum is $Z$, multiply (8) by $4Z$ and use $4Z[b(m)-a/2]\ge g^2-a^2$. Indeed (11) gives the extra square $(Z-a)^2$ when $g\le Z$, while for $Z<g<a$, $2Z(g-a)\ge2g(g-a)\ge g^2-a^2$. Apply (12) using $g\ge1/4+m^2$ for $H_0\ge1/2$ and $g\ge m$ otherwise. In the last case $g<Z$, so $4Z\Delta/\delta\ge (4/5-a)^2-A+C/4>0$.

### The third voter is active on descending agreement

Suppose $h>v$. Convexity bounds the subtracted term in (8) above by $f(v)+(a-v)f'(v)$, even if $U>h$. Applying the curvature bound on $[a,v]$ gives
\[
 \Delta/\delta\ge b(m)-f(a)+7(v-a)^2/(64h)+C/(12T). \tag{13}
\]
For $a\le m$ use (1), (3) and (4). Otherwise $x>1/\sqrt2$, hence $h>v\ge2(2x+1)/(7+2x)>4/7$. Together with (6) this gives
\[
 1/4\le m/h\le4/5,\quad a+m\ge5/8,\quad A\le7/64 .
\]

On $m\le u\le a$, $-4hq'=2+t(h^2-3u^2)\ge3/2$. By (2),
\[
 4hZ(f'-u/(2h))\le\tfrac34(h-m)j_0-\tfrac38j_0^2
 \le\min\{\tfrac34(h-m)Z,\tfrac38(h-m)^2\}.
\]
Put $B=1/10+2t/15$ and $K=1/6+t/8$. From (7), $1/4-7j/64\le B$ and $k/12\ge K$.

For $Z\le h/2$ integrate the first bound on $f'$ in (13) and use (1):
\[
 \frac{h\Delta}{2\delta A}\ge K-B/2-\frac{3(h-m)}{32(a+m)}
 \ge K-B/2-9/80>0 .
\]

For $Z\ge h/2$ use the other bound and $r(m)\le(h+m)/2$. Then
\[
 \frac{Z\Delta}{\delta A}
 \ge K-\frac{B Z}h-\frac{3(h-m)^2}{20h}
         +\frac47(Z-(h+m)/2)_+^2.
\]
Minimizing the linear and quadratic terms in $Z$ gives, with $p=m/h$,
\[
 \frac{Z\Delta}{\delta A}\ge
 K-\frac{B(1+p)}2-\frac{3h(1-p)^2}{20}-\frac{7B^2}{16h^2}. \tag{14}
\]
The right side is concave separately in $p$ and $t$. Only $p=1/4,4/5$ and $(B,K)=(1/10,1/6),(7/30,7/24)$ matter.

* At $p=4/5$, (14) is at least $K-9B/10-3/500-27B^2/20>0$ for both pairs, since $4/7<h\le1$.
* At $p=1/4$, the two final costs are $27h/320+7B^2/(16h^2)$. Convexity in $h$ bounds their sum by the larger of $27/320+7B^2/16$ and $27/560+343B^2/256$. This is below $1/10$ for the first pair and $1/8$ for the second, both less than $K-5B/8$.

Thus the opening swap strictly improves the value also when the strongest voter starts first.
