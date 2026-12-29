# Estimates of one day, joined on one signal (row 2757, end)

*gpt-6.3-astra max, ended 29 December 2026, 20:24 UTC, at its limit of four sessions, with a next step named (section 92). Written by the author, NOT CHECKED by another model, Lean drafts not run. Summary, sections 18 and 68 to 92, sources. Whole file: library/astra63-join-estimates-full.md.gz.*

## Current summary

**ARGUED.** Keep the Jaffe–Witten statement, including the axioms and the identification of the continuum field. The more immediate question is how much of a neutral wave persists **after it has already traveled**. Adding the estimates of the six manuscripts does not address that normalization. I chose isotropic SU(2) on the four-dimensional lattice and the physical time transfer. No owner resources are needed. The prompt above is my proposal, with no endorsement implied. PROVED denotes a written author proof here, unreviewed and without a Lean run. Energies and times are in lattice units.

**PROVED, main comparison (§§77–88, 90–91).** At one vertex bring back magnetic plaquettes from two cones of radius \(O(N)\) along coordinate paths, contract the two colors, and take the part odd in each of the three coordinate reflections. The precise reading (214) uses all pairs in two broad windows, with the original links in both the magnetic field and the transports. Write \(C_j\) for its connected correlation at time separation \(j\). For every fixed \(0<\alpha<1,\ A<\infty\), in every translation-invariant infinite-volume Wilson Gibbs state at \(1\le\beta\le A\log N\), with \(n=\lfloor N^\alpha\rfloor\),
\[
       0<\frac{C_N}{C_{2n}}
           \le C_A N^{-3(1-\alpha)}(1+\log N)^{C}.
\]
On one or three independent free photon colors with the same paths, curls and signs the ratio has a strictly positive limit. At fixed coupling the fraction of the **delayed** measure below energy \(h\) is at most \(C_\beta\min(1,[n\log(2+n)h]^3)\). This allows gapless spectral density. The earlier denominator could be very small.

**PROVED, arbitrary waves.** For (184), odd under one diagonal reflection, the ratio \(C_4/C_2\le1-c_\beta\) holds for **every finite superposition of vertices**, including the constant and first nonconstant frequency tests of §82. \(C_2\) is comparable to the squared coefficient norm. Equation (205) allows long earlier delays and arbitrary weights in a transverse plane. Conditional link integration suppresses long transports. Terminal angular tests and the unique turn of a path give the needed lower bound despite overlapping vertices. After one step the preparations can be approximated by those from shorter cones. Equations (198)–(202) use a temporal polynomial to retain the spatial reflection sign at much later delays.

**PROVED, elementary scalar (§§69–76, 89).** Equations (165) and (210) remove the exceptional scalar of §44. For \(\beta\) times any linear combination of the three spatial plaquette traces, an absolute fixed energy interval carries weight at least a constant times the sum of squared coefficients, uniformly over \(\beta\ge1\) on the infinite lattice. The compact-coupling proof also works in finite spatial transfer vacua. Two opposite links of one face and the normal derivative in (176) give strictness. This is a fraction of prediction loss at fixed delay, with no uniform bound here on the scalar variance.

**Earlier results.** Sections 2–26 give the joint angular and signed response constraints, a slow comparison law with modified spatial action, and pressure estimates. Sections 27–51 develop the reflection and transfer inputs. Sections 52–67 bound low weight for magnetic heat observables including the bounded, realization-normalized (155). The delayed result above uses a different reading.

**Open.** No gap theorem or ordinary Wilson gapless example. The scalar can still have a singular low-energy part. The delayed ratio for (155) itself is open. Section 92 gives a precise surviving spectral law and a next calculation. Four local Lean drafts are unrun.

### 18. A local gauge-field control with the same Wilson time step

**PROVED, scope of the obstruction.** One can go further than the Gaussian check. There is a four-dimensional, finite-range, single SU(2) link field at **time plaquette coefficient 1**, with all temporal Wilson plaquettes unchanged, for which the joint tests above hold at fixed parameters and the finite-spatial-volume **neutral transfer rate goes to zero exponentially**. It uses a different spatial action. There is no hidden tensor factor added to the Hilbert space. This tests the hope that simply assembling the new observations, signed turns, and the exact temporal weakening inequality will imply decay. It does not test a deduction using the particular spatial isotropy, flat mixed Hessian cancellation on *every* face, or the short-distance matching of the isotropic theory.

