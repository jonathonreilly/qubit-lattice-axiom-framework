# round 24: one sentence in the log on the last full reading of section 16 (exact match, asserted)
p = "log18.md"
s = open(p, encoding="utf-8").read()
old = "  In parallel I went through the main text and Appendices A and B line by line again, and found no wrong step.\n"
new = ("  In parallel I went through the main text and Appendices A and B line by line again, and found no wrong step.\n"
       "  After the last changes I read section 16 once more from beginning to end and recomputed the steps and constants by hand (B.8, B.9, C.8 and C.9 were read, but recomputed only in part). Nothing had to be corrected.\n")
assert s.count(old) == 1
s = s.replace(old, new)
open(p, "w", encoding="utf-8").write(s)
print("ok")
