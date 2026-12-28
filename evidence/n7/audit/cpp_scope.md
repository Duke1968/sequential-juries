# Compilation inventory

[Dry dispatch](cpp_jobs.py) records compiler arguments and executable selections in a temporary extraction. Stand-ins only record routing. Real C++ dependency generation with `-MM` uses each command's defines and source paths to identify the active local includes. No dry execution contributes a certificate.

* [Jobs](cpp_jobs.tsv) cover 375 compiles of 340 distinct translation units across 196 shell invocations. The other three run Python. All scheduled compiles use `-O3 -std=c++17 -ftrapv`. Signed overflow, shifts and rounding require the separate arithmetic arguments.
* [Scope](cpp_scope.py) compares all 365 archived C++ inputs with their working copies. The [assignment](cpp_scope.tsv) includes 16 headers and `six_positions/bounds.cpp` by inclusion only. The eight other inputs cover two diagnostics, an instrumented inclusion, a reconstructed Python helper, its scan source and three searches.
* The hashes in both tables describe the original inputs. Only the [q4credit number parser](repair_joint.py) has changed. The reader accepts exactly that pair of old and new digests. The revised program reproduced all 14 default charts and their individual transcripts.
* [Seven-voter driver](../seven_nofifth/run.sh#L16) passes the directory to [bounds.py](../seven_smallpair/bounds.py#L38), which selects the local executable. The replay separately checks 150 enclosures and 146 easy acceptances. Treat this indirect invocation as a solver dependency.

Reproduce with the default invocations of the two scripts in the order above. Both must match the committed tables. This inventory establishes source coverage within the frozen package. It does not by itself validate a solver's inequalities.
