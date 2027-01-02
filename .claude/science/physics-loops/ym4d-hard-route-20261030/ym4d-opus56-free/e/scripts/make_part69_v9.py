import io
s=io.open('work/v6-part6-9.md',encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90])
    s=s.replace(o,n)
rep('''**6.14 Dropped early, after a short look (ARGUED).** Small pressure at one temperature as a seed (it is the box criterion again); Schroedinger-functional twists''',
'''**6.14 Dropped early, after a short look (ARGUED).** Schroedinger-functional twists''')
rep('''## 7. Smaller remarks (I do not claim they are new)''',
'''**6.16 Removing the loss in Corollary 2 by elementary means (FAILS; ARGUED).** One reading gives W(E)^2 <= e^{E t_0} S(t_0) for all E. Let X be the logarithm of the a priori bound divided by the reading; it is of order log t_0. A cutoff function with compact support in time can have a Fourier transform of size
exp(-s/(log s)^{1+e}). With such cutoffs the heavy states, up to energy X/t_0, are harmless at the time scale t_0 (log X)^{1+2e}, and the loss would be only a power of log log t_0. The step that fails is Lemma 6, from the vacuum vector to operators, for weights of this kind. At the energy E_1 where
the weighted norm is largest, the state that Lemma 4 has to treat has an energy of about E_1 t_0 (log X)^{1+2e} in units of the inverse size of the test function. Lemma 4 costs at least an exponential of this number, and the weight gains only e^{E_1 t_0}. For a general polynomial F the cost cannot be made less than
exponential, because of coherent states. The record's row 2576 optimizes over many scales and reaches the loss exp(-C (log t)^{1/2}). Section 3.7 says why only a monotonicity theorem is likely to remove it.

**6.17 Super Yang-Mills as an anchor for the pressure (FAILS; ARGUED).** For N = 1 super Yang-Mills with periodic gluinos the partition function Tr (-1)^F e^{-tH} in a box is an index, so the pressure of that theory vanishes at every scale. Give the gluino a mass M. At M = infinity the periodic pressure is the pressure of the pure
theory, so t^3 f(t) is the integral over M of the change of the gluino condensate with the length t of the periodic direction. A bound on this integral at one t would be the missing input. I found neither a sign nor a bound. The integrand needs the measure of the interacting theory at every M, and for M much larger than 1/t it is the
change of tr F^2 with t, that is, the pressure of the pure theory again.

## 7. Smaller remarks (I do not claim they are new)''')
rep('''FINISH.md, and the head or the result line of many other files. **The big build files:** ym4d-fresh-attack-b-astra63/build.md (15,104 lines), sections A-C, E, I, J, N.1, W, X, AL to AY, BC, BD, BN to BR, parts of BS to CF, the end of GC and GD, the headings of the rest, and CHECKPOINT.md of the same run;
ym4d-fresh-attack-astra63/build.md, section 576 only; ym4d-method-transfer-astra63/transfer.md, parts CXXVII and CXXVIII; transfer.md of run 2463, Theorem 36.''',
'''FINISH.md, and the head or the result line of many other files. In a later pass, for the table in 3.7: rows 2453 to 2585 of FINISH.md on these lines, plan-2569-P-astra63.md (most of it) with the verdict of its check, check-november-pressure-carbon.md (part), next-plan-2524, next-plan-2533 and next-plan-2569 (the decision
sections). **The big build files:** ym4d-fresh-attack-b-astra63/build.md (run 2467, 15,104 lines), sections A-C, E, I, J, N.1, W, X, AL to AY, BC, BD, BN to BR, parts of BS to CF, the end of GC and GD, the headings of the rest, and CHECKPOINT.md of the same run;
ym4d-fresh-attack-astra63/build.md (run 2453, 56,197 lines), the opening and sections 576, 578, 592 to 595, 1005, 1053, 1054; ym4d-method-transfer-astra63/transfer.md (run 2456, 54,255 lines), parts CXXIV, CXXV, CXXVII, CXXVIII, CXXXVIII to CXL, CCXLI to CCXLIII, CCCXLVI to CCCLII, CCCLXI to CCCLXIV, CDXXVII, and parts of others;
transfer.md of run 2463, Theorem 36.''')
rep('''| Commutator bootstrap without supersymmetry | Theorem J, Theorem 1019, transfer.md CXXVII (see 3.0) | proved there, unrefereed |''',
'''| Commutator bootstrap without supersymmetry | Theorem J, Theorem 1019, transfer.md CXXVII (see 3.0) | proved there, unrefereed |
| A gap from one vacuum two-point function, and from one distance | Theorem AQ of run 2467; (1698) to (1704) and (2411) of run 2456; Theorem 1049 of run 2453; row 2576 (see 3.7) | proved there; only row 2576 has a check on file |
| A gap from a small pressure at one low temperature; such a bound is weaker than Phi <= 1/100 | Theorems 1022, 1662, 1731 of run 2453 with row 2480; (2410) of run 2456; BN to BR of run 2467; earlier, as a seed in one box, item Q4 of gap-phys-seed.md (line 195) and (N-phys) of row 1161 | conditional; the pressure bound itself is open everywhere |''')
rep('''| Rewrite SU(2) with an exact global non-abelian symmetry, then run the 2D engine | row 1016 | ten families, all fail |''',
'''| Rewrite SU(2) with an exact global non-abelian symmetry, then run the 2D engine | row 1016 | ten families tried, none works; its cross-check calls the route "unresolved, not closed" |''')
io.open('work/v9-part6-9.md','w',encoding='utf-8').write(s)
print(len(s))
