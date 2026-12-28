# Six-vote strongest third, independent tail review

**No unsound call found.** [Shared lower](../six_positions/bounds.cpp#L44) through five is *unstopped*. At $M=1/2$, normalized $(997,998,999,1000,996,1)/1000$, it returns $27741272/2^{26}$, exceeding the stopped six-vote score $(\rho-1/2)/M$ by $>0.00131$. Every five-vote use is protected.

* [six_positions](../six_positions/fifth.cpp#L29) has two abilities $\le3/8$. [half_second](../half_second/small.cpp#L14) caps the fifth at $1/2$, as do [seven_smallpair](../seven_smallpair/verify.cpp#L23) and its [probe](../seven_smallpair/bounds.cpp#L17). Unanimous fourth confirmation by the strongest leaves magnitude $\ge1/2$. The fifth copies there.
* [seven_deep](../seven_deep/verify.cpp#L58) deducts the possible missed gain. [Direct](../six_wtail/direct.cpp#L17) and [copy](../six_wtail/copy.cpp#L59) use lengths four and six only.

[Independent checker](six_tail_peer.py) integrates both state likelihoods, retaining paths beyond quota to isolate omitted gains. Checked 134 direct cases and 80 copier boxes. Confirmed 209 strict acceptances at enclosed profiles including 72 insertion and three fallback successes. Five wider boxes require subdivision. Exact live copying occurs at positions 4–6. Equality puts zero mass on dissent. A unanimous fourth vote suppresses both gains, a fourth tie suppresses neither. Appended zero contributes nothing.

At $S=2^{26}$, [dissent](../early_two/verify.cpp#L25) with $v<h$ has denominator at least $2S-\lceil(S-1)(2S-1)/S\rceil=2$. Products fit below $8S^2$. The [insertion estimate](../six_thirdw/gains.md#L20) rounds $th^2$ up before bounding its decreasing slope below. These tests supplement the [traversals](six_third_products.md).
