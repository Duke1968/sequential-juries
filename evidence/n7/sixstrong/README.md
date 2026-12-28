# Stopped insertion and the third position

**Six-strongest consequences.** In a canonical six-informative optimum, omitting a stronger seventh voter requires a [2–2 tie followed by an informative sixth vote](split.md), hence the sixth ability must exceed twice the seventh. A separate [criterion for positions 4–6](trio.md) also forces the six strongest, even when the sixth voter exceeds this threshold.

**Theorem.** Write a canonical six-informative order as $x,y,h,b,c,d,a$ in physical units. Put
$$
 \theta(c)=\frac{c(6-c^2)}{4+2c^2},\qquad U=K(x/2,y).
$$
An optimum must satisfy $h>a$ under either condition below.

1. $d<c$.
2. $c<d\le\theta(c)$ and at least one of $b\le2c$, $K(-a,b)\ge c$, $U\ge a$ holds. The middle test is needed only when $b>2c$.

In particular this excludes a weak third voter whenever $d\le2a$. Indeed the [fourth-position theorem](../ranks/README.md) gives $b,c,d>a$. If $d\le 2a$, the sixth voter copies after every descendant of a 2–2 tie, since dissent would leave a 3–3 magnitude below $d/2\le a$. If $c<d$, every such tie therefore has magnitude at least $d$. Swapping $c,d$ preserves the value there. On 3–1 histories the [suffix lemma](../suffix/README.md) weakly favors the swap, strictly wherever $c$ is informative. This contradicts optimality. Thus $d<c$ and $b>d/2$.

We prove a stronger statement. Suppose $h<a<\min(b,c,d)$, $y>x/2$ and $h$ is informative. Under the stated conditions, if $a$ copies at every live final history, then
$$
 \rho(xyhbcda)<\max\{\rho(xybcdah),\rho(xyabcdh)\}.
$$
Outside the direct deletion case, the comparison uses the **same fixed mixture** on the agreement and disagreement histories after $x,y$. The endpoint test $K(-a,b)$ is evaluated under the hypothesis $a<b$.

## 1. Posterior notation

Use the [posterior operators](../opening/README.md), measuring expected correctness above $1/2$. The current value is $f_0(v)=|v|/2$ at signed bias $v$. Write
$$
 D(v,t)=2+v(t-v),\qquad K(v,t)=\frac{t+v}{D(v,t)},\qquad
 p(v,t)=\frac{(t+v)D(v,t)}{4t},\qquad g(t,w)=\frac{(t-w)_+^2}{4t}.
$$
Here $p$ gives the probability of voting for the designated side and $K$ the resulting bias toward it. For $v\ge t$ take $p=1,K=v$. For $v\le-t$ take $p=0$ and omit the zero-mass branch. $g$ uses a nonnegative magnitude $w$. Write $T_t$ for expectation over the two posteriors, so $T_t f_0(w)=w/2+g(t,w)$ for $w\ge0$.

When a term has the form $p(v,t)F(K(v,t))$, replacing convex $F$ by a supporting line $\alpha w+\gamma$ gives a lower support with second derivative
$$
 \frac{\alpha-3v\gamma}{2t}\quad (|v|<t).
$$
At a point of twice differentiability this bounds the second derivative from below. All functions below are continuous piecewise rational with finitely many pieces. At an interior junction the supporting line construction gives a differentiable lower support, hence the derivative jump is nonnegative. These facts justify the convexity arguments also at the junctions.

## 2. An insertion inequality for unequal continuations

Let $0<u\le q<a$ and suppose $A,C$ are convex on $[0,a]$ and $[-a,a]$ respectively, with $A(v)\le C(v)$ on $[0,a]$. For $q<t\le a$ put
$$
 P=p(q,t),\quad Q=1-P,\quad r=K(q,t),\quad s=K(-q,t),\qquad
 L(t)=P A(r)+Q C(-s).
$$
For $t\le q$ put $L(t)=A(q)$. Then
$$
 \frac{t[L(t)-C(q)]}{t^2-u^2}\qquad (u<t\le a)
$$
is nondecreasing. This also holds for $q\ge a$ if $L(t)=A(q)\le C(q)$ throughout.

**Proof.** On the copying interval the claim follows from $A(q)\le C(q)$. Elsewhere set
$$
 k=\frac{t(t^2-u^2)}{t^2+u^2},\qquad X^*=X-kX'.
