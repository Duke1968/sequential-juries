# Decreasing high opening, strongest third

[Verifier](../q0down/verify.cpp) · [Independent identities](centered.py) · [Opening](thirdinc.md)

## Domain

In maximum units any dissent from $v\le1/2<h$ has positive mass and gives $(h-v)/(2-tv(h+v))\le h/2$, since $th(h+v)\le2$. Alternation keeps all seven positions informative. Reflection fixes the first sign. With strongest third, $x>y,d>e$ leave $6!/4=180$ permutations. [Last-pair dominance](../suffix/README.md) handles the opposite ending. [Position](../third_halves/README.md) requires $\max(x,w,c,d)>2/3$. The guard uses the floor of $2S/3$. When $w\ge7/8$ the opening proof excludes $x\ge2/3$, using [suffix spacing](../suffix_all/README.md) if $c<e<d$. Rounding the retained upper endpoint up one unit is conservative.

The $4\times4$ initial panels meet on closed faces. Only $(6,7),(7,7)$ vanish immediately. Each surviving subdivision visits both closed children and checks strict shrinkage. Depth and visit guards abort, never accept. Clean high02 recorded 7,520,147 visits in 14 nonempty panels.

## Centered comparison

Use $4(\rho-1/2)/M$. For a live input of magnitude $v$ and $h>v$ write
$$
 D_i=2+itv(h-iv),\quad K_i=(h+iv)/D_i,\quad p_i=(h+iv)D_i/(4h).
$$
At a copy set $K_+=v,p_+=1,K_-=p_-=0$. The midpoint [recursion](../q2open/verify.cpp#L19) uses the gain $(h-v)_+^2/h$. Signed margin toward the public favorite changes to $1+im$. The stopping condition $k+|m|\ge8$ is equivalent to reaching four.

At vote four, pre-vote squared magnitude $V=v^2$ and ability $w$ give score $w-1+V/w-(v-w)_+^2/w$ after subtracting one. No earlier stopping is possible. The [incumbent](../q2open/old.hpp) and [rivals](../u7xy/verify.cpp) start at $x^2/4$ in their own opening coordinates. The second voter is active even off the sorted chamber because every box satisfies $x/2\le1/2\le y$. At vote three the rival may copy. Its code takes the hull of the feasible branches. On an active step with $T=tV$, $k=t(h^2-V)/(1-T)$, the increment in expected squared magnitude is
$$
 J=\sum p_iK_i^2-V=(h^2-V)(1-T)/(4-kT).
$$
This accounts for the $J/w$ terms. The incumbent fourth-copy branch subtracts the square and continues on confirmation, with later gains included. In the rival $w=1$, so no subtraction is needed.

[Later votes](../u3weak/verify.cpp#L18) use gain partials $-2r,r(2-r)$ for $r=(h-v)_+/h$. Differentiating the mixture adds $(F_+-F_-)\partial p_+$ and the two posterior chain terms. At clipping the lost branch has zero mass. Continuity and piecewise differentiability along each segment justify integrating the hull, including a segment on a clipping face.

The rounded midpoint determines a fixed rival permutation. The derivative vector reinstates every index, including the free last voter and $t$. The constant third or fourth coordinate is omitted. Each fee is minus the lower endpoint of the corresponding derivative difference times coordinate displacement. A strictly positive remainder implies improvement on the closed box.

## Reversal and arithmetic

[inc](../q2open/verify.cpp#L7) converts $y/x$ with upper clipping at one from scale $2^{26}$ to $2^{24}$, rounding out. The product is at most $2^{50}$. [FirstSwap](../v3third/verify.cpp#L11) starts from the [opening moment lower bound](../six_fourinc/moment.md), then uses [supporting lines](../v3third/README.md#opening-comparison). Evaluating the negative term with the upper endpoints of $T,r$ is valid since $T+T(1-T)r^2$ is increasing in both variables. The lower bound uses $s\ge f\ge0$ and the positive part of $s-f$. Division by $1-r$ concerns only $y<x$. At boxes touching equality the algebraic secants stay defined.

[Weighted paths](../seven_first/high.cpp#L35) start after vote three. Each input path of mass $R$ has $R\le J_0v$. Initially $J_0$ is the previous mass times $D_i^2/4$. Confirmation increases magnitude. Dissent preserves this bound since $vD_-^2/(4h)\le1$. Thus the same $J_0$ propagates. The probability secant times that mass is at most $3J_0/4$, by the $3/(4h)$ slope on active inputs and the factor $(h-u)/(v-u)\le h/v$ for $u<h\le v$. Both endpoint product rules enclose the weighted difference. At vote four subtract the copying correction. Continue past a copy at unchanged magnitude until quota. No step requires a weak last voter.

On the centered path [signed division](../six_positions/bounds.cpp#L9) and [interval products](../t4zc/verify.cpp#L5) round toward the enclosing integers. Products use four corners. Division checks a positive denominator and chooses its endpoint by numerator sign. A mixture uses opposite probability endpoints when its argument order reverses. [Posterior bounds](../early_two/verify.cpp#L20) use nested downward or upward products according to denominator sign. On the reversal path [division](../five_positions/fifth.cpp#L10) adjusts negative remainders, with ceiling by negation. [Clipped gain slopes](../six_front/verify.cpp#L27) average $(1-v/h)_+$ along the segment, decreasing in both endpoints and increasing in $h$.

The checker passed 40 independent identities and signs, including $J$ derivatives, posterior and probability monotonicity, clipping and tangent limits. Run `.venv/bin/python3 -B n7/audit/centered.py`. The fresh driver used signed overflow trapping. Full source verification still depends on the cited earlier results, the separate opening replay, and review of the compiled arithmetic outside the checked routines.
