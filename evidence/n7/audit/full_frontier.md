# Six ties uniform in the four smallest abilities and scale

**Finding.** [The frontier](../frontier/README.md) is sharp for every fixed \(C=a_7/p>1,\ h=a_5/p\), \(p=a_6\). All six completions of \(3456\) and no other orders win for every such profile exactly when \(8C\ge4+19h\). The proof is analytic. The older [fixed-fifth frontier](older_frontier.md) supplies \(C\ge2\). For \(1<C<2\), the only separate position exclusion needed is [late_five](older_late.md) when \(C\ge8/5\) and the strongest is fifth or later. The remaining inputs are [observation](observation7.md), [moment](moment.md) and [suffix](suffix_base.md). This route is independent of the four-order and eight-order conclusions.

**Necessity, lines 3–9.** Take lower normalized abilities \(h-4p,\ldots,h-p\) with \(0<p<\min(h/4,1/C)\) tending to zero. On \(+++-\) the posterior favors the trailer at limiting magnitude \(k=C/2-1/4-3h/16>0\). Under strict failure of the inequality \(k<h\), hence a confirming fifth vote by rank 2 leaves magnitude tending to \((h+k)/2<h\). This positive-mass path leaves the trailer one ballot behind. For sufficiently small \(p\) its signed bias lies strictly between the negative of rank 1's ability and rank 0's ability. Last-pair sorting strictly improves \(3456201\) to \(3456210\), with no other history losing. This disproves the uniform guarantee.

## Controls for sufficiency

Use normalized units, \(t=p^2,\ H=(8C-4)/19\ge h,\ \alpha=3/4\). In what follows \(1<C<2\). In particular \(3H<C\). Use unrestricted observation only for an upper bound. Four unanimous votes occur with probability at least \(1/8\). On this event all later gains, each scaled as \(C(b-v)_+^2/b\), are absent in the stopped value. The scores are in the manuscript's \(W\) units.

* **Lines 13–24.** At input square \(s<B\),
\[
 J_B=s+(B-s)(1-ts)^2/[4(1-ts)-t^2s(B-s)].
\]
The increment is at most \((B-s)/4\). The slope in \(s\) for \(B\le1\) is at least its value at zero, \((3-tB+t^2B^2/4)/4\ge\beta\ge9/16\), also across copying by convexity. The sorted \(y,h,1\) uses only active observations, giving \(F\ge(1+\beta h^2+\beta^2 y^2)/4\). Iterating \((B-s)_+\le B(1-s/h^2)\) for weak votes gives the product upper bound in units of \(h^2\). Iterating the magnitude bound \((h+v)/2\) gives \((1-2^{-k})h\).
* **Unit before strongest by fourth, lines 28–32.** Prior to \(C\), placing the unit last among predecessors yields the bound \(v\le(1+3h/4)/2\), since any active later weak ballot has output \(\le h\) and \(h<4/5\). Dissent by \(C\) leaves at least \((C-v)/2\ge h\) and confirmation at least \(C/2\). Copying includes equality. The score equals the moment of the first voters. Prepending a remaining weak voter \(b\) improves that moment by at least \(\beta^j b^2/4>0\) for \(j<3\) predecessors by Jensen and the positive slopes. For exactly three, strict sorting followed by raising sorted abilities, largest first, gives the unique optimal prefix \(3456\). All its suffixes copy.
* **Unit before strongest at fifth or later, lines 34–49.** After the late_five exclusion take \(C<8/5\), hence \(h<1/2\). With \(k,\ell,m\) as there, only dissent by the unit can allow intervening gains. Probability \(\le q\) and magnitude \(\ge q\) give moment cost \((1-\alpha^\ell)q(h^2-q^2)_+\), at most \((1-\alpha^\ell)h^2/5\) since \(\max q(h^2-q^2)_+=2h^3/(3\sqrt3)\) on \(q\ge0\). Before \(C\), \(v\le(1+h)/2\), so \(z=(C-v)/(2h)\ge15/16\). At most two votes remain. For \(z<1\) the respective normalized gain bounds \(z(1-z)^2\) and \(z(1-z)(3-z)^2/8\) follow by multiplying the one- and two-voter bounds in [late:52–69](../late/README.md) by the dissent weight \(\le4zh\). The latter uses the physical last-pair estimate with ability cap \(ph\), independent of \(C\ge2\). Both bounds decrease here and vanish at copying. The checker exhausts all \(k+\ell+m=5,\ m\le2\). The excess over \(F\) is at most \(1767h^2/4096\), strictly below the lost \(C\) gain \((15h/8)^2/8\).

