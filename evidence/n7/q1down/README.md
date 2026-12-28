# Decreasing opening with only the last voter weak

Normalize by $M=a_7$, $t=M^2$. Consider
$$
 A=(x,y,1,w,c,d,e),\qquad 1/2<y<x<1,\qquad
 \min(w,c,d)>1/2,\quad 0<e\le1/2 .
$$
**No such order can be a fully informative optimum.** The 60 excluded words include both $c<d$ and $c>d$.

1. By [the strongest-third restriction](../third_halves/README.md) require $\max(x,w,c,d)>2/3$. By the [opening theorem](../seven_thirdinc/README.md) require $x<2/3$ when $w\ge7/8$.
2. Apply the [opening secant and centered rivals](../q2open/README.md). The reversal bound involves no upper limit on $d$ besides one. Both second votes use a signal because $\min(x,y)>1/2$, and the unit third vote always observes. The fourth may copy. The [continuation](../q2open/old.hpp) still accounts for all gains on that branch.
3. The same four centered rivals are valid permutations. Their choice fixes the final pair and sorts only the other four nonmaximal voters at the center. Whether $d$ is larger than one or more of those four does not enter the proof. The terminal freezing test is disabled since $d>1/2$. At a threshold the two partial scores agree and the derivative hull permits integration across the join.

The [driver](verify.cpp) takes all 16 eighth-interval pairs for $x,w$ and the full ranges for the other variables. Intersect the constraints, then test from depth three. Bisect at a shared midpoint using the largest adverse gradient cost when available, otherwise a longest side with weights $(7,8,6,6,5,3,4)$. The exhaustive integer traversal passed in 11,908,195 visits, depth at most 33, with 1,413,540 reversal and 4,538,161 centered acceptances. [Independent rational checks](check.py) cover 128 reversal bounds and 256 gradients, including each rank order and eight fourth-copy switches.

Replay with `sh n7/q1down/run.sh`. The diagnostics reuse the q2open harness with these new profiles.
