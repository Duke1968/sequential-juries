# Excluding the strongest second when the third voter is strong and the tail is weak

**Proposition.** Divide the seven abilities by their maximum $M$, write $t=M^2$ and consider
$$
 (x,1,z,w,c,d,e),\qquad z\ge5/6,\qquad H=\max(w,c,d,e)\le3/8.
$$
Write $H>J>L>O$ for the four final abilities in decreasing order. This order is strictly improved by the increasing arrangement of $x,z,H$, followed by $1,J,L,O$. The claim permits any rank of $x$ and every arrangement of the four final voters.

Use the normalized score $(\rho-1/2)/M$. The [opening insertion bound](../six_highz/README.md#through-the-strongest-ballot-in-the-new-order) applies unchanged. Through the first four ballots, the candidate leads the incumbent through three by at least $D+I>0$. When $H\le1/32$, all four old tail voters copy everywhere, proving the comparison. For larger $H$, the proof uses an interval calculation.

## Controlling the smallest tail ability

Work on a box in $x,z,t,H,J,L$. For $O\le u\le L_{\max}$, let $E(u)$ bound the old gains after three from above. Allow all four remaining voters to act, even if the majority is settled. In this [unstopped upper bound](../early_two/README.md#1-an-upper-bound-that-retains-the-unanimous-decision), replace $H,J,L,O$ by $H_{\max},J_{\max},L_{\max},u$ by monotonicity. Try every distinct permutation of these endpoints. For each, sum over the four paths of ballots two and three, using upper path mass, lower magnitude and lower $t$ for the remaining gain calculation. Maximize over the permutations.

For $0\le l\le O$, let $F(l)$ bound the candidate gains after four from below. Use the [signed margins and fifth-ballot calculation](../six_highz/README.md#tail-comparison). For the continuation after five, let $m$ be the margin of the current posterior favorite and $v$ the current magnitude. Write $p$ for the confirmation probability at $L$ and $v_+,v_-$ for the updated magnitudes. The final two ballots contribute at least
$$
\begin{cases}
0,& |m|=3,\\
g_L(v)+(1-p)g_l(v_-), & m=1,\\
g_L(v)+p g_l(v_+),&m=-1,
\end{cases}
\qquad g_h(v)=\frac{(h-v)_+^2}{4h},\quad g_0(v)=0.
$$
Indeed only a tie after six admits the seventh voter. A confirmation sends $m$ to $m+1$ and a dissent sends it to $1-m$. The last gain increases in ability when active. As in the six-vote calculation, propagate lower gains using the less favorable probability endpoint.

The primary test is $D+I+F(0)>E(L_{\max})$. On selected inconclusive boxes in the upper chart we cut the range of $O$ at $k=2^{-26}\lfloor 2^{26}(7/8)L_{\min}\rfloor$. The two sufficient inequalities are
$$
 D+I+F(0)>E(k),\qquad D+I+F(k)>E(L_{\max}).
$$
The first covers $O\le k$ and the second $O\ge k$. This preserves a six-dimensional calculation without assuming the stopped score is monotone in the smallest ability at its original position.

## Verification

The [checker](verify.cpp) uses outward rounding with denominator $2^{26}$ and signed overflow trapping. Start with $x,t\in[0,1]$, $z\in[5/6,1]$, and $J,L$ in the interval from zero to the upper bound on $H$. Tighten by $H\ge J\ge L$. On any inconclusive box bisect a longest weighted side in the order $x,z,t,H,J,L$, retaining the common midpoint.

| $H$ | Weights | Nonempty visits | Depth | Accepted by splitting $O$ |
|---|---|---:|---:|---:|
| $[1/32,5/16]$ | $5,9,1,9,4,2$ | 13,180,295 | 45 | 0 |
| $[5/16,3/8]$ | $5,9,1,6,4,3$ | 16,888,911 | 51 | 5,368,822 |

Run `sh n7/seven_highz/run.sh` from the project root. Both traversals are part of the proof. The [diagnostics](check.py) separately test 192 rational cases by direct joint likelihoods, including threshold profiles and all 24 tail permutations for each profile.
