# One interval of strict ADO failure

**Theorem.** Fix $a_2,\ldots,a_7$ with $C=a_7/a_6\ge2.46$. As the weakest ability varies over $(0,a_2)$, either ADO is always optimal or there is exactly one open interval where $3456120$ uniquely wins. The closure of this interval lies strictly inside $(a_3/2,a_2)$. At either endpoint the two orders tie and are the only optima. For each $2.46\le C<C_*$ a nonempty interval is attainable. The endpoints are roots of polynomials of degree at most two over the field of the fixed abilities.

Use the [critical ratio proof](README.md), including its finite rational checks. We only need $C<C_*$ and $l<b$ for $b=a_2/a_6,c=a_3/a_6$. Use §2 units $x=b/c,\ w=a_1/a_3$, so $\Delta(w)=\Delta G-R\Delta N$ has the sign of ADO minus $3456120$. We have $\Delta(w)>0$ for $0<w\le1/2$ by the small-voter bound (valid at equality). At $w=x$ it is strictly positive by the final estimate of §5, which holds also at equality.

For $1/2\le w\le x$ the **actual** tied cost is
$$
 \Delta N=L+(A' w+B'/w)/4,\qquad A'\le A,\quad B'\le B<0,
$$
with constants independent of $w$ and $A,B$ from §3. Every live opposite pair leaves magnitude at most $1/2$. If $d=K(r,1)\ge x$, the descending pair copies after confirmation. Set $m=-P(r,1)P(-d,x)/(1-x)\ge0$ using the extrapolated probability, and $v=(x-d)/D(-d,x)$. Removing that branch gives $A'=A-m$ and $B'=B-mv^2$. Since $d-x\le(1-x)/2<.045$ and $D(-d,x)\ge1.82$, we have $|v|<1/2\le w$. Therefore
$$
 \frac{d}{dw}\Delta N(w)=N'(w)-\frac m4(1-v^2/w^2)\le N'(w).
$$
Without copying the derivatives coincide. In both cases $B'<0$ gives strict concavity, and §3 gives $\Delta N'\le .16$ for $w\ge z$.

For the two confirmation paths write $m_1,m_2$ for the descending and ascending probabilities, $z_1,z$ for their magnitudes. Then
$$
 \frac{m_1-m_2}{1-x}=\Pi,\qquad
 \frac{m_1 z_1-m_2z}{1-x}=H,\qquad
 \frac{m_1(z-z_1)}{1-x}=z\Pi-H>0
$$
by $\Pi>.18,H<.035,z>.91$. Therefore $z_1<z$. Also $z_1>h>.79$. We have
$$
 \Delta G=H+\frac{m_1(w-z_1)_+^2-m_2(w-z)_+^2}{4w(1-x)} .
$$
This is convex through $z$, so $\Delta$ is strictly convex on $[1/2,\min(z,x)]$. At $z$,
$$
 \Delta G'(z)=\frac{1+z_1/z}{4}(\Pi-H/z)>.063 .
$$
For $w\ge z$ its derivative equals
$$
 (z/w)^2\Delta G'(z)+(1-(z/w)^2)\Pi/4>.059 .
$$
Since $R\Delta N'<.35\cdot.16=.056$, $\Delta$ strictly increases there. Its strict negative set is therefore empty or a single interval. The [tie rule](README.md) excludes $acb$ there and at the boundary since $w>1/2$ and $K(-v,b)<b/2$ in the unscaled suffix notation. The limiting construction in §6 provides the claimed examples.

**Exact endpoints.** Multiply the reliability difference by $w$. On each of the at most three pieces cut out by $z_1,z$ the result is quadratic or of lower degree. [interval.py](interval.py) recovers these polynomials exactly from three interior rational evaluations per piece and extracts each root in the piece. This is polynomial interpolation with a proved degree bound. If there are two distinct roots the strict negative interval lies between them. A single root is a tangency. Other ties outside the variable region are still governed by §6.

**Example.** For $(a_2,\ldots,a_7)=(3796,3797,3798,3799,3800,9348)/13111$ the interval of strict ADO failure is approximately
$$
 (.28170826162467,\ .28198866287730).
$$
The exact root objects returned by the script are of the form $u\pm\sqrt v$ with rational $u,v$. The test checks the winners on each side of both roots using 80-bit rational brackets.