$$
It suffices to prove $L^*\le C(q)$. Here $P^*>0$ since $P'\le0$, and
$$
 P r=\frac{(t+q)^2}{4t},\quad Qs=\frac{(t-q)^2}{4t},\quad
 P(r-q)=\frac{(1-q^2)(t^2-q^2)}{4t}.
$$
Consequently $w=(Pr)^*/P^*$ lies in $[0,q]$. The lower bound uses $k\le t$ and the upper bound uses $k\ge t(t^2-q^2)/(t^2+q^2)$. Also $Y=-(Qs)^*\ge0$ since $k\ge t(t-q)/(t+q)$, and $P^*w+Y=q$ by the posterior mean identity.

By the tangent inequality,
$$
 [P A(r)]^*\le P^* A(w)\le P^* C(w).
$$
For any subgradient $m$ of $C$ at zero,
$$
 [Q C(-s)]^*=Q^* C(-s)+kQ s'C'(-s)\le Q^* C(0)+Y m .
$$
Indeed $s'>0$. For $Q^*\ge0$ use $C(-s)\le C(0)-s C'(-s)$ and $C'(-s)\le m$. For $Q^*<0$ use $C(-s)\ge C(0)-s m$ instead. The chord of $C$ on $[0,q]$ bounds $C(w)$ above, and its slope bounds $m$ above. Since $P^*+Q^*=1$ and $P^*w+Y=q$, addition gives $L^*\le C(q)$. Integrating piecewise, with continuity at copying, proves the claim.

## 3. The two continuations after the third vote

Let $A(v)$ be the value through $b,c,d$ starting 3–0 with bias $v\ge0$ toward the leader. Let $C(v)$ be the value through them starting 2–1 with signed bias $v$ toward the leader. The latter also describes 2–0 with just these three observations left, since in both cases the only possible early stop suppresses $d$ when $b,c$ support the leader. Thus $C(v)\ge A(v)$ for $v\ge0$ by the additional nonnegative gains. Put $V=T_cT_d f_0$.

### Convexity of $A$

Let $f(w)=w+g(d,w)$ and $B(w)=p(w,c)f(K(w,c))$ for $w\ge0$. A 3–0 leader loses the immediate decision only when $b,c$ both back the trailer. Thus
$$
 A(v)=v/2+p(-v,b) B(K(-v,b)).
$$
Indeed on their consecutive support the gain over locking in the leader equals the resulting trailer bias plus the last observation gain. For $0\le w<c$, every tangent $\alpha z+\gamma$ to $f$ at $z=K(w,c)$ has
$$
 \alpha\ge1/2,\qquad 0\le\gamma\le(1-z^2)/4.
$$
Since $z\ge w$ and $3w(1-w^2)/4<1/2$, the support calculation proves convexity of $B$ on $[0,c]$. Its tangent slopes and intercepts are nonnegative. The intercept obtained from the tangent to $f$ is
$$
 \alpha\frac{c^2-w^2}{4c}+\gamma\left(\frac12+\frac{w^3}{2c}\right).
$$
For $w\ge c$, $B(w)=f(w)$ has the same properties. If $d\le c$, the derivatives at $c$ agree since $f(c)=c$, $f'(c)=1$. Otherwise the test $b\le2c$ or $K(-a,b)\ge c$ ensures that $K(-v,b)$ stays on just one piece for $0\le v\le a$. The support formula at $-v$ therefore proves convexity of $A$ on $[0,a]$. If $U\ge a$ this proof for $A$ is unnecessary, as the varying third vote copies on agreement.

### Strict convexity of $C$ outside the small-$b$ case

Here we exclude $d<c$, $d>\theta(c)$ and $b<d/8$ simultaneously. Section 5 treats that case directly.

For $w\ge0$ let
$$
 J(w)=p(w,c)g(d,K(w,c)),\qquad M(w)=V(w)-J(w)=w/2+p(-w,c) f(K(-w,c)).
$$
Thus $M$ is the value when support for the leader by $c$ suppresses $d$. It is convex by the support formula. At $w=c$ it joins $w/2$ from above, giving a nonnegative derivative jump. With $r=K(v,b)$ and $s=K(-v,b)$ we have
$$
 C(v)=p(v,b)M(r)+p(-v,b)V(s)\qquad (|v|\le a<b).
