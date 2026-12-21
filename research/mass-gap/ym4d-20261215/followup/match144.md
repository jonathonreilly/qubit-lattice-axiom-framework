# MV144. Static Wilson correlations and the positive edge on the ordered hierarchy

21 December 2026 UTC. Same-lineage mathematical argument. Independent verification open. Use the [November family of WM141](match141.md) and the [MP142 input record](match142.md), with its own couplings. Pure isotropic four-dimensional SU(2), probability Haar, cost $\beta(1-\operatorname{ReTr} U_p/2)$ per positive face. At inverse spacing $m=m_N$ and prescribed physical period $L=L_p$, use side $s=mL$ and the actual $\beta(N,p)$. First take $N\to\infty$ at fixed $p$, then extract along increasing $p$. Every physical separation, word and finite list is fixed before both limits. All estimates below on reconstructed fields are conditional on the source clauses in §6. We do **not** assume either heat test of MP142 or the uniqueness clause of W0.

## 1. Statements

Fix an extracted hierarchy, its compact character space $X$, full-support probability $\mu$ and signature $\sigma_\chi$ at $\chi\in X$. Denote by $H_\chi$ the physical Hamiltonian and by $\Omega_\chi$ its specified cyclic vacuum. Write $\Theta$ for reflection with the OS adjoints and $\tau_T$ for forward translation. For a word $Y$ of strictly increasing positive Euclidean times at arbitrary spatial sites put
$$
 c_{\chi,Y}(T)=\sigma_\chi((\Theta Y)\tau_TY),\qquad
 c_Y(T)=\int c_{\chi,Y}(T)\,d\mu(\chi),\qquad
 a_Y=\int\sigma_\chi(Y)\,d\mu(\chi).
$$
The last two are unselected ordinary limits. Finite linear combinations are allowed. We show that for some finite $C_Y$ independent of $\chi$,
$$
 \begin{split}
 0&\le c_{\chi,Y}(T)-|\sigma_\chi(Y)|^2\le C_Y/T^2\qquad(T>0),\\
 0&\le c_Y(T)-|a_Y|^2-\operatorname{Var}_\mu\sigma_\chi(Y)
                                                 \le C_Y/T^2,\\
 1_{\{0\}}(H_\chi)&=\Pi_{\Omega_\chi}
                                    \qquad\text{for every }\chi .       \tag{1}
 \end{split}
$$
The estimates include characters of zero individual mass. For the fixed centered trace, §4.1 also transfers the selected short-distance law to every phase and determines the high-energy asymptotic of its point spectral weight. Constants can depend on the hierarchy. No estimate uniform in an arbitrary normalized state is claimed. The selected theory has a nonzero complement by the supplied centered trace test, and every phase does on the common faithfulness input.

The ordinary reflected completion of these words is the **whole direct integral** of the cyclic phase spaces. Its invariant subspace is exactly $L^2(X,\mu)\Omega$. A single arbitrarily small open future box suffices to generate the completion by ordered point words. Section 5 uses this to give two exact tests with ordinary separated Wilson readings. One tests a gap above all invariants. The other tests a simple ordinary vacuum and a gap together. Both work for an arbitrarily slowly increasing finite list. They are characterizations. No dynamical exponential upper is proved.

## 2. Spectral weight near zero without excluding zero

Use inner products linear on the right. Use the dual coordinates with translation factor $e^{i(Et+p\cdot x)}$ and cone $V=\{E\ge |p|\}$. For a fixed label list and a joint Schwartz test $F$ on its spacetime variables, write $v_\chi(F)$ for the polynomial vector obtained by applying the smeared list to $\Omega_\chi$. At first use sums of tensor tests. Write $F^\dagger$ for reversal, complex conjugation and application of the common adjoint to the labels. Denote the phase's joint tempered boundary by $W_\chi$, leaving label lists implicit. Then
$$
       \langle v_\chi(F),v_\chi(G)\rangle=W_\chi(F^\dagger\otimes G).
