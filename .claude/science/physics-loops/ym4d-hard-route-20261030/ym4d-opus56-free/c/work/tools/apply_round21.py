# edits after referee 20 (independent simulation, entry (o)); run once from work/ : python3 -I tools/apply_round21.py "<sentence on finite couplings>"
import sys
def rd(p): return open(p,encoding='utf-8').read()
def wr(p,s): open(p,'w',encoding='utf-8').write(s)
FIN=open('tools/round21_finite.txt',encoding='utf-8').read().strip()
FINS=open('tools/round21_finite_short.txt',encoding='utf-8').read().strip()
assert FIN and FINS and "TODO" not in FIN+FINS
W={}
def sub(p,pairs):
    s=W.get(p) or rd(p)
    for a,b in pairs:
        assert s.count(a)==1,(p,s.count(a),a[:90])
        s=s.replace(a,b)
    W[p]=s

# F2 and nothing else in the hand-kept part of attack.md
sub('../attack.md',[
 ("""massless scalar and finite string tension (recalled literature, not re-read; at one adjoint coupling, 1.25, Gavai, hep-lat/9603003, found no first-order transition on lattices up to 16^4).
For sufficiently nonlinear plaquette weights and continuous gauge groups first-order transitions are proved in d >= 3 (van Enter and Shlosman 2005, abstract). The plain SU(2) Wilson weight has one as well
when the couplings depend on the plane (NUMERICAL, section 18, entry (o)). So area law + reflection positivity + a one-plaquette
action cannot imply the neutral half. The neutral half needs input specific to the continuum trajectory.""",
"""massless scalar and finite string tension (recalled literature, not re-read; at one adjoint coupling, 1.25, Gavai, hep-lat/9603003, found no first-order transition on lattices up to 16^4).
So area law + reflection positivity + a one-plaquette action cannot imply the neutral half. The neutral half needs input specific to the continuum trajectory.
Two further facts: for sufficiently nonlinear plaquette weights and continuous gauge groups first-order transitions are proved in d >= 3 (van Enter and Shlosman 2005, abstract);
and if one plane is frozen (beta_L = infinity), simulations show two coexisting states also for the plain SU(2) Wilson weight in the other planes (NUMERICAL, section 18, entry (o)). """+FINS),
])

sub('anchor3/r1.md',[
 ("and none can work at all couplings: a simulation shows a line of first order transitions on the face, at β_M close to 1 and large β_T (NUMERICAL, Section 18, entry (o)).",
  "and none can work at all couplings: simulations show two coexisting states on the face, at β_M close to 1 and β_T >= 16 (NUMERICAL, Section 18, entry (o))."),
 ("At β_M close to 1 this cannot be right, because of the transition just mentioned.",
  "At β_M close to 1 this cannot be right, because of the transition just mentioned. Beyond it simulations agree with this rate, with a length of about 25 at β_M = 1.06."),
])
sub('anchor3/q7.md',[
 ("A simulation (NUMERICAL, Section 18, entry (o)) shows that 𝓕 is not the whole quadrant: at β_T = ∞ there is a first order transition at β_M close to 1.05, and it continues to finite β_T. There two phases coexist, and the test fails in every box. So points with β_M and β_T both large lie behind this line, seen from the region of Theorem 2.",
  "Simulations (NUMERICAL, Section 18, entry (o)) indicate that 𝓕 is not the whole quadrant: at β_T = ∞ there seems to be a first order transition at β_M close to 1.05, and it continues to finite β_T. Where two phases coexist, the test fails in every box. So points with β_M and β_T both large lie beyond this line, seen from the region of Theorem 2. (On the lattices used the line ends between β_T = 8 and β_T = 16, so one can go around it.)"),
])

sub('brief_section.md',[
 ("They cannot be controlled at all couplings: a simulation shows a line of first order transitions at beta_M close to 1 and large beta_T (numerical, section 18, entry (o)).",
  "For them the statement is false at some couplings: two independent simulations show two coexisting states at beta_M close to 1 and large beta_T (numerical, section 18, entry (o))."),
 ("A one-loop calculation at beta_T = infinity suggests a gap for large beta_M, but only behind the line of transitions just mentioned, and with a correlation length of order e^(11 beta_M) (section 18).",
  "At beta_T = infinity a one-loop calculation and simulations suggest a gap beyond the line of transitions just mentioned, with a correlation length of about 25 at the line that grows like e^(11 beta_M) (section 18)."),
])

