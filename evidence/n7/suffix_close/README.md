# Only two suffixes from thirteen eighths

**Theorem.** Fix a prefix $X,Y,p,gp$ in physical units with $X<Y<p$, $Y\ge15p/32$, $13/8\le g\le7/4$. Write the remaining abilities as $a_0<b_0<c_0<p$. Either $c_0b_0a_0$ or $b_0c_0a_0$ is optimal among all completions. The suffix $a_0c_0b_0$ loses strictly if its first vote is informative on any positive-mass live history. Otherwise descending order weakly dominates it with equality decided by the [copying tests](../three/README.md).

This extends the [ordered suffix proof](../suffix_ordered/README.md). Below $7/4$ a final vote can copy even on dissent by voter six. We include that branch, sharpen the copying estimate and use rational interval checks.

## 1. Histories

Divide magnitudes and abilities by $c_0$. Put $a=a_0/c_0$, $b=b_0/c_0$, $z=p/c_0>1$, $C=gz$, $t=c_0^2$. For a vote of ability $x$ with bias $u$ toward it, use
$$
 D(u,x)=2+tu(x-u),\quad K(u,x)=(x+u)/D(u,x),\quad P(u,x)=(x+u)D(u,x)/(4x).
$$
At $|u|\ge x$ copy the favorite and preserve the magnitude. Write $G(x,u)=(x-u)_+^2/(4x)$ for the gain in expected half magnitude at magnitude $u$.

By [last-pair sorting](../suffix/README.md) retain $A=a1b$, $B=b1a$, $E=1ba$. Reflect the first vote to plus. The agreement and split magnitudes after two votes satisfy $15z/64\le v\le3z/4$, $0<m\le\min(v,z/2)$. Put $s_u=K(u,z)$ and $d_u=K(-u,z)$. The trailer-favored 3–1 tally and the three ties have magnitudes

| History | Magnitude | Lower bound in units of $z$ |
|---|---|---|
| $+++-$ | $h=K(-s_v,C)$ | $3/8$ |
| $+--+$ | $r=K(-s_m,C)$ | $7/16$ |
| $+-+-$ | $R=K(-d_m,C)$ | $9/16$ |
| $++--$ | $J=K(d_v,C)$ | $13/16$ |

