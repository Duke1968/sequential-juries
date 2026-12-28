# Exchange when the fifth ability is at most half the fourth

Use the [combined gains](joint.md) and suppose $A\le1/2$, so $B\ge2$. We prove its cost bound (1). As $X/z\ge .86-1/B\ge.36$, we have
$$
 q\le1/2-X/(4y)<.45,\qquad
 g+.010X/W\ge .049-.0105t+.0086B .\tag{1}
$$
The fifth gain after agreement vanishes, since a subsequent tie requires overcoming a magnitude at least $z/2$ on the last vote. Use $r$ for the confirmation ratio $Bv/(2\beta)$ in the combined gains. We handle $r\le1$ first.

## Confirmation when the fifth voter can add a gain

On each split history the factor $\alpha^2\beta$ is at most $1-.18t$. Indeed with the corresponding $n$ in each history, $(1-\alpha^2\beta)/t$ equals $(1-\alpha^2)/t+(1\pm M)^2(1+n)/(8n)$. For dissent it is at least $M+(1-M)^2/4$. For confirmation it is at least
$$
 -M+M^2-1/64+(1+M)^2/4>.18 .
$$
Divide the bounds on both costs by $1-.18t$. We show that the resulting bound for confirmation is at most
$$
 .193\,v(1-v)+.009(B-2). \tag{2}
$$
For $v=0$ this is immediate. Otherwise put $b=B/2\ge1$. By (2) of the combined gains it suffices to show
$$
 .1125 b(1-r^2)+.046875(1+r)^2
 -\frac{.018(b-1)}{v(1-v)}\le.193 .
$$
At $b=1$ the left side $K(r)$ is at most $.193$ by completing the square. For $r\ge.6$ the coefficient of $b-1$ is nonpositive by $v(1-v)\le1/4$.

Now $r<.6$ and $bv\le r$. Use the tangent at $1/v=8/3$ to obtain
$$
 \frac1{v(1-v)}\ge.64/v+2.56\ge .64b/r+2.56.
$$
With $a=.01152$ and $L=r[.1125(1-r^2)-.04608]-a$, our expression is thus at most
$$
 K(r)+\frac{(b-1)L-a(b-1)^2}{r}.
$$
A positive excess over $K(r)$ requires $L>0$, hence $r>.15$. For $u=1/2-r\in[-.1,.35]$, direct substitution gives
$$
\begin{aligned}
 \frac{160000000000}{9}[4ar(.193-K(r))-L^2]
 ={}&258511+4065004u+43873764u^2+23460000u^3\\
 &-578070000u^4+675000000u^5-225000000u^6>0 .
\end{aligned}
$$
For $u\le0$ the quadratic and higher terms total at least $34000000u^2$, leaving a quadratic of negative discriminant. For $u\ge0$ use $u^2(578070000-675000000u+225000000u^2)<46000000$ by monotonicity. Completing the square in $b-1$ proves (2).

## Adding dissent

Since $J\le3/8$ and $l=Bs/2\ge s$, (3) of the combined gains bounds the scaled dissent cost by
$$
 D(s,q)=.09625q(1-s)+.046875s(1-s)^3+
 \frac{q(1-s)^2}{64}(1-23s/16)_+ .
$$
Use $l(1-l^2)\le.385$ and
$$
 1-3l+ts(3-2s)(1+l)/2\le 1-3s/2+s^2/2-s^3\le1-23s/16.
$$
If $l>1$ the cost is zero. For $v=0$, $D(s,q)<.056$ from $q\le.45$, $s(1-s)^3\le27/256$, which suffices after restoring $1-.18t$.

For $v>0$ we have $s\ge v+q/2$ and $v\le.42$. As $D$ decreases above $1/4$, we may reduce $s$ to $.42+q/2$ if it exceeds this number. Thus $s\le.645<16/23$. Increasing $v$ to $s-q/2$ can only increase (2). We claim
$$
 H=.193(s-q/2)(1-s+q/2)+D(s,q)<.065.
$$
For $s\le.46$ the derivative in $s$ is positive. It is bounded below by
$$
 .193(1-2s)+(.193-.09625-55/1024)q-.046875/4>0,
