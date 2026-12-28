# Two weak openings, three high voters after the strongest

In the [main notation](README.md), replace the restriction on $e$ by $1/2<e\le d$. Thus $x,y\le1/2<z,h,d,e$, $x\le2y$ and $\max(z,h,d)\ge8/13$. **The fixed rival $(u,v,w,1,e,H,L)$ wins strictly.** This excludes 24 ranks with two weak openings when $q=2$. The first four positions are unchanged from the main rival. Since $e$ is smaller than $d$ on the strict domain, its rank is 2, 3 or 4. The rival therefore belongs to $\{3456210,2456310,2356410\}$.

## Main test

Use the same through-four polynomial $\Phi$ and continuation recursion as in the [two-high proof](README.md). For direct comparisons raise $d,e$ by [last-pair monotonicity](../sorted_three/pair.md), raising $h$ as well if $h\ge d$ by [sorted monotonicity](../sorted_three/README.md). If an interval gives $e_U>d_U$, raise $e$ to $d_U$ in this step, then further to $e_U$ by monotonicity of the last gain alone. Lower-bound the rival through four or through six.

The centered test at $y_L\ge1/16$ always includes seven ballots. Use the same physical coordinates $(x,y,z,t,h,d,e)$ for both orders. Map $e$ to position five of the rival, $H$ to six and $L$ to seven, including the last derivative in the corresponding opening coordinate. Only the derivatives of the remaining gains use this revised suffix permutation. The polynomial uses the same opening and third-voter assignments as before.

## Common boundary

The same cut $x,y\ge31/64$, $h,d\le33/64$ gives $z\ge8/13$, $u,v$ the increasing rearrangement of $h,d$, and $e\le33/64$. On the line segment between orders, positions one, two, five, six **and seven** lie in $[31/64,33/64]$. Use the same lower bounds as before on $F_1,F_2$ and the same weights for subdivision. The [high-suffix verifier](high.cpp) checks
$$
 \begin{aligned}
 \min(F_1,F_2)&>F_7, & F_1+F_2&>F_6+F_7,\\
 F_2&>\max(F_5,F_6), & F_1+F_2&>F_5+F_6,\\
 F_2+F_5&>F_6+F_7.
 \end{aligned}
$$
With $X=1/2-x$, $Y=1/2-y$ the first line covers the terms
$$
 XF_1+YF_2-\min(X,Y)F_6-\max(X,Y)F_7.
$$
For the rest put $P=h-1/2$, $Q=d-1/2$, $E=e-1/2$, $B=\min(P,Q)$, $C=\max(P,Q)$. The remaining expression is
$$
 B F_1+C F_2-P F_5-Q F_6+E(F_5-F_7).
$$
It is affine in $0\le E\le Q$. At zero use the second line for the common part $B$ and the excess $C-B$. At $E=Q$ the common part uses $F_1+F_2>F_6+F_7$. For $P\ge Q$ the excess uses $F_2>F_5$. For $Q\ge P$ use the last line. This proves a strictly positive directional derivative, giving strict improvement by integration.

## Replay

Run `sh n7/u3weak/run.sh high` from the workspace root, with the same optional mode and slab arguments as in the [main proof](README.md#replay). Use the same grid, overlap rules, guards, mode convention and weighted splits, with $e\in[1/2,1]$ and $e\le d$. The boundary check took 7,045 visits and the 48 main slabs took 2,788,626. The [separate tests](check.py) passed 480 exact comparisons and 1,440 directional secants.

| Mode | Visits | Direct | Centered | Common boundary | Depth |
|---:|---:|---:|---:|---:|---:|
| 0 | 266,370 | 15,401 | 117,591 | 195 | 27 |
| 1 | 208,872 | 17,316 | 86,955 | 167 | 27 |
| 2 | 394,846 | 17,058 | 180,177 | 190 | 34 |
| 3 | 273,898 | 20,902 | 115,859 | 190 | 34 |
| 4 | 218,458 | 21,567 | 87,664 | 0 | 24 |
| 5 | 144,766 | 34,265 | 38,120 | 0 | 21 |
| 6 | 335,798 | 18,919 | 148,982 | 0 | 30 |
| 7 | 179,302 | 38,613 | 51,040 | 0 | 23 |
| 8 | 164,970 | 42,593 | 39,894 | 0 | 21 |
| 9 | 154,880 | 40,319 | 37,123 | 0 | 21 |
| 10 | 243,868 | 43,577 | 78,359 | 0 | 22 |
| 11 | 202,598 | 48,307 | 52,994 | 0 | 23 |
