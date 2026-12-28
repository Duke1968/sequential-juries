# Second-fifth exchange above the midpoint

Use the notation of the [straddling case](straddling.md), now with $z/2\le y<w\le z$. We prove $V(x,w,z,y)>V(x,y,z,w)$, finishing the 01432 rival.

## Agreement estimate

In the second-voter comparison, the intermediate second ability is $s\in[y,w]$, while the fifth ability stays at $y$. The incoming agreement magnitude $v=U$ satisfies $z/4\le v\le3/4$, $y\le2v$. We claim
$$
 f'(v)\ge 2v/5-z/48. \tag{1}
$$
Use $q=(1-v)D/4$, $D=2-tv(1+v)$, $k=(1-v)/D$, and let $f_0(v)=(1+v^2)/4+q(z-k)_+^2/(4z)$ omit the fifth voter. Then $f=f_0+qH(-k)$ with the [common correction](../common/README.md#2-the-two-voter-suffix). If $k\ge z$, (1) is immediate.

For $k<z$, write $n=k/z$, $T=tz^2$, $W=y/z$, $E=2+Tn(1-n)$, $a=(1+n)/(WE)$. We first show $H'(-k)\ge0$. On the active piece $1/2\le a\le1$, and
$$
 16H'(-k)=WE(1-a)[3a-1-aWT(1-2n)(1+a)].
$$
Indeed $3a-1\ge 2a(1+a)/3$ by $1/2\le a\le1$. Also $T(1-2n)\le2/3$ for $n\ge1/6$. Otherwise $1/6>k\ge (1/4)/(2-21t/16)$ by $v\le3/4$, giving $t<8/21$. This proves the sign. As $k'<0$ and $-q'\le3/4$,
$$
 f'(v)\ge f_0'(v)-3H(-k)/4.
$$

At fifth ability $z$, the correction increases in $T$, and substituting $T=1$ gives
$$
 H(-k)/z\le\frac{(1-n^2)^2}{16(2-n)}\le1/30.
$$
The second sign is $1-8n+30n^2-15n^4\ge0$. On $n\le1/2$ bound the last two terms below by $26n^2$, and above $1/2$ by $15n^2$. At fifth ability $y$ the ratio of corrections is $(W-W_0)_+^2/[W(1-W_0)^2]$, where $W_0=(1+n)/E\ge1/2$. As $W\le2v/z$, this ratio is at most $(4v-z)^2/(2vz)$ when $z\ge2v$. Thus it suffices to prove, for $\Phi(z)=f_0'(v)-2v/5$ with $v$ fixed,
$$
 \Phi(z)\ge z/240\quad(z\le2v),\qquad
 \Phi(z)+z/48\ge(4v-z)^2/(80v)\quad(2v\le z\le4v). \tag{2}
$$

On $z\ge k$ the function $\Phi$ is concave as in the straddling case. At $z=k$ use $\Phi(k)=v/10$ and $k\le4v$ whenever this endpoint occurs. At $z=4v\le1$ use $\Phi(z)\ge-z/62$ from the straddling case. For $k\le2v\le1/2$, $k\ge(1-v)/2$ implies $v\ge1/5$. Interpolating between $\Phi(k)=v/10$ and $\Phi(1)\ge-1/62$ puts weight $(1-2v)/(1-k)\ge2(1-2v)/(1+v)\ge4/5$ on the former. Thus $\Phi(2v)\ge4/250-1/310>2v/240$. For the remaining endpoints we use
$$
 \Phi(1)\ge 1/240-3(1-2v)_+/80\qquad(1/4\le v\le3/4). \tag{3}
$$
For $v\ge1/2$ this proves (2) at $z=1$. If $1/4\le v\le1/2$, the second inequality there follows from $-30v^2+21v-3\ge0$. At $z=2v\ge k$ let $\theta=(1-2v)/(1-k)\ge2(1-2v)/(1+v)$. Interpolating from $k$ to $1$ and using (3),
$$
 \Phi(2v)-2v/240\ge
 \theta(v/10-1/240)-(1-2v)/30
 \ge\frac{(1-2v)(40v-10)}{240(1+v)}\ge0.
$$
These are all possible endpoints of (2), giving (1).

To check (3), use the same four cubic coefficients in $t$ as in the straddling calculation. Subtract $5D^2$ and add $9(1-2v)_+D^2$. On $1/2\le v\le3/4$ the resulting coefficients are
$$
\begin{aligned}
 &26+36v-90v^2,\\
 &(15v^4+174v^3-152v^2+22v+33)/3,\\
 &(1-v)(36v^4+229v^3+39v^2-16v-12)/3,\\
 &(1-v)^2(45v^4+144v^3+65v^2-28v-19).
\end{aligned}
$$
The first is positive by concavity, the second by $v^2(1-v)\le4/27$. The last two bracketed polynomials increase from positive values at $1/2$. On $1/4\le v\le1/2$ set $b=1-2v\in[0,1/2]$. The first coefficient is $62-36v-90v^2>0$. The other three, up to positive factors $1/48,(1+b)/48,(1+b)^2/64$, are
$$
\begin{aligned}
 &15b^4-552b^3+1102b^2+1232b+459,\\
 &27b^4-382b^3+864b^2+94b+165,\\
 &45b^4-432b^3+1034b^2-440b+65.
\end{aligned}
$$
Replace $b^3$ by $b^2/2$ in the negative terms. The last polynomial is then bounded below by $818b^2-440b+65>0$. This proves (3).

## Averaging

As in the [straddling case](straddling.md#averaging-and-integrating), $f(v)-v^2/8$ remains convex by the [agreement lemma for $h=1$](../opening/README.md#agreement), and $b'(v)\ge7v/32$ on $v\le1/2$. With $a=x/(2s)$, $j=ts^2$, repeat that calculation using (1). The only changes are the constant $48$ replacing $62$ and the following estimate, which no longer requires $x\le z/2$,
$$
 \frac{aj[2-(1-a^2)j]}{20}+\frac{3a^2}{80}(1-j/2)
 \le\frac{j(2-3j/4)}{40}+\frac{3(1-j/2)}{320}\le\frac{23}{640}.
$$
The last quadratic increases up to $j=1$. Since $23/640-29/1280=17/1280$ and $1+a-2a^2\le9/8$,
$$
 \partial_s V(x,s,z,y)\ge99s/1280-17x/2560-9z/1536 .
$$
Put $u=w/z\in[1/2,1]$. Integration and $y/w\ge1/2$, $w+y\ge2y$ give
$$
 \frac{V(x,w,z,y)-V(x,y,z,y)}{w^2-y^2}\ge
 \frac{99}{2560}-\frac{17}{1280}\frac{x}{4y}-\frac{1}{256u}.
$$

For the other comparison retain the agreement probability $P\ge1/2+x/(4y)$ in the [fifth-vote bound](fifth-secant.md). The difference between the conditional upper bounds after disagreement and agreement is
$$
 C(u)/2-9(2u-1)/320\ge1/80 .
$$
Thus the fifth-vote secant is at most $3/100+7(2u-1)/1600-x/(320y)$. Subtracting from the second-voter bound and using $x\le y$ leaves
$$
 \frac{99}{2560}-\frac{1}{5120}-\frac{1}{256u}-\frac3{100}-\frac7{1600}(2u-1)>0.
$$
This is concave in $u$, and the values at $1/2$ and $1$ are both positive. The exchange follows.
