# Decreasing opening with strongest third

[Driver](../seven_thirdinc/verify.cpp) 72–147. Last-pair [sorting](../suffix/README.md) gives $e<d$ and [spacing](../suffix_all/README.md#L15) gives $15e<7c+8d$ when $c<e$. Contractions retain boundaries. Each tail has 60 words and four $c$ charts. Chart 10 splits at $r=3/4$, then $x=13981013/2^{24}$ above it. Four closed sixteenths complete coverage. [q0down](../q0down/verify.cpp#L42) skips two panels, clipping outward.

**Exchange, lines 5–44.** Informativeness forces $1/2<r<1$. For old/new agreement probabilities $A,B$ and squared-moment function $H$ the change equals
$$
B\Delta H_++(1-A)\Delta H_--(A-B)[H(u_+^2)-H(v_-^2)] .
$$
Here $A\ge B$, $u_+\ge x/2\ge v_-$, $H'$ increases since $T$ increases and $k$ decreases. Tangents and [the moment bound](../six_fourinc/moment.md) therefore yield [G](../seven_thirdinc/secants.md#L19). Subtract the copying correction.

[Recursion](../seven_first/high.cpp#L35) 35–65. For $m\le Jv$, confirmation increases magnitude and dissent preserves the bound since $vD_-^2/(4h)\le1$. Probability slope times mass is at most $3J/4$, even crossing $u<h<v$ since $v(h-u)\le h(v-u)$. [Clipping](../six_front/verify.cpp#L39) includes slopes 1 and 0. Intersect both product-rule expansions. Margins $m+1,1-m$ stop exactly at quota four.

**Direct, lines 48–70.** Use monotonicity at $e'=\min(e_H,d)$. [Observation convexity](../opening/README.md#L46) and fixed-mean contraction as scale increases justify [unstopped bounds](../early_two/verify.cpp#L94). Convexity bounds slope by the eventual $1/2$. [Loss](../seven_deep/verify.cpp#L30) subtracts at first stop. Independently sorted endpoints enclose [rival prefixes](../six_positions/bounds.cpp#L29). Every acceptance is strict.

**Arithmetic.** [Signed floor and ceiling](../five_positions/fifth.cpp#L10) use positive denominators. Direct lifting multiplies by four exactly. Near-zero divisors require `-ftrapv`. Apple Clang 17 optimized LLVM for `Weighted::go` showed 125 checked products and 77 trap sites. 32 plain products restore scaled quotients.

[Independent checks](thirdinc.py) passed 17 identities and rank/domain tests. [Open01 reconciliation](deferred.tsv) confirms all 17 traversals, including six chart 10 pieces, with 388,260,547 visits and 194,127,433 accepted leaves. The two q0down products deferred to this argument have $x\ge3/4>2/3$ and $w\ge7/8$.
