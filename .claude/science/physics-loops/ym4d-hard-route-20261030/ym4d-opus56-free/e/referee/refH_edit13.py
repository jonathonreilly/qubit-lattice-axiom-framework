# One-time wording edit of refH.md, section 3.3.
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
a = "speaks about correlations without stress slots and only about limits k → ∞ along the same X."
b = "speaks about ordinary correlations read in the moving frames X.U k, with no marked stress slots, and only about limits k → ∞ along the same X."
if s.count(a) != 1: print("COUNT", s.count(a)); sys.exit(1)
open(p, 'w', encoding='utf-8').write(s.replace(a, b)); print("ok")