$$
Tensor tests span a dense subspace of the joint Schwartz space, and the right side is continuous. This defines the vector for **all** joint tests by completion. We do not apply an arbitrary jointly smeared product as an operator on these completed vectors. On tensor products the common invariant domain, including the vacuum, permits reversing the order by W1 and commuting separated factors by W3. W2 and translation invariance of the labels give $U_\chi(a)v_\chi(F)=v_\chi(\tau_a F)$ with the arguments of the tests shifted by $-a$. All these identities of vectors and vacuum forms extend by continuity. For each fixed list, continuity of $W_\chi(f)$ in $\chi$ on every joint test, compactness and uniform boundedness on Schwartz space give a common finite Schwartz seminorm bound by Banach–Steinhaus, also for the reversed and doubled lists.

Let $\nu_\chi$ and $\nu_\chi^\dagger$ be the finite positive energy-momentum measures of $v_\chi(F)$ and $v_\chi(F^\dagger)$. The two-point difference of the two orders of the blocks is
$$
 K_\chi(t,x)=W_\chi(F^\dagger\otimes\tau_{t,x}F)
                  -W_\chi(\tau_{t,x}F\otimes F^\dagger)
 =\int e^{i(Et+p\cdot x)}d\nu_\chi
                -\int e^{-i(Et+p\cdot x)}d\nu_\chi^\dagger.          \tag{2}
$$
For the second term move the common translation to the other block. The adjoint on the physical labels squares to the identity by the token involution, coverage and adjoint compatibility. This also holds for finite sums with their different lists. Differentiation of the tests in Schwartz space gives norm differentiability of the translated vectors, hence finite second energy moments, uniformly in $\chi$ for fixed tests. Equivalently use Fatou on the squared first difference quotient of the translation. Thus $D_\chi(x)=\partial_t K_\chi(0,x)/i$ is the spatial Fourier transform with positive sign of the positive measure
$$
       \rho_\chi(dp)=\int E\,[\nu_\chi(dE,dp)+\nu_\chi^\dagger(dE,-dp)] .
$$

In fact $\sup_\chi |D_\chi(x)|\le C_N(1+|x|)^{-N}$ for each $N$. For $r=|x|\ge1$ cut each variable of each unshifted block off smoothly in the Euclidean spacetime ball of radius $r/8$, leaving it unchanged up to $r/16$. In the derivative use the same cutoff on the already differentiated test. The two compact blocks after translation are spacelike to one another. Tensor approximation inside slightly larger balls and W3 annihilate their commutator. For this approximation multiply an unrestricted tensor approximation by one compact cutoff per variable equal to one on the original ball. Every discarded term has an unshifted test tail decaying faster than any power of $r$ in each fixed Schwartz seminorm. Translation costs at most a fixed polynomial of $r$ in the common seminorm bound. The bounded range of $r$ follows directly. Thus Fourier inversion bounds the density of $\rho_\chi$ by
$$
                 M_F=(2\pi)^{-3}\sup_\chi\|D_\chi\|_1<\infty .
$$
In particular $\nu_\chi$ has no mass at $p=0,E>0$. The cone gives, for $\eta,T>0$,
$$
 \begin{split}
 \nu_\chi(0<E\le\eta)&\le M_F\int_{|p|\le\eta}\frac{dp}{|p|}
                                      =2\pi M_F\eta^2,\\
 \int_{E>0}e^{-TE}d\nu_\chi
        &\le M_F\int_{\mathbb R^3}e^{-T|p|}\frac{dp}{|p|}
                                      =4\pi M_F/T^2.              \tag{3}
 \end{split}
$$
There is no inference here about the size of the atom at zero. The time derivative has killed it exactly. Suppressing small **positive** energies uniformly is what permits taking the atom continuously in the next argument.

## 3. Exact point vectors in the physical space

We supply the identification to avoid assuming that a Euclidean completion already exhausts the physical representation. Write $\widehat F_+(\xi)=\int e^{i x\cdot\xi}F(x)\,dx$ and express a tempered distribution by its action on these transforms, absorbing the Fourier normalization in its dual distribution. Write $\xi_i=(E_i,p_i)$ and $Q_j=\sum_{i=j}^n\xi_i$. The dual distribution of $W_\chi$ is supported on
$$
                         Q_1=0,\qquad Q_j\in V\quad(j\ge2).          \tag{4}
