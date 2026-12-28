# A weak third voter and a mixed opening pair

**Claim.** Normalize abilities by \(M=a_7\). Suppose at most three are at most \(1/2\). No maximizing order \((x,y,z,1,c,d,e)\) has \(z\le1/2\) and \(\min(x,y)\le1/2<\max(x,y)\).

Together with [three weak openers](../weak_triple/README.md), this forces both opening abilities above half whenever the third is weak.

**Proof.** With any copier the [informative subsequence](../six_positions/transfer.md) starts an optimal six-list. Its strongest voter is third or fourth. Fourth requires [second strongest in third place](../six_positions/README.md), impossible for \(z\). Third requires the [four strongest first](../six_thirdx/README.md), yet one of the two informative predecessors is weak.

Otherwise assume \(a_6/M>8/13\) by the [ratio theorem](../positions/threshold.md). [Last-pair sorting](../suffix/README.md) and [spacing](../suffix_all/README.md) require \(d>e,\ 15e\le7c+8d\). At least two suffix voters exceed half.

Take \(L=[0,1/2]\), \(H=[1/2,1]\), \(B=[1/2,8/13]\), \(T=[8/13,1]\), \(U=[0,1]\). Denote the stronger opener by \(s\). The closed products below cover all possibilities with weaker opener and \(z\) in \(L\), \(M^2\in U\).

| Panel | \(s\) | \(c\) | \(d\) | \(e\) | Visits \(s=x\) | Visits \(s=y\) |
|---|---|---|---|---|---:|---:|
|1, 6|T|H|H|U|1,865,503|41,146,465|
|2, 7|B|T|H|U|2,201,940|8,855,376|
|3, 8|B|B|T|U|371,717|1,089,499|
|4, 9|T|L|H|H|337,550|3,306,845|
|5, 10|B|L|T|H|236,189|560,649|

[The checker](verify.cpp) calls the unrefined [integer traversal](../seven_twohigh/top.md#certificate) unchanged. Each surviving box proves strict domination by a prefix \(3456,345621,245631\) or \(235641\) in increasing zero-based ranks. In particular \(2y>x\) and \(z>K(-x/2,y)\) are necessary by informativeness.

Replay with `sh n7/u7x/run.sh` from the project root. The ten panels took 59,971,733 visits and 29,800,726 strictly separated leaves, reaching depth 47. The [514 exact comparisons](check.py) are diagnostics only.
