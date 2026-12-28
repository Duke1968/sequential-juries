# Curvature at a unanimous threshold

Let $0<x<y<z<1$, $q=K(x/2,y)$, $U=K(q,z)$ with the [physical update](../weak_search/insertion.md), and suppose $b=U$. Condition on a weak opening vote with bias $w/2$. Define
$$
 \pi=P(x/2,y)P(q,z)/2,\quad
 L=\left.\frac{d}{dw}K(K(K(w/2,x),y),z)\right|_{w=0},
 \quad D=2(1-b^2).
$$
For $M(w)$ the expected squared bias after $x,y,z$ from this input, define $\alpha=M''(0)/(2\pi)$. All three strong ballots are strictly active near zero, so $M$ is even analytic.

**Lemma.** We have $\pi\le27/64$, $0<L\le1/12$, and
$$
 \alpha>L^2+\frac{DL}4+\left(\frac D8-\frac L2\right)_+\sqrt{\alpha}.
 \tag{1}
$$

**Proof.** The second strong vote confirms with probability at most $(3/2)(2+1/4)/4$. The update derivative
$$
 K_v(v,h)=\frac{2+2v^2-(h-v)^2}{[2+v(h-v)]^2}
$$
is at most $1/2$ for $0\le v\le h/2$. For $v=q\le3z/4$, use $z-q\ge q/3$ to get $K_v(q,z)\le (2+2q^2)/(2+q^2/3)^2\le2/3$ since $q^2\le9/16$. Include the initial derivative $1/2$.

Put $\beta=3/4-z^2/4+z^4/16$. For a vote $h\le z$, let $T_h$ denote expectation over that vote. If $f(v)-a v^2$ is even convex, $a\ge0$, so is
$$
 T_h f(v)-a\beta v^2
 =T_h(f-a\,{\rm id}^2)(v)+a[h_{h^2}(v^2)-\beta v^2].
$$
The first term uses the [observation lemma](../opening/README.md), adding $\epsilon v^2$ and taking the limit to allow flat pieces. The [one-vote moment](../moment/README.md) $h_{h^2}(s)$ is convex with initial slope at least $\beta$. Apply three times starting with $v^2$ to obtain $M(w)-M(0)\ge\beta^3 w^2/4$.

Thus $A=\sqrt{\alpha}\ge\sqrt{16\beta^3/27}$. For $z\le3/4$ use $A\ge3/8,\ D\le2$. For $z\ge3/4$ use $A\ge8/25,\ D\le55/32$ from $b\ge z/2$. The difference in (1) increases in $A$ on these ranges and decreases in $D$. At each worst pair it is concave in $L$, positive at both $0$ and $1/12$ by substitution. In particular $\alpha\ge(8/25)^2$.
