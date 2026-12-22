# Records the replication check. Run from the repository root: vhs assets/demo/verify-dark.tape
Output assets/demo/verify-dark.gif
Set Shell "bash"
Set FontSize 16
Set Width 1100
Set Height 440
Set Padding 20
Set Theme "GitHub Dark"
Set TypingSpeed 45ms
Env PS1 "$ "
Hide
Type "set +m; set -o pipefail" Enter
Type "clear" Enter
Show
Type "python -m pytest -q tests" Sleep 500ms Enter
Wait+Screen@60s /passed/
Sleep 1500ms
Type "python scripts/multi_seed.py | tail -3" Sleep 500ms Enter
Wait+Screen@120s /sla_compliance_pct/
Sleep 1500ms
Type "git diff --quiet HEAD -- output/multi_seed.json && echo 'multi_seed.json: identical to the committed file'" Sleep 500ms Enter
Sleep 4s
