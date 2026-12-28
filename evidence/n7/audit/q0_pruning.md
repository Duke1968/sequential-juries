# No weak voter, initial exclusions

**44 products rechecked.** Baseline `a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244`. [Independent checker](q0_pruning.py) after the project and seven-voter gates

```sh
.venv/bin/python3 -B n7/audit/q0_pruning.py --replay tmp/n7/independent_audit/high01
```

| Driver | Excluded words | Closed eighths $j,i=4,\ldots,7$ | Visits | Centered | Exchange | Depth |
|---|---:|---|---:|---:|---:|---:|
| [Opening, 5–43](../q0open/verify.cpp#L5) | 120 | $j:x$, both $c,d$ orders | 20,818,554 | 5,716,620 | 4,692,661 | 34 |
| [Fifth, 8–59](../q0fifth/verify.cpp#L8) | 60 | $j:w,i:a$ | 7,815,729 | 2,239,157 | 1,667,718 | 35 |
| [Fourth, 8–60](../q0fourth/verify.cpp#L8) | 30 | $j:w,i:c,j\le i$ | 2,745,626 | 1,355,867 | 16,951 | 28 |
| [First, 8–59](../q0first/verify.cpp#L8) | 30 | $j:w,i:x,i\le j$ | 8,952,664 | 2,996,508 | 1,479,829 | 29 |

The opening row assumes [strongest fourth, weakest suffix voter last](../positions/final_three.md#L8). With strongest third, [increasing opening](../q0down/README.md) and [decreasing final pair](../suffix/README.md) leave $180=60+30+30+60$ words. The last 60 have $e$ of rank zero.

## Clipping and scores

Closed children share midpoints. Visits minus twice the accepted leaves plus roots count trimmed calls, 1,995 only in [fifth, mode 1](../q2sixlow/verify.cpp#L7). This uses [third-position exclusion](../third_halves/README.md#L3) at $\max(y,w,c)\le2/3$ and [suffix dominance](../suffix_all/README.md#L16) at $15e\ge7a+8c$. After a split, two dissents leave a live tie below $w/2<a$, proving strictness. The additional dissent floor never exceeds half.

[Midpoint scores](../q2sixlow/verify.cpp#L54) stop at $k+|m|=8$. [Old](../q2open/old.hpp#L10) and [Tree](../u7xy/verify.cpp#L7) telescope moment increments through four. Old adds $-(v-W)_+^2/W$ on copying. [Engine](../u3weak/verify.cpp#L18) retains the unchanged posterior until quota or exhaustion of informative abilities. Branch hulls include equality. Slot zero is differentiated after recursion. [Permutation pullback](../q2sixlow/verify.cpp#L30) and [opening pullback](../q1open/verify.cpp#L19) retain scale and seventh derivatives. The enlarged exchange boxes cover both swapped coordinates.

## Opening reversal

[Swap](../seven_fourinc/verify.cpp#L8) uses [supporting lines](../q1open/README.md#L24) and the [pair moment bound](../six_fourinc/moment.md#L9). For $D=4-kT$, $G=4+4k-k^2(1+T)$, the active slope $f=1-(1-T)G/D^2$ satisfies
$$
D^3f_k=-4(1-T)(2-k)(2+T),\qquad D^3f_T=G(4-2k+kT)+(1-T)k^2D .
$$
[Weighted propagation](../seven_first/high.cpp#L35) preserves mass $\le Jv$ since $vP_\pm\le K_\pm$. The probability secant costs at most $3J/4$ after weighting. Across $u<h\le v$, use $v(h-u)\le h(v-u)$. [Gain and posterior secants](../six_front/verify.cpp#L22) include copied limits.

## Arithmetic

[Center arithmetic](../t4zc/verify.cpp#L3) uses [signed quotients](../six_positions/bounds.cpp#L9) and [monotone endpoints](../early_two/verify.cpp#L20) at $2^{26}$. [Reversal conversion](../u7yx/verify.cpp#L31) floors lows and ceils highs at [$2^{24}$](../five_positions/fifth.cpp#L8). Physical denominators stay positive since $v_k\le1-2^{-k}$. Interval division guards and signed overflow traps remain computational dependencies. No additional exclusion is assumed from diagnostics. Upstream position and suffix results require separate verification.

