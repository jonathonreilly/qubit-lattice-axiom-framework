import sys
p = "work/section3-v7.md"
s = open(p, encoding="utf-8").read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        print("NOT FOUND or wrong count", n, "for:", old[:90].replace("\n", " | "))
        sys.exit(1)
    s = s.replace(old, new)

# 3.0 credits
a = s.index("- *The version without supersymmetry was in the record before mine, three times:*")
b = s.index("### 3.1 Setting")
s = s[:a] + """- *The version without supersymmetry was in the record before mine, three times:* Theorem J (record/ym4d-fresh-attack-b-astra63/build.md,
  lines 795-908), Theorem 1019 (record/ym4d-fresh-attack-astra63/build.md, section 576) and part CXXVII of
  record/ym4d-method-transfer-astra63/transfer.md (from line 15759). These do not come from Xu: the first run says that it found his paper later (its line
  4623), and the other two files do not cite it. **An earlier version of this file called the idea new. That was wrong:** my text search had not covered the build files.
- *The step from operator norms to one vacuum two-point function* (Theorem VT below) is Theorem AQ of run 2467, in the first of these
  files, lines 3427-4026 (author gpt-6.3-astra). A usage limit stopped that run on 16 December. The result was not refereed, its row in
  FINISH.md does not mention it, and outside that run I found no file that does (its CHECKPOINT.md does). Sections AT and AU of the same file sharpen it: there only
  the curl of the momentum density enters, that is only the spin-two part of the stress tensor. **I think this line of results is the best formulation of the crux in the
  record for the continuum theory**, so I checked the chain up to AQ and wrote the proof out again in one piece.
- *Mine:* the check; a shorter proof; the form with one distance (Corollary 2, a small sharpening of the record's (AS.3)); the stability statement (Corollary 4);
  the form with one temperature in 3.6; and the version of section 10, which uses translations only. The interval (0, 1/(2R)), where the record has (0, 1/(4R)), comes from
  Xu's last step with the momentum in place of the energy. It has a price: (N) is needed for p_j on the whole Hilbert space and (G) for all fields, while the record needs them only
  on the closed span of the polynomials in the p_j applied to Omega. (With that weaker input the factor 2 cannot be avoided: for a free scalar field of mass m this span contains only even
  numbers of particles, so it starts at 2m.) The hypotheses for Yang-Mills were located by the record's section AR; I checked them again in the release (3.5).

""" + s[b:]

# 3.1 last line
rep("All this holds for the gauge-invariant local fields of any Poincare covariant theory with a stress tensor and polynomial energy bounds.",
"""All this holds for the bosonic gauge-invariant local fields, on the closed span of their polynomials applied to Omega, of a Poincare covariant theory with a unique vacuum, if every field
of the family obeys polynomial energy bounds and the stress tensor is a symmetric conserved local field whose charges generate translations and rotations on the family. The free scalar field and
the free Maxwell field are examples without a gap.""")

# 3.2 restatement
rep("""Let S(t) = max_j <Omega, p_j(0) e^{-tH} p_j(0) Omega>. This is the vacuum two-point function of the momentum density at Euclidean time distance t.
""",
"""(V) is not a reduction of the gap. In this setting it is equivalent to it: a gap gives (V) for large R (Corollary 3), and by Lemma 6 condition (V) is, up to constants, the operator condition of Lemma 7.
What is gained is that only the vacuum two-point function of one field enters.

Let S(t) = max_j <Omega, p_j(0) e^{-tH} p_j(0) Omega>. This is the vacuum two-point function of the momentum density at Euclidean time distance t.
""")
rep("**Corollary 1.** (V) follows from", "**Corollary 1 (the record's (AQ.2)).** (V) follows from")
rep("**Corollary 3 (a power law decides).**", "**Corollary 3 (a power law decides; the record's (AQ.1)).**")
rep("with c_1 > 0 depending only on L.\n", "with c_1 > 0 depending only on L, alpha, chi, and C_1 depending on the theory.\n")

# labels
rep("**Lemma 1 (a smooth inverse; the record's AM.2).**", "**Lemma 1 (a smooth inverse; the record's AM.1 to AM.3).**")
rep("Put **D = 1 - tau B**. Then 0 <= D <= 1, and:", "Put **D = 1 - tau B**. Then 0 <= D <= 1, and (the record's AL.3 with Theorem AM, (AN.10) and AM.3):")
rep("**Lemma 5 (filter).**", "**Lemma 5 (filter; the record's J.2).**")
open(p, "w", encoding="utf-8").write(s)
print("ok", len(s))
