# Check of the exercise, row 2537

**Question correction · PROVED from the definitions.** There are two different comparisons in §2 and two meanings of “entry” in §3. A coefficient of a continuum Ward stress can be checked separately from its identification with the particular Wick coefficients in (9). The sign of a UV correction and the existence of **any** time with \(d>d_*\) also require separate answers. The fermion examples can test a proposed argument with common hypotheses. They are outside the pure Wilson class of (M).

**Scope · CITED.** I use NOTE = `library/opus56-exercise-2537.md`, PLAN = `library/next-plan-2533-astra63.md`, especially §§1.2, 5.2–5.3, and `ym4d-plan-2533/{J,H,M}.txt`. I take the definitions and (9) as premises. I do not check PLAN. Line numbers below refer to NOTE unless specified otherwise. For (SHEET) I use periodic boxes and \(b\ge0\) as in §4 and `opus56-exercise/PREREG.md`.

| Question | Verdict | First correction and what to carry forward |
|---|---|---|
| 1. Coefficient in the measured theory | **OPEN**. Continuum prediction **HOLDS**. | **CITED + PROVED** below. Line 37 fixes a multiplicative convention within a theory. It cannot match two prescriptions. Use \(10/33\) and \(-20D_g C_A/\pi^6\) as targets for J. |
| 2. Comparison theories | **FAILS** as an inference of no entry. **HOLDS** for each entry sign and conditionally for each countertest. | **PROVED** with the indicated inputs. Lines 59–60 infer a global statement from a UV sign. With radiative return and any entry, (M) fails and H holds. The infrared scenarios are **GUESSED**. |
| 3. (SHEET) at all sizes and couplings | **OPEN**. The T3 leading term **FAILS**. | **PROVED** below. Lines 84–85 need a periodic trace estimate. The first wrong leading term is on line 96. Add winding tubes at \(D=4\) and use them as the leading term at \(D>4\). |

## 1. The coefficient and run J

**CITED definitions, PLAN §1.2.** For \(W_{ij}=\partial_iT_{0j}-\partial_jT_{0i}\) let \(C(t)\) be minus the sum of the three Euclidean curl pairs at separation \((t,0)\), equivalently the positive Laplace reading. Set \(Y=t^{10}C\), \(Y_0=Y(0+)\), \(d=\log(C(t)/C(2t))\), \(d_*=10\log2\). Entry is \(Y(2t)<Y(t)\) at least once. The signed J asymptotic is \(Y/Y_0=1-a/\log(1/t)+o(1/\log(1/t))\), \(a>0\).

**HOLDS in the continuum, OPEN in (9) · ARGUED verdict.** The first unsupported implication is line 37, the “so” in (i), if applied across prescriptions. Under PLAN's unit-linear convention the order claimed in line 38 also needs correction. The numbers on lines 32 and 43–45 check out. The following calculation checks both the sign and the absolute normalization of the curl.

### What the continuum papers give

