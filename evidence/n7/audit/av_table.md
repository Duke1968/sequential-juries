# AV integer majorants

Run `.venv/bin/python3 -B n7/audit/av_table.py`. All 64 entries of
[AV](../../abbreviated/exchange/highA.md#L46) agree. The direct bounds
in [exchange5.py](exchange5.py#L139) bypass these integers.

Inputs follow AV lines 3–42, [joint](../../abbreviated/exchange/joint.md#L5)
(lines 5–9, 19–21, 73, 81–86) and [agree-cost](../../abbreviated/exchange/agree-cost.md#L5).
The dissent tangent has intercept .16984375 and slopes .81875, .21125.
Substituting \(M\ge .59q\) gives the weaker plane \(D_s\).
For the \(B\)-endpoints the product in \((1-l)R_+\) uses two nonincreasing
affine factors before taking the maximum with zero. The \(t\)-chord
allowance is \(5067/6553600\). At \(B=1\),
\(2R_s=-3+t(3-s-3s^2)\le0\), giving \(R\ge35/512\).
At \(B=2\) the square exceeds \(R\) by at least \(s^2/16\).
The two added squares cancel the negative \(c^2\) terms.

Recover each centered polynomial \(p\) by rational Newton differences at
\(u=j/512,\ 0\le j\le6\), sufficient by degrees at most six and four.
Let \(M(a,b,d)\) maximize the quadratic on the centered interval.
Generate
\[
a=\lceil p_0\rceil,\quad b=\operatorname{sgn}(p_1)\lceil|p_1|\rceil,\quad
d=\lceil M(p_2,p_3,M(p_4,p_5,p_6))\rceil,\quad m=\lceil M(a,b,d)\rceil.
\]
Factoring \(u^2\) twice bounds the tail by \(du^2\).
For \(bu\le0\) use \(p\le a\le m\) since \(d<0\).
For \(bu>0\) use the rounded quadratic.

The row-seven example also checks exactly. Minimum margins in table
units are \(6935/192\) (row four) and \(9\) (row seven).
Deducting the chord allowance leaves at least \(20781/16384>0\).
