# The third–fifth exchange changes sign

On $a=(13,14,25,32,97,99,100)/1000$ the [remaining table](README.md) contains $2346510$. Replacing that order by the conjectured $2356410$ **decreases** reliability, even with seven informative voters in both orders. Exact bounds give
$$
 \rho(2346510)-\rho(2356410)>34/10^7,\qquad
 B_7-B_6>38/10^7.
$$
The unique global optimum $3456210$ beats $2346510$ by more than $32/10^5$. Hence the example refutes the proposed exchange, while leaving the conjecture intact.

Holding all ratios fixed can reverse the same exchange. On $a=(6,8,9,10,15,17,20)/D$, set $\Delta=\rho(0146532)-\rho(0156432)$. Then
$$
 \Delta>38/10^6\quad(D=200),\qquad
 \Delta<-8/10^6\quad(D=40).
$$
At both scales each order has seven informative voters, $B_7-B_6>27/10^6$, and $2456310$ wins uniquely. In all three examples $2a_4=a_7$ and $a_7/a_6<13/8$. The strict score inequalities persist locally by continuity, including profiles with $2a_4<a_7$.

Run `python3 -B n7/sixty/reversal.py`. The [verifier](reversal.py) evaluates all 720 six-vote orders on the six strongest by joint likelihood, screens all 5,040 seven-vote orders by integer bounds, resolves contenders exactly and checks the stated comparisons by two likelihood evaluations and the gain identity.
