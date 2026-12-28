# Excluding positions six and seven at a ratio of six fifths

The [fifth-position supplement](fifth.md) gives a separate comparison using a split by the second weakest voter. Run `sh n7/late_lower/run.sh` for both calculations.

**Theorem.** If $C=a_7/a_6\ge6/5$, any order with the strongest voter sixth or seventh loses strictly to ADO evaluated through its fifth ballot.

The [last-pair comparison](../suffix/README.md) reduces seventh to sixth. The [earlier exclusion](../late_close/README.md) covers $C\ge5/4$. Here $6/5\le C\le5/4$. Retain the earlier normalization $p=a_6$, $t=p^2$, $x=a_5/p$, $y=a_4/p$, $r=a_3/p$.

[The sixth-position verifier](sixth.cpp) invokes the same [certified recursion](../late_close/README.md#4-adaptive-upper-bound-and-reproduction) with five ballots before $C$ and initial box
$$
 [0,1]^3\times[0,25/36]\times[6/5,5/4]
$$
for $(x,y,r,t,C)$. It uses the same three rank caps and takes the larger of the two earlier lower bounds on ADO. All interval endpoints are rounded outward at scale $2^{20}$ with overflow traps.

**Validity at larger scales.** The increment and ballot monotonicity arguments still apply on $tC^2\le1$. In magnitude bounds involving the strongest voter, first move the prior at the true ability and scale. Then change ability and scale to their respective endpoints. For the remaining voters $tb^2<1$ even on the enlarged rectangle. The only extra rectangle checks on the weight factors $B_\pm$ are
$$
 2+t(C^2-3v^2)>0,\qquad 2-2tCv>0.
$$
Both hold throughout $0\le v\le1$, $1.199\le C\le5/4$, $0\le t\le.695$, including rounded endpoints. This also ensures the required signs of the ballot probability derivatives since $t(C^2+v^2)<2$ there. All closed subdivisions and stopping conditions remain unchanged.

**Verification.** Run `sh n7/late_lower/run.sh sixth`. The comparison visits 15,291 boxes, accepts 7,646 at maximum depth 29, and separates the scores by at least $2\cdot2^{-20}$ in $W$. This proves the stated exclusion independently of any fifth-position analysis.

**Limits of the benchmark.** At
$$
 (a_1,\ldots,a_7)=(99995,99996,99997,99998,99999,100000,N)/10^7
$$
the order $2345610$ for $N=120000$ and the order $1234560$ for $N=115000$ each beat ADO through five but lose to ADO through six. [Exact diagnostics](check.py) verify these strict inequalities and 192 additional comparisons. These examples concern the truncated benchmark only.
