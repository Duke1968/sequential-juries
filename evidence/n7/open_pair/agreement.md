# Agreement convexity with an active suffix after confirmation

**Lemma.** Work in units $p=a_6$, with $t=p^2$ and $7/4\le C=a_7/p\le2$. The order is $Y,XY,z,C,c,d,e$ with $1/2<X<1$, $d>e$, and $\max(Y,z)>5/8$. Denote the agreement continuation after the first two votes at magnitude $v$ by $A(v)$ in units $4C[(\rho-1/2)/p-C/4]$. Use $a,U,f$ as in [the pair comparison](README.md#1-the-comparison-to-prove). Put
$$
 r_v=K(v,z)\ \ (v<z),\qquad r_v=v\ \ (v\ge z),\qquad k(u)=K(-u,C).
$$
If $c\ge d$ or $c>k(r_f)$, then $A(v)-.03v^2$ is convex on $[a,U]$.

The assumptions suffice for the first-pair test on an optimum. The [position theorem](../positions/README.md) gives $X>1/2$ by deferral, and the [small-opening check](../small_open/verify.py) gives the maximum condition. If $c<d$ and $c\le k(r_f)$, sort the suffix first. On a 2–2 history after the strongest, the magnitude is at least $k(r_f)$ on dissent since the first two then split, and at least $C/2\ge k(r_f)$ on confirmation. Hence $c$ copies on every tie, so [sorting is harmless](../suffix/README.md). [active.md](active.md) completes the split and mixed comparisons.

## 1. Values after vote four

Use $D,P,K,g$ from [the pair comparison](README.md) with $t\le16/49<1/3$. Write $M_\pm(w)=0$ at $w\ge d$ and otherwise
$$
 M_\pm(w)=g(d,w)+P(\pm w,d)g(e,K(\pm w,d)).
$$
They count the final-pair gains when confirmation or dissent, respectively, permits the seventh vote. We have $M_-\ge M_+$ by the [last-pair ratio](../firstseven/README.md#1-two-continuation-values). Its final inequality still holds since $(1-s)(1+ts)^2\le(1+s)(1-ts)^2$ on $[0,1]$ for $t\le1/2$.

At a 3–1 tally with bias magnitude $w$ favoring the leader, write $M(w)$ for correctness above chance in normalized units. When the trailer is favored, write $B_c(w)$ for correctness above choosing the leader, so the value above chance is $B_c(w)-w/2$. At a tie write $V(w)$ for the value above chance. With $H=K(w,c),L=K(-w,c)$ for $w<c$ they are
$$
 \begin{aligned}
 M(w)&=w/2+g(c,w)+P(-w,c)M_+(L),\\
 B_c(w)&=w+g(c,w)+P(w,c)M_+(H),\\
 V(w)&=w/2+g(c,w)+P(w,c)M_-(H)+P(-w,c)M_-(L).
 \end{aligned}
$$
At $w\ge c$ omit the terms with $L$ and use $P(w,c)=1,H=w$. Thus $V\ge M$ and $V\ge B_c-w/2$.

We record the support and derivative estimates needed below.

* $V$ is even convex and increasing in magnitude by the [stopped two-vote calculation](../sixstrong/README.md#3-the-two-continuations-after-the-third-vote) followed by posterior averaging at $c$. Indeed $pd\le4/7$, so $pe<pd<\theta(pd)$ there. Also $V(0)\le23/64$ by observing all three remaining votes with abilities raised to one. The expected squared magnitude before the third is then at most $7/16$. Thus all tangent intercepts of $V$ at nonnegative inputs are at most $23/64$, and $V'(w)\ge1/2-23/(64w)$ by convexity and $V(w)\ge w/2$.
* Use $B(l)=l+M_+(l)$ as in [the agreement support calculation](../agreeseven/README.md#1-tail-continuations-at-a-31-tally). It is convex with slope at most one, intercepts in $[0,9/32]$, and slope at least $(1+l)^2/4$ for $0\le l\le1$. Indeed the supporting slope of $h+g(e,h)$ at $h=K(l,d)$ is at least $(1+h)/2\ge(1+l)/2$, and $(PK)'=(1+l/d)/2$. The second-derivative support inequality still gives convexity since $1/2-3t/4>0$. The function joins the identity with slope one at $d$.
* On $7/16\le w\le1$ the function $B_c$ is convex separately on both sides of $c$ with nonnegative tangent intercepts. Its slope is at least $(1+w)^3/8$ and, on $w>c$, at least $(1+w)^2/4$. Indeed on $w<c$ it equals $P(w,c)B(H)$, where $(1+H)^2/4>3t(9/32)$, so the same support calculation applies. On $w>c$ it equals $B(w)$. For $w\ge1$ it is the identity.
* $M$ is convex on $[5/8,\infty)$ with nonnegative tangent intercepts and slope at least $11/64$. On $w<c$ use $M(w)=w/2+P(-w,c)B(L)$. Intercepts are nonnegative by the support formula and $M$ joins $w/2$ from above. Using $B(L)\le L+9/32$, $B'(L)\le1$ and $P_v(-w,c)\le1/(2c)$ gives $M'\ge(w/2-9/64)/c\ge11/64$.

## 2. A derivative difference near $C/2$

For $7/8\le w\le1$,
$$
 V'_+(w)-M'_-(w)\ge-1/8-(1-w)/2. \tag{1}
$$
For $w\ge c$ this follows from $M'_-(w)\le1/2$ and $M_-'(w)\ge-1/8-(1-w)/2$. Indeed at an active $d$ the negative contributions are bounded by $(1-w/d)/2$ and $P_v(-w,d)d/4\le1/8$.

For $w<c$ put $J(l)=M_-(l)-M_+(l)$. Then $J(0)=0$, $J'\le1/2$ and $J(l)\le l/2$. To bound the derivative, the derivatives of the two probabilities in the difference are nonpositive after applying their signs. The other terms use $|g_v|\le1/2$, $0\le K_v\le1$ and the probabilities sum to one. In fact $K_v\le7/8$ for weak abilities by
$$
 K_v(v,b)=1/2+[t(3v^2-b^2)-t^2v^2(b-v)^2/2]/D(v,b)^2
$$
and $D\ge4/3$. For positive inputs $K_v\le(1+t)/2\le2/3$.

Differentiate $V-M=P(w,c)M_-(H)+P(-w,c)J(L)$. The first term has slope at least $-(2/3)[1/8+(1-w)/2]$. Since $L\le3(c-w)/4$ and $P(-w,c)\le(1-w/c)/2$, the second term has slope at least
$$
 -(3/16+7/32)(1-w/c)\ge-(13/32)(1-w).
$$
Together these imply (1) since $1-w\le1/8$.

## 3. Through the strongest voter

Let $W_\pm(u)=4CP(\pm u,C)$. The two continuations after third-voter confirmation and dissent are respectively
$$
 F_0(u)=2Cu+W_-(u)B_c(k(u))-C^2,\qquad
 F_1(u)=W_-(u)M(k(u))+W_+(u)V(K(u,C))-C^2 .
$$
In the first formula only a vote against the unanimous leader keeps the election live. In the second formula, confirmation by $C$ creates a tie, which can now be informative. Both functions are at least $u^2$ and $F_1(0)\ge F_0(0)$ by §1.

For $u\le1/2$, $k\ge5/8$ and $K(u,C)\ge7/8$. The supporting-line second derivative estimate at signed inputs $-u,u$ gives
$$
 F_1''\ge 2[11/64+1/2-23/56-3tu(23/64)]>0.
$$
The intercept term for $M$ has positive sign, and all slope jumps are nonnegative. From (1) at $w=C/2$,
$$
 F_1'(u)\ge F'_{1,+}(0)\ge -C(1-tC^2/2)[1/8+(1-C/2)/2]\ge-(21/64)(1-1.5t).
 \tag{2}
$$
This uses $V\ge M$ and $C(5/8-C/4)\le21/64$.

For $u\le7/8$, $k\ge7/16$. Thus on smooth pieces
$$
 F_0''\ge 2 B_c'(k)\ge (1+7/16)^3/4>.74 .
$$
If $k>1$ use $B_c'=1$. The only negative jump can be at $k(w)=c<d$. Its magnitude is at most
$$
 (5/8)(d-c)\le(5/8)(1/8+w/2).
$$
Indeed the [jump formula](../agreeseven/README.md#2-through-the-strongest-voter) gives $D(-w,C)(1-n)(1-tc^2)I/2$ with $n=t(C+2w)c$, $I=B(c)-cB'(c)\le(d-c)[1/2+(1+t)^2/8]$. Here $n\ge t$ since $2w\le C$ and $c\ge(C-w)/2$, and $(1-t)[1/2+(1+t)^2/8]\le5/8$.

We need two further estimates for $F_0$. Set $u_0=35/192$.

**Intercept.** For $u\ge u_0$,
$$
 F_0(u)-uF_0'(u)\le F_0(0).
 \tag{3}
$$
Away from the possible jump the intercept decreases at rate at least $.74u$. Up to the jump at $w$, the stronger bound $F_0''\ge(1+c)^2/2$ gives accumulated decrease at least $w^2(15/8-w/2)^2/4$. For $u_0\le w\le7/8$ this exceeds the possible rise $w(5/8)(1/8+w/2)$. Indeed after dividing by $w^2$ the difference is concave, positive at both endpoints. If $w<u_0$, the decrease before the jump is at least $.79w^2$. After the jump and up to $u_0$, use $k\ge(7/4-u_0)/2$ to give another decrease at least $.60(u_0^2-w^2)$. Their sum exceeds the same possible rise by checking the endpoints of this concave quadratic difference. This proves (3).

**Slope.** Put $S(k)=B_c(k)-k$. For $7/16\le k\le1$,
$$
 S(k)\le(.33+.35t)(1-k)^2,\qquad S'(k)\le0 .
$$
To see the upper bound, raise the first ability to the largest allowed value when bounding each successive gap. More explicitly, the gap to one after an informative confirmation of ability $b$ shrinks by at least $(1-t)(b-k)/2$, since $K(k,b)-k=(b-k)(1-tk^2)/D(k,b)$. Each ballot's gain is $(b-k)^2/(4b)$. For $k\le b\le1$ this is at most $(b-k)(1-k)/4$. Write $s=(b-k)/(1-k)$. If $L(1-k)^2/4$ bounds the remaining value before the update, the new bound including this ballot uses the coefficient $s+L[1-(1-t)s/2]^2$, convex in $s$. Its maximum is at an endpoint, and the larger endpoint is $1+L(1+t)^2/4$ for $L=0,1,1+(1+t)^2/4$. Iterating gives $(1+l+l^2)/4\le.33+.35t$ with $l=(1+t)^2/4$. Copies skip a step.

For monotonicity, on a confirmation with $w\ge7/16$ the derivative formula gives $K_v\ge.46$ and $P_v/P\le1/(2w)\le8/7$. For $M_+(w)>0$ the first of its two summands has logarithmic derivative $-2/(d-w)\le-32/9$. The second, when positive, has logarithmic derivative at most
$$
 8/7-2(.46)/[(2/3)(1-w)]<-1.3 .
$$
It is at most $4/9$ times the first since $e\le d$ and $d-K(w,d)\le(2/3)(d-w)$. Thus $M_+'/M_+<-2.6$. This also makes the weighted term $P(k,c)M_+(H)$ nonincreasing. This proves both bounds for $S$.

Since $F_0=u^2+W_- S(k)$ and $W_-'\ge-2-4t$, we have
$$
 F_0(0)<.028,\qquad
 F_0'(u)\ge 2u-(.66+2.5t)(1/8+u/2)^2 .
 \tag{4}
$$
The latter uses $(2+4t)(.33+.35t)\le.66+2.5t$.

## 4. Combining the two continuations

For $v\in[a,U]$ we have $r_v\ge\max(a,z/2)>u_0$ since $a\ge7Y/24$. The possible negative jump of $F_0'$ lies outside the comparison interval by $a>f$ and the hypothesis on $c$. For $v\ge z$ the conclusion therefore follows from $A=F_0$. At $v=z$ the additional derivative jump is
$$
 \frac{1-tz^2}{2z}[F_1(0)-F_0(z)+zF'_{0,-}(z)]\ge0
$$
by (3) and $F_1(0)\ge F_0(0)$.

For $v<z$ write $r=K(v,z),s=K(-v,z)$. With tangent slopes and intercepts $(\alpha,\gamma)$ at $F_0(r)$ and $(\beta,\delta)$ at $F_1(s)$, [differentiation](../agreeseven/README.md#3-including-voter-three) gives
$$
 A''\ge\frac{\alpha+\beta+3tv(\delta-\gamma)}{2z}
    +.74 P(v,z)K_v(v,z)^2 .
$$
Here $\delta\ge-s\beta$, $\gamma\le F_0(0)$, and $0\le3tvs<1$. By (2)–(4), $v\le r$, so the numerator is at least
$$
 2r-(.66+2.5t)(1/8+r/2)^2-(21/64)(1-1.5t)-.084tr>0 .
$$
This lower bound increases in $r\le7/8$ and is positive at $u_0$ for $t=0,1/3$, hence throughout. Finally $P(v,z)\ge1/2$ and $K_v(v,z)\ge1/2-tz^2/4\ge5/12$. Thus $A''>.06$. All remaining derivative jumps are nonnegative, proving the lemma.

[Exact checks](agreement.py) verify the numerical endpoints and independently test the convexity inequality by stopped-tree enumeration.
