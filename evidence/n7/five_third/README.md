# Moving the strongest from third to fourth

Use the [five-observation objective](../five_positions/README.md) with
abilities normalized by the strongest, and let $t$ be its physical square.

**Theorem.** Suppose $0<x,y<w<1$ and $\min(x,y)\le e\le1$.
Then $(x,y,w,1,e)$ strictly beats $(x,y,1,w,e)$, including when ballot
two copies. This excludes $23645,23654,24653,32645,32654,42653$ in
zero-based ranks. The proof uses an exact integer certificate.

## 1. Conditional exchange and stopping

Write
$$
 D(v,b)=2+tv(b-v),\quad K(v,b)=(b+v)/D(v,b),\quad P(v,b)=(b+v)D(v,b)/(4b).
$$
At $0\le v<b$ the magnitudes and probabilities are
$K(\pm v,b),P(\pm v,b)$. Otherwise copy. Denote averaging by $T_b$.
In units of four times the advantage divided by physical strongest ability,
the terminal payoff is $2v$ and one vote adds $g_b(v)=(b-v)_+^2/b$.

On unanimity through two let $v$ be the incoming magnitude. Then
$v\le3w/4$. Write $r_b=K(v,b)$, $p_b=P(v,b)$ for $b=w,1$.
We show swapping $1,w$ to $w,1$ increases the unanimous magnitude
and decreases its probability. This can only reduce the subtraction of
the fifth gain on four unanimous votes.

If $r_1\ge w$, the new magnitude $K(r_w,1)$ exceeds $r_1$.
Put $s_w=K(-v,w)$. Since $v\le3w/4$,
$$
 r_w+s_w=w\left(1+\frac{t^2v^2(w^2-v^2)}{D(v,w)D(-v,w)}\right)
 \le 4w/3.
$$
Indeed the fraction is at most $(1/4)/(2\cdot11/16)$.
The martingale identity gives $r_w-v=(1-p_w)(r_w+s_w)$.
As $\partial_vP(v,1)\le3/4$ and
$P(r_w,1)\ge(1+v)/2\ge r_1\ge w$, we have
$P(r_w,1)-p_1\le(1-p_w)P(r_w,1)$ as required.

If $r_1<w$, put $L=D(v,w)^2D(v,1)^2$,
$J=(1-w)(1-tv^2)^2$ and $a=1+w$. Direct subtraction gives
$$
\begin{aligned}
 L D(r_w,1)D(r_1,w)[K(r_w,1)-K(r_1,w)] &=2J B,\\
 16wL[p_1P(r_1,w)-p_wP(r_w,1)] &=J[2a+tv(w-v)(1-v)]C,\\
 B&=8+t[5v(a-v)-2w^2-w-2]\\
 &\quad + t^2[v^2((v-a)^2+w)-vwa],\\
 C&=16+t[8av-12v^2-2w^2-2]\\
 &\quad +t^2[v^2(2v^2-3av+w^2+4w+1)-vwa].
\end{aligned}
$$
Here $B\ge8-5-2>0$ and $C\ge16-4-2>0$. For $C$, use
$2a\ge3v$ and minimize $2v^2-3av+w^2+4w+1$ at $v=w$ on $[0,w]$.

## 2. Combining agreement and split

Let $v=uw$ be the input after the first pair. For the **unstopped**
difference define
$$
 A=\frac{(T_wT_1-T_1T_w)T_e(2|\cdot|)(v)}{1-w}.
$$
If $w\le K(-v,1)$ the old fourth ballot copies at both outputs.
The new active ballot $w$ strictly improves the expectation of
$T_1T_e(2|\cdot|)$ by Jensen. The latter is [even, convex and strictly
increasing](../opening/README.md) on positive magnitudes, hence cannot
be affine across both signs. This handles $w\le4/11$ since $v\le3w/4$.

The [verifier](verify.cpp) proves the following with $0\le t\le1$,
$4/11\le w\le1$ and $w>K(-v,1)$. At $w=1$ use the limiting secants.
All decimals denote rationals.

* For $0\le u\le3/4$, $0<e\le1$, $e\ge(4u-2)w$, we have $A>0$ except
  possibly when $u\ge.525$, $w\ge7/8$, $t\le1/6$, $e\le3/8$.
  There $A>-.019w^2$.
* For $0\le u\le.476$, $w\ge7/8$, $t\le1/6$, $0<e\le3/8$,
  we have $A>.036w^2$. Here $K(-v,1)\le1/2<w$.

The first bound applies to either input. Copying at vote two gives
$v=x/2\le w/2$. Otherwise split has magnitude at most $y/2$, and
agreement has magnitude at most $(y+x/2)/2\le w/2+e/4$.

In the exceptional region only agreement can lose. Also $x\le y$,
since otherwise the active agreement has magnitude at most
$y\le e\le3/8<.525w$. Thus $h=x/2\le3/16$ and
$y\ge2v-h\ge117/160$. Its agreement probability satisfies
$$
 P(h,y)\le(1+30/117)(1/2+1/128)<.64.
