# Finite coverage

Set $k=12i+3j+s$ for $0\le i<8,\ 0\le j<4,\ 0\le s<3$. Chart $k$ uses
$$
 x\in[i/8,(i+1)/8],\quad r\in[1/2,1],\quad z\in[j/4,(j+1)/4],\quad
 0\le t\le1.
$$
Start $c,d,e$ in $[0,1/2]$ for $i<6$ and $[0,5/8]$ otherwise. Sectors $s=0,1,2$ respectively impose $e\le d\le c,\ e\le c\le d,\ c\le e\le d$. Use outward weak forms of the [necessary conditions](README.md), optionally tightening the largest remaining lower endpoint by the copying cutoff when $x_U\le1/2$. For the ratio test, if only one of $x,z,c,d$ can reach $8/13$, raise its lower endpoint to the floor of $8/13$.

The [verifier](verify.cpp) tries the [direct comparisons](direct.md), including the cancellation test at $x_U\le1/4$, then the [exchange](exchange.md) if $x_L\ge1/128$. Otherwise bisect the longest weighted side of $(x,r,z,c,d,e,t)$ using $(5,5,5,3,3,2,2)$ and a shared midpoint. Use outward rounding at $2^{24}$ for exchange and $2^{26}$ for direct bounds, signed overflow traps and fatal depth or visit guards.

| $i$ | Nonempty visits | Depth | Exchange | Direct |
|---|---:|---:|---:|---:|
| 0 | 232,238 | 25 | 4 | 116,118 |
| 1 | 9,148,880 | 34 | 1,131,720 | 3,442,723 |
| 2 | 29,372,800 | 34 | 9,689,480 | 4,996,923 |
| 3 | 2,740,370 | 28 | 1,360,990 | 9,198 |
| 4 | 512,192 | 23 | 254,866 | 1,236 |
| 5 | 236,376 | 23 | 117,954 | 240 |
| 6 | 3,783,907 | 31 | 1,434,634 | 456,710 |
| 7 | 2,089,034 | 30 | 822,882 | 220,419 |
| all | 48,115,797 | 34 | 14,812,530 | 9,243,567 |

Chart 96 separately covers $i=7,j=3,s=1$ with all suffix coordinates in $[0,1]$. It took 43,617,641 visits at maximum depth 32 with 19,204,543 exchange and 2,604,278 direct leaves.

Run `sh n7/seven_fourinc/run.sh` at the project root for charts 0–95. Append a chart number to run just that one, including 96 for the separate extension. The [330 rational tests](check.py) check enclosures and secants against joint likelihoods. They supplement the interval traversal.
