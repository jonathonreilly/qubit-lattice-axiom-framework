import io,sys
p='R34.md'
t=io.open(p,encoding='utf-8').read()
def sec(start,nxt):
    a=t.index(start); b=t.index(nxt,a+5); return a,b
def put(start,nxt,new):
    global t
    a,b=sec(start,nxt); t=t[:a]+new.strip('\n')+'\n\n'+t[b:]

put('## 2106 ','## 2107 ',r'''
## 2106 gap-shen-aniso-astra62.md (range 77-149; the file has 148 lines)
- Read: 77-148 whole; 1-76 skimmed for the setting (Shen's theorems 25-28, mark law 30, one-square test 43-69).
- Proved: the number of candidate mark chains of size l from a fixed square is at most 1554^(l-1) (stated 73, count finished at 77);
  P(S in R) <= q_8(t)^|S| in every free box at isotropic coupling t (79-91); endpoints 1/8100 < b_8(1/3108) < 1/7900 and
  1/4100 < b_8(1/1554) < 1/3900 (107-116); p_1(1/2) = 0.654 (133). I re-did the moments in 107 (126515/64): correct.
- Why it stopped: the probability of ONE mark is already above 3/5 at beta = 1/2 (148), while any sum over prescribed chains needs it below
  1/3, and Shen's rate needs 1/6 (69). 146: "The binding step is Shen's demand for a single $q$ small enough to pay for all prescribed
  chains." The stop holds for that sum, not for the switching inequality itself.
- Does it act at beta_K -> infinity? Two statements in the setting part are free of a small isotropic coupling:
  * 30: |Cov(w_p,w_p')| <= 2 P(p <-> p') "with no smallness condition". Empty at weak coupling: a face is marked with probability
    1 - exp(-t(2 + X^1 + X^2)), about 1 - e^(-4t), so the connection probability tends to 1.
  * 26 (Shen's Theorem 1.2): in d = 4 two disjoint planes (12 and 34) may have ANY finite coupling; the other four couplings must be at most
    b_*(4), about 1e-4. My kill: on a lattice with spacings a_1..a_4 the tree-level couplings obey
    beta_13 beta_24 = beta_14 beta_23 = beta_12 beta_34 = (4/g^2)^2, so all four mixed couplings small means g^2 large. No weakly coupled
    trajectory, isotropic or not, enters this window.
  The window was on file before and after this row and was never carried to equal couplings: `library/gap-brainstorm2-max.md:173` and `:228`
  ("It is a toy: the mixed planes are at strong coupling, so it is not near the continuum limit."); row 2072
  (`library/gap-exit-astra62.md:293`, `:459`); row 2080 (`library/gap-phi-engine-astra62.md:251`, mixed couplings up to 2^(-30); the step to
  v = b_j is its (9), line 220, open at 252); row 1189 (`library/gap-mini-solve-b-fable.md:223`, the corner where both planes are flat:
  "ARGUED: route S2 does not reach (N-phys)"); `library/cmtew-crux-fable-5-2.md:238` ("Where it stops: the isotropic torus."). A different
  path (spatial coupling from 0 up to the temporal one) was tried in `library/cmtey-crux-neon.md:246` and stopped on the sign of the integrand
  (Monte Carlo guide); its solvable corner was refuted in `library/cmtey-crux-neon-check.md:454`.
- Named and not done: (a) 105 "Optimality of the upper count 1554 and the eight-class majorant is open." (b) 146 "The true connection
  probability at long distance and the neutral spectrum remain open at $1/2$." Both at fixed coupling, and 1/2 was later covered by
  other means (2116-2119). Later work on the switching sum itself: not found (search "2611.39042", "replica switching",
  "gap-shen-aniso", "row 2106"; only registry entries, `library/test-registry-b.md:218`, `library/test-registry-k-t09.md:114`).
- The Lean replay left pending at 144 was done (FINISH row 2106).
''')