$$
For the vector-valued map $F\mapsto v_\chi(F)$ the support condition is $Q_j\in V$ for all $j$, including $j=1$. Indeed for a split on tensor tests, moving the suffix by $a$ inserts $U_\chi(a)$ between two fixed vectors. For a vector pairing first take the left vector in the common domain, moving all prefix adjoints onto it. Smearing $a$ with a Schwartz function whose positive transform is compactly supported off $V$ gives zero by spectral representation and polarization. In the Fourier variables this multiplies by that transform at $Q_j$. Tensor density and localization by a multiplier equal to one near an excluded momentum prove the support claim. Extend the left pairing by density. For the scalar boundary, total translation invariance gives (4) and annihilates its dual distribution upon multiplication by any component of $Q_1$. All translation smearings above converge in the relevant Schwartz seminorms since real translations have polynomial cost there.

Let $y_1<\cdots<y_n$ be Euclidean heights. For the joint wave at imaginary heights $r y$ the dual distribution in the real variables equals
$$
                     e^{-r\sum_i y_i E_i}\widehat W_\chi             \tag{5}
$$
on compact frequency tests. Indeed the Cauchy–Riemann equations give the scalar differential multiplier $-\sum_i y_i E_i$ for the $r$ derivative. Interior slice growth and Cauchy estimates justify differentiating on compact positive intervals of $r$. Multiply by the inverse exponential on compact frequency tests, then use the joint tempered boundary as $r\downarrow0$ and equicontinuity of the convergent distributions there.

For $d>0$ choose $a_d(q)$ Schwartz equal to $e^{-d q_0}$ on a neighborhood of $V$. One explicit choice uses a smooth function $\zeta$ zero below zero and one above one,
$$
       a_d(q)=e^{-d q_0}\zeta(q_0+2)
              \zeta(2q_0+5-\sqrt{1+|\mathbf q|^2}) .
$$
For (5) take the product of $a_{r(y_j-y_{j-1})}(Q_j)$ for $j\ge2$ and a compactly cut off $e^{-r y_1 (Q_1)_0}$ equal to that exponential near $Q_1=0$. This is Schwartz by the triangular change of coordinates and agrees on a neighborhood of (4). Consequently (5) holds as a tempered identity with this multiplier, since compact tests determine distributions. The inverse Fourier transform is a smooth function, given by evaluating the boundary dual on the multiplier times the phase of the desired real coordinates. It equals the wave there by continuity. This use of a neighborhood avoids assumptions about normal derivatives of distributions on the cone.

For $Y$ at heights $0<y_1<\cdots<y_n$ and spatial sites $z_i$, set $y_0=0$ and
$$
         \widehat F_{Y,+}(\xi)=
           e^{i\sum_i z_i\cdot p_i}
                   \prod_{j=1}^n a_{y_j-y_{j-1}}(Q_j),\qquad
                \Psi_\chi(Y)=v_\chi(F_Y).                         \tag{6}
$$
Use $\Psi_\chi(1)=\Omega_\chi$. These are genuine Schwartz tests, fixed across characters. For any two such words $Z,Y$ one has
$$
    \langle\Psi_\chi(Z),e^{-T H_\chi}\Psi_\chi(Y)\rangle
                    =\sigma_\chi((\Theta Z)\tau_TY)
                    \qquad(T\ge0).                               \tag{7}
$$
To check $T=0$, the left block transform is the conjugate transform for $Z$ on the reversed, negated frequencies. Its suffix sums are minus the corresponding prefixes of the combined list. On (4) these are the complementary suffix sums, hence lie in $V$. In a neighborhood of (4) all the $\zeta$ factors are identically one. The product therefore gives exactly the exponential for the joint ordered heights $(-y^Z_{\rm rev},y^Y)$ and the correct spatial phases. For $T>0$ insert a common real translation smeared with positive transform $a_T$ on the right block. It is $e^{-T H_\chi}$ by spectral calculus and adds $T$ to every right height. For an empty block use the one-word expectation and vacuum invariance. In particular $\langle\Omega_\chi,\Psi_\chi(Y)\rangle=\sigma_\chi(Y)$. Common shifts in Euclidean time preserve scalar correlations by (5) and total translation invariance, which annihilates $Q_1$ as a multiplier.

