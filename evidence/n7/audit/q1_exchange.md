# One weak voter, opening cuts

[Rank partition](../positions/one_weak.md) assumes informative orders. Apply [copier lifting](../six_all/slots.md) separately.

| Driver | Domain and strict certificate |
|---|---|
| [q1four](../q1four/verify.cpp) | 40 words $xyz1cde$, $x\le1/2<e<\min(c,d)$. Four eighths of $y$ per middle order. For $y>z$, [activeY](../q2middle/verify.cpp#L47) requires $z_L\ge K(x/2,y)_U$. Then [active secants](q2_middle.md) apply with $0\le x/(2y)\le1/2$, $z/y>1/2$. For $y<z$, depth $\ge10$, $e_U-x_L\le1/4$, integrate $\partial_x-\partial_e>0$ along $(x+s,e-s)$ inside $[x_L,e_U]^2$. |
| [q1open](../q1open/verify.cpp) | 60 words $xyz1cde$, $x>y$, $e\le1/2$. Four eighths of $x$ per $c,d$ ordering. [Reversal](../seven_fourinc/verify.cpp#L7) uses $tx^2$ through two, $t$ thereafter. For [moment](moment.md) slope $s$ at old agreement, $H(X)-sX$ minimizes there. Since $P\le Q$, only old split mass $1-Q$ incurs the tangent penalty. Above $z^2$ use slope one. [Weighted paths](v3positions.md) skip third gain and fourth correction, retaining all suffix gains. |
| [q1down](../q1down/verify.cpp) | 60 words $xy1wcde$, $x>y$, $e\le1/2$. Sixteen eighth pairs $x,w$. [Position](../third_halves/README.md) excludes $\max(x,w,c,d)\le2/3$. [Informative restriction](thirdinc.md) excludes $x\ge2/3,w\ge7/8$ including equality. Floor and ceiling retain boundary coverage. [Reversal and centered comparison](q2_exchange.md) allow $d>1/2$, disabling freezing. A copied fourth can precede an active fifth or sixth. |

[Centers](centered.md) start at depths 5,5,3. Midpoint permutations stay fixed. Gradients follow voters including last, with $t$ separate. For strongest fourth, second remains active, $1-tu_2^2\ge7/16$. Omitting common one preserves differences. At copying thresholds dissent vanishes and derivative hulls cover crossings. Zero last gain extends continuously. Signed trapped grids $2^{26},2^{24}$ use outward conversion and shared cuts.

[Checker](q1_exchange.py) via `.venv/bin/python3 -B n7/audit/q1_exchange.py` passed 160 direct likelihood derivative comparisons, 12 threshold crossings and the failed unconditional swap witness. [Full01 traversals](runs.tsv) were queued at review.
