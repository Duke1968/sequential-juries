# Sharpness and selector intersections

**Four fixed orders are necessary even at $C=M/a_6=3/2$.** In [theorem](../EIGHT_ORDERS.md) order, the first four win uniquely. Lower bounds use the unrestricted runner-up.

| Winner | Strict profile | $10^{12}$ × margin exceeds |
|---|---|---:|
|3456210|$(42,43,44,45,79,80,120)/240$|5252551|
|2456310|$(28,48,54,70,79,80,120)/240$|69914717|
|2356410|$(54,56,57,77,79,80,120)/240$|1532573|
|3456120|$(2842,2962,3004,3225,4748,6600,9900)/100000$|38891|

[Independent checker](sharp_regions.py) fixes first vote positive by reflection. For physical bias $n/d$, ability $a/b$, put $u=bn,v=ad$. Copy when $|u|\ge v$. Otherwise integrate each state density above $-u/v$, obtaining $(v+u)(2bv\pm a(v-u))/(4bv^2)$. Propagate both likelihoods, stopping at four. Floor each correct terminal mass in $2^{-101}$ units. Error is below 64 units. Resolve overlapping contenders exactly.

All eight interior $q=3$ margins exceed $1381/10^{12}$, independently establishing necessity. Four [half-region](../half_four/README.md) witnesses also pass. The $7,7,6$ counts for $q=0,1,2$ are upper bounds. Three distinct $q=2$ winners were verified. Sharpness of the position cutoff remains open.

**Assembly.** [Ledger](obligations.tsv) ancestry passed. Combine necessary with suffices, retaining third and position7 for every tie. At $C\ge13/8$, [last-three](../positions/final_three.md) and [q2Late](../q2late/README.md) exclude informative exceptional endings at $q=2$. Use [fixed incumbent](strict_incumbent.md) and copier separately. Universal conclusions remain conditional on upstream replay closure.

[Shortlists and positions](selector.md) passed 8,989 rank cells. Both selectors passed 37 exhaustive scans including nine tied profiles. Half equality counts weak. Both fourth-forcing cuts at $q=4$ include equality. On overlapping uniform-tie branches,
$8M\ge4a_6+19a_5$ implies $8M>4a_6+2a_5+17a_4$.
For $C\ge13/8$ use [uniformTie](weak_ties.md) including equality in the latter bound. Dissent after three agreements leaves bias at least $M/2-a_6/4-a_5/8-a_4/16\ge a_4$. Below that ratio use [fixed-ratio dominance](two_strong.md).
