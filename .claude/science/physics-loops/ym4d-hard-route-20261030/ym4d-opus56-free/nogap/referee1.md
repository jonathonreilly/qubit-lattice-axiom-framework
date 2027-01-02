# Referee 1 (fresh subagent, had not seen my reasoning; read sections 0-7 of attack.md, 02:10-02:46)

Copied from its report by me; it wrote no file itself. Quotation marks: words of attack.md as it stood then.

Verdict: Theorems 1 and 2 correct (constants, inequalities, (E1), (E6) re-derived; one citation gap, item 15).
Theorem 3 false as worded, true with one more hypothesis (item 2).

First step that does not follow (sec. 1): "No gap is an infinite statement (all boxes). So no finite computation can ever prove 'no gap'."

1. That step, reused in 6.4 and 9. A gap is also a statement about all boxes; (E1) makes it finite. If cost 0 means a
   stable fixed point (3.1), entering its basin at one scale is a finite condition, and a Froehlich-Spencer type propagation
   theorem would finish outcome 1. Repair: "no finite list of warm boxes proves it; a counterpart of (E1) is missing". 95 %
2. Theorem 3: "Then Lam has an orthogonal basis". M speaks only about the 64 partition functions. A reflection acts trivially
   on their labels mod 2, so R on Lam does not follow. Counterexample: q = n_a^2 + .3 n_a n_b + 1.2 n_b^2 keeps all 64 positive in
   every box and has no orthogonal basis. Repair: assume in M that reflections act on Lam and reverse the electric-magnetic
   pairing. W_b - W_c also needs both twists in the same direction (k.m = 1); "is possible exactly if" should be "passes
   positivity exactly if". Other steps right. 95 %
3. 3.1 and 0.3: "A world with cost 1 or more is a world of type (V)"; "the lattice theory itself must lose its gap at some
   finite beta*". Only "cost 0 implies (U)" is argued. With cost >= 1 the sign of the O(a^2) term decides: in the 0-+ row the
   other side has two vacua, p near log 2, so type (U). 0.3 drops those worlds. Repair: one direction; "if coincidences are
   excluded". 95 %
4. Sec. 5: "pressure by the integral method | no". By my numbers a photon caps this at 2/3 of the ideal gas for SU(2). It reaches
   "around 90% of the SB limit" at 5 T_c (Giudice, Piemonte 1708.01216, sec. 3.3), which at those couplings excludes every
   photon, H included. Repair: "yes". 95 %.  The J=1 "no" rests on a sentence about the one-photon pole; the same section of
   Cox et al. sees the zero-momentum level follow the three-photon energy. The two-glueball test covers SU(3), SU(8), not SU(2).
   Repair: argue from small overlaps. 85 %
5. Missing consequence: the brief's third item, electric and magnetic plaquette sums anticorrelated on the time axis. It is
   the one listed consequence weakly coupled U(1) does not share: correlation -1 in a photon world, 0 for free photons, +.22 and
   +.33 measured at beta = 2.3 (december-logs, L2). Repair: add the row. 95 %
6. Sec. 7: a proof "cannot use only the properties in the left column, singly or together". "Together" is not shown: the lattice
   properties have another witness, and stress.md 8.1(4) says "No single example has both the exact local data of Wilson's theory
   and homogeneity". Zero-one law does not apply to U(1). Repair: "singly". 90 %
7. 6.2: "closed (div B = 0), so its static structure factor is of order |k|". In a superconductor B is closed,
   S = k^2/(2 sqrt(k^2+m^2)) and the bound is sqrt(k^2+m^2). The |k| is the photon's own: circular; non-percolating monopoles would
   not suffice. Repair: a lower bound on S(k) is a separate input. 99 %
8. 0.2: "the gap of pure Yang-Mills is put in as known" generalises one sentence about one of three scenarios. Its footnote 14:
   fermion masses typically drive the theory "toward the monopole and dyon points"; Luty and Rattazzi (hep-th/9908085) derive
   confinement there when small fermion masses dominate. Repair: show both corners in 3.3. 90 %
9. 6.1: "so a unique vacuum with a gap is excluded". positivity.md (F3) allows one with topological order. Repair: add. 99 %
10. Sec. 4: "the lowest scalar that can appear in the trace has dimension 8". The improvement term Box(f^2)/Lambda^2 has dimension 6,
   giving x^-12. 95 %
11. 3.1: "charges 1, 5, -7, -8, 9" allows a neutral local fermion (1-8+7=0), impossible in pure Yang-Mills. Repair: odd charges
   1, 1, 5, 11, -9, -9. 95 %
12. Sec. 5: "35 %", "56 %" are ratios to the glueball term; shares are 26 % and 36 %. 99 %
13. 6.3: "It does not see the difference between the groups, so it cannot decide." Circular: whether they differ is the question.
   "the order parameter is continuous at g_H = 0" is not Grady's wording. The limit-exchange objection stands. 95 %
14. Sec. 4: "O(2) variant: exponential". Four-photon states give a power, about x^-20. 90 %
15. Smaller, 95 %: sec. 1 "Everything below is derived from NC" is false (3-5 and Theorem 3 assume a photon). 0.5 "It is measured":
   measured are string tension and T_c, not the cold box. Theorem 1(c): the record's Theorem 2 gives h(beta) in G; a continuum cold
   box also needs its Theorems 5, 9 and (E5). 5.533 and 32.2 are rounded up (5.5327, 32.18).

U(1) verdicts: given and correct in Theorems 1-3, 3.2, table 4, 6.3. Missing in 3.1, 3.3, 3.5, 5, 6.1, 6.4 and most of 7. Wrong
mechanism in 6.2.

Checked: table 4's other numbers, the a-values, M_*, the 3.3 quotations are right. Luty-Rattazzi read through a helper. One rerun of
tensor_channel.py took 4.4 s. Report file not written by it. Quotes match the text of that time.
