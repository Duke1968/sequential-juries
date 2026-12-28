# Exact witnesses and replay

Run `sh n7/r4small/run.sh` for the local interval comparisons and [rational checks](check.py). The [full driver](../run.sh) includes the prerequisite proofs.

* At $(185,186,187,500,811,812,1000)/100000$, $2456310$ wins uniquely and $B_7-B_6>11/10^7$ by comparison with all 720 six-lists.
* At $(1,2,3,12,18,24,32)/64$, $3456210$ maximizes and beats $2456310$ by more than $1/1000$. Every maximizing order opens $3456$. Thus no single order suffices on the [union](README.md).
* At $(1,2500,9700,10000,500100,999900,1000000)/10^7$, $0246531$ beats $0346521$ by more than $66/10^9$. Exchanging second and sixth can therefore hurt even with an increasing opening. The direct rival $3456210$ maximizes and improves on $0246531$ by more than $55/10^5$.

The checks enumerate all 5,040 orders at 81 rational profiles, including 46 with ties and 21 in the two-score region. They use fixed-point elimination followed by exact fractions and an independent likelihood recursion on every winner. Threshold cases include $H=13/16$, $w=2/3$, $L=3/16$, $L=9/64$ and $2a_4=M$. These tests supplement the interval proof.
