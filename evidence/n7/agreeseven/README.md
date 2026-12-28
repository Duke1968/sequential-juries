# Agreement continuation for seven active positions

Use normalized abilities $z,C,c,d,e$ in positions three through seven, with $0<z,c,d,e\le1$, $e<d$, $C\ge2$, and $t=p^2<1/C^2$. Start from two agreeing ballots with aligned normalized public bias $0\le v\le3/4$. Let $A(v)=4C[(\rho_v-1/2)/p-C/4]$, stopping at four votes for either side. Use the [posterior formulas](../sixlead/all.md) $P,K,D$ and $g(b,u)=(b-u)_+^2/(4b)$. Define
$$
 r(v)=\begin{cases}K(v,z),&v<z,\\v,&v\ge z,\end{cases}
 \qquad k(u)=K(-u,C).
$$

**Theorem.** If $c\ge d$ then $A(v)-11v^2/32$ is convex throughout. If $c<d$ it is convex separately on each of the closed intervals $k(r(v))\le c$ and $k(r(v))\ge c$. There is at most one separating point $w$, since $r$ increases and $k$ decreases strictly.

**First-pair application.** Take the descending opening pair $Y,XY$ with $1/2<X<1$. In the [opening notation](../sixlead/all.md), its split magnitude $f$ satisfies
$$
 f=\frac{2Y(2X-1)}{8-tY^2(2X+1)}\le \frac{8Y}{29}<\frac{7Y}{24}\le
 a=\frac{2Y(X^2+X+1)}{(1+X)[8-tY^2(1+X^2)]}.
$$
For $c<d$ either $c>k(r(f))$, making $A$ convex on the required $[a,U]$, or the descending rearrangement of $c,d,e$ weakly improves this rival. Indeed a tie after four votes requires the first pair to split or the first pair to agree and both subsequent votes to oppose them. In the latter case $C$ confirms the third ballot and the magnitude is at least one. In the former case the magnitude just before $C$ is at most $r(f)$ and after $C$ is at least $k(r(f))$ on dissent, at least one on confirmation. Thus $c$ copies on every tie and the [suffix theorem](../suffix/README.md) applies, including at equality. For $X\le1/2$ there is no split and the same suffix reduction always applies. This is a weak dominance step only. Ties must be recovered where relevant.

**Limitation.** A global convexity claim without this reduction would be false. The [exact check](check.py) uses $t=1/100$, $C=2$, $z=1/2$, $c=150/223$, $d=1$, $e=9/10$, $v=2/3$, $h=1/1000$. At this point $k(v)=c$ and
$$
 A(v-h)+A(v+h)-2A(v)<-1/10000 .
$$
The strict negative slope jump here precludes any finite quadratic correction alone.

## 1. Tail continuations at a 3–1 tally

For an active vote of ability $b$ at signed prior $s$ use the [support calculation](../sixstrong/README.md). Replacing a convex continuation by a supporting line $\alpha K+\gamma$ gives a lower support for its weighted term. The second derivative in $s$ and tangent intercept of $P(s,b)[\alpha K(s,b)+\gamma]$ are respectively
$$
 \frac{\alpha-3ts\gamma}{2b},\qquad
 \frac{\alpha(b^2-s^2)}{4b}+\gamma\left(\frac12+\frac{ts^3}{2b}\right).
$$
The derivative of $PK$ is $(1+s/b)/2$. All functions are continuous piecewise rational with nonnegative derivative jumps wherever a differentiable lower support exists.

Define
$$
 B(l)=P(l,d)[K(l,d)+g(e,K(l,d))]\quad(0\le l<d),\qquad B(l)=l\quad(l\ge d).
$$
The inner function $h+g(e,h)$ is convex, with slope $\alpha\ge1/2$ and intercept $\gamma=(e^2-h^2)_+/(4e)\in[0,1/4]$. Hence $B$ is convex up to $d$ and joins the identity with slope one since $e<d$. Its slopes are between $1/4$ and one, and its tangent intercepts between zero and $B(0)\le9d/32$ by the support formulas. For $l<d$,
$$
 K(l,d)-l=(d-l)(1-tl^2)/D(l,d)\ge(d-l)/3,
 \qquad B'(l)\ge\frac{1+l/d}{2}\frac{2+l/d}{3}.
$$
Indeed the inner slope is at least $(1+K(l,d)/d)/2$ and $P_v(l,d)>0$. Thus $B'(l)\ge(25/32)(41/48)>2/3$ for $l\ge9/16$, also when copying.

At the 3–1 tally, let $k$ be the magnitude after dissent by $C$. For $k<c$ define
$$
 B_c(k)=P(k,c)B(K(k,c)),\qquad M(k)=k/2+P(-k,c)B(K(-k,c)).
$$
For $k\ge c$ put $B_c(k)=B(k)$ and $M(k)=k/2$. If the trailer is favored, $B_c$ is the gain over locking in the leader. Indeed only confirmations by both $c,d$ reach a tie and permit $e$ to vote. If the leader is favored, $M$ is the correctness above chance in normalized units. Dissent by $c$ is then required to reach $d$, who must confirm the new favorite to permit $e$.

