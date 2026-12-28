# Sharp counts of copying thresholds

Fix $a_2,\ldots,a_7$ with $13/8\le C=a_7/a_6<7/4$ and vary $w=a_1$ in $(0,a_2)$. The maximum number of distinct interior thresholds in the simultaneous quadratic score formulas is exact for either family.

| Orders, with zero-based labels | Thresholds | Pieces |
|---|---:|---:|
| $3456210,2456310,2356410,3456120$ | 37 | 38 |
| The same four and $2456130$ | 46 | 47 |

These counts concern the candidates' full score functions. They do not require a claim about which family suffices for global optimality or how often a winning order changes.

For a fixed order $o$, let $L_o$ be accuracy through vote six, using the posterior favorite on a tie. Combine reflected 3–3 histories $h$ with masses $m_h$ and physical posterior magnitudes $u_h$. The last ballot gives
$$
 4w\rho_o(w)=4wL_o+\sum_{u_h<a_2}m_h(w-u_h)_+^2.
$$
On every piece, comparisons therefore require only quadratic signs, including equality. At each positive interior threshold the affected quadratic coefficient increases by the total corresponding mass.

## Counting histories

A 3–1 history through vote four has at most one continuation reaching 3–3. A 2–2 history has at most two. Record confirmation or dissent by votes three and four relative to the incoming favorite.

| First two votes | Third | Fourth dissents | Fourth confirms |
|---|---|---:|---:|
| Agree | Confirms | 1 | 0 |
| Agree | Dissents | 1 | 2 |
| Split | Confirms | 2 | 1 |
| Split | Dissents | 2 | 1 |

This gives ten. The additional path compared with the [higher-ratio bound](../four/README.md#4-the-weakest-ability-as-a-symbolic-parameter) is a split followed by two confirmations. Only $2356410$ can use it.

Indeed, normalize abilities by $p=a_6$, put $t=p^2\le64/169$ and write $x,y,1,C,z$ for the first five abilities. In all five orders $x<y$. Let
$$
 K_t(v,b)=\frac{b+v}{2+tv(b-v)},\qquad U_t(s)=K_t(K_t(s,1),13/8).
$$
On the extra path the magnitude after vote two satisfies
$$
 m=K_t(-x/2,y)\ge K_t(-y/2,y)=\frac{y}{4-3ty^2/2}.
$$
By monotonicity in both arguments of $K_t$, the magnitude after vote four is at least $U_t(m)$. This lower bound increases with $m$ and decreases with $t$ for fixed $0\le m\le1$. In fact it exceeds $y$.

* If $y\le19/20$, use $U_{64/169}(0)=169/176>19/20$.
* If $y>19/20$ and $t\le1/3$, use $m>19/80$ and $U_{1/3}(19/80)>1$.
* Otherwise $m>760/2839>17/64$ and $U_{64/169}(17/64)=97201/97168>1$.

In every order except $2356410$ one has $z<y$. Thus voter five copies and ends the vote on this path. This leaves nine possible thresholds for each of those four orders.

## Sharpness

Take
$$
 (a_2,\ldots,a_7)=\frac{99999}{100000}\,
 \frac{(9190,9200,9210,9999,10000,16250)}{16250}.
$$
Here $C=13/8$. The [rational verification](pieces.py) obtains ten positive distinct interior thresholds for $2356410$, nine for each other order, with no overlap. The simultaneous partitions therefore require all 37 or 46 thresholds. The check validates the value, first derivative and quadratic coefficient jump at every junction and compares 387 interior scores against direct likelihood recursion.

Run `python3 -B n7/four_close/pieces.py`. The function `pieces(strong, orders)` independently constructs the interval coefficients of $4w\rho_o(w)$, in descending powers, from the [through-six terms](../three/weakest.py).
