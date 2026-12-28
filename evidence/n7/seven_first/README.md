# The strongest voter cannot open a seven-voter optimum

**Theorem.** For $0<a_1<\cdots<a_7<1$, every order starting with $a_7$ is strictly suboptimal. The proof uses integer intervals.

**Proof.** Divide by $M=a_7$ and write $(1,x,z,w,c,d,e)$, $t=M^2$. A [copier](../six_positions/transfer.md) would put the strongest third or fourth in any optimum. Hence each voter uses a signal on some live history. In particular $x>1/2$, $z>K(-1/2,x)$, and the [last pair](../suffix/README.md#two-consecutive-votes-against-the-leader) satisfies $d>e$ since the sixth vote is informative. Also $\max(x,z,w,c,d)>8/9$ by the [ratio theorem](../early_lower/first.md).

The [certificate](coverage.md) proves strict improvement by one of two comparisons.

* Compare the original to a fixed order stopped at four, five or six observations. Appending omitted voters cannot reduce correctness.
* For $z\ge3/4$ also exchange the first pair. Bound the gain through [three](three.md) or [four](four.md) votes and propagate the [remaining changes](paths.md) through stopping.

Both comparisons are needed in this argument. At physical abilities $(1000,991,262,275,314,672,270)/11000$ in voting order, all seven are informative and reversing the opening loses over $0.000015337$. ADO gains over $0.001911$. Conversely [another strongest-first order](../sorted_three/obstruction.md) beats every six-voter truncation.

Run `sh n7/seven_first/run.sh` from the project root. The [likelihood checks](check.py) exercise 384 rational profiles independently of the cover.