$$
using $(1-s)^2(1-4s)\ge-1/4$. For $s\ge.46$, $H_q\ge-.00025+.09675s-.0965q>0$. We can therefore increase $s$ to $.46$ when necessary and set $q=.45$. With $u=s-1/2$,
$$
 102400000 H=6508513+2796990u-18525700u^2+3765000u^3-4800000u^4 .
$$
Use $u\le.145$ and complete the square in $6508513+2796990u-17900000u^2$. This proves the claim. The unscaled cost is at most
$$
 (1-.18t)[.065+.009(B-2)]\le.049-.0105t+.0086 B
$$
by $t\ge1/4$, proving (1) in this case.

## When only the fourth gain remains

If $r>1$, neither split history yields a fifth gain. Indeed $x/[1-T(1-x)(2-x)/2]$ increases in $x$, so the ratio on dissent is at least $r$. We prove the fourth-vote cost divided by $z$ is at most $.0086$, sufficient by (1) since $.049-.0105t>0$.

Use local variables
$$
 a=X/(2y)\in(0,1/2],\qquad j=ty^2,\quad
 h=M/y=\frac{1-a}{2-ja(1+a)},\quad
 I=yP'=\frac{2+j(1-3a^2)}8,\quad Z=q|M'|=\frac{1-a}4-Ih.
$$
The last identity follows by differentiating $qM$. Put
$$
 N=4(1+h)/9,\qquad V=1-N,\qquad L=1+h-3(1-jh^2)(3+h)/8 .
$$
Use $n=K(M,1)/z\ge N>1/2$, $\alpha\le9/8$ and $p=P(M,1)=zn\alpha^2$. We have
$$
 P'p v\le I N (9/8)^2V,\qquad
 (1+M)/z-p_M(1+n)\ge L,
$$
by $p_M\le3(1-jh^2)/4$, $n\le(1+M)/(2z)$ and $(1+M)/z\ge1+h$. By the [fourth-vote slope identity](../active/marginal.md), the desired bound thus follows from
$$
 I N(9/8)^2 V-ZL\le .0344/V ,
$$
since $v\le V$. Replace the right side by its tangent $.086(2-5V/2)$ at $V=2/5$. We verify positivity of
$$
 G(h)=.086(2-5V/2)-I N (9/8)^2 V+ZL,\qquad
 j=(2h+a-1)/[a(1+a)h].
$$

## A chord in the opening magnitude

For fixed $a$, let $l=(1-a)/2$, $m=1/(2+a)$, so $l\le h\le m$. Here $G'''(h)<0$. Indeed $64a^2h^4(1+a)^2G'''(h)/(3(1-a))$ equals
$$
 5a(a+1)(3a^2-1)-(36a^2+108a+48)h^4-(192a+96)h^5 .
$$
Put $C=(m-l)^2G''(l)/2$. For $u=(h-l)/(m-l)$ the concavity of $G(h)-Cu^2$ yields
$$
 G(h)\ge(1-u)^2G(l)+u^2G(m)+u(1-u)[G(l)+G(m)-C].
$$
Direct substitution gives
$$
\begin{aligned}
 144000G(l)&=7875a^2-19255a+7698>0,\\
 256(1-a)^2(a+2)^2 C
 &=24a^6-117a^5+147a^4-198a^3+2a^2+83a-21 .
\end{aligned}
$$
The first polynomial decreases to a positive value. At the other endpoint put $b=1/3-a$. Then
$$
\begin{aligned}
 144000(7-3b)^4G(m)
 ={}&1639808-5474868b+74293848b^2-97707843b^3\\
 &+53435133b^4-13759875b^5+1366875b^6 .
\end{aligned}
$$
Since $|b|\le1/3$ the quadratic and higher terms total at least $40000000b^2$, and the remaining quadratic is positive.

Finally put $d=1/2-a\in[0,1/2]$. Multiplying $G(l)+G(m)-C$ by $576000(5-2d)^4(1+2d)^2$ gives
$$
\begin{aligned}
 &2196125-4614750d+278230700d^2-76415480d^3+105867344d^4\\
 &\hspace{10mm}-313706144d^5+208719936d^6-47918720d^7+2880000d^8.
\end{aligned}
$$
The quadratic and higher terms total at least $190000000d^2$ by $d\le1/2$. The resulting quadratic again has negative discriminant. This proves the fourth-vote estimate and completes the comparison.
