# Two high suffix voters

**Claim.** In units of \(M=a_7\), consider \((x,y,z,1,c,d,e)\) with
\[
 x,y>1/2\ge z,\qquad H=\max(c,d)>W=\min(c,d)>1/2,\qquad e<W.
\]
If \(z\) is informative, the order is strictly suboptimal. This covers \(q=1,2\) and either ordering of \(c,d\).

**Proof.** Apply the [mixed suffix proof](README.md) with two changes. First, the [high-domain driver](high.cpp) takes \(W\in[1/2,1]\) and propagates \(W\le H\). The ratio cut \(\max(x,y,H)\ge8/13\) remains sufficient. Second, for \(u<v<w\) the rearrangement of \(x,y,H\), the rival prefixes now are
\[
 (z,\min(x,y),\max(x,y),1,H,W),\qquad (u,v,w,1,W,z).
\]
Both use distinct original voters and can be completed with \(e\). Raising the incumbent's seventh ability to \(W\) remains valid, even if \(e\) exceeds half. The small-\(W\) adjustment never applies. The centered comparison again combines both old \(W\) derivatives and maps rival derivatives by voter. The third voter on each rival is active.

Run `sh n7/u7xy/run.sh high` at the root. Twelve modes took 870,093 visits, including 430,387 centered and 4,144 direct leaves, maximum depth 25. The independent diagnostics use 360 rational boxes and 1,080 directional secants.
