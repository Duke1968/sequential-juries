# Ordering the two strong voters before a strongest fourth

Normalize by $M=a_7$ and put $t=M^2$. Let $0<x\le1/2<z<y<1$ and $c,d,e\le1/2$.

**Theorem.** No maximizing order starts $(x,y,z,1,c,d,e)$. If $d>e$ then exchanging $y,z$ alone improves strictly.

**Proof.** Write $U=K(x/2,y)$, where $K(v,h)=(h+v)/(2+tv(h-v))$ on active ballots.

* For $z\ge U$ the [active comparison](active.md) proves the exchange with the original suffix.
* For $z\le U$ [sort the last pair](../suffix/README.md) without loss. The [copying comparison](copy.md) strictly beats this sorted list through six votes, with the second and third voters exchanged. Completing it with the remaining voter can only help.

Both arguments include equality. The proof uses exact polynomial coefficients and integer intervals. Run `sh n7/q4yz/run.sh` at the project root with SymPy available. [Independent diagnostics](check.py) integrate exact signal likelihoods, including $z=U$ and nearly equal $y,z$.

| Third ballot on agreement | Visits | Accepted | Depth | Fixed-point unit |
|---|---:|---:|---:|---:|
| [Active](active.cpp) | 216,759 | 107,867 | 27 | $2^{-24}$ |
| [Copy](copy.cpp) | 396,506 | 197,483 | 32 | $2^{-26}$ |

The traversals use closed boxes with shared midpoints and outward rounding. Overflow, unresolved boxes and arithmetic errors abort verification.
