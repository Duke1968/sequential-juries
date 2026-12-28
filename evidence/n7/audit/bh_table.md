# Exact reconstruction of BH and AV

[BH](../../abbreviated/active/highA.md#L74) and [AV](../../abbreviated/exchange/highA.md#L44) agree with [exchange5](exchange5.py#L139) in every entry. Run `.venv/bin/python3 -B n7/audit/bh_table.py`.

For each selected endpoint polynomial $f$ including the factor $10^4$, [the checker](bh_table.py) recovers shifted coefficients $f_i$ by forward differences. Degrees are at most six. The branch of $R_+$ stays fixed throughout interpolation. Use BH's $U_i$ **after** endpoint replacement. For $M(a,b,d)=\max_u(a+bu+du^2)$ on the stated centered interval, put
$$
 T=M(f_2,f_3,M(f_4,f_5,f_6)),\quad a=\lfloor f_0\rfloor+1,\quad
 b'=\operatorname{sgn}(f_1)(\lfloor |f_1|\rfloor+1),\quad
 d=\lfloor T\rfloor+1,\quad m=\lceil M(a,b',d)\rceil .
$$
Thus $f\le f_0+f_1u+Tu^2$. On $b'u<0$ even BH row 11's positive $d=45$ permits the constant bound since $f_1=205327869/1638400>125>45(.55)$. Its rounded quadratic reaches exactly 277 at $.2$.

Strict rounding explains BH's four apparent discrepancies for $V$. Row 1 has slope $-290$, recorded as $-291$. Rows 5, 9, 10 have constants $99,270,351$, recorded as $100,271,352$.

| Table | Minimum single margin | Minimum combined margin |
|---|---:|---:|
| BH, adjusted $D_*$ | $153/8$ (3) | $31/16$ (12) |
| AV, before 8-unit allowance | $6935/192$ (4) | $9$ (7) |

Both worked examples check exactly. Only after reconstructing the tables does the checker compare all 40 polynomials, intervals, unrounded nested maxima and right sides against the live driver. These checks supplement its independent unrounded proof.