**Totality in any open box.** A vector orthogonal to all (6) in one open future box pairs with each list to give a scalar distribution on joint tests. Apply it to (6), allowing also arbitrary real times $u_i$ by adding the phase $e^{i\sum_i u_i E_i}$. This is holomorphic in $u+i y$ for strictly ordered positive heights. It is real analytic in all spatial sites there. In fact each $a_d$ on its support has $q_0\ge-2$ and $|\mathbf q|\le 2q_0+5$, so small complex spatial changes are absorbed by the exponential slack at the given positive increments. This holds in all Schwartz seminorms. First extend from the spatial open box to all spatial sites by real analyticity, then from the open imaginary-time set to the connected ordered tube by holomorphic uniqueness. For each fixed strictly ordered positive $y$ the resulting function vanishes for all real spacetime positions. Its Fourier transform is the paired vector distribution multiplied by the product in (6). The product is nonzero on a neighborhood of the support of the paired distribution. Dividing locally on compact tests proves vanishing of the original pairing. W1 cyclicity and density give totality. A countable list suffices by using rational positions and coordinate tokens at every finite grade, since the projections and grade maps are linear on the indicated coordinates and onto the physical labels. Include the empty word.

## 4. Atoms in all phases and in the ordinary space

For each fixed $Y$, (3) and (7) imply that $c_{\chi,Y}(T)$ tends uniformly in $\chi$ to $\|1_{\{0\}}(H_\chi)\Psi_\chi(Y)\|^2$. Its excess over $|\sigma_\chi(Y)|^2$ in this limit is a continuous nonnegative function on $X$, by continuity at fixed separated configurations. The integral of the excess is zero by the two-slot train with the first slot adjointed. Full support makes it zero at **every** character. By totality this proves (1), since the cone identifies zero energy with joint translation invariance. This argument has used neither a positive spectral edge nor uniqueness in W0. An almost-everywhere conclusion alone would not cover the supplied selected character.

The centered trace and the unit label are independent. A multiple of the unit has constant two-point function, contrary to the positive selected short-distance amplitude. If a phase space were one-dimensional, each field would be a scalar translation-invariant distribution, hence a multiple of the integral. Indeed in Fourier space multiplication by every momentum component annihilates the distribution. The resulting linear functional on this two-dimensional label span has a nonzero kernel, contradicting faithfulness. Thus the centered spaces are nonempty on the stated inputs.

The measurable field of Hilbert spaces can be taken with the countably many total sections of §3. Their Grams are continuous. For each fixed point word, all pairings with this family are continuous and its norm is bounded. Let $\mathcal K$ be the closed span of all the point sections in $\int_X^\oplus\mathcal H_\chi\,d\mu$. The mixture and (7) give precisely the unselected reflected inner product. To see that the span fills the entire direct integral, fix ordered $Y,W$ and take the single word $Y\,\tau_n W$ for large positive integer $n$. We claim
$$
           \Psi(Y\,\tau_n W)\longrightarrow
                        [\,\chi\mapsto\sigma_\chi(W)\Psi_\chi(Y)\,]
                         \quad\text{in norm}.                     \tag{8}
$$
For the weak limit pair with a bounded measurable multiple of a fixed point section $\Psi(Z)$. In the phase correlation the fixed first cluster is $(\Theta Z)Y$. Translate it into strictly negative times by a fixed amount, translating the second cluster as well. It becomes the adjoint of a fixed positive word, so (7) with the intervening delay tending to infinity gives the product of the means by (1). The bounds on both fixed vector norms are uniform in the character. This proves convergence against the indicated total set. The squared norm of the left side in (8) is an ordinary three-slot reading. Its slots after translation are $\Theta W,(\Theta Y)Y,W$ with spacing $n$. The train gives exactly the squared norm of the proposed limit, hence boundedness and strong convergence. Empty words obey the same proof.

