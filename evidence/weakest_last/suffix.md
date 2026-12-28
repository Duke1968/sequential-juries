# Why the final three reverse

The two leaders share the prefix 356784. Use $A=021$, $B=120$, $C=210$. These are the three possible suffixes with a decreasing final pair. [Direct integration](mechanism.py) compares all six without assuming that reduction.

Pair histories by sign reversal. A stopped history contributes no difference. At absolute bias at least $4/50$ all three remaining voters copy. Four pairs survive these tests. The 4–2 history $++-++-$ contributes zero to both displayed contrasts. The other three histories have tied counts.

Each entry is the floor of $10^{14}$ times the contribution to the **unconditional** difference, including the reflected history.

| First six ballots | $A-B$ | $A-C$ |
|---|---:|---:|
| $++---+$ | −55,641,267 | 8,624,223 |
| $+-+--+$ | 52,150,591 | −1,134,368 |
| $+--++-$ | 14,999,581 | −12,474 |

At the first tie the absolute bias is below $1/50$. The weakest ballot adds information there. At the other two ties it lies between $2/50$ and $4/50$. Both small voters would copy there, but the stronger of them can be useful after a dissent by rank 2. The same fixed suffix $A$ beats each alternative in aggregate. Only the [global enumeration](proof.md) excludes orders with other prefixes.
