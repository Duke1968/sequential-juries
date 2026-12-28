# Peer check of the high fifth-voter bound

**No failed inequality.** [Reproduction](../six_inc/high.md#4-reproduction) counts 3,573 accepted boxes. Of these 176 exit by $d_L>K(1/2,c_U;t_L)$ before testing curvature. The other 3,397 supply 255,456 curvature cells.

[Independent checker](fourth_peer.py), run with `.venv/bin/python3 -B n7/audit/fourth_peer.py`. Under [fourthBase6](six_four.md#high-curvature-checks), $1/2\le c$, $d\le\min(3x/2,K(1/2,c))$. Rebuilt the breadth-first partition with shared midpoints, exact empty-box tests and original progress, count and depth guards. Wrapped [Window](../six_inc/high.cpp#L66) in temporary C++ with signed traps. Recomputed both sets of cumulative extrema by rational arithmetic, including the partial average at $d_L/24$. Each partial average lies between endpoint averages. All 27,176 rounded statistics matched.

* Through $u=1/2$, (low left minus right) exceeds $391911/10^9$.
* Through $u=3/4$, slack above $21/100$ exceeds $1467/10^9$. Checked $k=0,t_U$ and any interior stationary point $2-B/A$ at $T=0,t_U$. Affinity at fixed $k$ covers the rectangle.
* $S=2^{24}$. Cell endpoints have magnitude below $2S$, bounding 768-term sums. In accepted windows $0<A<8$, $0\le B<14$. Division scales by $S$ then clips before squaring. Products in the final tests stay below $1200S^2<2^{63}$. The [curvature enclosures](six_four.md#high-curvature-checks) remain inputs.

**Independent square-root check.** Use [slope notation](slope_bounds.md), $E=(1+u)(1-tu),H=hD^2,J=4A$. Replace the positive-part square by the full square. Clearing $32(1-u)ED^3>0$ in one minus five times the bound gives
$$32(1-u)ED^3-20(1-u)^2EH^2-5D[JE-(1-u)H]^2.$$
At $u=3x/(4+4x),t=y/(1+y)$ multiply by $4^{10}(1+x)^{10}(1+y)^5$. All 66 coefficients are positive, minimum 65,641. Top-degree coefficients cover closed faces.
