# Lower slope after an opening split through seven votes

**Theorem.** Normalize by $p=a_6$, with $C=a_7/p\ge2$, $t=p^2$. Fix the remaining list $z,C,c,d,e$, where $0<z,c\le1$, $0<e<d\le1$. Let $E(v)$ be the conditional correctness at a 1–1 tally with signed bias $v$ in these units, scaled by $4C[(\rho-1/2)/p-C/4]$. Then $E$ is even convex and strictly increasing in magnitude. In particular it is strictly increasing through $1/2$. Moreover,
$$
 E(b)-E(f)\ge\tfrac9{16}(b^2-f^2)>.554(b^2-f^2),\qquad 0\le f<b\le2/5 .
$$

**The exact continuation.** Use the [normalized posterior notation](../sixlead/all.md#2-slope-on-a-split), with $T_h$ denoting posterior averaging. Values before the final scaling measure correctness above chance in units of $p$. From 3–2 with bias $w\ge0$ toward the leader, the value through $d,e$ is
$$
 M(w)=w/2+P(-w,d)\big[K(-w,d)+g(e,K(-w,d))\big]
$$
for $w<d$ and $w/2$ otherwise. Only dissent by $d$ allows $e$ to act. By the [stopped continuation lemma](../sixstrong/README.md#3-the-two-continuations-after-the-third-vote), $M$ is convex and strictly increasing on nonnegative inputs. Indeed $pd<1/2$ gives $pe<pd<\theta(pd)$ in physical units, so $M$ equals the strictly increasing unstopped two-vote value minus a nonincreasing term. Extend $M$ evenly.

After $c$ votes at 2–2, its side leads and is favored. Thus $V=T_c M$ is the exact value from that tie. After an initial split the ballot $z$ makes its side the leader and favorite. Confirmation by $C$ leaves magnitude at least $C/2\ge1$, so every later voter copies. Dissent gives the tie just described. Consequently
$$
 E=4C[T_z T_C V-C/4].
$$
By [convexity of posterior averaging](../opening/README.md), $V$ and $E$ are even convex and strictly increasing in magnitude. This imposes no lower bound on $c$.

**Derivative bounds.** At magnitude $0\le u\le.7$ put
$$
 D=2-tu(C+u),\qquad k=(C-u)/D,\qquad W=(C-u)D,
 \qquad G(k)=V(k)-k/2,\qquad H(u)=W G(k).
$$
Then $4C[T_C V(u)-C/4]=u^2+H(u)$. The function $G$ is convex, nonnegative and zero above one. Where $k<1$, we have $k\ge1-u/2\ge.65$. By [raising all three abilities to one and ignoring stops](../late/early.md),
$$
 G(k)/(1-k)\le1/2-9(1+k)/64<.27.
$$
Since $k'<0$, $G'\le-G/(1-k)$ and $Wk=(C-u)^2$,
$$
 H'\ge[2(C-u)-2-t(C^2-3u^2)]G/(1-k).
$$
The bracket is at least $1-2u+3u^2/4$ using $C\ge2$, $tC^2<1$. Thus $H'\ge0$ through $2/3$ and $H'\ge-.01$ through $.7$. Also $W''=6tu$ gives
$$
 H''=6tuG+(2-6tuk)G'+W(k')^2G''\ge-1
$$
because $G'\ge-1/2$. These bounds hold piecewise, with nonnegative jumps of $H'$ by convexity of $G$ and positivity of $W$.

**The split slope.** For $0<v\le.4$ we have $E(v)=T_z(w^2+H(w))(v)$ since all outputs are at most $.7$. For $v<z$ put $r=K(v,z),s=K(-v,z),P=P(v,z),Q=1-P$. The [one-vote identities](../topfive/README.md) give
$$
 r-s\le v,\qquad Q|s'|\le(1-v/z)/4,\qquad
 P r'+Q s'=v/z-P'(r-s)\ge0 .
$$
Use $\eta=0$ if $r\le2/3$, and $.01$ otherwise. Both the secant of $H$ and its slope at $r$ are at least $-\eta$. Thus
$$
 (T_z H)'(v)\ge-\eta v/z+Q|s'|[H'(r)-H'(s)]
 \ge-\eta v/z-(1-v/z)v/4\ge-v/4 .
$$
Indeed $\eta>0$ requires $(z+v)/2\ge r>2/3$, hence $v>1/3$. Adding the [moment derivative](../moment/README.md) gives a slope in $v^2$ at least $11/16-1/8=9/16$. At $v\ge z$ the slope is at least one. Continuity and piecewise integration give the theorem, including all copying thresholds.

The [stronger bound](stronger.md) improves $9/16$ to $5/8$ but is unnecessary for a complementary secant of $85/64$. The [exact tests](check.py) and [floating-point probes](probe.py) are diagnostics only.
