import io
src = 'work/section3-v9.md'
dst = 'work/section3-v10.md'
s = io.open(src, encoding='utf-8').read()


def rep(a, b, cnt=1):
    global s
    assert s.count(a) == cnt, (s.count(a), a[:120])
    s = s.replace(a, b)


def cut(start, end, new):
    """replace the text from the marker start (included) to the marker end (excluded)"""
    global s
    assert s.count(start) == 1, (s.count(start), start[:100])
    i = s.index(start)
    j = s.index(end, i)
    s = s[:i] + new + s[j:]


# ---------------------------------------------------------------- 3.0
cut("**As a kind of statement, almost nothing here is new.", "- *The idea* is Section 7", """**As a kind of statement, almost nothing here is new. The record has criteria of this kind many times, partly in stronger forms, and I found most of them only after my proof was
written. Three earlier versions of this file claimed too much.** Section 3.7 lists them side by side.

""")
cut("- *The step from operator norms to one vacuum two-point function*", "The interval (0, 1/(2R)), where AQ has", """- *The step from operator norms to one vacuum two-point function* (Theorem VT below) is in the record at least three times: Theorem AQ of run 2467 (first of these files, lines 3427-4026); parts CCXLI to CCXLIII of run
  2456 (transfer.md, lines 29437-29700), which use the spin-two part alone and give a gap 1/(4R) from one window of distances up to R; and sections 585 to 595 of run 2453 with Theorems 1048 and 1049 (lines 34604, 34656). None
  of them had been refereed. The proof below follows AQ.
- *One distance or one temperature* is also on record: (1713), (1718), (1730), (1803), (2410) and (2411) in run 2456, and Theorems 1022, 1662 and 1731 in run 2453. The last two have been checked by a second model (row 2480 of
  FINISH.md). Several of the plans of 18 to 23 December (for example rows 2498, 2528 and 2569) use criteria of this kind as their targets.
- *The stability statement* (Corollary 4) is new here only in its continuum form. Its lattice form, for any family of models with a parameter, is on record and checked: Theorem CRIT (a) (gap-mid-max.md, line 193; row 709) and Proposition CB (gap-outside-box-max.md, line 122; row 1008).
- *Mine:* the check of the chain AL-AQ, by me and by a referee (section 11); a shorter proof in one piece, from hypotheses that are listed in 3.1; the continuum form of Corollary 4; Theorem TP in 3.6, a variant that is weaker than the record's (1730) but has other inputs; the table in 3.7;
  the version of section 10. """)

# ---------------------------------------------------------------- 3.2
rep("Let S(t) = max_j <Omega, p_j(0) e^{-tH} p_j(0) Omega>. This is the vacuum two-point function of the momentum density at Euclidean time distance t.",
    "Let S(t) = max_j <Omega, p_j(0) e^{-tH} p_j(0) Omega>. This is the vacuum two-point function of the momentum density at Euclidean time distance t. (In every application here Omega is also invariant under spatial rotations. Then the three functions are equal.)")
rep("**Corollary 2 (one distance is enough).** By (N) there is C >= 1 with S(t) <= C(1+t^{-2d}).",
    "**Corollary 2 (one distance is enough).** By (N) there is C >= 1, a function of the two constants in (N), with S(t) <= C(1+t^{-2d}).")
rep("The record's (2411) claims the statement without any loss; see 3.7.)",
    "The record's (2411) claims the statement without any loss, for the October construction and with the positivity of null energy; (1713) and (1803) come close to it without null energy. See 3.7.)")
rep("(the maximum over j in S_i is taken before the integral).",
    "(the maximum over j in S_i is taken before the integral; when every Omega is rotation invariant, S' is the mean of the two-point function of one p_j).")
rep("**Corollary 6 (the record's (AS.1)).**", "**Corollary 6 (the record's (AS.1); compare (2229) of run 2453).**")

# ---------------------------------------------------------------- 3.5
rep("| the public theory is made from this record | Comparators/Existence/Solution.lean, line 60 |",
    "| the public theory is made from this record | Comparators/Existence/Solution.lean, line 60 for the selected sector, line 62 for every sector |\n| along each increasing sequence of volumes there is a refinement with its own limit | YangMills/Existence.lean, lines 39 to 46 |")
rep("(The record's sharpest\nforms, with a fixed threshold and without any loss, are in 3.7. They would replace the right side by a constant times t_0^{-8}.)",
    "(The record's sharpest\nforms, with a fixed threshold and without any loss, are in 3.7. They would replace the right side by a constant times t_0^{-8}. They were written for another construction, the October one. According to Report H their short-distance inputs are in the November release as well, though not in its public statement.)")
