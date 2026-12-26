import io
P="work/pass2/R38.md"
s=io.open(P,encoding="utf-8").read()
NEW = """### Second check: what is still wrong in the current `review.md`

Done after the lead had applied my first Table check. Line numbers are those of the version with 881 lines, md5 a7d13e3ef25ef4ee1eef156a98182ea3; the words in quotation marks find the place if the lines have moved.
Points 1 to 5 go back to mistakes in the first version of this report. No verdict on a row changes and no point creates a candidate.

1. **L751 (rows 2084-2089), "Three proposed runs were never made".** Wrong for "the ball of effective actions past 1/2": done in kind in rows 2194 (F:2282; checked in row 2197, F:2283) and 2195 (F:2523), for the Wilson weight plus bounded local terms at 7/10, 4/5 and
   816009490/10^9. The same results are already in section 3 of the review ("Effective actions at the strong end"). Two runs were never made: the bridge criterion with a corrector, and block updates tested on invariant functions.
2. **L684 (N3), "Nine of these leaves were never attacked".** Wrong for M3-C2: rows 1017 (F:1108, "The rigidity half FAILS in every soft form") and 1028 (F:1119), checked in rows 1019 and 1030 (F:1110, F:1121), attacked it before the skeleton was written, and the skeleton cites them (L787-L789).
   Too strong for M3-A: it is what the stiffness engine is built to supply (`gap-p4-slab-carbon.md` L52; `gap-uvfix-astra62.md` L90). The old count of seven was right: M2c, M3-L2, M3-L3, SLAB-PER, M3-F0, M3-F2, M5-Sigma. For M2c the right words are "no row after the skeleton";
   classes of coarse laws were the subject of rows 1948 to 1966 (check 2059 L152).
3. **L661 (N3), "a few more leaves that nobody took up: E3 for groups other than SU(2), N2, O3 and M1f".** Only M1f is left ("The tensor and limit arguments remain author-only", check 2059 L133). E3 asks only for groups that E2 does not cover (skeleton L608-L609), and the release read in row 2062 covers every closed
   unitary matrix group with simple Lie algebra (F:2147; not replayed by the lane). O3 says "settle in E2" (L657): the release has an OPE with a power-bounded remainder; agreement with perturbation theory to all orders is open (`cmte-target-opus.md` L38). N2's three-point test is formula (Y) of row 2520
   (`plan-2514-S-plus-astra63.md` L459-L498; author only, check 2521 leaves it open).
4. **L680 (M5-P), "a class of boundary data that is closed under conditioning ... never written down".** For one-wall slabs it is on file: C_pin (row 2235, `cmteg-shortstep-fable.md` L50-L51; closure from row 2078, Theorem 3.2, checked in row 2082). Missing are the version for the cells of a tiling and the curl energy that adds up over cells.
5. **L231 (row 2015), "A signed sum over an unbounded family is named and untried (L112)".** The note proves it for one winding family, (1) (`gap-gbntool-astra62.md` L17-L25, L82). Untried are "other windings and contractible supports" (L82).
6. **L765 (rows 2108, 2110, 2112), "bound a one-step response uniformly in the exterior".** None of the three does. Each number is the threshold of a necessary test at special exteriors. The line says so for 2110 only. Row 2108 tests central links (`gap-seed1-astra62.md` L124-L131), row 2112 one balanced base point
   (`gap-seed1b-astra62.md` L29-L31: "A pass on these exteriors alone gives no bound on the two periodic means").
7. **L167 (Item 4), "should start from these two and not from (F)".** The two forms are not on a par. The weighted form also needs "An early neutral trace bound" (`gap-drift-check-opus.md` L306-L308; `gap-direction-1201-fable.md` L178), and the anchor gives only exp(S_0 n^4/8) - 1 (`cmtek-uvanchor.md` L284-L286). N4 needs none. N4 is the better start.
8. **Smaller.** L770 (row 2127): the author lacks a majorant "for which it is plausible and that survives C1" (`gap-crux-fable-2127.md` L112); the review drops the second half. L487 (T6), "At strong coupling a neutral form of it is proved": only as beta -> 0 in a fixed box, for doubling in time (`gap-band-carbon.md` L87-L93, (1.7)).
   L757 (row 2081), "a seed or stronger than one": (11) of the note is an input that a seed does not supply (L710-L746); that it implies a seed, or more, is not shown.

Tested again with wider search words, and standing: the Fisher metric (row 2033) and (V) against the neutral excess (row 2085) were never tried; the bridge criterion with corrector never ran; M5-Sigma and its kill test never ran; M3-F2 was never written; M3-L2, M3-L3 and M3-F0 were never reached
(`cmteh-windowtool-opus.md` L307, L348); no direct attempt at SLAB-PER was found; P6 and a run in three dimensions first (row 2085 L84) were not found either.

"""
a="## Not read\n"
assert s.count(a)==1
s=s.replace(a,NEW+a)
old="- `review.md`: L317-L429, L535-L603 (tests T1 to T3, T8 to T10) and L766-L826 were only searched for my row numbers.\n"
assert s.count(old)==1
s=s.replace(old,"- `review.md`, version of 881 lines: L325-L438 and L546-L609 (tests T1 to T3, T8 to T10) and section 3 from \"Explicit weak endpoint\" on were only searched for my row numbers.\n")
io.open(P,"w",encoding="utf-8").write(s)
print("ok",s.count("\n")+1)
