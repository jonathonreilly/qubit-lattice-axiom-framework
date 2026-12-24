# edits of the round after referee 19 (simulation of the face, entry (o)); run once from work/
def rd(p): return open(p,encoding='utf-8').read()
def wr(p,s): open(p,'w',encoding='utf-8').write(s)
def sub(p,pairs):
    s=rd(p)
    for a,b in pairs:
        assert s.count(a)==1,(p,s.count(a),a[:80])
        s=s.replace(a,b)
    wr(p,s)

sub('../attack.md',[
 ("ARGUED (reasoned, not a proof), GUESS, FAILED.",
  "ARGUED (reasoned, not a proof), NUMERICAL (a simulation, not a proof), GUESS, FAILED."),
 ("massless scalar and finite string tension (recalled literature, not re-read). So area law + reflection positivity + a one-plaquette\naction cannot imply the neutral half. The neutral half needs input specific to the continuum trajectory.",
  "massless scalar and finite string tension (recalled literature, not re-read; at one adjoint coupling, 1.25, Gavai, hep-lat/9603003, found no first-order transition on lattices up to 16^4).\nFor sufficiently nonlinear plaquette weights and continuous gauge groups first-order transitions are proved in d >= 3 (van Enter and Shlosman 2005, abstract). The plain SU(2) Wilson weight has one as well\nwhen the couplings depend on the plane (NUMERICAL, section 18, entry (o)). So area law + reflection positivity + a one-plaquette\naction cannot imply the neutral half. The neutral half needs input specific to the continuum trajectory."),
])

sub('anchor3/r1.md',[
 ("At β_T = 0 this is Lemma A.2; I know of no substitute for β_T > 0, and I cannot exclude that there are first order transitions on the face at some β_T.",
  "At β_T = 0 this is Lemma A.2; I know of no substitute for β_T > 0, and none can work at all couplings: a simulation shows a line of first order transitions on the face, at β_M close to 1 and large β_T (NUMERICAL, Section 18, entry (o))."),
 ("For β_T = ∞ and d = 4 the one-loop flow gives a gap for all states at every β_M, of order e^{-11β_M} and nearly independent of the size of Y (ARGUED, see Section 18).",
  "For β_T = ∞, d = 4 and large β_M the one-loop flow gives a gap for all states, of order e^{-11β_M} and nearly independent of the size of Y (ARGUED, see Section 18). At β_M close to 1 this cannot be right, because of the transition just mentioned."),
])

sub('anchor3/q7.md',[
 ("what Theorem 7 needs is the box test.) I do not know the answer.",
  "what Theorem 7 needs is the box test.) I do not know the answer. A simulation (NUMERICAL, Section 18, entry (o)) shows that 𝓕 is not the whole quadrant: at β_T = ∞ there is a first order transition at β_M close to 1.05, and it continues to finite β_T. There two phases coexist, and the test fails in every box. So points with β_M and β_T both large lie behind this line, seen from the region of Theorem 2."),
])

sub('brief_section.md',[
 ("For beta_T > 3*10^(-5)/r(beta_M)^2 the gauge invariant states remain open, so this is not a mass gap.",
  "For beta_T > 3*10^(-5)/r(beta_M)^2 the gauge invariant states remain open, so this is not a mass gap. They cannot be controlled at all couplings: a simulation shows a line of first order transitions at beta_M close to 1 and large beta_T (numerical, section 18, entry (o))."),
 ("I do not know whether the test holds at any point with beta_M and beta_T both large; a one-loop calculation at beta_T = infinity suggests a gap (section 18).",
  "I do not know whether the test holds at any point with beta_M and beta_T both large. A one-loop calculation at beta_T = infinity suggests a gap for large beta_M, but only behind the line of transitions just mentioned, and with a correlation length of order e^(11 beta_M) (section 18)."),
 ("Whether the face model passes the box test at a point with beta_M and beta_T both large is open.",
  "Whether the face model passes the box test at a point with beta_M and beta_T both large is open; at beta_M close to 1 and large beta_T it does not (numerical)."),
])

