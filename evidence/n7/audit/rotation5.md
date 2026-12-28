# Inherited strongest-second rotation

Write $R=$ [rotation/](../../abbreviated/rotation/), $A=$ [active/](../../abbreviated/active/). Inputs include [A, F](../../abbreviated/README.md#how-the-comparisons-follow). Write $p=x/2$, $u=K(-p,1)$ and $o=K(u,h)$.

| Domain | Independent check and source lines |
|---|---|
| $h\le U$ | K [low](../../abbreviated/low/README.md#L19) 19–65, 69–144. Ability and zero-scale changes respectively spread signed posteriors and magnitudes at fixed means. The chord and both endpoint deficits pass, including $B=1$ at $h=z$. |
| $h>U,\ x\le h,\ z\le o$ | R/split 13–38, 54–87, 110–139 uses R/agreement 31–45, 68–108. Compression preserves mass times magnitude, increasing gain. Both discriminant tests pass. At $z=o$ the old remaining gain vanishes. |
| $h>U,\ x\le h,\ z\ge o$ | R/assembly 18–43, 46–91 uses R/large 25–66 and R/general 27–40, 49–63, 70–88, 92–124. Supporting-line loss $2zO_-/3$. Multiplying by $3o/4$ cancels $\Delta T$. AG, AI, AK, AL, AM, AP, AN and AO bounds pass independently. |
| $h>U,\ x>h,\ z\le o$ | A/agreement 68–93, 105–166, center 45–86, split 27–56, 96–137, quartic 134–151. Checked $nR-P^2>0$ under the activation chord and its $l=0$ match to U. |
| $h>U,\ x>h,\ z\ge o$ | A/unrestricted 18–44, 118–165, 189–200 and scalar 8–14. Vertex loss $4(v-2/3)_+^2/3$. Swapping $x,h$ enters AJ because $K(h/2,1)<U$. |

[Four-observation transfer](../four_rotation/README.md#L21) follows for $z\le C$. Choose $w$ below every reachable posterior after four votes in both orders. The old unanimous branch copies, including equality. The improved order forfeits only the suppressed fourth gain.

All 56 checks passed via `.venv/bin/python3 -B n7/audit/rotation5.py`. [The checker](rotation5.py) clears positive denominators and tests exact Bernstein signs. It recomputes Taylor tails from $\Gamma$ by three polynomial divisions. These tests bypass auxiliary coefficient tables. Individual table entries remain unaudited.
