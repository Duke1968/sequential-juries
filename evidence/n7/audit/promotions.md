# Promotions with the strongest fourth

[Independent checker](promotions.py) verifies 33 symbolic identities, 32 stopping patterns and 120 center sorts. Run `.venv/bin/python3 -B n7/audit/promotions.py`.

**Ranks and cuts.** Conditional on [the preceding reductions](../EIGHT_ORDERS.md#L36), $x<y<z$, $e<d<c$. The sixth promotion removes 4+1 words. After excluding $x<e$, the fifth promotion removes 3+3. Contractions preserve all admissible ranks. Shared midpoint cuts cover both sides.

**[Sixth](../pushsix7/verify.cpp#L9).** Monotonicity gives agreement magnitude $[4/11,3z/4]$ and split $[1/8,4/9]$. For $p\ge5/8$, $p/16-(1-p)13/128\ge1/1024$. Lines 17–32 integrate $\partial_3-\partial_6$ over the joint hull or subtract centered adverse variations with exchanged gradients. No ranked suffix assumption enters that integration.

**[Fifth](../v3promote/secant.hpp#L47).** Through four use $1+\mathbb E v_3^2$. A copied fifth precludes later gain. Clipping both inputs adds secant $-1$ to the hull. For endpoint fractions $A,B$, the gain secant exceeds or equals
$(A+B)\min(0,-1-\dot v)+AB$ by differencing squares. Its derivative along the segment is $w^2-2(1+\dot v)w$ with $w$ between endpoint fractions. Only sign $-m$ at six permits seven. The [terminal AM–GM estimate](../v3promote/method.md#L33) extends since $D(1-kL(1-2iu))\ge2(1-L)$ and $A\ge(1-L)/2$. Ratio cuts include $e/d=1$.

**[Centered rivals](../pushfive7/combined.cpp#L8).** Each permutation stays fixed. [Scatter](../q1four/verify.cpp#L10) restores derivatives including scale at index 3. [Moment recursion](../u7xy/verify.cpp#L7) handles third copies. [Tail](../u3weak/verify.cpp#L18) hulls active and copying branches, including $e>z$ in the sixth promotion. Continuity justifies integration across switches.

[Arithmetic](../t4zc/verify.cpp#L4) uses outward signed quotient endpoints at $2^{-26}$. Apple Clang 17 `-O3 -ftrapv -S -emit-llvm` produced 296, 340 and 1054 checked i64 products for sixth, low fifth and high fifth. All plain i64 products restored division remainders. Central 16+10+8 traversals and preceding rank exclusions remain separate dependencies.