Use spatial periods \(n_1,n_2,2n\), all even and large, and time direction 0. At each pair of even coordinates \((x_1,x_2)\), take the \(12\)-square with that lower corner at every \(x_3,t\). Its four links are private to it among the selected squares. Pair the square at \(x_3=2z\) with the one at \(2z+1\), and denote their real normalized traces by \(s_{zt},s'_{zt}\), suppressing the first two coordinates. Use the log density
\[
   \sum_{p\ {\rm temporal}}w_p+
     \sum_{x_1,x_2\ {\rm even}}\sum_{z,t}
                [\,M s_{zt}s'_{zt}+J s_{zt}s_{z+1,t}\,].          \tag{32}
\]
Take \(J,M\) sufficiently large **fixed** positive numbers, chosen in that order. No other spatial action is included. The interaction has period two in the indicated spatial coordinates. The mark \(\sigma_{zt}=\operatorname{sign}s_{zt}\) is bounded, local, gauge invariant and invariant under the usual global center twists of links on spatial seams, since it is a contractible trace. It is odd under an extra symmetry of (32), simultaneous negation of the selected holonomies in a whole chain. Below we prove that the gap above the finite-volume vacuum in the gauge-invariant, zero center-flux space is at most \(C e^{-c n}\) in lattice units.

### 68. Two tests after a time step

**ARGUED.** The statement about the continuum does not need to be weakened. What needs care is the proposed obstruction to it. Having bounded matrix elements out of a slice is different from controlling the states prepared by a positive time of propagation. The two-atom calculation in §67 is a decisive warning. I will keep the exact temporal Wilson kernel and seek an estimate with the earlier measurement at a positive delay. One possible mechanism is cancellation for spatially disjoint link tests in the inverse transfer. Another is to measure the same local data jointly across a slab with two independent ends. Neither route can use the existence of a physical gap as an input.

The entry revision of this file had SHA-256 `f4057bacda3533b25eef9f95dbfef33a647a3d24a281b76b551986553ac69e93`. The six local manuscript revisions, in order 2746, 2752, 2753, 2754, 2755, 2756, have prefixes 3a2011c476d8, 5b6cc39f1421, d988ef98e825, ba789e785d53, 9ab0c24e3784, 3e7bef3b2147. I use the specified local files. No remote checkout is part of this job.


### 69. A fixed window for the missing scalar

**PROVED below, §§70–76.** Fix \(0<\beta_- \le \beta_+<\infty\). On the ordinary isotropic SU(2) Wilson field, let \(F=\sum_p c_p w_p\) sum **all three spatial orientations** with arbitrary finitely supported real or complex coefficients. Each unoriented plaquette occurs once. Set \(S_c=\sum |c_p|^2\). Take a finite spatial torus with all periods sufficiently large (an absolute size suffices), at infinite time in its transfer vacuum, or a translation-invariant Gibbs state on the infinite lattice. Uniformly in the volume, the state and \(\beta\in[\beta_-,\beta_+]\), there are positive \(d,e_0,e_1\), with \(e_0<e_1<\infty\), such that
\[
 \boxed{\quad
   \|(1-T)[F]\|^2\ge d S_c,\qquad
   \sigma_F([e_0,e_1])\ge d S_c .
 \quad}                                                         \tag{165}
\]
Here \(T=e^{-\mathcal E}\) is the one-step transfer at the site mirror, with top eigenvalue one, and \(\sigma_F\) the spectral measure of the class \([F]\) in energy. One may subtract all means. The same \(d\) can be taken by decreasing it. In particular, for the observable prepared for **any fixed** \(n\ge0\) steps one has
\[
   \langle [F],(T^{2n}-T^{2n+2})[F]\rangle
           \ge d(1-e^{-2e_0})e^{-2ne_1} S_c .                   \tag{166}
\]
This includes the zero spatial momentum scalar with weights \(1/\sqrt{\text{volume}}\) on each plane, and gives strict positivity in (111) there. The result is absolute in units of the coefficients. No bound for the ratio to a possibly divergent variance of that scalar is implicit.

**Strategy.** Use local skew differential operators on a slice as tests. Their first inverse moment minus their first forward moment has finite spatial range as a form. This turns collapse of (165) into a local identity with the *second time difference* of the wave. Testing to every differential order gives the identity on two separately variable copies of a finite patch. Continue just one copy. For a marked plaquette, four neighboring Wilson faces can all be made large at once. Only the marked plaquette can change all four. The one-link conjugate of multiplication by a coordinate contains a boundary normal derivative. Two such derivatives on opposite links allow recovery of the isolated term from data far from its maximum. The argument gives no useful numerical value of \(d\).

### 70. Local operations on the reflection space

**PROVED.** We use real classes until the last step. Write \(D=\exp(\beta\sum w_p/2)\) on a spatial slice and \(K=\bigotimes k\), \(k(x,y)=\exp(\beta x\cdot y)\) on unit quaternions with probability Haar measure. In a local conjugation by \(D\) keep just the spatial faces incident on the operated links. In a conjugation by \(K\) cancel all untouched tensor factors. All displayed conjugations below have this finite meaning. They include the faces at the edge of the operated set.

We recall the input on time reflection to specify exactly what is used. On a finite spatial torus one can set the time links to identity between consecutive slices by vertex rotations, for invariant tests. Integration on one time step inserts the projection onto the invariant subspace next to \(K\), which commutes with the projection since \(k\) is invariant under simultaneous left and right rotations. The spatial factors also commute. The strictly positive continuous kernel \(DKD\) has a unique positive top unit eigenfunction. Indeed it is compact self-adjoint positive by the exponential series, taking absolute values increases the top quadratic form strictly for a sign-changing real function, and applying the kernel to a nonnegative nonzero function gives a strictly positive function. This gives uniqueness by orthogonality and invariance by symmetry. Normalizing by its eigenvalue gives the vacuum transfer \(T\), and the chain with consecutive density \(\psi(x)(DKD)(x,y)\psi(y)/\rho\) gives the invariant observations. Positivity at a site follows by conditioning, at a bond by \(K\ge0\). On the full lattice we need only site and halfway positivity and symmetry in **time**, as established in §28. In particular that argument uses the periodic Gibbs equations, the two-layer exchange from the positive time kernel and the reflected slab comparison. No uniqueness or independence of infinite halves given an infinite layer is used below. These reflection inputs, together with translation, give the positive contraction \(T\) on classes. For instance the norms squared of successive forward translates form a bounded log-convex sequence by reflection Cauchy–Schwarz, hence are decreasing. Its matrix elements are the ordinary site-reflected pairings for \(1\), and the bond-reflected pairings for \(T\).

Here is the calculus, including its interpretation in an infinite state. A real operator \(A\) acting locally on a slice will first be a differential operator with polynomial coefficients, using the three left multiplication vector fields on each sphere. Adjoint \(\dagger\) is for product Haar. We use also conjugates specified below. For a finite set \(I\) containing its support let \(D_I\) keep all spatial faces meeting \(I\). Transport the next layer back using the time links. With \(x\) the variables in \(I\) on the cut and \(z_+\) those transported variables, put
\[
     \phi_+(x)=D_I(x) k_I(x,z_+),\qquad
     r_A=\phi_+^{-1}A\phi_+,\qquad [A]=[r_A].
                                                                  \tag{167}
\]
Use the analogous negative half \(\phi_-\). Enlarging \(I\) leaves the reading unchanged since the extra factors commute through. In particular \([f]\) for multiplication is the usual slice class. The Gibbs equation for the cut variables \(x\), given everything else, has density proportional to \(\phi_-(x)\phi_+(x)\). The two sets of time transports can be held fixed. Thus
\[
 \langle[A],[B]\rangle=\omega(A^\dagger B),\qquad
  \omega(C)=\int\!\int \phi_-(x)(C\phi_+)(x)\,dx\,d\tau .
                                                                  \tag{168}
\]
Here \(\tau\) is the exterior marginal divided by the integral in \(x\) of the conditional weight. It is a finite positive measure with mass bounded above and below at fixed patch and compact couplings. This formula follows by actual integration by parts or the Haar adjoint and is consistent on larger patches. Reflection gives \(\omega(C^\dagger)=\omega(C)\). Operators in class identities are gauge invariant. In the single linear functional \(\omega\) we can test an arbitrary operator by its gauge average since the two neighbors transport to the cut, where the law is gauge invariant. For finite volumes one may restore independent time gauge rotations. Equivalently, the invariant full-field laws on finite sets follow by taking the time period to infinity in the projected kernel. The fixed-set Gibbs equations pass to that limit.

Define for polynomial differential \(A\)
\[
       L(A)=D^{-1} K^{-1}(D^{-1} A D) K D .
                                                                  \tag{169}
\]
In particular \(L(f)=D^{-1}K^{-1}f K D\) for multiplication. These operations and their adjoints act continuously from smooth functions to smooth functions on their finite supports. To check this, \(D^{-1} A D\) still has polynomial coefficients. On degree \(l\) the multiplier of \(k\) is
\[
 a_l=\sum_{j\ge0}\frac{(\beta/2)^{l+2j}}{j!(l+j+1)!}.
\]
Indeed in the exponential series integrate a traceless homogeneous tensor against the sphere moments. Each of its \(l\) slots must pair to an exponential slot, and the remaining \(2j\) slots pair among themselves. The moment of degree \(2m\) is the sum of pairings divided by \(4\cdot6\cdots(2m+2)\), from the radial Gaussian integral. This gives the series. The leading term bounds \(a_l\) from below and the same term times \(e^{\beta^2/4}\) bounds it from above. Ratios for bounded degree shifts thus cost only polynomial factors uniformly here. Rotations preserve degree, a degree \(j\) multiplier changes it by at most \(j\) by polynomial degree and adjointness, and the rotation derivatives cost at most a polynomial by the sphere Laplacian eigenvalue \(l(l+2)\). The projection kernel has diagonal \((l+1)^2\), by invariance and the dimension of the traceless tensors. These estimates and repeated Laplacians justify smooth convergence and all cancellations with inverses. In (167)–(168) the inputs on each fixed patch have uniformly bounded derivatives of every fixed order.

The two class identities needed are
\[
           T[L(A)]=[A],\qquad [L(A)^\dagger]=T[A^\dagger].
                                                                  \tag{170}
\]
On the finite torus they follow from \(T L(A)=A T\) and its adjoint on smooth functions, applied to the vacuum. Here is a local derivation valid also for the infinite state. Across the cut between two sites in time take a finite spatial set containing the operations with their collars on both layers. Align the variables by the time links. In the conditional integral the kernel between the two layers is \(M=D_- K D_+\), with the two exterior spatial environments allowed to differ. The remaining factors are \(\phi_-\) and \(\phi_+\) from the halves away from this cut. Only incident faces are included. In aligned coordinates
\[
                 M L_+(A)=A M,\qquad L_+(A)^\dagger M^\dagger
                                                    =M^\dagger A^\dagger .
\]
Indeed \(D_- D_+^{-1}\) commutes with \(A\) since every face it differentiates or changes is wholly inside the set. Gauge invariance transports \(A\) across the cut. In the first identity integrate the positive layer against \(\phi_+\), with any negative half test multiplying \(\phi_-\). Acting by \(A\) on the negative end of \(M\) gives exactly (167) there with its next neighbor fixed, hence the site pairing. In the second identity put any test on the positive side and act on the integrated negative factor. This gives the site pairing of \(L(A)^\dagger\) on the left and the bond pairing of \(A^\dagger\) on the right. Exterior normalizers are outside both layer integrations. This proves (170) without an infinite tensor inverse.

### 71. Two spatial cancellations and the cost of a local test

**PROVED.** Take either real symmetric multiplication tests \(A_i\) or real skew differential tests \(A_i\) of the kind just specified, with the same adjoint parity throughout a family. Suppose their supports have fixed diameter with uniformly bounded multiplicity, with bounded orders and coefficients. Write \(A=\sum b_i A_i\). Use a fixed enlargement so that disjoint enlarged supports commute also after applying \(L\). Then
\[
 \begin{split}
 \int(t^{-1}-t)\,d\sigma_A &\le C\sum b_i^2,\\
 \|[L(A)]\|^2-\|T[A]\|^2 &\le C\sum b_i^2 .
 \end{split}                                                     \tag{171}
\]
Here and for a transfer multiplier we write \(t=e^{-\mathcal E}\), so the spectral integral uses that change of variable. We use \([A]\) even for a differential test. In fact (170) gives zero mass at \(t=0\) for \([A]\) and
\(\int t^{-1}d\sigma_A=\langle[L(A)],[A]\rangle\). For disjoint enlargements,
\[
 \omega(L(A_i)^\dagger A_j)
   =\omega(A_j L(A_i)^\dagger)
   =\langle[A_j^\dagger],T[A_i^\dagger]\rangle .
\]
Likewise
\[
 \omega(L(A_i)^\dagger L(A_j))
    =\omega(L(A_j)L(A_i)^\dagger)
    =\langle T[A_j^\dagger],T[A_i^\dagger]\rangle .
\]
The parity signs cancel. Only boundedly many terms per index remain, each uniformly bounded by (167)–(169), proving (171). The second difference of norms includes any kernel component of \([L(A)]\). It bounds \(\int(t^{-2}-t^2)d\sigma_A\) from above. This observation avoids a separate density theorem for the inverse domain.

For real \(F\) set
\[
     B_F=L(F)+L(F)^\dagger-2F,\qquad
     h_F=\|(1-T)[F]\|.
\]
Then \([B_F]\) is \((t^{-1}+t-2)[F]\) off \(t=0\) with a possible orthogonal component there and
\(\|[B_F]\|\le C\sqrt{S_c}\). Indeed \((t^{-1}+t-2)^2\le t^{-2}-t^2\) for \(0<t\le1\). For a real skew \(X=\sum b_j X_j\) as in (171),
\[
 \begin{split}
  \tfrac12|\omega([B_F,X]_{\rm op})|
       &=|\langle[B_F],[X]\rangle|\\
       &\le C_X\Big(\eta^{-1} h_F+\sqrt{\eta S_c}\Big)
                                              \Big(\sum b_j^2\Big)^{1/2},
             \qquad 0<\eta<1/2 .
 \end{split}                                                     \tag{172}
\]
The subscript means the operator commutator. For \(t\ge\eta\) use \((1-t)^2/t\) and Cauchy–Schwarz with \(\|(1-T)[X]\|\le C_X(\sum b_j^2)^{1/2}\). Below \(\eta\), (171) bounds the squared norm of \([X]\) there by \(C_X\eta\sum b_j^2\). The term at zero cannot pair. Thus small \(h_F\) forces small local commutators in the second norm over locations. This is where an inverse calculation on one half alone would miss the adjoint contribution from the other half.

### 72. What failure of the estimate would imply on a patch

**PROVED.** Suppose there were a sequence with \(S_c=1,\ h_F\to0\). It suffices to consider real coefficients by splitting real and imaginary parts. Pass to a converging coupling in the compact interval. Mark a plaquette \(p\) at random with probability \(c_p^2\). Recenter and orient the axes there, or pass to one orientation with probability bounded below. Fix a sufficiently large finite link patch \(I\) around this plaquette, specified in §74. Let \(\mathcal J\) be all spatial faces \(q\) whose \(B_{w_q}\) can act on or have coefficients depending on the patch, taking the entire one-face collar as needed. Thus all other commutators with tests on the patch vanish. The number and diameter of the faces of \(\mathcal J\) are absolute constants. The mean of \(\sum_{q\in\mathcal J}|c_q/c_p|^2\) is bounded by the overlap count, since the sampling factor cancels the denominator. For any one skew test \(X\) on \(I\), (172) and duality over its translates show that
\[
  \mathbb E_p \left|\,\omega\left(
       \left[\sum_{q\in\mathcal J}(c_q/c_p)B_{w_q},X_p\right]_{\rm op}
                                                   \right)\right|^2\to0 .
                                                                  \tag{173}
\]
Here \(X_p\) is the translated test and \(c_p\ne0\) at every sampled mark. First send \(h_F\) to zero, then \(\eta\) to zero. We can take any real polynomial differential operator \(Y\) on \(I\) and use the gauge average of \(Y-Y^\dagger\) as the test. Its coefficients remain polynomial because the rotations of links are linear and the frames change by fixed orthogonal matrices. The expectation in (173) is unchanged by dropping this average since the \(B_{w_q}\) are invariant.

Take a countable spanning list of such tests, using monomials and words of derivatives. By Markov's inequality choose marks along a subsequence with the ratio lists bounded and with (173)'s integrand tending to zero for each test. Explicitly allow a large fixed bound so the ratio failure probability is below \(1/4\), and at stage \(k\) take the sequence far enough that failure on the first \(k\) tests at tolerance \(1/k\) has probability below \(1/4\). There is no spectral or phase selection here. Take a larger finite set \(J\) containing all supports involved with a collar. Extract limits of the ratios and of the finite exterior measures in (168) for \(J\), retaining only link data used in the formula. These data are compact. The integrals pass by uniform smooth bounds and continuity, including the harmonic series in (169). Denote the limiting functional again by \(\omega\). Its measure \(\tau\) is positive of strictly positive finite mass and retains the adjoint symmetry. We obtain
\[
       B=\sum_{q\in\mathcal J}\alpha_q B_{w_q},\qquad
       \alpha_p=1,\qquad
       \omega([B,Y-Y^\dagger]_{\rm op})=0
                                  \quad\text{for every such }Y.   \tag{174}
\]
The construction requires just one fixed amount of room on the torus, also when the sequence uses a bounded set of sizes.

Write \(x\) for the \(I\) variables, \(z\) for the other cut variables in \(J\), and put
\[
   H(x,x')=\int (B\phi_-)(x,z)\,\phi_+(x',z)\,dz\,d\tau .
\]
Then (174) implies
\[
                         H(x,x')=H(x',x) .                       \tag{175}
\]
Indeed \(B=B^\dagger\), so the commutator gives twice the expectation of \(B(Y-Y^\dagger)\). For \(Y=f\partial\), \(f\) any polynomial in \(x\) and \(\partial\) any word of rotation derivatives, this gives
\[
   \int f(x)\left.\partial_{x'}(H(x,x')-H(x',x))\right|_{x'=x}\,dx=0 .
\]
Move the adjoint in the second term before evaluating on the diagonal. Polynomial density and continuity give zero for all these jets pointwise. The functions here are real analytic, with holomorphic continuation to products of complex determinant-one quaternion matrices. To see this, the multipliers and input exponentials are entire on that variety. On a link a rotation-equivariant scalar harmonic multiplier of polynomial growth preserves holomorphic continuation on every compact subset. Project by averaging left real translates against the degree character times its dimension, then integrate by parts to arbitrary order in the real rotations. The resulting series converges uniformly on compact sets. The character projection follows also from the spherical projection kernel \((l+1)\sin((l+1)\theta)/\sin\theta\) at separation \(\theta\), obtained by solving the radial sphere equation with diagonal value \((l+1)^2\). For the conjugates used here the explicit scalar multipliers and derivatives are given in §73. Exterior parameters are compact. Thus vanishing of the jets gives (175) first locally and then globally by connectedness. Holomorphic identities used below also follow just by continuing in one complex parameter from real rotations.

The rest of the proof contradicts (175). This local statement has retained the two actual temporal Wilson factors. There was no choice of a boundary wave function consistent only in one direction of time.

### 73. The temporal factor as a boundary derivative

**PROVED.** On \(S^3\) let \(\mathcal N g\) be the outer normal derivative of the regular solution of
\[
                     (\Delta_{\mathbb R^4}-\beta^2)u=0,\qquad
                             u|_{S^3}=g .
\]
For a harmonic of degree \(l\) its radial multiplier at \(0\le r\le1\) is
\[
                  b_l(r)=a_l(r\beta)/a_l(\beta).
\]
Indeed integrating \(e^{\beta v\cdot y}\) against that harmonic solves the equation at \(v=r x\) and gives precisely \(a_l(r\beta)\) times the harmonic. The series in §70 gives \(c_\beta r^l\le b_l(r)\le r^l\), and \(0\le b_l'(1)\le l+C_\beta\) by summing the \(2j\) part of the derivative. Expansion proves existence and smooth convergence up to the sphere for smooth data, and the maximum principle gives uniqueness (or integrate the equation of the difference against its conjugate). Thus \(\mathcal N\) is a real self-adjoint scalar multiplier. With \(x_i\) a real coordinate, \(i=0,1,2,3\), and \(V_i=\nabla_{S^3} x_i\), we have
\[
 \begin{split}
   k x_i k^{-1} g &=\beta^{-1}(V_i\cdot\nabla g+x_i\mathcal N g),\\
   C_i g:=k^{-1}x_i k g
          &=\beta^{-1}\{\mathcal N(x_i g)-\operatorname{div}(V_i g)\}.
 \end{split}                                                     \tag{176}
\]
The first identity follows by taking \(\partial_{v_i}\) of the exponential inside the ball for finite harmonic data. The second is its Haar adjoint. Smooth convergence extends both. In particular an operation on a plaquette is a finite multilinear combination of these four one-link formulas. Link inversion only changes the signs of the three imaginary coordinates.

Two consequences will be useful.

1. On a link evaluated at a complex matrix \(y\), any one of \(C_i,C_i^\dagger,\mathcal N\) costs at most a fixed polynomial in \(1+\|y\|\) times finitely many rotation derivatives on the real left orbit of \(y\). Indeed the projection argument of §72 bounds degree \(l\ge1\) by \((l+1)^2[l(l+2)]^{-m}\) times the supremum of the \(m\)-th power of the rotation Laplacian on the orbit. Sum with the indicated multiplier. Tangential fields can be expanded in the three rotation fields with polynomial coefficients by the orthonormal frame on the real sphere and continuation. The same bound holds for any fixed product used here. On a real link the orbit is the real sphere. No exponential cost in a large complex radius is needed for these operations.

2. **Recovery on one link.** Fix a nonempty open cap \(U\subset S^3\). Suppose \(g=g_L\) is smooth, complex valued, \(L\to\infty\), with
\[
   \|g\|_\infty\le e^{o(L)},\qquad
         \sup_U(|g|+|\mathcal N g|)\le e^{-cL}.
\]
Then there are \(c',\delta>0\) such that
\[
       \|\operatorname{proj}_{l\le\delta L} g\|_2\le e^{-c'L}.
                                                                  \tag{177}
\]
The constants work uniformly with the same bounds. Here are details of the continuation estimate. Extend the solution to a harmonic function \(u(v)\cos(\beta t)\) in the extra real variable \(t\), inside the cylinder \(|v|<1\) in five dimensions. It is bounded by \(2 e^{o(L)}\) by the real and imaginary maximum principles. Take a small fixed ball centered on the side of that cylinder over an interior point of the cap at \(t=0\), meeting the side only over the cap. Set the function to zero on the exterior part of the ball. In the distributional Laplacian, integration by parts against a compactly supported test leaves just the two boundary integrals of the test and its normal derivative, with coefficients bounded by \(e^{-cL}\). Cut these surface terms off smoothly in the ball, keeping them unchanged in a smaller concentric ball, and convolve with the fundamental solution of the five-dimensional Laplacian. The latter is a constant times \(|x|^{-3}\) by radial differentiation and unit flux. It and its first derivative are locally integrable in five dimensions. Fubini gives the resulting correction first norm \(O(e^{-cL})\) on the ball, including across the side.

Subtracting gives a harmonic function on the smaller ball, of first norm at most \(e^{o(L)}\) there and \(O(e^{-cL})\) on a fixed exterior subball. For the distributional assertion, mollification gives ordinary harmonic functions on smaller balls, where the mean value formula makes their local uniform differences bounded by their first norm differences on slightly larger balls. Thus the limit has a harmonic representative. The same mean value bound makes it uniformly small on a smaller exterior subball. Smallness with a decreased positive exponent propagates to a fixed interior subball by a finite chain of balls. Explicitly the mean square on balls centered at any point is \(\sum_{j\ge0}d_j r^{2j}\), \(d_j\ge0\), by expansion in homogeneous harmonics and angular orthogonality. This expansion follows by expanding the harmonic Poisson kernel on a larger interior sphere, or by the regular radial solutions of the separated Laplace equation. The mean square is log-convex in \(\log r\) by Hölder. Use radii \(r,2r,4r\) and move the center by at most \(r\), shrinking the starting ball if necessary. The outer means are at most \(e^{o(L)}\) by the local first norm bound. This proves the claim on a fixed interior ball. Adding the correction back costs \(O(e^{-cL})\) in first norm there, so the original harmonic function is uniformly exponentially small on a still smaller interior ball. Propagate it inside the cylinder by the same argument to a neighborhood of \((0,0)\). On a sphere of fixed positive radius \(r_0<1\) about zero at \(t=0\), the solution therefore has second norm at most \(e^{-c''L}\). Since \(b_l(r_0)\ge c_\beta r_0^l\), a sufficiently small fixed \(\delta\) proves (177). This argument only uses estimates on the real cap for the Cauchy data.

### 74. Forcing two opposite links at once

**PROVED.** Use spatial coordinates \(1,2,3\) with \(p\) the unit \(12\) face at the origin. Denote the two links pointing in direction 1 by \(a,b\) (one at each value of coordinate 2), and the two in direction 2 by \(c,d\). On each of \(a,b\) take the two adjacent \(13\) faces on the positive and negative sides in coordinate 3. Call this collection of four faces \(\mathcal A\). Their four three-link paths opposite the shared links are disjoint in links and use none of \(a,b,c,d\). Take \(I\) in §72 large enough to include these faces and all links on faces incident on any of their links or any link of \(p\), for instance all links in the cube of radius 6. Use an additional fixed collar for \(J\). We can take all periods at least 50. The argument has room even for the conjugations at the exterior of \(I\).

Fix \(x'\) real in (175). On the positive-side path of each pair set each of the three links, taken in the direction of travel from the start of the shared link to its end, equal to
\[
                Q(R)=\operatorname{diag}(R,R^{-1}),\quad R>1 .
\]
Use \(Q(R)^{-1}\) on each step of the negative-side path. Use inverses for stored links pointing the other way. This is continuation of unit quaternions along their diagonal one-parameter subgroup. Keep all other \(x\) variables real, varying \(a,b,c,d\) and fixing the rest, say at identity. Denote
\[
       M_R=(R^3+R^{-3})/2,\qquad L=2\beta M_R .
\]
With \(a_0,b_0\) the real quaternion coordinates, the sum of the four **complex** exponents on \(\mathcal A\) is exactly \(L(a_0+b_0)\). Indeed each pair adds \(Q^3+Q^{-3}=2M_R\,1\) in the trace against the inverse link. Each individual exponent has real part \(\beta M_R a_0\) or \(\beta M_R b_0\) for real shared links. The sum formula also holds for complex shared links. Here the continued trace is half the trace, with no complex conjugation.

We specify the estimates that make this choice work.

* Every spatial face outside \(\mathcal A\) uses at most two of the twelve growing links. In a \(13\) plane the two marked faces form a rectangle and another such face meets at most one of its outer edges. A \(12\) or \(23\) face can use only the two edges in its direction common with \(13\). Thus the other spatial exponents are \(O(R^2)\) even with independent real left rotations on all the links. Temporal exponents on this fixed patch cost \(O(R)\).
* Every face \(q\ne p\) misses the **entire link set** of at least one of the four marked faces. Within a \(13\) plane it misses the other plane. A \(23\) face uses vertical links at only one of the two vertical intervals. A \(12\) face could touch all four only by using both \(a,b\) at height zero, forcing \(p\). At height \(1\) or \(-1\) it can touch just one side. This also checks faces near the patch boundary.
* If the three complex links of a marked path and its shared real link undergo arbitrary real left translations, the real part of the normalized trace is at most \(M_R\). The product has determinant one, with largest singular value \(s\le R^3\) and smallest \(s^{-1}\), whence the absolute half trace is at most \((s+s^{-1})/2\). On a missed face no translation occurs. When \(a,b\) are in the fixed cap \(U=\{x_0<-1/2\}\), its real exponent is at most \(-\beta M_R/2\).

To track all remaining factors, let \(S_0\) be the sum of spatial exponents wholly in \(I\), and split \(D_J(x,z)=e^{S_0(x)/2}D_{\partial}(x,z)\). The second factor is independent of the twelve continued links and of \(a,b,c,d\). Divide the identity (175) by \(e^{S_0(x)/2}\), then multiply by \(e^{S_0(x)-2L}\). For \(B_{w_p}\) the term from \(L(w_p)\) acting at \(x\) is precisely
\[
   C_p V_R,\qquad C_p=K_p^{-1} w_p K_p,\qquad
   V_R=e^{S_0(x)-2L} h(x),\qquad
   h(x)=\int D_{\partial}(x,z) k_J((x,z),z_-)\,
                       \phi_+(x',z)\,dz\,d\tau .                 \tag{178}
\]
Here \(z_-\) denotes all transported negative neighbor links in \(J\), distinct from the same-slice exterior variables \(z\). \(K_p\) acts on just \(a,b,c,d\). The formula follows by cancelling the outer \(D_J^{-1}\) in \(L(w_p)\), then commuting \(D_\partial^{-1}\) past \(C_p\). The two factors \(D_J\) inside the operation multiplied to give the full spatial exponent. The weight in \(h\) is strictly positive for real variables. It depends on the other links and on both halves. In particular no flat background has been substituted for a conditional law.

On the cap in both variables \(a,b\), all other terms after this multiplication have magnitude at most \(e^{-c_* L}\) for all sufficiently large \(R\), for some \(c_*>0\). For clarity, another \(L(w_q)\) contributes a bounded factor \(D_\partial^{-1}\) outside the operation and inside it
\[
         e^{S_0-2L} D_\partial^2 k_J((x,z),z_-)
\]
acted on by \(C_q\), with the other side fixed. The orbit bound of §73 translates only links in \(q\). Each of the four exponents is at most \(\beta M_R\) in real part, and at least one has the stated cap deficit. Differentiation costs only powers of \(R\), and \(O(R^2)=o(L)\). For \(L(w_q)^\dagger=D_J C_q^\dagger D_J^{-1}\) the operation acts just on the temporal kernel. All four spatial exponents are outside it and unchanged. This also bounds the multiplication terms and the right side of (175), where the operation is at the fixed real \(x'\). Integration costs a bounded constant. These checks prove
\[
        \sup_{a,b\in U,\ c,d\ {\rm real}}|C_p V_R|
                                                 \le e^{-c_*L}.  \tag{179}
\]
The coefficient of this single term is one. The argument works for any orientation of \(p\). Using only one of the two opposite links would leave other faces sharing the same large terms.

### 75. Recovery twice and contradiction

**PROVED.** Use \(i,j=0,1,2,3\). Write \(w_p=\sum a_i b_j m_{ij}(c,d)\) in quaternion coordinates, including the signs for inverse links, and let
\[
   L_{ij}=K_{cd}^{-1}m_{ij} K_{cd},\qquad
   W=\sum_{ij}a_i b_j L_{ij}V_R
                  =K_{cd}^{-1} w_p K_{cd} V_R .
\]
On the real product of four spheres, \(V_R\) and every fixed number of its derivatives are bounded by \(e^{O(R^2)}=e^{o(L)}\). If just one of \(a,b\) is in \(U\), the corresponding bound is \(e^{-\gamma L}\) with some \(\gamma>0\), since the large exponent after normalization is \(L(a_0+b_0-2)\). The same bounds hold after \(L_{ij}\) by §73, including fixed derivatives. In using derivatives after a harmonic multiplier, commute real rotations with that multiplier. Thus (176), (179) imply
\[
 \begin{split}
  |\mathcal N_a\mathcal N_b W|&\le e^{-\gamma' L}
                                    &&(a,b\in U),\\
  |\mathcal N_b W|&\le e^{-\gamma' L} &&(a\in U,\ b\text{ arbitrary}).
 \end{split}                                                     \tag{180}
\]
Indeed the first term of the product formula for \(\beta^2 C_p V_R\) is \(\mathcal N_a\mathcal N_b W\). Every other term has a local divergence on at least one of the two links. That link remains in the cap even in the orbit estimate for the other. The second line follows by the same one-cap estimate. All these conclusions are uniform for real \(c,d\).

For each \(b\in U\) apply (177) in \(a\) to \(g=\mathcal N_b W\). Its low \(a\) coefficients are exponentially small. Now take each real orthonormal harmonic in this \(a\) list and pair it against \(W\) in \(a\). The resulting function of \(b\) is globally bounded by \(e^{o(L)}\), is exponentially small for \(b\in U\), and has exponentially small normal derivative there by the first recovery. Apply (177) in \(b\) and sum the polynomial number of coefficients. Decreasing constants gives
\[
    \|\operatorname{proj}_{l_a,l_b\le\delta L} W\|_{L^2(a,b)}
                                         \le e^{-\gamma'' L}.   \tag{181}
\]

We give the high-degree estimate explicitly. For \(x\in S^3\) evaluate a function at \(x\cosh s+i v\sinh s\), averaging over unit real tangent vectors \(v\) at \(x\). On degree \(l\) this average multiplies by
\[
           \frac{\sinh((l+1)s)}{(l+1)\sinh s}
                       \ \ge\ \frac{e^{ls}}{l+1},\qquad s>0 .
\]
Indeed the ordinary real average at angular radius \(\theta\) satisfies the radial sphere equation \(h''+2\cot\theta\,h'+l(l+2)h=0\) by averaging the angular Laplacian to zero, with value the given harmonic at \(\theta=0\). The solution is \(\sin((l+1)\theta)/((l+1)\sin\theta)\) times that value. Continue to \(\theta=is\). For general entire data the projection identity follows by continuing the projected real average, with no assumption of prior complex convergence of a harmonic series.

In one of \(a,b\) at a time the continued supremum of \(W\) for this average is bounded by
\[
             \exp\{L(\cosh s-1)+O_s(R^2)\}.
\]
The paired large exponents still add exactly, and rotations in \(c,d\) leave them unchanged. This quadratic cost in \(s\) at zero is important. Take a fixed small \(s>0\) with \(\cosh s-1<\delta s/2\). Projection of the average and the multiplier lower bound show that the part \(l>\delta L\) in either variable has second norm at most \(e^{-cL}\). Combining with (181) and integrating \(c,d\) gives \(\|W\|_2\le e^{-cL}\) over all four variables, with constants decreased as needed.

Since \(K_{cd}\) is bounded, \(\|w_p K_{cd} V_R\|_2\le C e^{-cL}\). The Haar probability that \(|w_p|\le\epsilon\) is at most \(C\epsilon\), since with any other three links fixed it is a coordinate of a uniform point on \(S^3\). The supremum of \(K_{cd} V_R\) is at most \(e^{o(L)}\). Splitting at \(\epsilon=e^{-cL/2}\) thus gives \(\|K_{cd} V_R\|_2\le e^{-c_1L}\) for some \(c_1>0\). Inverting on \(l_c,l_d\le R^{5/2}\) costs \(e^{O(R^{5/2}\log R)}=e^{o(L)}\) by the first term of the series for \(a_l\). The remaining degrees of \(V_R\) have second norm at most \(e^{-c_2 R^{5/2}}\) by the same complex sphere average, this time with \(s=1\). Neither \(c\) nor \(d\) occurs in a large exponent, so the continued bound for each is \(e^{O(R^2)}\). It follows that
\[
                        \|V_R\|_2\le e^{-c_3 R^{5/2}} .          \tag{182}
\]
This lower degree threshold in the last two variables avoids paying a factorial at the order \(R^3\).

The bound holds also in supremum with a decreased constant: first derivatives on the real product are bounded by \(e^{O(R^2)}\), and around a point of maximum modulus \(m\) a ball of radius \(c\min(1,m e^{-C R^2})\) has modulus at least \(m/2\). Its volume is bounded below by a fixed constant times the twelfth power of the radius. In particular at \(a=b=c=d=1\), the two large terms in the exponent cancel the normalization exactly. The remaining spatial exponent has absolute value \(O(R^2)\), so (178) gives
\[
            |h(x(R))|\le e^{-c_4 R^{5/2}}
                            \qquad \text{for every large real }R .
\]
But \(f(\zeta)=h(x(\zeta))\) is holomorphic on \(\mathbb C\setminus\{0\}\) with
\[
           |f(\zeta)|\le C\exp\{C(|\zeta|+|\zeta|^{-1})\}.
\]
Only temporal exponents depend on the twelve links inside \(h\), each linearly, and the exterior measure is fixed. Also \(f(1)>0\).

Here is the elementary contradiction for completeness. Rescale to \(f(R z)\) on \(1/2<|z|<2\), bounded by \(e^{O(R)}\). On \([1-1/32,1+1/32]\) it is at most \(e^{-c R^{5/2}}\). Interpolate at \(n=\lceil R^2\rceil\) equally spaced points there. On \(|z-1|\le 1/32\) the sum of absolute Lagrange basis values is at most \((C n)^n\) by the node spacing. The error, using the Cauchy integral on \(|z-1|=1/4\) of the function times the ratio of the two node products divided by the Cauchy denominator, is at most \(C e^{O(R)}(2/7)^n\) by the distances. This integral formula follows by the residues at the nodes and at \(z\). The function is therefore bounded by \(e^{-c'R^2}\) on that small disk. Propagate around \(|z|=1\) by finitely many overlapping disks inside the annulus, using the harmonic mean-square argument of §73 for the real and imaginary parts with the outer bound \(e^{O(R)}\). Thus \(\sup_{|\zeta|=R}|f(\zeta)|\le e^{-c''R^2}\). Each fixed Laurent coefficient is zero by integration on that circle and \(R\to\infty\). This contradicts \(f(1)>0\), ruling out (175).

### 76. What the window excludes

**PROVED.** We have contradicted the sequence giving (174), proving the first part of (165). Below energy \(e_0\) the multiplier \((1-t)^2\) is at most \(e_0(t^{-1}-t)\); above \(e_1\) the mass costs at most \(C S_c/(2\sinh e_1)\) by (171). There is no mass at \(t=0\). Choose \(e_0\) small and \(e_1\) large so both costs together are at most half the lower bound. Since \((1-t)^2\le1\), this proves the second assertion. Integrating over that interval proves (166), and splitting into real and imaginary parts gives the complex result. For the density in (111), testing all trigonometric polynomials gives the matrix lower bound almost everywhere, hence everywhere for its continuous version. Alternatively the constant-wave Fejér averages of any continuous version converge to its value at zero. No pressure differentiability or weak-coupling expansion occurs in this argument.

There is a useful formulation as a fraction at **positive delay**. On the wave define the positive measure
\[
             d\mu_n=t^{2n}(1-t^2)d\sigma_F.
\]
It is the prediction loss at step \(n\) in the time vacuum. For every fixed \(n\) its total mass is between \(c_n S_c\) and \(C S_c\) by (166), (171). At least \(c'_n>0\) of it lies in the same fixed window, hence
\[
          \frac{\mu_{n+1}(\mathbb R_+)}{\mu_n(\mathbb R_+)}
                                      \le 1-c''_n<1              \tag{183}
\]
for \(S_c>0\). Its mass through energy \(r<e_0\) is at most \((1-c'_n)\) of its total. This rules out collapse of the entire loss onto slow modes, including the previously exceptional scalar mechanism for which (111) would vanish. The constants deteriorate with \(n\). The measure has a zero at zero energy, so the argument does **not** bound the same fraction of \(t^{2n}d\sigma_F\).

**PROVED, calibration and limitation.** A free nearest-neighbor real massless scalar has equal-slice spectral law \( (2\sinh\omega)^{-1}\delta_{\omega}\) at a nonzero spatial momentum \(q\), where \(2\cosh\omega=2+4\sum_i\sin^2(q_i/2)\). This follows by substituting \(A e^{-|t|\omega}\) in the Fourier-mode inverse difference equation, with \(A\) fixed by the unit jump at time zero. A unit wave tending to zero momentum violates both the first assertion of (165) and (183), although its first-difference weight tends to one. This is the specific scalar obstruction. The Maxwell **quadratic** elementary energy contains many pairs at order-one energies even at zero total momentum. The preceding scalar check does not distinguish that quadratic energy from Wilson. A comparison on the magnetic field with one or three free colors needs a separate estimate.

### 77. A neutral magnetic wave with a positive earlier delay

**PROVED in §§78–82.** Here is a comparison on the magnetic field that uses the **full** delayed correlation, with no time difference in its denominator. It is a different observable from (155). We can allow every spatial translate of the measurement with arbitrary coefficients, including approximations to constant momentum and to the first nonconstant momentum in a growing box. The Wilson law is unchanged. Take the infinite lattice, any translation-invariant Gibbs state and \(\beta\) in any fixed compact subinterval of \((0,\infty)\). All constants below can depend on that interval and the specified two windows.

Let \(\alpha=(r,u,v)\) with positive integers \(r,u,v\), \(1/4<u/r,v/r<1/2\). Take nonzero nonnegative smooth bumps \(f,g\) with disjoint compact supports inside this open ratio square. Write \(f_\alpha=f(u/r,v/r)\), similarly for \(g\), and \(r_\alpha=r\). Let \(0\le\chi\le1\) be smooth, one on \([0,1]\), zero on \([2,\infty)\), and put \(\chi_N(\alpha)=\chi(r_\alpha/N)\). Starting at a vertex \(o\), go \(r,u,v\) steps in directions \(1,2,3\) in that order. At the end read the imaginary part of the positive \(12\)-plaquette and transport it back by the adjoint of the path product. Call this three-vector \(A_\alpha\). Reflect the entire construction by
\[
                  J(x_1,x_2,x_3)=(-x_2,-x_1,x_3)
\]
about \(o\), obtaining \(D_\alpha\). Thus the second path ends at displacement \((-u,-r,v)\) and reads a square starting in directions \(-2,-1\). The two families of paths are trees, one in each of two cones meeting at their common vertex. Put
\[
 \begin{split}
 H_{\alpha\gamma}(o)&= A_\alpha\cdot D_\gamma,\\
 F_N(o)&=\sum_{\alpha,\gamma} f_\alpha g_\gamma\chi_N(\alpha)\chi_N(\gamma)
                     (H_{\alpha\gamma}(o)-H_{\gamma\alpha}(o)),\\
 Y_N&=\sum_o b_o F_N(o),\qquad S=\sum_o|b_o|^2 .
 \end{split}                                                     \tag{184}
\]
This is the difference of two contractions of broad magnetic waves. The dot products are invariant under vertex gauges and spatial center twists. \(F_N\) is odd under \(J\), so its mean is zero. There is no temporal smearing. Let \(C_j=\langle[Y_N],T^j[Y_N]\rangle\). For every finite list \(b\), \(S>0\), and all sufficiently large \(N\),
\[
 \boxed{\quad c S\le C_2,\qquad
      \sum_{j\ge2} C_j\le C S,\qquad
              0<C_4/C_2\le1-c .\quad}                           \tag{185}
\]
Moreover \(T[Y_N]\) has a limit in the reflection space at fixed \(b\), with norm error \(\le C e^{-c N}\sqrt S\), uniformly in \(b\). There are constants \(e_0,e_1,d>0\) such that
\[
   \int_{[e_0,e_1]} t^2\,d\sigma_{Y_N}\ge d S,\qquad
   \int_{[0,r]}t^2\,d\sigma_{Y_N}\le C r S \quad(0<r\le1).        \tag{186}
\]
The intervals here are **energy** intervals. In particular, there is a fixed \(a>0\) such that for \(1\le n\le a\log N\)
\[
                   C_N/C_{2n}\le C N^{-1/2}.                    \tag{187}
\]
For a single vertex and the same unwrapped magnetic waves on one or three independent Maxwell fields, \(C_4/C_2\to1\) and \(C_N/C_{2n}\) tends to a strictly positive number uniformly for those \(n\). The comparison also works for long spatial modulations as specified in §82. Thus (185) is a strict loss between **one** and **two** steps of prediction, and (187) lets the first delay diverge. The normalization is by each field's own connected pair at that first delay.

There is a sign-free part of the conclusion. With the minus in (184) replaced by plus, or with just the first term, the first inequality of (186) still holds for arbitrary lists, including the spatial scalar wave. For a single vertex, (185)'s one- versus two-step ratio and the lower bound on \(C_2\) hold also for these choices after subtracting the mean. The time sum and (187) for all lists below use the odd choice.

### 78. Paying for a path in the actual conditional law

**PROVED.** We give details of the joint bounds used here. Conditional on all other variables, the density of a spatial link relative to Haar is proportional to the exponential of a linear form of norm at most \(6\beta\). In particular it is at least \(\epsilon=e^{-12\beta_+}>0\). A set of links with no common action face in pairs is conditionally independent. On one such link the expectation of the adjoint rotation has operator norm at most \(1-\epsilon\), by separating out Haar, whose mean rotation is zero. This also holds for inverses. Thus a path product using \(k\) such links once each and none in the terminal squares costs at most \((1-\epsilon)^k\) in conditional mean of the contraction. The other matrices have norm one. The estimate also works inside a pairing when the chosen links are absent from the second reading. Any set of \(j\) available links contains at least \(j/19\) mutually noninteracting ones by the degree bound for sharing a plaquette. This argument uses neither independent paths nor independence after conditioning on a full layer alone.

For each ordered shape pair choose a set in a longest initial straight leg of the longer branch, with its mirror as well, omitting a fixed distance from ends and using every other link inside. Near the common vertex omit enough that the two lists share no plaquette. Both possible orderings use straight links on the corresponding axes only along their own initial legs, and terminal squares are at positive height. The integration set is invariant under \(J\). The lengths available for either term are at least \(c(r_\alpha+r_\gamma)-C\). Empty sets at small radii are allowed. Replace the individual term or the difference \(H_{\alpha\gamma}-H_{\gamma\alpha}\) by its conditional mean over that set. Write \(A_i\) for these scalar means, with \(i\) recording shape and position, and \(Z_N\) for their weighted sum in (184). They are supported within radius \(C(r_\alpha+r_\gamma+1)\), time in \([-1,1]\), with
\[
            \|A_i\|_\infty\le C e^{-c(r_\alpha+r_\gamma)} .
                                                                  \tag{188}
\]
For the difference they are odd under the same mirror about their own vertices. For any choices at the two ends, at time displacement \(j\ge2\) the ordinary pairing of the original sums equals that of the sums of the means. Indeed in each pair neither reading nor its replacement uses the other's private links. Successive exact integrations suffice. This also holds at zero or unit time displacement when the two supports with collars are spatially disjoint.

For clarity, the summation input is the reflection estimate (56). We recall its proof and the dependence needed here. For radius \(d\ge1\), an array of translates at unit spacings of functions odd about their own common type of coordinate or diagonal mirror has ordinary second norm squared bounded by
\[
                   C(1+d)^4\sum_i\|G_i\|_2^2                    \tag{189}
\]
with one function per location, on spacetime or a spatial subgrid. Use a grid with steps \(m\) comparable to \(20(d+1)\) and split into \(O(m^4)\) cosets. A diagonal basis uses the two integral perpendicular diagonals, of index two, and the step can be taken even. For layer sums \(H_k\) at normal step \(v\) moved back to the mirror, \(-\langle H,U_{jv}K\rangle\) for \(j\ge1\) is a positive form on these odd functions by reflection at the midpoint. For a single \(H\), twice the sum of these forms on \(H,H\) is at most \(\|H\|^2\) by taking squared norms of normalized long sums and increasing the triangular weights. Cauchy–Schwarz for each form thus bounds the squared norm of the layer sum by \(2\sum_k\|H_k\|^2\). Each layer has \(\|(1-U_v)^3 H_k\|^2\ge8\|H_k\|^2\), since the one-step correlation is nonpositive and the cube is convex on nonnegative numbers. For two terms tangentially separated by \(D\gg |v|+d\), transferring in a largest coordinate bounds the pairing with all six differences by
\(C(|v|/D)^6\|G_i\|\|G_j\|\).
Indeed in the joint normal transfer and tangential translations the estimate (54) of §28 is \(|1-e^{ip_k}|\le(1-t)/\sqrt t\), obtained there by comparing the two diagonal reflections with coordinate transfer. For \(t\ge1/2\) telescope the steps of each difference and bound by \(C|v|(1-t)\) after extracting negative powers; at least \(D-2d-6|v|\) transfer steps remain. For \(t<1/2\) use the expanded differences and the remaining exponential. Maximization gives the stated power, summable on the grid. Bounded scaled separations cost Cauchy–Schwarz. This proves the grid estimate, then (189) by Cauchy–Schwarz over cosets. This use of (54) is only for the full infinite translation-invariant law of §28 with both kinds of mirror. In addition, \((1-U_{\hat 0})G_i\) for **arbitrary** \(G_i\) obeys (189) with the \(G_i\) norms. Split into time-odd and time-even parts. For odd use the estimate twice, and for even the difference is odd at a halfway plane. The same proof works there.

Apply (189) at fixed shape and then the triangle inequality, using (188) and the \(O(r^2)\) offsets of radius \(r\). For the odd choice,
\[
       \|Z_N\|\le C\sqrt S,\qquad
       \Big\|\sum_j d_j U_{j\hat0} Z_N\Big\|^2
                                      \le C S\sum |d_j|^2 .
\]
The same bounds with an additional factor \(C e^{-c m}\) in norm hold if one radius is restricted to be at least \(m\). For either sign or one term we have \(\|(1-U_{\hat0})Z_N\|\le C\sqrt S\) and the corresponding tail bound. For a single vertex \(\|Z_N\|\le C|b_o|\) without a sign, by (188) alone.

For the odd choice take \(d_j\) to be the normalized indicator of a long list of consecutive even times. All nonzero lags are \(C_{2k}\ge0\). Increasing the triangular weights and using monotonicity proves the time sum in (185). For the asserted convergence use \(\|T[Y_N-Y_M]\|^2=\|Z_N-Z_M\|^2\) and the restriction to \(r\ge\min(N,M)\). Finally, for all the choices,
\[
         \int t^2(1-t)\,d\sigma_{Y_N}=C_2-C_3
                    \le \tfrac52\|(1-U_{\hat0})Z_N\|^2\le C S .  \tag{190}
\]
Indeed \(C_2-C_3\) is the difference of the second and third ordinary correlations of \(Z_N\). Take real parts and use \(\cos(2\theta)-\cos(3\theta)\le5(1-\cos\theta)\) by the sine quotient in the unitary translation measure.

### 79. A lower bound that distinguishes the two ends and the turn

**PROVED.** Let \(P_m\) denote the sum in \(Y_N\) restricted to \(m\le r_\alpha,r_\gamma\le 2m\) with both cutoffs set to one. We will use it with \(2m\le N\). It is a polynomial. With any of the three choices of sign or terms,
\[
     \langle[P_m],(1-T)[P_m]\rangle
          =\tfrac12\mathbb E|P_m(0)-P_m(1)|^2
                                        \ge c m^6 S              \tag{191}
\]
for all large \(m\). The labels 0,1 on the right are time layers. In particular this bound allows complete overlap of the sets of translated cones.

Expand the two terms of each difference into individual paths. Each connects \(X=o+(r,u,v)\) to \(Y=o+(-u',-r',v')\). The positive terminal square starts at \(X\), the other at \(Y\) and extends in the two negative directions. The endpoints can be recovered from the two unoriented squares, since both horizontal coordinates of the first are larger by order \(m\). The intervening adjoint transport is unchanged by arbitrary center signs on the links. The remaining sign dependence is exactly the product of signs of the eight terminal links. For fixed \(X,Y,o\) there is just one term after collecting coefficients. In particular the two orders in the difference have disjoint coefficient supports because \(f\) and \(g\) do. Write \(G_{X,Y}\) for the sum over vertices with these fixed ends, including weights.

First,
\[
       \mathbb E|P_m(0)-P_m(1)|^2
                               \ge c\sum_{X,Y}\mathbb E |G_{X,Y}|^2.
                                                                  \tag{192}
\]
To prove it select terminal squares at time zero so that no action plaquette meets links from two selected squares. We can randomize the selection so each separated pair of interest is included with probability at least a fixed positive constant. For example mark each candidate independently with probability \(1/2\) and keep a mark only if no neighbor in this bounded-degree conflict graph is marked. The terminal pairs are nonconflicting at large \(m\). Fix the selection. Condition on all links except the selected signs, keeping representatives modulo sign even there. The sign groups of four per square are independent with densities \(d_i\) relative to the uniform sign law bounded above and below by positive constants, by bounded incidence in the original action. For each group let \(q_i\) be the product of its four signs divided by \(d_i\). It has conditional mean zero and bounded second norm. Products \(q_i q_j\) are mutually orthogonal for distinct unordered pairs. Pairing the time difference with \(q_i q_j\) extracts exactly the corresponding coefficient on these two squares, up to the fixed signs of the representatives. No other term can use all eight signs, since transport is adjoint and the two terminal squares are far apart. The time-one term uses none. The squared modulus extracted is \(|G_{X,Y}|^2\), independent of the selected signs. Conditional Bessel, then averaging the selection, proves (192).

Second, for fixed ends the intervening paths cannot erase the coefficient norm. At each possible common vertex \(o\) select the two links there along \(+1\) and \(-2\). The path from \(X\) to \(Y\), traversed in that order, has horizontal segments
\[
                         -2,\quad -1,\quad -2,\quad -1
\]
between a descent and an ascent in direction 3. All four horizontal lengths are positive. This is a simple path, and its **only** turn from \(-1\) to \(-2\) is at \(o\). A different such path with these ends cannot contain both of the selected links at \(o\). If it did, simplicity and monotonicity force the indicated consecutive turn. Neither terminal square can meet the selected links at any possible vertex, by the distances from the ends.

Color the vertices in a bounded number of colors so the two-link groups in one color are disjoint with no common action face across groups. Condition on everything else in the field. The group laws are independent with uniform-relative densities bounded below against two-link Haar. In each group take its conditional projection \(Q_o\) onto the orthogonal complement of the closed span of functions missing either one of the two links, with arbitrary coefficients on the other groups. These projections commute by the product law. On \(G_{X,Y}\), \(Q_o\) kills every summand but the one for \(o\). Thus \(Q_o Q_{o'}G_{X,Y}=0\) for distinct vertices of this color, even when a single link from one group occurs in the other path. Consequently \(\sum_o\|Q_o G_{X,Y}\|^2\le\|G_{X,Y}\|^2\) in this color by orthogonality and projection.

If the coefficient of this path is \(a_{X,Y,o}\), its squared distance from the missing-link span in the group is at least
\[
             c\, |a_{X,Y,o}|^2
                 |\operatorname{Im}P_X|^2|\operatorname{Im}P_Y|^2/3 .
\]
Compare to product Haar in the least-squares infimum. The contraction averages to zero on each link separately, and the mean square of a dot product with a uniformly rotated vector is the product of squared lengths divided by three, by rotational invariance. All other path matrices are orthogonal. The expectation of the two squared magnetic lengths has a positive lower bound by leaving a private link in each terminal square and comparing their conditional densities with Haar. Sum the color bounds, then use (192). The sum of squared coefficients is bounded below by \(c m^6 S\), since each of the two windows contains at least \(c m^3\) triples of weight bounded below, by counting integer points in subrectangles of the ratio square over the specified radial interval. This proves (191).

### 80. Overlap with the full wave

**PROVED.** We claim that uniformly in \(N\ge2m\),
\[
     \big|\langle[P_m],(1-T)[Y_N-P_m]\rangle\big|
                                             \le C m^5 S .       \tag{193}
\]
A volume bound on the number of omitted paths would lose this estimate. We give the counting and the long-distance cancellation.

First subtract the corresponding pairing of the replacements (188), using \(1-U_{\hat0}\) in the ordinary field. Both replacements are time-reflection even since integration of a spatial link set given the rest treats the two temporal staples symmetrically. Hence this pairing is half the ordinary inner product of their time differences, by time reflection. Its cost is at most \(C e^{-c m} S\) by (189), including for the unsigned choices. Far pairs in the remaining difference are zero by exact integration. For a left shape of radii in \([m,2m]\) and a right shape of maximum radius \(k\), the relative vertex displacement therefore has norm at most \(C(m+k)\) in the remaining sum. The terms of the subtracted replacement pairing on this near set are exponentially small in \(m+k\) by (188). So are all original lag-one pairs there, by integrating a long initial segment of the longer of the two paths; the other time layer contains none of these links. These estimates sum with only a polynomial factor in \(m+k\), using \(\sum_o|b_o b_{o+z}|\le S\) for each displacement.

At lag zero let \(j\) be the cardinality of the symmetric difference of the two undirected path edge sets, excluding the terminal squares from the definition of a path. Of the edges in this difference at most 16 lie in the four terminal squares. At least half of the rest belong exclusively to the same one of the paths. Integrating a noninteracting sublist as in §78 bounds the pair by \(C e^{-c j}\). If \(k\) is greater than a large constant times \(m\), the difference in lengths already gives \(j\ge c k\). If \(k=O(m)\) and \(j\ge c_0 m\), again the polynomial number of possibilities is harmless. Take \(c_0\) sufficiently small, for instance \(1/100\).

For \(j<c_0m\) the two first endpoints must be within \(j\) steps of each other, and likewise the two second endpoints. Indeed the odd-degree vertices of the symmetric difference are the endpoint lists modulo two. Each component has an even number of such vertices, and an endpoint paired to a coincident one costs zero. The two left endpoints are much farther than \(j\) apart. The matching cannot reverse the order since both horizontal coordinates decrease by more than \(m\) in total on the left and decrease also on the right. To see that the vertices themselves are close, project the horizontal portions onto the first two coordinates. The projected paths are monotone, of four segments in the same order, and the projected edge difference has size at most \(j\). The left two segments in direction 1 are on distinct rows separated by at least \(m\), each of length at least \(m/4\). Each must share an edge with a right segment on its row. The rows therefore agree in order. The identical argument for the two columns in direction 2 shows that they agree as well. The vertex is the intersection of the first direction-1 row and the second direction-2 column in traversal order. Its height agrees too because there is a shared actual horizontal edge. Thus the vertices coincide. In particular the integer shape parameters differ by at most \(C j\) in each coordinate. This proof works on either expanded order of the two terms.

For a fixed left path there are now at most \(C(1+j)^C\) right paths and displacements at this difference. To be outside the left radial square at least one of the two left radii must be within \(C(j+1)\) of \(m\) or \(2m\). This costs at most \(C(1+j)m^5\) left shapes rather than order \(m^6\). Sum with \(C e^{-c j}\) and use the displacement bound for \(b\). The fixed number of branch orders changes only the constant. This proves (193), with no assumption on the phases of the coefficient list.

### 81. Moving the normalization strictly away from the original slice

**PROVED.** Fix \(m\) large enough that the bound in (193) is at most half of (191). All size constants from now on may depend on this one fixed \(m\). We have
\[
       c m^6 S\le |\langle[P_m],(1-T)[Y_N]\rangle|
        \le
        \Big(\int (1-t)t^{-2}d\sigma_{P_m}\Big)^{1/2}
        \Big(\int (1-t)t^2 d\sigma_{Y_N}\Big)^{1/2}.
\]
There is no mass at zero transfer for the finite polynomials. The first factor is at most \(C_m\sqrt S\) by (171), since \((1-t)t^{-2}\le t^{-2}-t^2\); expand real and imaginary parts. The local template for \(P_m\) has fixed support and finite degree. This is the use of the inverse step on **the test wave only**. It gives a positive lower bound \(cS\) in (190), independent of \(N\) and \(b\).

In fact restrict the overlap to \(t<1/2\). On \(t\ge1/2\) its first factor is at most \(C e^{-c m}\sqrt S\) by \((1-t)t^{-2}\le16(1-t)t^2\) and the tail version of (190) on \(P_m\). The second factor on the entire spectrum is at most \(C\sqrt S\) by (190). Choosing the fixed \(m\) sufficiently large from the start, at least half the lower bound on the absolute overlap remains on \(t<1/2\). Thus \(\int_{t<1/2}(1-t)t^2d\sigma_{Y_N}\ge c_m S\) for all signs.

To put some of this mass in a fixed window we need the tail at \(t\) near zero. A uniform bound on the unweighted variance of \(Y_N\) has not been assumed. For a fixed large \(K_0\) let \(Y_{K_0}\) have its own smooth cutoff as in (184); this subscript is a radius. For \(N\ge K_0\) the norm of \(T(1-T)^{1/2}[Y_N-Y_{K_0}]\) is at most \(C e^{-cK_0}\sqrt S\) by the tail version of (190). For the fixed polynomial wave \(Y_{K_0}\), (171) gives \(\int (1-t)d\sigma_{Y_{K_0}}\le C_{K_0} S\). Hence the part of the norm below transfer \(\eta\) costs at most \(C e^{-cK_0}\sqrt S+C_{K_0}^{1/2}\eta\sqrt S\). Choose \(K_0\) large, then \(\eta>0\) small. This proves the first inequality in (186), even with \(e_0=\log 2\), for all the choices. Centering only affects \(t=1\).


For the odd combination the time sum gives \(\int t^2/(1-t)\,d\sigma_{Y_N}\le C S\) by monotone convergence, excluding mass at \(t=1\). This gives the second inequality of (186). The window and \(C_2\le C S\) bound \(C_4/C_2\) above by \(1-d(1-e^{-2e_0})/C\) and below by a positive constant. This also works for a single centered vertex of either other choice by the one-vertex bound of §78. For the odd wave, monotonicity yields \(C_N\le C S/(N-1)\), whereas \(C_{2n}\ge d e^{-2(n-1)e_1} S\); take \(a\le1/(4e_1)\). This finishes (185)–(187). More generally the \(C_{2n+2}/C_{2n}\) ratio at any fixed positive \(n\) has a strict uniform loss with a constant depending on \(n\).

### 82. Comparison on light, with the first normalization delayed

**PROVED.** Use the linear curl in place of imaginary holonomy, and the ordinary adjoint transport of an abelian field, which is identity. Use one Maxwell field or three independent equal copies with the same dot products. In each color write \(B\) for the positive \(12\)-curl, with Fourier pairing at lag \(j\)
\[
 u(q)e^{-j\omega(q)},\quad
 u(q)=\frac{|e^{iq_1}-1|^2+|e^{iq_2}-1|^2}{2\beta\sinh\omega(q)},
 \qquad
 2\cosh\omega(q)=2+\sum_{i=1}^3 |e^{iq_i}-1|^2 .
\]
One may add the squared divergence to the free precision, since the curl vanishes on gradients. The componentwise inverse in space Fourier variables solves the scalar difference equation of §76 with an extra \(1/\beta\); the two curl factors give the numerator. At zero use the continuous value \(u(0)=0\). Reflection of the square used in (184) gives minus the positive curl based at \(J\alpha-e_1-e_2\). The shift matters at finite \(N\) and does not change the limiting multipliers.

Define compactly supported functions on \(\mathbb R^3\)
\[
    f^+(x)=\chi(x_1) f(x_2/x_1,x_3/x_1)\quad (x_1>0),
    \qquad f^-(x)=f^+(Jx)
\]
with zero elsewhere for \(f^+\), and use the analogous \(g^\pm\). The symmetric ordered-pair kernel in the continuum is the symmetrization in \(x,y\) of
\[
            - f^+(x) g^-(y)+g^+(x) f^-(y) .
\]
Call it \(Q(x,y)\), using the average in the symmetrization. It is nonzero by the disjoint ratio supports and opposite cones. Let \(Q_N\) denote the discrete coefficient array from the same formula, evaluated at lattice coordinates divided by \(N\) and with the stated shift on the negative cone. In particular (184) on light at zero vertex is \(\sum Q_N(x,y)B_x B_y\) summed over colors. The centered pair with \(k\) colors, \(k=1,3\), is
\[
  2k\iint_{\mathbb T^3\times\mathbb T^3}
      |\widehat b(q+p)|^2\,|\widehat Q_N(q,p)|^2\,
         u(q)u(p)e^{-j(\omega(q)+\omega(p))}
                         \frac{d^3q\,d^3p}{(2\pi)^6}.            \tag{194}
\]
Here hats sum with phase \(e^{iq\cdot x}\), or integrate with that phase in the continuum. Expanding the fourth Gaussian moment by the exponential generating function gives the two cross pairings, equal after symmetrization. The within-layer pairing is removed by centering. This calculation includes correlations between the two waves in the same color.

For a single vertex \(b_0=1\), at \(j/N\to s\ge0\) expression (194) divided by \(N^4\) tends to
\[
        2k\iint |\widehat Q(v,w)|^2 U(v)U(w)e^{-s(|v|+|w|)}
                                     \frac{d^3v\,d^3w}{(2\pi)^6},
 \quad U(v)=\frac{v_1^2+v_2^2}{2\beta |v|}.                     \tag{195}
\]
It is strictly positive, since the multiplier is positive almost everywhere and \(Q\ne0\). For \(b_o=N^{-3/2}\varphi(o/N)\), with any nonzero smooth compactly supported \(\varphi\), divide instead by \(N^7\) and insert the factor \(|\widehat\varphi(v+w)|^2\) in (195). This remains strictly positive: there is an open set of sums where the factor is positive, and the entire transform of a nonzero compactly supported \(Q\) cannot vanish on an open set. These lists include real broad packets and modulations of any fixed scaled frequency, by multiplying \(\varphi\) by the desired complex sinusoid.

Here are uniform tail details, since the cone fields can have direction-dependent values at the common vertex. For any one sampled lobe let \(h_N(v)\) be its Fourier sum at \(v/N\) divided by \(N^3\), on the rescaled principal cube. It converges locally uniformly to the transform of the corresponding continuum lobe, by Riemann sums away from the origin and the bounded small-volume remainder. Each coordinate difference of the samples is at most \(C/(1+|x|)\) on a ball of radius \(C N\), including the translated boundary, by the smooth angular cutoff and the radial cutoff. Thus the sum of squares of differences is \(O(N)\), and the sum of absolute differences is \(O(N^2)\). By Parseval and \(|e^{iq_i}-1|\ge2|q_i|/\pi\),
\[
     \int (1+|v|^2)|h_N(v)|^2\,d^3v\le C,\qquad
                   |h_N(v)|\le C/(1+|v|).
\]
Consequently the tail of \(\int |v|\,|h_N(v)|^2\) beyond radius \(R\) is \(O(1/R)\). The scaled two-variable transform is a sum of four products of such functions; \(N u(v/N)\le C|v|\) and the scaled envelope transform is bounded. This proves (195) and its packet version by truncation. In particular \(C_4/C_2\to1\), and \(C_N/C_{2n}\) tends to the positive quotient for \(s=1,0\) even for \(n=o(N)\), inclusive of (187)'s range. For the other two sign choices the same argument uses a nonzero symmetric kernel as well.

**The constant mode and the first nonconstant mode.** There is also a literal density comparison on light. Choose the two ratio boxes so that the \(u/r\) intervals are disjoint with the first strictly to the left. At total spatial momentum \(\kappa/N\) the density from (194), divided by \(N^7\), tends to
\[
         2k\int|\widehat Q(v,\kappa-v)|^2 U(v)U(\kappa-v)
                       e^{-s(|v|+|\kappa-v|)}\frac{d^3v}{(2\pi)^3}.
                                                                  \tag{196}
\]
For fixed \(\kappa\) the principal representative of the other rescaled argument has length between \(|v|-|\kappa|\) and \(|v|+|\kappa|\), by torus distance. Use the pointwise decay on one lobe and the integrated bound on the other to make the tails uniform. The limit is continuous in \(\kappa\) near zero. At \(\kappa=0\) the transform in (196) is nonzero. In fact it is the transform of the signed difference-coordinate marginal of \(Q\). For the positive-to-negative order, \(x-y\) has both horizontal coordinates positive. The reversed order is supported on their negatives. In the positive quadrant the integral of \((x_1-y_1)-(x_2-y_2)\) against the marginal is nonzero. To see this, the two terms have equal unsigned mass. Under the normalized first term the mean is the difference of the means of \(r-u\) for the \(f\) and \(g\) lobes. Their radial laws are identical, proportional to \(r^2\chi(r)dr\), and independent of the two ratios. Thus the two means differ by the strict ordering of \(u/r\). Under the second term the sign of that difference reverses. This proves nonvanishing, and (196) is strictly positive at zero and for all sufficiently small fixed \(|\kappa|\). In particular take \(\kappa=2\pi e_1/D\) for fixed sufficiently large \(D\), the first nonconstant frequency of a box of side \(DN\).

One can realize these density tests by finite lists on the infinite field: at each \(N\) take the desired sinusoid on successively larger cubes with unit squared coefficient sum. Its Fourier square is the product of normalized squared geometric sums, with unit integral and mass outside any fixed neighborhood tending to zero by the geometric sum bound. The light densities are continuous at fixed \(N\) by (194). Choose the cube large enough to approximate the finitely many positive light pairs in question with relative error \(o(1)\). The Wilson bounds were uniform in the list; they do not require a choice of a version of a Wilson density at an isolated momentum. This last comparison uses a frequency specified by a box, not a claim about periodic boundary conditions for the Wilson law in (184).

**What is being measured.** The first normalization in (185) has removed the large equal-time noise of paths throughout the cones. At positive delay the Wilson preparation is approximated exponentially well by the part near the common vertex, even for a coherent sum over vertices. On the linear fields all lengths continue to contribute, and the normalized preparation lies on the long scale. This is a mechanism in a specified transported magnetic channel. It says nothing about replacing all transports by a dynamically chosen optimal frame. A small contribution from low energies is still allowed, and the ordered cone geometry is part of the test.

### 83. A much later first normalization

**PROVED in §§83–85.** For **one vertex** of the odd reading (184) the earlier time in (187) can be increased to any \(n\ge1\) with \(n\log(2+n)=o(N)\). More precisely, with \(C_j=C_j(F_N(0))\), for all \(N\) sufficiently large, every integer \(n\ge1\), and \(s\ge1\) an integer,
\[
 \boxed{\quad
 \frac{C_{2n+s}}{C_{2n}}\le C\min\!\left(1,\frac{n\log(2+n)}s\right),\qquad
 \frac{\displaystyle\int_{[0,h]} t^{2n}\,d\sigma_{F_N}}
      {C_{2n}}\le C\min(1,n\log(2+n)h) .
 \quad}                                                         \tag{197}
\]
The second interval is in energy. For example \(n=\lfloor N/\log^2 N\rfloor\) gives a vanishing ratio at later separation \(N\), where the same ratio in (195) tends to a strictly positive constant. There is no new change of the measurement as \(n\) varies. The first delay on each side can be much larger than the radius needed for a fixed-error approximation at delay one.

**Why a temporal polynomial.** At spatial displacement \(r(1,1,0)\) the odd reflection makes the time-frequency measure negative once supports are separated. Its Fourier coefficient at \(2n\) has a cosine that changes sign already at order \(1/n\). Paying for that bad part using spatial transfer alone costs \(e^{-cr/n}\). This has to beat a possibly exponentially small \(C_{2n}\). We will change the cosine to a polynomial in time shifts that has nonnegative real part over a fixed arc, while on the physical transfer spectrum it stays between zero and a constant times \(t^{2n}\). This permits a spatial cost \(e^{-cr}\) at the price of a factor \(e^{C n\log(2+n)}\).

**PROVED, polynomial.** There are absolute constants and a real polynomial \(G_n(z)\), divisible by \(z^{2n}\), such that
\[
 \begin{split}
  0\le G_n(t)&\le C t^{2n}\quad(0\le t\le1),&
       G_n(e^{-E})&\ge c\quad(0\le E\le c_0/n),\\
  \operatorname{Re}G_n(e^{i\theta})&\ge0\quad(|\theta|\le\pi/3),&
   \sup_{|z|=1}|G_n(z)|&\le\exp(C n\log(2+n)).
 \end{split}                                                     \tag{198}
\]
Here is a construction with no fitted data. Put \(w=4z/(1+z)^2\), take \(\delta=2^{-j}\) for \(1\le j\le J=\lceil\log_2(2n)\rceil\), and use the degree \(k=10n\) Chebyshev polynomial \(T_k^{\rm ch}\), defined by \(T_k^{\rm ch}(\cos\theta)=\cos(k\theta)\). Form
\[
   G^{\circ}(z)=w^{2n}
       \prod_\delta
      \left\{\frac{T_k^{\rm ch}(2w/(1-\delta^2)-1)}
                    {T_k^{\rm ch}(2/(1-\delta^2)-1)}\right\}^{\!2}.
                                                                  \tag{199}
\]
For \(0<t\le1\) put \(y=(1-t)/(1+t)\), so \(w=1-y^2\), \(w/t=(1+y)^2\). On \(0\le w\le1\) each squared factor is at most one by the cosine formula on \([-1,1]\) and the increasing hyperbolic cosine beyond one. If \(y\ge\delta\) the numerator has modulus at most one, and the denominator is \(\cosh(2k\,\operatorname{artanh}\delta)\ge e^{2k\delta}/2\). For \(y\ge2^{-J}\) some \(\delta\in[y/2,y]\) is available, and this single factor offsets \((1+y)^{4n}\le e^{4n y}\). At smaller \(y\), \(4ny\le2\). Thus \(0\le G^\circ(t)/t^{2n}\le C\), also by continuity at zero. At \(E\le c_0/n\) take \(c_0\) small so \(y\le\delta/2\) for all factors. On \(1-y^2\le w\le1\) the hyperbolic argument \(\operatorname{arcosh}(2w/(1-\delta^2)-1)\) has derivative at most \(C/\delta\) by differentiation. The total loss in log of the product is at most \(C k y^2\sum_\delta \delta^{-1}\le C n^2 y^2\), and \(w^{2n}\) is bounded below. On the arc, \(w=\sec^2(\theta/2)\ge1\), so \(G^\circ\) is real and at least one there.

To obtain a polynomial, expand \(G^\circ(z)/z^{2n}\) about 1. On \(|1-z|\le3/2\) the denominator \(1+z\) is bounded away from zero. After the removable division, the supremum is at most \(e^{C nJ}\) by the recurrence \(T_{l+1}^{\rm ch}=2x T_l^{\rm ch}-T_{l-1}^{\rm ch}\) on a bounded set. On \(|1-z|\le1\), truncation at a sufficiently large absolute multiple of \(nJ\) costs at most \(1/8\) by Cauchy's coefficient bound. Add \(1/8\) to the real Taylor polynomial and multiply back by \(z^{2n}\). This preserves the real lower bounds, costs at most \(1/4\) on the arc, and on the whole unit circle the Taylor sum costs at most \(e^{C' nJ}\) since \(|1-z|\le2\). This proves (198).

### 84. The sign at a separated spatial mirror, including the frequency cutoff

**PROVED.** Write \(v=(1,1,0)\), \(U\) for translation by \(v\). Let \(F\) be any real time-slice reading supported within spatial radius \(d\) of the origin, odd under \(J\). For \(r\ge C_0(d+1)\), use the ordinary time-translation Fourier measure of the cross pairing
\[
    \mathbb E[F\, U^r U_{j\hat0}F]=-\int e^{ij\theta}\,d\nu_r(\theta)
                                    \quad (j\in\mathbb Z).
\]
It has the indicated **minus** sign with \(\nu_r\) a positive measure. In fact for any polynomial of time shifts applied to \(F\), reflection across \(x_1+x_2=r\) takes that polynomial of readings to its negative translated by \(r v\), because the mirror is translation by \(r v\) after \(J\). The supports lie on the required side. Thus the negative pairing against every squared modulus is nonnegative and determines a positive measure, by polynomial approximation. Its mass is at most \(\|F\|_2^2\).

Also
\[
             \nu_r\{|\theta|>\pi/3\}
                         \le e^{-c r}\|F\|_2^2 .                \tag{200}
\]
Use **coordinate 1** now as transfer, with coordinate 2 and time tangential. The two endpoint classes are a reflected, moved copy of the first reading and a moved copy of the second, with at least \(r-2d-2\) unoccupied steps between them. They have class norms at most \(\|F\|_2\). Their joint spectral pairing, including the coordinate-2 phase of modulus one, gives precisely the same signed measure on time frequencies by all its integer moments. In (54) the time frequency is tangential, so at \(|\theta|>\pi/3\) the positive transfer is at most a fixed number below one (zero transfer is harmless). Spectral Cauchy–Schwarz proves (200). This checks the cutoff without assuming a dispersion inequality between a diagonal normal and the time direction.

Consequently
\[
  \operatorname{Re}\langle[F],G_n(T)U^r[F]\rangle
                  \le e^{C n\log(2+n)-c r}\|F\|_2^2 .           \tag{201}
\]
Indeed every nonnegative time moment is its ordinary pair. Use (198) on the arc against the negative measure and (200) elsewhere. The upper bound requires no lower estimate on the raw covariance at this displacement.

### 85. A bound in units of the actual delayed pair

**PROVED.** Take \(F=F_N(0)\), \(A_n=C_{2n}\) in (197) and write
\(H_n(r)=\langle[F],G_n(T)U^r[F]\rangle\). For all \(r\), \(|H_n(r)|\le C A_n\) since \(G_n(T)\ge0\) commutes with translations and is bounded by \(C T^{2n}\). From the first part of (186), \(A_n\ge d e^{-2(n-1)e_1}\). We claim
\[
        \sum_{r\in\mathbb Z}\big(\operatorname{Re}H_n(r)\big)_+
                               \le C n\log(2+n) A_n .           \tag{202}
\]
This is a bound on the positive parts, not on a presumed sign of the Fourier coefficients at small \(r\). For large positive \(r\) truncate the two cones to radius parameter \(K=\min(N,\lfloor c_1 r\rfloor)\), \(c_1\) sufficiently small for (201). The truncated reading is odd and has ordinary norm at most \(C(1+K)^6\) by counting. The change in \(H_n(r)\) is zero if \(K=N\), and otherwise is at most \(C e^{-c_2 r}\) by (198), the bound on \(T[F]\) and the convergence estimate of §78. Namely factor \(G_n(T)=T\, [G_n(T)/T^2]\,T\) with a uniformly bounded middle multiplier since \(n\ge1\). By (201) the positive part is therefore at most \(C e^{C n\log(2+n)-c_3 r}\), absorbing a polynomial in \(r\). The same bound holds for negative \(r\) by adjunction. Sum outside a sufficiently large multiple of \(n\log(2+n)\) and use the lower bound on \(A_n\) to absorb the tail. Inside, the direct \(C A_n\) bound proves (202).

On the positive joint measure of time transfer and spatial translations for \([F]\), multiply by \(G_n(t)\) and write \(\theta=p_1+p_2\) modulo \(2\pi\). The resulting positive measure has Fourier coefficients \(H_n(r)\). For integer \(l\ge1\) its integral against
\[
            l^{-1}\left|\sum_{j=0}^{l-1}e^{ij\theta}\right|^2
\]
is bounded by (202), since the coefficients of that kernel are real in \([0,1]\). The kernel is at least \(c l\) for \(|\theta|\le1/l\) by the sine formula. For \(0<h\le c_0/n\) and energy \(E\le h\), (54) gives \(|\theta|\le C h\), and \(G_n(t)\ge c\). Take \(l\) comparable to \(1/h\) with a sufficiently small constant (decrease \(c_0\) if needed). This bounds the mass through \(h\) by \(C h n\log(2+n) A_n\), even before multiplying by \(t^{2n}\). Larger \(h\) use the total delayed mass with an enlarged constant. Integrate the resulting bound against \(s e^{-s h}dh\) to obtain the correlation ratio in (197). This proves the claim.

**Scope.** The only lower normalization needed in this last argument is exponential in the earlier time, obtained for the full family in §81. The spatial diameter of the original reading may be much greater than the separation at which (201) was used. The replacement after one time step handles that issue. A large even component or a translate sum whose centers extend a long distance across the mirror need not have the sign or the small-support approximation used in (202). We have not used (197) for such arrays.

### 86. Keeping the delayed comparison at logarithmic bare coupling

**PROVED in §§86–88.** The constants obtained just by using independent signs in §79 would be poor when \(\beta\) grows. There is an alternative to asking that a specific link sign have appreciable probability. Use the angular degree of the same link, including the even degrees of all the transporters passing through it.

In this section take \(\beta\ge1,\ B=1+\beta\). Letters \(C,D\) in polynomial upper bounds can be increased a finite number of times, and are independent of the coupling, wave, scale and Gibbs state. There are fixed finite constants \(C,D\) for which, for \(N\ge C B^D\), all the **odd** waves of (184) satisfy
\[
     e^{-C B^D} S\le C_2\le C B^D S,\qquad
     \sum_{j\ge2} C_j\le C B^D S,\qquad
     C_{2n}\ge e^{-C n B^D} S\quad(n\ge1).
                                                                  \tag{203}
\]
For a single vertex the factor \(n\log(2+n)\) in each right hand side of (197) can be replaced by
\[
                           C B^D n\log(2+n).
                                                                  \tag{204}
\]
The same is true for arbitrary finite lists of vertices in the **whole plane** \(o_1+o_2=0\), without a restriction in its two tangential coordinates. More generally in a slab \(|o_1+o_2|\le W_0\), for coefficients invariant under \(J\), use \(C(W_0+B^D n\log(2+n))\). Thus for every fixed \(A\), at \(1\le\beta\le A\log N\), with \(n=\lfloor N^\alpha\rfloor\), \(0<\alpha<1\), the normalized pair at separation \(N\) is at most
\[
       C_A\left\{W_0/N+N^{\alpha-1}(1+\log N)^{D+1}\right\}
                                                                  \tag{205}
\]
for all sufficiently large \(N\). A single vertex or transverse weights as in §88 give a positive limiting ratio on light. The estimate uses the true one-step time transfer. It does not set the physical lattice spacing as a function of \(\beta\).

**Uniform polynomial comparison on a fixed number of links.** On \(s_0\) links with \(s_0\) bounded by a fixed constant, conditional on every other variable, let \(\rho\) be the density relative to product Haar. For fixed individual degree \(d_0\) and polynomials \(P\) in these links we have
\[
    c B^{-C}\|P\|_{\rm Haar}^2
          \le\int |P|^2\rho
          \le C\|P\|_{\rm Haar}^2 .                             \tag{206}
\]
Constants here may depend on \(s_0,d_0\). The upper estimate follows by equivalence of supremum and second norms in the fixed finite space. The log density has Lipschitz bound \(C B\) by bounded incidence. In a ball of radius \(1/B\) about a maximum the density is at least \(e^{-C}\), since the maximum is at least one. Join the maximum to any prescribed tuple of unit quaternions along great circles with \(s_0\) independent angular parameters, each final angle at most \(\pi\). The restriction is a trigonometric polynomial of degree at most \(d_0\) in each angle. In each variable interpolate after multiplying by \(e^{i d_0 u}\) at \(2d_0+1\) equally spaced angles in \([0,c/B]\) (one node for degree zero). The distances of the nodes on the unit circle are at least \(c'/B\). Lagrange interpolation bounds the global supremum by \(C B^C\) times the supremum on the half-radius ball, choosing the small constant for this fixed \(s_0\). The global gradient is at most a fixed multiple of the global supremum by finite dimensionality. Thus on a ball of radius \(c B^{-C'}\) inside the original ball the modulus is at least \(c B^{-C}\|P\|_\infty\). Product Haar volume there is bounded below by another inverse power of \(B\), from the ordinary sphere volume element. This proves (206).

For example for a unit real three-vector \(a\) the minimizing constant in the squared error of \(\operatorname{Ad}(x)a\) gives
\[
     1-|\mathbb E_\rho\operatorname{Ad}(x)a|^2\ge c B^{-C}.
\]
Apply (206) to the three coordinate errors, minimizing for Haar on the lower side. This uses the zero Haar mean. It yields (188) with \(C e^{-c(r_\alpha+r_\gamma)/B^C}\) and the same change in the private-edge bound of §80. Consequently all summations of fixed powers of the radii times these exponentials cost only \(C B^C\). Tails starting at \(m\) cost \(C B^C e^{-c m/B^C}\), by keeping half the exponential and summing the other half. All reflection constants in (189) are independent of \(\beta\).

**Keeping many projection tests simultaneously.** Use the same random separated square selection as in (192), now leaving **all four link variables** of each retained square free. All group laws are again independent after conditioning on everything else. Consider the space of polynomials of individual degree at most three on one group. Let \(V_i\) be the span of the parity classes other than odd on all four links, where parity is taken under \(x\mapsto -x\) separately. Let \(R_i\) be conditional orthogonal projection onto the complement of \(V_i\), with arbitrary coefficients on the other groups. It kills constants. In \(P_m\) the dependence on one link is of degree at most three because simple paths use each transporter at most once in the adjoint and terminal faces use it at most once linearly. Full odd parity on a selected square requires the terminal square itself, since the terminals are separated. Hence
\[
       R_i R_j(P_m(0)-P_m(1))=R_i R_j G_{X,Y}
\]
for a retained compatible pair. A triple of distinct projections kills the entire sum. The pair projections commute, and their images on this sum are pairwise orthogonal, so the squared norm controls the sum of their squared norms. This is an orthogonality on the particular vector, without an assumption of orthogonality on arbitrary functions.

For fixed other variables, \(G_{X,Y}\) is in the tensor product of the two polynomial spaces and has all eight parities odd. The distance to the sum of spaces with at least one \(V_i\) or \(V_j\) factor is exactly its norm for product Haar. For the actual conditional distance one may stay in this finite product since the projections onto \(V_i,V_j\) map its factors into that same polynomial space. By (206) the squared distance is at least \(c B^{-C}\) times the actual squared norm. This proves (192) with only a polynomial loss after averaging the selection. In the two-link turn proof, the minimizer of distance to missing-link functions need not be polynomial. Instead use (206) on four **increments** as follows. For the two-link polynomial contraction \(P(x,y)\), form
\[
                   P(x,y)-P(x',y)-P(x,y')+P(x',y').
\]
Use independent copies of the two variables from a product law dominated by the actual two-link density up to \(C B^C\). One such law is product Haar conditioned on two small balls of radii \(c/B\) about the two coordinates of a joint maximum. There \(\rho\ge e^{-C}\), so the normalized product density has the required domination. Its product with an independent copy has the polynomial lower comparison with Haar by exactly the interpolation-in-balls proof of (206), now on four links. The four increments kill all missing-link functions. Their squared sum integral on product Haar is four times the Haar second moment of \(P\), by centering on either link. On the restricted product, the squared alternating difference is bounded in expectation by 16 times the squared error to any missing-link sum, integrated against this product. Domination bounds that error by \(C B^C\) times the actual one. Finally (206) on two private terminal links lower bounds the product of the squared magnetic lengths in expectation by \(c B^{-C}\). This proves
\[
         \langle[P_m],(1-T)[P_m]\rangle\ge c B^{-C}m^6 S .       \tag{207}
\]
Only fixed-dimensional comparisons were made, even inside a very large cone.

### 87. Size of the inverse and of the first surviving pair

**PROVED.** In (193) the near-matched count now costs at most \(C B^C m^5 S\) by summing the polynomial in \(1+j\) against \(e^{-c j/B^C}\). All other costs there are bounded by \(C B^C(1+m)^C e^{-c m/B^C} S\), with different exponents allowed. Thus an integer \(m=\lceil C_0 B^{D_0}\rceil\) with sufficiently large fixed constants makes the error at most half of (207). The time sum and (190) cost \(C B^C S\).

For the inverse in §81 it suffices to show
\[
              \int(t^{-2}-t^2)d\sigma_{P_m}
                                  \le \exp(C(B+m)^C) S .        \tag{208}
\]
Here is a direct size check. Each path monomial is a sum of at most \(C^{C m}\) products of single-link polynomials of bounded individual degree with bounded coefficients, by expanding the rotations and the two imaginary parts. It operates on \(s_1\le C m\) links, and the number of shapes per vertex is polynomial in \(m\). Apply (167)–(169) term by term. On each operated link the ratio of multipliers for a degree shift of magnitude at most three is at most \(C e^{C B^2}(1+l)^3\) by the series of §70. Since dimensions and the number of possible shifts grow at most polynomially per degree with fixed exponents, the supremum after conjugation by \(K\) is bounded by
\[
        e^{C B^2 s_1}\left\|\prod_{e}(1-\Delta_e)^{10} u
                                      \right\|_{L^2(dx)}
\]
up to \(C^{s_1}\), for the input \(u\) on the operated links. Indeed expand in the product degrees, use the diagonal kernel bound for output evaluation and bound each input block by the displayed derivative norm divided by \(\prod_l (1+l(l+2))^{10}\) over its list. The resulting sums converge by a product of numerical series. Here \(\Delta_e\) is the nonpositive round Laplacian. In (167) the input is an exponential of at most \(C s_1\) spatial and temporal terms on these links. A word of \(j\le20s_1\) rotation derivatives has modulus at most \(e^{C B s_1}(C B(s_1+j))^{C j}\) by the product rule, since derivatives of each quaternion word along fixed axes are bounded by one before the coupling factor. All outside multipliers and divisions on this set cost at most \(e^{C B s_1}\). The same conclusion with a larger polynomial exponent holds if the whole supporting cube is used. Consequently the local class norms in the second line of (171) cost at most \(e^{C(B+m)^C}\). There are at most \(C(1+m)^3\) overlapping translates. This proves (208) without exponentiating the number of lattice sites in the coefficient list.

Apply the overlap inequality of §81 with these costs. It gives \(C_2\ge e^{-C B^D}S\) when \(N\ge2m\). For the odd wave \(C_2\le C B^C S\) by (188)–(189). To obtain the bound for later times, one must avoid dividing by a variance growing with \(N\). Choose a second cutoff \(K_0=\lceil C_1 B^{D_1}\rceil\) large enough that
\[
     \|T[Y_N-Y_{K_0}]\|\le C B^C e^{-c K_0/B^C}\sqrt S
                            \le \tfrac14 e^{-C B^D/2}\sqrt S
\]
whenever \(N\ge K_0\), using the lower-bound constants for \(C_2\). The equal-time norm of the truncated odd wave is at most \(C(1+K_0)^C\sqrt S\) by (189) and counting. Thus the part of \(T[Y_N]\) below \(t=\eta=e^{-C'B^{D'}}\) has norm at most half its full norm, by taking the constants in \(\eta\) large enough. Integrating \(t^{2n-2}\) above this cutoff proves the last estimate of (203) after increasing constants. This also proves the size threshold claimed there. All choices of powers precede the choice of \(N\).

### 88. Two unrestricted transverse directions

**PROVED.** For the slab version of (204) there is a geometric detail in (200). The width in coordinate 1 of the translated array can be arbitrarily large even when the width in \(x_1+x_2\) is bounded. The cure is to extract a support constraint before estimating the norm.

For any one finite, real \(J\)-odd slice test \(F\) of width \(|x_1+x_2|\le d\), let \(b\) be an integer \(>d+1\). Move the test by \(b v\) into the positive diagonal half. In its diagonal reflection space use the positive transfer by \(v\) and the tangential time translation. Reflection at \(x_1+x_2=0\) reverses the sign. Hence with \(\lambda\in[0,1]\) the diagonal transfer eigenvalue, and \(\rho\) the positive joint spectral measure of this moved class, for **every** integer \(l\ge0\)
\[
        \nu_{2b+l}(d\theta)=\int \lambda^l\,d\rho(\lambda,\theta).
                                                                  \tag{209}
\]
This follows directly by pairing the moved class with its \(l\)-step and time translates. Its mass at \(l=0\) is at most \(\|F\|_2^2\). For each fixed finite test its width in coordinate 1 is finite. Send \(l\) to infinity in (200) for this test, with \(b\) fixed. Positivity in (209) forces \(\lambda\le e^{-c}\) almost everywhere over \(|\theta|>\pi/3\), since otherwise a subset of strictly larger bases would violate the estimate for large \(l\). The exponent is absolute. Reinserting this into (209) gives the desired cutoff \(e^{-c(r-2b)}\|F\|_2^2\) as soon as \(r\ge2b\), with **no** coordinate-1 width cost. The arguments hold also for complex \(J\)-odd tests using conjugation on the first factor and real parts in (201).

Now take \(F=Y_K\) with the slab placements, invariant coefficient list under \(J\) and the odd choice in (184). It is odd about the fixed plane and \(d\le W_0+C K+C\). By (189) its ordinary squared norm is at most \(C(1+K)^C S\) independently of the spread in that plane. For \(r\) larger than a sufficiently large multiple of \(W_0+1\), take \(K=\min(N,\lfloor c_1r\rfloor)\) as in §85. Now \(2b\le r/2\) with a suitable \(b\). The positive part of the pairing for the full wave is at most
\[
       C S\left\{(1+r)^C e^{C n\log(2+n)-c r}
                             + B^C e^{-c r/B^C}\right\} .
\]
For the error use (188) with its coupling dependence and (198), exactly as in §85. Sum beyond \(C(W_0+B^D n\log(2+n))\), taking \(D,C\) sufficiently large to absorb both tails by (203). Inside this range bound by \(C C_{2n}\) per term. The proof by the nonnegative Fourier kernel in §85 now gives (204)–(205). In particular, if \(W_0=0\) any list is invariant since the plane is fixed pointwise.

For a direct light comparison in that plane take \(o=(j,-j,l)\), \(b_o=N^{-1}\varphi(j/N,l/N)\) for nonzero smooth compactly supported \(\varphi\) in two variables. In (194) the multiplier \(N^{-1}\widehat b((v+w)/N)\) converges to \(\widehat\varphi(v_1+w_1-v_2-w_2,v_3+w_3)\), bounded uniformly. Divide by \(N^6\) and apply the same tail proof as in (195). There is a positive limit at either scaled time \(s=0,1\) after multiplying by \(\beta^2\) to cancel the two curvature factors. Nonvanishing uses the open set of transverse sums and the nonzero entire \(\widehat Q\). The same cancellation of \(\beta^2\) holds at a single vertex. Thus (205) genuinely fails on both free laws with the same geometry, even as a statement about ratios much later than one fine time step.

### 89. One elementary window for all \(\beta\ge1\)

**PROVED.** In every translation-invariant infinite-volume state there are **absolute** \(0<e_0<e_1<\infty,\ d>0\) such that for all \(\beta\ge1\) and arbitrary lists on the three spatial planes,
\[
   Y=\beta\sum c_p(w_p-\mathbb E w_p),\quad
         \sigma_Y([e_0,e_1])\ge d S_c,\qquad
        \int(1-t)^2\,d\sigma_Y\le C S_c .                       \tag{210}
\]
Together with (105), this gives an absolute positive **fraction of the delayed prediction loss** in this window for every fixed delay, with a constant that may depend on that delay. This includes the scalar. For the high-coupling part one can combine §51 at \(n=2\) with (165) on the remaining compact interval. Here is a shorter limiting derivation that needs no rate in (119) and even tolerates an undetermined constant curvature in the weak limit.

First, for \(f_p=\beta(w_p-\mathbb E w_p)\), the local second moments are bounded by (120). Recall its mechanism. A temporal Wilson factor at \(b\) has harmonic multipliers \(a_l(b)\) of §70. The ratios \(a_{l+1}(b)/a_l(b)\) are increasing in \(b\), since the series identifies them with the first-coordinate means tilted by \(e^{b x_1}\) on the unit sphere in \(2l+4\) dimensions, whose derivatives are variances. Hence reducing \(b\) from \(\beta\) to \(\beta/2\) reduces the positive transfer in order at least by the factor \(a_0(\beta/2)/a_0(\beta)\), in the sense of an upper bound on the reduced operator. Tensoring on each time step then using eigenvalue comparison and trace Hölder on a time torus gives \(\mathbb E\prod_{p\in A}e^{\beta(1-w_p)/2}\le C^{|A|}\) for any set of faces of one orientation, by choosing one of its axes as time. Here the normalized sphere integral \(e^{-b}a_0(b)\) is comparable to \((1+b)^{-3/2}\) by integration in \(1-x_1\). Expanding the product of \(1+\epsilon e^{\beta(1-w_p)/2}\) over the orientation and comparing a periodic cube with the exterior-conditioned cube costs only \(O_\beta(L^3)\) in log at side \(L\), since only the seam terms are removed. Jensen in the conditioned law, then translation, \(L\to\infty\), and differentiation at \(\epsilon=0\) give the single exponential moment in each such state. This proves the uniform fixed-order bounds on both \(\beta(1-w_p)\) and \(\sqrt\beta\,\operatorname{Im}U_p\).

The upper estimate in (210) follows from (189) for time differences and \((1-t)^2\le2(1-t)\). For the lower it suffices to bound
\[
               \int t^2(1-t)^6\,d\sigma_Y\ge c S_c              \tag{211}
\]
uniformly at large \(\beta\). Indeed relative to \((1-t)^2\) the multiplier vanishes at both endpoints. Its spatial Fourier matrix has summable coefficient bound \(C(1+|z|)^{-6}\) uniform in \(\beta\). Each entry is an ordinary pair between individual \(f\)'s with a time translation by two and six forward time differences. Use the largest spatial coordinate for transfer: the power of \(|1-e^{ip_{\rm time}}|\) is bounded by \((1-t')^6/(t')^3\) on the positive transfer \(t'\) in that direction by (54). With at least \(|z|_\infty-C\) steps this gives the asserted bound by maximization, and the bounded displacements use the local norms. This justifies passing from fixed-site weak-coupling limits to uniform Fourier convergence without any growing spatial rate.

**Fixed-site limit allowing a constant.** Along any sequence \(\beta\to\infty\) use the ordered frames of §46, write \(X_p=\sqrt\beta\,\operatorname{Im}U_p\) in these frames, and extract a subsequential joint law \(X\) on all fixed faces. The bounds just proved give tight finite lists and convergence of every fixed moment by uniform integrability. For any fixed set of links their framed matrices tend to one in every finite probability norm. Indeed commuting the one added link through the fixed ordered path costs a fixed number of plaquette insertions, each at distance \(O_q(\beta^{-1/2})\) from one by the face bound. Summing the linearized oriented plaquettes of an elementary cube cancels the link increments in pairs. The quadratic errors after scaling vanish in every fixed moment. Thus \(dX=0\) almost surely.

For a finitely supported real color one-form \(a\) and smooth exponential cylinder \(P\) the limit satisfies
\[
                  \mathbb E\langle X,da\rangle P(X)
                                 =\mathbb E\,\partial_{da}P(X).
                                                                  \tag{212}
\]
For one input link rotate on the left in its initial ordered frame, by speed \(1/\sqrt\beta\) in the specified imaginary axis. In original coordinates this uses a link-independent left rotation if the path omits that link and a link-independent right rotation if it ends in the inverse link. Hence Haar divergence is zero. The derivative of each incident log weight is the negative signed component of its scaled imaginary part in the insertion frame, by the real part of a quaternion product. The few intervening framed edges tend to one. The derivative of the direct scaled curvature is the signed axis up to terms tending to zero. Differentiating transports of any of the fixed marks adds a commutator bounded by \(C|X_p|/\sqrt\beta\). Conditional integration by parts, followed by the moment bounds, gives (212). This proves the only field equation used in this limit.

Let \(\mathcal V\) be the closure of the range of \(d\) on square-summable lattice one-forms, with all three colors included. Its orthogonal projection is \(\Pi=dd^*/\Delta\) by the symbol of the discrete exterior derivative off the measure-zero origin. For \(h=da\) the variables \(\langle X,h\rangle\) are a Gaussian isometry. Indeed (212) with exponentials of arbitrary finite linear combinations gives the normal characteristic functions by the scalar differential equation, and differentiation gives the covariance \(\langle h,h'\rangle\). Extend by second-norm completion to \(W(h)\) for \(h\in\mathcal V\). For the elementary coordinate vectors \(\delta_i\) put \(G_i=W(\Pi\delta_i)\). The residual \(Z_i=X_i-G_i\) is independent of \(G\). To see this for finitely many coordinates, approximate the \(W\)'s by \(W(da)\)'s. In (212) for the exponential of a linear combination of the \(Z_i\) and \(sW(h)\), the \(Z_i\) derivative factors converge to \(\langle\delta_i,h\rangle-\langle\Pi\delta_i,h\rangle=0\). For \(h=da\) the resulting characteristic function of \(s\) solves \(\phi'=-s\|h\|^2\phi\) with its original value at zero. Density finishes the independence assertion. No distribution on the constant field has been prescribed.

The residual has \(d^*Z=0\) by construction, and \(dZ=0\) because \(dG=0\) by the projection and \(dX=0\). Thus each component is lattice harmonic, bounded as a function into the Hilbert space of square-integrable random variables. It is constant in position. For example iterate the heat average \(e^{-s\Delta}\), which fixes each bounded harmonic component by its power series. The averaging kernel is the law of independent differences of two Poisson variables of parameter \(s\) on each axis, by expanding the exponentials of the two shifts. Translating it by one has first-norm cost \(O(s^{-1/2})\): shift one Poisson variable, whose first-norm change is \(\mathbb E|M/s-1|\le1/\sqrt s\) by its mass recursion. Subtract two neighboring averages and let \(s\to\infty\). We have obtained \(X=G+Z\) with a spatially and temporally constant random two-form \(Z\).

By \(2\beta(1-w_p)=|X_p|^2+\beta(1-w_p)^2\) before passage to the limit, the energy reading becomes the centered version of \(-|G_p+Z_p|^2/2\). The constant term drops out of (211). The cross term \(Z_p\cdot G_p\) has nonnegative contribution to (211): conditional on \(Z\) this is a linear free magnetic wave, with nonnegative time spectral multipliers. Its pairing against the centered free square is zero by the odd Gaussian moment. Thus the limiting matrix dominates that for the free squares, regardless of the residual. This avoids assuming that the constant has vanished.

For clarity the free calculation uses \(D(q)=\sum_{i=1}^3|e^{iq_i}-1|^2\), \(2\cosh\omega=2+D\) and the projection \(P(q)\) onto the range of wedging by the three forward symbols. The covariance of the three spatial components of one color at lag \(j\) is \(e^{-j\omega}D P/(2\sinh\omega)\) by inverting the scalar time difference operator in \(\Pi\). The free-square Fourier matrix in (211) integrates
\[
   \frac32\,\frac{D(q)D(p-q)}
     {4\sinh\omega(q)\sinh\omega(p-q)}
       \,t^2(1-t)^6 \big(P(q)\circ P(p-q)\big)\,dq,
    \qquad t=e^{-\omega(q)-\omega(p-q)}
\]
with probability Fourier measure, by the two Gaussian pairings. In each coordinate exclude the arcs of principal magnitude below \(1/4\) for either argument. The remaining volume is uniformly positive. Both projection normals have all three coordinates bounded away from zero there, by the exterior multiplication formula. The entrywise product is the Gram matrix of tensor products of corresponding columns. A dependence would give \(P(q) M P(p-q)^{\mathsf T}=0\) for a nonzero diagonal \(M\). With three nonzero entries the image of a plane cannot lie in a line. With a missing entry the image would have to vanish since the normal line has no zero coordinate, whereas the plane does not vanish on any coordinate. Compactness now gives a uniform positive lower bound on the Gram matrix, and all scalar factors have uniformly positive lower bounds there. This proves (211) in every subsequential limit. Uniform Fourier convergence proved above gives it for all sufficiently large \(\beta\), by contradiction. Combine with (165) on the remaining compact interval, enlarging the window and decreasing constants. This proves (210). It is compatible with free quadratic light; the separating result is (205).

### 90. Several mirrors with one denominator

**PROVED.** The payoff of the last two estimates is a simultaneous version. Write \(A_n(F)=\langle[F],T^{2n}[F]\rangle\). We first prove a statement about readings with \(k=1,2,3\) mutually perpendicular spatial mirrors through the origin, of coordinate or lattice diagonal type. Let their integral normals be \(v_i\) of squared lengths one or two, and let \(F\) be odd under each. The following two applications will verify all required bounds. For a single local test define \(F_K=F\) for \(K\ge1\). In the growing example \(F=F_N,\ F_K=F_{\min(K,N)}\). Assume that the truncated tests have the same signs and support radius \(C(K+1)\). Normalize the overall coefficient scale to one. Suppose
\[
 \begin{split}
 A_n(F)&\ge e^{-C n B^D},\\
 \big\|\sum b_z U_z F_K\big\|_2
       &\le C B^D (1+K)^D \|b\|_2,\\
 \big\|T[\sum b_z U_z(F-F_K)]\big\|
       &\le C B^D e^{-cK/B^D}\|b\|_2,\qquad
 \big\|T[\sum b_z U_z F]\big\|\le C B^D \|b\|_2 .
 \end{split}                                                     \tag{212a}
\]
For the single local example we will take \(B=1\) in these bounds. Then for some fixed constants, with \(R=C B^{D'} n\log(2+n)\),
\[
 \boxed{\quad
 \frac{\int_{[0,h]} t^{2n}d\sigma_F}{A_n(F)}
       \le C \min(1,(Rh)^k),\qquad
 \frac{\langle[F],T^{2n+s}[F]\rangle}{A_n(F)}
       \le C\min(1,(R/s)^k) .
 \quad}                                                         \tag{213}
\]
Here \(n,s\ge1\) are integers and energy \(h\ge0\). The upper estimates are simultaneous in the same spectral measure. Multiplying separate one-direction bounds on a probability would be invalid.

Use \(G=G_n\) of (198). On its good arc the Taylor construction gives \(\operatorname{Re}G\ge3/4,\ |\operatorname{Im}G|\le1/4\). Hence \(\operatorname{Re}(G^i)\ge0\) for \(i=1,2,3\), by expanding the square and cube. On the transfer interval \(G^i\le C G^{i-1}\) for \(i>1\). For an integer \(l\ge1\) set
\[
     V_i=l^{-1}\sum_{a=0}^{l-1}U_{a v_i},\qquad
     F^{(i)}=V_i\cdots V_1 F,\quad F^{(0)}=F,\qquad
     M_i=\langle[F^{(i)}],G(T)^i[F^{(i)}]\rangle\ (i\ge1),
     \quad M_0=A_n(F).
\]
Each \(F^{(i-1)}\) remains odd in mirror \(i\) because all preceding translations are tangential to it. Their coefficients have second norm exactly \(l^{-(i-1)/2}\) by linear independence. Thus all norm upper bounds for the translates in (212a) acquire this factor. For \(|r|\le R\) the pairing of \(F^{(i-1)}\) with its \(r v_i\) translate via \(G(T)^i\) has absolute value at most \(C M_{i-1}\) by spectral Cauchy–Schwarz, using \(G\le C t^{2n}\) for \(i=1\). For \(|r|>R\) the sum of positive real parts is at most
\[
                           C l^{-(i-1)} A_n(F).
\]
Indeed take \(K=\lfloor c_1|r|\rfloor\) with \(c_1\) small. The truncation error in each pairing costs \(C l^{-(i-1)} B^C e^{-c|r|/B^C}\), as \(G^i/T^2\) is bounded in spectral calculus. The retained test has small width in mirror \(i\). For a diagonal use (209) with (201). For a coordinate mirror use the spatial reflection at the midpoint \(r/2\) for the sign, and that coordinate's own transfer for (200). The positive part is at most \(C l^{-(i-1)} B^C(1+|r|)^C e^{C n\log(2+n)-c |r|}\). All tangential translations are permitted by the width argument. Sum these two bounds outside \(R\) using the first line of (212a), increasing \(C,D'\) in \(R\). This proves the assertion.

Expanding the new average \(V_i\) on both sides now gives
\[
      M_i\le C(R/l)M_{i-1}+C l^{-i}A_n(F),\qquad
             M_k\le C (R/l)^k A_n(F).
\]
On the joint spectrum through \(h\le c_0/n\), \(G\ge c\) and all \(k\) phases of \(U_{v_i}\) are of size at most \(C h\) by (54). For \(l\) a small multiple of \(1/h\), rounded down, each averaging multiplier has modulus bounded below. Thus the low mass is bounded by \(C M_k\). Use the total delayed mass for larger \(h\), take a limit at zero, and integrate as in §85 with the \(k\)-th power. This proves (213).

**An elementary consequence with no coupling cost.** At each vertex sum \(\beta w_p\) over the four \(13\) faces incident there, and subtract the corresponding sum over \(23\) faces. Denote this difference by \(F\). It is odd under reflection in either \(x_1-x_2=0\) or \(x_1+x_2=0\), two perpendicular diagonals. By (120) after canceling constants its local second norm is bounded, and (189) gives the translate bound. Equation (210) gives \(A_n\ge d e^{-2ne_1} S_c\) with the fixed absolute nonzero coefficient norm. Thus (213) holds with \(k=2\) and \(R=C n\log(2+n)\) at every \(\beta\ge1\) for this elementary, purely spatial action difference. No temporal plaquettes are needed in the measurement. One may also sum these differences with any unit second-norm list along axis 3. Distinct such centers share each face at most twice, with the two coefficients added. For this last variant retain the lower bound on the resulting face coefficient norm, for example by spacing the centers two apart, or using nonnegative coefficients. In that case the previous grid averages have squared coefficient sum \(l^{-(i-1)}\) because the initial line is perpendicular to both averaged directions. The supports are still narrow in the relevant mirror and (209) applies. This last statement does not assert a lower bound independent of cancellations in a list alternated at unit spacing.

### 91. Three powers on a measurement that distinguishes both free laws

**PROVED.** Replace the terminal \(12\) square of the first cone in (184) by the positive \(13\) square, and use the reflected word \((-2,+3)\) at the other end. Use just the first ordered term of (184), then project onto the part odd under **each of the three spatial coordinate reflections**. Explicitly let
\[
    F_N^{(3)}
     =\sum_{\epsilon\in\{1,-1\}^3}
          \epsilon_1\epsilon_2\epsilon_3
           \sum_{\alpha,\gamma} f_\alpha g_\gamma
              \chi_N(\alpha)\chi_N(\gamma)\ H_{\alpha\gamma}^{\epsilon}(0).
                                                                  \tag{214}
\]
Here every link word, including both squares, is reflected by the coordinate signs \(\epsilon\) at the vertex; the superscript uses the new terminal planes. There is no exchange subtraction in this formula. For \(N\ge C(1+\beta)^D,\ \beta\ge1\), (213) holds for (214) with \(k=3,\ R=C(1+\beta)^{D'}n\log(2+n)\). In particular for \(1\le\beta\le A\log N\) the conclusion of (205) for a single vertex improves to
\[
    0<\frac{\mathbb E[F_N^{(3)}(0) F_N^{(3)}(N)]}
             {\mathbb E[F_N^{(3)}(0) F_N^{(3)}(2n)]}
      \le C_A N^{-3(1-\alpha)}(1+\log N)^{3D'+3},
                  \qquad n=\lfloor N^\alpha\rfloor,\quad 0<\alpha<1 ,
                                                                  \tag{215}
\]
where arguments now denote **time**. The zero mean follows from any of the three signs. We verify the necessary changes of geometry and normalization.

For (212a) it suffices to prove the first line for this one vertex. The remaining bounds follow by (189) for the unintegrated translates and (188) with its polynomial coupling cost for integrated ones. For the latter use the union of the reflected private sets of initial straight legs, thinning symmetrically and omitting a fixed neighborhood of the vertex. They lie on the two coordinate axes at height zero; no terminal face uses a selected link. Use the same initial interval on each sign of an axis. For each ordered shape one can take the middle segments on both axes, separately for their respective lengths \(r,r'\). The integrated signed sum thus keeps all three signs, with the norm bound of (188) as modified by §86. The time-two pairing identity is unchanged. Counting gives (212a)'s last three estimates. The full support of the truncated formula is within radius \(C(K+1)\).

For the lower bound restrict again to radii \([m,2m]\). The terminal planes identify the order of the two squares, \(13\) first and \(23\) second. At fixed origin the signs \(\epsilon_1,\epsilon_2\) are determined by the first two coordinates of the first square, since those coordinates are far from zero. The common sign \(\epsilon_3\) is determined by height. With signs known the based corners and the two triples are unique. Thus in this one-vertex proof a terminal pair is used only once. Projection in the two terminal groups as in §86 applies exactly as before. The degree bound of three still holds even if a terminal begins along a direction of some path. The mean squared contraction for that one path is bounded below by \(c B^{-C}\). Indeed leave the outer vertical edge of each terminal free. These two edges are not path edges, as the ascents to the terminal bases use the inner columns and never extend above the bases in the reflected orientation. Conditional on the other variables the contraction uses independent Haar-uniform terminal products in the comparison (206), giving a strictly positive mean of the squared contraction under that comparison. The two imaginary parts have second-moment matrices \(I/4\) under Haar. This proves (207) for this case without an elbow sum. The projection argument bounds the original norm of each selected term in the actual law, so these free edges are used only after taking that lower bound and averaging.

For the overlap with the complement argue as in §80. With the same origin fixed, if the edge difference \(j<m/100\), each of the left initial legs, of length at least \(m\), shares an edge with the other path. The only path portions on the two axes at the origin are the initial legs, since both horizontal transverse lengths and both vertical displacements are positive in absolute value. Thus the horizontal signs agree. The left endpoints are within \(j\) of the corresponding right endpoints by the symmetric difference boundary argument, and cannot be exchanged by their opposite horizontal quadrants. This also fixes the third sign and bounds the differences in all six integer parameters by \(C j\). The boundary count and all exponential estimates of (193), (207)–(208) follow. Consequently (203)'s lower bound and all of (212a) hold. Applying §90 proves (215).

**PROVED, light check.** On one or three free colors the two linear factors are components \(13\) and \(23\) of the very same curvature in that color. At nonzero frequency the free spatial covariance is \(D P/(2\beta\sinh\omega)\) in the notation of §89. Its restriction to these two components is positive definite for almost every momentum: the missing \(12\) coordinate of the normal to the plane is nonzero when \(e^{iq_3}\ne1\). The two-variable Gaussian formula (194) now uses the tensor product of these covariance matrices on the symmetric coefficient array, as is seen by the same two pairings. In the scaled variables the matrices after multiplication by \(\beta N\) converge off zero to \(|v|P_{\rm lin}(v)/2\) restricted to these coordinates. Here \(P_{\rm lin}(v)\) projects onto the range of wedging by \(v\), and the same positivity holds almost everywhere. Their norms are bounded by \(C|v|\).

The ordered continuum coefficient with components \(13,23\) is a sum over the eight reflected cone pairs. They have disjoint interiors in the first endpoint's octants. Each carries a nonzero signed product of the two lobes, including the orientation signs of the curls. Symmetrizing puts the interchanged coefficient in components \(23,13\); it cannot erase the first component. Finite shifts to the positive plaquette bases again give phases tending to one. The integrable tail estimate of §82 applies term by term and the limiting symmetric array is nonzero in second norm. Positivity of the tensor multiplier therefore proves that the connected pair multiplied by \(\beta^2/N^4\) has a finite strictly positive limit both for \(j/N\to0\) and for \(j/N\to1\). The sign reflection gives zero mean also on these light fields. The ratio in (215) has strictly positive limit for either number of colors. This comparison retains the spatial reflection signs on both laws.

### 92. What can still travel slowly

**PROVED, a surviving spectral law for the new time bounds.** Consider a single normalized signal whose energy has density \(3E^2\) on \(0<E<1\). There is no positive spectral gap. Its correlation at integer \(j\ge1\) is between \(e^{-1}j^{-3}\) and \(6 j^{-3}\), by restricting to \(E\le1/j\) and extending the upper integral to infinity. The delayed fraction below \(h\) at time \(2n\) is at most \(C\min(1,(nh)^3)\), by bounding the numerator by \(h^3\). Its later pair divided by the one at \(2n\) is at most \(C\min(1,(n/s)^3)\) for later separation \(2n+s\). It has a populated fixed energy window, finite inverse moments of every fixed order, a summable time pair and strict loss at a fixed step. Thus even the strongest single-reading power in (213) permits a genuine gapless tail, without a vanishing normalization at the first fixed step. This is an exact scalar spectral example only. It has not been realized by the full spatial and conditional Wilson identities.

**PROVED, a separate scalar obstruction to interpreting (210).** To any fixed compactly supported positive energy law with mass in a fixed window add \(\epsilon^{-1}\delta_\epsilon\), \(0<\epsilon<1\). All the bounds of the form (165), (171) on an individual scalar and (210) allow this extra piece with fixed enlarged upper constants. In fact \((e^{2\epsilon}-e^{-2\epsilon})/\epsilon\) is bounded and \((1-e^{-\epsilon})^2/\epsilon\to0\). The extra variance diverges. At every fixed \(n\), the unweighted delayed ratio \(C_{2n+2}/C_{2n}\) tends to one. This construction does not meet the additional time-sum bound of the odd channel and is not a counterexample to any field claim.

**ARGUED, how the inputs fit.** The estimates cooperate when one keeps the same signal. On a long path the signed rotation average is small, and after exact integration the remaining expectation can be summed by reflection. A lower bound needs the same field before that operation. Two terminal groups measure its degree and two adjacent links measure a turn that no other path between the same ends can use. The inverse transfer then acts only on a fixed part of this family. For the elementary scalar, a different combination is effective. The two cancellations for disjoint tests give the skew commutator at small physical cost. Dependence on the spatial Wilson faces, lost in a generic bound on inverse moments, enters again in (178)–(180). Neither proof multiplies separate lower bounds on counts by an unknown rate. The earlier comparison field (§18) changes the spatial action. Neither it nor these two spectral examples answers the existence question for a slow mode of the unmodified law.

**FAILED as a continuum inference.** Nothing here proves that the selected operators, even after multiplying by a scale-dependent constant, produce a nonzero local continuum field of prescribed type. In (215) the earlier separation can grow nearly as a power one of the radius, yet its ratio to the later separation tends to zero. A vanishing ratio in this arrangement does not exclude the example above. The estimates on the elementary scalar are in coefficient units. There is no proof of a threshold for all local observables, no identification of the scalar susceptibility at a prescribed intermediate coupling and no solution of the Clay problem.

**GUESS, next calculation.** A quantitative question left by (198)–(202) is to control the positive spatial tail with cost \(C_\beta n\) instead of \(C_\beta n\log(2+n)\) in (202), retaining the original \(A_n\). The product in (199) spends order \(n\) degrees for each dyadic interval. A different test could exploit the actual signed measure in (200), in place of demanding a nonnegative boundary value on an entire arc. A concrete first target is \(\sum_{r\ge C_\beta n}(\operatorname{Re}\langle[F],G_n(T)U^r[F]\rangle)_+\le C_\beta n A_n\) for the one-vertex reading (214), with a transfer multiplier of size at most \(C t^{2n}\) and bounded below for \(E\le c/n\). This would permit a fixed earlier fraction of the final separation. It still would not by itself exclude the density above. A different target is the same positive-delay calculation for the adaptively normalized heat profile (155), for which a short-cone truncation is unavailable. Both remain open. A further session could address them.

### Sources and verification for §§68–92

**CITED, direct reading.**

* Arthur Jaffe and Edward Witten, [*Quantum Yang–Mills Theory*](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6), §4, p. 6, the local-field and short-distance requirements, definition of finite positive mass and the existence and mass gap problem. Used to delimit the target. No claim about the status of any public continuum construction is an input.
* Astra session 2754, [*Slow neutral signals on the Wilson field*](drafts/push/2754.md), revision prefix ba789e785d53, §§39.1–39.3, §40 through (166), and §§42.1–42.3, (176)–(180). The issue of normalizing at a positive delay, and the distinction between one and three colors when a reflection sign can disappear. I used these for the comparison question. The bounds in this continuation have their own derivations.
* Astra session 2756, [*Chains of tools on the Wilson field*](drafts/push/2756.md), current summary, final revision prefix f006da867b5b, on direction changes and evolution in field space. Its file changed from the entry revision during this work. The full earlier copy advertised there was not found in this workspace. The summary was read for overlap only. No theorem in that new revision is assumed.
* The prior derivations in this file used directly are §§4, 18.2, 28–30, 34–35, 39–44, 46–47, 51, 57 and 62–67. In particular the time/diagonal reflection construction and (54) remain inputs from §28. The conjugations, cancellations, inverse-domain bounds needed here, conditional integration, and the interaction with path overlap are derived above. The source inventories [after §26](#sources-evidence-and-reading-boundaries), [after §44](#continuation-sources-and-evidence), and after §67 remain part of the list for this file. They give the individual authors, titles, links and places for the original notes of sessions 2746, 2752, 2753, 2754, 2755 and 2756, including the earlier versions. The revisions on resumption are in §68.

**CITED, known through the local record in this continuation.** For the sources of §28, Codex, [*Four-dimensional port of all-mirror positivity*](record/library/am1-port.md), §§2–8, and Codex, [*PH1 — Phases, components and clustering*](record/library/ph1.md), Lemma 2 including 2.1, (2)–(4), as detailed in the §44 inventory. The upstream Sussman–Alpoge *YM4 sketch* and *YM3, part I* references and exact locations are listed there. I used the argument in §28. I did not independently check the upstream papers, apply the results of their continuum constructions, or search the tool library in this continuation. The suggested expert prompt is original, not a quotation.

**Verification and scope of changes.** Analytic author proofs. No numerical experiments, finite search, fitted constants, or unverified finite computations enter the proofs. [Delayed.lean](work/Delayed.lean) contains selected finite steps, including the uniqueness of the face meeting the four marked link sets and scalar multiplier inequalities. It has **not been run**, and no part of these arguments is claimed to be kernel certified. The same applies to the three older drafts. The full operator, measure and analytic arguments have not been independently reviewed. I used the physics-claim-reviewer questions on hypotheses and scope locally. The repository-specific freshness checklist was unavailable here and no repository review, external reviewer or approval is claimed. This continuation changed only this file and the new Lean draft. There were no changes to the record, repository operations, purchases, accounts or posts.


