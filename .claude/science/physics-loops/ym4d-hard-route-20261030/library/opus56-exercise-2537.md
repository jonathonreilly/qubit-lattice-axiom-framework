# Exercise on the crux (row 2537)

Author: Claude Opus 5.6 in the lead session, 2026-12-21, at the owner's direct request.
Checked once by gpt-6.3-astra (row 2538, `opus56-exercise-2537-check-astra63.md`): the continuum value a = 10/33 HOLDS, its match to the
plan's own coefficients is OPEN, (SHEET) is OPEN. Two statements FAILED and are corrected in place below, marked "Corrected".
Marks: PROVED, CITED (published, read on the page), ARGUED, GUIDE (numbers, no proof value). No endpoint moved.

## 0. How the exercise was adapted

The repository's exercise skill asks for a wide list of routes. The lane has about 2,500 rows, and the last whole-wall run
(2026-12-08) returned a map of known ideas. So this run did four things instead: a short fresh pass; a search of the record
for each idea by its object; for each idea and for the live plan (row 2533), a search for the comparison theory it has not
faced; one real attempt on the cheapest decisive item. The skill file itself was not changed.

## 1. Fresh pass against the record

On file already, not redone: fixed-wall twist; Orland's coupled two-dimensional models as an anchor; Durhuus-Froehlich slabs;
small twisted torus; orbit-space curvature; Bakry-Emery; zero-free strips; modular bootstrap; Higgs path; stiffness of typical
pins. Not found by name: the covariant-map formula for the static potential, and the pressure comparison of section 4.

**Covariant-map formula. Set aside (ARGUED).** Write the ground state with two external charges as a positive factor times a
gauge-covariant map q. This gives two-sided bounds on the static potential at every coupling. In rough fields the covariant
Laplacian has a mass of lattice size, so the vertical part returns only self-energy; and it concerns charged sources, not the
neutral sector. The files on ground-state representations were not all read, so it is not claimed as new.

## 2. The first step of plan 2533: the sign has a published value

J asks for the sign of a in Y(t)/Y_0 = 1 - a/log(1/t) + o(1/log(1/t)). The plan reduces it to (13): 2U_2 + 3(V_2 - F_2) < 0,
and leaves (13) undecided because its cited source fixes the stress normalization only in its own conventions.

**CITED.** M. F. Zoller and K. G. Chetyrkin, "OPE of the energy-momentum tensor correlator in massless QCD", arXiv:1209.1516v3,
eq. (4.1), p. 10 (read as a page image). With a_s = alpha_s/pi and n_g gluons, the spin-2 part of the vacuum correlator obeys

    16 pi^2 Q^2 d/dQ^2 C_0^(T) = - n_g/10 - n_f d_R/20 + a_s ( C_A n_g/18 - (7/144) n_f T_F n_g ) + O(a_s^2).

The paper states that the stress tensor is finite with no anomalous dimension, that the correlator at separated points is
independent of the scheme, and that the n_f = 0 term agrees with an earlier separate calculation. Its spin-0 part starts at a_s^2.

**ARGUED.** (i) A conserved, finite, Ward-normalized stress has no free factor, so Y/Y_0 at order g^2 is the ratio of the two
terms. (ii) A redefinition of the coupling changes only order g^4. (iii) The curl reading sees one structure at this order, since
the spin-0 part is of order g^4. (iv) Every reading has the same power of distance, so the ratio passes to position space, with the
coupling taken at scale 1/t. The l_muq terms at order a_s^2 agree with this running: (1/18)(11/12) = 11/216, and
(1/18)(1/3) + (7/144)(11/12) = 109/1728. So for n_f = 0, with g^2 log(1/t) -> 1/(2 b_0), b_0 = 11 C_A/(48 pi^2):

    Y/Y_0 = 1 - (5/9) C_A alpha_s/pi + ...,     eta = -5 C_A/(36 pi^2),     **a = 10/33**, for every simple group.

In the plan's units the prediction for (13) is 2U_2 + 3(V_2 - F_2) = -(20/pi^6) D_g C_A, from a = -(pi^6/66)(...)/(D_g C_A).

**What this does and does not do.** The sign is favourable, and J has an exact number to reach. It is not a proof of J. Missing:
the identification of the plan's Wick-ordered, matched series with the dimensionally regularized one at order g^2. By (i)-(ii) this
is a uniqueness statement about one Ward-normalized coefficient, not a new graph calculation. If (13) is evaluated and does not give
-20/pi^6, the plan's normalization or its reading of the curl has an error.

## 3. The main step of plan 2533: the comparison theories it does not list

M asks for uniform escape of d(t) from every bounded window above d* = 10 log 2. Its list is Maxwell, weak 4D U(1), weak 5D SU(2),
a thin slab, a coexistence twin and a hidden spectator. None of these is a non-abelian theory with asymptotic freedom.

**Correction of my first idea.** I first named Banks-Zaks theories (conformal at long distance) as the missing test. By the formula
of section 2 that is wrong at weak coupling: the order-g^2 term changes sign at n_f T_F = (8/7) C_A, while asymptotic freedom is lost
at (11/4) C_A. For SU(3) this is 6.86 flavours against 16.5. A weakly coupled Banks-Zaks theory therefore starts with d < d*.
Corrected (check 2538): this sign alone does not prove that d never exceeds d* later; that needs a bound on the whole flow up to the fixed
point, which is plausible at weak coupling. Without a later entry the theory does not test M; with one it would.

