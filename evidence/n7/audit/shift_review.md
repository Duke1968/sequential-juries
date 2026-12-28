# Shift arithmetic

[Source screen](shift_review.py) targets all 357 local inputs to the 375 scheduled C++ builds in the frozen archive. It covers literal source expressions. Sign conversions, macro expansion, implicit unsigned library indices and overflow require the [other compiler checks](compile_review.md) and the individual arguments. The new chart parsing statements introduce no shift.

* All 59 constant shifts use a positive one. Signed 64-bit shifts have counts at most 58. The other counts are at most 26. The 128 stream lines include three continuations in two probes.
* late_close and late_lower count bits of $m=0,\ldots,7$ and $0,\ldots,15$. The late_dp increment uses $32\cdot2^j$ with $0\le j\le4$.
* q2sixhigh and q3mid use 6 and 9. r4last reaches $9+d\le15$. v3late reaches $7+d\le11$. The positive grid steps cannot vanish.
* six_all starts at $i=1$, recurses by one and returns before shifting at six. In six_late/fifth the loop reaches at most the test $k=9$. A nonempty query of length at most 448 on the target with 32-bit unsigned integers makes the leading-zero count well defined and gives $0\le k\le8$.
* u3weak and u7xy extract one of three roles from a nonnegative mode below twelve. The probe constructs its mode from two bits and four times the role.
