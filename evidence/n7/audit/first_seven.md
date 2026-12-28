# Strongest first and second

**Result** — strongest first excluded. Strongest second reduced to the open conditions below. Later second-position exclusions remain separate.

## Dependency order

Paths relative to `n7/`. Units $M=a_7$, $t=M^2$, score $(\rho-1/2)/M$, doubled only for opening reversal.

| Input | Consequence |
|---|---|
| `opening/README.md:40–46`, `early_two/README.md:17–25` | Unstopped half-magnitude convex, increasing in abilities. Increasing $t$ contracts the two magnitudes at fixed mean. Residual gain convex, zero beyond largest ability, hence decreasing in input. |
| `six_positions/transfer.md:9ff`, `six_second/README.md:33–37` | A copier forces strongest third or fourth. Thus every ballot informative somewhere. |
| `suffix/README.md:28,78` | $d<e$ loses strictly at an informative sixth ballot since $|r|<d$ implies $-e<r<d$. Sorting is weak elsewhere. |
| `suffix_all/README.md:16–26` | $c<e<d\implies15e<7c+8d$ by fifth-ballot informativeness, including strict exclusion at equality. |
| `early_lower/{first,sixths}.md:1–5`, audit `early_position.md` | $C=M/a_6<9/8$ first, $C<6/5$ second. |

## Shared stopped-score calculation

* `early_two/verify.cpp:16–35,94–117`, `six_positions/bounds.cpp:9–49`, `seven_deep/verify.cpp:30–76`. $S=2^{26}$. With $D(v,h)=2+tv(h-v)$, $K=(h+v)/D$, $P=(h+v)D/(4h)$, $v<h$, confirmation uses $v$, dissent $-v$. For $v\ge h$, $(P,K_+,K_-)=(1,v,0)$, including $h=0$. $K_+$ increases in $v,h$, decreases in $t$. $K_-$ decreases in $v$, increases in $h,t$. $P$ increases in $v,t$, decreases in $h$. Active grid denominator $2S-\lceil t\lceil v(h+v)/S\rceil/S\rceil\ge2(S-v)>0$ in integer units.
* Upper recursion `future` uses lower input and $t$, upper abilities, upward $g_h(v)=(h-v)_+^2/(4h)$, downward children, probability endpoint favoring larger continuation. Lower `missing` reverses all. Opener $x_H/4$ upward, $x_H/2$ downward for upper residual. Reverse for lower. `loss` subtracts a lower omitted gain at first majority $n=4,5,6$ only, counts $(r+1,l)$ or $(l+1,r)$. At $3:3$ nothing omitted. Six-ballot lower subtracts upper omission after unanimity or first majority at five. At $2:2$ no stop before six. Five-ballot lower subtracts only unanimous omission. Four-ballot lower needs none.
* `seven_first/low.cpp:5–19`, `sorted_three/pair.md:3–29`. Raise $d$ then $e$ to caps with $d_H\ge e_H$. At $3:2$ use $u=v/d<1$, $T=td^2$, $B_i=(1+iu)(1-Tu^2)/(2D(iv,d))$. In fourfold gain units, direct derivative $1-u^2$. Dissent derivative cost $\le2B_-\le(1-u^2)/2$. Confirmation cost $\le u(1-u)^2/2+(1+u)(1-u^2)/4\le(1-u^2)/2$. Continuous at $v=d\ge e$. Second-position upper raises only $e$ to $\min(d,e_H)$, bracket $[\min(d_L,e_H),e_H]$. Rivals retain original sorted lower and upper endpoints independently.

## First

* `seven_first/{coverage.md:3–17,low.cpp:22–58,high.cpp:14–31,101–123}`. $(1,x,z,w,c,d,e)$, $x>1/2$, $z>K(-1/2,x)$, $\max(x,z,w,c,d)>8/9$. Closed $z$ quarters 0–2 plus $z\ge3/4$ with all four $w$ quarters. Each crossed with $e\le d\le c$, $e\le c\le d$, $c\le e\le d$. Last cap **ceiling** $(7c_H+8d_H)/15$ at both precisions. Sole runner-up floor $8S/9$. Direct rivals $3456,34562,345621,34652,346521,245631,235641$. Exact scale lift $2^{24}\to2^{26}$ by four.
* `seven_first/{three.md:3–21,four.md:3–27,high.cpp:66–96}`, `six_front/README.md:17–35`. Exchange $(1,x)\to(x,1)$. Old agreement probability and magnitudes $(Q,V,f)$, new $(P,U,b)$, $f<b\le1/2\le V<U\le3/4\le z$. Dots divide changes by $1-x>0$. With $r=x^2$, numerator $N$ of the displayed $\dot J_2$ factor satisfies
  $$N_r\le t(-32+35t-12t^2)\le0,\quad N_{tt}\ge8+30r-16r^2>0,\quad N_t(1)=-24+10r-4r^2<0.$$
  Hence $N\ge27$. Both positive denominator factors decrease in $r,t$. Thus `d3` lower bounds $\dot J_2/(2z)$, and multiplying its lower endpoint by $2z_H$ recovers a lower bound for $\dot J_2$ by the independent numerator construction.
