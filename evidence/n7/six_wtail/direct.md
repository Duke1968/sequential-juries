# Direct comparisons

[direct.cpp](direct.cpp) compares $345621$ in increasing rank numbering to $(x,y,1,w,c,d)$ by [stopped-score bounds](../six_positions/bounds.md). Work at denominator $2^{26}$ with signed overflow traps. Sort lower endpoints for rival lower bounds and upper endpoints for rival upper bounds on omitted gains. Try the rival through vote four first. Use the challenged unstopped score as an upper bound before subtracting missing gains.

Coordinates $(x,y,w,p,e,t)$ lie in the unit cube with $x\le y$, $y\ge2/3$, $1/2\le w\le p$. For charts 0–2 take $(p,e)=(c,d)$. For charts 3–6 take $(p,e)=(d,c)$ with $c\le w$. Chart 6 further has $c\le7/8$.

| Chart | Interval for $w$ | Visits | Depth |
|---|---|---:|---:|
| 0 | $[1/2,5/8]$ | 248,436,399 | 40 |
| 1 | $[5/8,13/16]$ | 86,970,743 | 37 |
| 2 | $[13/16,7/8]$ | 305,655,991 | 40 |
| 3 | $[1/2,5/8]$ | 13,021,243 | 32 |
| 4 | $[5/8,13/16]$ | 5,799,423 | 37 |
| 5 | $[13/16,7/8]$ | 17,117,681 | 39 |
| 6 | $[7/8,1]$ | 77,009,853 | 41 |

Discard empty boxes, contract the indicated order bounds and require strict improvement. Otherwise bisect a longest weighted side using weights $(2,5,8,5,2,1)$, including the midpoint in both children. Counts include all surviving visits. Chart 6 ran in a separate driver before consolidation.