Thus $\mathcal K$ is invariant under multiplication by ordered signatures. Their conjugates are also obtained by reflecting whole words and shifting back into the future. They separate characters since arbitrary separated signatures are limits at each character of those at distinct times, using smoothness, translations and permutation. The complex Stone–Weierstrass theorem and density of continuous functions in $L^2(\mu)$ show that $\mathcal K$ contains all bounded measurable multiples of each fixed section. This proves fullness. The holomorphic totality argument in §3 works in this direct integral too, since the uniform seminorm estimate makes $F\mapsto[\chi\mapsto v_\chi(F)]$ continuous, with measurable sections by tensor approximation. Its paired distributions have the same support. Thus a future box of arbitrarily small positive widths suffices even for the unselected completion.

The operator on the integral at time $T$ is fiberwise $e^{-T H_\chi}$ by (7), with measurable matrix elements and strong continuity by dominated convergence. It follows that the invariant space is exactly $L^2(\mu)\Omega$. In particular the ordinary vacuum is simple precisely for a single character. Define $g_\chi$ as the spectral infimum on $\Omega_\chi^\perp$ and $g$ as that on the orthogonal complement of **all** ordinary invariants. Then
$$
                    g=\inf_{\chi\in X}g_\chi .                    \tag{9}
$$
Indeed a common lower carries to the integral. Conversely a nonzero spectral weight in $(0,b)$ at one character is seen by some fixed point word and a nonnegative continuous filter supported inside that interval. The filtered expectation is continuous in $\chi$, since the filter is uniformly approximable by polynomials in $e^{-E}$ on $[0,\infty]$ and (7) applies. Hence the integral sees it as well. There is no loss of exceptional characters.

### 4.1. The same trace has nonzero spectral bands in every phase

There is a stronger nontriviality check on one additional public input, the **all-radii** phase bound in §6. Let $A$ be the source's fixed grade-four centered trace, centered at the selected character. The common adjoint and token lift give $A^\dagger=A$ as a physical label in each phase. Write $F_\chi(r)$ for its two-point function at spatial zero and heights $\pm r/2$. In the all-radii bound take the compact singleton of the pair at distance one, the two fixed grade-four labels and $\delta=1/2$. Uniformly for $\chi\in X$,
$$
 |r^8(F_\chi(r)-F_{\rm sel}(r))|\le 2r^{1/2},
 \qquad r^8\log^2(1/r)F_\chi(r)\longrightarrow A_0=9/\pi^4 .
$$
The second assertion uses the supplied trace test and $\dim_{\mathbb R}\mathfrak{su}(2)=3$. It holds also in the ordinary mixture. Recentering at each phase changes only a bounded constant, since the one-point signatures are continuous on $X$. Plain convergence without the phase bound's power saving would not suffice against the logarithm.

There are positive locally finite energy measures $\lambda_\chi$ on $[0,\infty)$ with
$$
 F_\chi(r)=\int e^{-r E}\,d\lambda_\chi(E),\qquad
 \lambda_\chi((0,R])\ \sim\ \frac{A_0 R^8}{8!\log^2 R}
                    \quad(R\to\infty)
$$
uniformly over this hierarchy. The measures record point-field spectral weights. The calculation gives no eigenvalue count. For $a>0$ multiply the energy measure of $\Psi_\chi(A(a))$ by $e^{2aE}$, where $A(a)$ denotes a single insertion at height $a$. By (7) this gives the claimed transform at $r>2a$. Different $a$ give identical measures by uniqueness of Laplace transforms after a common exponential tilt. The zero atom is $|\sigma_\chi(A)|^2$ by (1). For the asymptotic push the measure to $x=E/R$, multiply by $e^{-x}\log^2 R/(A_0 R^8)$ and then push to $u=e^{-x}\in[0,1]$. All moments of integer degree $j\ge0$ tend uniformly to $(j+1)^{-8}$ by the preceding short-distance law. These are the moments of the pushforward of $e^{-x}x^7\,dx/7!$. Polynomial approximation gives uniform convergence on continuous tests, and squeezing at endpoints of zero limiting mass gives the same on $u^{-1}1_{[e^{-1},1)}(u)$. This proves the displayed formula. For any fixed $0<d<1$ the band $(dR,R]$ therefore carries fraction tending to $1-d^8$ of that weight. In particular **one** sufficiently large fixed energy band has a positive lower weight in every phase, with $R$ chosen after the hierarchy. No conclusion at arbitrarily low energy follows.

