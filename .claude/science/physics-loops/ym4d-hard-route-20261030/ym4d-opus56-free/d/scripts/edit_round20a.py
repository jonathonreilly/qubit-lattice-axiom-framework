# Repairs after referee Q (Section 5.5, Corollaries 8.3, 8.4).
def sub(p, pairs):
    s=open(p,encoding='utf-8').read()
    for old,new in pairs:
        assert s.count(old)==1, (p, s.count(old), old[:80])
        s=s.replace(old,new)
    open(p,'w',encoding='utf-8').write(s)
sub('work/new/sec5.md',[
 # 3. any twist: into the definition of the boxes
 ("A single twist in another coordinate plane is defined in the same way. The same definitions are used on Z^4 itself, with u in place of U.",
  "A single twist in another coordinate plane is defined in the same way, and so are twists in several planes at once: U(e + l_mu e_mu) = (-1)^{sum_nu n_{mu nu} eps_nu(e)} U(e) with n_{mu nu} in {0,1} and n_{mu nu} n_{nu mu} = 0. *Any twist* means any such choice; each period then acts by a sign transformation that is constant on the cells x + [0,1)^4, x in Z^4. The same definitions are used on Z^4 itself, with u in place of U."),
 ("\"Any twist\" in (S2) includes these. (In Appendix B the rules are local and commute with signs that are constant on cells; which twist the box has plays no role there.) Let w_g",
  "These are among the twists allowed in (S2). (In Appendix B the rules are local and commute with signs that are constant on cells; which twist the box has plays no role there.) Let w_g"),
 # 1. neutral = flip-even as well
 ("A vector is *neutral* if C_1 = C_2 = 1 on it.",
  "A gauge-invariant flip-even vector is *neutral* if C_1 = C_2 = 1 on it. (\"Flip-even\" is needed: on a finite base there is a flip-odd state with C_1 = C_2 = 1 which is almost degenerate with the vacuum, by the second half of (5.14).)"),
 ("(a) On all base sides M_4 >= 4sm every neutral state except the vacuum has E >= (2 - eta) omega_{2s}.",
  "(a) On all base sides M_4 >= 4sm every neutral flip-even state except the vacuum has E >= (2 - eta) omega_{2s}."),
 ("(b) On the base side M_4 = 4sm the lowest neutral E > 0 is at most",
  "(b) On the base side M_4 = 4sm the lowest neutral flip-even E > 0 is at most"),
 # 2. scope of the upper bounds
 ("Their gap is asymptotically twice as large, again uniformly in the cutoff and in the base.",
  "Their gap is asymptotically twice as large. The lower bound is uniform in the cutoff and in the base (Corollary 7.6 (a)). The upper bound is proved, for all cutoffs, at one base size (Corollary 7.6 (b)) and, for the lattice theories of Appendix B, in the infinite base (end of the proof of Corollary 8.4)."),
 # 5. the list of places in Proposition 7.5
 ("so w_g^{-1} g_3 almost commutes" if False else "So for k = 0 there are again four vacua, V^g and its images under the flips of the 3-links and of the 4-links, each with the stabiliser {1,-1};",
  "So for k = 0 there are again four vacua, V^g and its images under the flips of the 3-links and of the 4-links (they still differ by central gauge transformations of Z^4 that are constant on cells), each with the stabiliser {1,-1}; the paths of the comb do not meet the plaquettes at which the signs of the new twists sit;"),
 ("The proof is the same: Z^{tw} <= Z, because one can insert the flips one after the other, and the lower bound comes from Steps 3 and 2 (b), for the boxes with l_4 = s and 2s.",
  "The proof is the same: Z^{tw} <= Z, because one can insert the flips one after the other, and the lower bound comes from Steps 3 and 2 (b), for the box with l_4 = 2s."),
 ("the third with the flip of the 2-links, the last one with sig = C_1^a C_2^b.",
  "the third with the flip of the 2-links, the last one with sig = C_1^a C_2^b. In the third one M_1^sig(2s) is bounded from below as before, now on the box (2s,2s,s,k_4 s), whose side s is allowed in Steps 2 (b), 3 and 4 (a). The flips in the argument for the square root of the density are central gauge transformations here too."),
 # 6. small errors
 ("(5.15) with its charges against the determinant of the matrix L_0^g built from quaternions, 7 boxes and all g, to 3e-13.",
  "(5.15) with its charges against the determinant of the matrix L_0^g built from quaternions, 4 box shapes and all g, to 3e-13."),
 ("and tends to 2 only slowly, like 2 - C/m;",
  "and tends to 2 only slowly, like 2 - (log m + C)/(omega M);"),
])
sub('work/new/appB.md',[
 ("  c K^{-1} e^{-pi (K+2)} <= <v, e^{-tH} v> <= e^{-t E_n},   Ks <= t <= Ks + 2.\n\n So E_n <= (pi/s) (1 + 2/K) + (C + log K)/(K s), which is <= (2 + eta) pi/(2s) if K is large. []",
  "  c K^{-1} e^{-pi (K+2)} <= <v, e^{-tH} v> <= e^{-t E_n},   Ks <= t <= Ks + 2.\n\n So E_n <= (pi/s) (1 + 2/K) + (C + log K)/(K s), which is <= (2 + eta) pi/(2s) if K is large. []\n (The proof shows (B.10) also for the neutral flip-even gap of the lattice theories, for every N, in the infinite base.)"),
 ("Here L = 2s, and g(L) -> 0 means B -> infinity: the coupling at the thin scale is B + O(log log B).",
  "Here L = 2s, and g(L) -> 0 means B -> infinity: by perturbation theory the coupling at the thin scale is B + O(log log B) (ARGUED; it is not used)."),
])
print('ok')
