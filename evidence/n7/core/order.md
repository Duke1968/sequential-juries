# An exact order rule for seven voters

Assume $0<a_1<\cdots<a_7<1$, equal priors, conditionally independent densities $(1\pm a_i s)/2$ on $[-1,1]$, public votes for the posterior favorite and a fixed order. Let $C=a_7/a_6$.

**Theorem.** Choose a four-voter prefix $A$ from the first applicable row. Letters denote distinct abilities.

| Condition | Prefixes | Count at most |
|---|---|---:|
| $2a_5\le a_7$ or $C\ge13/8$ | $(i,j,a_6,a_7)$ with $i<j$ | 10 |
| $C\ge3/2$ | $(i,j,k,a_7)$ | 120 |
| Otherwise | $(i,j,k,a_7)$ or $(i,j,a_7,k)$ with $k>a_7/2$ in the latter | 240 |

For each unused $f$, write $x>y$ for the other two. The optimal orders are **exactly** $Afxy$ maximizing $V(A,f)$ below, together with their reversals of the last pair whenever no positive-mass live five-vote history has
$$
                         -x<r<y
$$
for bias $r$ toward the trailing side. A history is live until one side has four votes.

## Computing the comparison

For bias $v=2\Pr(\text{designated state}\mid h)-1$, define
$$
 d_b(v)=\frac{(b-|v|)_+^2}{4b},\quad D=2+v(b-v),\quad
 (p_b,k_b)(v)=
 \begin{cases}
 (0,0)&v\le-b,\\
 ((b+v)D/(4b),(b+v)/D)&|v|<b,\\
 (1,v)&v\ge b.
 \end{cases}
$$
Start at zero. Integrating above signal cutoff $-v/b$ gives support probability $p_b(v)$ and posterior bias $k_b(v)$ on support. Use $-v$ for the opposite side and reverse the posterior sign. At $|v|\ge b$ the voter copies almost surely.

For path mass $m_h$ and bias $v_h$ toward a fixed state, put $B(A)=\sum_{|h|=4}m_h(1+|v_h|)/2$. Sum over live histories $L_j$ after $j$ ballots of $Af$:
$$
 V(A,f)=B(A)+\sum_{h\in L_4}m_h d_f(v_h)
 +\sum_{h\in L_5}m_h\big[d_x(r_h)+p_x(r_h)d_y(k_x(r_h))\big].
$$
Maximize **after** summation. The choice of $f$ cannot depend on the votes.

## Proof

A vote raises expected posterior-favorite correctness by $d_b(v)$ by substitution. At a decision the decisive vote names that favorite. After five live votes only support for the trailer keeps the seventh voter live. This proves the formula.

Conditional correctness after five is also $(1-r)/2+Q_{xy}(r)$, since the trailer wins precisely on two consecutive supporters, with
$$
 Q_{xy}(r)=p_x(r)p_y(k_x(r))k_y(k_x(r)).
$$
We prove $Q_{xy}\ge Q_{yx}$, strictly exactly on $(-x,y)$. Below or at $-x$ both vanish. At or above $y$ the weaker copies in either position. On $(-x,-y]$ only $xy$ gives positive $Q$.

For $|r|<y$, write $D_b=2+r(b-r)$ and $u=|r|$. If $k_x(r)\le y$, direct expansion gives
$$
 \frac{16xyD_xD_y(Q_{xy}-Q_{yx})}{(x-y)(1-r^2)^2}
 = (x^2+y^2)(2-r^2)+2xy(1-r^2)-(x+y)r(2-r^2-xy)-2r^2
$$
$$
 \ge [x(x-u)+y(y-u)](2-u^2)
 +2(1-u^2)(xy-u^2)+u[xy(x+y)-2u^3]>0.
$$
Otherwise $z_0=[y(2-r^2)-r]/(1-ry)$ satisfies $y<z_0<x$ and $k_{z_0}(r)=y$. For $z\in[z_0,x]$,
$$
 \frac{d}{dz}\left[\frac{16zyD_y}{y-r}
 \left(\frac{(z+r)^2}{4z}-Q_{yz}\right)\right]
 =2D_y[z(2-r^2-yr)-y+r]>0,
$$
since the bracket on the right at $z=y$ equals $(y+r)(1-yr)$. The differentiated expression is positive at $z_0$ by the preceding case. This proves strictness and hence the tie criterion.

**Coverage.** All $840$ prefixes give a self-contained analytical rule covering $840\cdot3\cdot2=5040$ permutations. The smaller table invokes the computer-assisted [position theorem](../positions/README.md), [fourth-voter bound](../seven_thirdlow/copier.md) and ten-opening theorems for [large ratios](../positions/threshold.md) and [two high abilities](../seven_twohigh/top.md). They apply to every maximizer. No eight-order conjecture is required.

**Reproduction.** [choose](pair_rule.py) uses exact rationals. Pass `certified=False` to omit all interval-based restrictions. The [independent test](pair_check.py) compares both versions with complete scans and checks every final-pair equality on a separate profile by joint likelihoods.
