# Strongest fourth with copying on the opening agreement

Let $M=a_7$, $t=M^2$, and use abilities divided by $M$. Set $K_t(v,h)=(h+v)/(2+tv(h-v))$. The order
$$
 A=(x,y,z,1,c,d,e),\qquad
 1/2<x,y,z,c,d<1,\quad 0<e<\min(c,d),\quad
 x<y,\quad z\le K_t(x/2,y)
$$
is strictly suboptimal. The last condition includes exact indifference on agreement. It implies $z\le3y/4<y$. Either order of $x,z$ and either order of $c,d$ is allowed.

## Comparison

Use the [centered calculation](../q1open/README.md#centered-comparisons) alone. In each box sort $x,y,z,c,d$ by rounded midpoint, breaking ties by incumbent position. Calling those voters $a,b,f,g,h$, try
$$
 (f,g,h,1,b,a,e),\quad (b,g,h,1,f,a,e),\quad
 (b,f,h,1,g,a,e),\quad(f,g,h,1,a,b,e).
$$
The last voter stays fixed even when stronger than some of those five. Among the four, choose the order giving the largest positive lower bound on the advantage at the center. Keep the chosen permutation fixed on the entire box.

The shared [score and derivative code](../q1open/verify.cpp) applies unchanged to $e>1/2$. Every second voter has ability at least half, so the second ballot is active on the strict domain. The third input never exceeds $3/4$, including at centers where the midpoint ordering relations can differ from those in the target set. Hence the moment denominator factor $1-tv^2$ stays at least $7/16$. After the strongest voter use the full [stopped gain recursion](../u7xy/README.md#accounting-for-third-vote-copying), with gain $(h-v)_+^2/h$ on live histories. A copied vote confirms at unchanged magnitude. Later gains remain in the tree unless even the largest remaining ability cannot change the posterior. This requires no ordering of the rival's last three voters.

For $F=4(\rho_{\rm rival}-\rho_A)/M$, box $B$ and componentwise midpoint $p$ rounded down, require
$$
 \underline{F(p)}+\sum_i\inf\big([\partial_i F](B)(B_i-p_i)\big)>0 .
$$
Use coordinates $(x,y,z,t,c,d,e)$, permuting rival derivatives back to the incumbent's indexing. Both one-sided derivatives are enclosed at copying thresholds. The scores are continuous there, so integrating on segments from the center proves the displayed bound.

## Coverage and verification

The [driver](verify.cpp) splits $e$ at half and $x$ into four closed eighths. Initially $z\in[1/2,3/4]$, $y,c,d\in[1/2,1]$, $t\in[0,1]$. Intersect $e\le c,d$, $x\le y$ and $z\le K_t(x/2,y)$. Since $2z\le x/2+y$, tighten $x\ge4z-2y$ and $y\ge2z-x/2$. Start the centered test at depth four. Bisect the side with largest positive derivative penalty if available, otherwise the longest side weighted by $(6,7,6,3,6,6,3)$. Cuts retain both endpoints. Unresolved terminal checks abort. Arithmetic rounds outwards at scale $2^{26}$ with signed-overflow traps.

| Mode | Last ability | Visits | Strict leaves | Maximum depth |
|---|---|---:|---:|---:|
| 0 | $[0,1/2]$ | 350,202 | 174,867 | 21 |
| 1 | $[1/2,1]$ | 252,658 | 126,144 | 20 |

The released driver reproduced all eight panel counts. Run `sh n7/midcopy7/run.sh` at the workspace root. Append `coverage` for the interval proof alone, or `m j` for one mode and $j\le8x\le j+1$. The `diagnostics` option runs [independent rational likelihood checks](check.py) of 384 score bounds and 192 directional secants, including 24 crossings at the exact third-vote threshold.