$$
Use supporting lines $\alpha z+\gamma$ at $r$ for $M$ and $\beta z+\delta$ at $s$ for $V$. Choose the right derivative for $M$ and left derivative for $V$. A lower bound on $2b C''(v)$ is
$$
 \alpha+\beta+3v(\delta-\gamma). \tag{1}
$$

We record three estimates.

* $V'(s)\ge s/(4\max(c,d))$ for $s>0$ with $s<c$. Indeed on $(0,c)$ the slopes of $T_d f_0$ at $K(\pm s,c)$ are at least $K(\pm s,c)/(2\max(c,d))$, and these magnitudes sum to at least $c$ by direct substitution. The intercept at the larger magnitude is no greater. The support calculation gives $V''\ge1/(4\max(c,d))$. Use $V'(0)=0$. For $s\ge c$ the right branch is $T_d f_0$, so in particular $\beta\ge s/4$ everywhere.
* If $d\le\theta(c)$, then $J$ is nonincreasing. On $0\le w<c$ where positive its logarithmic derivative is
$$
 \frac{1}{c+w}+\frac{c-2w}{D(w,c)}-\frac{2K_w(w,c)}{d-K(w,c)}.
$$
This decreases because $D$ is concave and $K$ is increasing convex there. In fact $D^3 K_{ww}/2=c^3+(6-3c^2)w+3cw^2+w^3$. At zero the displayed derivative is nonpositive exactly for $d\le\theta(c)$ when $d>c/2$. For $w\ge c$, $J=g(d,w)$. Also $J\le J(0)=(d-c/2)_+^2/(8d)$. This gives $3J<1/4$ since for $d\le c$ one has $J(0)\le c/32$, while for $c<d\le\theta(c)\le3c/2$ one has $J(0)\le d/18$.
* In the remaining case $d<c$, $d>\theta(c)$, we use monotonicity of $J$ only at $w\ge d/4$. On this range below $c$ the first two terms in the logarithmic derivative sum to at most $4/(5d)+c/2-d/4\le21/(20d)$ when $w\le c/2$, and at most $4/(5d)$ otherwise. Since $K_w\ge1/4$ and $d-K\le7d/16$, the subtracted term is at least $8/(7d)$ wherever $J>0$. On the full range $J\le d/16$ since $K\ge c/2>d/2$. Finally $M'(w)\ge M'(0)\ge-d/64$ by convexity. Indeed $V'(0)=0$, and for $d>c/2$,
$$
 J'(0)=\frac{d-c/2}{16d}\left[\frac{(2+c^2)(d-c/2)}c-(2-c^2)\right]\le d/64.
$$
The bracket is at most $d/2$, as seen at $d=c$ and then by linearity. For $d\le c/2$ the derivative vanishes.

First assume $d\le\theta(c)$ or $b\ge d/2$. For $v\ge0$, $r\ge b/2$ so in both cases $J$ is nonincreasing at $r$. Hence $\alpha\ge\beta>0$, and $\gamma\le\delta$ by $M(r)\le V(r)$ and convexity of $V$ with $r\ge s$. Expression (1) is positive.

For $v=-w<0$, $r<s$ and
$$
 \delta-\gamma\le J(r)+r(\alpha-\beta)
$$
by the supporting line to $V$ at $s$. Since $r\le K(-w,1)=1/(2+w)$, we have $3wr<1$. Thus (1) is at least
$$
 (1-3wr)\alpha+(1+3wr)\beta-3wJ(r).
$$
When $d\le\theta(c)$ use $\alpha\ge0$, $\beta\ge s/4>w/4$ and $3J<1/4$. In the other case $\beta-3wJ>s/16\ge b/32\ge d/64$, offsetting $\alpha\ge-d/64$. 
It remains to verify (1) when $\theta(c)<d<c$ and $d/8\le b<d/2$. The support formula gives $M^{\prime\prime}\ge1/(4c)$ on $(0,c)$ since $f'\ge1/2$ and its tangent intercept is nonnegative. Consequently $\alpha\ge r/4-d/64$. Also $r+s\ge b$. When $v\ge0$, we have $\gamma\le M(0)\le V(0)$, $\delta\ge V(0)-s/2$ since $V$ is convex with terminal slope $1/2$. Using $vs\le2v(b-v)/3\le b^2/6$ gives
$$
 (1)\ge b/4-d/64-b^2/4>0.
