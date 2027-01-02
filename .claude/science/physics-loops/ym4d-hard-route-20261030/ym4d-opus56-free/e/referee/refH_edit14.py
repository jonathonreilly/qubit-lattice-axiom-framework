# One-time edit of refH.md: which statement makes the cell constant independent of the extraction order.
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
pairs = [
 ("The family C and hence the constant A of the cell bound are the same for all orders; whether the short-distance THRESHOLDS are the same for two different S is not stated and T does not need it.",
  "The family C is the same for all orders. By `Wcmain C` (level C: `havens_log`, `Trace.Target.main`) the constant A of the cell bound is then the same for all orders too; the exported field `F.room.copies : CellHyp C f` alone would allow A to depend on the order f. Whether the short-distance THRESHOLDS are the same for two different S is not stated. T needs neither."),
 ("The cell constant is the same for all volume sequences. Whether the short-distance thresholds are the same for two different limit tables S is not stated in Lean. T does not need it.",
  "By `Wcmain` the cell constant is the same for all volume sequences. Whether the short-distance thresholds are the same for two different limit tables S is not stated in Lean. T does not need it."),
]
for a, b in pairs:
    if s.count(a) != 1: print("COUNT", s.count(a), a[:50]); sys.exit(1)
    s = s.replace(a, b)
open(p, 'w', encoding='utf-8').write(s); print("ok")
