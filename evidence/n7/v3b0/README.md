# Exclusion of $4563120$ with an informative fifth ballot

Put $M=a_7$, $t=M^2$, and measure abilities in units of $M$. Consider
$$
 (x,y,1,w,b,c,e), \qquad
 0<e<b<c\le1/2<w<x<y<1 .
$$
**An order of this form with $b\ge1/16$ cannot be optimal if the fifth
voter is informative on any live history.** For $b\le1/16$ see
[the small-fifth proof](../v3bsmall/README.md). A global copier in an
optimum implies $B_7=B_6$ and admits a
[six-voter representative](../six_positions/seven.md).

## History restrictions

The [position theorem](../third_halves/README.md) requires $y>2/3$.
If voter five copies on every tie, the [suffix comparison](../suffix/README.md)
weakly improves the order on every history by sorting $c,b,e$.
On any live $3$–$1$ history where $b$ is informative, the signed bias
toward the trailer lies in $(-c,b)$, making this change strict.
It therefore suffices to allow $b$ above the smallest live tie magnitude.

Write $K_h(v)=(h+v)/(2+tv(h-v))$ on activity. Put
$m=K_y(-x/2)$, $s=K_1(m)$ and $d=K_1(-m)$. By the
[three tied histories](../v3third/acb.md#history-restrictions) the
smallest magnitude is $K_w(-s)$ for $s<w$, and $K_w(-d)$ otherwise.
The first history disappears at equality. Apply these bounds weakly
when the interval establishes $s\le w$ or $s\ge w$ respectively.
At $s=w$ the first bound is zero, hence safe as well. Use no such cut
on a straddling box.

## Comparisons

First try changing just the suffix to $c,b,e$, using the
[conditional bounds](suffix.md) with $E=e/c$. Fix the first vote by
reflection. Record each later sign relative to the preceding vote.
If the last vote's side leads by $g$, the next sign $i$ changes that
lead to $1+ig$. After four votes skip $g=4$, apply the tie bound at
$g=0$, and apply the $3$–$1$ bound at $g=\pm2$, with the favorite
trailing for $g<0$. Weight by the three public transition probabilities.
When the third magnitude reaches $w$, all subsequent voters copy and
the suffix difference is zero. On a box crossing this boundary,
clamping the fourth confirmation input to $w$ gives output $w\ge c$
in the copying regime, while dissent has probability zero there.
Accept only a strictly positive total lower endpoint.

Next compare to the following four rivals using
$G=4(\rho-1/2)/M-1$ and the
[centered score and derivative calculation](../v3third/acb.md#changes-of-prefix)
through **all seven** votes.

| Rival | Order |
|---|---|
| $2456310$ | $c,x,y,1,w,b,e$ |
| $3456210$ | $w,x,y,1,c,b,e$ |
| $2356410$ | $c,w,y,1,x,b,e$ |
| $3564120$ | $w,y,1,x,b,c,e$ |

For the first three use the [strongest-fourth recursion](../u7xy/README.md).
For the incumbent and last rival use `lab::Old`. With $Z$ the magnitude
after three, its through-four term is
$$
 w-1+\mathbb E[Z^2]/w-\mathbb E[(Z-w)_+^2]/w
$$
for the incumbent and likewise with $x,w$ interchanged for the last
rival. The second and third voters are active. At the fourth copying
threshold the correction vanishes and no later gains remain since
$w,x>c$. All evaluations include later gains via
[the stopped recursion](../u3weak/README.md#remaining-gains-and-clipping).
For a difference $D=G_{\rm rival}-G_{\rm old}$ on a box $Q$ with
rounded midpoint $p$, accept if
$$
 \inf D(p) + \sum_j\inf\big((Q_j-p_j)\partial_jD(Q)\big)>0.
$$
Here the derivatives enclose the derivatives of every smooth piece
and include their one-sided limits across clipping. The scores are
continuous and piecewise rational on the segment, so integration proves
the bound, including segments contained in a clipping surface.

For one additional test on $x_U-w_L\le1/8$, replace the first and fourth
coordinates by their common interval hull. If
$\inf\partial_4 G>\sup\partial_1G$, the last rival wins strictly by
integrating along
$$
 (x-u,y,1,w+u,b,c,e),\qquad 0\le u\le x-w.
$$
The derivative difference stays positive, the path length parameter
$x-w$ is strictly positive, and all required activity and tail conditions
hold throughout.

## Coverage

[verify.cpp](verify.cpp) uses closed boxes in $(x,y,w,b,c,e,t)$,
writing `a` for $b$. Start with $x,y\in[1/2,1]$, $w$ in sixteenths
$j=8,\dots,15$, $b,c\in[1/16,1/2]$, $e\in[0,1/2]$ and $t\in[0,1]$.
Contract the order and history bounds, then bisect on weighted width
with weights $(4,4,5,6,5,3,2)$. From depth six apply all tests as needed.
For an unsuccessful centered comparison with positive midpoint margin,
prefer the coordinate with largest penalty for the rival with best
adjusted margin. All child intervals meet at the rounded midpoint.
The [integer intervals](../t4zc/README.md) have scale $2^{26}$ and
the compiler traps signed overflow.

Run `sh n7/v3b0/run.sh` at the workspace root. Optionally append $j$ to
replay one slab $j\le16w\le j+1$. [Independent exact diagnostics](check.py)
tested 140 likelihood boxes, 700 directional secants and 960 conditional
tie comparisons. The proof requires the full interval traversal.
The traversal passed all eight slabs in 6,030,005 visits through depth 35.
