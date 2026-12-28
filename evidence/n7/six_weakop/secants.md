# Continuation terms

For confirmation or dissent $i,j=\pm1$, put
$$
u=K(ia,1),\quad v=K(ia,z),\quad r=K(ju,z),\quad s=K(jv,1),
$$
and write $p,q,f,g$ for the corresponding $P$ values. Dots indicate new minus old divided by $1-z$, bars arithmetic means. By [differencing](ident.py),
$$
\dot u=-\frac{2(1-ta^2)}{D(ia,1)D(ia,z)},\quad
\dot p=\frac{ia(2-ta^2-tz)}{4z}.
$$
For $E=j\overline{u,v}, A=\overline{r,s}, W=(1+z)/2$,
$$
\dot r=\frac{1-tAE+j(1-tA(W-2E))\dot u}{\overline{D(ju,z),D(jv,1)}},
$$
$$
4\dot f=j\left[
\left(tW+\frac{(2-t(u^2+uv+v^2))W}{z}\right)\dot u
+t\overline{u,v}-\frac{\overline{u(2-tu^2),v(2-tv^2)}}z
\right].
$$
At margin $m'=1+j(1+im)$ skip $4$ (already decided). For future gain $F$ add
$$
pf\dot F+(\dot p f+q\dot f)F(s).
$$
Use the [weighted recursion](../six_front/README.md#2-propagating-weighted-secants) with initial mass $pf$, ratio $pf/r=pD(ju,z)^2/(4z)$.

**Crossing $c$.** For $b<c$,
$$
F(b)=g_c(b)+\sum_{h=\pm1:\ 1+hm'\ne3}P(hb,c)g_d(K(hb,c)),\quad g_k(b)=(k-b)_+^2/(2k).
$$
When $c$ has positive lower endpoint, enclose the derivative on the active segment by the product rule, using
$$
\partial_b P(hb,c)=h(2+t(c^2-3b^2))/(4c),\qquad
\partial_b K(hb,c)=h(1-tK(hb,c)(c-2hb))/D(hb,c).
$$
On copying, $F=0$ if $m'=2$ and $F=g_d$ otherwise. Take the secant there between $\max(r,c)$ and $\max(s,c)$, using derivatives for coincidences. Continuity at $c$ puts the overall slope in the hull of both slopes. Intersect the weighted recursion with this hull times $pf\dot r$.
