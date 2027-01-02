# One-time edit of refH.md: scope of the tree comparison, and the note that Continuum.lean is October only.
import sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
old1 = "None of the 62 and none of the 9 is a file that sections 1 to 4 cite for a hypothesis. So every tree-level verdict of sections 1 to 4 holds for November too."
new1 = ("None of the 62 and none of the 9 is a file that sections 1 to 4 cite for a hypothesis (checked mechanically over all Lean files named in this report, script `refH_cited.py`). "
        "So every tree-level verdict of sections 1 to 4 holds for November too. The one file cited in this report that November lacks is the endpoint `Nonperturbative/Continuum.lean`, which serves only as a citation, in 2.9 and 6 (2)(i).")
old2 = "(T 15076 cites these lines, but advises to keep an argument from inside the proof; that is not necessary.)"
new2 = old2 + " This route exists in October only: November has no file of this name."
for a, b in ((old1, new1), (old2, new2)):
    if s.count(a) != 1:
        print("NOT UNIQUE", s.count(a), a[:60]); sys.exit(1)
    s = s.replace(a, b)
open(p, 'w', encoding='utf-8').write(s)
print("ok")
