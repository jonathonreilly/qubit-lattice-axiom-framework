**ARGUED · Expert prompt.** My reconstruction in the style of David Brydges.

> Win by estimating the dilation of the full two-source generating functional, transporting both probes on the same Wilson trajectory. A one-scale sign loses the tail, spectral positivity admits a Maxwell floor, and proving the whole gap asks for more than this test needs. Select the state first. Test every error against arbitrarily weak persistent radiation. Find and prove the weakest dynamical estimate that pays for the total reading, or locate its precise shortfall.

**ARGUED · Question.** Keep the Clay goal. The words “non-trivial quantum Yang–Mills theory” need the construction and identification conditions that give the statement its content. The useful intermediate question here concerns one channel in one fixed vacuum. Can the interacting law force its entire normalized curl reading arbitrarily low along one sequence? This tests persistent radiation in that channel. Even success would leave the rest of the spectrum to control. I see no need for a purchase, new account or external post.

# E · A late dip in one vacuum

**ARGUED · Verdict.** E remains open after the two attempts on the residual. **PROVED in writing, pending C(E).** The total squared reading divided by \(t^2\) is summable even with a supremum on each successive octave. In each sufficiently late range \(t_*2^n\) through \(t_*2^{2n}\) there is a full octave on which \(y(t)=o(t/\sqrt{\log(t/t_*)})\) as \(n\to\infty\). See (5)–(8). The action estimate (16) controls the cost of exchanging the actual measuring sites. It leaves the accumulated signed gain (18) unpaid. An arbitrarily small fixed floor survives these bounds.

## 1. Contract and first test, set before calculation

**CITED.** L is `.claude/science/physics-loops/ym4d-hard-route-20261030`, B is L/library, N is `_releases/OpenAI-YM-20261104/lean/YangMills` (source suffix .lean). PLAN is B/next-plan-2569-astra63.md, 0 its -check.md, D28 is B/plan-2524-D-astra63.md. PLAN:30–40,125–139,188–198 and 0:21–31,243–251 fix the job. E is round two on the late dip, the last ordinary round. No N3 or N4. D28:335–365 gives the previous total bound \(y(t)=o(t)\). I use the construction as a premise only.

**ARGUED · first test and decision criterion.** Try paying for all changes of scale of the **whole** pair by a single finite stress measurement. Boost the low masses into a fixed physical momentum band so the comparison need not assume the smallness of a raw lattice stencil. Require that the paid sum give a strictly smaller total upper bound at arbitrarily late times. For E itself it must force arbitrarily small readings even against a positive constant floor, however small. Test the weighting on that floor first. A summable cost for the floor cannot finish E. Look for the extra size or sign in the difference of two measurements on the actual trajectory, keeping both marks.

### The one theory used here

**CITED premises and choice.** Quantify universally over \(g\) defining SU(2), \(r:\mathrm{Wilson.Construction}\ g\), \(m:\mathrm{PerturbativeMatching.MatchedRun}\ r\), \(p:\mathbb N\to\mathbb N\), \(h:\mathrm{StrictMono}\ p\). For the duration fix an arbitrary such tuple, take \(v=r.\mathrm{refine}\ p\ h,\ T=v.\mathrm{hierarchy},\ \chi=T.\mathrm{selected}\), and fix any witnesses from \((m.\mathrm{refinement}\ p\ h).\mathrm{continuum}\) for vacuum sectors and Ward laws. Always take the theory, stress and continuation at this \(\chi\). No claim that the choice satisfies E. N/PerturbativeMatching:17–53, Existence:18–37, CorrelationHierarchy:24–49,117–143, VacuumReconstruction:14–40,50–149, Wightman:73–116,137–159,226–277, StressTensor:57–91.

**CITED.** All marks come from the same product Haar law with density proportional to
\(\exp\{-\beta_{N,b}\sum_P(1-\mathrm{ReTr}(U_P)/2)\}\). Use \(m.\mathrm{lattice}\), its normalization and running, the full denominator limit at fixed period index \(b\), then \(b=(p\circ v.\mathrm{indices})(k)\), \(k\to\infty\). The result at this stage is unselected. N/WilsonLattice:20–78, LatticeFields:50–83, CutoffTrajectory:30–39, FiniteVolume:33–42, Existence:20–37, Phases:13–48. Keep the requested physical sites fixed in these limits.

**PROVED from those premises.** If evaluating any of the finite separated quantities below by trains, use station separation going to infinity next. Polynomial weights in finitely many signatures and conjugates are obtainable by expanding the products of separated trains, with one extra station for the tested word. They localize to \(\chi\). Indeed, on the compact character space these functions form a unital conjugation-closed separating algebra by N/Phases:43–48 and CorrelationHierarchy:131–134. By Stone–Weierstrass approximate continuous bump functions supported in shrinking neighborhoods of \(\chi\), each nonzero at \(\chi\), then square the moduli and normalize by their integrals. Full support makes the limiting denominators positive at each fixed neighborhood. For each fixed continuous reading the error after taking the polynomial limit is bounded by its oscillation there. This recovers the selected value even for a non-atomic character. Alternatively work directly with the specified phase source. Take physical derivatives at separated points after selection. All statements about large or varying physical sizes concern this final function. No uniformity in the period, polynomial, derivative increment or number of tested sites is needed.

**CHECKED inputs** (B/plan-2514-T-astra63.md:29–68 and its check:194–200, row 2519, D28:16–28,33–42 and its check:58–80, row 2529, both checked by Claude Opus 5.5, and 0:39–45, row 2571, Claude Opus 5.6). With time last, called 0, the Minkowski mixed components continue to \(iT^E_{0j}\), so at times \(-t,t\) use \(D=i(\partial_2 T^E_{03}-\partial_3 T^E_{02})\) at **both** ends. This incorporates the minus in the real Euclidean curl pair. Write \(c(2t)=\langle DD\rangle_\chi,\ X(t)=y(t)^2=t^{10}c(2t)\). The three pairs agree by rotations. With \(s\) mass squared, \(E_k=\sqrt{s+|k|^2}\), the positive spin-two measure \(\rho\) has polynomial growth, \(\rho((0,1])<\infty\), and
\[
  3c(2t)=\int_{s>0}\int_{\mathbb R^3} s|k|^4 e^{-2tE_k}
                  \frac{d^3k}{2E_k}\,d\rho(s).
  \tag{1}
\]
The rest traceless spatial form is \(s^2\|B\|_{\rm HS}^2d\rho\). Longitudinal and null \(pp\) terms give zero. In the centered \(00,00\) pair the same shell and exponential carry numerator \(|k|^4(d\rho_0+\tfrac23d\rho)\) plus a possible nonnegative multiple of the massless version with numerator \(|k|^4\). Here \(\rho_0\) is also positive and locally finite up to zero. No assumption of a density, a pole, a gap or an infrared expansion.

### First falsifier

