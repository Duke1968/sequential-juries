# The weakest voter need not vote last

**Counterexample.** In the equal-prior Alpern–Chen model with independent signals of conditional densities $(1\pm a_i s)/2$, take

$$
(a_1,\ldots,a_9)=\frac1{50}(1,2,4,25,28,29,34,35,37).
$$

The two leading orders share the prefix $(4,6,7,8,9,5)$ in **one-based ranks**. Each probability shown is rounded down.

| Order | Zero-based word | Reliability |
|---|---|---:|
| Unique optimum | 356784021 | 0.780942864086276911 |
| Best with weakest last | 356784210 | 0.780942789312455385 |

The optimal suffix is $(1,3,2)$ instead of $(3,2,1)$. Their difference satisfies
$$
74773821525 < 10^{18}\Delta < 74773821526.
$$

[Proof](proof.md) uses exact rational comparisons and exhaustive enumeration. [Three tied histories](suffix.md) explain the reversal. The [independent check](independent/README.md) uses separate integer enclosures. The universal weakest-last assertion and the proposed 218-order rule both fail. The last pair still decreases in ability. The other three proposed properties hold for this winner.

## Reproduce

From this directory, Python 3 with the standard library suffices.

~~~sh
python3 -B verify.py
python3 -B mechanism.py
python3 -B verify.py --all --both
python3 -B independent/check.py
~~~

The first command alone disproves the conjecture by exhausting the 40,320 weakest-last orders. The last two certify uniqueness over all 362,880 words on both profiles. The [records](evidence/) distinguish the runs.
