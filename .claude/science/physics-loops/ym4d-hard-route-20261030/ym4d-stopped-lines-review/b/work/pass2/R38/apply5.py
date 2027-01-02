# corrections of the second check to my own report (exact replacements, each must match once)
import io
P="work/pass2/R38.md"
s=io.open(P,encoding="utf-8").read()
def rep(a,b):
    global s
    n=s.count(a)
    assert n==1,(n,a[:90])
    s=s.replace(a,b)

# --- row 2048, existence leaves
rep("""other groups by an explicit port: never attacked (S6 of `cmtev-skeleton-r1.md` L100 says cited instead).""",
"""other groups by an explicit port: never attacked (S6 of `cmtev-skeleton-r1.md` L100 says cited instead).
  [Second check: this is no open leaf. L608-L609 ask only for groups "that E2 does not cover", and by row 2062 (F:2147) the release covers every closed unitary matrix group with simple Lie algebra. The lane did not replay the release.]""")
rep("""- N2 (L623) "a three-point test that sees f^abc": never done (search "f^abc", "three-gluon": only general remarks). No bearing on the gap.""",
"""- N2 (L623) "a three-point test that sees f^abc". No bearing on the gap. [WRONG at first, corrected in the second check: I had written "never done".] Row 2520 writes the first-order coefficient of such a three-point function,
  formula (Y), with "The remaining color sum is \\(\\sum f_{abc}^2\\)" (`plan-2514-S-plus-astra63.md` L459-L498). Author only: "So (Y) stays OPEN in this check" (row 2521, `plan-2514-S-plus-astra63-check.md` L294). It is formal perturbation theory,
  and its non-vanishing is a hypothesis there (L498). The short-distance law and a non-free clause for all groups are in the release as read in rows 2062 and 2208 (F:2147; `cmte-target-opus.md` L38).""")
rep("""- O3 (L655) "A's collar contraction test first": NEVER RUN (search "collar contraction", "collar test", "OPE remainder"). Ultraviolet only.""",
"""- O3 (L655) "A's collar contraction test first": NEVER RUN (search "collar contraction", "collar test", "OPE remainder"). Ultraviolet only.
  [Second check: the leaf says "settle in E2" (L657), and row 2062 did that: the release proves an OPE with a power-bounded remainder (F:2147). Only the agreement with perturbation theory to all orders stays open (`cmte-target-opus.md` L38, L88).]""")
rep("""M1f (L707) one-cell decay: never checked, dropped with form L.""",
"""M1f (L707) one-cell decay: never checked ("The tensor and limit arguments remain author-only (item 5 is outside this check)", check 2059 L133), dropped with form L.""")

# --- ultraviolet leg, band
rep("""- M2c (L741) K-uniform class: NEVER ATTACKED (named again only in check 2059 L129, L152 and in committee texts C-fable L331, D-opus L48).""",
"""- M2c (L741) K-uniform class: no row after the skeleton took it up (named again only in check 2059 L129, L152 and in committee texts C-fable L331, D-opus L48). [Second check: earlier rows did work on classes of coarse laws,
  1948/1952, 1953/1958, 1959/1960, 1962-1966 (check 2059 L152), and `gap-weak-step2-fable.md` L40 already asks for "a K-uniform class at the scale where y = y_a".]""")
rep("""- M3-A (L760) IR-LOSSY: NEVER ATTACKED as an estimate; only named again""",
"""- M3-A (L760) IR-LOSSY: no direct estimate. [Second check: "never attacked" is too strong. It is the target of the stiffness engine, "via Form A (`M3-A` + `M2b`)" (`gap-p4-slab-carbon.md` L52), and row 2079 fits that engine's exit to it
  (`gap-uvfix-astra62.md` L90).] Otherwise only named again""")
rep("""- M3-C2 (L786) RIGID: "Tool: none known." Nobody attacked it. Equivalent to the seed given boundedness.""",
"""- M3-C2 (L786) RIGID: "Tool: none known." Equivalent to the seed given boundedness. [WRONG at first, corrected in the second check: I had written "Nobody attacked it".] It was attacked BEFORE the skeleton, in row 1017 (F:1108: "The rigidity
  half FAILS in every soft form") and row 1028 (F:1119: "The lead's chain does not pass the wall"), checked in rows 1019 and 1030 (F:1110, F:1121); the skeleton cites both (L787-L789). No row after the skeleton took it up.""")
rep("""P1 and P2/P-c in the form of the ledger (a class closed under conditioning on the 3-skeleton; a normalisation additive over the cells of a tiling, `gap-crux-sketch-opus.md` L201-L202, "OPEN (design)") were NEVER WRITTEN DOWN as statements.""",
"""P1 and P2/P-c in the form of the ledger (a class closed under conditioning on the 3-skeleton; a normalisation additive over the cells of a tiling, `gap-crux-sketch-opus.md` L201-L202, "OPEN (design)") were NEVER WRITTEN DOWN as statements.
  [Second check: true for the cells of a tiling only. For one-wall slabs a class closed under conditioning is on file, C_pin (row 2235, `cmteg-shortstep-fable.md` L50-L51; from row 2078, Theorem 3.2, checked in row 2082).]""")
rep("""relation between the parity of the flux and its Casimir under W, and I have none." Not precise.""",
"""relation between the parity of the flux and its Casimir under W, and I have none." Not precise. [Second check: an older relative is on file, "Defect-angle class function (frame-averaged non-central twist)", row 859 (`gap-wall-vectors-max.md` L63).]""")

