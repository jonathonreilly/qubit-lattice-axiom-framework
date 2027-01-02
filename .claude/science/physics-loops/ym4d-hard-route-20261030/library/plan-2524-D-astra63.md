> **Expert prompt • Arthur Jaffe** (my reconstruction for this problem, not a quotation)
> Win by bounding a positive, scale-localized stress fluctuation directly under the Wilson law, with an error that survives vacuum selection. A trace bound misses radiation and support alone misses its strength. The proposed power discount guards against earlier energies but may charge too much for them. Try to pay for them by locality and a change of Lorentz frame. Start with a falsifier, then isolate what the dynamics must add. Keep the same vacuum through every limit.

**ARGUED • Choice of problem.** Keep the Clay goal. Separate existence, uniqueness of the vacuum in the representation used, and a positive lower spectral edge above it. I see no defect in asking for existence and a gap together. A dip in one channel is an intermediate diagnostic. The better operational question is which positive fluctuation one can make small using the action at arbitrarily long *physical* distances, without losing the protection against a large intermediate energy. I test whether one can use a single Euclidean scale for this. No purchase, account or external action is needed for the work here.

**PROVED • Cheap rejection rule, before testing.** Write F(b) = ν(0 < E ≤ b). Reject any proposed sufficient hypothesis if it also holds with F(b) ≥ c b¹⁰ for every sufficiently small b and some c > 0. The term b = a alone forces the discounted supremum to be at least √c, for every d. Conversely, if the proposed bound holds along a sequence, F(a)/a¹⁰ tends to zero there. This is only the necessary direction. A guide with persistent radiation should therefore score high, and evidence for the desired bound should point down.

**Finding.** D remains **OPEN**. I found neither a proof on the Wilson trajectory nor a counterexample on it. The most useful result for the full gap is (4)–(11). **PROVED in writing, subject to review**, the separate three-point task can use \(\lambda>5+M\), and in that joint argument D can be replaced by an arbitrarily small reading of \(t^{10}\int e^{-tE}d\nu\) at isolated late times. §2 shows exactly why a two-point argument for that replacement would fail. The action estimates are (17), (24), (26) and especially (29)–(31). They let the positive test use only noisy shells around the insertions, each of vanishing physical thickness. The correlation carried by those shells remains unpaid. No statement of the November base has been tested.

## 1. Scope and conventions

**CITED.** The [Clay problem, Jaffe–Witten §4, pp. 6–7](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) includes local gauge invariant fields, short-distance identification, stress and operator products. A working version asks for those properties up to justified mixing in the filtration, the Wightman axioms and \(0<\inf\operatorname{spec}(H|_{\Omega^\perp})<\infty\) for each compact simple group. The brief's short parenthesis is incomplete if read without this identification. I do not replace the problem by a spectral condition on an unidentified field.

**CITED as hypotheses, no base replay.** LANE denotes the staged hard-route folder at supplied revision `5f602db41`. PLAN and CHECK are LANE/library/next-plan-2524-astra63.md and its -check.md. N denotes _releases/OpenAI-YM-20261104/lean/YangMills. References below to N give file stem and lines in the .lean file.

* Fix any \(g,\ {\tt run}:\mathrm{Wilson.Construction}\ g,\ m:\mathrm{MatchedRun}\ {\tt run}\), strictly increasing \(p:\mathbb N\to\mathbb N\) with proof \(h\). Let \(\ell={\tt run.refine}\ p\ h,\ \mathcal T=\ell.{\tt hierarchy},\ c_*=\mathcal T.{\tt selected}\). Use \(m.{\tt refinement}\ p\ h\) and a Phases witness of its continuum clause. Only this \(\mathcal T\), its own stress and \(c_*\) are used for D. The estimates below apply to **each** such choice. This is a quantified witness, not an assertion that a particular choice satisfies D. N/PerturbativeMatching 17–53, Existence 18–37, CorrelationHierarchy 24–49,117–152,177–197, VacuumReconstruction 14–40,50–149, Wightman 73–112,226–277.
* At fixed physical arguments take full mesh limit at fixed period index, then period limit along \(p\circ\ell.{\tt indices}\), giving the unselected correlations. Where used, send separation of trains to infinity **next**, then localize in character, all before changing the final scale. N/WilsonLattice 20–78, FiniteVolume 33–42, Phases 13–48. Focus on defining SU(2) for the finite-action attempt. Haar is probability and the Boltzmann factor is \(\exp[-\beta\sum_P(1-\operatorname{Re\,tr}U_P/2)]\). Mesh is inverse denominator, independent of the increasing physical periods. The running in N/LatticeFields 50–67 has positive logarithmic slope. N/CutoffTrajectory 30–39 gives periods divisible by four. No strong bare bound is carried into that limit.
* Use time last in N, denoted 0 here. \(T\) is Reconstruction.minkowskiStress, hence \(T_{0j}=i\mathcal T.{\tt stress}_{0j}\) in continued labels. Take \(j_i=T_{0i}, W_{ij}=\partial_i j_j-\partial_j j_i\) with antisymmetric extension. Use \(px=Et+\mathbf k\cdot\mathbf x\), translation character \(e^{ipx}\), two-point wave \(e^{-ipx}\) at difference \(x\), all Fourier constants in the measure. Sum the three diagonal curl measures to get \(\nu\). Set \(w=\sqrt F,\ v(b)=b^{-5}w(b),\ V_d(a)=\sup_{a\le b\le1}(a/b)^dv(b)\). D means some fixed \(0<d<\infty\) has \(\liminf_{a\downarrow0}V_d(a)=0\). Changing the fixed upper endpoint on the same energy axis costs at most \(O(a^d)\) on the difference of intervals by local boundedness. Rescaling units multiplies arguments and normalizations by fixed positive constants. All infrared limits here are **after** fixing the physical theory.

**CITED and used.** LANE/library/plan-2514-T-astra63.md:29–77 proves the stress measure and Laplace reading from the phase source, checked by the row 2519 reviewer in its -check.md:194–200. PLAN:240–264 and CHECK:343–360 give the curl and rest comparisons. I use the former stress representation. Here is the reduction needed here. The vacuum expectation of a derivative is zero by translations. Unique translation vacuum and the cone then exclude an atom at \(E=0\). Hermiticity and the spectral theorem give positivity, and temperedness on the cone gives polynomial growth and finiteness on bounded energies. For \(s=p^2>0\) the stress rest covariance on a traceless spatial matrix \(B=B^t\) is \(s^2\|B\|_{\rm HS}^2d\rho(s)\), with shell \(d^3 k/(2E)\), \(E=\sqrt{s+|\mathbf k|^2}\), \(\rho=\rho_2\ge0,\ \rho((0,1])<\infty\). This last finiteness follows by testing the time-time entry on a fixed nonzero spatial annulus, since its spin-two numerator is \(2|\mathbf k|^4/3\) against \(d\rho\). The null range is \(pp\) only.

**PROVED given that representation.** Align \(\mathbf k\) along 1. Conservation eliminates the rest time row. Only \(W_{12},W_{13}\) contribute, each with multiplier of modulus \(|\mathbf k|^2/\sqrt{s}\) on the corresponding rest shear, by boosting the time row and differentiating. The two symmetric matrix tests have total squared norm one. Both the scalar rest trace and \(pp\) give longitudinal rows, hence zero. Thus
\[
 d\nu=|\mathbf k|^4 s\,d\rho(s)\,d^3k/(2E),\qquad
 c b^6\!\int_{0<s\le b^2/4}s\,d\rho
 \le F(b)\le C b^6\!\int_{0<s\le b^2}s\,d\rho.                 \tag{1}
\]
The upper estimate uses \(E\ge|\mathbf k|\) and the lower uses \(b/4\le|\mathbf k|\le b/2\). In particular \(F=o(b^8)\) supplies only \(v=o(1/b)\). If \(d\rho\ge c\,ds\) near zero the lower estimate triggers the rejection rule. A gap implies D for every d by the upper endpoint argument. The positive density \(e^{-1/s}\) on \(0<s<1\) gives \(v^2\le C e^{-1/b^2}\) at small b by (1), hence D by splitting at any fixed small b and then lowering the split. It has support arbitrarily near zero. This last control is spectral data, with no claim of a stress implementation.


## 2. A single time and the obstruction to using it naively

**PROVED.** Define
\[
 C(t)=\int e^{-tE}\,d\nu,\quad
 Y(t)=t^{10} C(t),\quad
 {\cal E}:\quad\liminf_{t\to\infty}Y(t)=0.                         \tag{2}
\]
These are genuine point readings at two distinct **Euclidean** points. In N/StressTensor 59–65 use the grade-five labels
\(D_{ij}=\mathrm{derivative}(4,i,\mathcal T.{\tt stress}_{0j})-
\mathrm{derivative}(4,j,\mathcal T.{\tt stress}_{0i})\).
Use the points \(-t/2,+t/2\) on the time axis. The selected sum of \(D_{ij}D_{ij}\) is \(-C(t)\). Indeed N's derivative rule and permutation apply separately at the two points. The two Wick factors \(i\) supply a minus. The ordered tube wave for the stress has multiplier \(e^{-tE}\) by the phase-source argument cited in §1. Spatial differentiation brings opposite signs on the two entries and is justified under the integral by the cone and exponential. Equivalently take the token for \(iD_{ij}\) twice, using multilinearity and surjectivity. The same computation works at each character with its own measure, since the stress adjoint, covariance and tube bounds hold there. In particular \(C_\chi(t)\ge0\) is continuous in \(\chi\) at each fixed t by CorrelationHierarchy 131–134. This construction needs neither a diagonal contact subtraction nor an infinite spatial average.

For brevity use \(a=1/t\). Then
\[
       v(u)^2\le(a/u)^{10} e^{u/a}Y(1/a)\qquad (u>0).               \tag{3}
\]
Conversely D implies \({\cal E}\) on its own sequence. For \(E\le a\) use \(v(a)^2\), and on \(2^{j-1}a<E\le2^ja\) use \(2^{10j}e^{-2^{j-1}}v(2^ja)^2\) for the contribution to Y. Through 1 these sum to \(O_d(V_d(a)^2)\). Above 1 the polynomial growth of F makes the tail smaller than every power of a. This reasoning also proves that \({\cal E}\) is equivalent to a vanishing liminf of \(\sup_{a\le u\le1}e^{-\gamma u/a}v(u)\) for **any** fixed \(\gamma>0\). For the converse with that exponential discount, take the time \(K/a\) with \(K>4\gamma\) in the same shells, paying a fixed \(K^{10}\).

