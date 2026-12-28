# Independent audit of the weakest opener comparison

Reviewed the main comparisons and domain contractions in [verify.cpp](verify.cpp) on $x<y<z$, $x<d<c<z$, with $z\ge8/13$. This review concerns the inequalities. A full exclusion also requires successful traversals of the relevant boxes.

## Rank and copying constraints

Append a sufficiently weak seventh voter by the [one-weak-voter rule](../single/README.md). Since $x$ is informative and $d>x$, the [rank theorem](../six_all/README.md) makes $d$ informative. Every confirming update is at most the arithmetic mean of incoming magnitude and ability. The magnitude before ballot four is at most $7/8$, so the minimum after four is at least $1/16$. If $c$ always copied, $d<c$ could never be informative.

The three charts sort $(y,d,c)$ as $(y,d,c),(d,y,c),(d,c,y)$. Lower endpoints propagate upward and upper endpoints downward through the rank chain. For **trim**, let $v$ be the signed margin toward the posterior favorite after four. Discard unanimous histories and cells forcing $c$ to copy. For $v=-2$ only confirmation by $c$ leaves $d$ live. For $v=2$ only dissent does, and at zero dissent minimizes the magnitude. The minimum of the corresponding lower bounds can therefore raise the lower endpoint of $d$. The test need only be necessary, so including an impossible branch at an endpoint is harmless.

## Direct and centered comparisons

Writing $e<f<g$ for the sorted triple, the increasing ranks are $x,e,f,g,z,1$. The direct comparisons use $345621,235641,245631,346521,356421,456321$. The first three are the centered candidates. Factor four converts the grid from $2^{-24}$ to $2^{-26}$ exactly. The first direct test uses a lower bound through four, the later ones include stopping corrections.

At a feasible profile every centered candidate has increasing first three and decreasing final pair. The last contraction in **trim** raises only the lower endpoint of $d$. For any box containing a possible optimum, at least one live path permits $c$ to be active. Each resulting lower endpoint used for $d$ is at most $c_L$, since the argument to the update is clipped at $c$. Thus $d_L\le c_L$ remains true. All midpoint rank inequalities follow except possibly $d\le y$ in region 1.

The only affected opening is $(d,y,z)$. After lifting, both endpoint integers are multiples of four and their midpoint is exact. Consequently $d_{\rm mid}/2\le d_H/2\le y_H/2\le y_{\rm mid}$. This suffices for the second ballot to be active up to equality, with output at most $y_{\rm mid}\le z_{\rm mid}$. The inequalities persist along the segment to the feasible profile. Every last pair stays weakly decreasing. Hence the [centered derivative argument](../six_zc/audit.md) applies.

A single permutation is selected at the center. Its gain gradient in coordinate $q_j$ is $g_j-f_{q_j}$, including the parameter stored at fixed index three. The centered score is four times normalized half magnitude minus one.

## Exchange of $x,d$

The test **Xd::cmp** requires $d\le2y$, so both second ballots are active up to equality. Third and fourth are active by rank. The divided magnitude gain through four is at least $m_y m_z(d+x)/8$ by [ordered two-vote convexity](../six_thirdw/convexity.md) applied to the squared opener magnitudes $x^2/4,d^2/4$. For any update $K_iD_i=h+iv$, differencing gives
$$
 \dot K_i=i\dot v\,[1-t\bar K_i(h-i(v_0+v_1))]/\bar D_i.
$$
The opening factor $1/2$ turns the denominator average into the sum. The mass increments use $\dot p f_0+p_1\dot f$. Fourth margin is $1+e(1+2ij)$ after opening agreement with $i=1$, or $1+e$ after a split. Only unanimity closes then. The ratio of old branch mass to fourth output is old mass before four times $D_e^2/4$, justifying the inherited probability bound. The [terminal secant](../six_thirdx/terminal.md) charges the reduction in last ability even for crossings of its copying threshold.

## Validation of the quadratic comparison

The [small-ability proof](small.md) agrees with **Small::prove**. On active inputs the numerator of $K_v$ over $D^2$ is $2-2th^2+t(h+v)^2\ge0$. The first update has $h-2v\ge0$ and denominator at least $2-t(d/2)(y+d/2)$. Subsequent denominators are at least two. These give $E,G,H$ and monotonicity of the two unanimous-magnitude factors used in the penalty bound. The probability product rule gives $A$, with $Q_-=pr/2$ since the first dissent probability never exceeds half.

For the last gain use $cp_x\le b_x$. The three relevant maxima are $4d^2/27$ for $b g(d,b)$, $2h/(3\sqrt3)$ for $b\,\partial_h g(h,b)$, and $x/2$ for $2b(1-b/x)_+$. Integrating the second and using $x/(x+d)\le1/2$ in the third gives the displayed terminal inequality. The code rounds $193/1000$ upward and uses the lower enclosure of the strict margin.

## Small abilities

The separate [moment bound](moment.md) controls the squared magnitude through four. Near $c=K(K(y/2,z),1)$ an opener approaching zero produces two nearby fourth magnitudes on consecutive confirmations. The unanimous path stops, while the opening split can still expose $d$ after dissent by $c$. For $w=K(-v,c)$, the latter conditional contribution in magnitude units is
$$
 \frac{[2-tv(c+v)]^2}{4c}\,\frac{w(d-w)_+^2}{2d}.
$$
It is of order at most $d^2$. The exchange divided by $d-x$ can therefore lose numerical separation as $x,d$ vanish. This explains the use of a separate comparison divided by $d^2-x^2$.

Independent diagnostics passed 120 rational tests of the squared moment inequality and eight profiles approaching the contact surface. The latter used $M=1/3$, normalized pairs $(y,z)=(.77,.86),(.855,.874)$, $d=1/n$ for $n=128,512,4096,10^7$, $x=d/2$ and $c=K(K(y/2,z),1)+d/4$. Direct likelihoods verified that $d$ was informative and the exchange strictly improved all eight scores.
