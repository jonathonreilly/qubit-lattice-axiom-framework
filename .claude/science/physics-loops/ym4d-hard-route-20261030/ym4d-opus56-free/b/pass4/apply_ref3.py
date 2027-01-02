# corrections after referee 3 (work/ref3/report.md, section (c)); each replacement must match exactly once
def edit(fn, pairs):
    t=open('before_ref3/'+fn).read()
    for a,b in pairs:
        assert t.count(a)==1,(fn,t.count(a),a[:100])
        t=t.replace(a,b)
    open(fn,'w').write(t)

edit('s00.md',[
('"Left as mine" means that neither I nor the two referees found it earlier in the record,','"Left as mine" means that neither I nor the referees found it earlier in the record,'),
('criterion and dichotomy: row 737. A better trace: critic141.md (2.9 below) | the direct contraction inequality; the bounds on all 63 ratios |',
 'criterion and dichotomy: row 737. The better trace Theta of 2.9, with its contraction (1/100, factor 70) and the neutral gap from one box: rows 731/732 (there W_kappa), 2281 section 6.2, 2432 Theorem 3 (c) | the contraction for the neutral traces N_j themselves; the bounds on all 63 ratios |'),
('| validity for every size from u >= 2, D >= 3 |','| Theorem E from u >= 2 on; the form of Proposition 10 with the traces N_j |'),
('| special case in critic141.md, section 5 | the general statement |',
 '| row 731, Proposition CL (the three traces symmetric in the axes); critic141.md, section 5 (planes through one axis) | the statement without assuming axis symmetry |'),
('| 8.9 | With unequal thin sides pure SU(2) itself loses the gap of Theorem W; with equal thin sides the gap in units of the side is not monotone | ARGUED (one loop, Monte Carlo) | the physics is known in general terms | the shape condition, and its use as a test sharper than U(1) |',
 '| 8.9 | With unequal thin sides pure SU(2) itself loses the gap of Theorem W. With equal thin sides the gap in units of the side is not monotone | ARGUED (one loop, Monte Carlo); the second statement GUIDE | the mechanism (tachyonic instability of the twisted vacuum), and for SU(N) with equal sides the condition N ~ 1/g | the shape condition for unequal sides, and its use as a test sharper than U(1) |'),
('Let F be log Z or log Theta (2.9; Theta needs no assumption on the electric fluxes). Any one of these, at one box, gives a gap\n(for Theta: a gap on electrically neutral states) at that coupling, of order 1/(size of the box), on arbitrarily large cubes. The last column is the largest side needed for SU(2) in units of\n1/sqrt(sigma), by a dilute-gas GUIDE with remembered masses.',
 'Let F be log Z or log Theta (2.9; Theta needs no assumption on the electric fluxes). Any one of these, at one box, gives a gap\n(for Theta: on electrically neutral states) at that coupling, of order 1/(size of the box), on every cube of integer side at least a fixed multiple of the box: the largest side of the box itself for (E0) to (E2)\n(row 2245 section 1; critic141), a larger fixed multiple for (E3) and (E4) (96u for (E4)). For Theta, (E0) is row 2281 section 6.2 and row 2432, Theorem 3 (c). The last column is the largest side needed\nfor SU(2) in units of 1/sqrt(sigma), by a dilute-gas GUIDE with remembered masses.'),
('Two earlier versions of this file overstated what was new; both times the referee found it.','Three earlier versions of this file overstated what was new or missed a credit; each time the referee found it.'),
])

edit('s02_9.md',[
('### 2.9 A better symmetric trace (not mine: critic141, section 1; checked by hand)','### 2.9 A better symmetric trace (not mine: W_kappa of row 731, later critic141, section 1; checked by hand)'),
('Phi_Theta(2D) <= 70 Phi_Theta(D)^2. By (iv) the excited sum of Theta bounds the neutral excited sum, so the conclusion is a neutral gap, as in section 3, without Lemmas 2 and 4.\n',
 'Phi_Theta(2D) <= 70 Phi_Theta(D)^2. By (iv) the excited sum of Theta bounds the neutral excited sum, so the conclusion is a neutral gap, as in section 3, without Lemmas 2 and 4.\n\n'
 'All of this is on file. Theta is W_kappa, the "kappa" or "Pfaffian" trace of the record: rows 731/732 (gap-flux-exercise.md, C5, 8.3, 8.4: Lemma W there is (i) to (iii), Theorem S-w carries a bound on the excited sum from one\n'
 'box to all larger ones), rows 737 and 1161, row 2281 section 6.2 (the contraction just stated, with the same constants), row 2432 Theorem 3 (c) (the gap from one box), and Lean (Stage0 kappaWeight; Stage3 rectangularTorusData; I\n'
 'did not compile it). In the continuum: Aharony, Seiberg, Tachikawa, arXiv:1305.0318 (cited by referee 3; I did not open it). I took it for critic141\'s until referee 3 found the older source.\n'),
])

