# Eight orders uniformly near the three-weak-voter boundary

**Theorem.** Let $K$ be any compact subset of $\{0<a_4<a_5<a_6<a_7<1\}$. There exists $\epsilon_K>0$ such that the [eight candidates](../README.md) attain the maximum throughout
$$
 (a_4,a_5,a_6,a_7)\in K,\qquad 0<a_1<a_2<a_3<\epsilon_K.
$$
Neither weak gaps nor distances to copying thresholds require a positive lower bound. The theorem does not specify a numerical $\epsilon_K$.

**Proof.** If false, take counterexamples with $e=a_3\downarrow0$. By compactness and the [sequence reduction](sequences.md), pass to an optimal word
$$
 (se,T,e,p),\quad 0<s<1,\quad 0<p<e,\quad T=(x,y,z,b)\in\{3564,4563\}.
$$
These are actual abilities except for the rank words. The top four converge to a strict interior tuple, $x<y<z$ and
$$
 U=K(K(x/2,y),z),\qquad d=(b-U)/e
$$
is bounded. Take limits of $s,d,p/e$ along a subsequence, denoted $\sigma,\delta,\eta$. Write $\pi,L,D,\alpha$ for the [curvature constants](curvature.md) evaluated at the limit $b=U$. We compare two fixed members of the eight, namely $T$ followed by the weak voters in decreasing order, and $e,T$ followed by the other two in decreasing order.

## Scale of the competition

Replace $se$ by $ue$ for $0\le u\le1$. Subtract the common reference $1/2+(b^2+M(0))/(4b)$ from each reliability and multiply by $4b/(\pi e^2)$, where $M$ uses the current $x,y,z$. By [the expansion](expansion.md), the limiting score for the disputed word is
$$
 \alpha\sigma^2-(\delta-L\sigma)^2-(-\delta-L\sigma)_+^2
 +D(\delta+L\sigma)_+\,
 \Gamma_\eta\left((\delta+L\sigma)_+/D\right).
$$
Here, using $g(h,v)=(h-v)_+^2/(4h)$, $g(0,v)=0$,
$$
 \Gamma_\eta(v)=g(1,v)+\frac{1+v}2g\left(\eta,\frac{1+v}2\right).
$$
This decreases weakly in $v\ge0$ since $r g(\eta,r)$ decreases for $r\ge1/2$, and increases weakly in $\eta$.

If $\delta>L\sigma$, the limiting score with $T$ first is at least $2D\delta\,\Gamma_\eta(\delta/D)$. Indeed, all four strong votes are active for large indices. The reference then equals their reliability. After three unanimous votes and dissent by $b$ the probability is $(2\pi D\delta/(4b)+o(1))e$ and the trailer is favored at magnitude $(\delta/D+o(1))e$. The next two abilities are $e,\max(p,se)$. Their gains give the stated lower bound even omitting the final gain. This bound covers the disputed word's entire last term. Optimality therefore forces
$$
 \delta\le (L+\sqrt\alpha)\sigma. \tag{2}
$$
This also holds directly when $\delta\le L\sigma$.

## Strict improvement even when $s\to1$

Replace $e$ in the disputed suffix by $se$ and sort the last two decreasingly. Raise the opener from $se$ to $e$. By [the derivative bounds](expansion.md), the lower limit of the scaled score improvement divided by $1-s$ is at least
$$
 \begin{cases}
 (\alpha-2L^2)(1+\sigma)-DL\sigma/4,&\delta<0,\\
 (\alpha-3L^2/2)(1+\sigma)+L\delta-D(\delta+L\sigma)/4,&\delta\ge0 .
 \end{cases}
$$
The first is positive by $\alpha\ge(8/25)^2$, $L\le1/12$, $D\le2$. In the second divide by $1+\sigma$, use (2) and $\sigma/(1+\sigma)\le1/2$. A lower bound is
$$
 \alpha-\frac32L^2-\frac{DL}{8}
 -\left(\frac D8-\frac L2\right)_+(L+\sqrt\alpha).
$$
For $D\ge4L$ this is positive by [inequality (1)](curvature.md). Otherwise it exceeds $\alpha-2L^2$. This contradicts optimality even for weak abilities approaching equality faster than any power of $e$.

**Verification.** The moving comparison is analytical. Its reduction uses the earlier position and copier theorems and two certified strict exclusions. [Diagnostics](moving.py) compare 1,680 rational profiles using joint likelihoods, including $s=1-e^2$, and run 12 complete scans.
