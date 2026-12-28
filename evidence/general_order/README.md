# The position of the strongest voter

[Sections 2 and 7](https://github.com/Duke1968/sequential-juries/releases/download/v3.0.1/main.pdf) prove the pair comparison, insertion inequality and exact characterization when the strongest ability is at least three times the second highest.

Delete the strongest voter from an optimal order. Let $s$ be the latest time at which either side can first receive $k$ votes in that remaining order. The strongest voter must appear by $s+1$, even for tied optima. In the large-gap regime the strongest voter occupies position $k+1$. Under the additional gaps of Theorem 7.5 the leading block is uniquely ordered and all $k!$ suffixes tie.

Run the optional checks in this directory with Python and SymPy.

~~~sh
python3 -B verify.py
python3 -B check_final_pair.py
~~~

The first script checks identities, examples and insertion inequalities. The second enumerates all orders of selected five- and seven-juror examples. The main proofs apply to arbitrary odd jury sizes.
