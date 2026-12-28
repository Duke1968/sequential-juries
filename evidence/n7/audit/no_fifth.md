# Excluding a strongest fifth voter

**Conclusion.** [Five-row argument](../seven_nofifth/README.md#L3) covers the strict domain including all copying seams. Every incumbent loses strictly. Sort $c,d$ first by [last-pair dominance](../suffix/README.md#L7), so a strict improvement after sorting excludes either initial order. The first two rows use [large ratio](late_position.md#L13) at $M/a_6\ge6/5$ and [promotion](half_fifth.md#L18) at $b\le9/16$ or $b\le3/4,\ z\le3/8$. The ratio proof itself divides at $5/4$ and the earlier $11/16$ cap. Neither row requires the exclusion being proved.

Normalize $(x,y,z,b,1,c,d)$ by $M$, $t=M^2$. Write $D(s,h)=2+ts(h-s)$, $K=(h+s)/D$, $P=(h+s)D/(4h)$, $g_h(s)=(h-s)_+^2/(2h)$. On activity the two signs use $s=\pm v$ and transform the favorite's lead $m$ to $1\pm m$. A copy keeps magnitude $v$ and uses the positive sign. Stop after $k$ votes at $k+|m|\ge8$. Expected final magnitude times $M/2$ gives excess correctness.

## Opening projection and small agreement

[Opening identities](../seven_smallpair/README.md#L17). Put $a=x/2$. If $y\le a$, use $(u,s,p)=(a,0,1)$ for agreement magnitude, split magnitude and agreement probability. Otherwise $u=K(a,y),s=K(-a,y),p=P(a,y)$. Then $a\le u\le3/4$, $s\le y/2\le u$, $p\ge1/2$, $py/u=D(a,y)^2/4\ge1$ and $(1-p)u/p=s[D(-a,y)/D(a,y)]^2\le s$. In particular $p\ge u$.

For $u\le1/4$, $4u/3\le\max(x,y)\le2u$ follows from $2u\le y+a$ on activity and $x=2u$ on copying. Thus the residual ratio requires $\max(z,b,c)>5/6$. On activity $a=pu-(1-p)s$ and $a=u-s+ka$ for $k=t[u(y-a)+s(y+a)]/2\le tuy\le2tu^2$. Hence

$$s/u=(1-p+pk)/(p+(1-p)k)\le (1-p)/p+2tu^2.$$

[Lines 5–56](../seven_smallpair/verify.cpp#L5) use half-magnitude units. [Unstopped observation](early_position.md#L21) is increasing in magnitude and abilities, decreasing in $t$. Convexity and slope at most $1/2$ in these units imply that additional gain decreases with input magnitude. Thus [future and missing](../early_two/verify.cpp#L94) round children down for upper gains and up for lower gains. [Loss](../seven_deep/verify.cpp#L30) subtracts only unasked gains on first stops. Initial counts are $(2,0)$ and $(1,1)$. The upper input is used in both the base and the unstopped total, justified by monotonicity of that total.

* [Sorted endpoints](../seven_deep/verify.cpp#L49) enclose each order statistic independently. Rival one sorts the three largest of $z,b,c,d$ increasingly before the strongest and uses the residual fifth. [lower5](../seven_deep/verify.cpp#L58) subtracts the maximum fifth gain lost after unanimity. Rival two takes the three largest nonmaximum abilities increasingly before the strongest. Cap its fifth at $1/2$ before lowering abilities. The fourth confirmation has magnitude at least $1/2$, so this cap eliminates the stop correction. Either continuation through seven can only help.
* Coarse tests use $p\in[1/2,1]$. The singleton $u=1/4$ test only requests subdivision. For $K=4,8,16,32$ agreement bins of width $1/(4K)$, split upper scores are cumulative maxima $Q_i$. Copying uses $x=2u$. On $4Kp\in[j,j+2]$ set $Y\ge2jt_Hu_H^2$. Then $n=\min(i,\lceil(i+1)(4K-j+Y)/j\rceil-1)$ includes $s$ through bin $n$. The adverse probability endpoint multiplies $Q_n$ and the agreement score. Lower ranks use $y\ge u_L/p_H$ and $x\ge 2[p_Lu_L-(1-p_L)(n+1)/(4K)]$ clipped at zero. Integer truncation is safe after clipping. A single complete partition must pass.
* [Lines 59–86](../seven_smallpair/verify.cpp#L59) enforce $d\le c$, floor $5S/6$, use three $z$ quarters below $3/4$ and four $c$ quarters above it for $b\ge3/4$. The eighth chart takes $9/16\le b\le3/4,\ z\ge3/8$. No comparison depends on realized votes.

## Substantial agreement, $u\ge1/4$

All subsequent gains use expected normalized magnitude divided by $\delta=1-b>0$. For $X=v^2$, put $a=tX,\ k=t(h^2-X)/(1-a)$, $E_h=4(1-a)-t^2X(h^2-X)$. The one-step second moment is $F_h=X+J_h$ with $J_h=(h^2-X)(1-a)^2/E_h$ on activity and zero increment on copying. The checker derives this from $\sum PK^2$. Since $0\le k\le1$,

$$
\partial_X J_h=-(1-a)[4+4k-(1+a)k^2]/(4-ak)^2\in[-8/9,0].
$$

Also $\partial_hJ_h\ge0,\partial_tJ_h\le0$ by direct differentiation. In particular $F_z(s^2)\ge z^2/4+s^2/2$ since $J_z\ge(z^2-s^2)(1-s^2)/4$ on activity. Copying also satisfies the bound.

**Middle fourth.** [Conditional](../seven_midfifth/conditional.cpp#L6) and [constants](../seven_midfifth/thresholds.hpp#L3) use three adjacent sixteenths of $[9/16,3/4]$, $v\le3/4$, $d\le c$. The thresholds for leads $1,-1$ in thousandths are $Bv^2-A,-C$. On $v\ge b$ both are negative. [Copying proof](../seven_fifth/certificate.md#L11) removes the old copy. For $m=1$ on strongest dissent the rival has both following gains unrestricted. For $m=-1$ the only necessary restricted comparison uses $g_h(r)+P(-r,h)g_j(K(-r,h))$, $h\ge j$. It increases in $h$ since $P_-\partial_h K_-=(h-r)(1-tr^2)/(2hD_-)\le(h-r)/(2h)\le\partial_h g_h(r)$ and $|g_j'|\le1$. The sorted rival's first two tail abilities dominate $c,d$ componentwise.

On $v\le b$ [Compare](../seven_fifth/verify.cpp#L12) removes the common strongest-alone baseline. The old advantage $J_b/2\le(b^2-X)(1-3tX/4)/8$ follows from $(1-a)/(4-a)\le(1-3a/4)/4$. The derivative of this upper cost plus threshold is at most $-(1-3b_H^2/4)/8+(1-b_L)B/1000<0$ in every row. Thus $X_L$ suffices for both and the saving is rounded down. [Continuation](../seven_latest/verify.cpp#L6) stops on either decided tally and uses adverse probability endpoints. Opening split therefore costs at most $(A-Bz^2/4)/1000$.

On agreement, third dissent uses $-C/1000$. After three confirmations only fourth dissent and fifth confirmation keep the old tail live. For $r=K(-v,b),s'=K(-v,1),w=K(r,1)$ one has $s'\le1/2\le w$. Since $(c-K(w,c))/(c-w)=(1+tcw)/D(w,c)\le(1+tw)/2$, the old tail costs at most $H g_c(w)$ with $H=P(-v,b)P(r,1)[1+(1+tw)^2/4]$. [Combination](../seven_midfifth/combine.cpp#L6) minimizes $P(-v,1)g_{\max(b,c)}(s')-H g_c(w)$ at $c=b$. Above $w$ its derivative is affine in $1/c^2$, nonnegative at $w$ and checked at one. Failure requires subdivision. Both raw and expanded bounds agree by the fourth secants. At $v\ge b$ the incumbent stops immediately. Intersecting both domains at equality and weighting by $p\ge\max(1/2,u)$ gives strict improvement.

**High fourth.** [Charts](../seven_highfifth/secants.hpp#L91) cover $b\in[3/4,1]$, with cuts in $c$ at $5/8,13/16,7/8$, then $t=1/2$ and $b=13/16$. The split lead is $1$, input at most $3/4$. After agreement, third dissent gives $-1$ at most $1/2$ and confirmation gives $3$ at most $7/8$.

* [Through five](../seven_highfifth/secants.hpp#L13). For leads $\pm1$, both fourth votes are active and both fifth votes occur. The common difference is $[\sum_i P(iv,1)g_b(K(iv,1))-J_b/2]/\delta$. Expanding before clipping, subtract $(K-b)_+^2/(2b)$ per sign. Use $(J_1-J_b)/\delta=4(1+b)(1-a)^3/(E_1E_b)$. Replacing $a$ by its upper endpoint lowers this fraction since $3E_h+2(1-a)\partial_a E_h=(2+a)(2-a-th^2)\ge0$. Boxes touching $\delta=0$ require $b_L\ge7/8$ so no correction is necessary.
* [Tail](../seven_highfifth/secants.hpp#L31). Enumerating signs independently yields the seven [live triples](../seven_highfifth/secants.md#L38). On fifth clipping use direct division only for $\delta_L>0$. At six, $d\le c$ permits clipping the input for both sign probabilities and outputs. The product secant is multiplied by a factor in $[0,1]$ across clipping. Intersect both product rules. The uniform bound at $c_L=0$ follows below.
* For $T_\lambda=g_c+P_\lambda g_d(K_\lambda)$, $|T_\lambda'|\le2$ follows from $|g'|\le1$, $0\le K_+'\le1$, $P_-|K_-'|\le1/4$ and $|P_-'|g_d\le3/8$. With $r=v/c$, $c-K_+\le c(1-r^2)/2$ and $32-27(1-r)(1+r)^2=(1-3r)^2(5+3r)$. Thus $P_+'g_d\le(1-r)/9$ and $T_+'\le-7(1-r)/8$. Extend by zero at copying.
* [Unanimity](../seven_highfifth/combine.cpp#L5). On activity the live path has nondecreasing mass since fourth dissent becomes likelier, dissent magnitude increases and fifth ability decreases. Use the chart's lower $c$ for its nonnegative mass term and favorable negative magnitude change, slope $-2$ otherwise. Split at $v=b$, retaining rival gains on the copying side. For $h=\min(u,1-u)$ the opening odds give $(1-p)u/p\le\min(s,h)$. Chart zero uses the second moment above and the positive derivative of $r[.128-(z^2/4+r^2/2)/8]$ through $1/2$. Other charts use $h\alpha$. [Lines 39–53](../seven_highfifth/combine.cpp#L39) compare the agreement lower gain times $u_L$ strictly against this positive upper cost.

## Reproduction

The [central driver](../seven_nofifth/run.sh#L10) compiles with signed overflow traps. Small-pair arithmetic uses $2^{26}$ and [directed endpoint operations](first_seven.md#L19). Middle and high use $2^{24}$ with [signed four-corner products and guarded quotients](../five_positions/fifth.cpp#L8). All traversals share endpoints, check midpoint progress, reject unresolved limits and require strict acceptance. The exact checks below supplement the interval replays and earlier ratio and promotion certificates.

    .venv/bin/python3 -B n7/audit/no_fifth.py --replay tmp/n7/independent_audit/full01

Independent checks cover 31 identities, 6,989 projection rounding bounds, all seven live triples, and six obstructions by integrating both conditional signal densities with rational arithmetic. The receipt check matches 8 small, 9 middle and 12 high records against the source archive and driver.