## Strongest before unit

**Lines 53–76.** Given prior magnitude \(v\le mH,\ m=1-2^{-k}\), the output \(z\) from \(C\) is at least \((C-H)/2\ge H\). Intervening weak voters copy. Through the unit the unrestricted score is bounded by \(C+CJ_{C^2}(v^2)-C^2\) using \(2z\le1+z^2\) for copying. For \(s=v^2,\ 1\le B\le C^2\),
\[
 4\partial_B J_B=(1-ts)\left[1-\frac{t^2s(B-s)}{4(1-ts)}\right]^{-2}\le1,
\]
since \(tB<1\) bounds the subtracted ratio by \(ts/4\), and \((1-ts/4)^2\ge1-ts\). This proves the needed [twostrong](../twostrong/README.md) derivative directly. Integrating gives loss against \(J_1(v^2)\) at least \(d[C(3-C)/4-J_1(v^2)]\), \(d=C-1\). Using \(C(3-C)\ge2,\ J_1\le1/4+\alpha v^2\) yields (1).

For \(k\ge4\), take \(C<8/5\) as before. The loss (1) is positive. At most one weak vote remains after the unit, gaining at most \(Cq(h-q)_+^2/h\le4Ch^2/27\) with \(q=(1-z)/2\) on active dissent. Unanimity costs \((C-h)^2/8\). Since \(C/h\ge38/11\), the checker verifies that this outweighs both the moment excess and the residual.

For \(k\le3\), a unit confirmation leaves magnitude at least \(z\ge H\). On dissent use probability \(\le Hr\), output \(\ge Hr,\ r=(1-z)/(2H)\). Add weak observations as needed for a total of \(5-k\) after the unit and raise abilities to \(H\). At magnitude \(Hr<H\), the remaining gain is bounded by \(H(1-r)[2-\lambda(1+r)]/4\), \(\lambda=\alpha^{4-k}\), using the product estimate on all but the last vote. This decreases with \(r\). Multiplication gives (2). At \(z\ge1\) or \(r\ge1\) the residual is zero.

**Small \(d\), lines 80–96.** The given lower bound on \(r\) equals \((1-d-mH)/(4H)\) using \(19H=4+8d\). For \(k\le2\), \(\lambda\le2/3\), so \(r[2-\lambda(1+r)]\) increases to \(2(1-\lambda)\) on \([0,1]\). The positive-part bound in line 87 worsens as \(d\) increases because \(CH\) increases and \(H/d\) decreases. Substitution at \(3/20\) gives strictly more than \(1/250\) for each \(k\), while \(\mathbb EJ_1\le F\) by insertion and sorting. For \(k=3\) the factor peaks at \(25/48\). Unanimity costs at least \(C[1-(C+7H/8)/2]^2/8\) at the unit, and replacing \(C\) outside the square by one weakens that bound. The checker independently interpolates the resulting cubic. Its quadratic and cubic coefficients are \(-6025/17328,-583/2166\) and its endpoint values \(983/138624,31493/34656000\) are positive. Concavity covers the entire interval.

**Larger \(d\), lines 98–137.** Now \(\beta>.59=B_0\). For \(k=2,3\) at most one preceding weak voter exceeds \(y\). After subtracting the lower bound on \(F\), the derivative of the product bound in \(y^2\) is at least \(((k-1)\alpha^{k-1}-B_0^2)/4>0\). Set \(y=h\), then \(h=H\) since the coefficient is positive. For \(k=0,1\) omit the unused terms to get line 102 directly.