**PROVED counterexample to the reverse two-point inference, including the quantifier over d.** Choose \(x_1\) sufficiently large and
\[
 x_{j+1}=\tfrac43(x_j+3\log x_j),\qquad m_j=e^{-x_j}.
\]
Put \(\rho=\sum_j m_j\delta_{m_j^2}\) below 1. Any polynomially bounded positive completion above 1 is harmless. This is locally finite at zero. Set \(a_j=m_j/x_j^2\). On the masses \(m\ge m_j\), \(C(1/a_j)\le e^{-x_j^2/2} C(1/(2a_j))\) for that contribution, so normalization still gives zero in the limit. For the smaller masses bound the spatial integral by \(C a_j^6\) using \(E\ge|\mathbf k|\). Their contribution to Y is at most
\[
 C a_j^{-4}\sum_{i>j}m_i^3\le C x_j^8 e^{4x_j-3x_{j+1}}= C x_j^{-4}.
\]
Here and below a geometric majorant follows from \(x_{j+1}\ge4x_j/3\). Thus \({\cal E}\) holds. But for \(a=e^{-x}\) between \(2m_{j+1}\) and \(2m_j\), the term \(b=2m_j\) gives \(V_d(a)^2\ge c\exp(x_j-2d(x-x_j+\log2))\) by (1). Up to \(x=x_j+3\log x_j\) this tends uniformly to infinity for each fixed d. Thereafter \(b=a\) and the next atom give \(V_d(a)^2\ge c\exp(4x-3x_{j+1})\ge c\). Thus D fails for **all** d. This is a transverse positive stress two-point example, not a Wilson theory or a counterexample with the three-point property. In particular just using a large fixed power in place of an exponential in (3) would be wrong.

**Decision (ARGUED).** The useful question about (2) is whether it does the full job of D in the actual proposed gap argument. The following estimate has no three-point assumption. Its corollary compares consumers under exactly the same optional hypothesis I. I do **not** use I to prove (2) or D.


## 3. A clearance estimate with an exponential tail in the energy of a suitable frame

**PROVED, conditional only on the witness, with prior Ward identity cited below.** For this section use the PLAN normalization
\[
 \langle W_I(x) W_J(0) W_K(z)\rangle=\int e^{-iqx+irz}dF_{IJK}(q,r)
\]
in distribution notation, unrelated to the cumulative function \(F(b)\). Both state momenta are forward by spectral resolution on the outer letters. Let \(B_M(u)\) be \(u^{-15}\) times the supremum of the absolute imaginary pairing of \(F_{23,12,13}\) against \(\phi(q/u,r/u)\), with the real simultaneous spatial rotation invariant, exchange symmetric tests of PLAN:45–57. Time coordinates lie in \([-1,1]\), spatial norms at most 2, Cartesian derivatives including order zero through total order M bounded by one.

For **any** \(M\ge0,\ 0<\alpha<1\), take a sufficiently large fixed \(M'\ge M\) for a tempered bound. There are constants \(A\ge 2,c>0,C,m'<\infty\) such that for \(0<b\le1,\ 0<\delta\le1/8,\ m=5+M,\ J=\lfloor1/(2\delta)\rfloor\),
\[
\begin{aligned}
 v(b)^2\le{}& C\delta^{-m}\sum_{l=0}^{J}e^{-c l^\alpha}
                         B_M((1+(l+1)\delta)b)\\
 &+ C\delta^{-m'} e^{-c \delta^{-\alpha}}
           \sum_{j\ge0} e^{-c 2^j} B_{M'}(A2^j b).
\end{aligned}\tag{4}
\]
Only the far term requires a tempered order. (4) is a bound on the witness without any smallness hypothesis on the triple.

The main difficulty is an almost lightlike second momentum of large energy. A temporal Gaussian alone does not cut it out once a causal spatial cutoff is inserted. There are two ingredients. A curved spatial boundary gives a decay that pays for invariant mass. Covariance then allows an energy reduction even for the projected functional in I.

### 3.1 Ward test

**CITED.** I use the distribution identity of PLAN:320–338, checked in CHECK:114–146. For \(I=ij,J=ik,K=jk\), distinct \(i,j,k\), the commutator
\(B(z,y)=\langle W_K(z)[W_I(y),W_J(0)]\rangle\) is supported in \(|\mathbf x|\le |t|\), \(y=(t,\mathbf x)\). Its pairing with \(i_{\mathbb C}P(\mathbf x)g(t)\), \(P=-|\mathbf x|^2/2\), \(\int g=1\), is \(\langle W_K(z)W_K(0)\rangle\). A Schwartz extension from a neighborhood of this support suffices. The underlying compact implementation acts on **all** fields. Integration by parts in the curl gives the rotation charge, and the rotation about the middle point sends \(W_J\) to \(W_K\). The identity uses differences and not restriction of a three-point product to coinciding points.

**PROVED.** Scale the differences to \(by,bz\). This divides triple pairings in the scaled variables by \(b^{15}\), and two-point readings by \(b^{10}\), since the charge test has length power five after integration. In the rest of §3 use dimensionless frequencies \(q,r\) (physical arguments divided by b). Take a real nonnegative bra cutoff \(\psi(q)\) equal to one on the forward cone through energy 1, supported in \(|q_0|\le 1+\delta/4,\ |\mathbf q|\le 3/2\), with derivative costs \(C_l\delta^{-l}\). Take it spatially radial. The lower bound after summing the three choices of K is \(v(b)^2\). The transfer frequencies of the charge are \(\lambda=q-r\) and \(\lambda=r\). Write \(w=|\lambda_0|,\ k=|\boldsymbol\lambda|\) locally in this proof.

Use \(R=1/\delta,\ \tau=t/R\), \(g(t)=c_p R^{-1}e^{-\tau^{2p}}\). Take integer \(p\ge1\) large as specified below and normalize to integral one. Multiply \(P g\) by
\[
 H(t,\mathbf x)=\int_1^2 h(u)
 {\bf 1}_{|\mathbf x|\le R\sqrt{\tau^2+u^2}}\,du.                  \tag{5}
\]
Here \(h\) is a smooth probability density inside \([1,2]\) specified below. This is smooth, identically one on an open neighborhood of the causal cone, and the resulting charge test is Schwartz, since each fixed derivative of the spatial factor has polynomial growth along its support. Its transform \(K_R\) is real, even and spatially radial. Differentiating the Fourier kernel gives
\[
 \|\partial^l K_R\|_\infty\le C_l R^{5+l},                         \tag{6}
\]
by integrating the absolute monomials over the balls and the time weight. The order l denotes any Cartesian derivative of that total order.

All changes to a frequency test involving spectral support below are equalities on a neighborhood, since this is distributional support.

### 3.2 Two bounds for the same Fourier kernel

**PROVED.** For all fixed derivative orders d we have, with adjusted constants,
\[
 |\partial^d K_R(\lambda)|\le C_d R^{5+d}
 \exp[-c(R(w+k))^\alpha].                                        \tag{7}
\]
To see this, take \(\zeta>1\) near one and p large so \(\zeta+1/(2p)<1/\alpha\). Construct h by convolving probability boxes of radii \(\epsilon n^{-\zeta}\), \(n\ge1\), translated in total to center \(3/2\) and with sum of radii below \(1/2\). The sum of independent variables converges absolutely. Its density is smooth with derivative bounds \(C^{n+1}(n!)^\zeta\). Differentiate n distinct factors once, costing the product of the inverse radii in variation, keep the next bounded density and one more for continuity. The extra polynomial is absorbed by C. The smooth step \(f(s)=\int h(u){\bf1}_{s\le u^2}du\) obeys the same bounds. On the transition interval this follows by Taylor composition with \(\sqrt s\), whose Taylor coefficients are bounded by a geometric sequence uniformly there. Explicitly the coefficient of order n from a term of order j in the outer Taylor jet is bounded by \(C^{n+1}(j!)^{\zeta-1}\binom{n-1}{j-1}\) for \(1\le j\le n\), by compositions of n. Multiply by \(n!\) and sum. Only finite jets are used.

In \((\tau,X)=(t,\mathbf x)/R\) the cutoff is \(f(|X|^2-\tau^2)\). For n derivatives along any one coordinate the same jet argument gives \(C^{n+1}(n!)^\zeta(1+|\tau|)^n\) on its support, since \(|X|\le|\tau|+2\). Derivatives of the time factor cost \(C^{n+1} n!\exp(-c|\tau|^{2p})\) by a circle of fixed small radius. Multiplication by any fixed monomial for the kernel derivative and by P changes the polynomial weight by a fixed degree. The product rule and integration in X and \(\tau\) therefore cost at most \(C_d^{n+1}(n!)^{\zeta+1/(2p)}\), since maximizing \(x^n e^{-c x^{2p}}\) costs \(C^{n+1}(n!)^{1/(2p)}\). Integrate by parts in a largest frequency coordinate n times, taking n the integer part of a sufficiently small constant times \((R(w+k))^{1/(\zeta+1/(2p))}\). The bound \(n!\le n^n\) gives (7), with (6) at small arguments.

There is a second bound on \(k\le w+C_0\) for any fixed \(C_0\). It reads
\[
 |\partial^d K_R(\lambda)|\le C_d R^{5+d}
  \exp[-c\sqrt{(1+w)(1+(w-k)_+)}].                               \tag{8}
\]
Here no smoothness in u is needed. For a fixed ball in (5) set \(X=\sqrt{\tau^2+u^2}\,Z,\ |Z|\le1\) before deforming the \(\tau\) contour. Apart from the monomials and volume power of this square root the integrand has factors \(e^{-\tau^{2p}}\), the temporal wave and the spatial wave. Shift \(\tau\) to \(z=\tau+i\,\mathrm{sign}(\lambda_0)\eta\) for the positive Fourier sign, with \(H_0=\sqrt{1+\tau^2},\ \eta=\epsilon H_0/R\), \(\epsilon>0\) small. Use either sign at zero. Along this deformation \(\operatorname{Re}(z^2+u^2)>0\), and \(|e^{-z^{2p}}|\le C e^{-c|\tau|^{2p}}\) by the small sector at infinity. The derivative of the parametrization is bounded. Closing segments tend to zero for each fixed frequency by this decay against at worst a linear exponential. Thus this is a legitimate contour change for each \(Z,u\).

Put \(q_* = |\operatorname{Im}\sqrt{z^2+u^2}|/\eta\). Then
\[
 q_*\le1,\qquad
 (1-q_*^2)(\tau^2+u^2+\eta^2 q_*^2)=u^2,\qquad
 1-q_*\ge 1/(8H_0^2).
\]
Indeed \(|z^2+u^2|\le |z|^2+u^2\) gives the first inequality, equating real and imaginary parts after squaring gives the identity, and \((\tau^2+u^2+\eta^2 q_*^2)/u^2\le H_0^2+\eta^2\le 2H_0^2\) gives even a factor \(1/(4H_0^2)\). Consequently the two waves cost at most
\[
 \exp\{-\epsilon [(w-k)H_0+k/(8H_0)]\}.
\]
The negative part of \(w-k\) costs at most \(\epsilon C_0H_0\) in the exponent, absorbed by part of the time decay. Spend another part to supply \(H_0\) inside the decreasing exponential, up to a fixed factor. If \(D=1+(w-k)_+\), then \(D H_0+k/H_0\) dominates both D and \(2\sqrt{Dk}\), and \(1+w\le D+k\). This proves (8) after integration of the remaining polynomial times time decay. Taking the geometric mean of (7) and (8) retains both gains. The contour shift is **small in units of the scaled radius**. Shifting by a fixed fraction of that radius would cost a growing factor on the spacelike side.

### 3.3 Why the projected triple suffices after boosting

**PROVED.** Use \(U=(W_{23},W_{31},W_{12})\) and write G for \(1/6\) times the alternating sum of ordered Fourier triples of U with distinct components, in the indicated orientation. For a simultaneous spatial rotation invariant test, the scalar pairing of each distinct triple is its alternating sign times that of G. Proper signed permutations of the spatial axes prove this by mapping any ordered basis to any other with signs of product equal to the permutation sign. In particular the displayed \(23,12,13\) component is G on such tests. G itself is invariant under simultaneous proper spatial rotations, since the determinant on U is one. Conjugating a real-test pairing reverses the order and interchanges q and r, so its imaginary part is unchanged by symmetrizing the test. Thus **arbitrary real** smooth compact tests inside the box are allowed for \(\operatorname{Im}G\) at cost \(C_M B_M\) in the normalized pairing. Average first over rotations and then over exchange. The ball supports are unchanged and the Cartesian derivative costs are bounded by the chain rule. This reasoning concerns G, not a lone noninvariant component. In §3.1 take the alternating reduction **before** breaking tests into angular pieces. Both ordering kernels including the bra cutoff are real and invariant. On taking the real part after multiplication by \(i_{\mathbb C}\) only imaginary parts remain.

Fix a spatial direction n and denote by \(L_z,\ z>0\), the momentum boost with light coordinates parallel to n transformed by
\[
 (p_0+p_\parallel,p_0-p_\parallel,p_\perp)
 \mapsto ((p_0+p_\parallel)/z,z(p_0-p_\parallel),p_\perp).
\]
Write \(S_z\) for simultaneous pushforward on the two momenta. For any fixed real test \(\phi\), the pairing of \(S_zG\) with \(\phi\) is a Laurent polynomial with powers between \(-9\) and 9. In fact every differentiated stress transforms as a rank-three tensor (linear combinations for the curls), because the coordinate derivative contributes one Lorentz matrix and the stress two. Insert the vacuum invariant unitary on each letter in the distribution, use the chain rule, and Fourier transform in the two differences. Both determinants are one. The entries of either boost or inverse are linear combinations of \(1,z,z^{-1}\). This argument applies also after dilation by b, which commutes with the boost.

Here is the needed interpolation, including the direction of transport. If \(\phi\) is supported in a region carried to energies and spatial norms at most U by **each** \(L_{z_i}\), with 19 distinct \(z_i\) in \([Z,2Z]\) at fixed distinct ratios to \(Z\ge1\) (take \(z_i=Z(19+i)/19,\ 0\le i<19\)), write
\[
 \langle G,\phi\rangle
    =\sum_i c_i \langle G,\phi\circ L_{z_i}^{-1}\rangle .           \tag{9}
\]
Indeed the right-hand pairings are evaluations of \(S_{1/z_i}G\) on the **same** test. Multiply the Laurent polynomial by the ninth power of its argument, interpolate at \(1/z_i\), and evaluate at 1. The coefficients are real and polynomially bounded in Z by the product formula for Lagrange interpolation (separations are fixed multiples of \(1/Z\)). This avoids applying I to any additional tensor component. A direct replacement of a boosted curl by a spatial rotation of a curl would be invalid.


### 3.4 Summation

**PROVED.** Let \(\theta\) be smooth, one on \((-\infty,1/2]\), zero on \([3/4,\infty)\). For \(0\le l\le J\) let \(\Theta_l(r)\) be
\(\theta((r_0-1)/\delta-l)\) times fixed cutoffs equal to one on a neighborhood of the cone through \(1+(J+1)\delta\), supported in \(r_0>-1,\ |\mathbf r|<7/4\). One may use a fixed upper plateau through \(13/8\) for the latter cutoffs. Use \(\Theta_0,\Theta_l-\Theta_{l-1}\) for \(1\le l\le J\) and \(1-\Theta_J\). For the differences \(w\ge l\delta/4\) on the test support in either ordering, since \(q_0\le1+\delta/4\). The low tests are in the boxes of (4) after rescaling to \(1+(l+1)\delta\). All these rescalings are bounded. Derivatives on the plateaus cost \(\delta^{-1}\) per order. Derivatives on the kernel cost the same by (7), with the initial \(R^5\) and the gain \(e^{-c l^\alpha}\). This proves the first term.

For the rest we can include a fixed cutoff \(r_0>1+1/4\) equal to one for \(r_0\ge1+1/3\), since on the forward cone the remainder starts no earlier than \(1+(J+1/2)\delta\). Thus \(w\) is bounded below. Partition r by a fixed smooth partition on unit cubes enlarged by bounded amounts, with bounded overlap and uniform derivative bounds, obtained by dividing translates of a bump by their sum. Drop cubes disjoint from the forward cone (use the closed supports). For each remaining cube choose \(p\) in the cone in its closure, and put
\[
  H=1+p_0,\quad D_0=1+p_0-|\mathbf p|,\quad
  U=\sqrt{H D_0},\quad Z=\sqrt{H/D_0}.
\]
Throughout the relevant support \(w=p_0+O(1),\ k=|\mathbf p|+O(1)\), so \(k\le w+C_0\) and \(\sqrt{(1+w)(1+(w-k)_+)}\) is comparable to U. Both (7) and (8) apply, giving derivative bounds through \(M'\) by \(C\delta^{-5-M'}e^{-c\delta^{-\alpha}}e^{-cU}\) for the product test. In particular the spacelike excess used in (8) is **bounded independently** of \(\delta\).

Take n along \(\mathbf p\), arbitrary at zero. For all \(z\in[Z,2Z]\), the large light coordinate of r after boosting is \(O(H/Z)\), the small one is \(O(Z D_0)\) and the transverse coordinates are bounded. Both of the first two bounds are \(O(U)\). The entire bounded q box moves by at most \(O(Z)=O(U)\). For \(2^j\le U<2^{j+1}\) use (9) and test at physical scale \(A 2^j b\) for a fixed sufficiently large A. The linear changes of variables, \(15\)-power normalization ratio, interpolation coefficients and derivatives through \(M'\) together cost only a fixed power of \(2^j\). There are at most polynomially many cubes there since \(p_0\le U^2\). Absorb all these powers in half the exponential in U. This proves (4). The original partition converges in Schwartz tests at fixed parameters. The new series converges absolutely using the polynomial bound at large u from temperedness for \(B_{M'}(u)\). This also justifies the summation without assuming that the ordered Fourier distribution is a measure.

