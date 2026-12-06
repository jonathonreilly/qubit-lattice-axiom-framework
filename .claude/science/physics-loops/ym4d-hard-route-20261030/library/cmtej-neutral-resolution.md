# One spatial refinement of the neutral Wilson slice

FINISH row 2287, committee Phase J. Source revision `4f6c469b04757eaff3667516622c48425a5472e8`. The physical side is 4. The target is the October family at its actual coupling, on arbitrarily fine good meshes for each of cofinally many eligible periods.

## Observations and budget fixed before estimation

**Definitions.** At level \(j\) use \(M_j=23\,2^j\), \(b_j=4/M_j\), up to the last \(J\) with \(M_J\le D\). Work on even \(D\ge46\) for the first refinement. Run the three-dimensional spatial Wilson flow from the original slice to lattice time \((b_j/a)^2/8\), where \(a=4/D\). Use the labeled sites with coordinates \(\lfloor kD/M_j\rfloor\) and the ordered products along all positive coordinate segments, wrapping the last one on the torus. The reverse link is its inverse. Keep the labeled, oriented network modulo coarse vertex gauges and the three center flips. This includes center-even winding words and their relative orientations. Translations, rotations and reflections retain their labels.

Use the maximum bi-invariant link distance on this network, minimized over vertex gauges and the three sheet flips, with the distance from \(1\) to \(-1\) on \(\mathrm{SU}(2)\) equal to \(\pi\). Set the bin diameter to \(\delta=2^{-20}\). For a concrete ordered \(\delta/2\)-net let \(s=\lceil2\pi/\delta\rceil\), normalize all nonzero integer vectors in \([-s,s]^4\), take all Cartesian products of these choices as link assignments, and map the assignments to the quotient. Order by the first lexicographic integer assignment representing each point. Rounding \(su\) coordinatewise for a unit quaternion \(u\) gives chord error at most \(2/s\) after normalization and angular error at most \(\pi/s\). Use nearest-center cells, with ties going to the earlier center. Thus \(n_0\le(2s+1)^{12\cdot23^3}\). The estimates below also work for any fixed ordered net of the same radius. Let \(B_j\) be its cell and \(\mathcal F_j=\sigma(B_0,\ldots,B_j)\). At \(J+1\) append the exact microscopic gauge-and-center orbit. The changed flow time at each refinement makes retention of all earlier cell labels essential. The floor convention is part of the observation on every mesh.

For each increment, including the terminal one, allocate
\[
 s_j=\frac{2^{-j-1}}{32\cdot7689},\qquad
 w_j=\mathbb E_p\|\mathbb E(v\mid\mathcal F_{j+1})-\mathbb E(v\mid\mathcal F_j)\|^2 .
\]
The requested first test is \(w_0\le s_0\). The separate table uses \(B_0\) at both time faces. Primary sources are `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-neutralslice-opus.md:123–217,375–447` and `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-checkblocktest-opus.md:130–152`.

## Which pair of pins measures the loss?

**PROVED.** Use the homogeneous plaquette weight \(e^{\beta\operatorname{ReTr}(U_p)/2}\), up to its constant, and product probability Haar \(dx\) on a slice. Let \(T\) be the positive gauge-invariant transfer, \(P_0\) the average of the eight spatial center actions, \(K_n\) the kernel of \(P_0T^n\), and \(h=D/2\). Write \(g(x)=\sqrt{K_D(x,x)}\), \(Z=Z_0=\int g^2dx\), \(p(dx)=g^2(x)\,dx/Z\), \(v_x=K_h(x,\cdot)/g(x)\), and \(\rho(x,y)=\langle v_x,v_y\rangle=K_D(x,y)/(g(x)g(y))\). Sewing gives this identity, \(\|v_x\|=1\), and the opposite-face density \(K_h(x,z)^2/Z\) with equal marginals \(p\). For the atoms \(C\) of any finite observation let \(q_C=p(C)>0\) and \(p_C=p(\cdot\mid C)\). Zero-mass cells make zero contribution. The two sampling laws are
\[
 Q_{\mathcal F}=\sum_C q_C\,p_C\otimes p_C,\qquad
 Q_{\rm hit}=\sum_C\frac{q_C^2}{\sum_A q_A^2}\,p_C\otimes p_C .
\]
For \(m_C=\int v\,dp_C\), expansion of the square gives
\[
 W(\mathcal F)=\sum_C q_C(1-\|m_C\|^2)
 =\tfrac12 E_{Q_{\mathcal F}}\|v_X-v_Y\|^2
 = E_{Q_{\mathcal F}}(1-\rho).
 \tag{1}
\]
Under collision sampling the required importance factor on \(C\) is \((\sum_A q_A^2)/q_C\). One can avoid that factor by drawing the parent first. A set of parents of total mass \(r\) costs at most \(r\) in (1), regardless of the number of children.

