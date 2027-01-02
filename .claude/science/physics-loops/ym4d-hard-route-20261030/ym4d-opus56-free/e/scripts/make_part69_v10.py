import io
src = io.open('work/v9-part6-9.md', encoding='utf-8').read()
def rep(old, new):
    global src
    assert src.count(old) == 1, (src.count(old), old[:90])
    src = src.replace(old, new)

rep("""**6.1 Better constants in one-box criteria.** With the present method nothing is left: Theorem 36 of row 2463 already takes infinitesimal steps, and 1/84.8 is where that
argument stops (re-derived by the referee). Section 4 bounds what any method can give that uses only torus data. (Earlier drafts of mine had other numbers here, 1/50 and 1/70. Both were wrong.)""",
"""**6.1 Much better constants in one-box criteria.** Theorem 36 of row 2463 already takes infinitesimal steps, and 1/84.8 is where that
argument stops (re-derived by the referee). The argument of 4.4 gives 1/84 and works for every u. Proposition W2 limits the thresholds of every method that uses only torus data; in the gas model of 4.2 that leaves about ten percent to gain in the size of the box (GUIDE). (Earlier drafts of mine had other numbers here, 1/50 and 1/70. Both were wrong.)""")

rep("""in beta (rows 677-696; nothing beyond 0.816).""", """in beta (rows 677-696; nothing beyond 0.816).

**6.19 More light levels to reach a smaller box (FAILS as a way to save size; GUIDE).** Theorem FL allows any fixed number m of light levels, so one could hope that a smaller box is enough for larger m. In the gas model of 4.2 the side does not become smaller: 3.5, 3.7, 3.8, 3.8, 4.0 in units of 1/sqrt(sigma) for m = 1, 2, 3, 4, 8.
The levels of a box come in towers, and the ceilings of 4.3 fall faster with m than the tail of a tower. For m -> infinity the test turns into a condition on the pressure (row 23 of 3.7).

**6.20 Other ideas looked at late and dropped (ARGUED).** (a) A Tomboulis-type decimation with a parameter that keeps Z exact gives an identity for Phi, not a bound; the missing inequality is again a comparison valid at all couplings. (b) The a-theorem says that the flow goes down, not how fast; it gives no lower bound on the speed close to a fixed point, and a Banks-Zaks theory is one.
(c) SU(2) with fractional 't Hooft flux on a small two-torus, or a Higgs field that breaks SU(2) at a high scale in an asymptotically free theory, are under control at small size only. The way from there to pure SU(2) at a large size has a possible phase transition on it, and excluding this is the crux again.
(d) Yang-Mills theory in AdS_4 (row 1005; arXiv:2512.00150): the curvature radius takes the place of the box, and small radius is under control. Reaching a large radius is again the same step.""")

rep("""check-november-pressure-carbon.md (part), next-plan-2524, next-plan-2533 and next-plan-2569 (the decision
sections).""", """check-november-pressure-carbon.md (part), next-plan-2524, next-plan-2533 and next-plan-2569 (the decision
sections). In the last pass, for 3.7 and section 4: FINISH.md, rows 2176 to 2194, 2456, 2466 to 2480 and 2569 to 2579; opus56-free-b.md, sections 9 and 10; cmtev-skeleton-r1.md, lines 80 to 112; solution.md of row 2466 and the notes joint9, single138, scalar140p, polynomial and critic141 of the Astra thread (statements only).""")

rep("""ym4d-fresh-attack-astra63/build.md (run 2453, 56,197 lines), the opening and sections 576, 578, 592 to 595, 1005, 1053, 1054; ym4d-method-transfer-astra63/transfer.md (run 2456, 54,255 lines), parts CXXIV, CXXV, CXXVII, CXXVIII, CXXXVIII to CXL, CCXLI to CCXLIII, CCCXLVI to CCCLII, CCCLXI to CCCLXIV, CDXXVII, and parts of others;""",
"""ym4d-fresh-attack-astra63/build.md (run 2453, 56,197 lines), the opening, sections 576, 578, 592 to 595, 1005, 1053, 1054, Theorems 142, 144, 479 and 499 with their proofs, and the statements named in 3.7 and 4.3; ym4d-method-transfer-astra63/transfer.md (run 2456, 54,255 lines), the summary (lines 1 to 625), parts CXXIV, CXXV, CXXVII, CXXVIII, CXXXVIII to CXL, CCXLI to CCXLIII, CCLXXXVI to CCXCVII (lines 34126 to 35563; most of the proofs),
CCCI to CCCXV (lines 35850 to 37230), CCCXLVI to CCCLII, CCCLXI to CCCLXIV, CDXXVII, the statements of every row of 3.7, and parts of others;""")

rep("""| Purity test on one box shape | critic141.md section 2 | proved there |""", """| Purity test on one box shape | critic141.md section 2 | proved there |
| A growth inequality that turns one small box into a gap at all sizes | (1957) and, sharper, (2036) to (2044) of run 2456; (E2), (E3) in free-b, section 9; rows 705 and 707 | proved there; 4.4 is a write-up with better numbers |
| Finitely many light levels are harmless | Theorems 142 and 479 of run 2453; (2064) to (2115) of run 2456 | proved there; refereed here (4.3) |
| The same in other forms | Theorem 144 of run 2453 (the continuum); (22), (63) of row 2466; joint9.md | proved there; no check found |
| A gap is stable under small changes, because a one-box or one-distance criterion is a strict inequality | Theorem CRIT (a) of row 709, Proposition CB of row 1008 | proved there; the continuum form is Corollary 4 |
| A gap from the strong-coupling side up to beta = 17/20 | (2008) to (2018) of run 2456 | proved there; refereed here, one repair (4.5) |""")
rep("""| Ceilings for one-box criteria | row 705, section 4; free-b, section 7 | see section 4 for my addition |""", """| Ceilings for one-box criteria | row 705, section 4; free-b, section 7 | see section 4 for my addition and the referee's |""")
rep("""- I found no proof of the gap for SU(2) at all couplings.""", """- *Around null energy (read in part by Referees I and J, not by me).* [arXiv:1610.05308](https://arxiv.org/abs/1610.05308) (Hartman, Kundu, Tajdini) derives the positivity of averaged null energy from causality for interacting theories and says that the argument does not immediately cover asymptotically free ones.
  [arXiv:1605.08072](https://arxiv.org/abs/1605.08072) (Faulkner, Leigh, Parrikar, Wang) gets it from relative entropy. [arXiv:1810.05706](https://arxiv.org/abs/1810.05706) (Cordova, Shao) has the commutator rule (1490) of run 2456, with an assumption on the operators that may appear; [arXiv:1703.10656](https://arxiv.org/abs/1703.10656) (Casini, Teste, Torroba) agrees with it. Run 2456 argues by hand and without that assumption.
- I found no proof of the gap for SU(2) at all couplings.""")
rep("""## 7. Smaller remarks (I do not claim they are new)""", """## 7. Smaller remarks (I do not claim they are new)""")
# order: move 6.19 and 6.20 behind 6.18
i = src.index("**6.19 "); j = src.index("**6.15 Excluding an infrared")
block = src[i:j].rstrip('\n')
src = src[:i] + src[j:]
k = src.index("## 7. Smaller remarks")
src = src[:k].rstrip('\n') + '\n\n' + block + '\n\n' + src[k:]
io.open('work/v10-part6-9.md', 'w', encoding='utf-8').write(src)
print(len(src))