# --- rows 2086, 2087
rep("""3. L44-L46, Run 3: the effective-action ball (IR-X) past 1/2. NEVER DONE (no log row after 2086 has "IR-X" or "action ball"). It has no use by itself: entry of the blocked law into such a ball is the open part (rows 1957, 1964).""",
"""3. L44-L46, Run 3: the effective-action ball (IR-X) past 1/2. DONE in kind [WRONG at first, corrected in the second check: I had written "NEVER DONE"; my search words were too narrow]: rows 2194 (F:2282; checked in row 2197, F:2283) and 2195 (F:2523)
   prove polymer convergence for the Wilson weight plus bounded local terms at beta_0 = 7/10, 4/5 and 816009490/10^9. "a single-cell term can be at most about $10^{-137}$" at 7/10 (F:2283), so it does not serve as a landing pad.
   Entry of the blocked law into such a ball is the open part (rows 1957, 1964; F:2282).""")
rep("""(search "intact-block", "invariant test functions": last named in checks 2022, 2026 and here). Fixed coupling only.""",
"""(search "intact-block", "invariant test functions": last named in checks 2022, 2026 and here). Fixed coupling only. [Second check: older relatives exist. Row 832 is a numerical guide with 2^4 blocks and gauge-invariant observables, "Response row sum below 1 at
   beta 1, about 2.5 at beta 2" (`gap-next3-max.md` L40). Rows 750, 758: pair criteria for blocks fail on gauge-invariant functions for 1/16 <= beta <= 64 (`gap-brainstorm-max.md` L72, L253).]""")

# --- near misses, last paragraph
rep("""(11) of row 2081 (stronger than
the seed, L710-L746);""",
"""(11) of row 2081 (an input that a
seed does not supply, L710-L746);""")
rep("""bridge criterion with Stein corrector and the IR-X ball past 1/2 (row 2086);""",
"""bridge criterion with Stein corrector (row 2086; its ball of effective actions past 1/2 was done, rows 2194 and 2195);""")

# --- table check
rep("""Result: no verdict on my rows ("Rightly stopped", "Rightly parked", "Not a line of attack") has to change, and no correction creates a candidate.""",
"""Result: no verdict on my rows ("Rightly stopped", "Rightly parked", "Not a line of attack") has to change, and no correction creates a candidate.
The lead has since applied nearly all of these points. Some of them contained mistakes of mine; they are marked "[Second check]" here, and what is still wrong in the current `review.md` is listed under "Second check" below.""")
rep("""or stronger than a seed ((11), L665-L674, with
   the comparison L710-L746).""",
"""or an input that a seed does not supply ((11), L665-L674, with
   the comparison L710-L746). [Second check: I had written "stronger than a seed"; L710-L746 shows only that a seed does not give (11).]""")
rep("""None of them bears on the seed, so the conclusion of N3 stands. As a completeness check it covers the ultraviolet leg, the band and the engine only.""",
"""None of them bears on the seed, so the conclusion of N3 stands. As a completeness check it covers the ultraviolet leg, the band and the engine only. [Second check: E3, N2 and O3 were settled or taken up later, see the leaves above. Only M1f was left untouched.]""")
rep("""For the full group a norm below 2/5 is proved at beta = 1/2 only (L146). R:223 has it right.""",
"""For the full group a norm below 2/5 is proved at beta = 1/2 only (L146). R:223 has it right.
   [Second check: the same holds for the other two numbers. Row 2108 tests central links only, "a necessary test for a strict absolute contraction" (`gap-seed1-astra62.md` L124-L131). Row 2112 tests one balanced base point: "A pass on these exteriors alone gives no bound on the two periodic means" (`gap-seed1b-astra62.md` L29-L31).]""")
rep("""belong there too. Outside L715-L876 so do N2, O3, M1f and, for other groups, E3.""",
"""belong there too. Outside L715-L876 so do N2, O3, M1f and, for other groups, E3.
   [WRONG, withdrawn in the second check. The old "Seven" was right: M2c, M3-L2, M3-L3, SLAB-PER, M3-F0, M3-F2, M5-Sigma. M3-C2 was attacked before the skeleton (rows 1017, 1028), M3-A is the target of the engine M5, and of the leaves outside L715-L876 only M1f is untouched.]""")
rep("""**R:665 (M5-P)** does not say that P1 and P2 were never written down (`gap-crux-sketch-opus.md` L201-L202)
   and that P6 was never treated by itself.""",
"""**R:665 (M5-P)** does not say that P1 and P2 were never written down (`gap-crux-sketch-opus.md` L201-L202)
   and that P6 was never treated by itself. [Second check: too strong for P1. For one-wall slabs the class C_pin is on file (row 2235, `cmteg-shortstep-fable.md` L50-L51); missing are the version for the cells of a tiling, and P2.]""")
rep("""Outside the first one L112 names an untried way: a signed sum over an unbounded family. Fixed coupling.""",
"""Outside the first one L112 names a signed sum over an unbounded family. Fixed coupling. [Second check: I had called this way "untried". The note proves it itself for one winding family, (1) (L17-L25, L82); "The remaining sum includes other windings and contractible supports" (L82), and those are untried.]""")
rep("""block updates tested on invariant functions only (`gap-next-fable.md` L57). R:639 could add""",
"""block updates tested on invariant functions only (`gap-next-fable.md` L57). [WRONG for the ball, corrected in the second check: it was done in rows 2194 and 2195. Two runs were never made, not three.] R:639 could add""")
rep("""Also: the sign is proved at strong coupling for the neutral two-period form (row 1885, `gap-band-carbon.md` L87-L93),""",
"""Also: the sign is proved as beta -> 0 in a fixed box, for doubling in time only (row 1885, `gap-band-carbon.md` L87-L93; the constants depend on the box) [Second check: I had written "at strong coupling"],""")
io.open(P,"w",encoding="utf-8").write(s)
print("ok",s.count("\n")+1)
