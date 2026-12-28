# A contraction of the posterior ratio

**Lemma.** Let $0\le t\le1$, $0<q\le1/2$, $0<y\le1$, and write
$$
 K(v,b)=\frac{b+v}{2+t v(b-v)},\quad
 U=K(qy,y),\quad M=K(-qy,y),\quad
 r=K(-U,1),\quad d=K(-M,1),\quad e=K(M,1).
$$
Then
$$
 0<\frac{d-r}{e-r}\le q,
$$
with equality in the upper bound precisely at $t=0$.

**Proof.** Put $T=ty^2$, $A=2+Tq(1-q)$, $B=2-Tq(1+q)$ and
$$
 H=1-Tq^2,\qquad V=1-T(1+q^2)/2.
$$
From $U=y(1+q)/A$ and $M=y(1-q)/B$ we get
$$
 \frac{U-M}{U+M}=q\frac VH,\qquad
 H-V=\frac{tUM\,AB}{2},\qquad
 AB-2(H+V)=T(1-q^2)H\ge0 .
$$
In particular $0<M<U\le3/4$ and $M\le1/2$, the latter since $B\ge2(1-q)$.

Set $X=2-t(1+U)$, $W=1-U$, $Z=2-tM^2$. Subtracting two fractions gives
$$
 K(v,1)-K(-U,1)=
 \frac{(v+U)(X+tvW)}{[2+tv(1-v)][2-tU(1+U)]}.
$$
For $v=\pm M$ all factors are positive, since $X\ge W>0$. Consequently
$$
 \frac{d-r}{q(e-r)}
 =\frac{V(X-tMW)(Z+tM)}{H(X+tMW)(Z-tM)} .
$$
Let $C=XZ-t^2M^2 W>0$, the average of the two products of paired factors. Denominator minus numerator is
$$
 (H-V)C+tM(H+V)(WZ-X)
 \ \ge\ tM(H+V)\,[UC+WZ-X].
$$
Here the inequality uses $AB\ge 2(H+V)$. Finally
$$
 UC+WZ-X=2U+t(1+U)(1-2U-M^2)+2t^2U^2M^2 .
$$
The affine part is positive at $t=0$. Holding $U,M$ fixed, its value at $t=1$ is at least
$$
 \frac34(1+U)-2U^2\ \ge\ \frac3{16}
$$
by $M\le1/2$ and concavity on $0\le U\le3/4$. This proves strict positivity for $t>0$. At $t=0$ both products coincide and $H=V$, giving equality.
