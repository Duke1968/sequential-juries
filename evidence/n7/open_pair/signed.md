# The two signed continuations through the strongest voter

Use the [agreement lemma notation](agreement.md) with $p=a_6$, $t=p^2<1/C^2$, $7/4\le C\le2$, $c,d,e\le1$ and $d>e$. Numerical decimals are exact rationals. No restriction on the first three voters is needed in this section. After three votes with tally 2–1, let $u$ be the signed bias toward the leader. In the scale $4C[(\rho-1/2)/p-C/4]$, write
$$
 D_*(u)=W_+(u)M(k_+)+W_-(u)V(k_-)-C^2,
 \quad W_\pm=4CP(\pm u,C),\quad k_\pm=K(\pm u,C).
$$
Here $M$ denotes the 3–1 leader-favored continuation and $V$ the tied continuation at 2–2. A vote by $C$ in favor of the current leader always leaves it favored. In particular the agreement lemma's $F_1(u)=D_*(-u)$.

**Lemma.** On smooth pieces,
$$
 D_*''(u)>1.32\quad(0<u<.71),\qquad
 F_1''(u)>1\quad(0<u<1/2).
$$
The only possible derivative jumps on these intervals are nonnegative. Also $D'_{*,+}(0)\ge-.013$. The two curvature comparisons use a [rational certificate](support.py) in three scalar variables.

## 1. Branch identity

For $s=1,-1$, $u\ge0$, let $k=K(su,C)$. If $J(k)$ has tangent slope $\alpha$ and intercept $\gamma$, the second derivative in $u$ of $4CP(su,C)J(k)$ is
$$
 2\alpha-6tsu\gamma+k[1-t(C-2su)k]^2 J''(k). \tag{1}