**CHECKED by hand (finite illustration).** With counting measure the three row norms squared are \(18,6,6\). Normalization gives marginal \((3,1,1)/5\). Uniform reference probability gives the same probabilities and affinities. The two distinct rows in the second bin have affinity \(5/6\). Their probability of being different given that bin is \(1/2\). The squared-variation price \(1-\|m_C\|^2\) is therefore \(0\) or \(1/12\). The marginal weights \((3/5,2/5)\) give \(W=1/30\). The collision weights \((9/13,4/13)\) give \(1/39\). The respective means of \(-\log\rho\) are \(\log(6/5)/5\) and \(2\log(6/5)/13\). The latter is less than \(1/30\), since \(\log(1+u)<u\) for \(u>0\). Thus the literal independent-draw conditioning in (CS) can even violate the displayed upper bound. The matrix is symmetric positive definite by strict positivity of the quadratic form \(x^\top A x=(\sum_i x_i)^2+3x_1^2+x_2^2+x_3^2\). As a second calculation, the displayed matrix takes \((0,1,-1)\) to itself. Its full-period trace fraction is exactly \(1/30\), as (3) below also predicts for refinement to singletons. The sampling proof above uses no toy input.

**PROVED (mixed derivative with the corrected law).** In a finite neutral bridge put \(L=-2\log\rho\). A separate gauge and sheet flip at either pin preserves \(K_D\). Take any piecewise smooth common path \(\gamma\) from \(x\) to an aligned \(y\). Integrate \(\partial_s\partial_t\log K_D(\gamma(s),\gamma(t))\) over the unit square. Its four corner terms sum to \(L(x,y)\). Each initial or final boundary link meets one temporal plaquette at its end. The spatial half-actions depend on one pin alone. Differentiation under the finite compact integral gives
\[
 L(x,y)=\beta^2\int_0^1\!\int_0^1
 \operatorname{Cov}^{\,0}_{\gamma(s),\gamma(t)}
 \left(\sum_e J_e[\dot\gamma_e(s)],\,\sum_f J'_f[\dot\gamma_f(t)]\right)\,ds\,dt .
\]
The \(J\)'s differentiate the normalized fundamental trace, with the signs of the two boundary orientations. The seam is sampled from its posterior inside this covariance. The endpoint plaquette sets are disjoint for \(D\ge2\). This derivation keeps all cross terms. Since \(1-e^{-L/2}\le L/2\), the price in (CS) and (8.1) is \(\frac12\sum_Cq_C E_{p_C\otimes p_C}L\). The bounded deficit in (1) permits a rare-mass charge before passing to logs. Using that charge directly for the log requires a separate log estimate. The original four-corner formula and its conditioning appear in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-neutralslice-opus.md:416–447`.

**PROVED (what belongs to the first increment).** With \(Q_j=Q_{\mathcal F_j}\),
\[
 w_j=E_{Q_{j+1}}\rho-E_{Q_j}\rho
 =\frac12\sum_Cq_C\sum_{a,d\subset C}r_a r_d\|m_a-m_d\|^2,\qquad r_a=q_a/q_C .
 \tag{2}
\]
For finite levels \(a,d\) are child atoms. At the terminal observation the inner sum is the integral over two conditional exact orbits in \(C\). The function \(v\) is fixed on each orbit, so \(E_{Q_{J+1}}\rho=1\). This follows by conditioning each child mean on its parent, or by subtracting (1) at adjacent levels. A pair of upper bounds on the two log prices cannot be subtracted to bound (2). Orthogonality of the conditional-expectation increments gives \(W(\mathcal F_0)=\sum_{j=0}^Jw_j\), including the exact-orbit increment. The budget shares sum to at most the given microscopic allowance.

**PROVED (exact cost of replacing child means by independent child draws).** Write \(W_a=1-\|m_a\|^2\) for the variation within a child. The part removed by Jensen in the different-child estimate below is exactly
\[
 E_{Q_0}\!\left[1_{\{B_1(X)\ne B_1(Y)\}}(1-\rho)\right]-w_0
 =\sum_C q_C\sum_{a\subset C} r_a(1-r_a)W_a .
 \tag{2a}
\]
For independent draws in children \(a,d\), \(E\rho=\langle m_a,m_d\rangle\). Subtracting \(\|m_a-m_d\|^2/2\) from \(1-E\rho\) leaves \((W_a+W_d)/2\). Sum over distinct children with the two conditional weights to get (2a). Thus variation persisting inside a child can enter an unsigned first-refinement estimate even when that variation carries little information about the child label.

**PROVED (normalized slice test).** Let \(\Pi_j\) be the orthogonal projection in \(L^2(dx)\) onto \((g/\sqrt Z)L^2(p,\mathcal F_j)\). At finite levels an orthonormal basis is \(u_C=g\,1_C/\sqrt{Zq_C}\). At the terminal level the range is the entire neutral gauge-invariant subspace, since \(g\) is invariant and strictly positive. Then
\[
 w_j=Z^{-1}\operatorname{Tr}[(\Pi_{j+1}-\Pi_j)P_0T^D].
 \tag{3}
\]
Indeed \(m_C=P_0T^h(g1_C)/(Zq_C)\), so \(q_C\|m_C\|^2=\langle u_C,P_0T^D u_C\rangle/Z\). The terminal trace is \(Z\) because \(P_0T^D\) is supported on the terminal range. Nesting makes the difference of the two projections a projection. For two positive-mass siblings \(a,d\), the function
\[
 f=\frac{g(1_a/q_a-1_d/q_d)}{\sqrt{Z(1/q_a+1/q_d)}}
\]
has Haar norm one and lies in that difference. Positivity therefore gives \(w_j\ge\langle f,P_0T^D f\rangle/Z\). All Hilbert norms of slice tests in (3) use Haar. All cell masses use \(p\).

## An interacting estimate on the cube

**PROVED (finite Wilson bound).** Write \(M=3D^3\). Use unit quaternions and define the aligned sum of chord lengths
\[
 S(x,y)=\min_{g,c}\sum_{e=1}^M|x_e-(gcy)_e|,\quad
 t=\tanh(\beta M),\quad d(x,y)=t^{h-1}\tanh(\beta S(x,y)/2),\quad
 A(d)=\frac{2d^2}{1+d^2}.
\]
The minimum is over microscopic vertex gauges and center flips. Compactness gives a minimum and continuity of its value. For the actual Wilson half-slab,
\[
 0\le w_0\le W(\mathcal F_0)\le U_0:=E_{Q_0} A(d(X,Y))<1 .
 \tag{4}
\]
The same pointwise estimate gives the refinement-specific bound \(w_0\le E_{Q_0}[1_{\{B_1(X)\ne B_1(Y)\}} A(d(X,Y))]\) by Jensen in (2) on different children. Both estimates count each parent with mass \(q_C\).

*One Wilson layer.* After extracting its two spatial half-weights, \(K_1(x,z)\) averages \(\exp(\beta\sum_e x_e\cdot u_e)\) over vertex Haar variables and a center label, where \(u_e\) is a unit quaternion determined by those variables and \(z\). The plaquette constant cancels. Replacing \(x\) by an aligned \(y\) changes the exponent pointwise by at most \(\beta S(x,y)\). The spatial-weight ratio is independent of \(z\). Thus
\(\Omega_1(x,y):=\operatorname{osc}_z\log(K_1(x,z)/K_1(y,z))\le 2\beta S(x,y)\). In particular \(\Delta_1=\sup_{x,y}\Omega_1(x,y)\le4\beta M\). The spatial Wilson factors enter every sewing integral. The temporal links and the center label are averaged in the exact layer. The estimate takes an absolute value at each temporal plaquette. Equations (5)–(6) price this replacement and the resulting volume-dependent propagation coefficient. For the Wilson transfer in these conventions see `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-nexitc-astra62.md:111–146`.

*Propagation.* Define \(\Omega_n\) likewise with \(K_n\). A four-pin ratio after sewing \(K_nK_1\) has the form \(E[ab]/(E[a]E[b])\). The probability is proportional to \(K_n(y,u)K_1(u,z')\,du\). Here \(a=K_n(x,u)/K_n(y,u)\), \(b=K_1(u,z)/K_1(u,z')\). Rescale these positive functions to lie in \([1,R]\), \([1,H]\), with \(R=e^{\Omega_n(x,y)}\), \(H=e^{\Delta_1}\). Then
\[
 \frac{E[ab]}{E[a]E[b]}\le
 \left(\frac{1+\sqrt{RH}}{\sqrt R+\sqrt H}\right)^2 .
\]
To verify it, independently round each variable conditionally to its two endpoints, preserving its conditional mean and the expectation of the product. For endpoint probabilities \(u,v\), the largest joint probability of two upper endpoints is \(\min(u,v)\). At fixed smaller probability the ratio is largest when the two are equal. For \(u\le v\) the excess over 1 is at most
\((R-1)(H-1)u(1-v)/[(1+(R-1)u)(1+(H-1)v)]\).
For common endpoint odds \(q\) the ratio becomes \((1+q)(1+RHq)/[(1+Rq)(1+Hq)]\). Its maximum occurs at \(q=1/\sqrt{RH}\) by \(q^{-1}+RHq\ge2\sqrt{RH}\). Endpoint and constant cases follow by continuity. Taking the increasing transform \(r\mapsto(\sqrt r-1)/(\sqrt r+1)\) proves
\(\tanh(\Omega_{n+1}/4)\le\tanh(\Omega_n/4)\tanh(\Delta_1/4)\).
Iteration bounds \(\tanh(\Omega_h/4)\) by \(d(x,y)\).

*From oscillation to affinity.* Under the density \(v_y(z)^2\,dz\), rescale \(K_h(x,z)/K_h(y,z)\) to a variable \(r\in[1,R]\), now \(R=e^{\Omega_h}\). Then \(\rho=Er/\sqrt{Er^2}\). Since \(r^2\le(1+R)r-R\) and \(((1+R)Er-2R)^2\ge0\), this is at least \(2\sqrt R/(1+R)=\operatorname{sech}(\Omega_h/2)\). The identity \(1-\operatorname{sech}(u/2)=A(\tanh(u/4))\) proves (4).

### What the absolute plaquette estimate costs after gauge alignment

**PROVED (Wilson small-ball bound).** Let \(n_0\) be the number of possible \(B_0\) labels, independent of \(D\), and \(m=(D/2)^3\). Put
\[
 C_*=\frac{3\pi^3\sqrt e}{8},\qquad
 \eta=\frac{1}{32C_*(1+6\beta)^{3/2}},\qquad S_*=\frac{3D^3\eta}{8}.
\]
Under the marginal-bin pair law, even after optimizing all vertex gauges and seams,
\[
 Q_0\{S(X,Y)\ge S_*\}\ \ge\ [1-24n_0\,2^{-m}]_+ .
 \tag{5}
\]
This statement uses only finite Wilson heat baths on the actual torus. In particular it applies to the specified flowed observation at its exact lattice time.

*One link.* The local tilt also appears for thin Wilson words in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-nexito-astra62.md:110–127`. Sample the seam and full neutral Wilson torus whose slice marginal is \(p\) (equivalently open \(K_D(x,x)\) and identify the end pins with the center insertion). Condition on the complement of one spatial link. Each of its six four-dimensional plaquettes contributes a unit quaternion staple with coefficient \(\beta\), including the seam signs. Its conditional Haar density is proportional to \(e^{s\cdot u}\), \(\kappa=|s|\le6\beta\). In a cap of angular radius \(r=(1+\kappa)^{-1/2}\) about the maximizing quaternion, the exponential is at least \(e^{\kappa-1/2}\). The cap has Haar mass \((2/\pi)\int_0^r\sin^2 t\,dt\ge 8r^3/(3\pi^3)\) by the chord lower bound for sine. This bounds the conditional density by \(C_*(1+6\beta)^{3/2}\). For a spatial plaquette containing that link, its half-trace is a fixed unit linear coordinate of \(u\). Its Haar density is \(2\sqrt{1-z^2}/\pi\le1\), by the same spherical-coordinate formula. The conditional probability of lying within \(\eta\) of any prescribed trace is at most \(2\eta C_*(1+6\beta)^{3/2}=1/16\).

*All transverse placements.* For each of the three spatial plaquette orientations \(i<j\) and each of the eight base-site parity classes, select all \(ij\) plaquettes based in the class and designate their outgoing \(i\)-links. There are \(m\) such links. No four-dimensional plaquette contains two of them, since parallel edges in one plaquette have a unit displacement in a transverse direction. Condition on the seam and every other link in the four-dimensional torus. The \(m\) heat baths now factor, and each selected target trace uses just its own designated link. Fix any comparison slice \(x\). By a union bound over subsets, the probability that at least half this class agrees with its corresponding trace in \(x\) within \(\eta\) is at most \(2^m(1/16)^{m/2}=2^{-m}\). A union bound over the 24 classes costs \(24\,2^{-m}\) and allows arbitrary dependence between classes. Outside this event the sum of absolute half-trace differences over all \(3D^3\) spatial plaquettes is at least \(3D^3\eta/2\). Each plaquette difference is at most the sum of its four link chord differences by telescoping unitary products. This holds in every gauge and center alignment, since contractible traces are invariant. Each spatial link occurs four times. Division by four proves \(S\ge S_*\) outside the event.

*Conditioning.* The exceptional probability under \(Y\sim p\) is uniform in the fixed comparison slice \(x\). For \(X\sim p_C\) the probability under \(Y\sim p_C\) is at most \(24\,2^{-m}/q_C\). Multiply by \(q_C\) and sum over the nonempty cells to get (5). This is where using collision weights would change the argument. The factor \(n_0\) is fixed before the mesh limit and can be very large.

**PROVED (quantified loss on the requested family).** Equations (4)–(5) give the finite-mesh lower bound on the *right-hand side* of (4)
\[
 [1-24n_0\,2^{-m}]_+\,
 A\!\left(\tanh(3\beta D^3)^{h-1}\tanh(\beta S_*/2)\right)
 \ \le\ U_0\ \le 1 .
 \tag{6}
\]
In particular the deficit from one satisfies
\[
 1-U_0\le 24 n_0\,2^{-D^3/8}
       +4(h-1)e^{-6\beta D^3}
       +4 e^{-3\beta D^3\eta/8}.
 \tag{6a}
\]
Indeed \(1-A(d)\le2(1-d)\), \(1-\tanh z\le2e^{-2z}\), and \(1-t^{h-1}\le(h-1)(1-t)\). Apply these inequalities on the good event in (5) and charge its complement by its probability.

On the October meshes \(D=4/a_N\) the cited running band bounds \(\beta_{N,P}\) above and below by positive multiples of \(\log D\) eventually, uniformly in the period. Thus \(\beta S_*\) grows at least as a constant times \(D^3/\sqrt{\log D}\). All three terms of (6a) tend to zero uniformly in \(P\). Consequently \(U_0\to1\) along the arbitrarily fine good meshes at each eligible period, in particular for cofinally many \(P\ge4\). The limiting ratios of this estimate to the whole microscopic allowance and to the first share are respectively \(32\cdot7689\) and \(64\cdot7689\). This pays the October quantifier **for the loss of this estimate**. The size of \(W\), of its signed log upper bound, and of \(w_0/s_0\) on these meshes remains undetermined. The coupling remains the actual period-dependent October value. The calibration and quantifiers are specified in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteg-periodcal-astra62.md:9–17,185`, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-thermalport-astra62.md:5–9`.

There is also a precise price if the distinct-child indicator in (4) is kept. Put \(H=\sum_Cq_C(1-\sum_{a\subset C}r_a^2)\). The indicated upper estimate lies between \(H-(1-U_0)\) and \(H\), since \(0\le1-A\le1\). It approaches the actual probability of distinct children up to \(o(1)\). For this particular first-increment upper bound to pass, \(H\le s_0+(1-U_0)\) is necessary. The value of \(H\) on the calibrated family remains open.

### What can be shown about the actual increment?

**PROVED (strict positivity at finite cutoff).** For \(\beta>0\) and every even \(D\ge46\), the stated refinement has \(w_0>0\). To see that a parent splits with positive probability, compare the all-identity slice with one having a single central link \(-1\) on the fine direction-1 segment at transverse coordinates \((\lfloor D/46\rfloor,0)\), starting at first coordinate zero. That segment lies off every parent direction-1 line. Every spatial plaquette of either configuration is central, so its trace has vanishing first derivative and spatial Wilson flow fixes both configurations exactly. Their raw parent networks coincide at the identity. In the fine network an elementary plaquette containing the changed segment has holonomy \(-1\) in one configuration and \(1\) in the other. Their quotient network distance is at least \(\pi/4\), by the four-link triangle inequality in every alignment.

The two individual configurations have zero measure. Choose open neighborhoods so that any two fine outputs from opposite neighborhoods are more than \(\delta\) apart. The map to the *raw* parent links is a submersion at both configurations. The flow of a smooth vector field on the finite compact product of groups is a diffeomorphism at every finite time, by solving its ODE backwards. The subsequent path-product map is a submersion since every parent segment has a private link varied by left and right translations. In submersion coordinates the positive density \(p\) on each neighborhood therefore pushes forward to a density bounded below on some common open neighborhood of the raw identity network (integrate over a small transverse coordinate box). Some parent cell has positive raw Haar measure there because the partition is finite. It receives positive mass from both neighborhoods, in disjoint sets of child cells. This argument also covers ties at net boundaries.

For the two resulting siblings use \(f\) in (3). The kinetic kernel before gauge projection is proportional to \(\exp(\beta\sum_e x_e\cdot y_e)\). Expanding in monomials of the real quaternion coordinates expresses its quadratic form as a sum of all squared polynomial moments with strictly positive coefficients. The series converges absolutely and uniformly on the compact slice. Vanishing implies orthogonality to all polynomials, dense by Stone–Weierstrass, hence the tested function vanishes. Multiplication by the positive spatial half-weight preserves nonzero invariant functions. Gauge and center projections act as the identity on those functions and commute with the kinetic kernel. Therefore \(P_0T\) is injective on the neutral invariant subspace. In particular \(\langle f,P_0T^D f\rangle=\|P_0T^h f\|^2>0\). This proves strict positivity. The sizes of the two neighborhoods can depend on the mesh.

**PROVED from cited inputs (interacting control).** On the same cube let \(0<\beta<1/18\) and
\[
 B_D=9D^3(e^{4\beta}-1)(18\beta)^{h-1}.
\]
Then \(\Omega_h(x,y)\le B_D\) for all pins. Indeed the exact sum of single-link oscillations bounds \(\Omega_h\) by telescoping. The Dobrushin computation bounds the truncated sum by \(B_D\) for all sufficiently large truncation orders. Its error tends to zero at each fixed lattice. The affinity step of (4) now gives
\[
 w_0\le W(\mathcal F_0)\le 1-\operatorname{sech}(B_D/2)\le B_D^2/8,
 \tag{7}
\]
since \(1-e^{-s}\le s\) and \(\log\cosh z=\int_0^z\tanh u\,du\le z^2/2\). This pays even the first share for the **whole** fine loss at each fixed coupling in this interval for all sufficiently large even \(D\). For \(\beta\le1/36\), even \(D\ge64\), the cited \(1/64\) estimate on \(M=24D^3\) bounds \(B_D\) on the cube by \(1/(8\cdot64)\), by its linear dependence on \(M\). This gives \(W\le 1/[8(8\cdot64)^2]\). The October cutoff eventually leaves this regime. At any fixed strictly positive coupling in the interval, (5)–(6) still give \(U_0\to1\), whereas (7) gives \(W\to0\). This control exhibits an actual order-one overestimate in interacting Wilson theory. The inputs are proved in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-nexitc-astra62.md:184–199,275–293,358–420`, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-checkblocktest-opus.md:37–41`.

**PROVED (flow, rounding and flat holonomies).** Equations (1)–(7) use the exact lattice ODE and the exact floor paths for all \(3M_j^3\) links at each level. Their interpolation error is zero for the observation defined here. For a flat slice all plaquettes are the identity, the flow fixes the slice, and an axial winding on the rounded network traverses the entire microscopic period. The three commuting winding holonomies up to conjugacy and sheet flips are therefore present. More generally, for two coarse outputs in one cell there is a common alignment within \(\delta\) on every link, hence an error at most \(\ell\delta\) in the group distance of a based word of length \(\ell\) after conjugation and the sheet signs. For an even-winding trace the sheet signs cancel. Exactly flat slices are Haar-null (already one plaquette being the identity is null). All near-flat slices occur with their full \(p\)-mass in (1), (2), and the table. No gap for their fluctuations is used. The gauge and orientation conventions appear in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-neutralslice-opus.md:375–410`, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-nexito-astra62.md:99–108`. For the finite-lattice flow ODE see [Lüscher, §1, Eq. (1.4), lines 41–50](https://arxiv.org/html/1006.4518).

**PROVED (using an interpolant would incur a charge).** For labels \(\widetilde B_j\) in the same cell dictionary set \(e_j=p(B_j\ne\widetilde B_j)\). Reusing the optimal conditional mean of one partition on the other costs at most \(4e_j\) in expected squared error. Both estimates have norm at most one, and both losses lie in \([0,4]\) and agree when the labels agree. Null labels can be assigned zero. Interchanging the estimates bounds the absolute difference of the two optimal risks. Applied also to the paired labels, this gives \(|w_0-\widetilde w_0|\le4(2e_0+e_1)\). For an approximate network, \(e_j\) is at most the mass within distance \(\epsilon\) of a change of nearest-cell label plus the sum over **all** \(3M_j^3\) links of the probability of a link error exceeding \(\epsilon\) in a common alignment. This follows by the union bound. No bound on these probabilities for a continuum or Fourier substitute is assumed.

## Comparison with resolved Gaussian modes

**PROVED in the product Gaussian models.** Use the same even \(D\), physical side 4 and real independent coordinates. For the massive scalar choose \(4m_{\rm phys}=1\) and include the constant Fourier mode. For transverse Maxwell keep both polarizations for every nonzero momentum, retaining the cosine and sine coordinates of each conjugate pair with their actual multiplicity. Harmonic holonomies are accounted for below. In the following comparison the observed low coordinates are explicitly Fourier coefficients. For lattice momentum \(2\pi n/D\) set
\[
 u_n=2D\,\operatorname{arsinh}\left(\sqrt{(m_{\rm phys}a/2)^2+\sum_i\sin^2(\pi n_i/D)}\right),
\]
with \(m_{\rm phys}=0\) for Maxwell. The endpoint marginal has coordinate variance \(\sigma_n^2\). The normalized affinity factor is \(\exp[-\gamma_n(x_n-y_n)^2/2]\), with \(\gamma_n\sigma_n^2=1/[4\sinh^2(u_n/2)]\), by the one-dimensional Mehler kernel. Integration against two independent marginals gives \(a_n=(1+2\gamma_n\sigma_n^2)^{-1/2}=\sqrt{1-\operatorname{sech}u_n}\). The reference measure for each oscillator is Lebesgue measure. The kernel and the marginal both factor. For exact retained coordinates \(S_j=\{|n|_\infty\le\lfloor(M_j-1)/2\rfloor\}\) intersected with the independent mode list, set \(R_j=\prod_{n\notin S_j}a_n\) including all polarizations. Then \(W_j=1-R_j\) and \(w_0=R_1(1-\prod_{n\in S_1\setminus S_0}a_n)\). This counts every real coordinate revealed in the first refinement once. The Mehler formulas and real-mode convention appear in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-neutralslice-opus.md:269–309`.

**PROVED (uniform ultraviolet and bin charges).** If \(k=|n|_\infty>0\), \(\sin(\pi k/D)\ge2k/D\). Monotonicity and concavity of \(\operatorname{arsinh}\) give \(u_n\ge4k\,\operatorname{arsinh}1\), hence \(e^{-u_n}\le16^{-k}\) since \(e^{\operatorname{arsinh}1}=1+\sqrt2>2\). There are at most \(24k^2+2\) momentum labels on a shell, with at most two polarizations. Counting even the cutoff boundary this way is an upper bound. Using \(1-\prod a_n\le\sum(1-a_n)\), \(1-a_n\le\operatorname{sech}u_n\le2e^{-u_n}\), and \(24k^2+2\le2^k\) for \(k\ge12\), we obtain
\[
 1-R_0\le4\sum_{k\ge12}(24k^2+2)16^{-k}\le(32/7)8^{-12}.
 \tag{8}
\]
The shell inequality follows by induction since \(24(k+1)^2+2\le2(24k^2+2)\) for \(k\ge3\). Its base and step were kernel-checked in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-neutralslice-opus.md:500–525`.

To make the retained table finite, use bins of width \(\epsilon=2^{-20}\) for each standardized retained coordinate on \([-16,16]\) and two overflow bins, preserving previous readings. The scalar has \(1/2\le u_0=2D\operatorname{arsinh}(1/(2D))\le1\) by bounding the integrand \(1/\sqrt{1+s^2}\). All nonconstant energies have \(u_n\ge1/2\) too. A bounded interval bin contributes at most \(\gamma_n\operatorname{Var}(x_n\mid{\rm bin})\le\epsilon^2/[16\sinh^2(u_n/2)]\le\epsilon^2\), since \(1-e^{-z}\le z\). The overflow contribution is bounded by its marginal probability \(2e^{-128}\) (the exponential moment bound for a standard normal). Product cells preserve conditional independence, or one may sum the coordinate losses. The total coarse-bin \(W\) for the oscillators is at most
\[
 G=(32/7)8^{-12}+2\cdot23^3 (2^{-40}+2e^{-128}) .
 \tag{9}
\]
In particular the full fine tail, and hence its first increment, fits the first share in these comparison models. Indeed the ultraviolet term is less than half the first share, and even \((4\cdot23^3+3)2^{-40}\) is less than the other half. This second term includes three rotor-bin charges used below. The cleared integer margins are in the replay file. A rounded network measures coupled linear combinations even in a free model.

**PROVED (large retained correlations).** In Maxwell the twelve first-shell real coordinates with \(n=\pm e_i\) have \(u_n\le2\pi\), by \(\sin x,\operatorname{arsinh}x\le x\) for \(x\ge0\). They give \(V\ge1-(1-\operatorname{sech}(2\pi))^6\). The massive constant mode alone gives \(V\ge1-\sqrt{1-\operatorname{sech}(1)}\). In either case even the weaker one-coordinate bound \(V\ge e^{-2\pi}/2>1/7689\) suffices (use \(2\pi<7\) and \(e<3\)). With (9), the finite-table inequality (4.2) then forces \(V_\pi>1/(4\cdot7689)\) for these low-coordinate observations. A small ultraviolet loss coexists with a failure in the measured table, also for the positive physical mass chosen here.

**PROVED (exact Gaussian comparison for interpolated linear observations).** If the exact linear observation of the mode vector is a matrix \(A\) of sampled flowed edge sums, let \(\Sigma=\operatorname{diag}(\sigma_n^2)\), \(\Gamma=\operatorname{diag}(\gamma_n)\). For unbinned readings put \(C=\Sigma-\Sigma A^\top(A\Sigma A^\top)^\dagger A\Sigma\), with \(\dagger\) the inverse on the range and zero on its orthogonal complement. Whitening the Gaussian shows that conditioning removes precisely the orthogonal projection onto the row space of \(A\Sigma^{1/2}\). Thus the within-reading difference has law \(N(0,2C)\) and
\[
 W(A)=1-\det(I+2\Gamma^{1/2}C\Gamma^{1/2})^{-1/2}.
\]
This retains aliased modes and all sampled placements. For nested readings stack the previous matrices. Finite cell labels require their additional within-cell variation. No Fourier tail from (8) is inserted into (4) or into the conditional Wilson forces.

**PROVED (compact flat-sector comparison).** If Maxwell's harmonic sector is fixed, (9) bounds its entire slice loss. To keep fluctuating harmonic holonomies explicitly, take three independent circle rotors in product with those oscillators. On one rotor use the even angle \(\phi=2\theta\bmod 2\pi\) after the center flip. The full-period heat operator has eigenvalues \(e^{-\alpha n^2}\) on \(e^{in\phi}\), with \(\alpha>0\) a parameter of this comparison. The diagonal is constant, so \(p\) is uniform Haar. Use equal angular bins of width \(\Delta=2\pi/\lceil2\pi/\delta\rceil\) at level zero. If \(\operatorname{sinc}z=\sin(z)/z\), extended by continuity at zero, the exact single-rotor loss is
\[
 1-W_{\rm rot}=\frac{\sum_{n\in\mathbb Z}e^{-\alpha n^2}\operatorname{sinc}^2(n\Delta/2)}
                         {\sum_{n\in\mathbb Z}e^{-\alpha n^2}} .
 \tag{10}
\]
Indeed the normalized affinity is the heat kernel at the angle difference divided by its value at zero. The conditional mean of \(e^{in\phi}\) has modulus \(|\operatorname{sinc}(n\Delta/2)|\). The product-model loss is \(1-(1-W_{\rm osc})(1-W_{\rm rot})^3\). For \(\alpha=1\), the bound \(1-\cos z\le z^2/2\) and the variance of a uniform interval give \(W_{\rm rot}\le(\Delta^2/12)\sum n^2e^{-n^2}/\sum e^{-n^2}\le\Delta^2\). For the last inequality, \(\sum_{n\ge1}n^2 2^{-n}=6\) follows by twice differentiating the geometric series, and \(e^{-n^2}\le2^{-n}\). Thus \(G+3\delta^2\) still fits the first share, with every harmonic coordinate observed and priced. Conversely, for fixed \(\Delta\) and \(\alpha\downarrow0\), Parseval on a normalized arc indicator gives \(\sum_n\operatorname{sinc}^2(n\Delta/2)=2\pi/\Delta\), while the denominator of (10) diverges. Then \(W_{\rm rot}\to1\). Even reading a holonomy in a fixed finite bin can leave order-one loss in a sharply concentrated rotor. The interacting SU(2) comparison in (4)–(6) does not assume a product law or an inertia for its three windings.

## Retained table and spatial volumes

**CITED and PROVED consequence.** On the cube integrate the exact nonnegative density \(K_h(x,y)^2/Z\) over each pair of level-zero cells to form \(\pi(C,A)\). Its marginals are \(q_C,q_A\). The measured test is
\[
 V_\pi=1-\sum_A\left(\sum_C\sqrt{q_C\,\pi(C,A)}\right)^2
 \ \le\ \frac1{4\cdot7689}.
\]
Equivalently it is the mean, over independent input labels with weights \(q_Cq_{C'}\), of the squared Hellinger distance with the \(1/2\) convention between the two conditional output histograms. Input pairs touching a set of rare rows of total mass \(r\) cost at most \(2r\). The contribution of omitted output columns of mass \(r'\) is at most \(r'\), since each column contributes at most its marginal in the nonnegative variance formula. These bounds apply when omitting terms without renormalizing. For \(V=E_p\|v-E_pv\|^2\), the finite-table theorem gives \(\sqrt V\le\sqrt{V_\pi}+2\sqrt{2W}\). The two stated allowances give \(V\le1/7689\). Testing the Rayleigh quotient of \(P_0T^D\) on \(g/\sqrt Z\) gives \(1-V\le\lambda_0^D/Z\). Hence \(Z/\lambda_0^D-1\le1/7688\). The first-refinement test alone leaves the other increments, including the terminal one, and the measured test outstanding. The finite-table theorem and Rayleigh estimate are proved in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-neutralslice-opus.md:68–94,155–217`.

**CITED (consumer).** Time sewing operates on one spatial torus. For the pressure entrance one still needs the neutral bounds on \(\Sigma_i=(2D)^iD^{3-i}\), \(i=0,1,2,3\), and on each shape the independently priced charged fraction \(\sum_{e\ne0}Z_e/Z_0\le1/6000\), or sufficient estimates on the full transfer. At fixed physical resolution there are twice as many network sites along each doubled axis and \(3\cdot2^iD^3\) microscopic links. Each shape needs its own table and fine-tail bound, or a spatial comparison that implies them. Use the same \(D\) and actual \(\beta_{N,P}\) on all four auxiliary boxes on each jointly good mesh. The product identity \(1+\Theta_{\rm all}=(1+\Theta_0)(1+\sum_{e\ne0}Z_e/Z_0)\) gives the full excited ratio \(<3/10000\) and the four-shape bound \(\Phi_2(D)<9/1000\) conditional on those inputs. A single moving sequence \((N,P)\) does not establish the October mesh-first condition. The respective inputs are described in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-nexitc-astra62.md:334–356`, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-checkblocktest-opus.md:130–152`, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-thermalport-astra62.md:5–9`.

## No-Go Discipline Gate

**CHECKED by the author (scope of (6)).** N1–N2. The tested replacement is exactly the sum of absolute one-step plaquette changes followed by the explicit one-layer oscillation coefficient in (4), for independently drawn pins inside each marginally weighted finite parent. Gauge optimization, exact flow binning, and propagation through \(h-1\) further layers are included. Equation (6) computes the limit of that single upper estimate. The actual first increment, later increments, measured table and volume comparison are outstanding obligations.

**CHECKED by the author.** N3–N5. The input on the selected sequence is the period-uniform running band. The small-ball proof uses finiteness of the fixed parent alphabet before \(D\to\infty\), the exact field and seam law, and the conditional independence only of the designated links. The proof covers all microscopic placements. Its scalar Gaussian analog at `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-neutralslice-opus.md:335–365` concerned a different supremum and supplies no Wilson lower bound here. The finite checks exercise row overlaps, parity classes, rounded sites, and rational margins. Neither a per-mode Wilson spectrum nor the signed mixed derivative has been computed.

**ARGUED (alternative) and CHECKED (scope).** N6–N8. A direct signed evaluation of (2), the Haar-normalized trace compression (3), or a coupling of sibling conditional laws sharing their unresolved fine links can avoid (5). Jensen in (2) permits any such coupling, whereas (5) concerns independent conditional draws. A successful coupling would have to bound the actual expected affinity deficit after weighting the sibling pairs by \(q_Cr_ar_d\). The strong-coupling estimate (7) already beats (4) by using the decay of conditional influences. The earlier Gaussian and time-join diagnoses at `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-neutralslice-opus.md:327–365` and `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-checkblocktest-opus.md:108–152` address other tests. None of these alternatives changes the numerical limit of \(U_0\). The signed Wilson increment on the prescribed meshes remains open.

## Verification

**CHECKED by the author.** The record is the pinned checkout, `.claude/science/physics-loops/ym4d-hard-route-20261030/FINISH.md:2370`. The main source note was also byte-compared with the team's source copy. `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtej-neutral-resolution/check_resolution.py` exercises the two pair laws by enumeration, the independent contrast \((0,1,-1)\) in the toy transfer, periodic incidence counts, floor-path placement, rational comparison margins, and the two-point oscillation extremizer. The successful run used inherited niceness 15, one thread for both BLAS settings, and 16,056,320 bytes peak resident memory. Its full output is in `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtej-neutral-resolution/checks.log`. The shell rejected data and address-space limits, and the initial timing wrapper could not change priority or read the system clock rate. The successful run checked its own priority and peak memory. These finite diagnostics supply no proof step for (4)–(7).

**CHECKED by the author (verification gap).** `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtej-neutral-resolution/R2287Resolution.lean` contains the finite arithmetic, with plain `decide` and a `#print axioms` directly after each theorem. SSH to the designated Mini was denied before the required 40-percent free-memory check could run. No Lean job started, so row 2287 has no kernel axiom output. The intended replay is Lean 4.36.0, `lean -j1 -M 4000 R2287Resolution.lean`, in the assigned row directory after that memory check. The statements marked PROVED have written analytical proofs by the author. No independent review of this row took place.

RESULT: PROVED the marginal-bin sampling law, strict positivity of the actual first Wilson increment at every even \(D\ge46,\ \beta>0\), and the quantitative bound (6). The gauge-aligned absolute-plaquette estimate for the whole fine loss tends to one on the actual October meshes, a factor \(32\cdot7689\) above its allowance in the limit. The true fine loss tends to zero at fixed \(0<\beta<1/18\). The calibrated first-increment budget was not established. The first unproved step is \(Z_0^{-1}\operatorname{Tr}[(\Pi_1-\Pi_0)P_0T^D]\le1/(64\cdot7689)\), or a direct whole-tail bound, on arbitrarily fine jointly good meshes at each of cofinally many eligible periods. The retained table, the other shapes and their charged traces are still required.
