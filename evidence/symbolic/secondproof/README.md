# Moving the strongest voter from second to third

**Rotation theorem.** Write abilities in units of the greatest ability $0<c<1$ and put $t=c^2$. For $0<x,h<1$, $h\ge1/2$ and $0<w\le z\le1$,
$$
 V(\min(x,h),\max(x,h),1,z,w)\ge V(x,1,h,z,w),\qquad V=(\rho-1/2)/c .
$$
This rotation places no rank restrictions on $z,w$ relative to $x,h$. Together with the [small-rank theorem](../early/README.md), it covers 24310 and 14320 outright. It reduces 04321 to 03421 when $h\ge1/2$, while the small-rank theorem covers the rest of 04321 directly. Section 5 finishes 34210 on the full domain.

From `evidence/` run `python3 scripts/verify.py`, then `python3 symbolic/secondproof/proof.py`. The [integer checker](proof.py) uses fixed substitutions and no interval arithmetic.

| Comparison | Polynomial signs | Positive coefficients | Negative coefficients |
|---|---:|---:|---:|
| Main rotation | 2 scalar, 41 structural, 105 quadratic | 3,484,976 | 0 |
| Small rotation | 8 | 279,579 | 0 |

The [optional cross-check](test.py) compares 78 polynomial evaluations with rational knot formulas and checks 2,928 lower bounds against the independent voting tree. It exercises both exceptional knot orders in (1), coincident posteriors and both sides of the third-vote herding threshold. Run `python3 symbolic/secondproof/test.py`.

## 1. Three live histories

Call the two orders new and old respectively. Given the first vote, for a prefix $(u,b,d)$ consider agreement ($j=1$) or disagreement ($j=-1$) on vote two, then agreement ($e=1$) or disagreement ($e=-1$) with vote two. The live histories are $A=(1,-1)$, $K=(-1,1)$ and $S=(-1,-1)$. The first two voters are active. In the new order the third voter is active. In the old order, following disagreement the second posterior magnitude is at most $1/2\le h$, so only $A$ can disappear.

Let $P,v$ be a live mass and posterior magnitude. The [conditional identities](../common/README.md) give
$$
 D=8+tju(2b-ju),\quad n=2(2b+ju),\quad m=dD+en,\quad H=2D^2+ten(dD-en),
$$
$$
 P=\frac{nmH}{256bdD^2},\quad v=\frac{mD}{H},\quad
 Pv=\frac{nm^2}{256bdD},\quad Pv^2=\frac{nm^3}{256bdH}.
$$
Indeed the second mass and magnitude are $nD/(64b)$ and $n/D$. Each second magnitude is at most $3/4$, hence the denominators are positive. If the old third voter copies after agreement set $P=v=0$ at $A$.

Use $(b_i,s_i)$ for old and $(a_i,r_i)$ for new masses and magnitudes. Always $s_A\le s_S\le s_K$ and $r_A\le r_S\le r_K$. The second agreeing posterior is larger and the third dissenting magnitude decreases with the input, as follows directly from the conditional formulas. The structural checks give
$$
 r_A\ge s_A,\quad r_S\ge s_S,\quad r_A\le s_K,\quad
 a_A\ge b_A,\quad a_S\ge b_S,\quad
 a_K\le b_K\ \ (x\le h),
$$
$$
 s_K-r_K\le t(1-h)/20,\qquad r_S-s_K\le (1-h)/200. \tag{1}
$$

Following the first vote alone gives $u/4$. The posterior favors the opposite side exactly on $A,K$, so the gain from following the third posterior is $P_Av_A+P_Kv_K$. Write
$$
 B=(\min(x,h)-x)/4+\sum_{i=A,K}(a_i r_i-b_i s_i).
$$
It remains to add the new minus old suffix gains, with posterior opposite the majority at $A$ and aligned at $S,K$.

## 2. Removing the fifth ability

For sign $\sigma=\pm1$ and magnitude $k$, put $d_k=(z-k)_+$ and $\phi_k=d_k^2/(4z)$. The suffix gain is $\phi_k+J_\sigma(k)$. For $k<z$ put $n=k/z$, $T=tz^2$, $W=w/z$, $A=1-\sigma n$, $D=2-\sigma Tn(1+\sigma n)$ and $E=WD$. Then
$$
 J_\sigma(k)=z A(E-A)_+^2/(16E).
$$
For $k\ge z$ put $J_\sigma=0$. Define $C=(8+t)/64$, $L=(1+t)/24$ and $U(d)=Cd-d^2/(16z)$. Almost everywhere on $0<k<z$,
$$
 -J_-'(k)\le L,\qquad -1/24\le -J_+'(k)\le n/8+t/64=U'(d_k). \tag{2}