$$
Indeed $4CP(su,C)k=(C+su)^2$ and $K_v(su,C)=[1-t(C-2su)k]/D(su,C)$. Convexity of $J$ ensures nonnegative derivative jumps after composition and weighting, even when $s=-1$. We will use $J=M$ at $k\ge5/8$ and $J=V$ at $k\ge.52$, both convex on these domains by [the agreement estimates](agreement.md#1-values-after-vote-four).

## 2. The tied continuation

Write $m(w)=w/2+M_-(w)$ for the value from a 3–2 tally favoring the leader with only $d,e$ left. If $0\le w<d$,
$$
 m'(w)\ge3w/(8d),\qquad m''(w)\ge1/(4d). \tag{2}
$$
The second bound follows by supporting $l+g(e,l)$ at $l=K(-w,d)$, whose slope is at least $1/2$ and intercept nonnegative. To check the first, put $x=w/d$, $\tau=td^2$, $L=(1-x)/(2-\tau x(1+x))$ and $y=e/d$. If $y\le L$, $m'=x/2$. Otherwise
$$
 m'=1/2-(1-x)(1+L/y)/4-[2+\tau(1-3x^2)](y-L^2/y)/16.
$$
This is concave in $y\in[L,1]$ since $[2+\tau(1-3x^2)]L\le4(1-x)$. At $y=1$, multiplying $m'-3x/8$ by 16 gives
$$
 2(1-x)(1-2L)+2L^2-\tau(1-3x^2)(1-L^2).
$$
Use $1-2L\ge2x/3$ and $L\ge(1-x)/2$. For $3x^2\le1$ the last expression is at least $(1+x)^2/6$, and otherwise it is nonnegative. For $w\ge d$, $m(w)=w/2$.

The tied value is $V=T_c m$, where $T_c$ denotes posterior averaging with the even extension. If $k\ge c,d$, (1) is exactly one. In every other case we claim
$$
 V'(k)\ge y_0(k,t):=k[8+k-3t(1-k^2)]/32+27tk^3/512,\qquad V''(k)\ge.22 . \tag{3}
$$
For $k\ge c$ these follow directly from (2). Suppose $k<c$. Put $H=K(k,c)$, $L=K(-k,c)$, $P=P(k,c)$, $Q=1-P$, $A=P H'$, $B=Q|L'|$. Then $H+L\ge c$, $H-L\le k$, $B\le(1-k/c)/4$, and $A-B=k/c-P'(H-L)\ge(2-t)k/(4c)$ by substitution. Write $H_{c^2}$ for the single-vote second-moment function in normalized squared units.

Since $m'(w)\ge3w/8$ for $0\le w\le1$, one has $m(H)-m(L)\ge3(H^2-L^2)/16$. If $H<d$, (2) gives $m'(H)-m'(L)\ge(H-L)/4$. Hence
$$
 \begin{aligned}
 V'&=P'[m(H)-m(L)]+(A-B)m'(H)+B[m'(H)-m'(L)]\\
 &\ge3P'(H^2-L^2)/16+(A-B)3H/8+B(H-L)/4\\
 &= (3/8)kH'_{c^2}(k^2)-B(H-L)/8 .
 \end{aligned}
$$
The same estimate holds if $H\ge d$, since $m'(H)=1/2$ and $(A-B)/8\ge B(H-L)/4$ by $k\ge.52$. For the [one-step moment](../moment/README.md#1-one-observation), the displayed second derivative there is at least $9/32$ in physical units, hence $H''_{c^2}\ge9t/32$. Bound the derivative from below by the secant from zero plus $9tk^2/64$. The secant is at least $3/4-t(c^2-k^2)/4$ by $H_{c^2}(v)\ge v+(c^2-v)(1-tv)/4$. Together with $B(H-L)\le k(1-k)/4$ this gives the first bound of (3).

For the second bound of (3), supporting $m$ at $H,L$ gives a contribution at least $[m'(H)+m'(L)]/(2c)$ since the tangent intercept at $L$ is larger. This is at least $1/4$ if $H\ge d$. Otherwise it is at least $3/16$ by (2), and we add at least
$$
 [P(5/12)^2+Q(1/3)^2]/4
$$
using $H'\ge5/12$, $|L'|\ge1/3$, $P\ge3/4$ and (2). This proves (3).

In (1) for $s=-1$, use $\gamma\ge k(1/2-\alpha)$ and $2-6tuk>0$. For $s=1$ use $\gamma\le23/64$. Thus a lower bound for (1) in the tied branch is the minimum of 1 and
$$
 2y_0+.22 k[1-t(C-2su)k]^2+
 \begin{cases}
 6tuk(1/2-y_0),&s=-1,\\
 -6tu(23/64),&s=1.
 \end{cases} \tag{4}
$$
When $k\ge1$ just use one.

## 3. The 3–1 leader continuation

If $k\ge c$, (1) is exactly one. Otherwise $M(k)=k/2+P(-k,c)B(L)$ with $L=K(-k,c)$ and $B(l)=l+M_+(l)$. Denote the slope and intercept for $B$ at $L$ by $a,b$. By the [support estimates](agreement.md#1-values-after-vote-four), $0\le b\le9/32$ and $a\le1$. In fact $a\ge.45$. By convexity it suffices to evaluate $B'(0)$, which is $1/2$ for $e\le d/2$ and at least $1/4+3d/(32e)+e/(8d)>.45$ otherwise.

The slope, intercept and second derivative satisfy
$$
 \begin{aligned}
 \alpha&=1/2-(1-k/c)a/2-[2+t(c^2-3k^2)]b/(4c),\\
 \gamma&=k(1/2-\alpha)+P(-k,c)B(L),\qquad M''\ge (a+3tkb)/(2c).
 \end{aligned}
$$
Write $g=1+3tsuk>0$ and $J=k[1-t(C-2su)k]^2/2$. Substitute into (1) and use
$$
 P(-k,c)\le(1-k)/2,\qquad B(L)\le9/32+3(1-k)/4 .
$$
Apart from the constant 1 and the term from $P(-k,c)B(L)$, the lower bound becomes
$$
 -ga-gtcb/2+
 [g(ka-b+3tk^2 b/2)+J(a+3tkb)]/c .
$$
This decreases as $c$ increases because $ka\ge(5/8)(.45)=9/32\ge b$. Set $c=1$ in this expression, holding $a,b$ fixed. With
$$
 A=J-g(1-k),\qquad B_0=3tkJ-g[2+t(1-3k^2)]/2
$$
we get the lower bound
$$
 1+\min(A,3A/8)+\min(0,9B_0/32)-
 \mathbf1_{s=1}\,3tu(1-k)[9/32+3(1-k)/4]. \tag{5}
$$
This uses the weaker $a\ge3/8$. Take the minimum with 1 to include the copying branch.

## 4. Slope at zero

Put $w=C/2\ge7/8$ and $B_0(k)=V(k)-M(k)$. In $D_*$, the part using $M$ on both branches is even with a nonnegative right derivative at zero, since $M$ has only upward slope jumps here. We bound the remaining derivative of $W_-B_0(k_-)$.

For $h\ge7/8$, the function $M_-(h)$ satisfies
$$
 -M_-'(h)\ge M_-(h)/(1-h)\qquad(h<1).
$$
Indeed for $h<d$ the logarithmic rate of decrease of $P(-h,d)$ is at least $1/(d-h)$. The increase of the gain it weights costs at most $P(-h,d)(7/8)/2\le7(d-h)/(32d)$ in the derivative. This is covered by the spare $(d-h)/(4d)$ from differentiating $g(d,h)$ after reserving $g(d,h)/(d-h)$. At $h\ge d$ the function is zero.

If $k>c$, $B_0(k)=M_-(k)$. Below $c$ write
$$
 B_0(k)=P(k,c)M_-(H)+Q J_0(L),\qquad J_0=M_--M_+ .
$$
At $w$ use left derivatives. The first term where positive has logarithmic derivative at most $4/7-(1/2)/(1-w)\le-24/7$ using $P'/P\le1/(2w)$ and $K_v(w,c)\ge1/2$. The same upper bound holds on copying where positive. Therefore its contribution to the derivative of $W_-B_0(k_-)$ is nonnegative since
$$
 |W_-'(0)|\le3,\qquad W_-(0)|k_-'(0)|=C(1-tC^2/2)\ge7/8 .
$$

For the second term, $0\le J_0(l)\le l/2$ by [the derivative comparison](agreement.md#2-a-derivative-difference-near-c2). Also $J_0'(l)\ge-1/8$. Indeed $P(l,d)g(e,K(l,d))$ decreases wherever positive since its logarithmic derivative is at most $7/(6d)-2(5/12)/[(2/3)(d-l)]<0$. In $P(-l,d)g(e,K(-l,d))$ only the probability derivative can decrease it. Its cost for $x=l/d\le1$ is at most
$$
 [2+td^2(1-3x^2)](1+x)^2/64\le1/8
$$
by considering $x\le1/\sqrt3$ and $x\ge1/\sqrt3$. At $k=w$, $QJ_0(L)\le(1-w)^2/8$ by $QL=(c-w)^2/(4c)$, and $(QJ_0(L))'\le Q|L'|/8\le(1-w)/32$. The contribution to the derivative is thus bounded below by $-3(1-w)^2/8-2(1-w)/32\ge-.013$. This proves the slope assertion, including $w=c$.

## 5. Rational certificate

[The verifier](support.py) checks that the sum of (4) and (5), each capped by one to include copying and using (4) with sign $s$ and (5) with sign $-s$, exceeds

* $1.32$ for $s=-1$ on $0\le u\le.71$ in 169 boxes, depth 18,
* $1$ for $s=1$ on $0\le u\le1/2$ in 23 boxes, depth 7.

Both checks take $0\le t\le16/49$, $7/4\le C\le2$, enforcing $tC^2\le1$. Use $K(-u,C)$ decreasing in $u$ and increasing in $C,t$, and $K(u,C)$ increasing in $u,C$ and decreasing in $t$. Move $u$ to its endpoint at the actual $C,t$ first. Evaluate the bounds at the unfavorable endpoints of each individual factor, replacing $1-t(C-2su)k$ by its nonnegative part before squaring. In (4) the expression for $s=-1$ increases in $y_0$ and $y_0<1/2$. In (5), $1-3k^2<0$. All arithmetic is rational. Bisect closed boxes at the midpoint of their widest weighted coordinate using weights $(3,7,2)$ for $(u,t,C)$. An unresolved box at the limits of the search fails the verification.