E=r"""  (o) After the last full reading (23 December 2026): the first statement in this file that is not proved, a gap for the gauge invariant states on the face when beta_T is large.
  *It is false at some couplings (NUMERICAL).* The double face (beta_L = beta_T = infinity) has one spin g(x,y) per site and the weight exp(beta_M (1/2) tr U_p) on the four mixed planes only. A heat bath simulation (`facemc/face_mc.c`) shows a transition of first order at beta_M close to 1.05. The mean mixed plaquette has two branches, one from a disordered and one from an ordered start: 0.342 and 0.495 on 10^4 (beta_M = 0.974) and 0.402 and 0.532 on 14^4 (1.026), each for 15,000 sweeps; 0.387 and 0.520 on 16^4 (1.02); 0.420 and 0.530 on 24^4 (1.04); 0.434 and 0.531 on 32^4 and 0.433 and 0.526 on 48^4 (both at 1.045, 1,200 to 1,500 sweeps). The coupling at which the two branches exchange moves up with the side, from about 0.97 on 10^4 to about 1.05 on 32^4 and 48^4, and the jump gets smaller, from 0.15 to 0.09. So I do not know its value in infinite volume. If it went to zero, the transition would be continuous and the conclusions below the same; only a mere crossover would change them, and nothing in the data points to one.
  On the face the line goes on to finite beta_T: on 16^4 there are two branches at beta_T = 32 (beta_M = 1.07: 0.426 and 0.508) and at beta_T = 16 (1.10: 0.433 and 0.494). At beta_T = 8 (16^4 and 24^4, beta_M near 1.18) and at beta_T = 4 (16^4, near 1.27) I see a steep rise and no clear second branch, so the line ends at a beta_T of order ten. In the full theory with beta_L = beta_T = 32 or 64 (12^4, `facemc/full_mc.c`) the rise is steep, at beta_M = 1.10 to 1.15, and I see no clear second branch.
  Behind the line the links are correlated over long distances: at beta_T = infinity, beta_M = 1.10 (32 x 32 x 8 x 8) the two-point function of a transverse link falls from 0.59 at distance 1 to 0.18 at distance 16, while before the line it falls by a factor of about 5 per lattice unit.
  Tests of the programs: small beta_M (mean plaquette beta_M/4), large beta_M (1 - 3/(8 beta_M) from counting degrees of freedom), decoupled transverse planes (I_2(beta_T)/I_1(beta_T)), and the isotropic theory, 0.569 at beta = 2.2 and 0.632 at 2.4 on 6^4 (literature, recalled: 0.569 and 0.630).
  What follows from it. First, "the face has a gap for all beta_M and beta_T" is not a theorem that waits for a proof. On the line two phases coexist which differ in a gauge invariant quantity, the box test fails in every box, and the states with static charges have a gap all the same (Theorem 4). So no argument can settle the gauge invariant states that treats all couplings alike, or that carries a gap monotonically from one coupling to another. Second, F2 in section 2 becomes sharper: such transitions occur for the plain SU(2) Wilson weight, with positive couplings and reflection positivity in all directions, as soon as the couplings may depend on the plane. No adjoint term and no large N is needed. Third, Theorem 7 can lead to six weak planes only behind the line. There the one-loop flow gives a correlation length of order e^(11 beta_M), about 10^5 at the line up to an unknown factor. So a computer cannot do the box test there, and a proof has to follow the couplings from weak to strong, as in the isotropic theory. The face is easier than the isotropic theory for the charged states; for the neutral ones I see nothing that makes it easier.
  *The longer argument of the O(4) paper for neutral observables does not carry over (ARGUED).* Section 3.11 of that paper writes a spin as a pair (z,w) of complex numbers. Given the moduli, the phases of the z and the phases of the w are two independent ferromagnetic XY systems, and this independence is what makes the moduli associated (positively correlated in the sense of FKG). A transverse plaquette destroys both properties. It is a sum of eight products of four of these numbers, two of them with a minus sign, and no shift of the phases removes the signs (`tools/check_plaquette_signs.py`). And it couples the z of one link to the w of another. Already at second order in beta_T (and beta_M = 0) the moduli of two of the four links attract or repel each other depending on the other two: with |z_l| = cos(a_l) the mixed derivative of the logarithm of the density in a_1 and a_2 is a positive factor times cos(2a_3) cos(2a_4) (same script). So the FKG condition fails, whatever order one chooses on each link. Even with all signs positive the coupling between the two XY systems would have the wrong sign for association. This fits the models of van Enter and Shlosman, whose weights have positive coefficients and whose transitions are of first order.
  *Large beta_T alone is not the obstacle (PROVED, short).* Let d = 4. Give the planes (0,1), (0,2), (1,2) couplings beta_L, beta_M, beta_M in the region of Theorem 3 for d = 3, and let beta_23 >= 0 be arbitrary. Then there is a delta > 0, depending on these numbers, such that for 0 <= beta_03, beta_13 <= delta there is a volume-uniform gap. Proof. Let first beta_03 = beta_13 = 0. Then the links U_3 occur only in the plaquettes (2,3), and for each (x,y_3) they form a closed chain along the direction 2. Integrating it gives sum_j c_j^(n_2) chi_j(P) chi_j(P'), with P and P' the holonomies of U_2 along the direction 2 at (x,y_3) and (x,y_3+1), and c_j = 2 I_(2j+1)(beta_23)/beta_23 (c_0 = 1 and c_j = 0 for j > 0 if beta_23 = 0). (Convolution with a class function commutes with left and right translations; `tools/check_chain.py` tests the formula in Q_8.) So this factor is c_0^(n_2) (1+e) with |e| <= sum_(j>0) (2j+1)^2 (c_j/c_0)^(n_2) =: e(n_2), which tends to 0 exponentially. Hence log Z(n) = n_0 n_1 n_2 n_3 log c_0 + n_3 log Z_3(n_0,n_1,n_2) up to 2 n_0 n_1 n_3 e(n_2), if e(n_2) <= 1/2, with Z_3 the partition function of the three-dimensional theory. The first term drops out of the box test, the second contributes 2 n_3 times the three-dimensional test in the directions 0, 1, 2 and nothing in the direction 3. Take n_3 = 1 and (n_0,n_1,n_2) = 2^k times a box that passes in d = 3. For large k the four numbers of Theorem 1 are below 1/200, because the three-dimensional ones tend to 0 (Theorem 1) and 4^k e(2^k n_2) does. By continuity on this one box they are below 1/100 for small beta_03 and beta_13, and Theorem 1 applies. QED.
  So the plane (2,3) may be coupled as weakly as one likes together with three others. What is hard is a closed loop of weakly coupled transverse links with a plaquette in it: only then the plaquette changes the dynamics.
  *A smaller model with the same difficulty (for anyone who wants to continue here).* Two spins g_1(x), g_2(x) in SU(2) on Z^2 and one SU(2) gauge field H on the links of Z^2, with the weight exp(beta sum (1/2) tr g_i(x) H(x,x') g_i(x')^+ + kappa sum (1/2) tr H_p). For kappa = infinity these are two O(4) models, for kappa = 0 it is one O(4) model with another nearest neighbour weight. All states that carry a charge of one of the two left rotations have a gap for every kappa, by the proof of Theorem B with H as a background. For the neutral states at large beta and kappa between these ends I know no argument.""".split("\n")