rep("(an operator norm on all low-energy states). But by Corollary 3 it is equivalent to the gap in the end.",
    "(an operator norm on all low-energy states). But it is not a reduction. For one sector it is equivalent to the gap, by Corollary 3. For the mean over the sectors I know this much: the crux gives a gap in at least half of the sectors, and a common gap of all sectors gives the crux.")
rep("once one correlation function falls below a fixed fraction of its scale-invariant value, it decays exponentially.",
    "once one correlation function lies below a fixed fraction of its scale-invariant value, in the weighted sense of (V), it decays exponentially.")
rep("The proof of the gap in the 2D O(4) model has two halves:",
    "The proof of the sharp mass bounds in the 2D O(4) model ([OpenAI preprint of 23 September 2026](https://github.com/openai/math/tree/main/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026); known to me through the record, which says that it did not check every line, cmtei-littools-luna.md, line 23) has two halves:")

# ---------------------------------------------------------------- 3.6
cut("*Credit.* That is on record.", "*Definitions.* Fix one infinite-volume limit", """*Credit.* That one temperature is enough is on record several times, partly in stronger forms.

- Theorem 1731 of run 2453 derives a gap in every vacuum sector from Pi(t) <= eps at one t together with a condition on the pressure at shorter times. Row 2480 reports a second-provider check of it, conditional on the package of averaged null energy inequalities in sections 859-908 of that run and on its other
  inputs, and also the statement that this hypothesis is strictly weaker than Phi <= 1/100. (Pi(t) = t^4 p_1(t) there is t^3 f(t) here.)
- Without null energy: (1730) with (1743) of run 2456 (lines 30051 and 30232) loses only (log T)^4 and gives a common gap with a lower bound. It is for SU(2) and the October construction, and it uses estimates of Sussman and Alpöge. Theorem 1022 of run 2453 (line 33743) loses (log t)^3 and has a condition at a second time. I know
  of no check of either.
- (2410) of run 2456 loses nothing. It uses null energy, SU(2), the October construction and the estimates of Sussman and Alpöge (3.7).

Earlier versions of this file presented first "one temperature is enough" and then "a power saving at one temperature, without null energy" as new. Both claims were wrong. Theorem TP below is weaker than (1730) in its loss and in its conclusion. What is left for it: it covers every group of the November construction, it needs
one temperature and no second condition, and it rests on other sections, AT to AW and BN to BR of run 2467 (lines 4119-4470 and 6006-6333 of its build file). These use A.2, F, I, J.1, X.3, AM, AP.5, AR, AX.1, AY of the same run and a bound for centred cells from the Lean release. I re-derived AV (an exact inequality on the
lattice) and AW (a local test for a gapless sector), and I read AT, AU and BN to BR. Referee D followed the proof of (C) below step by step and saw no failing step (refD.md, 2.1); it took AM to AP as given and only read A.2, F, I.2, J.1, AR and AY.

""")
rep("*Definitions.* Fix one infinite-volume limit of the construction, and the sequences of spacings a and of physical sides P of the spatial torus that lead to it. All limits below run through these sequences, and the vacuum sectors are those of this limit. The bare coupling is beta(a,P), and the transfer operator is T = M Pi/||M||, where Pi projects on gauge-invariant functions. Put\n\n  Z_{a,P}(t) = Tr T^{t/a},   f(t) = liminf_{P -> infinity} liminf_{a -> 0} P^{-3} log Z_{a,P}(t).",
    "*Definitions.* Fix one infinite-volume limit of the construction: one run, one increasing sequence of physical sides of the spatial torus, and the refinement P_1 < P_2 < ... along which the limit, and so the probability measure mu on the vacuum sectors, is taken, with its spacings a. All limits below run through these sequences, and the vacuum sectors are those of this limit. (This matters. Nothing excludes that another\nsequence of volumes has another limit, and (C) below is proved only along the volumes of the limit whose sectors are counted.) The bare coupling is beta(a,P), and the transfer operator is T = M Pi/||M||, where Pi projects on gauge-invariant functions. Put, with t/a rounded up,\n\n  Z_{a,P}(t) = Tr T^{t/a},   f(t) = liminf_{P -> infinity} liminf_{a -> 0} P^{-3} log Z_{a,P}(t).")
rep("then more than half of the vacuum sectors, in the measure mu, have a gap. c and t_* depend only on theta and on the common ultraviolet constants of the construction.",
    "then more than half of the vacuum sectors of this limit, in the measure mu, have a gap. c and t_* depend only on theta and on the common ultraviolet constants of the construction. The theorem gives no lower bound for the size of the gap.")
