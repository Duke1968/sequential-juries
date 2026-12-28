# Propagating histories through the opening exchange

Couple histories by sequences of confirmation and dissent. Write $v,v'$ for old and new magnitude, $r,r'$ for the respective path probabilities. After two votes these are $V,U,Q,P$ or $f,b,1-Q,1-P$ in the [opening notation](three.md). Track divided differences $\dot v,\dot r$. Stop when the tally reaches four.

At ability $h$ put $p$ equal to confirmation probability, $g(v)=(h-v)_+^2/(2h)$. Apply the [magnitude, gain and probability secants](../six_front/README.md#2-propagating-weighted-secants) with clipping at $h$. A path's gain contributes
$$
 \dot r\,g(v')+r\dot g=\dot r\,g(v)+r'\dot g.
$$
Intersect the enclosures. Count these terms from vote four, or from vote five using the [curvature comparison](four.md). In the latter case at vote four subtract the analogous expression for $(v-h)_+^2/(2h)$. For its numerator the secant slope equals $(v-h)_++(v'-h)_+$ if both copy and lies between zero and this sum otherwise.

The child's probability secant is
$$
 \dot r\,p'+r\dot p=\dot r\,p+r'\dot p
$$
on confirmation. Replace $p$ by $1-p$ on dissent. Use both forms. For small abilities bound $r\le Jv$, $r'\le J'v'$ separately by the [propagated ratios](../six_front/README.md#small-abilities). Initialize by mass over magnitude on agreement. On a split from input $a$ and ballot $h$ use $[2-ta(h+a)]^2/(4h)$, also valid at zero mass. This bounds the probability slopes times the corresponding masses by $3J/4,3J'/4$ before multiplying by $\dot v$.