The same short-distance law excludes every finite Wick profile of the specified source class at every character. Indeed a single mode in the source's definition, with mass $M$, spatial order $k$ and time order $l$, integrates by polar coordinates to a constant times
$$
       \int_M^\infty e^{-rE} E^l(E^2-M^2)^{(k+1)/2}\,dE .
$$
The angular integral is finite by continuity on the sphere. Above $2M+1$ expand the power in $M^2/E^2$ to a finite order leaving a remainder integrable even after multiplication by $E^q$ for any prescribed integer $q\ge0$. Its transform is $C^q$ through zero from the right, and the bounded lower interval gives an analytic transform. Each retained integer power of $E$ on the tail gives Laurent powers and logarithms. For nonnegative powers differentiate $e^{-(2M+1)r}/r$, and for negative powers take successive primitives, allowing the simple pole to integrate to a logarithm. Hence a finite sum of finite products has an expansion to any prescribed finite order in integer powers of $r$ with polynomial coefficients in $\log r$. For products take $q$ large enough to absorb all other factors' pole orders. After multiplication by $r^8$ this cannot have a nonzero finite limit upon further multiplication by $\log^2(1/r)$. This is the finite-profile exclusion only. It makes no classification of generalized free fields.

## 5. A matched test using only ordinary separated readings

Fix one small bounded open box in strictly positive physical time. Enumerate once, before extracting, the raw coordinate words $Y_j$ of §3 in that box, $j\ge1$. Let $k(T)$ be **any** finite integer function tending to infinity at integer $T\to\infty$. Use $c_j(t),a_j$ as in §1 for the ordinary means and form
$$
 \begin{split}
 D_T &=\sum_{j\le k(T)}2^{-j}
    \frac{c_j(T)-2c_j(T+1)+c_j(T+2)}{1+c_j(0)},\\
 B_T &=\sum_{j\le k(T)}2^{-j}
    \frac{c_j(T)-|a_j|^2}{1+c_j(0)} .                             \tag{10}
 \end{split}
$$
At the cutoffs use the **same** words, rounded sites and mirrored adjoints on the ordinary prescribed torus, and take the means there including the subtraction. Round each original position once, reflect its rounded position and use exactly $mt$ further steps for integer delay $t$. The strictly positive buffer keeps the microscopic stencils off the reflection plane for fine meshes. Each fixed $T$ uses just a finite list at fixed positions and physical separations. The finite reflected forms are nonnegative by reflection positivity, including after centering. Let $R$ be the Wilson transfer with spatial half-weights, temporal integration and vertex projection, divided by this cube’s Perron value. Denote its eigenvalues by $r_i\ge0$. A whole marked word between the original plane and a fixed later boundary gives a kernel $K$ of width $w$ with the same divisor to that power. In an orthonormal eigenbasis the reflected terms have weights $r_i^{s-2w-mt}r_l^{mt}|K_{li}|^2/\operatorname{Tr} R^s$ for exterior $i$ and interior $l$, using the orientation of $K$ from the exterior to the plane. The second difference has nonnegative multiplier $(1-(r_l/r_i)^m)^2$ as in [WM141 (2)](match141.md). At $t=0$ retain the identity on any null interior states. For large periods the fixed marks have spare margins on both sides and the exterior arc has strictly positive length. There is no assumption that these finite thermal returns are nonincreasing.

For a fixed hierarchy the two limiting expressions obey
$$
 \lim_{T\to\infty}-T^{-1}\log D_T=g,\qquad
 \lim_{T\to\infty}-T^{-1}\log B_T=\gamma,\qquad
 \gamma=\begin{cases}g&|X|=1,\\0&|X|>1.\end{cases}                \tag{11}
$$
The first quantity uses the positive spectral measures of $\Psi(Y_j)$ multiplied by $(1-e^{-E})^2$, which removes exactly the atom at zero. The second uses the spectral measures after removing just the global constant line. Totality proves the infima. More explicitly each normalized summand before its weight is bounded by $e^{-gT}$ or $e^{-\gamma T}$. For any strictly larger exponent some fixed word has positive filtered mass below that larger value. It occurs in every sufficiently late list. This proves (11) with no bound on how late. In particular (10) can use $k(T)$ growing more slowly than any iterated logarithm. The test does not require a uniform lower overlap with the bottom of the spectrum.