Conditional on the actual input \(v\) to \(C\), zeroing the scale from \(C\) onward increases the unrestricted bound. Indeed the magnitudes at positive scale lie between the zero-scale endpoints with the same mean. Apply the chord inequality backward to convex continuations, taking the continuous limit at zero. The two outputs \((C\pm v)/2\) still force intervening copies. Multiplying unit gain plus residual by the corresponding probabilities \((C\pm v)/(2C)\) gives line 114. Here \(r\le1\) since \(u/H\) decreases from \(C=23/20\) and \(v\le7H/8\), with \(u=1-C/2\). Replacing \(f_k\) by \(f_3\) costs at most \(.73(\alpha-\lambda)H^2\). For \(C\le15/8\) use \(r(1-r^2)\le2/(3\sqrt3)\), otherwise \(r\le3/11\). All four combined moment coefficients are below \(11/32\).

For \(x\ge0\) expansion gives \(f_3(x)=5Hx/8+x^2/2+3x^3/(32H)\). With both signs active the weighted value is even in \(v\), with negative quartic coefficient \(-3/(256H)\). Dropping that term gives an affine bound in \(v^2\), so use the two endpoint prices at \(0,V^2\), \(V=7H/8\). If only one sign is active, \(V\ge2u\) implies \(C\ge83/52\) and \(x=u+v/2\le21/52\). Then \(((1-x)f_3)'(x)\ge(1-2x)f_3'(x)\ge0\), giving the third price at \(v=V\). Both representations agree at \(v=2u\).

For each price \(E\), \(H(N-E)\) is a polynomial of degree at most four since \(H\) clears the sole denominator and \(H,u,V\) are affine. [full_frontier.py](full_frontier.py) builds the polynomial in the manuscript's \(w\) variable from five exact values by Newton differences, starting with the unexpanded residual. It checks the coefficient of \(v^2\) and the quartic sign independently. The actual integer floors of the 15 scaled coefficients are

| Price | \(1\) | \(w\) | \(w^2\) | \(w^3\) | \(w^4\) |
|---|---:|---:|---:|---:|---:|
| Both, constant | 179 | 3250 | 9799 | 13101 | 7129 |
| Both, endpoint | 370 | 4264 | 11240 | 12931 | 6114 |
| One sign | 2437 | 11712 | 16635 | 7337 | 256 |

All manuscript lower bounds hold. Positive constants include \(C=23/20\), and positive leading coefficients recover \(C=2\) by continuity. Thus every reversed order loses strictly.

## Selector and replay

[select_order.py:450–468](../core/select_order.py) cannot take the earlier two-weak shortcut since \(2h<C\). Its joint condition uses strict failure of the frontier. For \(1<C<2\) the next branch returns all six or ADO alone at equality or above. [frontier/check.py:11–48](../frontier/check.py) verifies the scalar bounds and transformed polynomial coefficients directly with exact arithmetic. Lines 50–73 cover nine ratios, two scales, and two weak-rank spacings, followed by nine strict losses immediately outside the boundary. Under [exact.py:13–38,51–63](../core/exact.py) at most \(1+1+2+4+7+10+10=35\) increments are floored after reflection, so the maximum noncandidate floor plus 35 suffices to exclude every rival.

    .venv/bin/python3 -B n7/audit/full_frontier.py --full --replay tmp/n7/independent_audit/pyextra01

[PASS] The independent checker integrates exact signal tails for all six scores and all nine failures. Its separate prefix search floors only terminal correct-state probabilities at 160 fractional bits. Conditional on an initial positive vote, the live binary tree has at most 34 branching nodes, hence at most 35 leaves. Copies can only reduce this number. The search checked all 5,040 orders in each of 36 boundary profiles and certified more than 35 units of separation at the original 135-bit scale. It also checked the fresh central driver, source identifier, log hashes and evidence. The finite scans are diagnostics. No local proof obligation remains.
