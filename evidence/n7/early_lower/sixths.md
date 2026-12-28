# The strongest cannot start or act second when $C\ge6/5$

**Claim.** ADO strictly beats all 1,440 such orders. By the [preceding result](README.md) it suffices to cover $6/5\le C\le5/4$.

Take $(q,r,s,C,t,d,e)$ in $[0,1]^3\times[6/5,5/4]\times[0,25/36]\times[0,1]^2$ with $1\ge q\ge r\ge s\ge d\ge e$ and $tC^2\le1$. Use the [same proof and recursion](verify.cpp) with [these initial endpoints](sixths.cpp). The following checks justify the extended ranges.

* Against an opener, $v\le1/2$. Thus $k\ge(C_L-v)/2\ge7/20$ and $h\ge C_L/2\ge3/5$ at the exact endpoints. The dissent chord allows $k<1/2$. The confirmation derivative $2(1-C-v+\tau Cv)$ stays negative since $\tau C\le 1$. The strict comparison with $1/4$ uses positive actual abilities.
* Before $C$ the prior magnitude is at most $7/8$ even in ADO. The enlarged dissent denominator is at least $2-(25/36)(7/8)(17/8)=1633/2304$ before rounding. For a weak voter with active prior it is at least $2-2(25/36)=11/18$. As in the [endpoint proof](README.md#2-bounding-the-two-terms), move the prior at the actual parameters first. Never assume $t_HC_H^2\le1$.

| First ballots | Accepted boxes | Maximum depth |
|---|---:|---:|
| $C$ first | 43,001 | 31 |
| $1,C$ | 553,968 | 36 |
| $q,C$ | 907,649 | 36 |
| $r,C$ | 1,709,505 | 36 |
| $s,C$ | 1,091,683 | 36 |
| $d,C$ | 473,075 | 36 |
| $e,C$ | 132,336 | 36 |

**Reproduction.** Run `sh n7/early_lower/run.sh`. This part accepts 4,911,217 boxes. After the initial run reached the visit limit for $r,C$, the limit was raised to 30 million visits per class. Only strict comparison accepts a box. Reaching the limit aborts the proof.