edit('s06.md',[
('the trace Theta of 2.9 with its positivity in every frame, a one-box criterion for it, and a\n  neutral criterion that does not ask which flux pattern holds. I missed these notes until the third pass.',
 'a one-box criterion for the trace Theta of 2.9 (the trace itself is row 731), and a\n  neutral criterion that does not ask which flux pattern holds. I missed these notes until the third pass.'),
('Row 731: crossing X16, Theorem EV-L, and doubling laws for other ensembles.',
 'Row 731 (checked by row 732): crossing X16, Theorem EV-L, Lemma W and Theorem S-w: Theta = W_kappa, and a gap on\n  every cube of side at least 2N from an excited sum below 1/5041 at (N;(2N)^3). Row 2281, section 6.2 (checked by row 2297): Phi_kappa(2x) <= 70 Phi_kappa(x)^2 for Phi_kappa <= 1/100. Row 2432, Theorem 3 (c): the neutral gap from one box.'),
])

edit('s07c.md',[
('So a doubling scheme in all four directions\n  always contains the untwisted box, at maximal weight. (critic141, section 5, has the bound for twists on the planes through one axis, and shows that Theta is the only choice under stronger conditions.)',
 'So a doubling scheme that runs in all four directions\n  on one such combination contains the untwisted box, at maximal weight. (critic141, section 5, has the bound for twists on the planes through one axis, and shows that Theta is the only choice under stronger conditions.\n  Row 731, Proposition CL: the only admissible combinations symmetric in the axes are Z, the sum over all 64 twists, and Theta.)'),
])

edit('s10.md',[
('critic142 and orientation141 compare the averages over eight twists on the same two boxes and allow r <= 1/122, while the\nhypothesis below implies r <= 1/299. What stays with Proposition 10 is every D >= 3, and one page.',
 'critic142 and orientation141 compare the averages over eight twists on the same two boxes and allow r <= 1/122 (my\ncombination of the second bound of critic142 (1) with the first row of critic141\'s table; printed there: 1/358 for M >= 64, 1/108 for M >= 1024), while the hypothesis below implies r <= 1/299. By 2.9, Theorem OF applied to\nlog Theta is also a last-fold criterion with a neutral conclusion for every D >= 3, with the better constant 1/100. What stays with Proposition 10 is the condition on the traces N_j themselves, and one page.'),
])

edit('s11.md',[
('2. **critic141, section 1. Holds:** the identity (2) there, Theta = sum_B Tr(P_B T_B^t) in every frame, and the domination ||T_B|| <= lambda_0.',
 '2. **critic141, section 1. Holds:** the identity (2) there, Theta = sum_B Tr(P_B T_B^t) in every frame, and the domination ||T_B|| <= lambda_0. (This is Lemma W of row 731, already checked by row 732.)'),
])

edit('s12.md',[
('REF3_PLACEHOLDER',
'''- **Referee 3** (fresh subagent, for 2.9, 7c, the new parts of section 8, 8.9, sections 0 and 11). Report: work/ref3/report.md.
  - *Mathematics:* (F4) in both sectors, Lemma Z, 8.4 to 8.7, Corollary W4, 2.9, 7c hold. It re-derived the one-loop formula of 8.9 and confirmed the entries it tested of the Monte Carlo table with its own code (the mass at beta = 4, n_2 = 1,
    n_1 = 4 and 6; the square fibre n = 4 at beta = 2.2 to 2.7).
  - *First steps that did not follow:* "on all larger cubes" for (E3), (E4) in section 0; a conclusion in 7c slightly too wide; for SU(N), N >= 3, a missing term in the finite-volume loop bound of 8.8; and the inference from the printed
    table to "not monotone" in 8.9. None carries weight. All corrected.
  - *Credits: WRONG a third time.* Theta (2.9) has been on file since row 731, with its contraction in row 2281 and its one-box criterion in row 2432; and the mechanism of 8.9 is known in the literature. I checked rows 731, 2281 and 2432 at the source; the
    referee is right.'''),
])
