# Independent audit of the $z,c$ exchange

For $x<y<z<c$ and $d<z$, the three [charts](verify.cpp) insert $d$ below $x$, between $x,y$, or between $y,z$. Twice expected magnitude minus one equals the expected squared bias entering the strongest plus later live gains $(h-u)_+^2/h$.

## Centered comparison

The contracted coordinatewise midpoint respects weak rank order, as does the segment to each feasible point. The rival chosen at the midpoint stays fixed along the segment. Its increasing triple ensures activity through vote four. A fifth copy eliminates both remaining gains because the tail decreases. At the knot, dissent mass vanishes, so taking the hull of the active gradient and zero covers the continuous join.

Differentiating $K_iD_i=h+iu$ gives the three terms of **push**. The confirmation probability derivatives in $u,h,t$ are
$$
 \frac{2+t(h^2-3u^2)}{4h},\quad
 \frac{u[t(h^2+u^2)-2]}{4h^2},\quad
 \frac{u(h^2-u^2)}{4h}.
$$
The opening derivative includes a factor $1/2$. Index three, the constant strongest position, stores the $t$ derivative. For permutation $q$ the gap derivative in coordinate $q_j$ is $g_j-f_{q_j}$. The midpoint score multiplies the direct half-magnitude difference by four.

## Exchange

Write $\ell=1-tu^2$ and $D_h=4\ell-t^2u^2(h^2-u^2)$. The moment change through four divided by $c-z$ is $4\ell^3(c+z)/(D_cD_z)$. Direct subtraction gives the branch secants of **cond**. The product rule for old and new path masses $p,p'$ and gains $G,G'$ is $\dot pG+p'\dot G$.

In **last** interpolate the post-four magnitude $v$ with slope $\alpha$ and fifth ability $e$ with slope $-1$. The ratio $v/e$ is monotone. The fifth gain derivative is $w[w-2(1+\alpha)]$ for $w=(1-v/e)_+$. Projection of the vertex minimizes this quadratic at the upper bound on $\alpha$. Differentiating fifth probability and posterior gives the sixth-gain terms with margins $1+im$. Include zero derivative for possible copying because $v\ge e\ge d$ then. The opening confirmation probability is at most $(3/2)(2+1/4)/4=27/32$.

The centered candidates are $345621,245631,235641$. Direct tests can also use $(x,y,c,1,z,d)$ and $(x,z,c,1,y,d)$ regardless of the rank of $d$.

Independent numerical diagnostics compared 15,960 partial derivatives with centered differences of a full magnitude recursion and checked 2,660 exchange lower bounds against direct differences. All passed. These checks supplement the formula review and do not replace the interval traversals.