O=r"""  (o) After the last full reading (23 December 2026): the first statement in this file that is not proved, a gap for the gauge invariant states on the face when beta_T is large.
  *It is false at some couplings (NUMERICAL).* The double face (beta_L = beta_T = infinity) has one spin g(x,y) per site and the weight exp(beta_M (1/2) tr U_p) on the four mixed planes only. A heat bath simulation (`facemc/face_mc.c`) shows two states with different mean mixed plaquette, one from a disordered and one from an ordered start: 0.342 and 0.495 on 10^4 (beta_M = 0.974), 0.402 and 0.532 on 14^4 (1.026), 0.387 and 0.521 on 16^4 (1.02), 0.420 and 0.530 on 24^4 (1.04), 0.434 and 0.531 on 32^4 and 0.433 and 0.526 on 48^4 (both at 1.045).
  A fresh referee, which got only the definition of the model, simulated it with two programs of its own before it read this entry (`referee20/part1.md`). It found the same: two states on every torus with side 6 to 48, with equal free energy at beta_M = 0.883, 0.946, 1.000, 1.021, 1.039, 1.047 for the sides 6, 8, 12, 16, 24, 32, and at 1.050 +- 0.004 in the limit. The shift is of order 1/side^2, because the ordered state on a torus has 2 side^2 - 1 free SU(2) factors. The jump at equal free energy falls from 0.155 (side 8) to 0.092 (side 32) and about 0.077 (side 48). At the fixed value 1.05 the distance of the two states hardly changes any more (0.080 on 32^4, 0.077 on 48^4).
  So a transition of first order with a jump of 0.07 to 0.09 is likely in infinite volume. The data do not exclude that the jump disappears on much larger lattices. Then the transition would be continuous: the gap would still vanish there and the box test would still fail, but two phases would not coexist.
  On the face the line goes on to finite beta_T. Two states that hold for 5,000 sweeps and more: at beta_T = 32 on 16^4 (beta_M = 1.07: 0.429 and 0.505) and on 24^4 (1.085: 0.460 and 0.518), at beta_T = 16 on 24^4 (1.12: 0.474 and 0.514). At beta_T = 8 (16^4 and 24^4, near 1.18) and at beta_T = 4 (16^4, near 1.27) there is a steep rise and one state. So on lattices up to 24^4 the line ends between beta_T = 8 and 16. The jump shrinks with the side here too, so in infinite volume the end may lie higher.
  """+FIN+r"""
  Just beyond the line the transverse links are correlated over tens of lattice units, just before it over about two. Correlation lengths at beta_T = infinity (second moment, measured by the referee): 2.3 before the line (1.04, 32^4); beyond it 22.9 at beta_M = 1.06 with 16 x 16 transverse sites, 68 at 1.10 with 8 x 8, 24.9 at 1.00 and 72 at 1.10 with 4 x 4. The factor 2.9 from 1.00 to 1.10 agrees with the one-loop rate, e^(1.11) = 3.0. I recomputed that rate with a second program (`ricci/ricci_flow.c`): 11.06, 11.13, 11.13, 11.11 for transverse sides 3, 4, 6, 8.
  Tests of my programs: small beta_M (mean plaquette beta_M/4), large beta_M (1 - 3/(8 beta_M) from counting degrees of freedom), decoupled transverse planes (I_2(beta_T)/I_1(beta_T)), and the isotropic theory, 0.569 at beta = 2.2 and 0.632 at 2.4 on 6^4 (literature, recalled: 0.569 and 0.630). The referee read them line by line and found them correct. All values are means of single runs; statistical errors are given only in the files of the referee.
  What follows from it. First, "the face has a gap for all beta_M and beta_T" is not a theorem that waits for a proof. Where two phases coexist which differ in a gauge invariant quantity, the box test fails in every box, and the states with static charges have a gap all the same (Theorem 4). So no argument can settle the gauge invariant states that treats all couplings alike, or that carries a gap monotonically from one coupling to another. Second, with one plane frozen such transitions occur already for the plain SU(2) Wilson weight in the other planes, with positive couplings and reflection positivity in all directions; no adjoint term and no large N is needed. For six finite couplings this is not shown. Third, the points of Theorem 7 with six weak planes lie beyond this line (one can go around its end). There the correlation length is 20 and more and grows like e^(11 beta_M). A box test there needs sides of a hundred and more in several directions and log Z to an accuracy of 1/100; I see no way to do this rigorously on a computer. And for large beta_M a proof has to follow the couplings from weak to strong, as in the isotropic theory. The face is easier than the isotropic theory for the charged states; for the neutral ones I see nothing that makes it easier.
  *Report of the referee on this entry (`referee20/report.md`).* The proof below and the argued parts are correct. An earlier version claimed the transition for "couplings that depend on the plane" without saying that one plane was frozen, gave 10^5 for the correlation length at the line (too large by a factor of some thousands), quoted at beta_T = 16 a value from a run that had not relaxed, and stated two things on infinite volume that the data do not carry. All this is corrected above."""

