# Second versus third

For a maximizing $(x,1,z,w,c,d,e)$ normalized by $M=a_7$, the two traversals imply
$$x>1/4,\qquad \min(x,z,w)<5/6,\qquad z>5/6.$$
All exclusions are strict against co-maximizers. Further strongest-second exclusions remain separate.

## Dependencies and closed charts

Paths relative to `n7/`. Use [first_seven.md](first_seven.md) for the antecedents, direct score and weighted recursion.

| Input | Required restriction |
|---|---|
| `six_second/README.md:33–37`, `suffix/README.md:78`, `suffix_all/README.md:16–26` | All informative somewhere, $d>e$, and $15e<7c+8d$ when $c<e<d$. |
| `seven_deep/README.md:9–21`, `seven_deep/middle.md:3–15`, `seven_highz/README.md:3–13` | $t=M^2$, $v=x/2$, $K(u,h)=(h+u)/D(u,h)$, $D=2+tu(h-u)$, $U=K(v,1)$. Then $z>U+1/16\ge9/16$, $w>K(-U,z)$, $\max(z,w)>5/6$, $H=\max(w,c,d)>3/8$. If $x\ge5/6\ge z$, $H>7/8$. |
| `seven_adjacent/verify.cpp:48–62,74–109` | $S=2^{24}$. First $0\le x\le1/4$ with four $w$ quarters. Then $x,z,w\ge\lfloor5S/6\rfloor/S$ with four $c$ quarters. Each crossed with $e\le d\le c$, $e\le c\le d$, $c\le e\le d$. Last cap $\lceil(7c_H+8d_H)/15\rceil$ in grid units. If $6z_H<5S$ raise $w_L$ to $\lfloor5S/6\rfloor$ where needed, likewise reversed. |
| `seven_middlez/verify.cpp:3–46` | Assuming $z\le5/6$ forces $w>5/6$. Round $z_H$ up and $w_L$ down. Cuts for $x$ at $S/4,S/2,3S/4,\lfloor5S/6\rfloor,S$. Apply $H>7/8$ only when $x_L\ge\lceil5S/6\rceil$. All $16s+4i+j$ for three tail orders, four $x$ intervals and four $c$ quarters. |

Both split closed intervals at a shared midpoint. The strict tests retain equality for further subdivision. `fast2` at `seven_adjacent/verify.cpp:64–70` lifts endpoints exactly by four into `seven_deep/verify.cpp:41–56` and `six_positions/bounds.cpp:30–49`, using $3456,345621,346521,245631$. Only the incumbent raises $e$ to $\min(d,e_H)$. Prefix continuation gains are nonnegative.

## Opening exchange

`seven_adjacent/secants.md:3–47`, `verify.cpp:5–46`. Divide change in expected magnitude by $\delta=1-z>0$. For both orders votes two and three are active since $v\le1/2<z$, $U<z$ and $K(v,z)\le z<1$. With $X=v^2$, let $M_h(X)$ be the conditional second moment and $D_h=(2-tX)^2-t^2h^2X$. Through three the quotient equals
$$\frac12(1-M_1(X)/z-(1+z)L),\qquad L=4(1-tX)^3/(D_1D_z).$$
For $y=tX$, $B=th^2$, $k=(B-y)/(1-y)\in[0,1]$,
$$M_h'=1-\frac{(1-y)(1+k)}{4-ky}+\frac{k(1-y)(k-y)}{(4-ky)^2}\ge1-2/3-1/9,$$
$$D_h^2\partial_t M_h=-2X(h^2-X)(1-y)(2-y-B)\le0.$$
The logarithmic derivatives of $L$ in $t,X$ are nonpositive. Splitting $3\log(1-y)$ equally between denominator factors reduces this to $4-y^2-B(4-y)\ge y-y^2$ and $4-y^2-B(2+y)\ge2-y-y^2$. Thus $t_L,X_H$ for $M_1$, $t_L,X_L$ for $L$. The resulting cost is convex in $z$ by expanding $1/D_z$ as a nonnegative power series. Only the minimum lower endpoint of `moment3` is used.

For $w_L\ge5S/8$, use the second-moment difference quotient $F$ through three. Unclipped fourth mean contributes $F/(2w)$, then subtract the quotient of expected $(r-w)_+^2/(2w)$ for prior magnitude $r$. In the middle range the old third magnitude is at most $z$, the new at most $(1+(v+z)/2)/2\le5/6<w$. The correction vanishes there but remains enclosed.