**The theories that do test it (physics belief, not theorems).**

- SU(3) with two massless quark flavours. The entry term is C_A/18 - (7/144) n_f T_F = 0.167 - 0.049 > 0, the same sign as pure gauge.
  At long distance it has massless pions, so d(t) returns to d*.
- SU(2) with one massless adjoint Dirac fermion. The entry factor is 1 - 7/8 = 1/8 > 0. It keeps the centre symmetry. It is expected
  to stay massless.

**ARGUED.** In either theory d(t) starts at d*, rises above it, and returns to d*. So it has a finite maximum above d*. (Corrected: this needs the
long-distance stress reading to be that of a free or conformal massless sector. Masslessness alone is not enough.) Take l just
below the maximum and t at the maximum: no later value is larger, so (M) fails, while J holds. Check 2538 proves that
H also holds under the same assumptions. Hence a proof of M must use a property of pure gauge theory that
these theories lack. Reflection positivity, asymptotic freedom, the stress Ward identity and the sign in J are not enough. The second
theory shows that adding centre symmetry is not enough either. A candidate for the missing property is that the pure-gauge weight is
local in the links; integrating out massless fermions destroys this. This is a test for a proposed proof of M. It is not an
argument against M.

## 4. The attempt: a pressure comparison with two-dimensional sheets

Phi_4(D;b) = 16 log Z(D^4) - log Z((2D)^4) for 4D SU(2) Wilson. Delta(D;b) = 4 log z(D^2) - log z((2D)^2) for the 2D O(4) model at the
same coupling. A D^4 box holds 2D^2 sheets. The conjecture tested is

    (SHEET)   Phi_4(D;b) <= 8 D^2 Delta(D;b),   SU(2), D >= 2, all b.

Why it would matter (ARGUED): the 2D O(4) model has a posted theorem of decay at every coupling (OpenAI; Ding, Huang and Yang). (SHEET)
would then make Phi_4 small at sizes near e^(pi b), hence a gap of the four-dimensional LATTICE theory at every coupling. It would not give
the crux: e^(pi b) is the power 11/(3 pi) = 1.167 of the physical length e^(3 pi^2 b/11). The remark COMB (row 1542) prices that loss: it
also needs the open ultraviolet input (A1) with p > 0.669. The pair of models, the sheets and COMB are on file (rows 1053, 1072, 1108,
1542). I did not find this inequality between the two doubling defects on file.

Criteria were written before the runs (`opus56-exercise/PREREG.md`). Results:

| Test | Result |
|---|---|
| T1, D = 2, 3, 4, b = 1.5 to 3 (GUIDE) | Passes at all 21 points, by 105 standard errors or more. The 4D values are those of row 2532. |
| T2, weak coupling (ARGUED) | Passes: the right side grows like 36 D^2 log b, the left like 22.5 log b + 15 log log b (sharpened by check 2538). |
| T3, strong coupling (ARGUED) | Passes. Right about 256 D^3 u^D, u = I_2(b)/I_1(b). Left about 96 D^2 u^(D^2) for D = 2, 3 only. Corrected (check 2538): (96 D^2 + 192 D^3) u^16 at D = 4 and 192 D^3 u^(4D) for D >= 5, from plaquette tubes. `sc.py` has the old formula. |
| T4, controls (ARGUED from recalled transition values) | The U(1) version fails at large D for b between about 1.01 (4D transition) and 1.12 (2D XY transition). So no proof that works for every compact group exists. The five-dimensional SU(2) version is expected to fail also. |
| Slope form, d/db of both sides (GUIDE, added after the criteria) | Holds, but with no visible slack at D = 2, b = 2.0: 95.6(0.6) against 96.3(0.3). At D = 3 and 4 the ratio stays below 0.62. |

**Reading.** The large margins in T1 are weak evidence: at these sizes the right side is far from small. The informative range, where the
right side is small, needs D much larger than e^(pi b) and is out of reach here. I found no mechanism for (SHEET). Convexity, reflection
positivity and character positivity all hold for U(1), where the statement fails. On a torus the path that freezes the planes also
does not end at the sheets, because the flat holonomies remain (Remark TOR, row 1076). By rule 13(d) this is a conjecture with a price, not
progress on the crux. **Stopped.** First unproved step: any argument for the sign that uses the group.

## 5. What to do with this

1. Have sections 2 and 3 checked once by another model. If they hold, give the number 10/33 and the target -20/pi^6 to the J run.
2. Put the two fermion theories of section 3 to any proof offered for M. The plan's text is Astra's and was not changed.
3. Do not spend a run on (SHEET) without a group-specific mechanism.

RESULT: crux unchanged, no endpoint moved. The entry sign of plan 2533 has a favourable published value, a = 10/33 (CITED formula, ARGUED identification, unchecked); two massless-fermion theories are the missing test for its main step; a new sheet comparison passes the reachable tests and has no mechanism.