* For $w\ge5/8$, $H(s)=s+(z^2-s)(1-ts)^2/((2-ts)^2-t^2z^2s)$ on $s\le z^2$, $u=ts$, $k=t(z^2-s)/(1-u)\in[0,1]$. Curvature
  $$H''=2t[k^3+16-8k+4u(1-k)]/(4-ku)^3\in[9t/32,2t/3]$$
  by bracket $\ge9$, maximum at $u=1$ for fixed $k$, $(4-k)^3-3(k^3+20-12k)=4(1-k)^3$. Successive slopes $s_1,s_2,s_3$ at $f^2,b^2,V^2,U^2$ give
  $$\dot J_3=s_2\dot J_2+P(U+V)\dot V(s_3-s_2)-(1-Q)(b+f)\dot f(s_2-s_1).$$
  Average derivative bounds yield `d4` lines 67–73. Subtract the secant of $\mathbb E[(v-w)_+^2]/(2w)$, including crossing slope in $[0,(v-w)_++(v'-w)_+]$.
* `seven_first/{paths.md:3–15,high.cpp:32–65}`, `six_front/verify.cpp:22–49`, `five_positions/fifth.cpp:5–47`. For weight $R$, intersect $\dot Rg'+R\dot g$ and $\dot Rg+R'\dot g$, likewise probabilities. Gain slope averages $-(1-v/h)_+$. Active magnitude secant extends by hull with $1,0$ for copying confirmation and dummy dissent. $R\le Jv$ propagates by $vP\le K_+$ and $vD(-v,h)^2/(4h)\le1$ while active. Thus weighted probability slope $\le3J/4$ even across $u<h\le v$, using $v(h-u)\le h(v-u)$. No division by a zero lower endpoint. Signed margin $m\to m+1,1-m$. Stop iff $2+k+|m|\ge8$, including after final copy. 

## Second

* `seven_deep/{README.md:9–31,verify.cpp:11–28,67–98,middle.md:3–22,middle.cpp:3–38}`. $(x,1,z,w,c,d,e)$, $U=K(x/2,1)$, $V=K(-x/2,1)$. Closed $[V,U]\cup[U,U+1/16]\subset[1/4,13/16]$. Runner-up among $x,w,c,d$. Rivals $34562,34652,345621,245631$. Thus $z>U+1/16\ge9/16$, $w>K(-U,z)>1/32$ by minimum magnitude. For $z,w\le5/6$, charts $0,4,3$ cover $x\ge5/6$ or $x\le5/6$ with $d$ or $c\ge5/6$. Extra chart excludes $x\ge5/6,z\le5/6,H\le7/8$ for $H=\max(w,c,d,e)$.
* `seven_highz/{README.md:3–30,verify.cpp:3–17}`, `six_highz/README.md:16–44`, `six_front/active.md:19–44`. For $z\ge5/6,H\le3/8$, sort $x,z,H$ into $a,q,b$. Insert $H$ before strongest. With $X=x^2/4$, $r=\min(x,z)$, $\lambda=(x-r)/(1-z)$, $m(h)=H_h'(0)$, active moment $H_h$ as above,
  $$D=\tfrac{1-z}4[1-(4+3x^2)/(16z)-(1-\lambda)(1+b)/4-13\lambda/32],\quad I=\tfrac{m(b)}{16}[H^2-(1-m(q))a^2].$$
  Through three, $(H_1(X)-H_b(X))/(1-b^2)\le1/4$ since the numerator is $4(1-u)^3$ and each denominator factor $\ge4(1-u)(1-u/4)$, where $u=tX$ and $(1-u/4)^2\ge1-u$. $H_b'(X)\le(3+tX)/4\le13/16$. Convexity gives $D$ by tangent at $X$. Jensen then gives insertion $I\ge m(b)m(q)H^2/16$ since $q^2+a^2=r^2+H^2$. The fraction in $D$ is $<1/2$ for $x\le15/16$, also for $z\ge7/8$ since $x<1$. Else $\lambda\ge1/2$ and costs $\le21/40+29/64<1$. Hence clamping $D$ at zero is safe. Cost decreases with $\lambda$, bounded below as a parameter by $(x_L-z_H)_+/(1-z_H)$, using zero if $z_H=1$. $m(h)$ decreases in $th^2$.
* `seven_highz/verify.cpp:19–108`. $H\le1/32$ implies all old tails copy since $K(-U,z)\ge1/24$. Closed remaining $H$ charts meet at $5/16$. Sort $H>J>L>O$. Old $E(u)$ maximizes four-path upper gains over every permutation of sorted $u,L_H,J_H,H_H$ for $O\le u$. Candidate $F(l)$ omits fourth confirmations and uses $O\ge l$. Fourth dissent margins $0$ after split, $-2,+2$ after agreement then confirmation, dissent respectively. Sixth continues to seventh only from $m=1$ on dissent or $-1$ on confirmation. Split $k=\lfloor7L_L/8\rfloor$ in grid units, compare $D+I+F(0)>E(k)$ and $D+I+F(k)>E(L_H)$, covering equality twice.

## Reproduction

`python3 scripts/verify.py`, then `.venv/bin/python3 -B` on `n7/core/verify.py`, `n7/positions/last_high.py`, `n7/positions/rank_partition.py` passed. Central `full01` batch source SHA-256 `a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244`. Run `.venv/bin/python3 -B n7/audit/first_seven.py --replay tmp/n7/independent_audit/full01` for 21 exact identities, seam tests, driver/log digests and all 21+6+2 chart records. All passed.

Each driver uses signed 64-bit fixed point with outward division, shared midpoint, strict acceptance and fatal subdivision guards. Direct gain sums stay below $2S$ in magnitude, products below $16S^2$. Wider secant expressions rely on `-ftrapv` and successful replay. Chart matching checks evidence integrity. The interval traversals and separately audited antecedents remain necessary.
