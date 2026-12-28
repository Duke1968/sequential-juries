# The $21/8$ theorem

[Position](../late/early.md), [moment sorting](moment.md), [observation](observation7.md) and [conditional sorting](suffix_base.md) suffice for [quarter](../late/quarter.md). Keep $p=a_6$ fixed during exchanges. $2C\,E|U_4|-C^2=F$ in normalized units because $C$ is active. Positive suffix gain implies $\theta<4/49$.

**[Derivatives](../late/quarter.md#L31).** With $A=U^2,B=m^2$, $F_i$ uses the endpoint slopes on $PA_i,QB_i$ and the secant on $P_i(A-B)$. Only $QB_X$ and $P_Y(A-B)$ are negative. Curvature costs below $.0023$, slope variation at most $.041/(8\cdot.77)$. These yield (1).

**[Exchange](../late/quarter.md#L135).** Separate upper bounds need no adaptive order. Split gain requires $b>(15+\ell)/16$ and costs under $.031(b-\ell)$. Weak openings lose by concavity at $0,.77$. For stronger openings $G'/G<-3$ on activity, hence $J$ increases since $3(.31)>.80$. Copying and sorting join continuously. Strict margins follow from
$$
.0097>.0218(.422),\quad
.030(1.54)>1.1(.0218),\quad
.266(.77)-.84(.206)=.03178.
$$
First replacement covers split loss. Target $3456210$ attains $F_*+R_U$.

**[Equality](../late/quarter.md#L161).** Only $+++-$ matters up to reflection. A copier moves right freely. Crossing an informative weaker voter strictly improves. Thus $k\ge b$ gives six, $a\le k<b$ gives $021,201,210$, $k<a$ gives $210$ plus $201$ iff $K(k,c)\ge a$.

**Sharpness.** Below either threshold by $\delta$, take $p=\delta/32$, $(x,y,d)=(1-2p,1-p,1)$. Confirmation loses at most $p^2/8$ from averaging. Dissent adds under $4p^2$ above half-difference. Thus below $23/8$, $k<1-\delta/2+p/4+5p^2<x$. Below $21/8$ split magnitude $m\ge1/4$ gives tied output below $1-\delta/2+5p^2<1-5p$. Use respective lower endpoints $21/8,5/2$. For the former choose $k<c<x$ and $b=k$, $a=k$, $a=K(k,c)$ or $a>K(k,c)$ respectively. For the latter take suffix abilities $1-jp$, $j=3,4,5$. Neither proves opening sharpness.

[Checker](quarter7.py) via `.venv/bin/python3 -B n7/audit/quarter7.py` verifies constants, 20 identities, 54 scores and the $123/50$ witness.
