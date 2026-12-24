# round 26: date of the status line, closing line of the log; exact matches, asserted
def sub(path, pairs):
    s = open(path, encoding="utf-8").read()
    for old, new in pairs:
        assert s.count(old) == 1, (path, s.count(old), old[:70])
        s = s.replace(old, new)
    open(path, "w", encoding="utf-8").write(s)
sub("build/fill.txt", [("STATUS (23 December 2026, version 9):", "STATUS (24 December 2026, version 9):")])
sub("log18.md", [
 ("(B.8, B.9, C.8 and C.9 were read, but recomputed only in part). Nothing had to be corrected.\n",
  "(B.8, B.9, C.8 and C.9 were read, but recomputed only in part). Nothing had to be corrected.\n"
  "  At the end (24 December 2026) I went once more through the lines that were dropped (sections 6 to 14 and 17, entries (a) to (p) above). I found none that was dropped wrongly, and no new line for the isotropic crux. The file STOP in this folder says why the work ends here and what would reopen it.\n"),
])
print("ok")
