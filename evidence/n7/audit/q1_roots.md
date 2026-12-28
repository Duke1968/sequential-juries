# One weak voter, legacy roots

[Exchange premises](q1_exchange.md) are for fully informative words. [Checker](q1_roots.py) reconstructs the 400 words, all three cuts and the active polynomial.

* **[q1down](../q1down/verify.cpp#L6).** $x>y$, $e\le1/2<d$. [Third](third_cut.md) discards $\max(x,w,c,d)\le2/3$. [Third-inc](thirdinc.md) excludes $x\ge2/3,w\ge7/8$ including equality. On grid $S=2^{26}$ use floor for the former and retain $\lceil2S/3\rceil$ when clipping $x$. Only $(6,7),(7,7)$ exit before counting the root. Full01 has 11,908,195 visits, 5,951,701 accepted leaves and $N+14-2L=4807$ discarded children. [Fourth copying](../q2open/old.hpp#L13) propagates all later gains. Freezing is disabled.
* **[q1four](../q1four/verify.cpp#L49).** For signed prior $v=\pm j$ set $A=a+v,D=2+Tv(a-v)$, $B_\pm=2D^2+TA(\pm bD-A)$. Two active votes contribute $A(bD\pm A)^3/(16abB_\pm)$ per path. Independent homogenization gives 2,250 positive, 144 zero coefficients. [Active exchange](../v3front/active.cpp) includes agreement equality by continuity. Mode 1 integrates the first–last gradient only inside the common hull. Full01 passed 11,788,276 visits and both auxiliary records.
* **[q1open](../q1open/verify.cpp#L48).** Four eighths per ordering of $c,d$. [Centers](centered.md) retain fixed voter identities. Reversal uses $tx^2$ before rescaling. Nonnegative endpoints transfer outward to $2^{24}$. Signed overflow traps and depth guards abort. Here and in q1four both extreme vectors satisfy the trimmed order, so $2L=N+1$ per root.

Full01 q1open replay pending at review. Run `.venv/bin/python3 -B n7/audit/q1_roots.py --replay tmp/n7/independent_audit/full01` to reconcile all three logs.
