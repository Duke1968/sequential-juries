# Strongest third with fourth ability at most half the strongest

**Theorem.** In units of the strongest $M$, consider a [six-vote maximizer](../single/README.md) $(x,y,1,w,c,d)$ with $w\le1/2$. Put $t=M^2$, $K(v,h)=(h+v)/(2+tv(h-v))$. Then
$$
 x<y,\qquad w\le s=K(-K(x/2,y),1).
$$
Thus $w$ always copies. The result is computer-assisted.

**Proof.** The [position theorem](../six_positions/README.md) gives $2y>x$ and $\max(x,y,c,d)>8/13$. The greatest magnitude after two votes occurs on agreement, $U=K(x/2,y)\le3/4$. After three the minimum occurs on dissent following agreement, $s\ge(1-U)/2\ge1/8$. Its probability is positive. The [certificate](certificate.md) strictly excludes $w\ge s$ on the stated charts. This suffices even without using strictness at $s$.

[Deferring](../opening/README.md) the copier cannot lose value. Thus deleting $w$ gives a [five-vote winner](../five_last/README.md) on the remaining abilities. Any better five-list followed by $w$ would improve the optimum. The five ranks, labelled $2,\ldots,6$, must read $34652,35642$ or $45632$, yielding $x<y$.

**Ties.** Append a sufficiently weak seventh voter. By the [rank theorem](../six_all/README.md), $w$ is weakest among six if five are informative. If four are informative, $w,d$ are the two weakest since $d<\min(x,c)$ and $x<y$. Test the original score to recover ties.

Run `sh n7/six_thirdw/run.sh` with a SymPy environment. A final digit selects one chart.
