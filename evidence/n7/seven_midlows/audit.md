# Checks of the extended interval

With $D=2+tv(h-v)$ the three partial derivatives of $K$, multiplied by $D^2$, are
$$
 2+t(2hv+v^2-h^2),\qquad 2(1-tv^2),\qquad
 -(h+v)v(h-v)
$$
in $v,h,t$ respectively. Thus the new unanimity estimate includes all three extremal inputs simultaneously. The old third vote is active because $U\le3/4<z$, and the two mixed third-vote margins remain $1$ and $-1$. After three agreements the fourth ballot copies and no continuation gain remains.

In the [insertion bound](../seven_lowfour/insertion.md), with $y=tX$, the two controlling polynomial differences are
$$
 D_h-4(1-y)(1-y/4)=y(1-th^2)\ge0,\qquad
 (1-y/2)(1-y/4)^2-(1-y)=y^2(10-y)/32\ge0 .
$$
Thus the same upper slope factor $1-y/2$ controls both moment terms. The insertion ranks, stopping tests and tail monotonicity require no additional restriction on $w$.

The [likelihood check](joint_check.py) verifies on 240 strict profiles that the three rational comparison components combine to the actual reliability difference. It sums conditional likelihoods independently of the component calculation.

The primary traversal used Clang C++17 with `-O3 -ftrapv`. Replaying all charts with `-O2 -fsanitize=undefined -fno-sanitize-recover=undefined` reproduced each chart's visits, insertion leaves and maximum depth. This rechecks the same interval proof with different compiler instrumentation.