s=rd('log18.md'); lines=s.split("\n")
i0=[i for i,x in enumerate(lines) if x.startswith("  (o) After the last full reading")]
i1=[i for i,x in enumerate(lines) if x.startswith("  *The longer argument of the O(4) paper for neutral observables")]
assert len(i0)==1 and len(i1)==1 and i1[0]-i0[0]==6,(i0,i1)
lines[i0[0]:i1[0]]=O.split("\n")
W['log18.md']="\n".join(lines)
sub('log18.md',[
 ("and c_j = 2 I_(2j+1)(beta_23)/beta_23 (c_0 = 1 and c_j = 0 for j > 0 if beta_23 = 0).",
  "and c_j = 2 e^(-beta_23) I_(2j+1)(beta_23)/beta_23 (c_0 = 1 and c_j = 0 for j > 0 if beta_23 = 0)."),
 ("What is hard is a closed loop of weakly coupled transverse links with a plaquette in it: only then the plaquette changes the dynamics.",
  "As far as I can see (ARGUED) the hard case is a closed loop of weakly coupled transverse links with a plaquette in it: only then the plaquette changes the dynamics."),
 ("*A smaller model with the same difficulty (for anyone who wants to continue here).* Two spins",
  "*A smaller model with the same difficulty (ARGUED; for anyone who wants to continue here).* Two spins"),
 ("For kappa = infinity these are two O(4) models, for kappa = 0",
  "For kappa = infinity (H = 1) these are two O(4) models, for kappa = 0"),
 ("All states that carry a charge of one of the two left rotations have a gap for every kappa, by the proof of Theorem B with H as a background.",
  "This is the theory of Theorem 5 for d = 3 with two transverse sites, one of them frozen, beta_M = beta and beta_L = kappa. So all states that carry a charge of one of the two left rotations have a gap for every kappa (Theorem 5 and the remark on the two symmetries after it)."),
 ("(For SU(2) itself there is now numerical evidence for such a line, entry (o).)",
  "(For SU(2) itself there is now numerical evidence for such a line on the face, entry (o).)"),
 ("(ARGUED, one loop, so for large beta_M only; at beta_M close to 1.05 there is a transition of first order, entry (o) below).",
  "(ARGUED, one loop, so for large beta_M only; at beta_M close to 1.05 simulations show a transition, entry (o) below)."),
 ("and one on the large N limit of the chiral model (arXiv:2603.27700).",
  """and one on the large N limit of the chiral model (arXiv:2603.27700).
  A second look on the evening of 23 December found three more papers; none gives an input for the crux. Shabir, Gunara and Faizal (arXiv:2612.30552, 18 December 2026, abstract only) state a conditional theorem: a lower bound at a fixed physical scale passes to the fine lattice if the states dropped in the blocking satisfy an energy estimate. The uniform estimates for the Wilson theory are left open there. Meurice (arXiv:2612.06189) proposes the tensor renormalization group as a route and states no theorem. Nair (arXiv:2608.10133) sketches a gap for the kinetic operator T of the three-dimensional theory in the continuum. His last step, from T to T + V with V >= 0, bounds the levels of T + V from below, but not their distance from its lowest level, which V raises too (ARGUED). (The last two were read through a summary of the full text.)"""),
 ("- Status note on the mass gap of 30 November 2026:",
  "- Shabir, Gunara and Faizal (abstract only): https://arxiv.org/abs/2612.30552; Meurice: https://arxiv.org/abs/2612.06189; Nair: https://arxiv.org/abs/2608.10133\n- Status note on the mass gap of 30 November 2026:"),
])
for p,s in W.items(): wr(p,s)
print("ok",sorted(W))
