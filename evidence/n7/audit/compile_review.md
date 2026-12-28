# Compiler diagnostics

[Apple Clang 17](compile_review.py) checked 375 original compilations including macros and trapping arithmetic. [All 39 sites](compile_checks.py) account for 75 warnings in 41 compilations. Bounds below concern actual proof calls, including equality. Syntax diagnostics cannot establish arithmetic safety alone.

| Sites | Justification |
|---|---|
| Command selectors | Seventeen optional conversions unreachable. In seven_twohigh/top the default lower bound is zero. |
| five_positions/fifth | Uncalled use_fifth in five_third. Direct main returns implicitly. |
| five_inc | $n=64$, $0\le l<h\le3S/4$, hence indices 0–47. |
| five_positions/transport | Four nodes plus three gaps. At most 14 endpoints, 27 atoms and gaps, 30 stack slots. |
| half_middle, low_b_below, low_b_close, r4first | Step at least 167 gives $n<101000$. Positive gaps imply $h<n$. Lower guard explicit except low_b_below where $\lfloor.53S\rfloor-\lfloor.08S\rfloor-7S/16=209715$. Secondary index in $[0,n]$ by lower bound and clipping, including sentinel. |
| r4last, v3late | $n\le32769,2049$ respectively by refinement caps. Tree children below $2n$. |
| seven_smallpair | $4K-j\ge2$, $Y\ge0$, hence $0\le n\le i<32$. |
| v3reverse | Split stays in 0–5. |
| six_late/fifth | Nonnegative posteriors. $0\le i<h\le7n/8\le448$. Two initialized overlapping blocks cover the query, nonzero count, exponent at most eight. |

[Parser repair](repair_joint.py) checks the long before conversion. Previously $2^{32}$ selected chart zero. All fourteen individual charts and their joint transcript matched. The [evidence reader](compiler_evidence.py) also checks 134,106 block queries and 23,120 prefix indices.