Here $h\le r<R\le J$ by monotonicity. Other live histories favor the 3–1 leader at magnitude at least $9z/16$. If $a\le r$ the [copying comparison](../suffix/README.md#the-tied-case) applies on all ties and sorting on 3–1 histories is strict wherever $a$ is informative. Assume henceforth $r<a$.

For conditional correctness $V$ divided by $c_0$, put
$$
 U=\frac{V(B)-V(A)}{b-a},\quad W=\frac{V(E)-V(A)}{1-a},\quad
 \lambda_l=\left(\frac{23(1-a)}{20(a-l)}-1\right)_+\quad(l<a).
$$
It suffices to prove positive expectation of $U+\lambda_r W$. This coefficient is fixed before voting.

## 2. History probabilities

Use $p_h,p_r,p_R,p_J$ for the respective masses. We need
$$
 p_h\ge p_r,\quad p_R/p_r\le F(r)=\min(1,15r/4-109/100),\quad r+R\ge9/8. \tag{1}
$$
For $L(u)=-\log P(-u,C)$ the increasing convex derivative is
$1/(C-u)+t(C+2u)/D(-u,C)$. Upper bounds on $zL'$ at $u/z=7/8,3/4,1/2$ are $5/2,21/10,8/5$ by $tC^2\le1$, $g\ge13/8$.
The log odds on vote two are at least $X/Y$, and confirmation by $z$ is likelier after agreement. The log cost of dissent by $C$ is at most $(5/2z)(7/10)(v-m)<X/Y$ since $K_u(u,z)\le(1+tz^2)/2<7/10$ on positive inputs and $v-m\le X/(2c_0)$. Thus $p_h\ge p_r$.
The secant of $L$ from $d_m$ to $s_m$ is below $2/z$ by averaging the last two derivative bounds. Since $s_m-d_m\le m$, this costs at most the third vote's log odds $2m/z$ in favor of confirmation. Hence $p_R\le p_r$.
For $s=s_m,d=d_m$ use
$$
 K(-u,C)\ge(C-u)/2+tu(C^2-u^2)/4\ge(C-u)/2+tz^2u/2
 \quad(u=s,d),
$$
and $(s+d-z)/(s+d)=t^2m^2(z^2-m^2)/[4(1-tm^2)]\le tz^2$. Addition proves the sum bound.

Define $M(l)$ and $D_0(l)$ by the first applicable row.

| $l$ up to | $M(l)$ | $D_0(l)$ |
|---|---|---|
| $17/32$ | $9/50$ | $9/200$ |
| $9/16$ | $9/50$ | $1/25$ |
| $19/32$ | $11/50$ | $7/200$ |
| $5/8$ | $1/4$ | $1/50$ |
| $21/32$ | $5/16$ | $3/200$ |
| $11/16$ | $2/5$ | $1/200$ |
| $1$ | $2/5$ | $0$ |

Two three-variable checks give the affine part of (1) and
$$
 (1-J)_+p_J\le(1-h)M(h)p_h . \tag{2}
$$
Use units of $p$, i.e. put $z=1,C=g,t=p^2$. The probability ratios are invariant. Restoring the larger factor $z$ increases $F(r)$ and $M(h)$ and decreases $(1-J)_+/(1-h)$. For (2) compare $P(-v,1)P(d_v,g)(1-J)_+$ to $M(h)P(v,1)P(-s_v,g)(1-h)$. For (1) compare $P(-m,1)P(-d_m,g)$ to $(15r/4-109/100)P(m,1)P(-s_m,g)$ where the affine factor can be below one.
Finally $J-h\ge3z/16$. Indeed $J-C/2\ge d_v/4$, $C/2-h\ge s_v/(4+2s_v/C)\ge3s_v/16$ at $t\le C^{-2}$, and $s_v+d_v\ge z$ by the sum identity. Thus $J>1$ if $h\ge13/16$.

## 3. Paying for ties where the weakest voter copies

At $l=R,J$ with $a\le l<1$, put $q=P(-l,1)$, $s=K(-l,1)$. We have $s/b\le 14/27$ at $R$. Indeed when $R\le3/4$, $D(-R,1)>3/2$ and $(1-R)/r\le7/9$ by (1). For $R>3/4$ use $D>6/5$, $r\ge7/16$. At $J$, $s/b\le5/14$ by $J\ge13/16$. These also give $s<a$ by replacing $b$ by $a$.

The [copying comparison](../thirdlast/README.md#3-tied-histories) gives
$$
 U\ge-q(1-s^2/(ab))/4,\qquad
 (1-a)W\ge q P(-s,b)G(a,K(-s,b)).
$$
For the first bound, the continuation in $B$ after vote five is convex in magnitude on $[0,1]$ and increasing above $9/16$. In the linked supporting-line proof $j+G(a,j)$ still has slopes in $[0,1]$ and intercepts in $[0,1/4]$ including $j\ge a$. Each support's derivative after taking expectation is at least $u/2-(2+t)/16$ at $u\ge9/16$. Jensen therefore permits replacing vote five by a copy, costing only $q[G(b,s)-G(a,s)]$ compared to $A$.

If $D=D(-s,b)$, then
$$
 P(-s,b)G(a,K(-s,b))
 =\frac{(b-s)(aD-b+s)_+^2}{16abD}
 \ge\frac{(2a-b)_+^2}{32a}(1-s/b)(1+3s/(5b))^2.
$$
Indeed $a(b+s)\le l(2-l)\le1$ since $s\le1-l$, and $t<2/5$. The last two factors have product at least $\eta_R=4/5$, $\eta_J=9/10$ on the stated ranges by concavity. Write
$$
 D_\eta(\lambda)=\left(1-\eta\lambda\frac{(2a-b)_+^2}{8a(1-a)}\right)_+ .
$$
Thus the loss in $U+\lambda W$ is at most $(1-J)_+ D_{9/10}(\lambda)/8$ at $J$. For $R$ keep the correction involving $s^2$. Put
$$
 L_*=\min(1-a,7/16,r-1/8),\qquad v_*=\frac{L_*^2}{4ab},\qquad
 T(D)=\min(D,\max(2v_*,D-v_*)).
$$
Then the loss is at most
$$
 (1-7t/16)L_* T(D_{4/5}(\lambda))/8. \tag{3}
$$
Indeed $w=1-R\le L_*$ by (1), $q\le w(1-7t/16)/2$, $s\ge w/2$. For $0\le x=w/L_*\le1$ use $x(D-v_* x^2)\le T(D)$ by the tangent $x^3\ge3x-2$. At $l\ge1$ all three voters copy.

## 4. Positive total comparison

On a 3–1 tally $W\ge0$ by [suffix sorting](../suffix/README.md). With the leader favored $U\ge0$ by the [leader calculation](../thirdlast/README.md#4-the-two-31-histories). For magnitude at least $9/16$ and an active first voter, the first factor's log derivative is at least $16/7-1-t/(2-2t)>1/2$, exceeding the terminal cost. Otherwise $A$ cannot change the verdict.

Set $G_0(l)=(1-l)D_0(l)$. The remaining checks give
$$
\begin{aligned}
 U+\lambda_h W&>G_0(h)+(1-h)M(h)D_{9/10}(\lambda_h)/8 &&\text{at }h,\\
 U&>0 &&\text{at every informative tie }l<a,\\
 U+\lambda_l W&>0 &&\text{at informative ties }l>9/16,\\
 U+\lambda_r W+G_0(r)&> F(r)(1-7t/16)L_* T(D_{4/5}(\lambda_r))/8 &&\text{at }r.
\end{aligned} \tag{4}
$$
In the first line omit the $M$ term at $h\ge13/16$, where $J>1$.

Since $\lambda_r\ge\lambda_h$, the history $h$ covers the copying loss at $J$ by (2) with more than $p_hG_0(h)$ left. At informative $R,J$, interpolate between the second and third lines since $\lambda_r\le\lambda_l$. By (1), (3) and the last line, the split histories contribute more than $-p_rG_0(r)$. Since $p_h\ge p_r$ and $G_0$ decreases, this proves strict improvement.

## 5. Finite inequalities

Run `sh n7/suffix_close/run.sh`. The [verifier](verify.cpp) uses [signed integer intervals](../suffix_ordered/verify.cpp) rounded outward at scale $2^{24}$, with overflow traps and both closed halves at each split. The first coordinate of each box in (4) starts in successive intervals of length $1/32$. Both adjacent checks cover each discontinuity, including the value on its left. The starting scale is $0\le t\le64/169$.

* For (2) and the affine part of (1) use $(v,g,t)$ and $(m,g,t)$ as normalized in §2, with $v\in[15/64,3/4]$, $m\in[0,1/2]$, $13/8\le g\le7/4$. Clip by $tg^2\le1$. The weights on widths for the longest-side rule are $(11,7,6)$. The proofs use 2,895 and 439 boxes.
* For the trailer use $(h,u,v',t)$ with $3/8\le h\le1$ and $0\le u\le v'\le1$, where $u=(a-h)/(1-h)$ and $v'=(b-h)/(1-h)$. Use the [trailer secant](../thirdlast/README.md#4-the-two-31-histories) divided by $1-h$ with $23/20$ in place of $11/10$. The rational identity for $f$ and the lower bound on $W$ there require only $h<a<b<1$. Include the positive correction only where both strict indicator conditions hold throughout. Subtract $D_0(h)$ and the indicated multiple of $M(h)/8$. Weights $(4,3,2,6)$ give 225,910 boxes.
* For informative ties use $(l,k,v',t)$ with $7/16\le l\le1$, $k=(a-l)/(1-l)$, $v'=(b-a)/(1-a)$ in $[0,1]$. Use the [tied secants](../thirdlast/README.md#5-reproducing-the-two-certificates) with the following correction. For successive abilities $X',Y',Z'$ and magnitude $j$ after $X'$, let $L=(Y'-j)_+$ and $V=Z'D(-j,Y')$. The expression multiplied by $L/Y'$ in that proof becomes
$$
 V+2L+L^2/V-(L-V)_+^2/V.
$$
This subtracts the spurious gain at $Z'$ when it copies. Only a first dissent with $a<1/2$ needs correction, since after confirmation $K(-j,Y')\le K(-7/16,1)<7/16$ on a live dissent. The positive-part square uses the sum of positive parts as secant multiplier for two nonnegative arguments, or an interval from zero to that sum across a crossing. Multiply (4) by $k$ to avoid division by $a-l$ and use $k\lambda_l=[23(1-k)/20-k]_+$. When this vanishes compare directly. Weights $(11,7,3,2)$ give 53,932,936 boxes.

For the last two checks clip the upper end of $t$ by $l\ge (13/8-u_0)/(2-tu_0(13/8+u_0))$, where $l=h,u_0=7/8$ on the trailer and $u_0=3/4$ on ties. This follows by monotonicity of the dissent update and $z\ge1$.

The separate [diagnostics](check.py) compare all six suffixes on 2,661 profiles including 837 threshold equalities, with 942 independent state likelihoods and eight cases of the extra copying branch. These samples do not enter the proof.