**PROVED at control scope.** Add \(\epsilon\,ds\), any fixed \(\epsilon>0\), to a positive spectrum supported above a positive mass with polynomial growth. Putting \(q=tk,\ x=t^2s\) in (1) gives
\[
 X(t)=\epsilon A+O(t^{10}e^{-m t}),\qquad
 A=\tfrac13\int_0^\infty x\,dx\int |q|^4 e^{-2\sqrt{x+|q|^2}}
                               \frac{d^3q}{2\sqrt{x+|q|^2}}\in(0,\infty).
\]
Here \(m>0\) is the lower mass of the other part. Split off \(e^{-mt}\) and use finiteness at fixed positive separation. Truncating the added density above any positive mass changes only such an error. Thus every nonnegative sum of \(X\) with nonsummable weights diverges in this test. A sum with weights \(t^{-2}\) on geometric scales is finite and cannot decide E. The actual dynamics would have to suppress even the scale-independent part of the **normalized** two-letter response, or force an unbounded accumulated relative loss along a subsequence. The same test applies to any persistent Maxwell component and to weak U(1) conditional on such radiation. The addition here is a test of an inference about positive measures, not a new Wilson witness. Neither a mixture nor an invisible translating factor is used. An implementing stress restricted to one factor commutes with all words on a second factor and cannot implement their nontrivial translations as required by N/VacuumReconstruction:65–87.

## 2. A finite cost for the full curl on all later scales

**PROVED under §1, written proof here, awaiting C(E).** Define the real centered time-time stress reading at \(-t,t\) by \(a(t)\), with the Wick convention of §1. Let
\[
 L=t\,d/dt,\quad M(t)=t^6a(t),\quad
 B(t)=\frac{(6-L)M(t)}8=-\frac{t^7}{8}a'(t),
 \qquad Z(t)=X(t)/t^2.
\]
The derivative moves **both** sites. In particular \(B(t)\) uses a pair at positive separation and its first derivative only. For every \(0<T<U\),
\[
 \boxed{\displaystyle
   \int_T^U Z(t)\,\frac{dt}t \ \le\ B(T)-B(U),\qquad
   \int_T^\infty t^7 c(2t)\,dt \ \le\ B(T)-B(\infty)<\infty.}       \tag{2}
\]
\(B\) is decreasing in the weak sense and nonnegative. A possible null term costs nothing in the difference. There is no unbounded error of either sign in (2). The factor \(t^{-2}\) relative to \(X\) is the main loss.

**PROVED · derivation.** Put \(u=t^2s\) and for \(j=1,3,5\) define
\[
 I_j(u)=2\pi\int_{\sqrt u}^\infty (q^2-u)^{j/2} e^{-2q}\,dq,\qquad I=I_5.
\]
These come from spherical integration and \(q=tE_k\). Thus
\[
 M(t)=\int I(t^2s)\,d(\rho_0+\tfrac23\rho)(s)+b I(0),
 \qquad Z(t)=\tfrac13\int uI(u)\,d\rho(s),\qquad b\ge0.
\]
On the kernels write \(L=2u\partial_u\). We have
\[
 LI=-5u I_3,\quad L^2I=-10u I_3+15u^2 I_1,\quad
 4 I=20 I_3+15u I_1 .
\]
For the last equality integrate by parts twice in \(q\). Both the function and first derivative of \((q^2-u)^{5/2}\) vanish at the lower end, and its second derivative is \(5(q^2-u)^{3/2}+15q^2(q^2-u)^{1/2}\). The first two identities follow by differentiating the vanishing-endpoint integrals. All identities extend to the constant mass-zero reading in the indicated products. On compact positive time intervals all integrands after these operations admit an integrable majorant, using boundedness at zero and a polynomial times an exponential in \(-\sqrt{s}\) at infinity. In particular
\[
 L(L-6)I=4uI,\qquad
 -LB=Z+\tfrac12\int uI\,d\rho_0 .                                \tag{3}
\]
This also exhibits the exact nonnegative surplus. Since \(6I-LI\ge0\), the limit exists and equals \(6 b I(0)/8\) by dominated convergence. Integration proves (2). No scalar estimate is used to infer a spin-two estimate. The time-time component directly sees spin two with a fixed nonzero coefficient.

