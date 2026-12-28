# Six voters, increasing opening triple

For $xyz1cd$ use [earlier ordering](../six_positions/README.md#L39) to impose $x<y<z,\ c>d$. At $C\ge13/8$, [append a weak voter](../single/README.md#L10) and invoke [four_close](../four_close/README.md#L8) directly. Every maximizing prefix has $z$ rank five and descending tail forces $d$ rank one. This avoids the later six-list theorem.

* [Third–sixth](../six_zd/verify.cpp) removes 123654. Below $3/8$ [direct](../six_zd/small.cpp) uses $y\le2z,\ \max(y,c)>8/13$. Three closed slabs per lead use conditional bounds $1/24,-1/24$, agreement probability $\ge1/2$. Clipping adds confirmation excess. Terminal secants use both the quadratic minimum and product identity.
* [Third–fifth](../six_zc/verify.cpp) removes 234651,134652,124653. Three placements of $d$ times four $z$ quarters. Above $z=1/4$, integrate with velocity $(s,-1)$ and zero copying slope. Ratios stay between endpoints. Quota omits sign $i$ at margin $2i$. Centered tests restore the factor four and pull back gradients by voter, slot three carrying $t$.
* [First–sixth](../six_xd/verify.cpp) removes 125643,135642,145632. Three placements of $y$ times four $c$ quarters. [Rank separation](../six_all/README.md) forces $d$ informative. Trim uses confirmation only at $-2$, dissent otherwise. This keeps $d_L\le c_L$. Exact lifted centers satisfy $d_m/2\le y_U/2\le y_m$ when originally $d\le y$. [Secants](six_tail.md) require $d_U\le2y_L$. In [Small](../six_xd/small.md), only split then two confirmations can expose $d$. [Ordered moments](ordered_moment.md) give the lift. Difference masses at the old square and squares at new mass. Scaled final loss is bounded by
$$
4Ad/27+Q_-\left(193/1000+H/[4(2-2tc^2)]\right).
$$

Outward grids, signed traps and shared cuts checked. [Checker](six_late.py) via `.venv/bin/python3 -B n7/audit/six_late.py` passed identities, 64 conditional bounds, 36 likelihood gradients and three small cases. [Full01 traversals](runs.tsv) queued at review.