put('## 2108 ','## 2109 ',r'''
## 2108 gap-seed1-astra62.md (range 1-367; the file has 366 lines)
- Read: whole.
- Proved: derivative identity for the cubic defect, d/dbeta Phi_q(n) = 6 (qn)^4 (<x_p>_n - <x_p>_{qn}) (49-53, every beta);
  exact l^1 norm of the nonconstant link characters of the one-link update of a marked plaquette, K = (115 R(2b) - 4 R(4b) - 9 R(6b))/32
  with R = I_2/I_1 (173-213); K < 1 exactly below the root beta_* of (4), 3/4 < beta_* < 4/5 (274-282; 0.7734 is quoted at
  `gap-seed1b-astra62.md:10`); full-group control at 1/2 (285-315).
- Why it stopped: kill rule, K(1) = 1.26 >= 1 (220-234, 366).
- Named and not done: 350-351 "This leaves open cancellations after spatial averaging, between successive updates, and between the two Wilson
  laws."
  * "between successive updates": tried in row 2112 (two ordered heat baths, stops at 0.8446) and row 2120 (signed walk sum, stops at 0.8222).
  * "after spatial averaging": not found as a separate test (search "spatial averaging", "averaged over translates"). It would still be a
    contraction over finitely many lattice steps, and K(beta) -> 102/32 > 1 for beta -> infinity because R -> 1.
  * "between the two Wilson laws": this one is not tied to a coupling of order one, because 49-53 holds at every beta. It is on file as the
    comparison of one local mean on two tori: `library/gap-crux-skeleton-combined.md:777-784` (M3-C1 SIGN, status OPEN),
    `library/cmtey-crux-fable.md:473-491` ("every tool I have bounds one mean on one torus; none compares two tori to accuracy D^(-4)
    without a convergent expansion", 490-491), `library/cmteh-signedext-opus.md:140-146`. See "Near misses".
- Weak coupling: otherwise only the consumer list at 91-99 (what a passing family of cutoffs would give). No estimate.
''')

t=t.replace('''- Named and not done here: 369 "Replacing that expression by an upper bound which keeps the vertex contractions would change step 3."''',
'''- Named and not done here: 368-370 "Replacing that expression by an upper bound which keeps the vertex contractions would change step 3."''')
assert '368-370 "Replacing that' in t

old='''- Weak coupling: nothing. (The brief's hint "with a weak-coupling part" does not apply to 2107 or 2115; both are the cell expansion only.)'''
assert old in t
t=t.replace(old,'''- Weak coupling: nothing. (My task message expected "a weak-coupling part" in 2107/2115. There is none: both notes are the cell expansion
  at beta <= 14/25 only. The branch repair is row 2126, and it has none either.)''')

old='''does not cover odd periods, and does not move the calibrated band". Odd periods: tried in row 2126 (below).'''
assert old in t
t=t.replace(old,'''does not cover odd periods, and does not move the calibrated band". Odd periods: the full KP sum was tried in row 2126 (below). For
  the seed itself the question was closed later in one line, by monotonicity of the pressure in the side
  (`library/cmtei-signedseams-astra62.md:148-154`: Phi_2(D) <= (D/E)^4 [Phi_2(E) + Phi_2(2E)/16], E = 2 floor(D/2); I checked it by hand).''')

put('## 2120 ','## 2121 ',r'''
## 2120 gap-seed1c-astra62.md (range 1-82; the file has 81 lines)
- Read: whole.
- Proved: the Haar-averaged signed trace of closed non-backtracking walks with SO(4) transport still grows like 5^m on every fixed torus
  (39-53), so the separate first-harmonic walk series needs 5 I_2(beta) < I_1(beta), beta < beta_* in (0.822, 0.8226) (55-75).
- Why it stopped: kill rule at beta = 1, L(1) > 6/5 (67, 77, 81). The cause is the nearly flat complementary field (47). The stop holds and
  was later proved uniform in the volume (Lemma L, `library/gap-exercise-fable-2128.md:48`, corrected scope at 56-57).
- Named and not done: 77 "it leaves open cancellations with the higher Haar moments at repeated visits, or cancellations performed directly
  between the two volumes."
  * repeated visits: exact node weights 1/(n+1)! are Lemma W of `library/gap-crux-fable-2127.md:15`; as a route it is R2 of
    `library/gap-exercise-fable-2128.md:67` ("no method is known to me") and it is still listed open in
    `library/gap-flatprice-check-opus.md:218`; visit weights in weaker form were used on the way to 0.8165
    (`library/cmtey-crux-astra63-mini.md:38`). Fixed coupling.
  * directly between the two volumes: same references as for 2108. No estimate found.
- Weak coupling: nothing. The kill mechanism (a nearly flat environment is the worst case) is the generic situation at weak coupling, so the
  whole family of expansions in the selected links is a strong-coupling tool.
''')

