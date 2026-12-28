# Four strict winners with the same three strongest abilities

**Theorem.** At \(C=13/8\), each of the four orders below is uniquely
optimal for some strict profile with
\((a_5,a_6,a_7)=(79,80,130)/240\). Hence a fixed family containing
a maximizer for every such profile must include all four.

Use zero-based ranks. Set \((a_1,a_2,a_3,a_4)=v/240\). Each row
gives the unique winner \(w\), unique runner-up \(s\), and the integer
\(N\) with \(N<10^{18}\Delta<N+1\), where the exact global margin is
\(\Delta=\rho(w)-\rho(s)=\min_{\pi\ne w}[\rho(w)-\rho(\pi)]\).

| \(v\) | \(w\) | \(s\) | \(N\) |
|---|---|---|---:|
| \((33,51,54,59)\) | 3456210 | 3456120 | 57,647,097,240,939 |
| \((42,43,44,45)\) | 3456120 | 3456210 | 1,792,553,547,411 |
| \((28,48,54,70)\) | 2456310 | 2546310 | 80,675,650,964,425 |
| \((54,56,57,77)\) | 2356410 | 2456310 | 13,769,510,170,816 |

**Exact finite proof.** Run **python3 -B n7/four_close/witnesses.py**.
The [verifier](witnesses.py) enumerates the full permutation set, sharing
only computations on identical prefixes. By first-vote symmetry the
initial correctness is \(1/2+a_{j+1}/4\) for first digit \(j\).
On every live history of mass \(m\) and absolute bias \(u\), a ballot of
ability \(b\) adds \(m(b-u)_+^2/(4b)\). The [recursion](../core/exact.py)
retains rational masses, biases and gains, stopping at four votes. The
verifier checks all 5,040 scores per profile, verifies strict first and
second place, and independently recomputes both leaders by state likelihoods.

The function **witness_gaps()** returns the four exact rational margins.
**gaps_against_all(v, w)** returns the exact difference for every order.
The third runner-up begins with \(25\), so a comparison confined to
the proposed winning family would overstate that margin.