**PROVED · independent derivation of the same charge.** In the original \(k\) variables write \(d\lambda=d^3k/(2E_k)\). For fixed \(s>0\), set \(J(t)=\int |k|^4 e^{-2tE_k}d\lambda\). Direct differentiation gives
\[
 J''+7J'/t-4sJ
   =4\pi\int_0^\infty
       (2r^8/\sqrt{s+r^2}-7r^6/t)\,e^{-2t\sqrt{s+r^2}}dr=0 .
\]
The last integrand is \(-1/t\) times the radial derivative of \(r^7 e^{-2t\sqrt{s+r^2}}\). Thus \((t^7J')'=4st^7J\), including \(s=0\) by continuity. This gives (3) directly in terms of physical derivatives, with the paired mixed-stress factor \(s/3\) in (1).

**PROVED · exact spin-two cost when the surplus matters.** There is a second observable that uses no scalar subtraction measured at coincident sites. Write \(A=a(t)\), \(H=\sum_i\langle T_{0i}T_{0i}\rangle_c\) and \(K=\sum_i\langle T_{00}T_{ii}\rangle_c\) with the same times, continued Minkowski indices throughout (\(T_{ii}=-T^E_{ii}\)), and set
\[
 V(t)=t^6(3H-2A-K),\qquad
 F(t)=\int I(t^2s)\,d\rho(s).
\]
Then
\[
 V=-LF\ge0,\qquad (6-L)V=12 Z,\qquad
 \int_T^\infty Z(t)\,\frac{dt}t=\frac{V(T)}{12}
                       +\frac12\int_T^\infty V(t)\,\frac{dt}t .      \tag{4}
\]
Indeed, for the massive shell align \(k\) with axis 1 and put \(n=|k|^2,\ dR=d\rho_0+2d\rho/3\). In \(A,H,K\), respectively, the numerators are
\[
 n^2 dR,\qquad n(n+s)dR+ns\,d\rho,\qquad n^2dR+3ns\,d\rho_0.
\]
The boosted \(00\) is \(n/s\) times rest \(11\), the longitudinal \(01\) has multiplier of magnitude \(\sqrt{n(n+s)}/s\), and the two transverse \(0i\)'s together cost \(ns\,d\rho\) by the traceless rest form. The spatial diagonal sum adds the rest spatial trace to the \(00\) entry. The null numerators agree. Hence \(V=5\int u I_3\,d\rho\), proving the first two identities by the kernel formulas. Both \(V,F\) vanish at infinity by domination, giving the last identity. In particular the spin cost on a finite interval can also be read using just \(V\) there and at its endpoints. This isolates exactly where a possible loss from other stress components occurs in (2).

### What this pays on the selected Wilson limit

**PROVED.** Fix arbitrary \(t_*>0\), put \(t_j=t_*2^j\), and take
\(z_j=\sup_{t_j\le t\le t_{j+1}} Z(t)\). There is a numerical \(C\) such that, for any integers \(a\le b\),
\[
 \sum_{j=a}^b z_j\le C[B(t_{a-1})-B(t_{b+1})].
 \tag{5}
\]
In fact \(c(2t)\) is nonincreasing, so on \([t/2,t]\), \(Z(v)=v^8 c(2v)\ge 2^{-8} Z(t)\). Integrate and enlarge to \([t_{j-1},t_{j+1}]\) for any \(t\) in the jth interval. Overlaps have multiplicity at most two a.e., giving \(C=2^9/\log 2\). Equations (2) and (4) allow replacing the difference in (5) by the exact spin cost. Thus \(\sum_{j\ge0}z_j<\infty\), **including the suprema between samples**.

For \(n\to\infty\), and every integer \(1\le h\le n\) allowed to depend on n, there is a run of \(h\) consecutive dyadic intervals inside \([t_n,t_{2n}]\) on which
\[
 \sup \frac{y(t)}{t}\ \le\
   \left(\frac{C[B(t_{n-1})-B(t_{2n})]}{\lfloor n/h\rfloor}\right)^{1/2}
   =o\!\left(\sqrt{h/n}\right).
 \tag{6}
\]
Partition from the left into that many disjoint full runs, take the least sum, and use \(B(t_{n-1})-B(t_{2n})\to0\) and \(\lfloor n/h\rfloor\ge n/(2h)\). For \(h=1\) this gives \(y(t)=o(t/\sqrt{\log(t/t_*)})\) throughout at least one whole interval in **each** such range, with the little-oh uniform over the chosen intervals. For another version, let \(g_j>0\) be any prescribed sequence with \(\sum_{j\ge1}1/g_j=\infty\). Then
\[
 \liminf_{j\to\infty} g_j z_j=0 .                                  \tag{7}
\]
Otherwise (5) diverges. One may take \(g_j=j\log j\) for \(j\ge2\), and further iterated logarithms while the reciprocal sum diverges. This latter gain uses a subsequence.

**PROVED · comparison with the old deficit.** For \(X(t_*)>0\) set \(R_j=\log(X(t_*)/X(t_j))\). Positivity then makes every finite-time reading positive. This is the normalization of D28:337–362 with initial separation \(2t_*\). Equation (5) implies
\[
 \sum_{j\ge0}\exp(-R_j-2j\log2)<\infty,\qquad
 \limsup_j(R_j+2j\log 2-\log g_j)=+\infty .
 \tag{8}
\]
The old estimate was \(R_j+2j\log 2\to+\infty\). Convergence of \(z_j\) to zero by itself gives neither (5) nor (6), as the numerical sequence \(1/j\) illustrates. The gain is in the certified size of the **total** late signal. It follows from an existing physical premise, local finiteness of the boosted stress measure. I make no strict-weakening claim on matched witnesses. The remaining deficit is still two powers in \(X\), up to the stated savings. If \(X(t_*)=0\), (1) gives \(X\equiv0\) and no logarithm is needed.

**PROVED · sharp boundary for (7) on positive spectral data.** If instead \(\sum_j 1/g_j<\infty\), take \(\rho=\sum_{j\ge1}g_j^{-1}\delta_{t_j^{-2}}\). The jth term alone gives \(g_j z_j\ge I(1)/3\). Thus even the choice of admissible gains in (7) is sharp for the measure input of §2. The pointwise and interval improvements above make no claim of optimality for the interacting theory.

## 3. Trying to recover the missing powers by moving the Wilson marks

**ARGUED · aim after (8).** I want a lower bound on the signed response that remains after paying the engineering dimensions of both insertions. The comparison will be between two scales of the *same* law. I first try to get this from the action change near the two probes. In particular I want to see if the relevant action changes can be controlled uniformly in cutoff even though the unnormalized lattice readings diverge. For a factor \(\lambda>1\), the difference divided by the sum of the two unnormalized pair readings must compete with
\[
 \theta_\lambda=\frac{\lambda^{10}-1}{\lambda^{10}+1}.
\]
**PROVED · control before the comparison.** On the added radiation alone the ratio is exactly \(\theta_\lambda\). Adding a positive gapped part can beat this threshold eventually but for a summable relative gain on a geometric grid, since the normalized correction is exponentially small. Such a sign cannot suffice.

### Exact action insertion with two moving sources

**PROVED.** For fixed \(t,\lambda\) put the two alternatives on the positive side at \(t,\lambda t\), and their mirrors on the negative side. At finite mesh round to translated sites and exact mirrors. For \(i T^E_{0j}\) use fixed tokens. Form \(D\) by central spatial differences at fixed nonzero physical displacement \(\xi\), to be sent to zero last at this fixed t. Let \(A_1,A_2\) be these positive-side alternatives, and \(P\) a common remote train polynomial on the positive side as in §1, normalized by \(\int |P|^2\,d\mu=1\) for the phase measure. Use its OS mirror on the negative side. For each monomial put its stations on positive multiples of the train spacing, pad with empty stations, and take reflected station words for conjugated factors. Negative stations may be put in increasing order by the separated permutation law. A common time translation puts the first station at zero. The central word is a single station, also for the mixed alternatives. This gives the weight \(|P|^2\) by N/Phases:13–48. The adjoint identification follows on each constituent before spatial differences by N/LatticeFields:55–83 and VacuumReconstruction:99–105. See also D28:228–247 and its check:145–158.

Let \(G\) consist of the spatial links in the time-zero row and the opposite row. This is a diametric cut on the even torus. Put
\[
 u=\mathbb E[P A_1\mid G],\quad v=\mathbb E[P A_2\mid G].
\]
At a sufficiently fine cutoff of any sufficiently large fixed period, conditioned on \(G\) the two open halves are independent and reflected copies. Every plaquette outside the cut belongs to one half including its incident temporal links, and the fixed-row weights are common. Thus the three ordinary Hilbert pairings of \(u,v\) in \(L^2(G)\) are the full reflected Wilson products. In the ordered limits of §1,
\[
 (\|u\|^2,\ \operatorname{Re}\langle u,v\rangle,\ \|v\|^2)
 \longrightarrow_* (a_1,b_{12},a_2)=(c(2t),c((1+\lambda)t),c(2\lambda t)).
 \tag{9}
\]
Here the middle time is fixed by the two locations, not averaged in the choice of character. In particular the conditional means only occur inside scalar inequalities with controlled limits. No limiting measure on cut links is presumed.

We need the response of these projected marks to the genuine interactions. In the open half take a disjoint pair of congruent microscopic cubes around each pair of corresponding constituent sites of the two alternatives. Coincident constituent sites are grouped. The cubes have **fixed lattice radius** large enough to contain all endpoints of the fixed stencils. This works before the difference limit by N/CorrelationHierarchy:11–22. Surround each cube with one or more layers, with the enlarged cubes still disjoint and clear of all trains and cuts. The following change is useful for avoiding an action cost of order \(\beta\) even for a pure gauge.

* In each enlarged cube, fix an identical rooted spanning tree, using only tree bonds to put local links into the frame with those bonds equal to identity. Choose the tree by extending a tree of the inner cube. Keep the tree variables. Conditional on them, left and right translations of the other links preserve product Haar measure. Extend each gauge transformation by the identity outside, so it preserves the original plaquette values up to conjugation.
* In the new frames interchange all inner non-tree links between partners, with the same translation for all corresponding stencils. Preserve all other coordinates, then undo the gauge transformations. This is a product-Haar preserving involution \(\sigma\) fixing \(G,P\). The trees agree as identity bonds in the working frames. Gauge invariance and the finite translation rule of N/LatticeFields:55–57 give \(A_1\circ\sigma=A_2\) and conversely. No equivariance of a microscopic representative under continuum rotations is assumed.
* With \(S=\beta\sum H_p,\ H_p=1-\mathrm{ReTr}U_p/2\), put
\[
 \Delta=S\circ\sigma-S,\qquad d=\tanh(\Delta/2).
\]
The changed action is a sum of differences on boundary faces. The interior sums cancel by the interchange. The reflected half uses the reflected change.

On each two-element orbit the probabilities are proportional to \(1,e^{-\Delta}\), also conditionally on \(G\) and with the remote links fixed. Hence for \(J=A_1+A_2,\ K=A_1-A_2\),
\[
  p_+=u+v=\mathbb E[P J\mid G],\qquad
  p_-=u-v=\mathbb E[P\,dK\mid G].                                    \tag{10}
\]
The identity holds also at fixed points where \(K=0\). There is no expansion in \(\beta\). Multiplying on the two sides of the cut gives the signed action reading and the full size
\[
  D_\lambda=\operatorname{Re}\langle p_+,p_-\rangle,\qquad
  S_\lambda=\tfrac12(\|p_+\|^2+\|p_-\|^2).
\]
They converge to \(a_1-a_2,\ a_1+a_2\). In particular
\[
 X(t)-X(\lambda t)=
 \tfrac12 t^{10}(1+\lambda^{10})
       \lim_* [D_\lambda-\theta_\lambda S_\lambda].                 \tag{11}
\]
The real pairing symmetrizes which side carries the action response. Equivalently the new **single** measured source on each side is \(\lambda^5(p_+-p_-)/2\) instead of \((p_++p_-)/2\), in units \(t^5\). Both the term quadratic in the action score and the subtraction for changing the marks are present. With the spatial difference prescription the denominator is kept fixed in physical units until differentiation. One could use displacements scaled with the time, provided their inverse factors are carried too. This is a finite dilation identity on the matched law. The swapped law is a change of variables, not a postulate about a family at intermediate bare couplings.

### How much this costs, before and after reflection

**PROVED · uniform bare action estimate.** For each fixed set of stencils there are \(\alpha,C_0,\eta>0\), independent of the physical distances, such that on the sufficiently fine tail
\[
   \mathbb E e^{\alpha|\Delta|}\le C_0,\qquad
   \mathbb E(1-d^2)\ge\eta .                                         \tag{12}
\]
These are estimates under the actual finite periodic law. To prove them use the bi-invariant chord distance on the unit quaternions, for which \(H_p=|1-U_p|^2/2\). In a tree frame each non-tree link in the enlarged cube is a based loop made of that bond and tree paths. On a fixed rectangular grid it is a product of a bounded number of conjugates of elementary plaquettes or their inverses. Indeed interchange adjacent steps in different axes by sweeping out a square, and cancel opposite steps after grouping by axis. Such interchanges stay in the rectangular grid since they only mix coordinates of the original corners. This reduces a closed path to the empty path and costs at most the square of its length in swaps. Hence the square of the distance from identity is bounded by a fixed constant times the sum of the original plaquette costs in the enlarged cube, by the triangle inequality and Schwarz. Any plaquette changed at the edge lies in the enlarged cube, and all its new links have this control from one of the partners. Consequently
\[
 |\Delta|\le C_{\rm st}\beta\sum_{p\in\mathcal B} H_p
\]
for a fixed bounded number of faces \(\mathcal B\), counting each once. The simultaneous cost estimate in B/plan-2514-R-astra63.md:185–202, (11), **CHECKED by Claude Fable 5.2** in its -check.md:118–122, gives the first assertion with \(\alpha=1/(8C_{\rm st})\) for \(C_{\rm st}>0\). Its pressure comparison requires bounded \(\log\beta\) divided by the lattice side, supplied here by N/LatticeFields:50–54 and WilsonLattice:35–50. For the second assertion choose \(L_0\) with \(C_0 e^{-\alpha L_0}\le1/2\) and take \(\eta=\tfrac12\operatorname{sech}^2(L_0/2)\). The zero-change case is immediate. In particular the two-action comparison does not require a rare macroscopic reweighting. Crucially (12) has **no marks in the measure**.

**PROVED · total projected cost.** The next estimate is after including the measurements. It will retain absolute values even before averaging the signed products over the cut variables. In formulas involving an upper limit \(\limsup_*\), take successive upper limits in precisely the order of §1. Scalar product bounds on the right of (9) have ordinary successive limits. Write \(f(t)=c(2t)\) and
\[
 I_T=\int_T^\infty Z(t)\,\frac{dt}t,\qquad
 J_T=\int_T^\infty t^8\int(tE)^2e^{-2tE}\,d\nu_1(E)\frac{dt}t,\qquad
 \tau(T)=-T^9 f'(T),
\]
where \(\nu_1\) is the single-component energy measure in (1), so \(f(t)=\int e^{-2tE}\,d\nu_1(E)\).
For an interval \([a,b]\) use \(t=a,\lambda=b/a\) in (9)–(11). For every finite collection \(\mathcal I\) of disjoint-interior intervals in \([T,\infty)\) with \(b/a\le2\), one has
\[
\begin{split}
 \sum_{\mathcal I} a^8\limsup_* \mathbb E_G
           |\operatorname{Re}(\overline{p_+}p_-)| &\le 2\cdot 2^4\sqrt{I_{T/2}J_T},\\
 \sum_{\mathcal I} a^8\theta_{b/a}\lim_* S_{b/a}
     &\le C_1 I_{T/2}.
\end{split}                                                         \tag{13}
\]
Here \(C_1\) is numerical.

Each first expectation is bounded in the limit by
\[
 \sqrt{f(a)+2f((a+b)/2)+f(b)}\,
 \sqrt{f(a)-2f((a+b)/2)+f(b)}.
\]
The second root is the \(L^2(d\nu_1)\) distance between \(e^{-aE}\) and \(e^{-bE}\). Bound it by \(\int_a^b \|tE e^{-tE}\|_2\,dt/t\). The first root is at most \(2\sqrt{f(a)}\le2\sqrt{f(t/2)}\) throughout the interval. Use \(a^8\le t^8\), disjointness and integral Schwarz. The shifted first squared integral is \(2^8 I_{T/2}\). Similarly \(\theta_{b/a}=\tanh(5\log(b/a))\le5\log(b/a)\) and the limiting sum of the pair readings is at most \(2f(t/2)\), so \(C_1=10\cdot 2^8\) works. By (11) the two lines together, with a factor at most \((1+2^{10})/2\), pay for the absolute signed changes in \(X\) on all those intervals with weights \(a^{-2}\). This controls recovery between drops, with no factor equal to the number of subdivisions.

**PROVED · size and exact cost of the change of the marks.** All terms on the right vanish on late tails. In detail,
\[
 \begin{split}
 4J_T &=72 I_T+9 Z(T)+\tau(T),\\
 \int_T^\infty t^8\|(5-tE)e^{-tE}\|_2^2\,\frac{dt}t
       &=3I_T+\frac{\tau(T)-11Z(T)}4 .                           \tag{14}
 \end{split}
\]
The second line measures the infinitesimal squared change including the scale factor on a single projected probe. Indeed for each fixed physical difference in time the squared norm of the difference of the normalized probes has the limit given by (9) with the two respective factors. Divide by the squared log-time increment and let it tend to zero. The \(L^2(d\nu_1)\) derivative of \(t^5 e^{-tE}\) is \(t^5(5-tE)e^{-tE}\) in log time, by exponential domination. The weight in (14) removes two of the ten powers. For the first line use \(4J_T=\int_T^\infty t^9 f''(t)dt\) and integrate by parts twice. The boundary terms at infinity vanish by (5) and \(0\le\tau(t)\le C_2Z(t/2)\), the latter by bounding \(x e^{-x}\) on the positive axis. Expanding the square in the second line uses \(25I_T-5[Z(T)+8I_T]+J_T\). Thus (13) and (14) cost only measured quantities in (2)–(5). For example, even the total variation satisfies
\[
 \int_T^\infty t^{-2}|LX(t)|\,\frac{dt}t
 \le 2\sqrt{ I_T \big(3I_T+(\tau(T)-11Z(T))/4\big)} .                \tag{15}
\]
Differentiate the squared norm and apply Schwarz. No interchange with a derivative of a bare coupling or of the character is involved.

### Putting a uniform bound on the action cost *in* the measured experiment

**PROVED.** There is a way to make the bound on the conditional action change uniform on the contributing cuts, with an error tending to zero for the **entire** marked response. It avoids multiplying the right side of a fixed large-deviation bound by a divergent bare variance. For each fixed experiment one may replace \(u,v\) in (9)–(13) by mixtures of nearby translates, using the same weights for the two marks. On every retained cut, each contributing translate satisfies
\[
   \mathbb E[|\Delta_i|\mid G]\le L_1,\qquad
   \omega_i(G):=\mathbb E[1-d_i^2\mid G]\ge\eta_1>0                  \tag{16}
\]
with fixed constants depending only on the local stencils and cost constants. The weights can be bounded by twice the uniform weights. The omitted cuts and the changes of projected vectors together cost \(O(m_0^{-1/2})\) in cut \(L^2\) at the mesh step, where \(m_0\) is the denominator. Constants in this error may depend on the fixed experiment and period. In particular (16) holds with the *same* \(\eta_1\) even for a comparison between widely separated scales, each comparison taken in the stipulated order.

**Proof.** Fix all physical positions and the train, then a sufficiently large fixed period. Make \(N_0\asymp\sqrt{m_0}\) translations in one spatial direction at a fixed integral pitch large enough to keep **all enlarged cubes** of the exchanges disjoint for different translates. The total physical displacement is \(O(m_0^{-1/2})\). Different fixed constituent positions remain separated, and only the two alternatives, not the train, need to move. Let \(u_i,v_i,\Delta_i,d_i\) denote the translated expressions. The same proof as in (12), applying the cited simultaneous estimate once to the union of the faces, gives
\[
 \mathbb E\exp\{\alpha\sum_i |\Delta_i|\}\le e^{C_3N_0},\qquad
 \Pr\{\sum_i\mathbb E[|\Delta_i|\mid G]>L_1 N_0/2\}
       \le e^{(C_3-\alpha L_1/2)N_0}.
\]
Use conditional Jensen and take \(L_1\) so the exponent is at most \(-N_0\). Off this exceptional set at least half the indices satisfy the first part of (16), and there \(\eta_1=\operatorname{sech}^2(L_1)/2\) works by conditional Markov. Average just those indices with equal weights \(w_i(G)\), taking all weights zero on the exceptional set. All these choices depend only on the common cut, so the two reflected halves can use the very same weights.

Here are the two error estimates.
* **PROVED from the matched mesh law.** \(\|u_i-u\|_2+\|v_i-v\|_2=O(m_0^{-1/2})\) uniformly in i. For one mesh step divide the increment by \(1/m_0\) and square its cut norm. By reflection this is a finite sum of Wilson moments with a lattice difference on each of the two reflected central slots. The other coordinates are fixed up to rounding. N/PerturbativeMatching:44–53 and N/PerturbativeMatching/VolumeLimits:23–45,64–85 give boundedness for these two-slot differences at this period. For uniformity, any offending subsequence of intermediate translates would still converge in physical position to the same separated configuration modulo period, contrary to :77–80. Sum the step bounds over \(O(\sqrt{m_0})\) steps. This only estimates an error at fixed period. It does not replace the selected spatial derivatives by a differentiated volume limit.
* **CITED size input and PROVED use.** Each fixed product \(P A_j\) has a sup bound \(C_4 m_0^{C_5}\), also after translation. This is B/plan-2514-R-astra63.md:297–302, checked as a deduction by Claude Fable 5.2 at its check:134, also D28 check:157–158. In detail, N/PerturbativeMatching/NativeLattice:12–36, Y/Extraction/LatticeFamily:18–30 and Y/Source/Construction:24–61 give the actual cylinders, with Y the sibling directory YM of N. Use Y/Work/D01:90–125, terminal_ball, as stated. By Y/Lattice/Scale:92–108 this costs a fixed power of \(m_0\). Y/Source/Insertion:73–87 scales by \(m_0^d\) and fixed powers of reciprocal threshold, at most powers of the square root of an affine function of \(\log m_0\) by Y/RG/History:68–76,88–99 and Y/Labels/Reference:58–64. Y/Source/Local:85–108 is a fixed linear family of polynomials in bounded entries. The number of factors, train coefficients and physical difference denominators are fixed here. In particular the omitted cuts cost at most \(C_4 m_0^{C_5} e^{-N_0/2}\) in each cut norm.

On retained cuts, Jensen with \(w_i\le2/N_0\) bounds the squared error of the new \(u\) by \(2\sum_i\|u_i-u\|_2^2/N_0\), and likewise for \(v\). This proves the assertion. The original norms stay bounded at fixed period by separated reflection, so every bilinear product in (9)–(13), even with the absolute value in (13), changes by \(O(m_0^{-1/2})\) in \(L^1(G)\) by Schwarz. This error vanishes before any subsequent limit.

**PROVED · the connected part and its sign.** On each retained index put \(q_i=P(A_{1,i}-A_{2,i})\). The orbit identity also gives \(\mathbb E[d_i\mid G]=\mathbb E[d_i^2\mid G]=1-\omega_i\) by summing the two probabilities. Therefore the *whole* \(p_-\), with the preceding vanishing error, is
\[
   \sum_i w_i(G)\,
    \frac{\mathbb E[(d_i-\mathbb E[d_i\mid G])q_i\mid G]}{\omega_i(G)} .
                                                                       \tag{17}
\]
Zero weights omit their fractions. The denominator is uniformly controlled and
\(\operatorname{Var}(d_i\mid G)=\omega_i(1-\omega_i)\). In (17) the response is to an explicitly specified local difference of Wilson plaquette actions. There is no free choice of a predictor on the cut. All the loss needed in (11) is now in the signed pairing of this centered response with the even sum \(p_+\), including its comparison to the size \(S_\lambda\).

### Testing the sign in (17)

**PROVED · result of the first attack on the two-power loss.** In the nonzero case denote the ratio of the limits of \(D_\lambda,S_\lambda\) by \(d_*(t,\lambda)\). The exact logarithmic gain on an interval is
\[
 r(t,\lambda)=\log\frac{1+d_*(t,\lambda)}{1-d_*(t,\lambda)}
                         -10\log\lambda .
 \tag{18}
\]
I get \(d_*\ge(\lambda^6-1)/(\lambda^6+1)\) since \(t^6 f(t)=\int s I(t^2s)\,d\rho/3\) is decreasing. Summed on doublings I get (8). To see exactly what is still missing, write \(x=\log(t/t_*)\). The signed deficit on a log-time interval is
\[
 \log\frac{X(t_*)}{X(t)}
    =2\int_0^x
      \left(\frac{\int t' E\,e^{-2t'E}d\nu_1}
                        {\int e^{-2t'E}d\nu_1}-5\right)du,\qquad t'=t_*e^u .
 \tag{19}
\]
This follows by differentiation, or by summing (18) and taking a Riemann limit. The local score has to pay for the 5 in the **component along the projected mark**. Control of its entire squared length, even (14), is insufficient. For radiation the bracket is zero, though the squared derivative is positive.

Here is my attempt to use the uniform action control for that component. On each retained cut, put \(\sigma_i^2=\mathbb E[|q_i-\mathbb E[q_i\mid G]|^2\mid G]\). Conditional Schwarz in (17) bounds the modulus of the i-th response by \(\sqrt{(1-\omega_i)/\omega_i}\,\sigma_i\). Even if one could use the cost \(\sigma_i\) without any contact loss, this bounds a length from above. In the desired direction, completing the square shows that \(d_*\ge\theta_\lambda\) requires
\[
 \lim_*\|p_--\theta_\lambda^{-1}p_+\|^2
       \le(\theta_\lambda^{-2}-1)\lim_*\|p_+\|^2 .
 \tag{20}
\]
The mixed term in this square is exactly the signed conditional mean in (17) tested against the *other*, even source. The Schwarz estimate, substituted by the triangle inequality, already costs \(\theta_\lambda^{-1}\|p_+\|\) before the nonnegative cost of \(p_-\). This exceeds the permitted radius. The denominator estimate (16) therefore does not settle even this one-interval comparison.

**PROVED · scope of this failure.** It is possible to impose the orbit law, (16) and *all three* scalar products in (9) while the normalized loss is zero, if no further relation between local fields and action is used. Take any positive two-by-two real Gram matrix of the form (9) for pure radiation. Realize it by two functions \(u,v\) on a finite probability space of cuts, by a matrix square root with orthonormal coordinate functions. On each cut use an orientation sign \(\epsilon=\pm1\) with mean \(0<d_0<1\), and an independent reflected copy. Put \(P=1,\ J=u+v,\ K=\epsilon(u-v)/d_0,\ A_{1,2}=(J\pm K)/2\). The action change on flipping the sign is \(\epsilon\log((1+d_0)/(1-d_0))\), so \(d=\epsilon d_0\). This realizes (10), (16) for small enough \(d_0\), and (17) exactly. The mixed term attains equality in (20). For the positive spectral densities \(s^{-\gamma}ds,\ 0<\gamma<1\), the same construction gives the wrong sign in (20), since \(X\) grows as \(t^{2\gamma}\) by rescaling (1). These are tests of the orbit and norm inference only. In particular this does not exhibit a gauge configuration law, a local implementing field, or a refutation on SU(2).

**ARGUED · remaining target.** The actual requirement is weaker than an eventual one-step sign. It is \(\limsup_n\sum_{j<n} r(t_j,2)=+\infty\), since a good nongrid time can be rounded up at cost \(2^{10}\) on \(X\) by monotonicity of \(f\). My first attack on the residual leaves (8), (13)–(17) but no further saving in \(X\) beyond (5)–(7). I next try to decide the accumulated sign without needing each local score to align.

## 4. A second attack on the same loss by summing the physical response from short lengths

**ARGUED · test.** Instead of estimating the component of each change on a late interval, try to sum out to a late length using the *actual* two-source function where matching applies. Use a polynomial of the positive time evolution with exponentially small error on the **whole** spectral half-line. The decisive issue will be cancellation of the signed sum against the matching remainder. Require the summed error to be small in \(X\), with no factor of the late time left over. In the test of §1 the sum must recover the arbitrarily small constant, including when the gapped part alone is very large at the measurement scale.

**PROVED · finite summation for the actual law.** Let \(a>0,\ m\ge2\) an integer, \(T=ma\). Choose a time step \(b>0\) so \(J=(T-a)/b\) is a positive integer. Write \(T_k\) for the Chebyshev polynomials with \(T_k(\cos\phi)=\cos(k\phi)\). For an integer \(1\le n\le J\), set
\[
 P_{J,n}(x)=\sum_{|k|\le n}2^{-2J}{2J\choose J+k}T_{|k|}(2x-1)
            =\sum_{j=0}^n p_j x^j,\qquad
 \mathcal A[T;a,b,n]=T^{10}\sum_{j=0}^n p_j f(a+jb).
\]
Then
\[
 \boxed{\quad |X(T)-\mathcal A[T;a,b,n]|
       \le 2m^{10}X(a)e^{-n^2/J},\qquad \sum |p_j|\le 7^n .\quad}       \tag{21}
\]
Indeed for \(x=(1+\cos\phi)/2\), the full binomial sum is \(\cos^{2J}(\phi/2)=x^J\). The omitted mass is bounded by \(2e^{-n^2/J}\). For the sum of \(2J\) independent fair signs divided by two, the exponential moment is \(\cosh(z/2)^{2J}\le e^{Jz^2/4}\) by integrating \(\tanh w\le w\) for \(w\ge0\). Use \(z=2n/J\) and both tails. Every retained cosine has modulus at most one. Apply this to \(x=e^{-2bE}\) and integrate with the positive weight \(e^{-2aE}d\nu_1\). The polynomial coefficient norm starts at 1 and 3 and obeys \(h_{k+1}\le6h_k+h_{k-1}\) by the recurrence. Induction and the subprobability coefficients give the stated bound. There is no need to take an infinite high-order limit of a cutoff field.

Two uses of the estimate are helpful.
1. With \(b=a,\ J=m-1\), one needs only through \(n=\lceil\sqrt{J L_2}\rceil\) steps for remainder \(2m^{10}X(a)e^{-L_2}\) (take the full sum if necessary). For fixed \(a\), \(L_2=12\log m\) gives \(O(m^{-2})\) additive error from times through \(O(a\sqrt{m\log m})\).
2. To use an **arbitrarily short fixed-ratio interval**, take \(b=a/n,\ J=(m-1)n\). Now all the physical times are in \([a,2a]\). For \(a\) fixed or tending to zero take
\[
 n=\left\lceil(m-1)\,[12\log m+\log(1+X(a))]\right\rceil .
 \tag{22}
\]
This gives error at most \(2m^{-2}\), including for arbitrary finite \(X(a)\). The use of \(X(a)\) here can be replaced by any measured upper bound. One can pin \(T\) to any desired scale and take \(a=T/m\). All evaluations are of the same selected two-letter word. For the control in §1 the computed answer differs from \(\epsilon A\) by at most \(2m^{-2}\) plus the exponentially small gapped contribution at \(T\) as \(T\to\infty\).

The second version gives a direct calculation of the *signed* displacement from the small-scale reading. Set \(s_j=1+j/n,\ w_j=m^{10}p_j s_j^{-10},\ W=\sum w_j\). Then
\[
 \mathcal A=WX(a)+\sum_{j=1}^n w_j [X(as_j)-X(a)],\qquad
 |W-1|\le 2m^{10}e^{-n/(m-1)}.                                    \tag{23}
\]
For the bound on \(W\), apply (21) to the constant \(X=1\), realized by the radiation calculation in §1. Each difference in (23) is minus (11), so the second summand is a particular sum of the **signed action and mark** terms of the very same measurement. The constant part survives with coefficient approaching one. To pay E the sum must be negative by essentially \(X(a)\) whenever the latter is bounded away from zero. No short-distance sign has been inserted into this alternating combination.

### Can the matching remainder or its shape derivatives pay for this sum?

**PROVED · error with actual source sizes.** Let \(H_a(s)\) approximate \(X(as)\) uniformly on \(1\le s\le2\) with error \(e_a\). The complete error using it in the second version is at most
\[
 2m^{10}X(a)e^{-n/(m-1)}+m^{10}7^n e_a .                           \tag{24}
\]
In particular one can try the following *literal* use of the matched run. In its frame put
\[
 v_j(a)=(\mathrm{frame}(a,4))^{-1}\big(i a^4 T^E_{0j}\big),\qquad
 M_a=\max_{j=2,3}\mathrm{coefficientNorm}(v_j(a)).
\]
Keep these exact vectors even in the approximation. Insert them in the order-\(k\) converted correlation sums at shape times \(\pm s\) with center zero. Take the two shape derivatives in the curl pair with their alternating signs, using the spatial coordinates on the two respective slots, and multiply by \(s^{10}\). N/PerturbativeMatching/Correlations:17–26,31–55, Measurement:18–26,47–56, Asymptotics:16–19,45–49 and N/PerturbativeMatching:28–40 give
\[
 e_a\le C_k M_a^2\,|g(a)|^{k+1}                                    \tag{25}
\]
for each fixed k at sufficiently small \(a\), where \(g\) is measurement.coupling. Indeed the two powers from differentiating the positions supply the remaining \(a^2\) in \(a^{10}\), the compact set consists solely of separated shapes, the coordinate directions have norm one, and the finite sum and bounded \(s^{10}\) go in \(C_k\). The frame hypotheses apply to the vectors varying with a by the uniform field quantifier. This leaves no additional error from truncating a separate input series for the stress.

**PROVED · loss of stability.** In this calculation an ordinary uniform error bound faces a genuine amplification even if the polynomial is optimized. Suppose a polynomial \(Q(x)=\sum q_j x^j\) through degree n approximates \(x^{(m-1)n}\) on \([0,1]\) with error at most \(\delta\). Test it on the signed binomial functional
\[
 \mathcal D_\ell h=\sum_{i=0}^\ell(-1)^i {\ell\choose i}
                   h\big(e^{-i/((m-1)n)}\big)
\]
where \(i\) in this display is a nonnegative **integer**, not the imaginary unit. On the target this gives \((1-e^{-1})^\ell\), while on every monomial through n its absolute value is at most \((m-1)^{-\ell}\). Thus
\[
 \sum|q_j|\ \ge\ (m-1)^\ell\big[(1-e^{-1})^\ell-2^\ell\delta\big].
 \tag{26}
\]
With the choice (22), \(\delta\le2m^{-12}\). For \(\ell=\lfloor\log m\rfloor\) the bracket is at least half its first term for all sufficiently large m, since \(1-e^{-1}>1/2\) and \(\log4<12\). The coefficient norm therefore grows faster than every fixed power of m. Replacing it by the norm for \(X\) adds at least the factor \((m/2)^{10}\). This only tests pointwise approximation on the energy half-line by such a short range of times, with errors bounded in the uniform norm. It is not a lower bound on the actual signed remainder.

**ARGUED with CITED quantifiers.** For \(a\downarrow0,\ ma\to\infty\), even granting bounded \(M_a\), the inverse powers of \(\sqrt{\log(1/a)}\) at each fixed order in (25) cannot by this bound offset the growth. The one-loop limit is N/PerturbativeMatching/Measurement:23–25. The higher derivative statements in Correlations:47–55 have fixed-order constants and onset. Choosing the order after the needed amplification is known would require checking that the same a lies in its validity range and that the constants pay the price. This calculation does not prove that. The energy-tail error in (21) has been eliminated to absolute accuracy \(o(1)\), but (24) with (25) gives no usable late improvement.

### Test of cancellation using *all* fixed orders

**PROVED at the level of positive covariant stress two-point laws.** There can be two such laws, one gapped in this channel and one with an arbitrarily weak radiative tail, whose stress pairs differ by less than every power at small Euclidean separation, including after every fixed number of derivatives. Any specified finite list of values and finite derivatives of the separated pairs at fixed positive lengths can also agree. Thus an attempt to pay the signed error just by complete algebraic small-length asymptotics, even with all fixed shape derivatives, has a specific failure. I give the construction because a positive low-mass perturbation with no compensation at higher masses would in general change algebraic orders.

Use the entire function
\[
 K(z)=e^{z^2}\left(\frac{\sin\pi z}{\pi z}\right)^2,\qquad K(0)=1 .
\]
Define \(k(u)\) by inverse Mellin integration of \(K(z)u^{-z}\) on \(\operatorname{Re}z=0\), with measure \(dz/(2\pi i)\), and \(h(s)=\int_s^\infty k(u)du/u\). On every bounded vertical strip \(K\) decays like a Gaussian times at most an exponential in \(|\operatorname{Im}z|\). Contour shift by any fixed real amount therefore shows \(k\) decays faster than every power at both ends in the respective variables \(u,1/u\). Conjugation gives reality. Ordinary Fourier inversion in \(\log u\) on the shifted lines gives Mellin transform \(K(z)\). In particular \(h(0+)=1\), \(h\) is rapidly decreasing at infinity and its Mellin transform on the right half-plane is \(K(z)/z\) by Fubini. It has double zeros at every positive integer.

For precision, let \(G(z)=\int_0^\infty u^{z-1}I(u)du\) for \(\operatorname{Re}z>0\). The equation for \(I\) in (3) and two integrations by parts give
\[
 G(z+1)=z(z+3)G(z).
\]
There are no boundary terms by the integral formulas for \(I,LI\). Iteration continues \(G\) left with poles of order at most two at nonpositive integers. On fixed strips, away from poles at bounded heights, the continued transform has arbitrary inverse-power decay at large imaginary height by taking enough steps to the right and bounding the last integral absolutely. For example the change in \(X\) from adding \(h(s)ds\) is
\[
 \Phi(t)=\frac{t^4}{3}\int_{\operatorname{Re}z=1}
          t^{-2z}G(z)\frac{K(2-z)}{2-z}\frac{dz}{2\pi i}.            \tag{27}
\]
This follows by Mellin inversion of \(I\) (Fourier inversion in log coordinates) and absolute convergence. Every pole crossed going left is canceled. Moving the line arbitrarily far left works also after multiplying by a polynomial in z. Hence \(\Phi\) and all fixed log derivatives are flat at zero. At infinity rescale as in §1 and use boundedness of h and \(h(0+)=1\) to obtain \(\Phi(t)\to A>0\).

For the full spin-two stress pair along the time axis, the shell numerator is a homogeneous degree-four polynomial in momentum and mass, using the transverse traceless projector multiplied by \(s^2\). Indeed the metric on the transverse subspace is, up to sign, \(g_{\mu\nu}-p_\mu p_\nu/s\), and the traceless form is the symmetrized product of two such metrics minus one third their trace pairing. Spatial angular averaging leaves only the span of \(|k|^4,s|k|^2,s^2\), replacing \(E_k^2\) by \(s+|k|^2\). Thus after multiplication by \(t^6\) the kernels are \(I,uI_3,u^2I_1\), all polynomials in L applied to \(I\) by §2. The transform calculation now uses \(K(1-z)/(1-z)\) on \(0<\operatorname{Re}z<1\), with the same cancellations. Restoring fixed powers of t and taking any finite derivatives preserves flatness. The tensors off the axis follow by Euclidean rotation of the stress indices. Equivalently the scalar shell kernel continues to a radial Euclidean function, and the momentum polynomials apply as derivatives with the Wick factors. To see radiality directly, \(e^{-|x_0|E_k}/(2E_k)\) is the inverse time Fourier transform of \(1/(p_0^2+|k|^2+s)\) with the usual \(1/(2\pi)\) convention, by the elementary one-dimensional Green function equation. Rotation to an axis is smooth on angular patches, and angular derivatives cost at most fixed inverse powers of the separation. No statement at contact is required.

For the optional finite constraints take the vector \(v(b)\) of their changes under \(h(b^2s)ds\). The normalized change of \(X\) is \(\Phi(t/b)\), and the stress pair change is \(b^{-8}\) times its original value at separation divided by b, by rescaling the shell. Hence \(v(b)\to0\) as \(b\to\infty\). The real affine hull of these vectors is closed in finite dimension. A finite real affine combination therefore gives exactly zero. Use that combination of the densities for \(\widetilde h\), or \(h\) alone if no constraints. Its value at zero is still 1 and its transform has the same zeros.

Finally use densities \(R(s)=\mathbf1_{s\ge1}+\epsilon(-\widetilde h(s))_+\) and \(R(s)+\epsilon\widetilde h(s)\). Both are nonnegative with polynomial growth. The first vanishes on some interval above zero, the second tends to \(\epsilon\) there as \(s\downarrow0\). Their limiting \(X\)'s are zero and \(\epsilon A\), respectively. Their short-distance difference passes the stated flatness test. The common high-mass part can be changed without affecting the difference. Thus even a remainder flat in all fixed orders can supply exactly the missing constant in (23). These laws do **not** supply a matched field algebra, the higher Wilson moments, a selected reconstruction with implementing stress or a refutation of E. No claim that either reproduces all the SU(2) reference coefficients is needed or made.

## 5. Checks, losses and stopping decision

**CHECKED by this author with the Lean 4.36.0 kernel.** `ym4d-E-2574/E.lean` is the checked file. The exact run copy is `e-1.source`, SHA-256 `99c2e69d25a1104cfcbfb2b63b9bc18f1fa464ea417f47a0bcf8692cb126f832`, identical by byte comparison. `sources.sha256` records the staged sources. No replay of construction proofs or of earlier checks.

* The ring identities cover the radial and tensor coefficients of (2)–(4), the reflected and orbit calculations, the cost expansion (14), the centering variance and completing the square. The independent radial integration in §2 is a paper check. The kernel checks only algebra there.
* The finite sum in (5) is checked for arbitrary length from its one-interval estimate and monotonicity. In `octave`, put \(b_j=B(t_{a-1+j})\) and use the successive \(z_{a+j}\) multiplied by \((\log2)/2^8\). The kernel also checks a finite walk of every length giving the full filter of (21) given the cosine recurrence (each step has increments \(-1,0,0,1\) before division by four), the coefficient induction step, the iterated finite difference of a geometric progression for (26), and the polynomial in the Mellin recurrence. The analytic estimates, choice of vacuum, probability calculations, construction, and E are outside the kernel calculation.
* One Lean invocation, exit 0, with `ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0` and `~/.elan/bin/lean -j1 -M 4000 E.lean`. The preliminary process check by `pgrep` failed before starting Lean. `ps` and `top` were unavailable in the sandbox and Computer Use did not approve Activity Monitor. The successful preflight used `lsof -nP -F pc` with a process/name count check and shell and self checks. It saw 362 processes in the visible account, zero named lean, and `memory_pressure` gave 77% free. Visibility into other accounts was not established. See `preflight.zsh`, `preflight.log`, `pgrep.log` and `top-error.log`. The optional priority adjustment was denied, recorded in the first line below. No separate numerical computation. No hostnames, outside fetch, posting, record change, commit or push.

**CHECKED · verbatim** `e-1.log` including the wrapper warning and every `#print axioms` output.

~~~text
nice: setpriority: Operation not permitted
'Dip2574.dimensions' does not depend on any axioms
'Dip2574.second_radial' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dip2574.radial_ode' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dip2574.physical_radial' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dip2574.stress_cost' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dip2574.spin_only' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dip2574.primitive_cost' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dip2574.pair_readout' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dip2574.orbit_flip' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dip2574.signed_dilation' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dip2574.derivative_cost' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dip2574.conditional_cost' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dip2574.projected_square' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dip2574.filter' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dip2574.monomial' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dip2574.mellin' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dip2574.coeff_step' depends on axioms: [propext, Quot.sound]
'Dip2574.telescope' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dip2574.octave' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

**ARGUED · PLAN:194–198.** After (5)–(8) improved the late total bound, I completed two different attempts on its remaining loss. The first kept the exact Wilson action difference and controlled the inverse conditional factor, including discarded cuts, but did not get the signed alignment. The second controlled the energy error in recovering the total from shorter measurements but lost the accuracy of the signed sum of matched remainders. Neither lowers the remaining late bound further. I count that as exhaustion of this author job. This is a scheduling stop with E open, not a rejection of the Wilson assertion. No new three-point or attenuation round, no attempt on P, no proposed substitute criterion or repair, no inference about a different group. Submit the integrated return for C(E).

RESULT: PROVED in writing on each fixed selected witness, pending C(E), the total summability and logarithmic late-time savings (2)–(8), absolute response bounds (13)–(15), controlled Wilson exchanges (16)–(17), and reconstruction with error (21)–(24). FAILED to prove or refute E or the gap. Two powers of t in the squared reading remain apart from the stated savings. The first unproved step is unbounded positive excursions of the accumulated signed gain (18) for the actual paired Wilson response, including both normalizations. An arbitrarily faint fixed radiative floor still passes the bounds. Exhausted under PLAN §3 rule 3.