$$

On the active piece $q=A/E\le1$,
$$
 -16J_\sigma'(k)=\sigma[E(1-q)(1-3q)+AWT(1+2\sigma n)(1-q^2)].
$$
The first bracket term is at least $-E/3$, giving the lower bound for $-J_+'$. For the negative sign $E\le2+T/4$, and $1-q^2\le2(1-A/D)\le2(1-n)$. Since $2(2n-1)_+(1-n)\le1/4$, the upper bound is $(2+T/4)/48+T/32\le L$.

For the positive sign the bracket is convex in $q\in[A/D,1]$, being a positive multiple of $1/q$ plus an affine function. Only $W=1$ needs checking since $q=1$ gives zero. The scalar check on $0\le n,T\le1$ verifies
$$
 2D^2(8n+T)-8[D(D-A)(D-3A)+AT(1+2n)(D^2-A^2)]\ge0 .
$$
Use $T\le t$. This proves (2). Continuity gives the integrated bounds across all switches, in particular $0\le J_+(k)\le U(d_k)$.

## 3. Quadratic lower bounds in the fourth ability

Scale the value difference by $z$. In the following display $F(k)= (z-k)^2/4$, $R(k)=z(z-k)$ and $I(k)=C R(k)-F(k)/4$ are ordinary polynomials, including when $k>z$. A superscript $+$ on a term at knot $k$ retains it only for $z\ge k$ and otherwise sets it to zero. Define
$$
\begin{aligned}
 A &= a_A F(r_A)-b_A F(s_A)+b_A L[R(r_A)-R(s_A)],\\
 O_i &= -b_i [F(s_i)+I(s_i)]\qquad (i=S,K),\\
 S &= O_S+a_S F(r_S)+b_S I(r_S),\\
 K_m &= O_K+a_K F(r_K)+m I(r_K),\qquad m=\min(a_K,b_K).
\end{aligned}
$$
Truncate each term separately when writing $A^+,O_i^+,S^+,K_m^+$.

By (1), (2), the $A,S$ contributions are bounded below by $A^+,S^+$, respectively. Indeed use $a_i\ge b_i$ for $J$ and integrate from $s_i$ to $r_i$. The $K$ contribution is bounded as follows.

* Up to $r_S$, even $O_K^+$ is at least $-zb_K(1-h)/500$. Indeed $d_{s_K}\le(1-h)/200$ and $\phi_{s_K}+U(d_{s_K})\le(1/4+C)d_{s_K}\le 2d_{s_K}/5$.
* Up to $r_K$, the lower bound $O_K^+$ holds by dropping the new gain.
* For $z\ge r_K$, a lower bound is $K_m-zb_K t(1-h)/100$, using **ordinary** polynomials. If $s_K\le z$, subtract the upper approximation $U(d_k)$ from $J_+(k)$. The residual is nonpositive, increasing in $k$, and has slope at most $C+1/24<1/5$. Pair the mass $b_K$ on the two branches, using $(b_K-a_K)_+J_+(r_K)\le (b_K-m)U(d_{r_K})$ to cover any shortfall. The possible loss is at most $zb_K(s_K-r_K)_+/5$. If $s_K>z$ the old gain vanishes and $K_m-a_KF(r_K)\le zb_K C(s_K-r_K)$ by expansion. Both losses fit the budget by (1).

### Knot checks

For a quadratic $Q(z)=a z^2+bz+c$ use $[u,v]_Q=auv+b(u+v)/2+c$. Nonnegativity of $[u,u]_Q,[u,v]_Q,[v,v]_Q$ implies $Q\ge0$ between the endpoints by the quadratic Bernstein identity. Let
$$
 B_0=B-b_K(1-h)/500,\quad Q=B_0z+A,\quad
 M=(r_A+s_S)/2,\quad g=r_S-s_S-2(1-h)(r_S-r_A).
$$

1. On $[0,r_A]$ use $B_0 z+A^++O_S^+$. Only the old negative terms occur, giving a concave function vanishing at zero. Check $B_0\ge0$, $Q(r_A)\ge0$ and
$$
 Q(r_A)-b_S g(12g+(8+t)r_A)/64\ge0.
