# Three weak voters, strongest fourth

**Source checks passed.** `.venv/bin/python3 -B n7/audit/v3finish.py` checks [first–sixth obstruction](../q3up/README.md#L17). Full01 matches all 16 promotion panels (65,889,504 visits, depth 44) and all eight quarter panels (4,596,620 visits, depth 33). All 28 q3up products passed with 12,747,460 visits and maximum depth 33.

## Dependencies

[Copier](../six_positions/seven.md) or $8M\ge13a_6$ [ratio](../four_close/README.md) first. [opening necessities](../positions/openings_seven.md#L25) lines 25–34, $e<\min(c,d)$ from [final three](../positions/final_three.md). [Front and late](v3positions.md) plus [reverse and high](v3_high.md) imply either $3456210,3456120$ or $(x,y,z,1,c,d,e)$, $x\le1/2<y<z,\ c>1/2,\ e<d\le1/2$.

| Ordering | Words | Proof |
|---|---|---|
| $c<z,\ x<d$ | 0356421,0456321,1356420,1456320 | [down](q3_down.md) |
| $c<z,\ d<x$ | 2356410,2456310 | retained |
| $c>z,\ d<x$ | 2346510 | [promotion](../v3promote/verify.cpp#L38) |
| $c>z,\ x<d$ | 0346521,1346520 | [quarter](../v3quarter/verify.cpp#L4), [bands](../q3up/bands.cpp#L6), [upper](../q3up/upper.cpp#L66) |

For $c>z$, $c=a_6/M>8/13$. [Mode 1](../v3quarter/README.md#mode-1) under this hypothesis → q3up → aggregate.

## Scores

[Stopped upper](../t4zc/verify.cpp#L221) raises $(c,d,e)$ to $(c_U,d_U,d_U)$ by [sorted triple monotonicity](../sorted_three/README.md). [Unstopped extrema](../early_two/verify.cpp#L94) use [observation monotonicity](observation7.md). [Loss](../seven_deep/verify.cpp#L30) subtracts missed gains at quota, [rival lower](../six_positions/bounds.cpp#L44) reverses rounding.

[Tree](../t4zc/verify.cpp#L35) uses $\mathbb E v_3^2$ plus later gains. $u=v/d,L=td^2$, $\nabla_{v,d,t}(dF(u,L))=(F_u,F-uF_u+2LF_L,d^3F_L)$. Include zero across copying. Contraction preserves center ranks. [Fixed role maps](../q3up/upper.cpp#L40) subtract penalties (slot 3 = $t$).

$r=e/d$, seventh gains $G_{A,B}$, [eight bins](../t4zc/bonus.hpp#L30) use convexity and $b_6\le d$,
$$G_A(d)-G_A(e)+G_B(e)\ge(1-r)G_A(d)+G_B(rb_6).$$
[Twelve bins](../q3up/upper.cpp#L10) with $l\le r\le h$ use $G_A(d)-G_A(hd)+G_B(ld)$. Indeed $g(d,v)-g(hd,v)$ increases in $d$, decreases in $v$ (both active gives $(1-h)(d-v^2/(hd))$). Dropped contributions remain nonnegative for $e>x$.

## Secants

[Third–fifth](../v3promote/secant.hpp#L74). For $U=1-tu_2^2$, $D_h=4U-t^2u_2^2(h^2-u_2^2)$, [moment](../six_fourinc/moment.md) secant is $4U^3(c+z)/(D_cD_z)\ge U(c+z)/4$. Fifth clipping preserves later gains since $d,e<z$. Gain fractions $a,b$ give $\Delta g=(a+b)(zb-ca)+(c-z)ab$. Chord fractions stay between endpoints. [Terminal derivative](../v3promote/secant.hpp#L32) uses convexity for $r\ge k$, zero for $r<k$, and $\sqrt{a(a+B)}\ge a+\min(a,B/3)$ by squaring.

[First–sixth](../q3up/exchange.hpp#L81). For $r=t(h^2-X)/(1-tX)$, $r^3+16-8r-9=(1-r)(7-r-r^2)$, $M_h''\ge9t/32$. [Convex observation](observation7.md) applied to $M_1(s^2)-\alpha_1s^2$ proves residual convexity. Tangent at $J^2$ bounds the increasing probability term. [Opening tangents](../q3up/exchange.md#L50) allow $W$ capped at $L$ since $A_*'(U)\ge A_*'(V)$. Fourth dissent leaves $\le1/2<c$. Subtract full square on unanimity, squared positive part otherwise.

[End](../q3up/exchange.hpp#L37). Old fifth/sixth copying kills later gains. New sixth copying implies zero dissent mass and confirmation slope $\le\dot v$ since $K(V,d)\ge V$. Seventh loss ≤ convex quadratic on $[0,(1-k/d)_+]$ including $e>x$.

## Coverage

| Command | Closed eighths $i,j,k$ of $x,z,d$ with $4\le j\le7$ | Panels |
|---|---|---:|
| sh n7/v3promote/run.sh | $0\le i\le3,\ d\in[0,x]$ | 16 |
| sh n7/v3quarter/run.sh | $i=0,1,\ d\in[x,1/4]$ | 8 |
| sh n7/q3up/run.sh | $k=2,3,\ 0\le i\le k,\ x\le d$ | 16+12 |

[Signed endpoints](../t4zc/verify.cpp#L5) use $2^{26}$, positive-divisor checks, floor/ceiling, overflow traps. Ratio refinements $2,4,8,16,32$ divide the grid. Overlapping bisectors, aborting guards, strict acceptance. Zero-gap box faces need no strict swap.