Here is a version which uses no preferred period extraction. Write $A_T$ for either expression at the cutoff, $h$ for the corresponding edge of (11), and $\mathcal L$ for all obtainable hierarchies along increasing prescribed periods of the fixed run. Then
$$
 \begin{split}
 \lim_{T\to\infty}-T^{-1}\log
       \big(\limsup_{p\to\infty}\lim_{N\to\infty} A_T(N,p)\big)
      &=\inf_{\lambda\in\mathcal L} h_\lambda,\\
 \lim_{T\to\infty}-T^{-1}\log
       \big(\liminf_{p\to\infty}\lim_{N\to\infty} A_T(N,p)\big)
      &=\max_{\lambda\in\mathcal L} h_\lambda .                     \tag{12}
 \end{split}
$$
Use $-\log 0=+\infty$. For fixed $T$ the upper and lower period limits are the extrema over hierarchies, since any subsequence has a further hierarchy and the list is finite. The same extraction property makes the set of all records of the countable list of means and integer returns sequentially compact in the coordinate topology. Given a sequence of records, pick successively later prescribed periods approximating the first $l$ coordinates of record $l$ to $1/l$ after the mesh limit. Refine those periods once. This argument also covers a hierarchy specified by a chosen refinement rule, by retaining its record.

The first equality follows from the common exponential upper and (11) on each fixed hierarchy. For the second let $r$ be the limsup of the exponent on the left. It is at least $\sup h_\lambda$. Take $T_l\to\infty$ realizing $r$ and a minimizing record at each. Pass to a converging subsequence of records. For each fixed $j$ write $u_j(t)$ for the normalized individual expression without $2^{-j}$. It is a positive Laplace transform with $u_j(0)\le1$. At fixed integer $t>0$ for $l$ large, $j\le k(T_l)$ and log convexity on record $l$ gives
$$
                   u_j(t)\le [2^j A_{T_l}]^{t/T_l}.
$$
Thus every $u_j(t)$ on the limit record is at most $e^{-rt}$. The spectral argument of (11) gives $h\ge r$ there. The case $r=\infty$ would kill every positive-energy reading, contrary to nontriviality. This proves attainment and the equality, since the liminf exponent is already at least every fixed $h_\lambda$. No cutoff rate of convergence or interchanged time limit enters.

Consequently it would suffice for a gapped selected phase to obtain $\liminf_p\lim_N D_T(N,p)\le e^{-bT}$ at just an unbounded sequence of integer $T$ and some $b>0$. This actually gives a common phase gap at least $b$ on one hierarchy. The corresponding statement with $B_T$ gives the simple ordinary vacuum as well. Conversely any such hierarchy supplies the indicated bounds. These are direct Wilson criteria on this family. A gap in just the designated phase would not by itself imply the first bound when several characters are present. Neither upper follows from (1).

## 6. Source scope, comparisons and checks

**Inputs.** All Lean file locations below are relative to [the November source at c1bb5a5566b2bad9d593980d470439f815895317](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean). They are mathematical premises read at that revision. No transitive Lean build or independent certification is claimed.