On $k<c$ the support formulas show $B_c$ is convex with nonnegative tangent intercepts since $1/4-3(9/32)/4>0$. For $k\ge9/16$ its slope on that piece is at least $(25/32)(2/3)>1/2$. For $k>c$ its slope is at least $2/3$ on the same range. At $k=c$ the right minus left slope equals
$$
 -\frac{1-tc^2}{2c}\,I,\qquad I=B(c)-cB'(c)\ge0 .
$$
This vanishes for $c\ge d$. For $c<d$, put $h=K(c,d)$. The inner tangent has slope at most one and intercept at most $(d-h)/2\le(d-c)(1+t)/4$. The tangent formula gives
$$
 I\le(d-c)\left[1/2+(1+t)^2/8\right]. \tag{1}
$$

The function $M$ is convex on the active piece and joins $k/2$ from above. Its tangent intercepts are nonnegative by the same formulas. For $k\ge3/4$ the slope is at least $15/64$. Indeed when active $P_v(-k,c)\le1/(2c)$, so
$$
 M'\ge1/2-(1-k/c)/2-(9/32)/(2c)\ge15/64 .
$$

## 2. Through the strongest voter

After confirmation by $z$ the election is unanimous. After dissent by $z$ the posterior favors the trailer at 2–1. At incoming magnitude $u$ in the respective cases the scaled continuations are
$$
 F_0(u)=4C[u/2+P(-u,C)B_c(k(u))]-C^2,
 \quad
 F_1(u)=(C+u)^2/2+4C P(-u,C)M(k(u))-C^2 .
$$
Confirmation by $C$ leaves no further gain. Dissent by $C$ creates the 3–1 tally in §1, favoring respectively the trailer and leader.

For $F_0$, $u\le7/8$ and $k\ge9/16$. Thus $F_0''\ge1$ on smooth pieces by support at $-u$, improving to $4/3$ for $k>c$. The only possible negative jump is at $u_*$ where $k=c<d$. Write $D_*=2-tu_*(C+u_*)$ and $n=t(C+2u_*)c$. Since $k'=-(1-t(C+2u)k)/D(-u,C)<0$ by $C^2+2Cu-u^2<2C^2$, the jump magnitude is exactly
$$
 J_*=D_*(1-n)(1-tc^2)I/2\le (5/8)(d-c)\le (5/16)u_* .
$$
Here $n\ge t$, and $(1-t)[1/2+(1+t)^2/8]\le5/8$ by expansion. Also $c=(C-u_*)/D_*\ge1-u_*/2$.

Both $F_i(0)=0$ and $F_i(u)\ge u^2$ by the nonnegative gain identity. Consequently $F_0'\ge u$ even after the jump, since the accumulated slope is at least $4u_*/3$ immediately before it. Its tangent intercept is nonpositive throughout. Indeed on smooth pieces it decreases at rate at least $u$, and the possible upward jump is at most $5u_*^2/16$. For $F_1$ only $u\le1/2$ is needed. Here $k\ge3/4$, so the same support calculation gives $F_1''\ge1+2(15/64)=47/32$ with nonnegative jumps. In particular $F_1'\ge47u/32$.

## 3. Including voter three

On $v<z$ take $r=K(v,z),s=K(-v,z),p_0=P(v,z),q_0=1-p_0$. Then $A=p_0 F_0(r)+q_0 F_1(s)$. With tangent slopes and intercepts $\alpha,\gamma$ for $F_0$ at $r$ and $\beta,\delta$ for $F_1$ at $s$, direct differentiation gives
$$
 A''\ge\frac{\alpha+\beta+3tv(\delta-\gamma)}{2z}
 +p_0(r')^2+\frac{47}{32}q_0(s')^2 .
$$
We have $\gamma\le0,\delta\ge-s\beta$, $vs\le 2v(z-v)/3\le1/6$, and $r+s\ge z$ by addition. The first term is therefore at least $1/2$ using $(7/8)(47/32)>1$. Also $r'\ge7/16$ from $K_v(v,z)=1/2+[t(3v^2-z^2)-t^2v^2(z-v)^2/2]/D(v,z)^2$ and $|s'|\ge3/8$ from the original quotient. The remaining terms sum to at least $49/256$, giving $A''>11/16$. A downward jump can only propagate from $F_0$ and then has magnitude at most $p_0 r'J_*$.

On $v>z$ the continuation is $F_0(v)$. At $v=z$ the right minus left slope is
$$
 F'_{0,+}(z)-F'_{0,-}(z)+\frac{1-tz^2}{2z}[F_1(0)-F_0(z)+zF'_{0,-}(z)] .
$$
The bracket is nonnegative. This proves the claimed convexity on the stated intervals.

**Optional correction across the threshold.** At $w$ a bound on the magnitude of a negative jump is
$$
 J=\frac58(d-c)\begin{cases}P(w,z)K_v(w,z),&w<z,\\1,&w\ge z.\end{cases}
$$
Thus $A(v)+J(v-w)_+-11v^2/32$ is convex throughout. For $P U+\delta a=QV$, $P+\delta=Q$ and $a<V<U$, Jensen gives
$$
 \frac{P A(U)+\delta A(a)-Q A(V)}\delta
 \ge \frac{11}{32}(V-a)(U-a)
 -J\min\left((w-a)_+,\frac P\delta(U-w)_+\right).
$$
Omit the final term if the threshold is absent. This follows by evaluating the two possible affine pieces of the positive part and using $P(U-V)=\delta(V-a)$.