$$
For $v=-w<0$ the same estimate gives $3wr\le b^2/2$. Write $x=b/d$. Since $r\le b/2$, $p(r,c)\le1/2+3r/(4c)$ and $K(r,c)\ge d/2$, we have $J(r)\le (1/2+3x/8)d/16$. Using the previous lower bound for (1) now gives
$$
 (1)\ge (1-b^2/2)b/4-d/64-3b(1/2+3x/8)d/16
 \ge \frac{d}{128}\left[x(20-9x-16x^2)-2\right]>0.
$$
Indeed $x(20-9x-16x^2)\ge x(20-17x)>2$ by concavity and the endpoints of $[1/8,1/2]$. This proves strict convexity throughout $[-a,a]$ in every case of this section.

## 4. The fixed mixture

The positive-mass split after $x,y$ has magnitude $u=K(-x/2,y)<h$, the minimum after two votes. Let $D_0$ be the conditional value of observing just $b,c,d$ from that history, with stopping. Let $L(t)$ be the conditional value through $t,b,c,d$. We prove on both histories that
$$
 L(h)-D_0\le\lambda[L(a)-D_0],\qquad
 \lambda=\frac{a(h^2-u^2)}{h(a^2-u^2)}\in(0,1).
$$
On agreement, $D_0=C(U)$ and $L(t)$ is exactly the function of Section 2 with $q=U$. That section proves the inequality.

On disagreement, $D_0=(T_b V)(u)$ with no possible suppression. Write $P,Q,r,s$ as in Section 2 with $q=u$. Then $L(t)=P C(r)+Q C(s)$. Both $C(u)$ and $C(-u)$ are at most $D_0$, since removing a possible stop weakly improves value. Now
$$
 \frac{4t[L(t)-D_0]}{(t^2-u^2)(1-u^2)}
 =\frac{C(r)-D_0}{r-u}+\frac{C(s)-D_0}{s+u}.
$$
The right side increases strictly in $t$. Replace $D_0$ by $C(u)$ in the first numerator and $C(-u)$ in the second. The resulting secants increase strictly by strict convexity, and the two omitted nonpositive corrections increase weakly since $r,s$ increase. This gives strictness on the split.

Averaging proves the theorem. The original last voter adds nothing, while keeping the two new orders to completion can only add to the mixture. The [exact tests](check.py) are independent diagnostics.


## 5. Direct deletion when $b<d/8$ and $\theta(c)<d<c$

Take this remaining case separately. We have $d<c<6d/5$ by the definition of $\theta$. Write $V_0=V(0)=d/4+c^2/(16d)\ge5d/16$. For $0\le z\le b$ one has
$$
 V_0\le V(z)\le V_0+\frac{b^2}{4d}<V_0+d/256,\qquad
 d/72<J(z)<3d/64 .
$$
Indeed $d/2<K(z,c)\le(c+z)/2<2d/3$, $K(-z,c)\le c/2<d$, and $1/2\le p(z,c)\le1/2+3z/(4c)<3/4$. This bounds $J$. Both posteriors after $c$ are in the informative range of $d$, so $V(z)$ is $d/4$ plus their second moment divided by $4d$. Their variance is at most $c^2/4$ by the [variance formula](../five/six.md), since
$$
 (2-z^2)^2-c^2z^2-4(1-z^2)^2=z^2(4-c^2-3z^2)\ge0.
$$
Convexity and symmetry give the lower bound.

On a split, deleting $h$ gives at least $V_0$. Keeping $h$ gives $C(v)$ on each resulting branch with $0<v<h<b$. The suppression penalty $p(v,b)J(K(v,b))>d/144$ exceeds $d/256$. Thus deletion improves strictly.

On agreement with $U\ge h$, the third voter copies, so deletion is weakly better. If $U<h$, deletion gives $C(U)\ge V_0-3d/64$. To bound the original agreement value, take $0\le w\le b/2$. Since $p(w,c)\le9/16$ and $K(w,c)<2d/3$, one has
$$
 B(w)\le\frac9{16}\frac{(d+2d/3)^2}{4d}<2d/5.
$$
For $0\le r\le b$ use $p(-r,b)\le(1-r/b)/2$ to get $A(r)\le\max(b/2,d/5)=d/5$. The third voter confirms with probability at least $1/2$. On dissent, the continuation $C(-s)$ is at most $V_0+d/256$. The original value is therefore at most
$$
 \tfrac12(d/5+V_0+d/256)<V_0-3d/64,
$$
as required. Hence the single deletion order suffices in this case.