**CITED.** I read [Zoller and Chetyrkin, arXiv:1209.1516v3, printed p. 10, (4.1)](https://arxiv.org/pdf/1209.1516#page=11). Write \(D_g=n_g\), \(a_s=g_s^2/(4\pi^2)\), and let \(n_f\) count Dirac fermions in representation \(R\), with \(\mathrm{tr}_R(T^aT^b)=T_F\delta^{ab}\). Define
\[
 B=\frac{D_g}{10}+\frac{n_f d_R}{20},\qquad
 K=D_g\left(\frac{C_A}{18}-\frac{7n_fT_F}{144}\right).
\]
Then \(16\pi^2\partial_{\log Q^2}C_0^{(T)}=-B+a_s K+O(a_s^2)\), exactly the signs in NOTE. Their [pp. 4–7, (2.2)–(2.5), (3.1)–(3.5)](https://arxiv.org/pdf/1209.1516#page=5) specify the **total** stress, its gauge-invariant representative, finiteness, separated scheme independence, local subtractions, the perturbative vacuum term and the two tensor structures. [Page 11, (4.2) and following text](https://arxiv.org/pdf/1209.1516#page=12) gives the scalar derivative starting at \(a_s^2\), \(\beta_0=11C_A/12-n_fT_F/3\) in their variable, and the stated agreement for gluodynamics.

**PROVED given that input.** Keep \(\mu\) fixed first. Put \(Q=(q_0,k)\), \(P_{\mu\nu}=Q^2\delta_{\mu\nu}-Q_\mu Q_\nu\). The Euclidean structures are \(P_{\mu\nu}P_{\rho\sigma}\) and
\[
 P_{\mu\rho}P_{\nu\sigma}+P_{\mu\sigma}P_{\nu\rho}
       -\tfrac23P_{\mu\nu}P_{\rho\sigma}.
\]
Summing the spatial curls on the two \(0j,0l\) slots contracts with \(R_{jl}=|k|^2\delta_{jl}-k_jk_l\). Since \(P_{0j}=-q_0 k_j\), the scalar drops out **at every order**. In the second structure only \(P_{00}P_{jl}\) contributes, giving \(2|k|^4 Q^2\). In particular one must keep spatial momenta even at spatial coincidence.

Through \(g_s^2\) the nonlocal part is just \((-B+a_sK)\log(Q^2/\mu^2)/(16\pi^2)\) times the spin-two polynomial. The integration constants multiply polynomials and disappear at \(t>0\), even after differentiation. With inverse measure \(d^4Q/(2\pi)^4\), off the origin
\[
 {\cal F}^{-1}\log(Q^2/\mu^2)=-1/(\pi^2|x|^4).
\]
Indeed use the Gaussian transform of \(e^{-sQ^2}\) in \(-\int_0^\infty e^{-sQ^2}\,ds/s\), dropping the momentum-independent subtraction. Multiplication by \(Q^2\) gives \(8/(\pi^2|x|^6)\). At \(x=(t,0)\), \(\Delta_{\rm sp}^2 |x|^{-6}=720t^{-10}\) by the quartic term \(6|x_{\rm sp}|^4t^{-10}\). With PLAN's minus for the two Euclidean mixed components this gives
\[
 Y_{\rm pert}=\frac{720}{\pi^4}(B-a_sK)+O(g_s^4),
 \qquad \frac{Y_{\rm pert}}{Y_{\rm free}}=1-\frac{K}{B}a_s+O(g_s^4)
\]
at a fixed scale ratio \(\mu t\). This recovers \(72D_g/\pi^4\) in pure gauge. Equal engineering powers alone would miss logarithms, tensor dependence and possible zero projections. This calculation supplies what (iii)–(iv) need. The scale choice comes **after** removal of contacts. As a consistency check the whole \(a_s^2\log(\mu^2/Q^2)\) coefficient in (4.1) is \(\beta_0 K\). This checks running, with no independent determination of \(K\).

### Independent checks

**CITED and PROVED extraction.** [Schröder, Vepsäläinen, Vuorinen and Zhu, arXiv:1109.6548v2, (2.1)–(2.9), (3.1)–(3.4), (4.1), pp. 3–6](https://arxiv.org/pdf/1109.6548#page=4) give their own diagram and sum-integral calculation. Take just the temperature-independent term. Use momentum along axis 3, so \(T_{12}\) sees the spin-two polynomial \(Q^4\) and no scalar. Their projection gives \(-16c_\eta^2 G_{12,12}\) at \(D=4\). Terms of order \(\epsilon\) in this overall projector times the displayed simple poles only change local constants. For \(x=\log(\bar\Lambda^2/Q^2)\) the pole terms after factoring out \(Q^4/(4\pi)^2\) in their normalized correlator are
\[
 -\frac{2}{5\epsilon}e^{\epsilon x}
 +\frac{g_s^2 N_c}{(4\pi)^2}\frac{4}{9\epsilon}e^{2\epsilon x}.
\]
The log ratio is \((8/9)/(-2/5)=-20/9\) in units \(g_s^2 N_c/(4\pi)^2\). The factor of two from the second exponential is essential. Restoring \(-D_g/4\) and reversing the log gives \(-D_g/10\) at leading order in the derivative convention. This agrees also with [their (4.9)–(4.10)](https://arxiv.org/pdf/1109.6548#page=9). This is one earlier calculation, independent of the 2012 paper. Its Euclidean and spectral outputs are one check.

**CITED and PROVED comparison.** A different route also checks the matter term. [Anselmi, hep-th/9702056, (1), p. 3](https://arxiv.org/pdf/hep-th/9702056#page=3) puts the spin-two differential operator on \(c(g(x))/|x|^4\). [Page 8, last two displays, and p. 9, (9)](https://arxiv.org/pdf/hep-th/9702056#page=8) give for fundamental quarks
\[
 c=B-\frac{D_g}{36}\left(2N_c-\tfrac78 n_f\right)a_s+O(a_s^2)=B-Ka_s+O(a_s^2).
\]
Derivatives of \(a_s\) through running only enter at \(a_s^2\). Hence the same ratio survives all the derivatives here. This source uses earlier curved-space results (its refs. 10–12), independently of both later papers. I used its displayed result, without redoing those calculations.

### What still has to agree

**PROVED algebra, conditional application.** In pure gauge \(K/B=5C_A/9\). In canonical units this gives
\[
 \eta_{\rm cont}=-\frac{5C_A}{36\pi^2},\qquad
 -\frac{\eta_{\rm cont}}{2b_0}=\frac{10}{33}.
\]
With \(p=D_g/\pi^4\), (9) says that the requested combination is \(144p\,\eta\). Thus **if** \(\eta=\eta_{\rm cont}\) in the same units,
\[
             2U_2+3(V_2-F_2)=-\frac{20}{\pi^6}D_g C_A.
\]
The pure order-two connected color traces reduce to two structure tensors contracted by metrics, hence to \(D_g C_A\) up to numerical factors. A contraction of two legs of the same antisymmetric tensor vanishes. This explains the simple-algebra extension at this order. When changing the normalization of generators, match \(g_s^2 C_A^{\rm paper}\) to \(g_t^2 C_A^{\rm PLAN}\) at leading order. The number \(10/33\) is insensitive to that joint change.

**PROVED qualifications to (i)–(iv).** In one theory the translation Ward action on a field with a nonzero derivative fixes a multiplicative stress factor. Conservation alone allows a rescaling. Ward normalization does not evaluate a two-point amplitude or establish equivalence of two renormalizations. For instance different numbers of free Maxwell fields have the same translation law and different amplitudes. In the pure, parity-even, gauge-invariant dimension-four sector the off-diagonal shear has just the one \(F_{a l}\cdot F_{b l}\) sum. There is no invariant of dimension two from which to improve it. A scalar improvement in any case has mixed component \(\partial_0\partial_j O\) killed by the curl. These facts constrain **local** changes once a common physical operator space has been justified. For (ii), \(g'=g+O(g^3)\) gives NOTE's order-four statement. The unit-linear convention of PLAN allows \(g'=g+c g^2+\cdots\), which changes \(g^2\) already at order three. The order-two coefficient still survives. A fixed change of reference scale first changes the perturbative running \(g^2\) at order four. For (iii)–(iv) the projection and log calculation above give the requisite separated result.

**PROVED sufficient matching test.** Here is a limited way to finish the comparison. Use a dimensionally regularized (DR) reference with a translation-normalized stress and the same scalar probe in \(V,F\). Prove its compact translation identity \(F^{\rm DR}=V^{\rm DR}\) through order two, with PLAN's signs and the stress used for the published two-point function. A local translation equal to \(e\) near the first scalar, zero near the second and divergence free, as in PLAN §5.2, gives exactly this identity if the renormalized Ward law holds. The symmetric derivative vanishes near both insertions. There is then only one finite shear coefficient \(s\) to allow for if the two prescriptions are related by local mark changes \(S\mapsto(1+s g^2)T^{\rm DR}\), \(P\mapsto(1+w g^2)P^{\rm DR}\) to this order. With the zero rows in PLAN this gives
\[
 U_2=U_2^{\rm DR}+2sU_0,\quad
 V_2=V_2^{\rm DR}+2w V_0,\quad
 F_2=F_2^{\rm DR}+(s+2w)F_0.
\]
Consequently \(U_2/U_0- U_2^{\rm DR}/U_0=2(F_2-V_2)/V_0\), exactly the cancellation needed. Only this last relation is necessary for equality. One need not compute \(s,w\) separately. A bound on the residual smaller than \(5C_A/(36\pi^2)\) in absolute normalized units already suffices for the sign.

**ARGUED, missing proof.** Establish this relation for the actual graphs, or evaluate (13) directly. For the local conversion route, identify the bulk action, coupling and field conventions through this order. Show that changes of Wick lifts, subgraph extensions and finite subtractions reduce to common local changes on the two separated readings and the rotated three-point shell, including their derivatives. Justify decoupling of equation-of-motion and gauge-fixing/ghost or BRST-exact insertions there. In particular, continuation of an index sum over four axes to \(4-2\epsilon\) can multiply a subdivergence by an evanescent factor and leave a finite insertion. An overall polynomial contact disappears. A subgraph at **one** mark can still change a separated correlator. Show the same shear factor occurs in the flux and each curl slot. The DR two-point result alone gives no such comparison theorem for the specified prescription. The packet names the underlying graph construction but does not supply its implementation. Lines 48–50 overstate the diagnosis. A discrepancy would call for checking the comparison, subtractions and both computations as well as normalization and projection. It would not locate the error.

**PROVED consequence of the stipulated (9).** Once that comparison is proved, (9) already supplies \(O(g_t^3)=o(1/\log(1/t))\) on the measured witness. There is no further need to postulate a physical OPE remainder from the paper. Then \(Y(t)<Y_0\) for sufficiently small \(t\). If every \(Y(t/2^j)\le Y(t/2^{j-1})\) for \(j\ge1\), their limit would be \(\le Y(t)<Y_0\). This proves an entry, without differentiating an error. Growth on a whole short interval needs extra control, for example the shape estimates behind PLAN (10), which I have not checked.

**PROVED dependence on (9).** If (9) fails, the continuum comparisons, including the curl, and the algebraic value of \(-\eta_{\rm cont}/(2b_0)\) survive. The inference to the raw target from that value and the inference from a raw sign to a measured J lose their warrant wherever the respective equalities or the remainder fail. A separate proof of the raw conversion could still fix the graph number. A separate physical matching theorem could still give J. Neither follows just from the papers. The arguments below about (M) given entry and about (SHEET) do not require (9).

## 2. The fermion comparisons and (M)

**ARGUED verdict · FAILS as a blanket inference of no Banks–Zaks entry. HOLDS for the perturbative signs and for failure of (M) conditional on the stated type of infrared limit. OPEN as a theorem on these physical flows.** The first overreach occurs on lines 59–60. The extra step at lines 65–69 is a statement about the spectral weight of the stress at low energies, stronger than the existence of massless modes.

### The signs

**PROVED from the cited coefficient.** Use each theory's total Ward stress and its own free \(Y_0\). A gluon-only insertion in a fermion theory would mix and would not generate all translations. The representation dependence at this order follows from a fermion trace with two generators, \(\mathrm{tr}_R(T^aT^b)=T_F\delta^{ab}\), or equivalently \(d_R C_R=D_gT_F\). The threshold for \(K=0\) is \(n_fT_F/C_A=8/7\), below \(11/4\) for loss of asymptotic freedom. They are \(48/7\) and \(33/2\) Dirac fundamentals of SU(3). At equality in the first test, higher orders are needed. In the usual units the relative coefficient of \(a_s\) is as follows.

| Theory | \(B\) | \(K/D_g\) | \(-K/B\) |
|---|---:|---:|---:|
| SU(3), two fundamental Dirac | \(11/10\) | \(17/144\) | \(-85/99\) |
| SU(2), one adjoint Dirac | \(9/20\) | \(1/72\) | \(-5/54\) |

Line 66's \(1/8\) is the fraction of the pure **numerator** left over. The relative coefficient is \(1/12\) of the pure SU(2) value. Both have the entry sign. With physical UV matching and an \(o(1/\log(1/t))\) remainder, \(a=K/(2\beta_0 B)>0\) for both, hence entry by telescoping. Neither the matched pure-gauge (9) nor a perturbative paper establishes that physical premise for matter.

**CITED, then ARGUED.** Consider an asymptotically free trajectory to a weak Banks–Zaks fixed point near the upper edge, as in [Grinstein, Intriligator and Rothstein §5.1, p. 10](https://arxiv.org/pdf/0801.1140#page=11). There \(K<0\), so \(Y\) initially lies **above** its free value at the indicated accuracy. With a smooth running description the leading dyadic prediction is
\[
 d-d_*=\log Y(t)-\log Y(2t)
       \sim (K/B)\,2\beta_0\log 2\, a_s(1/t)^2 <0.
\]
The difference starts one power of \(a_s\) later than the correction to \(Y\). A little-oh at order \(a_s\) alone cannot sign every dyadic difference. In a uniform one-coupling description \(Y/Y_0=F(a_s(1/t))\), with nondecreasing coupling towards the infrared and \(F'=-K/B+O(a_s)>0\) **throughout** the small interval up to the fixed point, there really is no entry. The derivative bound must hold uniformly in appropriate weak-coupling units, including near the fixed point. This is plausible for a sufficiently weak flow. It does not follow from (4.1). A theory exactly at a conformal fixed point has \(d=d_*\) identically.

**PROVED limitation.** Positivity and both endpoint laws allow either outcome. For example take a Laplace density \(E^9[1+c/\log(e+E)]\) with \(c>0\). Setting \(z=tE\) gives increasing \(Y\), so there is no entry. Its IR limit is \(9!(1+c)\) and its UV ratio to \(9!\) is \(1+c/\log(1/t)+o(1/\log(1/t))\). For the latter, the part \(z<\sqrt t\) costs \(O(t^5)\), and on the rest \(\log(1/t)/\log(e+z/t)\le2\) tends to 1. To this or any such example add \(A e^{-mt}\), \(m>0\). This changes neither endpoint of \(Y\) nor any UV log coefficient. Choose \(mt>d_*\), then \(A\) sufficiently large gives \(d(t)>d_*\) by continuity of the ratio in \(1/A\). Even the spin-two kernel in PLAN (4) allows this test. Add a mass atom at \(s=m^2\) there. Its rescaled reading is \(O(t^4)\) at zero by bounding the denominator below by \(2|k|\), and exponentially small at infinity. Its own \(d(t)\ge mt\) by support. These test the inference, without claiming to construct a Banks–Zaks theory. In the absence of entry (M) is vacuous. A later entry followed by a conformal return would make this a test after all.

### What the infrared assumptions buy

**GUESSED physical input, CITED scenarios.** For two-flavour SU(3) take conventional chiral breaking to the vector subgroup and three Goldstone pions, as described for SU(3) in [Holland et al. §4.3.2, p. 20](https://arxiv.org/pdf/hep-lat/0302023#page=20). Assume that in a selected vacuum the leading long-distance stress is that of the free massless pions, with subleading derivative interactions. For SU(2) one adjoint Dirac is two adjoint Weyl fermions. [D'Hoker et al. §§1.2.1–1.2.2, (1.4)–(1.8)](https://arxiv.org/pdf/2412.20547#page=10) describe the one-form symmetry and a chiral-breaking scenario with two Goldstones. [Athenodorou et al., abstract and introduction](https://arxiv.org/pdf/2408.00171#page=1) report lattice evidence against conventional chiral breaking. I assume neither outcome as a theorem. A nontrivial unitary infrared CFT with its stress, or a free massless sector carrying the leading stress, would also give the required power.

**PROVED for those infrared readings.** A scalar does contribute. For a canonical free real massless scalar put \(X_i=\partial_i\phi\). Apart from an overall sign, \(W_{ij}=\dot X_i X_j-\dot X_j X_i\). At spatial coincidence \(\langle X_i(t)X_j(0)\rangle=\delta_{ij}G(t)\), \(G=1/(2\pi^2t^4)\). Wick pairing with the Euclidean minus gives \(2(GG''-(G')^2)=2/(\pi^4t^{10})\) per pair. The scalar improvement cancels. Thus three free pions give \(Y_\infty=18/\pi^4\), just \(1/44\) of that theory's UV value. Even that endpoint comparison alone forces an entry. For a conformal stress the same nonzero spin-two shape as in §1, with positive normalization, gives \(C(t)\sim c\,t^{-10}\), \(c>0\). In either case \(Y(2t)/Y(t)\to1\) and \(d\to d_*\). Equality of the two endpoint **amplitudes** is unnecessary. Masslessness by itself gives no such ratio or even boundedness of \(d\). A Laplace tail of arbitrarily thin weight near zero can have unbounded attenuation.

**PROVED countertest to masslessness alone.** For example \(C(t)=\int_0^\infty E^9 e^{-tE-1/E}\,dE\) has support down to zero. Setting \(E=z/\sqrt t\) gives \(\log C(t)\sim-2\sqrt t\), since \(z+1/z\) has minimum 2. Bound above by leaving one integrable exponential in the integral and below by restricting to a neighbourhood of 1. Hence \(d(t)\sim2(\sqrt2-1)\sqrt t\).

**CITED definitions, PLAN §1.2.** For each \(d_*<l<L<\infty\), (M) requires common \(n\ge1,\delta>0\) such that every visit to \([l,L]\) gains at least \(\delta\) over its starting value at some one of the next \(n\) doublings. H sums the suprema of \(A/d\) over \(2^k\le d<2^{k+1}\), \(k\ge0\), counting an empty level as zero, and asks that the sum be finite.

**PROVED for the exact quantifiers.** For nonzero finite positive Laplace readings, \(d\) is continuous on \(t>0\). If \(d(0+)=d(\infty)=d_*\) and it ever exceeds \(d_*\), its maximum \(m>d_*\) is attained in a compact interval. Choose \(d_*<l<m<L\) and a maximizing time. Every future difference is nonpositive, for every \(n\). More strongly, **every** level \(q\in(d_*,m]\) has a last visit, after which all readings are lower. Thus every window containing such a level fails, even arbitrarily close to \(d_*\). Bounded \(d\) alone with entry also defeats (M), by taking a window covering the supremum and starting within \(\delta\) of it. Lines 70–71 leave too much open. On the same assumptions **H holds** since \(A=d+\log(C(3t)/C(2t))\le d\), \(A\ge0\) by Cauchy–Schwarz, and only finitely many levels are occupied. This says nothing unconditional about H on pure Wilson.

**ARGUED consequence for proposed proofs.** In the adjoint theory the centre acts trivially on matter, so the electric \(\mathbb Z_2\) one-form symmetry is exact. Its spontaneous realization, a string tension, and the behaviour of neutral stress states are different assertions. Two fundamental quarks explicitly break the corresponding SU(3) symmetry. Under the stated physics assumptions the examples block an argument using only reflection positivity, asymptotic freedom, total stress Ward normalization, entry, even H and, for the adjoint example, the existence of centre symmetry. They do not by themselves rule out a premise of *unbroken* centre without also establishing it in the example. A successful argument needs some hypothesis or quantitative estimate that fails for each applicable returning flow. It need not be unique to pure gauge. Different beta coefficients or specific Wilson identities could distinguish the theories. Locality of the weight in the links alone is a candidate distinction since integrating out fermions generally introduces a determinant depending on loops of unbounded length. The full gauge-plus-fermion action can itself be local. No necessity or sufficiency of that candidate follows. These are conditional tests of methods, with no counterexample to (M) on its actual class.

## 3. The periodic comparison (SHEET)

**CITED definitions, lines 79–82 and PREREG.** Use \(Z\) for four-dimensional Wilson SU(2) with plaquette weight \(\exp(b\,\mathrm{tr}(U_p)/2)\) and \(z\) for two-dimensional unit \(O(4)\) spins with bond weight \(\exp(b\,s_x\cdot s_y)\). Then \(\Phi_4=16\log Z(D^4)-\log Z((2D)^4)\), \(\Delta=4\log z(D^2)-\log z((2D)^2)\). At size \(D\) the \(2D^2\) independent sheets have log partition function \(2D^2\log z(D^2)\), giving the factor \(8D^2\) in their four-dimensional doubling defect.

**OPEN · ARGUED verdict.** I find no refutation of \(\Phi_4\le S=8D^2\Delta\) for \(D\ge2,\ b\ge0\). Equality holds at zero. Both fixed-size ends favour it. **FAILS** for the leading term claimed on line 96 beginning at \(D=4\). Line 95's upper estimate for \(D\ge2\) is loose. Its \(D=1\) caveat concerns a count that misses the flat holonomies. The implication on lines 84–85 needs a bound on the periodic defect, addressed below.

### Strong coupling at fixed size

**PROVED.** For a rectangular torus let \(P(n;W)=2\log Z(n,W)-\log Z(2n,W)\) when just a time period \(n\) doubles and \(W\) denotes all other periods. The same notation applies to \(z\). Let \(r_i=\lambda_i/\lambda_0\) for the transfer eigenvalues in decreasing order, \(r_0=1\), and \(s_n=\sum_{i>0}r_i^n\). Then
\[
 P(n;W)=2\log(1+s_n)-\log(1+s_{2n}),\qquad
 \log(1+s_n)\le P(n;W)\le2\log(1+s_n).
\]
Here the eigenvalues are nonnegative. In dimension \(d\), doubling the periods in order gives the full defect as
\[
 \sum_{j=1}^{d}2^{d-j}P(D;W_j),\qquad
 W_j=((2D)^{j-1},D^{d-j})
\]
where powers in \(W_j\) mean repeated lengths. This follows by cancellation of consecutive log partition functions.

**PROVED.** Identify \(S^3\) with unit quaternions, so the spin bond and a group convolution use the same \(\exp(b\,\mathrm{Re}\,U)\), with \(\mathrm{Re}\,U=\mathrm{tr}(U)/2\). After division by its constant eigenvalue, the one-variable convolution eigenvalue on the spin \(l/2\) representation is
\[
       v_l=\frac{I_{l+1}(b)}{I_1(b)},\qquad
       v_0=1,\quad v_1=u\sim b/4,\quad v_l=O(b^l).
\]
Indeed integrate the character \(\sin((l+1)\theta)/\sin\theta\) against \(2e^{b\cos\theta}\sin^2\theta\,d\theta/\pi\), divide by \(l+1\), and use \(I_l-I_{l+2}=2(l+1)I_{l+1}/b\). The multiplicity on one group variable is \((l+1)^2\).

For the spins take a tensor product \(K\) of these convolutions over the row. For Wilson take the product over spatial links restricted to site-gauge-invariant functions. In fact each temporal link acts by the gauge rotation of a slice endpoint in the timelike plaquettes. Integrating these links inserts the Haar projection onto that subspace, commuting with the convolutions. In each case the full operator up to a scalar is \(M K M\), where \(M\) multiplies by the exponential of half the within-slice interaction. This follows by distributing each spatial weight between the two neighboring steps and tracing around the period. At fixed size \(e^{-c_W b}\le M^2\le e^{c_W b}\). The nonzero eigenvalues are those of \(K^{1/2}M^2K^{1/2}\), so by min-max all eigenvalue ratios differ from the ordered ratios for \(K\) by factors \(1+O_W(b)\). The infinite tails do not corrupt leading terms. The Bessel series gives \(v_l\le(b/2)^l/(l+1)!\) for \(b>0\) by termwise comparison to \(I_1\). Even counting unrestricted multiplicities the sums over a fixed slice converge, and terms of total label at least \(h\) cost \(O_W(b^{nh})\) in \(s_n\) for fixed \(n\) as \(b\downarrow0\).

**PROVED counts.** For a row of width \(w\), there are \(4w\) leading spin states of ratio \(u(1+O_w(b))\). Thus \(\Delta\sim32D\,u^D\) and \(S\sim256D^3 u^D\), as in NOTE. On a gauge slice no nontrivial label can end at a vertex by itself, since there is no invariant vector in a nontrivial irreducible representation. A nonempty support must contain a cycle. At minimum total label it is a shortest cycle carrying fundamentals, with exactly one invariant contraction at each bivalent vertex. Reversing a fundamental loop gives the same state for SU(2). Count the parallel bonds separately at period two.

* A shortest straight winding loop of length \(D\) in a remaining short direction has \(2^{j-1}D^2\) placements per such direction at step \(j\). Summing with the weights above and \(P\sim 2s_D\) gives \(16\binom42 D^2 u^{D^2}\) when these are leading.
* At \(D\ge4\) the three spatial orientations of an elementary plaquette have \(3\cdot 2^{j-1}D^3\) placements in each slice. Propagation around time makes a **tube of area \(4D\)**, contributing \(192 D^3 u^{4D}\). For \(D\ge4\) every length-four simple cycle either lifts to a unit square or winds straight around a period four. For \(D=2,3\) shortest cycles of length \(D\) can only wind straight. Steps where all spatial periods are longer contribute at their own shortest length.

Consequently the leading equivalent for fixed \(D\) is
\[
 \Phi_4(D;b)\sim
 \begin{cases}
 96D^2 u^{D^2},&D=2,3,\\
 (96D^2+192D^3)u^{16},&D=4,\\
 192D^3u^{4D},&D\ge5 .
 \end{cases}
\]
The leading exponents on the left still exceed \(D\), so the preregistered T3 test passes. The leading formula in NOTE and the corresponding formula in its `sc.py` miss precisely the competition between the two types of cycle. The tube estimate here is for fixed size. It gives no comparison of decay rates at fixed \(b\) as \(D\) grows.

### Weak coupling at fixed size

**PROVED.** I obtain
\[
 S=36D^2\log b+O_D(1),\qquad
 \Phi_4=\frac{45}{2}\log b+15\log\log b+O_D(1).
\]
For spins, after removing the ground-state exponential, the cost is a sum of squared distances on a connected finite graph. It is comparable, with size-dependent constants, to the sum of squared distances from one root spin by using paths in a spanning tree. Integrating gives \(b^{-3(D^2-1)/2}\) up to constant factors. This gives the stated \(S\).

For Wilson let the volume be \(V=D^4\). Remove \(e^{6bV}\), so the cost per face is half the squared quaternion distance of its holonomy from 1. Fix a spanning tree using only links not crossing the periodic seams. Haar invariance removes those tree links with no Jacobian. Among \(3V+1\) remaining links retain one seam link \(H_i\) per direction, chosen on the coordinate circle through the origin. Compare to the configuration equal to 1 off the seams and \(H_i\) on seam \(i\). Let \(R\) be the sum of squared distances of the other \(3V-3\) links from these reference values. The total cost is comparable, for fixed \(D\), to
\[
            R+\sum_{i<j}|H_iH_j-H_jH_i|^2 .
\]
For the upper bound telescope each plaquette around its reference, whose only possible defect is a commutator. For the reverse bound close a nontree link by tree paths from and to the root. Its loop is contractible off the seams, or has the same winding as the corresponding retained link. Following it by the inverse reference loop in the second case gives a contractible word. The commutator words are contractible too. Each such word is a finite product of conjugated plaquettes and inverses by the square relations of the torus (equivalently commute adjacent coordinate steps in the lift and cancel inverse steps). Bi-invariance and the squared triangle bound give the claimed estimate. This argument uses only a finite number of paths at each size.

Integrating the \(R\) variables costs \(b^{-(9V-9)/2}\) up to factors. Write \(H_i=(a_i,x_i)\in S^3\), \(x_i\in\mathbb R^3\). The other sum is \(4\sum_{i<j}|x_i\times x_j|^2\). Its integral with the negative exponential costs \(\asymp b^{-3}\log b\), as follows.

* Let \(r=\max |x_i|\), rotate the largest vector onto the third axis and use \(x_j^\perp\) for the two transverse coordinates of each remaining vector. The sum is comparable to \(r^2\sum_j |x_j^\perp|^2\) by retaining pairs with the largest vector for one bound and expanding parallel and perpendicular parts for the other.
* For \(r\le1/2\), the Haar densities in the \(x_i\) are bounded above and below. Each remaining ball of radius \(r\) contributes comparably to \(r\min(r^2,1/(br^2))\), by inscribing and circumscribing cylinders. Integrate its cube against \(r^2\,dr\). Up to \(b^{-1/4}\) this gives order \(b^{-3}\), and above that scale the integrand is comparable to \(b^{-3}/r\).
* For \(r>1/2\) the upper bound is \(O(b^{-3})\), since the two transverse coordinates of a uniform point of \(S^3\) have uniform disk marginal, and we may drop the size restriction on each of the other three points.

Thus \(\log Z=6bV-(9V-3)\log b/2+\log\log b+O_D(1)\), proving the formula. In particular even the one-site convention with commutator plaquettes and self-bonds would pass at this end. The \(67.5\) is what remains if one omits the four-holonomy integral. This is a genuinely nonabelian suppression at fixed size. The size dependence in the comparison with \(R\) prevents using it uniformly.

### A size-uniform part of (SHEET)

**HOLDS · PROVED** for every \(D\ge2\) if \(0\le b\le 1/(10\cdot256^2)\). This deliberately small interval follows from two bounds with no fitted constants.

**PROVED spin lower bound, valid for all positive \(b\).** The nearest-neighbour dot product has expectation at least \(u\) on a finite spin torus. Remove the selected bond, fix its endpoints, and integrate everything else. The resulting weight is a series in their dot product \(z\) with nonnegative coefficients. Indeed expand every other bond exponential. The even sphere moments are sums of Kronecker pairings with positive coefficients (divide Gaussian Wick moments by the corresponding radial moments), and odd moments vanish. Contracting the indices leaves loops, unit norms and powers of \(z\). Absolute convergence follows by bounding the expanded components in absolute value on the finite graph.

Reinsert \(e^{bz}\). Let \(\mu\) be the law of \(r=|z|\) for independent uniform endpoints. For an even power \(z^a\) the ratio of its contribution to the first moment to its contribution to the partition function is the average of \(r\tanh(br)\) with weight \(r^a\cosh(br)\,d\mu\). This is at least the \(a=0\) average \(u\), by nonnegative covariance of two increasing functions of \(r\). For odd \(a\) the numerator uses \(r^{a+1}\cosh(br)\) and the denominator \(r^a\sinh(br)\), increasing the ratio compared with the same even-case formula evaluated at that exponent. Summing proves the bound.

Let \(\psi\) be the normalized positive top row eigenfunction. The strictly positive continuous kernel gives a simple top eigenvalue, so \(\psi\) is \(O(4)\)-invariant. The four functions \(\psi s_x^a\) at one site are orthogonal to \(\psi\), and on their span the Rayleigh quotient divided by the top eigenvalue equals the infinite-length strip's time-bond expectation. Indeed take the limit of the periodic trace with a coordinate inserted on consecutive rows, and use rotation invariance to sum the four identical diagonal ratios and kill off-diagonal terms. The finite-torus bound survives this limit. Min-max gives four excited ratios at least \(u\). Using the first doubling,
\[
 S\ \ge\ 16D^2\log(1+4u^D)\ \ge\ 16(\log 5)D^2u^D .
\]

**PROVED Wilson upper bound.** Take complex \(|b|\le R=1/256\). On a subset \(A\) of the plaquettes use only those weights, writing the integral as \(Z_A\). Join plaquettes sharing a link, so the maximum degree is at most 20. Put \(h_p=e^{b\,\mathrm{Re}\,U_p}-1\), with \(|h_p|\le1/255\). I claim \(|Z_A/Z_{A\setminus\{p\}}-1|\le1/42\) for each \(p\in A\). Starting at \(Z_\varnothing=1\), expand in the \(h\)'s and sort terms containing \(p\) by its connected component \(B\). The difference of the ratio from 1 is
\[
 \sum_{\substack{B\subseteq A\ {\rm connected}\\p\in B}}
 \mathbb E_{\rm Haar}\!\left[\prod_{q\in B}h_q\right]\,
 \frac{Z_{A\setminus N[B]}}{Z_{A\setminus\{p\}}}
\]
where \(N[B]\) includes \(B\) and its neighbours. Independence uses disjoint link sets. For \(|B|=k\), induction bounds the last ratio by \((42/41)^{21k}<2^k\), removing one plaquette at a time. There are at most \(80^{k-1}\) choices of \(B\) by a rooted ordered spanning tree (at most \(4^{k-1}\) shapes by the up/down walk and 20 choices per edge). The sum of the bounds is \(2/(255-160)<1/42\), closing the induction and excluding zeros.

The analytic log from zero is thus bounded by \(|A|/41\) by adding the logs of successive ratios. Hence \(|\Phi_4|\le192D^4/41<5D^4\) on the disk. The fixed-size proof gave a zero of order at least \(2D\) at zero. Apply the maximum principle to the quotient by \(b^{2D}\) to get \(0\le\Phi_4\le5D^4(256b)^{2D}\) on the positive radius. There \(u\ge b/5\) by \(I_2\ge b^2/8\) and \(I_1\le (b/2)e^{b^2/8}\). Consequently on the claimed interval, for \(b>0\),
\[
 \frac{\Phi_4}{S}\le
 \frac{5}{16\log 5}D^2(5\cdot256^2 b)^D
 \le\frac{5}{16\log 5}D^2 2^{-D}<1
\]
since \(D^2 2^{-D}\le9/8\) for integers \(D\ge2\). This proof uses suppression of isolated gauge links and the \(S^3\) spin multiplet. The analytic disk is too small to address the physical crossover.

### A group effect, and where it stops

**PROVED.** There is a way SU(2) suppresses a winding contribution beyond ordinary character positivity. For independent Haar \(A,B\) and an irreducible unitary representation \(\rho\) of dimension \(h\),
\[
 \int \rho(ABA^{-1}B^{-1})\,dA\,dB = h^{-2}\mathbf 1 .
\]
Averaging the conjugation first gives \(\chi_\rho(B)\mathbf 1/h\), then matrix coefficient orthogonality gives the other \(1/h\). In SU(2) the multiplier is at most \(1/4\) for **every** nontrivial irreducible representation, whereas in \(U(1)\) there is no loss.

This can actually lower a doubling defect in a controlled gluing experiment. Let a positive trace-class block transfer \(T\) commute with an SU(2) action, with simple invariant top vector, and normalize it to top eigenvalue 1. Insert an independently averaged commutator of the symmetry at each join. This multiplies the eigenvalues in each spin sector by \(h^{-2}\), fixing the singlets. In the small-defect range \(\sum_{i>0}x_i\le1/2\) for the original excited eigenvalues, the defect
\[
 2\log(1+\textstyle\sum x_i)-\log(1+\textstyle\sum x_i^2)
\]
is increasing in each \(x_i\), since \(1/(1+\sum x_i)>x_i/(1+\sum x_i^2)\). Thus this operation decreases the defect if any positive nonsinglet weight is present. The result passes to infinitely many levels by convergence of the sums.

**GUESSED application only.** One would need an actual integration or bound on Wilson joins giving such averaging on propagating sheet channels and controlling the remaining singlets. Flat torus holonomies commute, so their commutator is the identity. They do not supply independent Haar draws. Local gauge averaging already acts trivially on physical singlets, and the neutral plaquette tubes above survive. The sign for the modified join supplies no sign for the actual four-dimensional ratio. I have no mechanism controlling that full ratio at large \(D\) for general \(b\).

### What the conjecture would imply

**CITED.** The appropriate input for lines 84–85 is available as a posted result, stronger than a statement about two spins. [Ding, Huang and Yang, Theorem 1.1 and Remark 1.3](https://arxiv.org/pdf/2611.04908#page=2) concern constant boundary magnetization and free-boundary spin correlations. Those statements alone give no estimate here for the full torus trace. In [OpenAI, *Sharp mass bounds for the two-dimensional O(4) model*, Theorem 3.1, p. 12, (3.1), (3.3)](https://github.com/openai/math/blob/main/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/paper.pdf#page=12) the bound is on precisely this periodic \(\Delta\). For sufficiently large even \(D\ge C\Xi(b)\) it states
\[
 0\le\Delta(D;b)\le C(1+b)^p D^p e^{-cD/\Xi(b)},\qquad
 \Xi(b)=\exp\!\big(\pi b+C\sqrt{(1+b)\log(2+b)}\big).
\]
I use the stated estimate conditionally and have not audited that preprint.

**PROVED implication, conditional on this estimate and (SHEET).** At each fixed \(b>0\), the factor \(8D^2\) still leaves exponential decay. In the transfer notation above,
\[
 (\lambda_1/\lambda_0)^D\le s_D(D^3)\le e^{\Phi_4(D)/8}-1 .
\]
Hence the width-\(D^3\) transfer gap has liminf at least \(c/\Xi(b)\) along even sizes. To pass to any local limit along multiples of four, double the three spatial directions first starting at \(D/2\). This gives \(s_{D/2}(D^3)\le e^{\Phi_4(D/2)}-1\to0\). In a periodic trace with insertions in a fixed slab, replacing the transfer along the complement by its top projection therefore costs \(o(1)\) in trace norm after top normalization. The insertion operator is bounded by the supremum of the observable in operator norm after the same normalization, by pointwise kernel domination by the unmarked transfer power. On the infinite cylinder, subtracting the top projection between two such slabs at separation \(r\) bounds the connected correlation by the product of their sup norms times \((\lambda_1/\lambda_0)^r\). Pass first at fixed \(r\), then use the positive spectral representation of reflected autocorrelations on the dense local states. This yields a **lattice** gap in those periodic limits. It asserts neither uniqueness among all boundary conditions nor a continuum gap.

**PROVED scale qualification with cited inputs.** To make the upper bound small at large \(b\) the preliminary estimate permits, for example, even \(D\) of order \((1+b)^2\Xi(b)\), hence \(\log D=\pi b+o(b)\). There is a sharper reading of the same paper. Its pp. 77–78, (9.2) and proof of Theorem 9.2, with the trajectory coverage stated on p. 81, give a starting even size \(n_0\asymp e^{\pi b}/\sqrt b\) at large \(b\) with \(\Delta(n_0)\le2^{-10}\). Its Proposition 2.2, (2.12), p. 11, gives \(\Delta(2n)\le64\Delta(n)^2\) in that range. Iteration gives \(64\Delta(2^k n_0)\le (1/16)^{2^k}\). Thus **if** (SHEET) holds, on that sequence taking the \(D\)-th root removes even the \(D^2\) factor, giving a lower gap bound \((\log16)/n_0\) in the corresponding periodic limits. A small constant \(\Delta(n_0)\) at just one size would not suffice for \(S(n_0)\) to be small. On the one-loop physical length stipulated in NOTE the exponential power ratio is \(11/(3\pi)>1\). This gap bound deteriorates in physical units. The cited COMB row and its hypotheses are absent from the packet. I have not verified its \(p\) threshold.

### Data and controls

**CITED data, ARGUED as checks only.** From `opus56-exercise/o4.log` and the bond normalization in `o4.c`, \(\Delta'=8D^2(e_D-e_{2D})\) where \(e_n\) is the mean per bond. Simpson integration at spacing \(1/8\) with the exact zero at \(b=0\) reproduces all 21 central \(\Delta\)'s in `t1.txt` to their printed precision. Its minimum listed separation is 105.2 quoted standard errors. I have not validated the simulation errors, the underlying four-dimensional ensembles or quadrature systematics. Those numbers cannot certify the inequality.

**OPEN for the slope, line 98 · CITED data and ARGUED reading.** From `tie2.txt` and `tie4.txt`, \(S'=64D^4(e_D-e_{2D})\) gives about \(96.29\pm0.25\) against \(\Phi_4'\simeq95.62\pm0.58\) on averaging the two four-dimensional rows and dividing their scale derivative by \(b=2\). Treating quoted errors as independent, the difference is only about one combined standard error. The coarser `p4slope.txt` and `o4.log` central values at the same point even have the reverse ordering, \(95.09\) against \(95.06\). Matched grid points at \(D=3,4\) have maximum central ratios about \(0.605,0.430\) respectively. Correct wording is “no resolved violation on these tests”. Failure of a slope inequality somewhere would not by itself refute the integrated inequality. I used arithmetic on the saved readings only, at niceness 10, one thread, peak resident size below 20 MB. Logs are in `(tmp path)` (sampled and exact origin respectively).

**CITED and ARGUED, T4.** The scale ordering is consistent with [Langfeld, Lucini and Rago, p. 4, before (18)](https://arxiv.org/pdf/1204.3243#page=4) for compact Wilson \(U(1)\) and [Hasenbusch, abstract](https://arxiv.org/pdf/cond-mat/0502556#page=1) for XY. These are numerical transition estimates. In a common interval with exponentially small periodic XY defect and a genuinely gapless periodic four-dimensional photon, the transfer argument above would contradict the group-general comparison. Lines 97 and 102 should state that conditional obstruction. Two transition estimates alone do not prove the required finite-volume laws. **GUESSED.** The five-dimensional variant is a further physics control. I have no verified counterexample from it.

**CITED source record.** The input digests, including the four downloaded PDFs in separate temporary directories, are in `(tmp path)`. The numerical checks used the supplied logs. I did not run a new simulation or a PLAN job.

RESULT: 1 OPEN for matched J. The continuum prediction HOLDS with a = 10/33 and target −20 D_g C_A/π^6. 2 The inference of no Banks–Zaks entry FAILS. Each fermion sign HOLDS and radiative return with entry implies H and defeats (M) conditionally. 3 SHEET remains OPEN in general. It HOLDS uniformly at sufficiently small b. The quoted strong-coupling leading term FAILS for D ≥ 4.
