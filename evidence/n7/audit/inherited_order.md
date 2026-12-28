# Inherited five-voter dependencies

[65 source files](inherited.tsv) carry 57 distinct appendix labels. [All 163 linked citations](inherited_citations.tsv) yield 125 distinct file-to-file edges. Eighteen edges participate in cycles. [Proof order](inherited_order.tsv) separates the following inputs from later conclusions.

| Source | Dependency used |
|---|---|
| [AA, lines 41–56](../../abbreviated/rotation/large.md#L41) | Assume the two displayed slope bounds and $-J_-'\le1/16$ at line 56. [AG](../../abbreviated/rotation/general.md#L27) verifies activity and the last bound independently at lines 27–36, then supplies the displayed bounds using U and local derivatives. Only then apply the implication. |
| [AK](../../abbreviated/rotation/taylor.md#L3) and [AL](../../abbreviated/rotation/positive-tail.md#L3) | Import notation and parameter ranges from AJ through line 22, excluding its theorem and the implication invoking AK. AP also uses AL. [AN](../../abbreviated/rotation/residual.md#L28) defines its own polynomial $B$. AJ line 91 compares the baseline to that polynomial when applying AN. |
| [AC](../../abbreviated/active/split.md#L131) and [AH](../../abbreviated/active/unrestricted.md#L200) | The quartic and scalar lemmas require the substitutions and inequalities being tested, independently of their eventual signs. They return the signs to the parent proofs. |
| [AQ](../../abbreviated/bitonic/fullw.md#L81) | The split endpoint lemma uses the setup and the conditional derivative definition. The exchange uses the lemma before integration. |
| [I](../../abbreviated/exchange/small-z.md#L58) | V uses the history estimates through line 57. The final integration uses V. |

[Checker](inherited_order.py) verifies archive identities, linked references, selected unlinked dependencies and reachability of all parts from the five block conclusions. Each setup row includes only prior formulas in the given span. The [assembly](../../abbreviated/README.md#L45) uses these comparisons in [five.md](five.md). The archive's two PDFs and change log provide no additional premises. Acyclicity checks the order of use. The separate block arguments establish the inequalities.