rep("Then a_0 = 0. By (AW.1), a_j does not decrease with j, because W(v)/v^3 does not decrease with v, and a_j <= 3j + C with a common C, because W(1) is bounded and\nW(v) >= c v^6 for small v (this is the curl form of Theorem VT, read backwards).",
    "Then a_0 = 0. a_j does not decrease with j, because W(v)/v^3 does not decrease with v (the paragraph after (AW.1), from (AU.2)). By (AW.1), a_j <= 3j + C with a common C, because W(1) is bounded and\nW(v) >= c v^6 for small v (this is the curl form of Theorem VT, read backwards).")
rep("**Lemma B (PROVED: one box is enough to check (P)).** Fix the lattice spacing and the coupling.",
    "**Lemma B (PROVED; a bound on f from one box and the free energy per site).** This is (541) of run 2453 (line 9005), and check-november-pressure-carbon.md, section 2.1, uses it in the same way. Fix the lattice spacing and the coupling.")
rep("""F >= 0. This gives the first claim. For the second, log ||M|| for the spatial box P'^3 is the limit of (1/n) log Z(n a;P'^3), so it is at least phi (P'/a)^3, and log Tr T^{t/a} = log Z(t;P'^3) - (t/a) log ||M|| <= F(t;P'^3). QED
""", """F >= 0. This gives the first claim. For the second, log ||M|| for the spatial box P'^3 is the limit of (1/n) log Z(n a;P'^3), so it is at least phi (P'/a)^3, and log Tr T^{t/a} = log Z(t;P'^3) - (t/a) log ||M|| <= F(t;P'^3). QED

*The same without phi (PROVED; Lemma 451, (967), of run 2453).* Lemma B needs phi, a quantity of the infinite lattice. One spatial box alone gives a slightly weaker bound. Let g(t;L_1,L_2,L_3) = log Tr T^{t/a} for the spatial box with these sides. For L > t the number g/(L - t) does not increase when the side L = L_i grows. Hence
f(t) <= (B - t)^{-3} liminf_{P'} liminf_a log Tr T_B^{t/a} for every B > t, where T_B is the operator of the box B^3 at the coupling beta(a,P'). With B = 2t: t^3 f(t) <= log Tr T_{2t}^{t/a} in the same limits. *Proof.* Fix the other two spatial sides. Let zeta(s,L) = log Z for the sides s (time) and L. It is symmetric in s and L and convex in each, and
zeta(s,L)/L does not increase with L. Let Lam(L) = lim_s zeta(s,L)/s be the log of the top eigenvalue, in units a = 1; it is convex, and Lam(t) <= x := zeta(t,B)/B by symmetry. For t < B <= L convexity gives Lam(L) >= Lam(B) + (L-B)(Lam(B) - x)/(B-t). So
g(L)/L = zeta(t,L)/L - t Lam(L)/L <= x - (t/L)[Lam(B) + (L-B)(Lam(B) - x)/(B-t)] = (1 - t/L)(B x - t Lam(B))/(B-t) = (1 - t/L) g(B)/(B-t). QED
(work/scripts/companion_bound_check.py: no violation in 18,278 exact cases on the 2D Ising torus.)
""")
rep("So the crux of the brief implies (P): if Phi(D) <= 1/100 at one physical size for all small a (at the couplings of the construction), then",
    "So the crux of the brief implies (P): if Phi(D) <= 1/100 at one physical size for all small a, at the couplings beta(a,P') for arbitrarily large P' of the sequence, then")
rep("  F(t;P^3) <= c t^{-theta} (P/t)^3 for all small a,\n",
    "  F(t;P^3) <= c t^{-theta} (P/t)^3 for all small a, at the couplings beta(a,P') for arbitrarily large P',\n")
rep("(Row 2480 of the record makes the same comparison for Theorem 1731.)",
    "(Row 2480 of the record makes the same comparison for Theorem 1731. FINISH.md calls this part of the check \"not independent\", because the checker's own committee had made the claim. And the comparison holds on a common family of couplings only: the 1/100 criterion of the record is an October statement, and no bridge between the two releases is proved, check-november-pressure-carbon.md, line 254.)")

# ---------------------------------------------------------------- 3.7
new37 = io.open('work/sec3-7-v10.md', encoding='utf-8').read().strip('\n')
assert s.count('### 3.7 Map of the one-scale criteria') == 1
s = s[:s.index('### 3.7 Map of the one-scale criteria')] + new37 + '\n'

io.open(dst, 'w', encoding='utf-8').write(s)
print(len(s))
