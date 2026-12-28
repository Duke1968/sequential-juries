# Exact evaluation of one order by folding posterior thresholds

For the zero-scale model, the score of one fixed order of \(n\) voters and its **right derivative in any prescribed direction** are computable in \(O(n^5)\) rational arithmetic operations using \(O(n^3)\) rational storage. Each suffix of length \(m\) has at most \(m\) interior breakpoints shared by all live tallies. This includes thresholds reached exactly. Optimizing over permutations is a separate problem.

## Common partition

Use posterior magnitude \(x\) and count \(y\) of votes for the current favorite after \(k\) ballots. At a stop or the end return \(x\). For ability \(a>0\), let \(P\) and \(N\) denote the next continuation functions for \(y+1\) and \(k-y+1\) votes for the next favorite, respectively. For \(x\ge a\) the value is \(P(x)\). For \(x<a\) it is
\[
 \frac{a+x}{2a}P\!\left(\frac{a+x}2\right)
 +\frac{a-x}{2a}N\!\left(\frac{a-x}2\right).
\]
This joins continuously at equality. If \(C\) is a set of positive child knots valid for all tallies, the following set, omitting zero, suffices for the parent.
\[
 \{a\}\ \cup\ \{b\in C:b>a\}\ \cup\ \{|2b-a|:b\in C,\ b\le a\}.
\]
Indeed, the confirmation and dissent maps cover opposite halves of \([0,a]\). Each child knot has **one** preimage in the applicable parent branch. A copy inherits only knots beyond \(a\). In particular, going back one voter increases the number by at most one. Induction from the terminal linear function proves the degree bound \(m+1\) on every parent piece.

The knot-count argument also holds at positive common scale, replacing the absolute-value formula by the inverse of the appropriate monotone branch. Interior posteriors lie in the same disjoint half intervals there. Only the zero-scale polynomial evaluation is asserted here.

## Integer arithmetic and one-sided derivatives

Use integer abilities \(A_i\) in units \(1/D\), and posterior coordinate \(X=Dx\). Store the value in these units as a polynomial numerator with common denominator \(d_m\), where \(d_0=1\) and
\[
 d_m=2^{m+1} A_i d_{m-1}.
\]
A copied numerator is multiplied by \(2^{m+1}A_i\). For an active voter, the contribution of a child monomial \(cX^j\) to the parent numerator is
\[
 c\,2^{m-j}(A_i\pm X)^{j+1}.
\]
A stopped child uses \(d_{m-1}X\). Thus each piece takes \(O(m^2)\) integer operations by the binomial theorem. There are \(O(n)\) layers, \(O(n)\) live tallies per layer and \(O(n)\) common pieces. Only neighboring layers are needed. Numerators and denominators have polynomial bit length. For example, the coefficient one-norm at each step increases by at most a factor \(2^{m+2}(1+\max_i A_i)^{m+1}\), allowing the same bound for the denominator.

For the directional derivative use \(A_i+\varepsilon b_i\), with \(\varepsilon>0\) sufficiently small and fixed integers \(b_i\). **Every knot is affine in this parameter** on a sufficiently small right neighborhood, because only finitely many comparisons, additions and absolute values occur. Using lexicographic pairs for the knot order and piece midpoints handles even knots that coincide at zero and split immediately to the right. A persistent equality is a copy, and duplicate knots are merged. Differentiate the integer coefficient recurrence with product rules, tracking constants and first-order coefficients, then use the quotient rule at \(X=0\). There is no need to differentiate the knot locations inside a polynomial since \(X\) is a free coordinate during the recursion. This argument does not assume the existence of a two-sided derivative at a threshold.

## Checks

Run `../../../.venv/bin/python3 -B exact.py` here after the project gate. The exact program returns the normalized score and \(D\) times its derivative with respect to \(\varepsilon\). It compares against a separate forward recursion on 140 rational directional tests over sizes 3, 5, 7, 9 and 11, including repeated abilities. It also evaluates the zero-scale 27-voter profile
\[
 (36,47,89,165,250,250,256^{\times9},250,36^{\times11})/256 .
\]
The position-15 directional derivative beats every other 256-unit position by at least \(0.0004081266696\) per unit normalized ability. Moving the first voter to the end costs \(0.0000012008700\) in score. These are individual exact comparisons, independent of the separate global-optimality enumeration for 27 voters.

The exploratory C++ evaluator uses direct recursion for a prefix, then the common polynomial partition on the suffix and a reverse propagation of moments for gradients. Only the Python integer calculation supplies the exact comparisons above.
