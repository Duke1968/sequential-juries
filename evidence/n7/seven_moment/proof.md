# Exact polynomial comparison

After a vote of ability $b$ on squared input $w\le b^2$, the resulting second moment is
$$
 H_b(w)=\frac{b^2+(3-2tb^2)w-2tw^2}{(2-tw)^2-t^2wb^2}.
$$
This follows by summing the squared outputs with their probabilities. For the vote before $b$, of ability $a$, write
$$
 D_i=8+tx(2ia-x),\quad Y_i=2(2a+ix),\quad i=\pm1.
$$
The branch has probability $(2a+ix)D_i/(32a)$ and output $Y_i/D_i$. Substitution into $H_b$ gives
$$
 N_i=b^2D_i^4+(3-2tb^2)Y_i^2 D_i^2-2tY_i^4,\quad
 Q_i=(2D_i^2-tY_i^2)^2-t^2b^2Y_i^2D_i^2.
$$
Thus the two-vote expectation is
$$
 P_{ab}/R_{ab},\qquad P_{ab}=\sum_i(2a+ix)D_i N_i Q_{-i}/a,\quad R_{ab}=32Q_+Q_-.
$$
Both orderings are active since $v\le1/2\le K\le z$, both dissent outputs are at most $1/2$, and confirmation outputs are at most $3/4$. Equality uses continuity. Define
$$
 m=(P_{z1}R_{1z}-P_{1z}R_{z1})/(1-z^2),\qquad q=R_{z1}R_{1z}.
$$
[Exact arithmetic](verify_moment.py) checks polynomial divisibility and even powers of $x,z$. Hence $F=(1+z)m/q$. The algebraic expressions extend to $Z\ge1/4$, with the copying correction in [the statement](README.md).

For $r=0,1,2$ form
$$
 U_r=(1024m-(64-At+Bt^2)q)/t^r.
$$
Division is exact. On the unit cube after $Z=(1+3u)/4$, the verifier checks $q>0$ and $0\le U_r\le c_r q$ coefficientwise in Bernstein degrees $(17,7,18-r)$, $c_r=5/3,2,10$ respectively. Each variable uses
$$
 [w^k]^{\rm Bernstein}_j=\binom jk/\binom nk,
$$
where the left side denotes the $j$th Bernstein coefficient of the monomial. The basis is nonnegative and sums to one, proving all three inequalities.
