# Moving the last ability into the first slot

Use strongest-normalized abilities $0<y<z<1$, $0<x<d<1$ and parameter $t=M^2$, where $M$ is the strongest physical ability. Write $T_h$ for averaging over an honest ballot of ability $h$ without stopping, and
$$
 m_h=\frac{12-4th^2+t^2h^4}{16}.
$$
Let $B(a)$ be the expected squared posterior magnitude through $(a,y,z,1)$, including the fourth ballot on unanimous histories. Since no history stops earlier,
$$
 B(d)-B(x)\ge m_y m_z m_1 (d^2-x^2)/4.
$$
No comparison between $d$ and $y$ is required.

**Proof.** For squared input $X$ put $H(X)=(T_z T_1 f)(\sqrt X)$, where $f(v)=v^2$. The [ordered two-vote moment theorem](../six_thirdw/convexity.md) gives convexity in $X$ and slope at least $m_zm_1$. Thus $L(X)=H(X)-m_zm_1 X$ is convex and nondecreasing. The function $R(v)=L(v^2)$ is even and convex, so $T_yR$ is nondecreasing for $v\ge0$ by the [observation lemma](../opening/README.md#2-convexity-when-all-votes-are-observed). Apply that lemma to $R(v)+\varepsilon v^2$ and let $\varepsilon\downarrow0$ if strict increase is required.

The opener gives magnitude $a/2$. Consequently
$$
 B(a)=m_zm_1 (T_y f)(a/2)+(T_yR)(a/2).
$$
The second term cannot decrease on replacing $x$ by $d$. For the first term, $X\mapsto(T_yf)(\sqrt X)$ has [slope at least $m_y$](../moment/README.md), including the copying region of slope one. Subtracting gives the stated inequality. Corrections for stopping from vote four onward enter separately.