put('## 2121 ','## 2122 ',r'''
## 2121 gap-decim-carbon.md (range 1-78; the file has 77 lines)
- Read: whole.
- Stated as proved by one author, never checked: geometry of the complementary link pair U: 4-regular, no contractible cycle shorter than 8
  links, U meets every elementary 3-cube in a forest (31-36); exact weight on U after integrating the selected pair (40-42); exact leading
  term on 2x2 patches (44-46); every 3-cube integral is constant in U (47-48); Theorem 2.1, a two-stage KP criterion whose stage 1 must
  converge uniformly in U (51-58).
- Why it stopped: TWO reasons. (i) A usage limit: the note ends at "Status: In progress" (5) with no falsifier run and no RESULT; FINISH row
  2121 says "STOPPED 2026-12-03 05:58Z after 110 minutes: agy returned 'Individual quota reached".
  (ii) The lead then closed it by the note's own criterion F2a (68, 73), because row 2120 had already proved L(1) = 5 r_1(1) > 6/5.
  Reason (ii) is right for this scheme at beta = 1: stage 1 is not uniformly convergent in U above 0.8222. The lesson drawn from it was too
  strong and was corrected in `library/gap-exercise-fable-2128.md:57` (0.8222 is the tree value of one relaxed series).
- Named and not done: F1 the exact patch coupling J_4 and the 6-cycle sum (66); F2b the spin-wave threshold beta_sph(G_S) = 4 G_0(G_S) on
  4^4, 6^4 and Z^4 (69); F3 the two-stage test at 7/10 and 4/5 (70). Code for all three exists
  (`record/ym4d-decim-carbon/decim_check.py`: Green's function from 420, `run_falsifiers` from 482, F2b at 534-537, F3 from 539), but the
  folder holds no output file, and no later note reports the numbers (search "decim_check", "J_4(", "beta_sph", "girth 8", "row 2121"). A Monte
  Carlo guide for the question behind F2b is in `library/gap-exercise-fable-2128.md:51` (flat exterior looks ordered at 0.9 and 1).
  All are fixed-coupling and were overtaken by the endpoint 0.8165.
- Does it act at beta_K -> infinity? No. ARGUED by me, not proved: the representation (40-42) is exact at every beta, but above the
  ordering point of the O(4) model on the 6-regular graph G_S the selected links at a flat U have massless modes, so the effective action
  on U is long range. U is not a coarser hypercubic lattice, so the step cannot be repeated. The same step exists for U(1)
  (XY model on G_S) and sees no difference between the groups.
''')

old=t[t.index('- Named and not done: 131 "This test leaves open a sum that keeps correlations'):t.index('- Weak coupling: the inequality 43-51 holds at every beta')]
t=t.replace(old,'''- Named and not done: 131 "This test leaves open a sum that keeps correlations between neighbouring sites." FINISH row 2122 calls this the
  eligible repair and says it was "folded into the next crux attempt" "rather than run separately". That attempt, row 2127, uses the majorant of
  2122 only as a cited input to a density argument (`library/gap-crux-fable-2127.md:24`, `:32`), and its domain-monotonicity variant is row 2140, item
  B (`library/gap-ineq-search-astra62.md:15`, `:29`). A later no-go for prices per directed incidence is
  `ym4d-method-transfer-astra63/transfer.md:24118`. A sum over neighbouring sites jointly, at beta = 1: not found.
''')

old=t[t.index('  Later: not found (search "gap-branch-repair", "row 2126", "odd winding"'):t.index('- Weak coupling: nothing. All of it is the face or walk expansion at beta <= 13/20.')]
t=t.replace(old,'''  Later: the KP sum with odd winding, the selection question and the recount: not found (search "gap-branch-repair", "row 2126", "odd winding",
  "odd period", "two-sided selection", "selection exists"). The use for which odd periods mattered, the seed on odd cubes, was settled without them in
  `library/cmtei-signedseams-astra62.md:148-154` (monotonicity in the side). The note itself says the gap and purity readouts need only even
  periods (180-183).
''')
io.open(p,'w',encoding='utf-8').write(t)
print(len(t))