For signs $i,j$, the independently verified secants follow by expanding $KD=h+u$ and $4P=(h+u)D/h$. Second magnitudes $u,r$ give third magnitudes $g,h$, probabilities $A,B$, first branch probabilities $a,b$. The two mass expressions $a\dot A+B\dot a=b\dot A+A\dot a$ justify intersection. $aA/g=aD(ju,z)^2/(4z)$, similarly new. Margin $(1+i+ij)ij=1,3,-1$ according to split, confirmation after agreement, dissent after agreement. This initializes `seven_first/high.cpp:32–65` at index one. No direct division by $\delta$ unless its lower bound is positive. Copying at later equality and clipping across it use `six_front/verify.cpp:22–49`. Signed interval division and hulls use `five_positions/fifth.cpp:5–47`. Safety for wide secants relies on completed `-ftrapv` traversals.

## Independent polynomial verification

`seven_moment/{README.md:3–16,proof.md:3–33,verify_moment.py:37–91}`. Here $X=x^2$, $Z=z^2$. In `adjacent_seven.py`, condition on the second ballot of ability $a$. With $d=8+tx(2ia-x)$, $s=d^2$, $w=4(2a+ix)^2$, branch mass $(2a+ix)d/(32a)$ and squared magnitude $w/s$, form the second moment after the third ballot of ability $b$ as
$$\frac{wQ+(b^2s-w)(s-tw)^2}{sQ},\qquad Q=(2s-tw)^2-t^2b^2ws.$$
Exact polynomial division removes $s$, then $a$ after summation. Subtract the orderings, cancel $1-z^2$ and check parity to obtain $F=(1+z)m/q$. The algebraic expression remains valid as a polynomial comparison on the larger box $Z\ge1/4$. Only active histories use the result. Below $z=U$ one would replace $M_z(U^2)$ by $U^2$ on confirmation, subtracting the correction at `README.md:20–25`.

Set $P=64-At+Bt^2$, $A=16+16Z+40X$, $B=-1+22Z+14X+11XZ$. For $r=0,1,2$, independently clear denominators under
$$X=\frac{a}{1+a},\quad Z=\frac{1+4b}{4+4b},\quad t=\frac{c}{1+c}$$
using degrees $(17,7,18-r)$. The 2,736, 2,592 and 2,448 monomial comparisons give $q>0$ and $0\le(1024m-Pq)/t^r\le c_rq$, $c_r=5/3,2,10$. Division exact at $t=0$. Upper faces use leading coefficients, including strictly positive denominator coefficients. This independently checks the original factorial-scaled Bernstein transform, including its affine $Z$ substitution.

* `seven_moment/interval.md:3–14`, `moment.hpp:6–24`. $P_X\le0$. The $z$ derivative of $(1+z)P$ is bilinear in $X,2z+3z^2$ with four positive quadratic minima. At $x_H,z_L$, enclose $SA$ upward within 56, $SB$ downward within 69. $A-B\ge11$, $B\ge9/2$. Maximize rounded loss $At-Bt^2$ at clipped vertex. Endpoint inner floor and outer ceiling cost less than two units. $P$ has quadratic Bernstein controls $64,64-A/2,47-26X+(6+11X)Z\ge21$, so the final division is positive even at $S=16$. Largest product bounded by $(72S)^2+184S<2^{63}$. The caller floors $SF_{\rm grid}/(2w_H)$ with positive numerator.
* `seven_moment/uniform.md:3–27`. $U-1/2\ge X/6$ reduces at $t=1$ to $x(1-x)(6+x-x^2)\ge0$. Lower $z$ to $s=1/2+h+X/6\le3/4$. Then $A-2B\ge15/8$. At $t=1$, the total $X$ derivative of $(1+s)P$ is bounded by $\tfrac32(-26+99/16)+(47+17\cdot51/16)/6<0$. Thus $X=1,h=1/16$ gives $5744347/113246208>1/20$.

## Evidence

Gates passed with `python3 scripts/verify.py`, then `.venv/bin/python3 -B` on `n7/core/verify.py`, `n7/positions/last_high.py`, `n7/positions/rank_partition.py`. Batch `full01` source SHA-256 `a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244`.

`.venv/bin/python3 -B n7/audit/adjacent_seven.py --replay tmp/n7/independent_audit/full01` passed 16 exact identities, the polynomial verification, `positions/second.md:5–21` prefix counts, driver/log digests and all 72 chart records.

| Driver | Charts | Visits | Direct | Exchange | Depth |
|---|---:|---:|---:|---:|---:|
| `seven_adjacent/run.sh:17–18` | 12 | 26,638,106 | 8,458,302 | 4,834,820 | 36 |
| `seven_adjacent/run.sh:19–20` | 12 | 39,196,716 | 2,637,507 | 16,960,857 | 36 |
| `seven_middlez/run.sh:10–14` | 48 | 37,169,832 | 5,294,513 | 13,269,426 | 28 |