* [Comparators/Existence/Solution.lean, lines 27–75](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/Comparators/Existence/Solution.lean#L27-L75) and YangMills/Existence.lean, lines 20–46 give the fixed family and subsequence quantifiers. Use the fixed-period mesh rows and outer convergence for separated configurations of [WM141 §1](match141.md), specifically YangMills/FiniteVolume.lean, lines 15–42, [Solution/PointReturns.lean, lines 290–343](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/Solution/PointReturns.lean#L290-L343) and YangMills/CutoffTrajectory.lean, lines 30–35 for the period condition. These are needed to interpret (10)–(12) as ordinary Wilson tests.
* YangMills/CorrelationHierarchy.lean, lines 24–53, 117–134 supply the compact metric character space, coverage, full support, permutation, smoothness, character continuity and mixture. Lines 146–158, 161–175, 177–197 give the centered trace, mode class and selected asymptotic. YangMills/LatticeFields.lean, lines 34–47, 50–67, 71–83 give the fixed coordinate tokens, OS involution and induced physical adjoint. YangMills/Phases.lean, lines 19–48 give the trains and separation. Two and three slots suffice here.
* [YangMills/VacuumReconstruction.lean, lines 17–31, 92–149](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/VacuumReconstruction.lean#L92-L149) supplies the common multilinear labels, phase translation action, common adjoint and trace adjoint, faithfulness, joint wave and boundary, slice growth, tensor identities, selected identification and **character continuity of the joint tempered boundary on every test**. Pointwise continuity of Euclidean values alone is not this last input. [YangMills/Wightman.lean, lines 63–115, 127–158, 177–220, 228–269](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Wightman.lean#L228-L269) supplies the spectral representation, forward cone, W1, translation part of W2, and W3. Omit lines 234–236 on vacuum uniqueness as an inference premise. We make no assertion about removing dependencies inside the construction of the other data.
* For §4.1 also use YangMills/Existence.lean, line 37, YangMills/ShortDistance.lean, lines 42–43, 98–99 and [YangMills/FieldMeasurements.lean, lines 17–22](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/FieldMeasurements.lean#L17-L22). The phase estimate is for every sufficiently small radius and the same two labels on every branch. The selected subtraction stays fixed when comparing.

**Overlap.** The source already treats the zero-energy problem internally. Compare [YM/EveryPhase/Average.lean, lines 5–20, 88–92, 149–156](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/EveryPhase/Average.lean#L149-L156), [YM/EveryPhase/Light.lean, lines 43–131, 197–233](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/EveryPhase/Light.lean#L197-L233), [Decay.lean, lines 172–188](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/EveryPhase/Decay.lean#L172-L188) and [Vacuum.lean, lines 48–80, 115–154](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/EveryPhase/Vacuum.lean#L48-L154). These use localization of a time-averaged commutator for compactly supported word sums, an annular bound, integration and internal almost-everywhere uniqueness to give an inverse square bound and extend vacuum uniqueness to every phase. The [V.3 overview, Propositions V.3.1–2](https://mgubi.org/yang-mills-informalization/outline/units/V-3.html) helped locate the comparison, whose October links are distinct from the November files read above. There is no novelty claim for phasewise uniqueness or the inverse square exponent. The derivation here takes the equal-time derivative on arbitrary joint Schwartz tests, recovers the exact separated Euclidean point vectors, and uses the public trains for the atom and the entire direct integral. It gives a way to apply those data to the two different edges in (12).

For a separate comparison, Maximilian Duell, [arXiv:1603.07512v2, pp. 4, 14, (HK1)–(HK6) and Theorem 11 (24)](https://arxiv.org/pdf/1603.07512v2), states the Araki–Hepp–Ruelle spacelike estimate for bounded local operators smooth under translations in a net with vacuum uniqueness. That estimate is not used to infer uniqueness or continuity here. Locality in (2) is applied to smeared fields on the common domain before completing vectors.

**Controls.** For the ordinary massless scalar in four spacetime dimensions the unit point spectral density is $E\,dE/(4\pi^2)$ by the radial mass-shell integral. A mark at positive height $a$ has return $1/[4\pi^2(T+2a)^2]$. This saturates the power in (1) and has edge zero. With a massive free scalar and a positive mixture of two opposite nonzero constant shifts of its field, each phase has edge $M>0$. The mixture has a visible static label, so (10) gives rates $M$ and zero respectively for a total list. Neither is a Wilson example. As a purely spectral warning, masses $\nu_n=\delta_{(1/n,0)}$ converge weakly to a static atom. Their energy-weighted spatial projections are singular, violating the locality consequence of (2). Mere pointwise continuity of finite-delay returns cannot replace the uniform estimate.

[Finite checks](match144.py) cover Fourier signs, the paired suffix supports, the logarithmic band moment calculation, the two rates and adverse moment lists. They evaluate no Wilson continuum integral. The phase gap and the one-character question remain open, as does uniqueness across extractions. No result is transferred to [AP138](application138.md), whose running and volume order are different.