**CHECKED by the author, alternate checks of the scales.** In the shell picture a nearly null ket of energy N against a bounded bra has total invariant mass at most order \(\sqrt{1+N}\) when the ket mass squared is \(O(N)\), by expanding the squared sum. If the ket is instead at rest this cost is of order N. These match U in the two cases. In the Fourier estimate one can also obtain the first scale by balancing \(H_0+k/H_0\) on the deformed contour and the second by retaining the temporal wave alone at \(k=0\). The contour proof and interpolation are written proofs, not kernel verifications of the analysis.


## 4. What (4) buys for the mass gap

**PROVED implication, no assertion of its premise on Yang–Mills.** Write \(I_1\) for the following potential estimate, with the zero convention of the brief for I:
\[
 B_M(u)\le C v(u)^2(1+v(u))^P
     [1+\log^+(1/v(u))]^{-\lambda}\quad (0<u\le u_0),
 \quad P\ge0,\qquad \lambda>5+M .                                  \tag{10}
\]
All parameters are fixed and finite. This has **half the former strict lower boundary for \(\lambda\)**. Under the witness hypotheses,
\[
        I_1\ \land\ {\cal E}\quad\Longrightarrow\quad
          \text{a full gap}\quad\Longrightarrow\quad I\ \land\ {\rm D}.
                                                                         \tag{11}
\]
In particular this does not assume or decide I or use I in claiming D unconditionally. It changes both estimates one would need to prove jointly. The direction from \(I\land{\rm D}\) to the left side follows immediately from PLAN:61–62 and §2.

