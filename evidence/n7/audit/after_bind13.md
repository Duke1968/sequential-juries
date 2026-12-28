# Evidence after bind13

The [bind13 checkpoint](../../ado-n7-audit-in-progress-bind13.zip) extracted successfully. Its 2,484 files include the manifest, replay records, the frozen original and seven targeted revisions. Both receipts.py and bind.py passed against the extracted files. SHA-256 `f1af3fb23a907d4ed974aaab1850bb98d3e4c0517b34050d87538fa70a6b337f`.

### Fresh checks beyond the archive

| full01 driver | Matched panels | Reported visits | Maximum depth |
|---|---:|---:|---:|
| q2early/run | 16 | 29,311,101 | 40 |
| eight7middle/run | 16 | 137,912,871 | 48 |
| r4first/run | 16 | 182,171,620 | 66 |
| r4small/run | 10 | 6,677,478 | 43 |

These four matches extend the 113 completed shell entries in [bind13](evidence-bind13.tsv). They await inclusion in the next frozen inventory. The separate [r4 comparison](q4_44.md) matched all 50 source digests and both r4first and r4middle, including 32 r4middle panels and 4,835,925 visits. The [weighted exchange proof](weighted56.md) now has an [independent exact interpolation check](weighted56.py) for all seven polynomials. These local statements leave the full-domain proof audit open.

Run from the project root after the [verification gates](README.md). Raw outputs are under `tmp/n7/independent_audit`.

```sh
.venv/bin/python3 -B n7/audit/weighted56.py
.venv/bin/python3 -B n7/audit/q4_44.py tmp/n7/independent_audit r4first r4middle
```

| Record | SHA-256 |
|---|---|
| weighted56.py | `73ca53b02c2607edc67973ab9283ab9dfa88a11ee768d61543e3b0246f2f4fc7` |
| w56b.out | `12fa97f90df99374a238ef66f7f1562920d24ab98175e74b6320a1907ad697e7` |
| q4end01.out | `03d6017c4fe73b5c1b12ec2c57d8d4e143de7b594e5ddcd5fecf212e48c3a73c` |

### Next obligations

Verify the four-voter rotation, opening comparisons and five-voter middle exchange. Check the original weak-pair lifting and top-five inequalities against their exact uses. Reconcile all remaining interval runs including six_all and both final-three suffix cases. Incorporate the new script into the independent suites and pin these outputs in the next archive. Retain the original snapshot and prior evidence.
