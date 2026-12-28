# Excluding 2346510 above the half-ability threshold

Divide abilities by $M=a_7$ and suppose
$$
 0<e<d\le x\le1/2<y<z<c<1,\qquad 13c\ge8 .
$$
Then $(x,y,z,1,c,d,e)$ loses strictly to at least one of
$$
 (x,y,c,1,z,d,e),\qquad (x,z,c,1,y,d,e),\qquad (y,z,c,1,x,d,e).
$$
Thus among strictly ranked profiles with three weak voters in these panels, $2346510$ loses to at least one of $2356410,2456310,3456210$. The rival can depend on abilities and is fixed before voting.

The [proof](method.md) combines the earlier [third–fifth secants](../t4zc/README.md) with tightened probability and terminal bounds. It uses directed integer intervals. Run `sh n7/v3promote/run.sh` at the repository root, appending $i\ j\ 0$ for a single closed panel $i\le8x\le i+1$, $j\le8z\le j+1$. Additional mode 1 is outside this claim.

## Certified panels

All sixteen panels $0\le i\le3$, $4\le j\le7$ passed. The entries below sum all four $z$ panels at the indicated $x$ range. The full traversal used 65,889,504 visits and 32,944,760 accepted leaves.

| $i$ | Visits | Center | Direct | Third–fifth exchange | Depth |
|---:|---:|---:|---:|---:|---:|
| 0 | 212,794 | 52,232 | 34 | 54,133 | 28 |
| 1 | 2,863,900 | 518,000 | 61 | 913,891 | 32 |
| 2 | 12,145,974 | 1,622,658 | 27 | 4,450,304 | 35 |
| 3 | 50,666,836 | 3,584,572 | 3 | 21,748,845 | 44 |

[Exact diagnostics](check.py) used independent likelihood integrations for 248 profiles, including 48 with $z\approx c\approx0.72$ at small scale. They checked 744 secant lower bounds. Run `sh n7/v3promote/run.sh diagnostics` for these tests alone.
