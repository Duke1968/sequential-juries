# The six strongest whenever the sixth ability is at most twice the seventh

**Theorem.** In a canonical optimum $x,y,z,b,c,d,a$ with six informative positions,
$$
 d\le2a\quad\Longrightarrow\quad a=\min\{x,y,z,b,c,d,a\}.
$$
More strongly, any such order omitting a stronger voter has a positive-mass 2–2 tie with a descendant on which $d$ is informative. Consequently $d>2a$. Since $b,c,d$ already exceed $a$, the omitted voter has rank at most four counting from the weakest.

## A direct exchange when a split is resolved by the third voter

We first prove an independent sufficient condition. Use the notation of the [stopped insertion proof](README.md) with $u=K(-x/2,y)$, the magnitude when the first two split. Suppose $y>x/2$, $z>u$, and
$$
 K(-u,z)\ge b>c>d>a.
$$
If $a$ copies at every live final history then interchanging it with **either** weaker member of $x,y$ strictly improves the order. The inequality implies $z>2b$.

Write $N(s)=C(-s)$ for the continuation through $b,c,d$ on a 2–1 tally with trailer bias $s\ge0$. This function is convex. On $[0,b)$ this follows from Section 3 of the stopped insertion proof, since $b>c>d$. On $[b,1]$ it equals $s/2$, joining from above since $N(s)\ge s/2$ everywhere. Its slopes are therefore at most $1/2$. They are also greater than $-1/2$. In fact
$$
 N'_+(0)=\frac{2+b^2}{4b}[V(b/2)-M(b/2)]
 +\frac{2-b^2}{8}[V'_+(b/2)-M'_-(b/2)]\ge-1/8
$$
since $V\ge M$, $V$ is nondecreasing and the convex function $M$ has slopes at most $1/2$ by its terminal branch. Thus $f(s)=s/2+N(s)$ has nonnegative tangent slopes and intercepts. For the latter use $f(s)\ge s$ and slopes at most one.

Let $Y(v)$ be the value through $z,b,c,d$ after two votes agree with bias $v\ge0$. Since $z/2>b$, confirmation by $z$ forces $b$ to copy, ending the decision. Hence
$$
 Y(v)=v/2+p(-v,z)f(K(-v,z)).
$$
The support formula of Section 1 proves convexity on $[0,z]$, joining $v/2$ from above thereafter. Put $Z=T_z f_0$. For $0\le v\le u$ either outcome of $z$ leaves magnitude at least $b$ and all remaining voters copy. Hence $Y(v)=Z(v)$ there. This also proves $Y$ strictly increasing on $[0,1]$, by convexity and strict increase on $[0,u]$. The continuation on a 1–1 tie with magnitude $v$ is always at least $Z(v)$ and equals it on $[0,u]$.

If $y<a$, orient bias toward the first vote. Bound the continuation after the second vote from below by $Y(v)$ at positive bias $v$ and $Z(-v)$ at negative bias. This bound is exact for the original order and convex across zero, since it agrees near zero with $Z$. Increasing $y$ to $a$ expands the posterior support strictly about its unchanged mean. The expected bound increases strictly by the chord comparison since $Z$ is strictly convex near zero.

If $x<a$, increase the magnitude $v$ after the first vote from $x/2$ to $a/2$. For $v<y$ the value through six equals
$$
 p(v,y)Y(r)+p(-v,y) Z(s),\qquad r=K(v,y),\quad s=K(-v,y).
$$
Indeed $s$ decreases from $u$, so the tie continuation remains exact. This expression increases strictly. The derivative of the probability weights contributes $p_v(v,y)[Y(r)-Z(s)]>0$ since $r>s$ and $Y(s)=Z(s)$. The remaining contribution is nonnegative since
$$
 Y'(r)\ge Z'(s)\ge0,\qquad p(v,y)K_v(v,y)\ge p(-v,y)K_v(-v,y).
$$
The first bound follows by convexity and $Y(s)=Z(s)$ throughout the split range. For the second, both factors on the right side of the identity
$$
 p(w,y)K_w(w,y)=\frac{K(w,y)}{4y}(2-y^2+2yw+w^2)
$$
are larger at $w=v$ than at $w=-v$.
For $v\ge y$ the continuation is $Y(v)$, joining continuously. This proves the direct exchange.

## Proof of the theorem

Suppose $d$ copies on every descendant of a 2–2 tie. This is automatic for $d\le2a$, since dissent by $d$ would leave a 3–3 magnitude below $d/2\le a$. The [fourth-position theorem](../ranks/README.md) gives $b,c,d>a$. The [suffix exchange](README.md) gives $c>d$ using only the assumed copying on descendants of ties, and the third-position theorem then gives $z>a$. When $d\le c/2$, use the [earlier six-strongest proof](../ranks/README.md). Its only use of $d\le2a$ is to deduce the very same copying condition. When $b\ge2c$ use the [middle-triple criterion](trio.md).

Suppose therefore that $c/2<d$ and $b<2c$. If the magnitude on any such tie were below $c$, a fifth dissent would give magnitude below $c/2<d$, impossible. Thus every 2–2 magnitude is at least $c$.

The initial split has positive mass and $u<z$ by informativeness of the second and third voters. After the split, let $z$ dissent. If $K(-u,z)<b$, the fourth voter can dissent again, giving a 2–2 magnitude below $b/2<c$, impossible. Thus $K(-u,z)\ge b$, and in particular $z>2b$.

All third-vote confirmations now leave magnitude above $b$, and dissent on the initial split leaves magnitude at least $b$. For $b$ to be informative there must therefore be an initial agreement followed by dissent, with resulting trailer bias below $b$. A fourth confirmation of that dissent gives a 2–2 magnitude strictly below $b$, which must also be at least $c$. Thus $b>c$. The direct exchange excludes any weaker first or second voter, completing the proof.

[Exact comparisons](split.py) cover both exchanges separately.