$$
By the sum identity in §1,
$K(h,y)+K(-h,y)\le1.001y$, since $D(h,y)D(-h,y)>3$ and
$t^2h^2\le1/1024$. Hence the split input is at most $.476w$.
The combined lower bound is positive by $.36\cdot.036>.64\cdot.019$.

## 3. Exact certificate

Run `sh n7/five_third/run.sh`. The two traversals visit 18,171 and
3,725,595 nodes, counting internal nodes. They use the
[fixed-point primitives](../five_positions/fifth.cpp) with denominator
$2^{24}$, directed integer rounding and trapped signed overflow.
The normalized input $u$, $w,t,e$ range over the boxes in §2 with
outward rounding. Bisect a longest weighted side (weights $4,4,2,1$)
with shared endpoints. A box outside $e\ge(4u-2)w$ can be discarded.
The conditional bounds are applied only when $v\le w$ holds on the box.
In the general traversal a box wholly satisfying the exceptional
conditions may add $.019w^2$ to $A$ before testing positivity.
The separate traversal subtracts $.036w^2$.

### A quick sufficient test

Write $M_b(z)=z+H_b(z)$ for the expected squared posterior at
squared input $z$,
$$
 H_b(v^2)=\frac{(b^2-v^2)_+(1-tv^2)^2}{D(v,b)D(-v,b)}.
$$
For $e>0$ multiply the final payoff by $e$ to obtain
$eT_e(2|\cdot|)(l)=e^2+l^2-(l-e)_+^2$.
By [one-vote convexity](../moment/README.md#1-one-observation),
$T_w M_1(\cdot^2)(v)\ge M_1(v^2)+\beta H_w(v^2)$,
$\beta=(12-4t+t^2)/16$. Also $H_w(l^2)\le(w^2-l^2)_+/4$.
Thus in the general traversal one may accept if
$$
 \beta H_w(v^2)-T_wT_1[(\cdot-e)_+^2](v)
 -T_1[(w^2-\cdot^2)_+](v)/4>0 .
$$

### Unstopped difference through four

Before the terminal gain the normalized difference is
$$
 B_0=\frac{H_w(v^2)-T_1g_w(v)}{1-w}.
$$
When $K(v,1)\le w$ put $z=v^2$, $D_b=D(v,b)D(-v,b)$,
$\alpha=(1-tz)^2/D_1$. Expanding gives
$$
 B_0=\frac{w-z-\alpha[1+w+w^2-z+w(w^2-z)t^2 z(1+w)/D_w]}w .
$$
This avoids division by $1-w$. Else use the direct quotient only
when $w$ is bounded below one.

### Terminal gain

On each pair of signs let $(p,a)$ and $(q,b)$ be old and new path
probabilities and magnitudes. A dot denotes new minus old divided by
$1-w$. The contribution is
$$
 \dot p\, g_e(a) - q\dot a\, m_e(a,b),\qquad
 m_e(a,b)=\int_0^1 2(1-[(1-s)a+sb]/e)_+\,ds.
$$
For $a\le b$, $m_e$ is zero below $a$, $(e-a)^2/[e(b-a)]$
between, and $(2e-a-b)/e$ above, with continuity at equality.
On a box allowing copying by the old fourth voter, use the two
probability terms $qg_e(b)/(1-w)$ and $-pg_e(a)/(1-w)$ directly.
Copying has mass one on confirmation and zero on dissent.

On active inputs paired as $(V,H)$ old and $(V',H')$ new, including
the ballot sign in each prior, direct subtraction gives
$$
\begin{aligned}
 \dot K&=\frac{(1-KtV')\dot H+(1-Kt(H-V-V'))\dot V}{D(V',H')},\\
 4H\dot P&=[2+t(H^2-V^2-VV'-V'^2)]\dot V
             +V'[tH-(2-tV'^2)/H']\dot H ,
\end{aligned}
$$
where $K=K(V,H)$. Multiply by the exact product rule for secants.
The direct intervals for $g_e,m_e$ use monotonicity in $e$ and
reverse monotonicity in each magnitude.

### Optional interpolation in the last ability

Each term $d g_e(a)+r m_e(a,b)$ has a pointwise lower bound obtained by
using the lower coefficients $d,r$ and, for each summand separately,
the upper magnitude endpoints for positive coefficients, lower ones
for negative coefficients. Multiply this fixed lower bound by $e$.
For $e\in[l,h]$, $l>0$, interpolate its endpoint values. Negative
coefficients are harmless because $eg_e$ and $em_e$ are convex in $e$.
The positive terms incur at most
$$
 \frac{(h-l)^2}{4}\sum d_+ + \frac{h-l}{2}\sum r_+
$$
of chord error. The first bound uses second derivative at most two,
the second the integral of hinges of slope two. Skip zero or affine
terms. The program uses this test only when both endpoints exceed
the error, optionally bisecting $e$ four times before falling back
to the outer box subdivision.

### Diagnostic obstruction to a simpler proof

Agreement alone cannot suffice. For the physical ordered abilities
$(240,998,1000,999,241)/100000$ the swap strictly decreases correctness
conditional on agreement through two, but strictly increases it
unconditionally. The [rational diagnostics](check.py) use state
likelihoods and a tally stop independently of the certificate.