s=rd('log18.md'); lines=s.split("\n")
im=[i for i,x in enumerate(lines) if x.startswith("  *Hierarchies among the couplings.*")]
assert len(im)==1 and lines[im[0]+1].startswith("- **Versions 6 and 7")
lines[im[0]+1:im[0]+1]=E
wr('log18.md',"\n".join(lines))
sub('log18.md',[
 ("I cannot exclude such transitions on the face at some beta_T of order one. So Theorem 4 is no mass gap",
  "The face has such transitions too (NUMERICAL, entry (o) below). So Theorem 4 is no mass gap"),
 ("So at one loop the model has a gap of order e^(-11.1 beta_M) at every beta_M, hardly depending on the transverse size (ARGUED, one loop).",
  "So at one loop the model has a gap of order e^(-11.1 beta_M), hardly depending on the transverse size (ARGUED, one loop, so for large beta_M only; at beta_M close to 1.05 there is a transition of first order, entry (o) below)."),
 ("while Theorem 4 has an analogue for all charges. So the hypothesis",
  "while Theorem 4 has an analogue for all charges. (For SU(2) itself there is now numerical evidence for such a line, entry (o).) So the hypothesis"),
 ("van Enter and Shlosman: https://arxiv.org/abs/cond-mat/0205455;",
  "van Enter and Shlosman: https://arxiv.org/abs/cond-mat/0205455 and, abstract only, https://arxiv.org/abs/cond-mat/0306362; Gavai (abstract only): https://arxiv.org/abs/hep-lat/9603003;"),
])
print("ok")