**Proof.** Choose \(0<\beta<\alpha<1,\ \sigma>1\) so that \(\sigma m<\beta\lambda\), \(m=5+M\). Use (4) with this \(\alpha\). On a good time from (2) take \(a=\eta/t\) with a small **fixed** \(\eta>0\) and put \(e=\eta^{-5}\sqrt{Y(t)}+a\). By (3)
\[
       v(u)\le 2^5 e\, \exp(\eta u/(2a))\qquad (u\ge a/2).
\]
Through \(u_0\), (10) gives \(B_{M'}(u)\le C e^2\exp((2+P)\eta u/(2a))\) when \(e\le1\). Above \(u_0\) the same bound holds with a new constant. Indeed \(1+u^k\) on \(u\ge u_0\) is bounded by \(C_\eta a^2\exp((2+P)\eta u/(2a))\) for \(a\le1\), and \(e\ge a\). Take \(\eta\le1\) so small that \((2+P)\eta A/2<c/2\) in (4). The entire far sum is now at most \(C e^2\) for \(a/2\le b\le a\). This is where the exponential in the **boosted** scale is essential. Polynomial tail bounds would not work.

Set \(\delta_n=d_0(n+1)^{-\sigma}\), \(d_0\le1/8\) sufficiently small that \(\sum_n\delta_n<1/4\), \(a_0=a,\ a_{n+1}=a_n/(1+\delta_n)\) and \(s_n=\sup_{a/2\le b\le a_n}v(b)\). The radii stay above \(a/2\) by the product bound. We show
\[
                 s_n\le B e\, e^{-n^\beta}                          \tag{12}
\]
where the exponential on the right is the ordinary exponential and B is a fixed sufficiently large constant. For clarity, e outside an exponential denotes the small parameter. The initial bound follows from (3). Take a small enough that \(2a\le u_0\) and \(B e<1\).

For \(b\le a_{n+1}\) in these intervals and \(0\le l\le n\),
\[
 (1+(l+1)\delta_n)b\le a_{n-l}
\]
by multiplying \(l+1\) factors, each at least \(1+\delta_n\). Thus the near sum through \(l\le n\) uses \(s_{n-l}\). Divide (4) by \(B^2 e^2\exp(-2(n+1)^\beta)\). Under the induction its contribution is at most
\[
 C(n+1)^{\sigma m}
 \sum_{0\le l\le\min(n,J)}
 \frac{\exp(-c l^\alpha+2(l+1)^\beta)}
      {(R_0+(n-l)^\beta)^\lambda},\qquad R_0=1+\log(1/(Be)).
\]
This uses subadditivity of \(x^\beta\) and monotonicity of the small-signal upper bound. The expression tends uniformly to zero as \(R_0\to\infty\). For example \(n+1\le(l+1)(n-l+1)\), the series with the extra \((l+1)^{\sigma m}\) converges, and the remaining ratio is \(O(R_0^{\sigma m/\beta-\lambda})\).

For \(l>n\) through J the argument is between \(a/2\) and \(2a\), so use \(C e^2\) from (3),(10). The divided contribution is bounded by
\(CB^{-2}(n+1)^{\sigma m}\exp(2(n+1)^\beta)\sum_{l>n} e^{-c l^\alpha}\).
The far term is at most
\(CB^{-2}(n+1)^{\sigma m'}\exp(2(n+1)^\beta-c' (n+1)^{\sigma\alpha})\).
Both factors multiplying \(CB^{-2}\) are uniformly bounded. Choose B first to make these two together at most half, then choose e small to make the previous term at most half. This proves (12) for all n and \(F(a/2)=0\) at a **positive** energy.

**CITED consumer.** PLAN:398–453, reviewed in CHECK:253–313, gives the full gap \(\ge a/16\) from this very hole, using locality, implementation on compact words, cyclicity and boost covariance. This use of a prior lemma is separate from my new estimate. The centered trace short-distance amplitude in N/CorrelationHierarchy 177–197 excludes a vacuum-only Hilbert space. Conversely a gap makes both outer curl vectors vanish below it (also at zero), so the ordered distribution is zero in any strictly smaller exterior box by the spectral theorem on the two ends and tensor test density. This gives I with arbitrary gain on a sufficiently small interval. The converse for D was in §1.

**Scope (PROVED).** On the same class the two *packages* are equivalent. With \(I_1\) fixed, (2) and D are equivalent there. With (2) fixed, \(I_1\) and I are equivalent there. Separately I implies \(I_1\) and D implies (2). I have no reverse proof for either individual estimate on Wilson vacua without extra premises, and no strict separation on those vacua. The example in §2 separates only the two-point tests. It could not admit both the witness laws used above and (10). The new quantitative bound (4) and the reduced demands in (11) do not themselves provide a nonperturbative estimate on the size of Y.


## 5. The Wilson experiment at distances t and 2t

**Strategy (ARGUED).** Try to pay for each doubling with the response to small changes of the Wilson density. I will need only tilts by a bounded **linear** function of a single defining SU(2) link. The issue is their cumulative size. Even if the final estimate fails, it matters whether an arbitrarily singular dependence on that link could carry the needed discrepancy. I prove a uniform tail bound for this possibility below.

### 5.1 Two gains and their sign

**PROVED.** Fix physical \(t>0\). Use the mark \(iD_{ij}\) of §2 via the spatial difference realization below on the time axis at \(t/2\). Multiply it by a remote train polynomial as follows. These marks, one per curl, will be denoted by the vector Q. The vector norm below includes summation over the curls. At a finite stage choose a polynomial P in the complex separated signatures of N/Phases 13–48 and their conjugates, \(\int |P|^2d\mu=1\) for the phase probability \(\mu\). Use the mark as station zero, a word at each positive integer multiple of a large spacing n for a factor in a monomial of P, reflecting with the OS adjoint for conjugates and padding by empty stations. Relative station positions can be taken from the origin. Choose n so all noncentral points are well to the future of the mark. Round all sites and use exact mirrors when reflecting. At each fixed stage the insertions stay separated within each term. A microscopic token for each label exists by N/CorrelationHierarchy 117–125 and LatticeFields 72–83. In particular, the OS adjoint of the \(iD_{ij}\) insertion has the same physical label. To see the sign directly, the derivative of the Euclidean mixed stress is odd under reflection of time, and the coefficient i is conjugated. Alternatively use the two-point continuation and the operator adjoint of the spatial derivative. Below we spell out the latter identification so no tensor law for an arbitrary microscopic representative is needed.

Use the time circle of length \(2L\) in lattice steps. For \(H>0\) the nearest integer to \(t\,\mathrm{denominator}/2\) (thus \(H/\mathrm{denominator}\to t/2\)), consider the following sets of spatial rows, meaning all spatial links in them:
\[
    X=(0,L),\qquad Y=(-H,L-H),\qquad O=(-H,L).
\]
The symbol O here denotes the outer pair. The mark uses the first positive half and fits in \((0,L-H)\) with fixed physical margins on the fine tail of every sufficiently large fixed period. Write \(Q_Z=\mathbb E[Q\mid Z]\) in the actual finite Wilson probability and set
\[
    S_X=\|Q_X\|_2^2,\quad S_Y=\|Q_Y\|_2^2,\quad S_O=\|Q_O\|_2^2 .
\]
No raw norm of Q is used as a continuum variance. The even time circle and nearest plaquette interaction give conditional independence of the two halves given either diametric pair. Indeed each non-cut link belongs to just one open half including its incident time bonds, and no plaquette uses non-cut links from both. Haar and the action reflect the halves into one another. By N/LatticeFields 55–66 this identifies \(S_X,S_Y\) with the two reflected words centered at rows 0 and \(-H\).

For precision about adjoints, one can use the following implementation of the mark throughout §§5–9. Use the **central spatial difference at a fixed physical separation \(r>0\)** on tokens for \(i\mathcal T.{\tt stress}_{0j}\) to form each curl. Their adjoint identification is literal by N/VacuumReconstruction 102–103. Within any term there is just one central token on each side, so all reflected configurations are separated. Take \(r\downarrow0\) after character localization at fixed t. This realizes exactly \(iD_{ij}\) by the derivative rule. The readings therefore have the required adjoint sign. More explicitly, the OS adjoint of the derivative label can be tested by continuing the derivative identity against separated words. On the ordered Euclidean section it is an ordinary spatial derivative. In the tube the same equality holds distributionally in the spatial variables by holomorphy and the identity theorem after smearing, hence on the boundary by N/VacuumReconstruction 110–136 and distributional integration by parts. Tensor testing and cyclicity identify the spatial derivative on the common word domain. Taking the adjoint there commutes with real spatial differentiation and faithfulness gives the label identity. The difference prescription alone suffices and avoids needing this last identification.

For X the two trains after reflection have symmetric offsets about the central pair, so after common translation the train law gives the phase integral with weight \(|P|^2\). For Y the center is shifted by \(t/2\) and a station can have a fixed offset relative to the new center. This still gives the same weight. Each positive station word is translated by that fixed offset and its negative partner is the OS reflection of the translated word. Each phase reading is translation invariant, by the translation law, tube uniqueness as in §1 and continuity from distinct time coordinates. Thus the central separations in the two readings are t and \(2t\). Polynomials P exist whose squared weights converge weakly to \(\delta_{c_*}\). The signatures are continuous, separate characters and generate a self-conjugate unital algebra. Approximate by Stone–Weierstrass the square roots of continuous probability bumps in shrinking neighborhoods of \(c_*\), then normalize. Full support permits every bump. This uses the train argument of LANE/library/plan-2514-R-astra63.md:43–68,425–440, applied to these two cuts.

Consequently, with \(\longrightarrow_*\) denoting mesh at fixed period, refined period, train spacing, character localization and then the spatial difference limit **in this order**,
\[
                         S_X\longrightarrow_* C(t),\qquad
                         S_Y\longrightarrow_* C(2t).               \tag{13}
\]
The same choices work for every fixed finite list of t, using inner limits before increasing the list. No simultaneous infrared and cutoff limit is used.

By the plaquette factorization, \(Q_X=\mathbb E[Q\mid O,\mathrm{row}\ 0]\) and \(Q_Y=\mathbb E[Q\mid O,\mathrm{row}\ L-H]\), since the extra outer row beyond the corresponding half has no effect. Projection gives the two nonnegative gains
\[
 N=S_X-S_O=\|Q_X-Q_O\|_2^2,\qquad
 D_f=S_Y-S_O=\|Q_Y-Q_O\|_2^2,\qquad
 N-D_f=S_X-S_Y .                                                   \tag{14}
\]
**The far gain is subtracted.** O is not diametric. Reflection does not identify its squared norm with a two-point function on this torus. Neither separate gain needs a limit. This avoids a problem with moving only one cut and calling its variance the new reflected word.

**PROVED bound on the actual gains.** In (1) change variables \(z=t\mathbf k\). At fixed s, \(t^6\) times the spatial integral for C equals
\[
 \int \frac{|z|^4 e^{-\sqrt{|z|^2+t^2s}}}{2\sqrt{|z|^2+t^2s}}\,d^3z .
\]
It decreases in t. Hence \(C(2t)\le 2^{-6}C(t)\). If the measure is zero D is immediate. Otherwise C is strictly positive, and (13)–(14) give
\[
 \lim_* (N-D_f)/S_X=1-C(2t)/C(t)\ \ge 63/64,\qquad
 \limsup_* D_f/S_X\le 1/64.                                       \tag{15}
\]
Iterated upper limits are understood. The bound on the *difference* is exact in sign and no assertion of small absolute error relative to \(C(2t)\) is made. For a constant spin-two density at all masses the difference ratio is \(1-2^{-10}\), still insufficient. In particular (15) does not justify neglecting the far gain at the needed precision.


### 5.2 Single-link probes with a uniform error bound

**PROVED for defining SU(2).** Either gain in (14) can be measured as follows. A preliminary restriction is important. In the active row reveal the links in any fixed order, starting if desired with a spanning tree. At each link the history \(\mathcal H\) contains O and the **exact** preceding links of that row. Test the next link with noisy probes. Finish that link by revealing it exactly before passing to the next. The theorem permits omission of the *gain* at the final exact reveal, not omission of the exact data from later histories.

Write \(m_0\) for the inverse mesh and \(b_* = 1+\log m_0\). Identify the next link with a unit quaternion \(U\) in \(\mathbb R^4\). Each probe uses an independent uniform unit vector e in \(\mathbb R^4\) and a sign \(\sigma\) drawn independently given U and e with probabilities
\[
            \Pr(\sigma=\pm1\mid U,e)=(1\pm e\cdot U/2)/2 .
\]
The direction is revealed. If \(\mathcal A\) includes e and all information so far on this link, excluding the new sign, define
\[
  J(\mathcal A,e)=
   \frac{\|\operatorname{Cov}(Q,e\cdot U\mid\mathcal A)\|^2}
        {4-(\mathbb E[e\cdot U\mid\mathcal A])^2}.                  \tag{16}
\]
Covariance here is with a real variable, component by component. These are ordinary conditioned Wilson integrals tilted by the products of the preceding bounded factors \(1+\sigma e\cdot U/2\). The denominator lies in \([3,4]\). Let \(N_B,D_{f,B}\) sum the expectations of (16) for B probes per link on the corresponding row. They are lower bounds on \(N,D_f\). For any fixed \(K\ge1\) one can take
\[
                  B=\lceil K b_*^4\rceil,\qquad
 \begin{cases}
   0\le N-N_B\le (C/K) N + o(1),\\
   0\le D_f-D_{f,B}\le (C/K) D_f + o(1).
 \end{cases}                                                       \tag{17}
\]
Here the additive errors vanish at the **inner mesh limit** for each fixed finite problem. The constant C can depend on the fixed word degrees and running bound. Below I also give a choice independent of those degrees in taking the ordered limits. No sum of raw cutoff variances remains in (17). Starting with a tree gives zero on its links. Indeed, joining two different components of the past graph leaves independent constant vertex gauges on those components, preserving the history and Q, so the next link is Haar independently of Q conditionally on the history. Isolated vertices count as components. All observations are of that row alone in addition to O.

**Proof of the gain formula.** Orthogonality of martingale differences decomposes the gain into contributions
\[
                 V=\mathbb E[\|f(U)\|^2\mid\mathcal H],\qquad
 f(u)=\mathbb E[Q\mid\mathcal H,U=u]-\mathbb E[Q\mid\mathcal H].
\]
The redundant earlier probes contain no extra information once their links are known. For a single sign write \(d=\mathbb E[e\cdot U\mid\mathcal A]\). The two conditional mean increments are \(\pm\operatorname{Cov}(Q,e\cdot U\mid\mathcal A)/(2\pm d)\). Their mean square is (16). The residual is the mean squared error of optimally predicting f from the B probes. The next argument is the step using the **actual running Wilson action** to control this residual after summing over the whole row.

**CITED size input.** Each fixed mark Q for the finite experiment is bounded in sup norm by \(m_0^{P_0}\) on the fine tail for some finite \(P_0\). I use the deduction in LANE/library/plan-2514-R-astra63.md:297–302 and its check: C15 at line 134 in the companion -check.md. More precisely N/PerturbativeMatching/NativeLattice 12–36 gives a family satisfying Makes. In the sibling lean/YM, Extraction/LatticeFamily 20–26, Source/Construction 24–61 and Source/Insertion 73–87 identify the cylinder with inverse terminal coordinates and \(m_0^d\) at grade d. Work/D01 92–94 is taken **as a statement** bounding those coordinates by \(m_0^\epsilon\), using Lattice/Scale 92–108. RG/History 65–76,88–99 and Labels/Reference 58–64 cost only a fixed power of \(1+\log m_0\) since the monitor is at least one. Source/Local 85–108 is a fixed finite polynomial stencil linear in the coordinates. Unitary entries are bounded by one. This also proves the stated polynomial cost for a fixed product and finite linear combination. There is no mesh-uniform bound assumed on a family of increasingly long trains.

**One-link estimate.** For almost every history let D be the conditional density of U against Haar on \(S^3\). There is a positive probability \(\pi\) on the other unrevealed links before weighting the plaquettes through U, and a vector \(a(y)\) with \(|a(y)|\le6\beta\), such that
\[
 D(u)=Z^{-1}\!\int e^{a(y)\cdot u}d\pi(y),\quad
 D(u) f(u)=Z^{-1}\!\int e^{a(y)\cdot u}
              (Q(y)-\mathbb E[Q\mid\mathcal H])\,d\pi(y).          \tag{18}
\]
Indeed each of the two plaquettes in each transverse direction contributes the scalar part of a product with U or \(U^{-1}\). Quaternion multiplication by a unit and conjugation are real orthogonal maps. All other factors are independent of U, including Q since it is separated from the row. Z lies between \(e^{-6\beta}\) and \(e^{6\beta}\). This exact tilt holds without any decorrelation of the other links.

The following bound holds for every fixed \(A_0>0\), uniformly in the history,
\[
              \int |\nabla f|^2 D \le C b_*^4 V+m_0^{-A_0}.         \tag{19}
\]
The metric is the unit round one. To prove it let \(g=\sqrt D f\), take any of the three unit left quaternion generators J, and consider the periodic curve
\(u(\theta)=(\cos\theta+J\sin\theta)u\).
The phase of every exponential in (18) on \(|\operatorname{Im}\theta|\le c/(1+\beta)\) has absolute value at most \(6\beta\sinh(c/(1+\beta))\), smaller than \(\pi/4\) for c small. The real parts of the exponents have magnitude at most \(6\beta\cosh(c/(1+\beta))\). Hence D there has strictly positive real part bounded below by \(c' e^{-C\beta}\). The principal square root gives a holomorphic periodic g there with sup norm at most \(C m_0^{P_0}e^{C\beta}\), a fixed polynomial by running. Shifting the Fourier coefficient integral up or down gives coefficients bounded by \(C m_0^{P_1}e^{-c' |n|/b_*}\). Through frequency \(n_*=\lceil C_1 b_*^2\rceil\) the squared derivative norm on a circle costs at most \(n_*^2\) times the squared g norm by Parseval. The remaining sum of \(n^2\) times the squared coefficient bounds is at most \(m_0^{-A_0-1}\) for sufficiently large fixed \(C_1\), by geometric summation. Average the circle inequality in the basepoint u by Haar invariance and sum over the three orthonormal tangent fields. Since \(|\nabla\log D|\le6\beta\) on the sphere, the product rule gives (19). The additive error is essential for conditional means much smaller than the mark bound.

**Recovery from the linear probes.** The average of \(8\sigma e\) over one probe given U is U, by orthogonal symmetry and \(\mathbb E ee^t=I/4\). Normalize the mean of B such independent vectors to obtain \(\widehat U\) (a null tie can be randomized uniformly). The construction is equivariant under all orthogonal maps, so the error angle \(\theta\) has law independent of u and the direction at that angle is uniform. Moreover
\[
            \Pr(\theta>r\mid U=u)\le C e^{-c B r^2},\quad 0\le r\le\pi .
\]
Indeed the Euclidean mean error before normalizing is at least half the chord length, hence at least \(r/\pi\) on that event. Apply the bounded variable exponential bound in each coordinate and a union bound. For instance a centered variable bounded by a fixed constant has log moment generating function at most a constant times the squared argument, by integrating the tilted variance bound twice. Optimize for the sum.

Use \(f(\widehat U)\) as a competitor. Along the unit-speed geodesic of length \(\theta\) from u in the random direction, Cauchy–Schwarz gives an error at most \(\theta\) times the integral of \(|\nabla f|^2\). With uniform initial u the point at any fixed intermediate distance is again uniform by rotations. In the weighted average the original D is bounded by \(e^{6\beta\theta}\) times D at that point. Thus the integrated squared error at angle \(\theta\) is at most
\(\theta^2 e^{6\beta\theta}\int|\nabla f|^2 D\).
For \(B\ge b_*^4\) the angle bound gives expectation of the prefactor at most \(C/B\), since \(\sqrt B\theta\) has a uniform Gaussian tail and \(\beta/\sqrt B\) is bounded. Combine with (19). Sum first over links at fixed period, \(O(m_0^3)\) of them, taking \(A_0>3\), and average histories. This proves (17). In particular
\[
                     B=\lceil b_*^{\,4+\epsilon}\rceil             \tag{20}
\]
for **any** fixed \(\epsilon>0\) makes both errors vanish before the period limit, regardless of the fixed word degrees. Indeed \(N\le S_X,\ D_f\le S_Y\) and the latter have finite mesh limits by separated reflection. Constants may change at subsequent stages without affecting the zero. This proves a uniform truncation in the number of weak linear probes of the current link, even for the selected vacuum. It is not a fixed-noise theorem on all links simultaneously.


## 6. Attempt to close the dynamical estimate

**PROVED.** Let \(t_n=t_0 2^n\) for an arbitrary positive time \(t_0\), \(x_n=Y(t_n)\). In the nonzero case define
\[
 l_n=\lim_*\frac{N_B-D_{f,B}}{S_X},\qquad
 r_n=-\log[2^{10}(1-l_n)],\qquad R_n=\sum_{k=0}^{n-1}r_k.
\]
Use (20) and the same t on each side of (14) before taking the limits. Equations (13)–(17) give
\[
 63/64\le l_n<1,\quad r_n\ge-4\log2,\qquad
 x_n=x_0 e^{-R_n}.                                                 \tag{21}
\]
For example \(r_n>0\) means the **excess** learned from the near row beats the radiative value. Probing just that row and keeping no far correction would give an upper bound on the loss, the dangerous direction.

The exact unpaid Wilson inequality for D in these experiments is
\[
 \boxed{\displaystyle
 \exists\,0<\kappa<\infty:\quad
 \limsup_{n\to\infty}\min_{0\le j\le n}
              \{R_j+\kappa(n-j)\}=+\infty .}                       \tag{22}
\]
For (2) alone it is just \(\limsup R_n=+\infty\). Here is the comparison in both directions, including the interstitial energies. Replace the upper energy endpoint by \(1/t_0\). On \(2^{-(j+1)}/t_0\le b\le 2^{-j}/t_0\) monotonicity of F costs at most \(2^{10}\) for \(v^2\) against its lower-time-grid value \(v(1/t_j)^2\). For a nongrid good a one can increase a to the nearest grid endpoint at cost \(2^{2d}\) in the squared discount. Conversely grid endpoints are allowed. Thus D is precisely vanishing liminf of the grid maximum with squared weights \(2^{-2d(n-j)}\). One can replace \(v(1/t_j)^2\) throughout by \(x_j\). In one direction use (3). In the other apply the dyadic shell sum of §2 at each \(t_j\), multiply by the squared weights and sum the resulting summable factors \(2^{(10+2d)h}e^{-2^{h-1}}\) over shell indices h. Terms above the fixed ceiling give \(O(2^{-2dn})\) after weighting by polynomial growth and exponential decay in \(2^j\). Now take logs using (21) and \(\kappa=2d\log 2\). For (2), monotonicity of C similarly lets one increase any good time to the next grid point at cost \(2^{10}\). Thus (22) is an **equivalence**, with no saving in logical strength for D. The uniform omission estimate (17), the earlier lower bound on the signed loss (15), and the different gap consumer (11) are the substantive bounds.

**PROVED partial long-distance payment.** On the same character
\[
                  R_n+2n\log 2\longrightarrow+\infty .             \tag{23}
\]
Indeed \(F=o(b^8)\) implies \(C(t)=o(t^{-8})\) by the shell argument with eight powers (dominate on a small fixed interval, then exponential decay beyond). Hence \(2^{-2n}x_n\to0\). This is two powers short even without the minimum in (22). An equivalent useful localization of the deficiency follows from (1). For every \(0<\epsilon<1\), \(s\) with \(\sqrt s\le t^{-2-\epsilon}\) contributes \(O(t^{-2\epsilon})\) to Y by the spatial bound \(Ct^{-6}\) and finiteness of \(\rho\). At \(\sqrt s>B\log(t)/t\) split off \(e^{-tE/2}\). Its contribution is \(o(t^{2-B/2})\) by the preceding estimate at \(t/2\), negligible for \(B\ge4\). Thus the outstanding signal is at **physical** masses in between, with no fixed crossover. A bounded error sequence tending to zero does not affect a vanishing discounted liminf, since a fixed prefix is discounted to zero and the remaining supremum error is small.

**PROVED sufficient route, stronger than requested.** If for every \(\epsilon>0\), whenever \(x_n\ge\epsilon\) at sufficiently late n the limit of the signed probe sum divided by \(S_X\) is at least \(1-2^{-10}+\delta(\epsilon)\) with \(\delta(\epsilon)>0\), then \(x_n\to0\). Indeed above the floor the multiplier is uniformly below one, and from below it is at most 16 by (21). Hence eventually \(x_n\le16\epsilon\). This implies D for every d by the preceding maximum test. Conversely \(x_n\to0\) makes that implication vacuous. D need not give this stronger property on positive spectral data. For example place unit density \(ds\) on \(0<s\le1\) except for holes at log masses \(-\log\sqrt s\in[j^3,j^3+j]\), \(j\ge2\). At the middle of a hole and through a factor \(e^{j/4}\) upward the \(v^2\) bound in (1) is \(O(e^{-2j})\) from the lower masses. Beyond that factor v stays bounded and discount wins. Yet (1) gives a positive lower bound for v on grid points deep between holes, hence also for Y by (3). No failure of the converse on Wilson witnesses is asserted.

### 6.1 Where the proof attempts stop

**PROVED, first failed comparison.** I tried to sum local angular response by using positivity of the covariance matrix and the bounded strength of every individual observation. Conditional Cauchy–Schwarz bounds the numerator in (16) by the conditional variance of Q times that of \(e\cdot U\). This is an upper bound on each gain. The application needs a lower bound on the near gain **relative to** the far gain and to \(S_X\). Even the claim that the first linear probe captures a uniform positive fraction of the current link variance is false for the one-link laws (18). For the Haar marginal, the centered function \(u_1^2-1/4\) has positive variance and zero covariance with every linear probe by the map \(u\mapsto-u\). One can realize a nonconstant even regression with the *exponential* kernel of (18) at any positive strength. Take a hidden direction y uniform on \(S^3\), \(a(y)=b y,\ b>0,\ Q=y_1^2-1/4\). The U marginal is Haar. At \(u=e_1\) the conditional numerator is strictly positive because \(y_1^2\) and \(\cosh(b|y_1|)\) have strictly positive covariance (use two independent copies and strict ordering). The regression is even. This rejects the inference under the stated kernel information. It is not a separated Wilson curl.

**PROVED, second failed comparison.** Positivity of the projections in (14) alone is compatible with any loss between zero and one. For instance take independent centered unit variance variables Z and A and \(Q=\sqrt{1-l}\,Z+\sqrt l\, A\). Condition first on Z, then add A on the near side and an independent dummy on the far side. This gives \(S_X=1,S_Y=S_O=1-l\). It also illustrates why even vanishing far gain would not pay the near estimate. For a separate test of simultaneous rounding, use independent signs with Q their product. All gains vanish except the last in exact reveal order. Noising only the current sign with fixed small independent flip probability loses that small fraction in correlation at the last step, whereas noising all signs multiplies their correlations. In fact the squared norm of the latter conditional mean is \((1-2p)^{2k}\) for k signs and flip probability p. This blocks a simultaneous replacement from a bound such as (17) alone.

**PROVED, third failed comparison.** The structural moment (23) cannot be iterated into (22) with a favorable slope. With \(d\rho=s^{-\theta}ds,\ 0<\theta<1\) at all positive s, the stress covariance has the allowed local finiteness and polynomial growth. Scaling gives \(C(t)=C(1)t^{-10+2\theta}\), so \(r_n=-2\theta\log2\) for all n. Thus the coefficient of the linear loss in (23) cannot be uniformly reduced within this class. A density constant near zero already gives the borderline radiative obstruction. Modifying only masses above a fixed positive value changes Y at large times by an exponentially small term for any polynomially bounded replacement. This does not show that a full short-distance field algebra could be matched arbitrarily.

**ARGUED, first unproved dynamical step.** For the Wilson trajectory I cannot control the excess of (16) summed on the nearer row over the corresponding far sum for a change of the central distance to the near seam from \(t_n/2\) to \(t_n\) well enough to get (22), or even unbounded positive excursions of \(R_n\). The current estimates stop at (15),(17),(23). The probes have exact bounded conditional likelihoods, but their covariances with the mark concern propagation through a macroscopic slab after the physical limits. Bounded local likelihoods do not compare the two propagations. The three-point method separately needs (10). None of these remaining estimates has been imported from an unchecked run.


## 7. A second Wilson estimate without exact earlier link data

**PROVED (different consumer).** One can remove *all* exact earlier link observations if one measures a signed correlation in place of each of the two nonnegative gains. The following construction works simultaneously over entire strips. It uses finite Wilson dynamics again. Its price is that individual terms can have either sign. Its benefit is that all tests in it are covariances with **fundamental link coordinates under explicitly bounded exponential tilts**, and there is a uniform error estimate before the continuum limit. This is an alternative to §§5.2–6, not a simultaneous rounding inference from (17).

Take the two diametric cuts for a **single** reflected word in §5.1, with the marks Q and \(Q^-\) in the two open halves. Define \(Q^-\) by geometric reflection of Q as a function of the configuration, without conjugation. Use the convention \(\sum_i Q_i\overline{Q^-_i}\) for the reflected product. Consider strips I of width \(2w+1\) rows centered on both cuts, where
\[
       w=\lceil(1+\log m_0)^2\rceil,\qquad R=K(1+\beta).
\]
Take all links with starting row in these strips. For \(m_0\) large each mark lies outside the strips. Use any fixed sufficiently large constant K. For **every** link in I sample one observation v independently given the links, with density \(e^{R v\cdot U}/Z(R)\) against Haar on the unit quaternion sphere, where
\[
                   Z(r)=\int_{S^3}e^{r v\cdot u}\,dv
\]
is independent of unit u, and \(dv\) is probability. Conditional on the observations, the exact posterior is another Wilson integral with a linear external field \(R v_e\) on each strip link e. Gauge invariance need not hold at fixed fields. The observation law is equivariant since left and right multiplications act orthogonally.

### 7.1 A uniform separation bound

**PROVED.** At any fixed period and train stage, for every observation record,
\[
 \left|\sum_i\operatorname{Cov}(Q_i,\overline{Q_i^-}\mid v_I)\right|
     \le C\|Q\|_\infty\|Q^-\|_\infty\,\beta\,(\mathrm{side})^3
                         \exp(-c w) .                             \tag{24}
\]
Here covariances are bilinear, side is the lattice side in steps, and one can put \(1+\beta\) in place of \(\beta\). The error is smaller than any inverse mesh-denominator power by the cited token bound. The statement uses the running positive tail. There is no assertion of uniqueness or mixing for an unobserved Wilson half.

1. **One site.** Freeze the exterior of I. Inside I a link conditional has density proportional to \(e^{h\cdot u}\) with \(h=Rv_e+a,\ |a|\le 6\beta\) by the Wilson plaquettes. Write \(b=|h|\). For \(b\ge1\),
\[
              \mathbb E|u-h/b|^2\le C/b .
\]
Indeed the polar angle has density proportional to \(\sin^2\theta\, e^{-b(1-\cos\theta)}\) on \([0,\pi]\) by the sphere volume element. On \([0,1/\sqrt b]\) the normalizing integral is at least \(c b^{-3/2}\). The numerator is bounded by \(C\int_0^\infty\theta^4 e^{-c b\theta^2}d\theta=C'b^{-5/2}\). For a function Lipschitz in chord distance this bounds its variance by \(C\,\mathrm{Lip}^2/b\) by subtracting its value at the pole. Differentiating an expectation along a line in h gives covariance with the real linear coordinate in that direction. Cauchy–Schwarz bounds the change by \(C\,\mathrm{Lip}\,|\Delta h|/(R-6\beta)\) along segments with fixed \(Rv_e\).

2. **Propagation.** For link i and neighbor j let \(n_{ij}\) count the appearances of j among the other three links of plaquettes through i. By quaternion isometry and telescoping products, changing j by chord length d changes \(a_i\) by at most \(\beta n_{ij}d\). Thus take
\[
   c_{ij}=C\beta n_{ij}/(R-6\beta),\qquad
       \sup_i\sum_j c_{ij}\le q<1/2
\]
by increasing K, since the multiplicity sum is at most 18. This includes exterior neighbors. The size depends on no physical scale.

Here is a proof of the resulting boundary estimate without assuming a coupling theorem. Let \(d_i(f)\) be the single-coordinate Lipschitz constant of a real strip function f. Average its heat-bath updates over the n internal sites to get P with a specified exterior. If \(C_I=(c_{ij})_{i,j\in I}\) and
\(M=(1-1/n)\mathrm{Id}+C_I/n\), then \(d(Pf)\le d(f)M\) in row-vector notation. Indeed updating i removes its own dependence and adds at most \(c_{ij}d_i(f)\) to the influence at j, by step 1. This contracts the sum of the Lipschitz constants by at least the factor \(1-(1-q)/n<1\). Oscillation is at most twice that sum, and the actual conditional probability is invariant by Fubini. For an exterior differing on B, the change \(P-P'\) in sup norm on f costs at most \(2\sum_i d_i(f)\sum_{j\in B}c_{ij}/n\). Telescope the iterates, using sup contraction on the outside and the bound \(d(P^k f)\le d(f)M^k\). Summing gives an expectation difference at most
\[
          2 d(f)(\mathrm{Id}-C_I)^{-1}
                 \big(\sum_{j\in B} c_{ij}\big)_{i\in I}.
\]
Expanding the inverse, if every path through plaquette neighbors from the support to B costs at least D steps this is at most \(2\sum_i d_i(f)\,q^D/(1-q)\). The bound also follows separately for real and imaginary parts.

3. **Both exteriors may fluctuate.** Write x and y for the two exterior configurations on opposite sides, and \(Z_I(x,y)\) for the integral over the strips including the plaquettes meeting them. All other factors split between x and y. Differentiate \(\log Z_I\) in any unit-speed tangent direction at one incident exterior link on the x side. The result is the expectation of a sum of at most six differentiated plaquette terms. These have total strip Lipschitz constants \(O(\beta)\) by multilinearity and unit norms. None meets y. To reach the y side from these terms takes at least \(w-2\) steps for large w since plaquette neighbors change starting time by at most one, and both ways around the circle cross a strip. Varying y thus changes the derivative by \(C\beta e^{-cw}\). At most \(C(\mathrm{side})^3\) exterior links on the x side enter. Connect two x configurations one link at a time by great circles of length at most \(\pi\), with the fields fixed. This bounds the mixed difference
\[
  |\log Z_I(x,y)-\log Z_I(x',y)-\log Z_I(x,y')+\log Z_I(x',y')|
       \le \epsilon_I=C\beta(\mathrm{side})^3 e^{-cw}.
\]
At fixed \(x',y'\), absorb the two single-side factors into the exterior probability weights. The normalized joint law now has density between \(e^{-2\epsilon_I}\) and \(e^{2\epsilon_I}\) relative to a product law. Comparing each marginal expectation and the product moment proves (24) on the fine tail where \(\epsilon_I\to0\). This last step is why the conditional argument works even for arbitrary responses within each exterior.

### 7.2 Exact linear responses for all the noisy observations

**PROVED.** There is a deterministic integration formula for the covariance learned from this observation scheme. Process links in a fixed order. Given the earlier noisy record, for the next U write \(\mathbb E_0\) for the current conditional law. For \(x\in\mathbb R^4\) tilt by \(e^{x\cdot U}/H(x)\), \(H(x)=\mathbb E_0 e^{x\cdot U}\), and denote this law by subscript x. For bounded scalar A,B define
\[
 \mathcal P_R(A,B)=
 \int_0^R K_R(r)\int_{S^3} H(rv)
       \sum_{j=1}^4\operatorname{Cov}_{rv}(A,U_j)
                    \operatorname{Cov}_{rv}(B,U_j)\,dv\,dr,\quad
 K_R(r)=2r^3 Z(r)\int_r^R \frac{ds}{s^3 Z(s)^2}.                  \tag{25}
\]
The kernel notation here is local to §7. The total positive weight including H is at most \(R\), uniformly in the history. No derivative of a cutoff-dependent field occurs.

To prove this put \(A_1(x)=\mathbb E_0[A e^{x\cdot U}]\) and similarly \(B_1\). Each of \(H,A_1,B_1\) solves \(\Delta f=f\) since \(|U|=1\). Differentiation is justified by boundedness at each finite stage. With \(f=A_1/H,\ g=B_1/H\), the product rule gives
\[
   (\Delta-1)(Hfg)=2H\nabla f\cdot\nabla g,
   \qquad \partial_j f=\operatorname{Cov}_x(A,U_j).
\]
Take spherical averages, writing M for the average of \(Hfg\). The average of H is Z. The radial Laplacian gives
\((r^3 Z^2 (M/Z)')'=2r^3 Z\int H\nabla f\cdot\nabla g\,dv\).
The flux at zero vanishes by smoothness. Integrating twice gives (25) as \(M(R)/Z(R)-M(0)\), precisely the mean product of the two new posterior means less the product of the old means. To check the weight, replace the integrand \(\nabla f\cdot\nabla g\) by 1. The resulting radial equation has solution \(M=r Z'\) with zero initial data, by differentiating \(\Delta Z(\lambda r)=\lambda^2 Z(\lambda r)\) in \(\lambda\) at 1. Hence the mass is \(R Z'(R)/Z(R)\le R\), as claimed. All integrals are finite at zero by the \(r^3\) factor and smoothness.

**Consumer.** Sum the expectations of (25) for \(A=Q_i,\ B=\overline{Q_i^-}\) over the three marks and all strip links, averaging the earlier observations with their actual law. Denote the real part of this sum by \(P(t)\) at the finite stage. Telescoping the posterior mean products and using (24) gives
\[
 \big| S_X-\|\mathbb E Q\|^2-P(t)\big|
       \le C\|Q\|_\infty\|Q^-\|_\infty\,\beta(\mathrm{side})^3 e^{-cw}.
                                                                        \tag{26}
\]
The reflected means agree by lattice symmetry. In the ordered limits the ordinary mean of Q vanishes already after train separation, since each phase has zero one-curl mean (or zero mean difference by translations). Thus
\[
                          \lim_* P(t)=C(t).                         \tag{27}
\]
In particular the limits of \(t_n^{10}P(t_n)\) can replace \(x_n\) in the exact discounted maximum test of §6, in both directions. For a joint gap proof with (10), just a vanishing liminf of these **single-time** normalized limits suffices. The error is paid on the actual running family, with no conditioning on an exactly observed seam and **no** assumption about Gibbs uniqueness after removing the fields. The observations may all be noisy at the same time. The required field strength in the strips is \(O(1+\beta)\). No constant-strength assertion is made.

**Failed continuation (PROVED at its scope).** Applying the pinning bound of §7.1 to the integrand of (25) as if both strips were already pinned is incorrect. The unrevealed links have no external field. Even in the final posterior, controlling covariance *across* the strip does not bound correlations already stored in its conditional means. Exactly that term occurs in (26). For instance if a common binary variable X is observed perfectly, the conditional covariance of X with itself is zero while the covariance of its two forecasts is its full variance. In (25) the integrands have no general sign, since they are products of two responses. Applying the square inequality just bounds the sum by the geometric mean of the two total learned variances, by (25) with each variable and its conjugate. These variances are bounded by raw second moments, which include same-site products and have no required \(o(t^{-10})\) estimate here. Thus this second calculation also stops at the size of the propagated response, with a uniform conditional error bound surviving.


## 8. Falsifier results

**PROVED at the indicated scopes.** These tests address both the basic criterion and the place where the dynamics entered. No exterior model is a counterexample to the requested assertion on the matched Wilson law.

* **Free Maxwell.** With massless free field strengths the two-point function is a second derivative combination of the massless scalar kernel, hence homogeneous of degree \(-4\). Wick stress is quadratic and its connected covariance has degree \(-8\), by the two cross contractions. Curling twice gives degree \(-10\). Nonzero shear can be seen using two photons with opposite momenta along 3 and electric polarizations along 1, so their magnetic fields are opposite along 2. The cross term in \(T_{11}-T_{22}\) is \(-4ab\) for amplitudes a and b, nonzero on a patch. The total momentum is timelike. A spatial rotation followed by a nonzero boost gives nonzero curl by (1), so homogeneity makes \(F(b)=c b^{10}, c>0\). The trace is zero. Thus (2) and D fail, \(x_n\) is positive constant, \(l_n=1023/1024\) when defined by the ratio, and \(R_n=0\). An exactly homogeneous ordered triple can satisfy (10) by finite distribution order on the unit box. This tests the sign even when the three-point test passes. A scalar improvement \((\partial_\mu\partial_\nu-g_{\mu\nu}\Box)\phi\) only adds a spatial gradient to j. The free theory does not give the defining SU(2) conditional law.
* **Weak four-dimensional U(1).** The finite Wilson tilt and strip proofs survive on the circle for fixed positive \(\beta\) or \(\beta=O(1+\log m_0)\) and separated polynomially bounded marks. Replace four real coordinates by two, use the uniform circle for e, the factor \(2\dim\mathbb R^2\) for the unbiased estimator, and use the one angular derivative in (19). The polar volume element becomes constant, giving the same \(C/b\) variance by the Gaussian integral. In (25) use \(r^{2-1}\) in place of \(r^3\) and the two-dimensional radial equation. Thus the bounded response reduction alone does not exclude abelian radiation. If a spin-two weight has a positive constant lower density near zero it fails D by (1). The free limiting control above has that obstruction. **ARGUED** as a weak-phase expectation only, I have not identified that continuum stress for a finite-coupling compact abelian law. It lacks the specified compact simple matching.
* **Weak five-dimensional SU(2).** The finite formulas work for the same running-size restriction (also fixed coupling), with eight rather than six incident plaquettes, multiplicity at most 24, order \((\mathrm{side})^4\) links in a row and \(A_0>4\) in the summation. Only constants change. Configuration-space dimension here is distinct from the quaternion dimension in (25). A free homogeneous five-dimensional stress of dimension five gives a pair of curls of degree \(-12\), so \(t^{10}C(t)\to0\) could be a false pass there. Its own normalization is \(t^{12}\). The four-dimensional matched continuum, geometry, stress scaling and three-spatial-index projection have not been supplied for that model.
* **Coexistence twins.** Consider explicitly the balanced two-stiffness comparator of LANE/library/next-plan-astra63.md:431–440. Write the face weight as \(e^{-bH}+e^v e^{-\kappa b H}\) with fixed \(\kappa>1\), \(H=1-\operatorname{Re\,tr}U_P/2\), \(b\asymp\log m_0\), and mean posterior label \(1/2\). This is a comparator, not pure Wilson. Expanding the incident labels gives (18) with \(6\kappa b\) by absorbing positive coefficients in the integration law. Reflection factorization and (17) persist.

  Even the uniform strip estimate persists at \(R=K_\kappa(1+b)\) on these balanced cubes. Here are details to check that this does not silently assume a pure phase. Normalize the two coefficients to sum to one. The expectation of \(\exp((b/2)\sum H)\) is bounded by \(Z_{\rm Wilson}(b/2)/Z_{\rm Wilson}(\kappa b)\). Its logarithm is \(O_\kappa(V)\) for V sites by the partition bounds in LANE/library/plan-2514-R-astra63.md:190–200, checked at its -check.md:119–124. Indeed the powers of b cancel except for \(O((1+V/L_4)\log b)\) where \(L_4\) is the side, and changing either constant multiplier in b costs \(O_\kappa(V)\). Thus \(\mathbb E bH=O_\kappa(1)\) by Jensen and face symmetry. The posterior probability of the stiff label is \((1+e^{(\kappa-1)bH-v})^{-1}\). Balance forces \(v\ge0\), and for \(v>0\) the broad probability is at most \(e^{-v/2}+\Pr((\kappa-1)bH>v/2)\) after averaging. Markov gives \(v=O_\kappa(1)\).

  At a pinned link the six soft factors times the observation have the same form as in §7.1. The other factors are between 1 and \((1+e^v)^6\) in product, so the single-site variance bound survives by comparison to the soft pole. To vary a neighbor, differentiate the log face weight. Its mixed second derivative in the two links is \(O_\kappa(b)\). Indeed the first derivative in H costs \(\kappa b\), the second at most \(C_\kappa b^2 e^{-(\kappa-1)bH}\). Either tangent derivative of H is at most \(\sqrt{2H}\) by differentiating half the squared chord from identity, and its mixed derivative is bounded by quaternion multiplication. Thus the score in the conditioned link has Lipschitz norm \(O_\kappa(b)\) by the arc to chord comparison. The covariance differentiation proof now gives the same contraction by taking K large depending on \(\kappa\). So even this stronger strip estimate can coexist with a phase variable.

  For two components with weights \(p,1-p\), the covariance of a real observable at two translates has the additional \(p(1-p)(m_1-m_2)^2\) if the means differ, by expanding the square of the mean. For curls the means vanish in each translation invariant phase, so a mixture simply averages the two nonnegative readings. A radiating component of positive weight defeats a dip of the average. Conversely, an average tending to zero can miss a specified character of zero mass without a uniform estimate. For example continuous bumps of shrinking width on a unit interval have integrals tending to zero and value one at their center. This last example tests the selection inference only. The train limits avoid it. No extra claim about coexistence of a particular Wilson theory is used.
* **Hidden spectator.** In a tensor product, keeping only \(T\otimes1\) leaves all measured responses of the first factor unchanged. Its charges commute with \(1\otimes A\), violating N/VacuumReconstruction 65–87 if A transforms nontrivially. Dropping the spectator words instead loses cyclicity. With the full sum stress of decoupled factors, cross terms vanish by the zero curl means. A Maxwell spectator therefore defeats D even if the other factor has a gap.
* **Thin slab.** The conditional proof only needs space for the two strips and the marks and nondegenerate plaquettes. A fixed positive physical spatial width permits it at fine mesh. It lacks the infinite-space Lorentz orbits, so (1), (4) and (15) cannot be inferred there by this proof. A fixed time circumference loses arbitrarily late separated readings without wrap. A lattice collapsed to a single row in one direction can even repeat a link in a face, invalidating (18). No slab size is used to set the infrared unit.
* **Gapped control.** If \(E\ge m>0\) on the curl spectrum, \(C(2t)\le e^{-mt}C(t)\) by positivity. The near-minus-far ratio in (15) tends to one for a nonzero signal. If C vanishes identically, D holds without any ratio and the hole argument applies. Neither case needs a minimum overlap at the threshold.

**ARGUED on G2.** Every continuum target used in §§2,5–7 concerns this one vacuum two-point measure. Finite cut forecasts and tilted covariances are ways of reading or bounding it. (10) is only a separate possible consumer input. No finite-box partition trace threshold, uniform bound on all physical correlators, scalar-trace criterion or support assertion was substituted. The use of a finite partition ratio for the coexistence control has no role in the Wilson target.


## 9. Positive local version and a last attempt at large separation

**PROVED.** A useful strengthening of (26) avoids the **signed** far comparison and also avoids exact observations. In particular one can use microscopic probes near each mark even for a positive reading. For any fixed token A and center choose the cubical annulus of links I whose starting site has lattice sup distance between w and \(2w\) from the center, with \(w=\lceil(1+\log m_0)^2\rceil\). Use the same \(R=K(1+\beta)\) observation channel on every link there. Define
\[
       g_A(v)=\mathbb E[A\mid v_I=v],\qquad
       b_A(U_I)=\mathbb E[g_A(v)\mid U_I] .                       \tag{28}
\]
The first mean uses the entire finite Wilson law with **only** these observation fields. The second uses independent observation channels at the given links. Then \(\|b_A\|_\infty\le\|A\|_\infty\). For every bounded function B of links outside the doubled shell (starting distance greater than \(3w\) suffices),
\[
 |\mathbb E[(A-b_A)B]|\le
        C \|A\|_\infty\|B\|_\infty (1+\beta)(1+w)^3 e^{-cw}.        \tag{29}
\]
In particular the replacement for each fixed token involves \(O((1+\log m_0)^8)\) observed links at physically vanishing distance. No number of observations growing like the spatial area of an entire time slice is needed.

**Proof.** Condition on the observations in the shell. In §7.1 the only geometric inputs to step 3 were the number of boundary links and the distance through the conditioned region. Here the inner incident boundary has \(O((1+w)^3)\) links by differencing fourth powers at bounded spacing. Every plaquette step changes sup distance by at most one. The inner and outer exteriors are separated, and no wrapping reaches the inner region except through the shell on a sufficiently large lattice. Repeat the mixed log estimate, with the inner configuration varied along arcs. The stencil of A lies in the inner region for large \(m_0\). This gives the conditional covariance bound (29) before averaging. Since \(\mathbb E[b_A B]=\mathbb E[g_A(v) B]\) by independence of observation randomness given the links, averaging gives exactly (29). A reflected shell uses mirrored links, including the reflected starting convention for temporal links. Reflection preserves all estimates by change of variables. Gauge invariance of \(b_A\) for an invariant A follows from equivariance of the channel and the Wilson law. No gauge fixing is required.

**PROVED explicit linear expansion.** The function \(b_A\) itself can be read using only the one-link covariances of A. Fix a reveal order on I. For link e let \(v_{<e}\) be the earlier record, averaged below under the product channel at the **given** earlier links \(U_{<e}\). Use the posterior with those earlier observations and then tilt at e by \(x=r v\) as in §7.2. With \(\mu_x=\mathbb E_x U_e\), the formula is
\[
 b_A(U_I)=\mathbb E A+
 \sum_{e\in I}\mathbb E_{v_{<e}\mid U_{<e}}
   \int_0^R K_R(r)\int_{S^3} e^{rv\cdot U_e}
    \operatorname{Cov}_{rv}(A,U_e)\cdot(U_e-\mu_{rv})\,dv\,dr .     \tag{30}
\]
To verify it multiply by an arbitrary bounded function B of the links and integrate under the Wilson law. By Bayes, the left side becomes the mean product of posterior means of A and B. In a summand, integrating first with the earlier channel converts the prior law to the history law and its posterior. Integrating the exponential and \(U_e-\mu_{rv}\) against B gives \(H(rv)\operatorname{Cov}_{rv}(B,U_e)\). Equation (25) then telescopes to the same product minus \(\mathbb E A\mathbb E B\). Boundedness at fixed cutoff gives all interchanges and proves equality almost surely. As a check on the norm price, replacing H by the fixed-link exponential in the spherical mass computation leaves Z unchanged. Thus an absolute upper bound on \(|b_A-\mathbb E A|\) is \(2R\) times the sum over e of the suprema of the norms of the one-link covariances over histories and tilts. This bound alone loses all information about distance.

**PROVED positive consumer.** In any fixed separated word the shells are disjoint for fine mesh. Telescope (29), using the fixed polynomial bound on all other tokens or their replacements. The error is smaller than every inverse power of \(m_0\) at the first limit. Replace each term of the positive word Q, **including each of its train tokens**, in this way to get \(\widetilde Q\), and use the mirror replacements for the negative word. At the diametric X,
\[
 \sum_i\mathbb E[\widetilde Q_i\overline{\widetilde Q^-_i}]
 =\|\mathbb E[\widetilde Q\mid X]\|_2^2
              \ \longrightarrow_*\ C(t).                           \tag{31}
\]
In fact \(\|\mathbb E[Q-\widetilde Q\mid X]\|_2^2\) is smaller than every inverse power at the mesh step. Test the difference against the conjugate of its conditional expectation on X. That test is polynomially bounded and outside every shell, so the same telescoping applies. One can measure the left side of (31) by using independent actual observations on the disjoint shells and the functions \(g_A\) there instead of \(b_A\), by conditional expectation over observation randomness. X is only used to prove positivity, and no exact earlier link data are used in this experiment.

**Comparison (PROVED).** The same bounds hold for shells with \(w/\log m_0\to\infty,\ w=o(m_0)\), at fixed physical separations. For any fixed finite word and fixed desired polynomial error one can instead choose a sufficiently large constant times \(\log m_0\) since the error exponent in (29) is linear in w. Equations (28)–(31) control *separated* readings. They do not assert small raw mean square for \(A-b_A\). In (31), testing the discounted maximum of \(t_j^{10}\) times the limiting left side is equivalent to D by §6. A single-time liminf there is precisely (2), compared both ways in §§2 and 4. These are consequences on the same extraction, including when the selected character has zero individual measure.

**Last attempted contraction (PROVED failure at its scope).** Iterating the shell estimate on disjoint concentric annuli might appear to give one factor smaller than one at each step. It gives an additive error at each step instead. For example fix t with \(C(t)>0\) and use two nonintersecting choices of shells for each token, such as radii w and \(4w\). Let \(f_1,f_2\) be the resulting two cut predictions in (31). They have \(\|f_1-f_2\|_2=o(1)\) already at fixed period and train. Their normalized real overlap tends to **one** in the ordered limits, since both squared norms tend to \(C(t)>0\). The same result follows by replacing only one side at a time in the reflected product. This is an exact obstruction to a uniform strict contraction in the reflected norm based solely on disjoint noisy supports. It does not refute a contraction over **physical** distances growing with t. The small factor in (29) bounds the residual after learning from the shell. The long-distance correlation of what was learned remains the missing quantity.


## 10. Verification and scope of the return

**CHECKED by the author.** The controlling cases for review are the near-null tail in (8)–(9), the \(l>n\) part of (12), the far cut in (14), and positivity **after** replacing every separated token in (31). I rechecked the contour identity by eliminating the real part of the square root. With \(T=\tau^2,\ U=u^2,\ E=\eta^2,\ Q=q_*^2\), the equation is \(Q(T+U-E+EQ)=T\), which gives \((1-Q)(T+U+EQ)=U\). An earlier working sign before EQ in the second form was wrong and was corrected before the kernel check. I also checked the mass of the response kernel using the dilation derivative in §7.2. No external reviewer has checked this return.

**CITED source and scope.** The local copy of the Clay problem is in `ym4d-D-2528/clay/yangmills.pdf`, with the page 6 text at `clay/section4.txt:6–24` relative to the scratch folder. Its page numbering and text were checked against the publisher's PDF. The external search for a direct Wilson weak-coupling spin-two estimate provided no proof used here. No results are assumed from row 2526, the outside branch, October or the December manuscripts. The supplied November construction is a premise. No base replay, numerical guide, team-record edit, git operation, post or account creation was performed. This report is the single working checkpoint for the staged lane revision in §1. No separate campaign or repository workflow was launched. The generic physics-loop skill's repository-specific governance references were absent in this staged folder. The owner's local output and verification rules governed this run.

**CHECKED by Lean 4.36.0 on the local Mini, finite parts only.** In `ym4d-D-2528/` the commands used the prescribed toolchain and flags. Memory checks were 79 percent free before each job. The jobs for this return ran sequentially. A separate process-list check was unavailable in the sandbox, so other sessions' activity was not verified. The system denied the nice priority adjustment during file handling. Python was used only for text editing and bookkeeping including PDF extraction, with the two thread variables set. There was no numerical work. The kernel did not verify any analytic limit, spectral or field identity, group disintegration, probabilistic inference, infinite-volume conclusion or physical hypothesis. Integer identities check the polynomial algebra over the integers, with the displayed expansions valid over the reals by the same ring identities.

* `Dip.lean` checks the shell and scaling arithmetic, counterexample exponents, contour algebra, box margins, boost and interpolation budgets, iteration indices, projection and quaternion algebra, probe constants, doubling and Maxwell signs. Run `run1.log` exited zero.
* `Strip.lean` checks incidence and angular powers, update and radial identities, the comparator and shell counts and norm expansion. `strip1.log` had an unused hypothesis warning. I removed that hypothesis, reran cleanly (`strip2.log`), added shell checks and reran cleanly (`strip3.log`). All exited zero. The corresponding `*.memory` files are beside the logs. A report inventory initially flagged the English word “axiom” in a comment at Dip.lean line 3. With comments excluded the inventory found no axiom declaration, proof placeholder or native decision. It matched every theorem to its axiom print and both final logs verbatim. The following are the full final axiom outputs, in file order.


```text
'Dip2528.restTests' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dip2528.powers' does not depend on any axioms
'Dip2528.omittedEnergy' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dip2528.sparseDip' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dip2528.contourIdentity' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dip2528.contourBudget' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dip2528.contourSlack' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dip2528.shellClearance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dip2528.boxBudgets' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dip2528.boostCoordinates' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dip2528.boostDegrees' does not depend on any axioms
'Dip2528.interpolationNodes' does not depend on any axioms
'Dip2528.iterationIndices' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dip2528.powerMargin' depends on axioms: [propext, Quot.sound]
'Dip2528.windowCross' depends on axioms: [propext, Quot.sound]
'Dip2528.quat' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dip2528.wilsonCounts' does not depend on any axioms
'Dip2528.binaryCleared' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dip2528.probeMean' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dip2528.doubling' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dip2528.maxwellCross' depends on axioms: [propext, Classical.choice, Quot.sound]
```

```text
'Strip2528.incidence' does not depend on any axioms
'Strip2528.chordSquare' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip2528.anglePowers' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip2528.siteAveraging' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip2528.tiltedProduct' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip2528.radialFlux' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip2528.radialMass' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip2528.circleMean' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip2528.betweenMeans' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip2528.balanceTail' depends on axioms: [propext, Quot.sound]
'Strip2528.projectionError' depends on axioms: [propext, Quot.sound]
'Strip2528.correlationSign' depends on axioms: [propext, Quot.sound]
'Strip2528.shellSize' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip2528.scales' does not depend on any axioms
'Strip2528.normExpansion' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**Next decision (ARGUED).** For an attempt independent of I, seek (22) on one fixed selected character. For the joint route it suffices to make the normalized (31) arbitrarily small at arbitrarily large t and establish (10) on the same character. The noisy shells localize *what must be measured*. They give no reason yet for the measured value to fall below the radiative size.

RESULT: PROVED in writing under the specified witness assumptions, subject to review, the clearance bound (4), the joint gap implication with a single Euclidean dip and logarithmic exponent above 5+M, the positive-data separation of that dip from D, and the SU(2) Wilson probe and noisy-shell estimates (17),(24),(26),(29)–(31). CHECKED 36 finite Lean theorems. FAILED to prove or refute D on a pure Wilson vacuum or prove a mass gap. FIRST UNPROVED is the long-distance size of the selected response at physical times tending to infinity, exactly (22) for D. Even the isolated dips of (2) are open. The three-point premise (10) is separate and open.
