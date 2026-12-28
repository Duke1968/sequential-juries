# Regional ties and strictness

**All maximizers for $q\le1$ belong to the seven. For $q=2$ every maximizer is $F10$ or $F01$**, with $F\in\{34562,24563,23564,34652,35642,45632\}$.

Use [strictIncumbent](strict_incumbent.md) for seven informative votes. Otherwise [defer copiers](copier_transfer.md). At least $7-q$ votes are informative. Indeed [rank separation](six_ranks.md) and alternating dissent keep every ability above half active along one live path, so a missing high voter would add strictly. The informative sequence is [F](../five_last/README.md) or [F1](../six_positions/seven.md). The reversed $346512$ requires inactive fifth, excluding $34651$ as a five-vote prefix here.

Consider the first copier after $j>0$ informative votes. Suppressing any positive gain contradicts optimality.

* $j=1,2,4$. On $++-+$ the copy adds a plus, deciding before fifth. Third exceeds second, permitting dissent. Successive dissents leave magnitude below half, so fifth would observe.
* $j=3$. Third strongest violates [thirdLow](third_low.md) with weak fourth. Otherwise unanimity suppresses the strongest.
* $j=5,\ q=1$. Alternation $+-+-+$ suppresses an active sixth.

**Exact reversal seam.** Fix $(a_2,\ldots,a_7)=(5,52,60,62,65,100)/120$, $0<a_1\le4/120$. The minimum positive trailer bias after $34562$ is
$r=13834860116668112812/470548730919511917227$.
Every live bias lies outside $(-a_2,r)$, and $K(r,a_2)>4/120$. Hence $3456210$ stays constant. It wins uniquely at the upper endpoint. Competing $10$ scores decrease weakly as $a_1$ decreases by the last-vote gain formula. By [pair strictness](suffix_base.md), exactly $3456201$ joins it iff $a_1\le r$.

| [Checks](region_peer.py) | Finding |
|---|---|
| Nine unrestricted scans | First three theorem orders each indispensable separately for $q=0,1,2$. For $q=2$ all witnesses have $C=3/2$. |
| [Small four](../r4small/checks.md) | Three witnesses verified, including $B_7-B_6>11/10^7$. |
| [Scale changes](../adversarial/README.md) | Frozen driver regenerated identical CSV. Independent [enclosures](sharp_regions.py) prove all 13 margins. [Continuity](observation7.md) forces five intervening ties. |
| [Compact selector](../core/pair_rule.py#L50) | Pair plus position7, thirdLow, twoHighTop and thresholdPrefix. Prefix limits $2\cdot6\cdot5\cdot4=240$ certified, $7\cdot6\cdot5\cdot4=840$ unrestricted. |
