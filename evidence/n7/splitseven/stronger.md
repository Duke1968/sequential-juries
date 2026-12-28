# Optional improvement of the split slope to five eighths

Use the [split notation and argument](README.md). We show $H''\ge-(1-2t)$ for $u\le.7$.

## 1. Slope at a 3–2 tally

We claim $M'(w)\ge3w/8$ for $0\le w\le1$. For $w<d$ put $x=w/d$, $L=td^2$, $\lambda=e/d$, $D=2-Lx(1+x)$, $q=(1-x)D/4$ and $s=(1-x)/D$. Then
$$
 M(w)/d=(1+x^2)/4+q\,g(\lambda,s).
$$
With primes in $x$, the derivative of the last term vanishes for $\lambda\le s$. For $\lambda\ge s$ it is
$$
 [q'\lambda-2(qs)' +(qs^2)'/\lambda]/4 .
$$
This is concave in $\lambda$ because $q,s$ decrease. Thus only $\lambda=1$ needs a lower bound. There the last term itself equals
$$
 (1-x)(1+x)^2 U/32,\qquad
 U=2(1-Lx)^2/D\le1,\qquad U'/U\ge-2L/(1-Lx)\ge-2/3.
$$
Its derivative is at least $-x/8$, since
$$
 1-2x-3x^2-\tfrac23(1-x)(1+x)^2+4x
 =(1-x)[1+3x-\tfrac23(1+x)^2]\ge0.
$$
This gives $M'(w)\ge3x/8\ge3w/8$. The copying branch also satisfies the bound.

## 2. Slope at a 2–2 tally

Use the split one-vote identities at prior $k$ and ability $c$ when $k<c$, denoting the outputs by $r,s$ with probabilities $P,Q$. Let $h_B$ be the one-step moment in normalized squared units. The derivative of $V=T_c M$ is at least
$$
 \tfrac38[P'(r^2-s^2)/2+(P r'+Q s')r]
 =\tfrac38[k h_{c^2}'(k^2)-Q|s'|(r-s)] .
$$
Here we used $M'(s)\le M'(r)$, $P r'+Q s'\ge0$ and $M(r)-M(s)\ge3(r^2-s^2)/16$. Use $h_{c^2}'\ge(3-t)/4$, $Q|s'|\le(1-k/c)/4$ and $r-s\le k$. For $c\le k\le1$ apply Section 1 directly. Thus
$$
 V'(k)\ge \tfrac{3}{32}k(2-t+k)\qquad(0\le k\le1).
$$

## 3. Curvature and the final slope

In the formula for $H''$ on $k<1$ we now have
$$
 H''\ge -(1-3tuk)\left[1-\tfrac3{16}k(7/4+k)\right].
$$
For $t\le1/8$ the bracket is below $.71<1-2t$ by $k\ge.65$. Otherwise
$$
 k\ge 1-u/2+tu(4-u^2)/4\ge1-.4u>2/3.
$$
Indeed decrease $C$ to two and use the reciprocal inequality. Hence the product to be subtracted is bounded by
$$
 (1-2tu)(31/64+9u/32)\le1-2t .
$$
For the last inequality check $t=0,1/4$ by affinity. At the upper endpoint the margin is $(2-5u+18u^2)/128>0$.

In the split slope argument $\eta>0$ implies $\eta<(1-2t)v/4$. The new curvature bound therefore gives $(T_z H)'(v)\ge-(1-2t)v/4$. The resulting slope in $v^2$ is at least $(3-t)/4-(1-2t)/8=5/8$.