$$
When $s_S\le r_A$, $g\ge r_A-s_S$ by $h\ge1/2$, so the last test pays for $O_S(r_A)$.
2. If $r_A\le s_S$, use $Q$ between them. Check $Q(s_S)$, $[r_A,M]_Q$ and $[s_S,M]_Q$. These also imply $Q(M)\ge0$ by averaging the two mixed tests.
3. From $\max(r_A,s_S)$ to $r_S$ use $Q+O_S$. Check its value at $r_S$ and its mixed tests pairing $r_S$ with each possible left endpoint. The earlier tests supply the left value.
4. Put $P=Bz+A+S$. If $r_S\le s_K$, check $[r_S,s_K]_P,P(s_K)$, giving the bound up to $\min(s_K,r_K)$ since $P(r_S)\ge(Q+O_S)(r_S)$. If $s_K\le r_K$, use $P+O_K$ from $\max(r_S,s_K)$ to $r_K$. Check its mixed tests pairing $r_K$ with either possible left endpoint. At $r_S\ge s_K$ the first $K$ budget supplies the left value. At $s_K\ge r_S$ use $P(s_K)$.
5. From $r_K$ to $1$ use $P+K_m-zb_K t(1-h)/100$. Check all three coefficients, covering both choices of $m$ when $x>h$. Its value at $r_K$ gives the missing right value in step 4 when $s_K\le r_K$.

## 4. Polynomial domains and reproduction

The old agreement threshold $(1+x/2)/(2+tx(2-x)/4)$ lies between $(15+6x)/32$ and $3/4$. For the lower bound use $t=1$ and the scalar check $(1+x)(6x^3+3x^2-14x+8)\ge0$ on $[0,1]$. Hence the active and copying formulas can be checked on the following supersets. Subscripts 1 and 2 distinguish $x\le h$ and $x\ge h$. Each row takes $0\le X\le H$.

| Chart | $x$ | $h$ | Range of $H$ |
|---|---|---|---|
| lo1 | $X$ | $(15+6H)/32$ | $[0,15/26]$ |
| hi1 | $X$ | $H$ | $[15/26,1]$ |
| lo2 | $h+X$ | $(15+6H)/26$ | $[0,11/32]$ |
| hi2 | $1-X$ | $1-H$ | $[0,11/32]$ |
| herd1 | $X$ | $H$ | $[1/2,3/4]$ |
| herd2 | $1-X$ | $1-H$ | $[1/4,1/2]$ |

Only the sign of each numerator is needed after clearing the positive denominators. For the second cap in (1) first multiply by $(1+t)^3$. Put $X=Hr$. For each variable in $[a/c,b/c]$, replace the $i$th power by $(a+bY)^i(c+cY)^{d-i}$ using a common degree $d$ at least the degree in that variable. Nonnegative coefficients imply the sign throughout by continuity. The checker uses sparse integer polynomials and Python integers in NumPy object arrays. Its branch indices $0,1,2,3,4,5$ are old $A,K,S$ followed by new $A,K,S$.

## 5. The remaining 34210 case

**Small rotation theorem.** The same rotation inequality holds for $1>x\ge1/2\ge h\ge z\ge w>0$. Here the new order is $(h,x,1,z,w)$. This finishes 34210 in combination with the main theorem and the [small-rank theorem](../early/README.md).

Old agreement herds at the third vote. The posterior after old disagreement has magnitude
$$
 u=\frac{4-2x}{8-tx(2+x)}.
$$
If $h\le u$, the old value is $1/4+x^2/16$. The new value is at least this by the [ADO reserve](../early/README.md#common-estimates) applied to its first two abilities.

Suppose $u\le h\le1/2$. Use §1 with old $A$ absent. Write $A=r_A$, $K=s_K$, $S=s_S$. The first three small-rotation checks give $S\le A\le K$ and $B\ge0$. Also $K\le h$ by the update formula. For $k<z$ the positive-sign fifth-vote correction increases in $E\le2$ in §2. Thus
$$
 \phi_k+J_+(k)\le(z-k)_+\frac{(3-k/z)^2}{32}
 \le(z-k)_+\frac{(3-k/h)^2}{32},
$$
where the second inequality uses $z\le h$ on the active piece. Retain just the new fourth-vote gain at $A$. With $W_i=b_i(3-s_i/h)^2/32$, a lower bound on $z$ times the value difference is
$$
 Bz+\frac{a_A}4(z-A)_+^2 -W_S z(z-S)_+-W_K z(z-K)_+.
$$
This is concave on $[0,A]$ and vanishes at zero. Its two remaining quadratic pieces on $[A,K]$ and $[K,h]$ have five distinct Bernstein tests, sharing the value at $K$. The checker multiplies by $32h^2$ and uses
$$
 D=8-tx(2+x),\qquad
 h=\frac{2(4-2x)+DH}{2D(1+H)},\qquad 0\le H<\infty.
$$
This covers $[u,1/2]$ by closure. Clear the positive denominator and apply §4 to $x\in[1/2,1]$ and $t\in[0,1]$.
