import io
P="work/pass2/R38.md"
s=io.open(P,encoding="utf-8").read()
def rep(a,b):
    global s
    n=s.count(a); assert n==1,(n,a[:90]); s=s.replace(a,b)

rep("""checked in rows 1019 and 1030 (F:1110, F:1121); the skeleton cites both (L787-L789). No row after the skeleton took it up.""",
"""checked in rows 1019 and 1030 (F:1110, F:1121); the skeleton cites both (L787-L789). No row after the skeleton took it up.
  Both quotes are the authors' own verdicts. The cross-provider check in log row 1017 rejects one of its reasons ("R245's fixed-point inference and R282's blanket boundary-condition inference fail"); row 1028 took that up and ended at an open statement,
  (PLATEAU; c) (`gap-uv-rigidity-max.md` L354-L356), which the skeleton names inside this leaf (L788-L789). NOT TAKEN UP after row 1028 (search "PLATEAU": later texts only list it, for example `gap-direction3-max.md` L186, L271). It is no near miss:
  its author has "no mechanism" for it (L1086); for SU(2) nobody supplies a finite value c, and with a divergent ultraviolet value the condition behind it is the wall itself, given boundedness (L345-L346); one would still have to exclude recurrent elements with that value
  (`gap-uv-rigidity-check-astra.md` L366-L370); and a plateau is what free photons at one fixed coupling should show (L744), so it cannot see a gap.""")
rep("""class twists (skeleton L519);""","""class twists (skeleton L519); (PLATEAU; c) of row 1028 (inside leaf M3-C2);""")
rep("""they are marked "[Second check]" here, and what is still wrong in the current `review.md` is listed under "Second check" below.""",
"""they are marked "[Second check]" here. The points that were then still wrong are listed under "Second check" below, with their state.""")
rep("""### Second check: what is still wrong in the current `review.md`

Done after the lead had applied my first Table check. Line numbers are those of the version with 881 lines, md5 a7d13e3ef25ef4ee1eef156a98182ea3; the words in quotation marks find the place if the lines have moved.
""",
"""### Second check: points left after the lead had applied the first Table check

State: ALL EIGHT POINTS BELOW WERE APPLIED by the lead at 21:22 on 2026-12-23 (884 lines, md5 ce7278b88fe75cff36948eba9de38ddd). I compared the new wording with the sources; it is right except for the four small points listed after them.
Line numbers in the eight points are those of the version before (881 lines, md5 a7d13e3ef25ef4ee1eef156a98182ea3).
""")
rep("""Tested again with wider search words, and standing:""",
"""Four small points in the version of 21:22 (884 lines):

- **L686 (N3), "Seven of these leaves were not attacked by any row after the skeleton".** By the table's own row (L673, "none in this part") M3-C2 belongs on that list as well. Either name eight, or write that seven were never attacked as such and that M3-C2 was attacked only before the skeleton.
- **L673 (M3-C2), the quote "The rigidity half FAILS in every soft form".** It is the author's verdict. The cross-provider check in the same log row rejects one of its reasons, and the lead's note there says "the claim that the limit forgets the ultraviolet data is not established" (F:1108).
  Row 1028 took this up and ended at the open statement (PLATEAU), which nobody attacked later (see leaf M3-C2 above; no near miss). Quoted alone, the line says more than was shown, which is the fault that section 1.4 describes.
- **L662-L663 (N3).** M1f is unchecked rather than untouched: its author gives a proof, and row 2244 uses it (`cmteh-dressedshell-opus.md` L11). Of N2, rows 2520 and 2521 took up only the three-point coefficient, in formal perturbation theory; it is author only, and check 2521 leaves it open.
- **L768 (rows 2108, 2110, 2112), "For the whole group a bound is proved in 2110 at beta = 1/2 only".** Row 2108 has one too, 227/238 at beta = 1/2 (`gap-seed1-astra62.md` L287-L307).

Tested again with wider search words, and standing:""")
rep("""- `.tex` and `.lean` files were not searched; `.txt` and `.item` files only in the second check, by words.""",
"""- `.lean` files were not searched; `.txt`, `.item` and `.tex` files only in the second check, by words.""")
rep("""- `review.md`, version of 881 lines: L325-L438 and L546-L609 (tests T1 to T3, T8 to T10) and section 3 from "Explicit weak endpoint" on were only searched for my row numbers.""",
"""- `review.md`: tests T1 to T3 and T8 to T10 and section 3 from "Explicit weak endpoint" on were only searched for my row numbers. Of the lead's two later edits (21:18 and 21:22) I read the changed lines.""")
io.open(P,"w",encoding="utf-8").write(s)
print("ok",s.count("\n"))
