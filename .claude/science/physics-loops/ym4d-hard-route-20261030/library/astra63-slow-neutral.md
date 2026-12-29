*Row 2754, gpt-6.3-astra max, state after its second session, 29 December 2026, 17:13 UTC. Written by the author, NOT CHECKED by another model, Lean drafts not run. The job goes on; the final file will replace this one.*

# Slow neutral response in the Wilson measure

> **Proposed prompt for David Brydges** (my reconstruction, not a quotation)
>
> Start with exact local gauge integration. Keep the averaging from every side of a square before estimating what passes to its neighbor. Charged bounds miss singlets, fast-mode bounds leave the infrared untouched, and a spectral test alone says nothing about the Wilson weight. Prove a volume-uniform estimate at order-one coupling for a slow observable, isolate the point where light fails, and track the scale dependence needed for iteration.

## Current summary

**ARGUED.** Keep the Jaffe–Witten target. A slowly varying source can have a large contact response. The sharper question is how much of the neutral response survives propagation between separated supports. A bound at fixed bare coupling has to be distinguished from a bound at fixed physical distance on a continuum trajectory.

**PROVED on paper, new main result in §§12–17.** Use the **isotropic** SO(3) Wilson law with plaquette exponent $(b/8)\operatorname{Tr}U_p$, $0<b=4/g^2\le4/3$. For every periodic spatial box with sides at least four the physical transfer has second eigenvalue divided by the first at most $e^{-1/16}$, improved to $e^{-1/10}$ on even sides. The centered normalized plaquette sum at zero spatial momentum has a nonzero infinite-volume correlation at every finite time. On the equal-step lattice with spacing $a$ it satisfies
\[
   0<G_{\rm ph}((j+k)a)\le e^{-k/10}G_{\rm ph}(ja).
\]
Thus even at an arbitrarily late start an extra eleven spacings divide the surviving response by more than three. Light violates this (§9). The proof uses the actual four-link conditional laws in all orientations. It gives an auxiliary heat-bath gap $>1/50$ even at independently varying plaquette coefficients. Equation (57) allows small new interactions coupling different times.

**PROVED on paper, slow force in §§18–19.** For the same bare range the fixed-wall response has operator norm at most $3600e^{(3-D)/16}$ at separation $D>1$ in lattice units, with no area factor. Equation (62) estimates the full coarse log density after integrating out links. For walls observed through rotation heat noise, (63) bounds the summed squared response after the posterior filter $m/(m+L)$, uniformly down to arbitrarily slow rates. Its square root integrated in noise in the $L^2$ sense costs at most $C(1+\sqrt{|I|})e^{-cR}$ times the standard deviation of the interior reading. The estimate uses the gap with any set of clean links fixed. It needs no gap hypothesis for the noisy posterior.

**PROVED on paper, §§3–5 and 8–9, a different time spacing.** Consider SO(3) at spatial spacing $a$, $0< b=4/g^2\le13/10$. Average the centered magnetic plaquette over a spatial slice with normalization $N^{-3/2}$. For the infinite-space vacuum time correlation of this zero-momentum reading I obtain
\[
            0<G_{\rm ph}(t+s)\le e^{-16s/(13a)} G_{\rm ph}(t) .
\]
Increasing time by at least $a$ therefore cuts the remaining response to less than one third, however late one starts. A photon has ratio tending to one at each fixed increment (§9). The estimate holds also in every periodic spatial cube of side $N\ge4$. There is a positive, volume-independent amount of spectral weight at bounded energy in lattice units, so the observable survives. The bounds apply to the continuous-time plaquette Hamiltonian (1) and to the **exact four-dimensional Wilson action** (9) with sufficiently fine positive time spacing independent of spatial volume. The time and spatial volume limits can be taken together (§9.1).

**PROVED on paper, wider scope.** The lower energy bound is for *all* invariant states off the vacuum in those cubes. For (1) it is $(4g^2/a)\sqrt{\Delta}$ with $\Delta$ in (31). Equation (25) controls sums of the low energies and hence the thermal trace on periodic boxes (27). Equation (30) bounds all orders of connected magnetic response with spatial and temporal exponential weights, even at varying source. Section 10 gives the allowance for extra spatial interactions. Equations (3) and (10) are the simpler starting estimates, improved in §8.

**Mechanism.** Gauge invariance fixes the spin probabilities at a shared link. Cauchy–Schwarz sums over every other link, even in a product of large overlapping networks. This controls the logarithm of the vacuum and then propagation of perturbations. The finite-step proof keeps the exact electric multipliers. Their high-spin tail is controlled separately, before passing to any limit.

**FAILED / open.** Both ranges concern **bare** parameters. The isotropic endpoint has $g^2=3$. Quadratic normalization does not identify this theory with the SU(2) fundamental action. Neither a renormalized crossover bound nor a four-dimensional continuum gap follows. The earlier logarithmic expansion still fails at $b=4/3$ and does not give the equal-step bound. No money, account or owner action was needed.

**PROVED on paper, §11.** The cubic return of the log vacuum to a single spin-one square cancels exactly. The fourth-order pressure coefficient is strictly positive. Equations (35)–(36) give the signed calculation and the size of the saving.

**PROVED on paper, all couplings in §20.** Straight products along a grid of length $L$ lose their low-energy overlap even with bare coefficient growing as $O(\log L)$ in a fixed coarse box. Equation (72) bounds that weight for a neutral spatial sum. This warns against inferring a physical gap from a nearly Haar coarse density.

**Checkpoint.** Author's written proofs, no independent review. The integer and rational comparisons in §§13–14 were computed exactly. The Lean sources are unrun. Session four starts from SHA-256 prefix 10b187d205586b3c. It takes up the wide tube left after (73), including the fluctuations of the transverse frames. The supplied snapshot is identified in the source list. No release theorem enters the proof.

## 1. Choice of target

**CITED.** Jaffe and Witten §4 also require the identification and short-distance behavior of the fields. I see no defect in the goal. A long bare length or a bound in a fixed lattice phase does not settle their question. The log of a vacuum wave function lets us work at infinite time with the interacting density, with no comparison to a flat exterior. The electric energy on the full spatial field replaces the conditional diffusion of row 2746. In particular its time is specified by the Hamiltonian.

**Definition.** Use the periodic cubic graph of side $N\ge4$ with positive coordinate links $E$ and elementary squares $P$, $|P|=|E|$. Each link carries a rotation, with product probability Haar measure. Reverse a link by inversion. A gauge transformation acts at the two ends by left and inverse right multiplication. Use the invariant Hilbert space and set
\[
 D=\sum_e D_e,\qquad D_e=-\tfrac12\sum_{i=1}^3 X_{ei}^2,\qquad
 W_p=\tfrac13\operatorname{Tr}U_p,\qquad
 H=\frac{g^2}{a}\left[D+h\sum_p(1-W_p)\right],
 \qquad h=\frac{3}{2g^4},\quad b=\frac4{g^2}.                 \tag{1}
\]
Here $U_p$ is the ordered product, $X_i$ generate rotations of angle $t$ about orthogonal axes, $a$ is the spatial spacing, and $g>0$. We use the standard electric Casimir and the Wilson magnetic potential in the defining representation of SO(3). For a rotation by $\theta$ the potential $1-W$ is $2(1-\cos\theta)/3$, with quadratic coefficient $1/3$. Thus $(3/2)(1-W)$ and $4(1-\cos(\theta/2))$ have the same quadratic coefficient $1/2$. This explains the convention for $g$. The symbol $b$ is a comparison of normalizations. It is **not** an identification of the isotropic Wilson measures. The proof will use the potential at *all* angles.

## 2. Sum over the other links before paying for the marked one

**PROVED.** A network $F$ assigns a spin $j_e=0,1,\ldots$ to each link and at each vertex a unit invariant tensor in the product of its incident spaces, using duals at opposite ends. Contract the tensors using the representation matrices along the links. Overall scalar coefficients are kept outside. For such a network put
\[
 c_j=j(j+1)/2,\qquad d_j=2j+1,\qquad
 C(F)=\sum_e c_{j_e},\qquad D_e F=c_{j_e} F .
\]
The spin facts needed here can be seen on the double cover. Spin $j$ is the symmetric power of degree $2j$ of the two-dimensional representation. The weights for rotations are $-j,\ldots,j$ in steps of one. Raising and lowering connect adjacent monomials and the summed negative squares have eigenvalue $j(j+1)$ by acting on the highest monomial. More explicitly, in a basis of weights the self-adjoint generators $J_i$ satisfy $[J_1,J_2]=iJ_3$ and cyclic permutations, so $J^2=J_-J_++J_3(J_3+1)$ with $J_\pm=J_1\pm iJ_2$. Successive lowering from weight $j$ has squared factors $(j+m)(j-m+1)$ at weight $m$. Splitting off such strings by orthogonal complements decomposes any finite unitary tensor product here. The weights are integral since a full turn is the identity. Multiplying the two weight lists and subtracting the strings from the top gives $j\otimes l=\bigoplus_{k=|j-l|}^{j+l} k$, once each. The spin-one matrix entries separate rotations. Thus polynomials in them are dense by Stone–Weierstrass. Averaging over all vertex groups projects at each vertex onto invariant tensors, so finite network sums are dense in the invariant space. These same expansions diagonalize the electric operator, with finite multiplicities below any fixed energy. We use its nonnegative self-adjoint realization.

**PROVED.** $|F|\le1$. For arrays at the vertices joined by an index per edge, the sum of the absolute products is at most the product of their Euclidean norms. Sum one index first by Cauchy–Schwarz on its two endpoints, replacing each endpoint array by its norm over that index. Iterate. For $F$ absorb each unitary matrix into one endpoint before doing this. In particular $W_p$ has a single representation with coefficient $3$, since the four normalized bivalent tensors each contribute $1/\sqrt3$ to the trace. A nonconstant network has $C(F)\ge4$. Its support has no vertex of degree one, so contains a cycle and the girth is at least four.

Write $\|\cdot\|_1$ for the sum of absolute coefficients of a *specified expansion*, never requiring unique coordinates. Define
\[
 \Gamma_e(F,G)=\tfrac12[(D_e F)G+F(D_e G)-D_e(FG)]
               =\tfrac12\sum_i (X_{ei}F)(X_{ei}G),\qquad
 \Gamma=\sum_e\Gamma_e .
\]
**PROVED, local estimate.** There is an expansion satisfying
\[
 \|\Gamma_e(F,G)\|_1\ \le\
 B(j,l):=\sum_{k=|j-l|}^{j+l}\frac{d_k}{d_jd_l}
                   \frac{|c_j+c_l-c_k|}{2}
 \ \le\ \frac59 c_j c_l,                                    \tag{2}
\]
where $j,l$ are the spins on $e$. The same expansion without the multiplier gives $\|FG\|_1\le1$.

**Proof.** At every edge of the product use the orthogonal tensor product decomposition at the two ends, dual to one another. The new link matrix is block diagonal. For each vertex $v$ let $r_v$ be the array of norms of the projected tensor, indexed by the output spins on all incident links. Its squared norm is one by orthogonality. Divide each nonzero tensor by its norm, omitting zeros. The coefficient for a full output assignment is the product of the corresponding $r_v$'s. The preceding array bound sums them to at most one.

Now fix the output spin $k$ on just $e$. At each endpoint the squared norm of the restricted array is exactly $d_k/(d_jd_l)$. Indeed, tracing out the other legs in the rank-one density of a unit invariant tensor gives a matrix commuting with the irreducible action. It is $I/d_j$ by Schur's lemma and trace one. For the product of the two input tensors the density is $I/(d_jd_l)$, and projection to spin $k$ has rank $d_k$. The other projections sum to the identity. Cauchy–Schwarz on all remaining edges therefore gives at most $d_k/(d_jd_l)$, using the square root at each end. Acting with $\Gamma_e$ multiplies by $(c_j+c_l-c_k)/2$. This proves the first inequality even for coincident supports.

For the second inequality a zero spin gives zero. At $j=l=1$ the dimensions are $1,3,5$ and the absolute multipliers are $1,1/2,1/2$, giving $5/9$. In general the second moment of the signed multiplier under these probabilities is $c_j c_l/3$. In fact the multiplier operator is $-\tfrac12\sum_i J_i^{(j)}\otimes J_i^{(l)}$. The normalized trace of $J_iJ_r$ is $2c_j\delta_{ir}/3$ by rotation invariance and the Casimir identity. Squaring and tracing proves the moment formula. If either nonzero spin is at least two and the other is positive, $c_jc_l\ge3$. Cauchy–Schwarz then gives even $B\le c_jc_l/3$. This is the first use of the global form of the group. Half-integer representations would change the price.

## 3. The vacuum and the entire neutral spectrum

**PROVED on paper.** Put $A=3h=9b^2/32$, $\kappa=5/9$. If $4\kappa A<1$, the ground state in (1) is simple. Every other invariant level exceeds its energy by at least
\[
 m_*=\frac{4g^2}{a}\sqrt{1-5b^2/8}.                         \tag{3}
\]
All constants here are independent of $N$. This includes states with zero spatial momentum and arbitrary winding. No statement about existence of a limit as $a\downarrow0$ enters this theorem.

**Proof.** Drop the additive constant and work in units $g^2/a$, writing $V=h\sum_p W_p$. Use real networks (the integer spins have real models, for instance the symmetric traceless tensors of rank $j$ in three dimensions, of dimension $2j+1$ with highest vector $(e_1+i e_2)^{\otimes j}$). Equivalently take conjugate pairs throughout. Let $Q$ drop the all-zero spin, i.e. subtract the Haar mean. Set
\[
 S_1=D^{-1}QV,\qquad
 S_n=D^{-1}Q\sum_{r=1}^{n-1}\Gamma(S_r,S_{n-r}) .
\]
These are finite sums. Expand each term by (2), averaging the expansions over translations and cubic symmetries at each order. This represents the same functions by induction, including when some links are inverted. For a sum $R=\sum_\alpha r_\alpha F_\alpha$ write
\[
 s_e(R)=\sum_\alpha |r_\alpha|\,c_{j_e(\alpha)},\qquad
 s(R)=|E|^{-1}\sum_e s_e(R).
\]
After symmetrization every $s_e=s$. Since $D^{-1}$ divides each nonconstant coefficient by its *total* electric energy,
\[
 s(S_1)= A,\qquad
 s(S_n)\le\frac{\kappa}{|E|}\sum_{r=1}^{n-1}\sum_e
            s_e(S_r)s_e(S_{n-r}).
\]
The factor $1/|E|$ uses spatial symmetry only for the vacuum. No restriction of this kind will be made on the excitation. Summing gives
\[
 s_e(S)\le u=\frac{1-\sqrt{1-4\kappa A}}{2\kappa},
 \qquad S=\sum_{n\ge1}S_n .                                  \tag{4}
\]
Indeed the scalar majorant has coefficients given by the same recursion with equality, the Taylor series of the small root of $u=A+\kappa u^2$. The nonnegative series converges also at the endpoint by increasing the argument to it.

At fixed volume $\sum_\alpha |r_\alpha| C(F_\alpha)$ is finite for this expansion of $S$. One generator on a link costs at most $j_e$ in operator norm, as follows from the weight list. Two cost at most $j_e j_f\le 2C(F)$, also for coincident links. The contraction proof of $|F|\le1$ applies to these insertions. Thus $S$ has two continuous derivatives, and all operations in
\[
 DS=Q[V+\Gamma(S,S)],\qquad
 e^{-S}(D-V)e^S=\epsilon + L,\qquad
 L=D-2\Gamma(S,\cdot),\qquad
 \epsilon=-\int (V+\Gamma(S,S))\,dU                           \tag{5}
\]
are justified by absolute convergence. Here $dU$ denotes probability product Haar. The energy identity for smooth $f$ is
\[
 \langle e^S f,(D-V-\epsilon)e^S f\rangle
   =\tfrac12\int e^{2S}\sum_{e,i}|X_{ei} f|^2\,dU .
\]
This follows by the product rule and integration by parts. The potential is bounded at each finite volume, and the electric form has the finite networks as a core on invariants. Multiplication by $e^{\pm S}$ preserves the first derivative form domain since both functions and their first derivatives are bounded. The identity extends by closure. A zero derivative function is constant on the connected product, also by the electric expansion. Hence $e^S$ is the unique ground vector up to scalar. Under the weight $e^{2S}dU$ the operator $L$ is self-adjoint by this conjugation, with compact resolvent since $V$ is bounded and $D$ has compact resolvent.

Here is the step that excludes *every* low mode. Fix real $0<z<4(1-2\kappa u)$. For a nonconstant network $F$,
\[
 \|2Q\Gamma(S,(D-z)^{-1}F)\|_1
    \le 2\kappa u\,\frac{C(F)}{C(F)-z}
    \le\frac{2\kappa u}{1-z/4}<1 .                            \tag{6}
\]
For any finite invariant sum $R$ start with $R_0=QR$ and successively take $R_{n+1}=2Q\Gamma(S,(D-z)^{-1}R_n)$. Apply (6) term by term to the expansions, so that there is no issue of equivalent network representations. The series $f=\sum_{n\ge0}(D-z)^{-1}R_n$ has summable total energy times absolute coefficient, hence is $C^2$. It satisfies $(L-z)f=R+\text{constant}$. If $z$ were an eigenvalue, an eigenvector in the weighted space would be orthogonal to constants, hence to every $R$ by self-adjointness. The $R$'s are dense since the weight and its reciprocal are bounded at fixed volume. This contradiction proves (3).

**PROVED, example of the response.** In the normalized vacuum let $M_N=N^{-3/2}\sum_x (W_{12}(x)-\langle W_{12}(x)\rangle)$. More generally take any bounded centered gauge-invariant slice reading $M$ including arbitrarily slow Fourier packets. At time separation $t\ge0$,
\[
 0\le \langle M^* e^{-t(H-E_0)}M\rangle
       \le e^{-m_*t}\langle |M|^2\rangle .                    \tag{7}
\]
This follows by the spectral resolution, with $E_0$ the ground energy. It distinguishes contact variance from transmission. There is even a size bound for the example. For each link parallel to axis 1 or 2, at most two terms have nonzero derivative. Each single trace divided by three has gradient length at most $2/3$ by the angle formula (or differentiating the trace in the three axes). There are $2N^3$ such links. The preceding energy identity and (3) yield
\[
       \langle |M_N|^2\rangle \le
           \frac{4}{9\sqrt{1-5b^2/8}} .                      \tag{8}
\]
Indeed the Dirichlet energy in units $g^2/a$ is at most $16/9$. The variance is positive since the density is everywhere positive and the plaquette sum changes when just one link moves from the identity with all others fixed.

## 4. A positive time spacing with the Wilson density

Use the same spatial graph and the Wilson weight on a four-dimensional cylinder with spatial spacing $a$, time spacing $\delta a$ and plaquette exponents
\[
 B_s W_p=\frac{3\delta}{2g^2}W_p,\qquad
 B_t W_p=\frac{3}{2g^2\delta}W_p,\qquad
 \tau=g^2\delta,\quad x=1/\tau .                                \tag{9}
\]
Both use the defining trace of SO(3). The geometric mean of the coefficients of $W$ is $3b/8$. The coefficient of $\cos\theta$ on a temporal plaquette is exactly $x$.

**PROVED below.** At every fixed $0<b<\sqrt{8/5}$ and every $0<\mu<4\sqrt{1-5b^2/8}$, for all sufficiently small $\tau>0$ independent of $N$, the ratio of the second to first invariant eigenvalue of the one-step Wilson transfer is at most
\[
                        \exp(-\mu\tau).                         \tag{10}
\]
In particular the decay in time units of (9) is at least $\mu g^2/a$. Convergence of a Hamiltonian approximation separately in each finite volume would not give the uniform quantifier.

### 4.1 Exact electric multipliers

**PROVED.** On invariants the transfer, up to an irrelevant scalar, is
\[
 T=e^{\tau V/2} P e^{\tau V/2},
 \qquad P=\prod_e P_e=e^{-\tau\Lambda},\qquad
 \Lambda=\sum_e\Lambda_e,\quad \Lambda_e F=\lambda_{j_e}F .
                                                                  \tag{11}
\]
The temporal links implement a gauge average on the next slice, absorbed into its variables by Haar invariance. Each remaining convolution $P_e$ has normalized density proportional to $\exp(x\cos\theta)$. On spin $j$ it acts by the mean $r_j$ of $\chi_j/d_j$ by centrality. Set $\lambda_j=-x\log r_j$. Below we prove
\[
 \lambda_0=0,\quad
 \frac{c_j}{1+j/x}\le\lambda_j,\qquad
 0<\lambda_i-\lambda_{i-1}\le K i,\qquad
 \lim_{x\to\infty}\lambda_j=c_j\quad(j\text{ fixed}).           \tag{12}
\]
The bounds are for $i\ge1$ and all sufficiently large $x$, with one constant $K$.

The Haar variable $u=\cos\theta$ has density proportional to $w(u)=(1-u)^{1/2}(1+u)^{-1/2}$ by projecting the unit quaternion sphere ($u=2q_0^2-1$). The normalized character is a polynomial of degree $j$ by the weight sum $1+2\sum_{l=1}^j\cos(l\theta)$ divided by $d_j$. It is orthogonal to lower polynomials by integrating the sine sums with weight $\sin^2(\theta/2)$. Thus
\[
 w(u)\chi_j(u)/d_j =
 \frac{(-1)^j}{2^j(3/2)_j}\left(\frac{d}{du}\right)^j
             [(1-u^2)^j w(u)] .
\]
Here $(y)_j=y(y+1)\cdots(y+j-1)$ with empty product one. The product rule gives a polynomial times $w$ on the right. Integration by parts gives orthogonality since derivatives of order below $j$ of the bracket vanish at both ends. The limiting polynomial value at 1 is one. Integrating against $e^{xu}$ proves strict positivity and gives
\[
 q_i=\frac{r_i}{r_{i-1}}=\frac{x\,{\mathbb E}_i(1-u^2)}{2i+1}
     =1-\frac{2i}{2i+1}{\mathbb E}_i(1-u),
 \quad
 d{\mathbb P}_i\ \propto\ e^{xu}(1-u^2)^{i-1}w(u)\,du .
\]
The second identity integrates the derivative of $(1-u^2)$ times the density, giving $x(1-u^2)-1-2iu$ after dividing by the density. Thus $q_i\le (x/i)(1-q_i)$ and $-x\log q_i\ge i/(1+i/x)$. Summation gives the lower bound.

For fixed $i$, $x\mathbb E_i(1-u)\to i+1/2$. Change variables to $v=x(1-u)$, giving the gamma weight $e^{-v}v^{i-1/2}$ times $(2-v/x)^{i-3/2}$ on $[0,2x]$. On $[0,x]$ use dominated convergence and on the remainder bound the exponential by $e^{-x}$, with at most a polynomial times an integrable endpoint singularity. This proves the limit in (12) and treats $i=1$ in the upper bound. For $i\ge2$ the extra factor with the cutoff is decreasing, so $\mathbb E_i(1-u)\le(i+1/2)/x$ by the nonpositive covariance of oppositely monotone functions (use two independent samples). Hence for $i\le x/2$ one has $-x\log q_i\le2i$. Finally integrating the derivative with an extra factor $u$ gives
\[
 (2i+1)\mathbb E_i u^2
   =1-\mathbb E_i u+x\mathbb E_i[u(1-u^2)] .
\]
Hence $\mathbb E_i(1-u^2)\ge(2i-1)/(x+2i+1)$, so for $i>x/2$ and $i\ge2$, $q_i\ge x/(10i)$. The inequality $\log y\le y$ now suffices. This proves (12).

### 4.2 The logarithm of a convolution acting on an exponential

For one link $e$ and $n\ge2$ define
\[
 B_{n,e}(F_1,\ldots,F_n)=
 -\frac1{n!}\sum_{I\subset\{1,\ldots,n\}}(-1)^{n-|I|}
 \left(\prod_{r\notin I}F_r\right)\Lambda_e
 \left(\prod_{r\in I}F_r\right).
                                                                  \tag{13}
\]
Define $B_n=\sum_e B_{n,e}$. Expanding both exponentials gives
\[
 -e^{-R}\Lambda e^R=-\Lambda R+\mathcal B(R),
 \qquad \mathcal B(R)=\sum_{n\ge2} B_n(R,\ldots,R).              \tag{14}
\]
On the left $\Lambda$ acts on the function $e^R$. We do not assume positivity of $e^{-s\Lambda}$ at intermediate $s$.

**PROVED, uniform bound on (13).** For network inputs with spins $j_1,\ldots,j_n$ at $e$ there are expansions with
\[
 \|B_{n,e}(F_1,\ldots,F_n)\|_1
      \le K_n(x)\prod_r \lambda_{j_r},
 \quad
 \Phi_x(y)=\sum_{n\ge2} K_n(x)y^n ,
 \quad
 \Phi_x(y)\longrightarrow \kappa y^2,\quad
 \Phi_x'(y)\longrightarrow 2\kappa y                          \tag{15}
\]
uniformly on bounded $y\ge0$. The $K_n$ can be chosen nonnegative. The large-spin part matters since $D$ and $\Lambda$ are not uniformly close relative to $D$.

For $n=2$ apply the proof of (2) with $\lambda$ in place of $c$, defining $K_2$ as the supremum of the resulting ratio for positive spins. At fixed labels the bound tends to that in (2). For $j\ge l\ge1$, $|k-j|\le l$ and (12) show the absolute multiplier is at most a constant times $j l$. Also
\[
                 \frac{j}{\lambda_j}\le\frac2{j+1}+\frac2x .  \tag{16}
\]
Thus the large-label ratios vanish as the larger label and $x$ go to infinity. The pair $1,1$ attains the limiting supremum.

For $n\ge3$, work on the product of the incident representation spaces at **one** end of $e$. Write $\Lambda(I)$ for the operator there that acts by $\lambda_k$ on total spin $k$ of the factors in $I$, tensored with identity on the remaining factors. Put $\Lambda(\varnothing)=0$. This realizes $\Lambda_e$ on that partial product since it projects onto the total-spin blocks of the link matrix. In particular the alternating sum can be performed before taking norms. Insert
\[
             -\frac{1}{n!}\sum_I (-1)^{n-|I|}\Lambda(I)
                                                                  \tag{17}
\]
in the product vertex tensor there. It commutes with the simultaneous rotation, hence preserves invariance. Its operator norm bounds the resulting coefficient sum. Indeed, decompose all product links into orthogonal irreducible copies, including a shared copy index at both ends whenever a spin repeats. The unitary link matrices are identities on copy spaces. The array argument of §2 now costs at most the norm of the one changed vertex tensor. All others have norm one. Partial-spin operators for different subsets need not commute.

If any $j_r=0$, (17) vanishes by pairing subsets. Otherwise list the spins in decreasing order. Group terms by adding or omitting the second factor. The two nested total spins have commuting Casimirs since the old Casimir commutes with the old three generators and with the added ones. On simultaneous blocks the old spin is at most $(n-1)j_1$ and the change is at most $j_2$. By (12) the difference in eigenvalues is at most $K n j_1 j_2$. Thus (17) has norm at most $2^{n-1}K n j_1j_2/n!$. Dividing by the product of the $\lambda$'s gives a bound of the form $C^n n/n!$ by (12), (16). For fixed $n$ it tends uniformly to zero in the joint tail $j_1,x\to\infty$. At bounded spins the operator tends to zero too. Replacing the multipliers by $c$ makes the Casimir of a sum quadratic, involving at most two input labels per term, and the alternating sum annihilates each term. This proves (15) by taking the suprema for $n\ge3$ and using the factorial bound for both series.

**PROVED, convergence in (14).** At fixed volume use expansions with summable absolute coefficients times $1+L(F)$, where $L(F)=\sum_e\lambda_{j_e}$. In a product of $n$ networks the largest $L$ of any output is bounded by $K n^2\sum_r L(F_r)$, since each output spin is at most $n$ times the largest local input spin, $\lambda$ is increasing, and (12) implies $\lambda_{nj}\le C n^2\lambda_j$. For the last inequality one can directly compare increments at fixed $x$ as follows. The lower bound per increment is $x\log(1+i/x)$. For $i>x/2$ we proved the upper bound $x\log(10i/x)$, at most a constant times $x\log(1+i/x)$, and for smaller $i$ use $2i$. Group the increments of $\lambda_{nj}$ into $j$ sets of $n$, using $\log(1+ny)\le n\log(1+y)$. Thus products and exponentials converge with the required multiplier by the array bound and factorials. The closed $L^2$ multiplier $\Lambda$ acts termwise. This also justifies differentiation of (14) along any such expansion.

### 4.3 A periodic solution and the decay of its perturbations

**PROVED.** Use $\mathcal T=e^{\tau V}P$, similar to $T$. Between two successive multiplications by $e^{\tau V}$ solve, modulo constants,
\[
 \dot R=-\Lambda R+Q\mathcal B(R),\qquad
 R(0)=R(\tau)+\tau V,\qquad QR=R.                            \tag{18}
\]
Here $V$ has zero Haar mean. All expansions in (18) have fixed network tensors and time-dependent scalar coefficients. For their size take
\[
 p_e(R)=\sum_\alpha \lambda_{j_e(\alpha)}
                      \sup_{0\le s\le\tau}|r_\alpha(s)|,\qquad
 p(R)=|E|^{-1}\sum_e p_e(R).
\]
Symmetrize each homogeneous order as before so all these link sizes are equal. For a single coefficient with $L>0$ and a source $d(s)$, the periodic solution with no jump is the integral of $e^{-Lr} d(s-r)$ for $r\in[0,\infty)$ using periodic extension. Hence its supremum times $L$ costs at most $\sup |d|$. For a jump of size $\tau v$ and no source the solution is $\tau v e^{-Ls}/(1-e^{-L\tau})$. Only the plaquette occurs in the jump. In particular its price in $p$ is
\[
             A_x=A\,\frac{4\lambda_1\tau}{1-e^{-4\lambda_1\tau}}.
\]
This charges the extra cost of the time discretization only at the input.

Construct $R$ in positive degrees of the jump. Degree one is the jump solution. At each higher degree take the periodic solution with source the corresponding part of $Q\mathcal B(R)$ built from lower degrees. The bound (15), summed first over the marked link, majorizes the resulting sizes coefficientwise by the power series in $t$ solving $y=t A_x+\Phi_x(y)$. Fix $\mu$ as in (10). Choose $v>u$ sufficiently close to the smaller root in (4) that
\[
 A+\kappa v^2<v,\qquad 4(1-2\kappa v)>\mu .
\]
By (12), (15), for all sufficiently large $x$,
\[
 A_x+\Phi_x(v)<v,\qquad
 \eta=\Phi'_x(v)<1,\qquad 4\lambda_1(1-\eta)>\mu .             \tag{19}
\]
Iteration of the scalar equation at $t=1$ from zero stays below $v$, and each coefficient stabilizes after finitely many iterations. Thus the construction converges with $p_e(R)\le v$. At fixed volume this is absolute convergence in the expansion norm of §4.2 since $L\ge4\lambda_1$ away from constants. The equations give uniformly summable first time derivatives in the unweighted coefficient sum on the open step, with one-sided limits. They prove (18).

By (14), $\partial_s e^{R(s)}=-\Lambda e^{R(s)}+d(s)e^{R(s)}$ with scalar $d(s)$ from centering. Projecting on each electric eigenspace and solving the scalar equation gives $e^{R(\tau)}$ proportional to $P e^{R(0)}$. Thus $\psi=e^{R(0)}>0$ is an eigenfunction of $\mathcal T$ with eigenvalue $\rho>0$. It is the leading one. Indeed
\[
             M f=\frac{\mathcal T(\psi f)}{\rho\psi}
                 =\frac{P(\psi f)}{P\psi}
\]
is Markov, reversible under the probability $\pi$ proportional to $\psi^2 e^{-\tau V}dU$ by symmetry of $P$. It is a contraction there by Jensen's inequality, with a strictly positive kernel and simple invariant eigenvalue (zero integrated squared difference implies constancy). It is compact and nonnegative by (11), since its conjugate is $T/\rho$ and the continuous transfer kernel is square integrable.

**PROVED, linearized evolution.** A perturbation $f$ of the logarithm evolves modulo constants by
\[
 \dot f=-\Lambda f+Q\mathcal B'(R) f .
\]
The second term sends a single nonconstant network $F$ into a sum of absolute coefficients at most $\eta L(F)$ by (15) and the $n$ placements of $F$. This does not require symmetry of $f$. Apply the integral equation with free factor $e^{-s L(F)}$ separately to each network. From a centered finite sum $f_0$ write $f^{[0]}=e^{-s\Lambda}f_0$ and obtain $f^{[k+1]}$ by integrating the source $Q\mathcal B'(R)f^{[k]}$ against the free factor from time zero. For $\alpha=\mu$ put
\[
 I_k=\int_0^\tau e^{\alpha s}
             \sum_F L(F)|f^{[k]}_F(s)|\,ds,\qquad
 d=1-\alpha/(4\lambda_1)>\eta .
\]
Separate occurrences of a network are counted separately. Direct integration of the absolute scalar equations gives
\[
 e^{\alpha\tau}\|f^{[k]}(\tau)\|_1+d I_k
 \le
 \begin{cases}
 \|f_0\|_1 & k=0,\\
 \eta I_{k-1} & k>0 .
 \end{cases}                                                   \tag{20}
\]
Indeed $L-\alpha\ge dL$ termwise. The same inequalities hold with any earlier terminal time. Hence the series converges uniformly in absolute coefficient sum and in integrated $L$-weighted sum. It solves the equation with integrable time derivative and gives $\|f(\tau)\|_1\le e^{-\mu\tau}\|f_0\|_1$ for the constructed expansion. The same proof applies to absolutely summable initial expansions by summation.

For clarity, the endpoint is $Mf_0$ modulo constants. Differentiate (14) in direction $f$, then use both evolution equations. The product $e^R f$ solves the same linear equation as $e^R$ with one extra scalar multiple of $e^R$ as source. Its scalar coefficient is integrable by (20). Products with $e^R$ preserve the integrated domain estimate by §4.2. Projecting onto electric eigenspaces as above and dividing by $e^{R(\tau)}$ proves the endpoint claim. There is no remainder from the multiplication at the jump since a logarithmic perturbation adds there.

Iterating (20), the distance of $M^q f_0$ from constants in $L^2(\pi)$ is at most $e^{-q\mu\tau}\|Qf_0\|_1$ for any finite sum, using $|F|\le1$. If an eigenvalue above $e^{-\mu\tau}$ occurred off constants, pair its eigenvector with a finite sum having nonzero pairing and let $q\to\infty$. Density is as in §3. This proves (10) for the exact measure. Consequently in the infinite-time cylinder, at separation $q$ steps, (7) holds with factor $e^{-q\mu\tau}$ and vacuum $\pi$. To see the identification directly, write a periodic correlation as a trace with two readings inserted. At fixed $N$ the complementary transfer power divided by its leading power converges in trace norm to the vacuum projection, by compactness, simplicity and summability of the squared eigenvalues. The other power is $M^q$ in the reversible representation.

## 5. A nonvanishing, bounded band of neutral response

**PROVED.** For either vacuum above let $n_s=N^3$, and take
\[
  Y=n_s^{-1/2}\sum_z a_z W_{12}(z),\qquad |a_z|=1,\qquad
  Y_c=Y-\langle Y\rangle .
\]
The coefficients can be constant, or a Fourier phase including momenta tending to zero. In the continuous case put $r=tg^2/a$ and $M_r=e^{-t(H-E_0)}$ in the ground state representation. In the discrete case put $r=q\tau$ and $M_r=M^q$. For $b,\mu$ as in (10) there are $c>0$ and $B<\infty$ independent of $N$, the phases, and all sufficiently small $\tau>0$, such that
\[
 c e^{-B r}\ \le\ \langle Y_c^* M_r Y_c\rangle\
 \le\ e^{-\mu r}\langle |Y_c|^2\rangle
 \le B e^{-\mu r}.                                             \tag{21}
\]
In particular there is spectral weight bounded away from zero in a bounded energy interval above the lower edge bound, uniformly as the spatial volume grows. This extra assertion needs both a lower variance estimate and a check that the initial signal cannot disappear in one fine time step.

### 5.1 Lower variance

**PROVED.** Write the normalized slice law as proportional to $e^{2\Omega}dU$, with $\Omega=S$ or $R(0)-\tau V/2$. There is a common finite $w$ such that, with $l_j=c_j$ or $\lambda_j$ respectively,
\[
 \Omega=\sum_{\alpha} r_\alpha F_\alpha,\qquad
 \sum_\alpha n_\alpha |r_\alpha| l_{j_e(\alpha)}\le w
 \quad \text{for every }e,\qquad \sum_e j_e(\alpha)\le 4 n_\alpha.
                                                                  \tag{22}
\]
Here $n_\alpha$ is the degree in the plaquette input. Indeed the scalar inequalities in (19) and the limiting one have strict slack. They persist on multiplying the input by a fixed $t_0>1$ for all large $x$. Use $n\le C_{t_0}t_0^n$ and include the degree-one correction to $R(0)$. The spin bound follows by addition of input spins. In both cases $l_j\ge j/2$ for $x\ge1$. The series and all fixed orders of differentiation converge at fixed volume by the same argument with powers of the degree.

Let $u,v$ in this paragraph index link generators and let $K_\Omega=D-\sum_u (X_u\Omega)X_u$. This auxiliary operator is used only for the equal-slice variance. Its energy
$\mathcal E=\tfrac12\sum_u \mathbb E |X_uY|^2$ satisfies
\[
             e_0:=\tfrac29 e^{-8w}\ \le\ \mathcal E\le16/9 .
\]
For the lower bound choose a link in direction 1 or 2. Its derivative involves just two plaquettes. Integrate over a different link of the first plaquette absent from the second, fixing the other variables. Its conditional density is bounded below by $e^{-8w}$ relative to Haar, since the sum of coefficients involving it is at most $2w$ by (22), each network bounded by one. Under Haar the derivative of the first has mean zero and mean squared length $2/9$ since $D_e W=W$ and $\int W^2=1/9$. The cross term thus vanishes under the comparison integral. The normalized sum over $2n_s$ links proves the lower bound. The upper bound is as in (8).

For completeness,
\[
 \|K_\Omega Y\|_{L^2(e^{2\Omega}dU/Z)}^2
    =\tfrac12\sum_u\mathbb E\,\overline{X_uY}\,X_uK_\Omega Y
    \le 4\mathcal E+1296 w .
\]
Indeed $DY=4Y$. Each first or second generator derivative of $Y$ is bounded by $2/\sqrt{n_s}$ since the generators in spin one have norm one. For each fixed $v$, at most 24 values of $u$ can give a nonzero $X_u X_v Y$. By (22) and the insertion bound,
$\sum_v\|X_v\Omega\|_\infty\le18 w n_s$ and
$\sum_{u,v}\|X_u X_v\Omega\|_\infty\le216 w n_s$.
For the latter, use $(\sum_e j_e)^2\le 8 n_\alpha\sum_e l_{j_e}$ and the nine choices of axes. The two product terms therefore cost at most $2(216+24\cdot18)w$. Integration by parts and Cauchy–Schwarz give
\[
 \operatorname{Var}(Y)\ge
    \frac{\mathcal E^2}{4\mathcal E+1296w}
    \ge c:=\frac{e_0^2}{64/9+1296w}>0 .                         \tag{23}
\]
For the continuous evolution the mean energy of the normalized spectral measure is $\mathcal E/\operatorname{Var}(Y)$, bounded by $16/(9c)$. Jensen gives the lower bound in (21) and (8) gives the upper one.

### 5.2 Variance produced in a single Wilson step

**PROVED.** The reversible transition in §4 satisfies
\[
 \mathbb E_\pi[ M|Y|^2-|MY|^2]\le C_0\tau                    \tag{24}
\]
uniformly for all the stated volumes and phases. To see this take the first logarithmic perturbation $f$ in §4.3 with initial value $Y$, this time keeping constants throughout (omit $Q$ in the perturbation equation). Constants never feed a $B_n$ by (13). The mixed second perturbation in directions $Y,\overline Y$ starts from zero and solves
\[
 \dot h_2=-\Lambda h_2+\mathcal B'(R)h_2+
                     \mathcal B''(R)[f,\bar f].
\]
At the endpoint $f(\tau)=MY$ and $h_2(\tau)=M|Y|^2-|MY|^2$. These follow by the product rule in (14). Specifically $e^R f$ and $e^R(h_2+f\bar f)$ satisfy the same linear equation, including the same scalar term $d(s)$, as $e^R$, with initial factors $Y$ and $|Y|^2$. One may also obtain these identities by taking formal first and mixed coefficients with two variables whose squares are zero.

To bound $f$, keep the supremum of each coefficient *before* summing over networks, as in §4.3. Dominate the input by the translation-invariant list of absolute coefficients, with initial total $\sum_e p_e=12\lambda_1\sqrt{n_s}$. At each iteration the source total in unweighted coefficient suprema is at most $\eta$ times the previous total weighted by $L$, by (15). Integrating a source against the free factor costs at most one in passing from the unweighted total to the weighted one, since $\int_0^s L e^{-L(s-u)}du\le1$. The majorizing list can be kept translation invariant. For instance expand the output of each multilinear operation by averaging over translated copies of the expansion rule pulled back to that input, which does not increase its cost. The initial phases need only be bounded by the translated majorant. Each link therefore costs at most
\[
                  p_e(f)\le \frac{12\lambda_1}{(1-\eta)\sqrt{n_s}} .
\]
Constants have no $L$ cost and their integrated source converges by the same bounds. The mixed source now has absolute sum at most $\Phi_x''(v)\sum_e p_e(f)^2\le C_0$, with a common finite $C_0$ by (15)'s factorial bound and (19). The same free integration proves convergence for $h_2$ with summable weighted suprema, justifying the product identities. The unweighted coefficient sum of $h_2$ at the endpoint is at most $\tau C_0$. Indeed apply the integrated absolute-value inequality (20) with $\alpha=0$ and the added source, retaining the constant with $L=0$. Its contribution comes only from sources, and the internal cost $\eta$ is absorbed by the integrated $L$ term. This proves (24).

With $\sigma^2=\operatorname{Var}_\pi Y$, the left side of (24) is $\sigma^2-\|M Y_c\|_2^2$. By (10), $(1-e^{-2\mu\tau})\sigma^2\le C_0\tau$, giving a common upper bound. Since the spectrum is in $[0,1]$, the normalized first moment is at least the second and hence at least $1-C_0\tau/c$. For $\tau\le c/(2 C_0)$ Jensen on the $q$-th power gives the lower factor $\exp(-2 C_0 q\tau/c)$, with $q=0$ immediate. This completes (21). For example in either representation at least half the variance lies at dimensionless energies at most $2B$ after increasing $B$ to bound the mean continuous energy and $2 C_0/c$. In discrete time use $1-e^{-2\tau E}$ in (24) and shrink the allowed $\tau$ so $1-e^{-4\tau B}\ge 2\tau B$.

## 6. Counting low neutral states and returning to periodic boxes

**PROVED, spectral sum bound.** In the continuous case let $E_i$ be the excitation energies in units $g^2/a$. In the discrete case take $E_i=-\log(\rho_i/\rho)/\tau$ from the invariant transfer eigenvalues. Start both ordered lists with $E_0=0$. Write $D_i^\circ$ for the increasing list, including the zero and multiplicities, of $D$ or $\Lambda$ on invariants. Then for every $k\ge1$
\[
 \sum_{i=1}^k E_i\ \ge\ \gamma\sum_{i=1}^k D_i^\circ,
 \quad
 \gamma=
 \begin{cases}
 1-2\kappa u &\text{continuous},\\
 1-\eta &\text{discrete}.
 \end{cases}                                                    \tag{25}
\]
Consequently
\[
             \sum_{i\ge1}e^{-r E_i}
            \le\sum_{i\ge1}e^{-r\gamma D_i^\circ}
            \qquad(r>0).                                        \tag{26}
\]
The sum bound controls multiplicities. It does not say $E_i\ge\gamma D_i^\circ$ for every index separately.

**Proof.** On nonconstant network expansions modulo constants both evolutions have the form
\[
 \dot f=-D^\circ f+J_s f,\qquad
 \|J_s F\|_1\le(1-\gamma)L(F),
\]
where $L$ denotes the corresponding free eigenvalue. In continuous time $J_s=2Q\Gamma(S,\cdot)$ by (5). In discrete time use §4.3 periodically, with identity on perturbations at each jump. The continuous integral construction is exactly (20) with the free $D$ and the bound (6) at $z=0$. It gives the ground-state semigroup modulo constants. For example the integrated $D$ bound permits pairing the evolution with each weighted eigenfunction of (5) off constants. The pairing solves the scalar decay equation. The formula follows by completeness. To justify membership in the domain at almost all times, absolute summability weighted by $C(F)$ gives two continuous derivatives there as in §3.

Run the integral expansion on the exterior product of $k$ functions modulo constants. A basic term $F_1\wedge\cdots\wedge F_k$ evolves freely at rate $l=\sum_i L(F_i)$. Its source is the sum over replacing one factor by $J_s F_i$, at total coefficient cost at most $(1-\gamma)l$. Delete every term with dependent factors in the quotient. This is valid even at intermediate times. Free evolution acts on all factors by the same map, and the sum of single replacements is the first derivative at zero of applying $I+tJ_s$ to all factors. Both preserve a zero exterior product. The integral expansion indeed represents the exterior product of the individual evolutions. At fixed total number of sources, order their insertion times among the $k$ factors. The product of the individual time simplexes splits up to null boundaries into these orders. This gives precisely the successive single replacements with the common free evolution. Absolute convergence without deletion follows by (20) at exponent zero with $l$ in place of $L$, or by multiplying the individual absolute sums. Deletion can be done for each finite number of insertions since all continuations of a deleted term sum to zero.

For each remaining term $l\ge l_k=\sum_{i=1}^k D_i^\circ$. Indeed in each eigenspace one can retain at most its dimension. Apply (20) with any exponent $\alpha<\gamma l_k$, using $1-\alpha/l_k>1-\gamma$ in the absorption. This gives decay $e^{-\alpha r}$ in exterior coefficient sum, passing to the endpoint exponent by continuity. At full steps it iterates. On the physical weighted space take the representative orthogonal to constants in each factor. Each basic wedge has Hilbert norm at most one by the Gram determinant bound since each projected network has norm at most one. Some finite wedge has nonzero overlap with the wedge of the first $k$ excited eigenvectors by density. Pair its evolution with these vectors and send time to infinity, along whole steps in the discrete case. This proves (25). For any $s$ the sum of $(s-E_i)_+$ over $i\ge1$ is the maximum over $k\ge0$ of $ks-\sum_{i=1}^k E_i$, hence is bounded by the free counterpart with factor $\gamma$. Integrating against $r^2 e^{-rs}\,ds$ on $s\ge0$ gives (26).

**PROVED, explicit volume dependence.** Put
\[
 z(r)=\sum_{j\ge1} d_j^2 e^{-r\gamma l_j},\quad
 L_N(r)=N^3\,\frac{(36 z(r))^4}{1-36z(r)} .
\]
If $36z(r)<1$, then
\[
      0\le\log\left(\sum_{i\ge0} e^{-rE_i}\right)\le L_N(r).    \tag{27}
\]
To prove it, fix the nonzero spin support. Before imposing the vertex constraints, its dimension at those labels is at most the product of $d_j^2$ over its links by the matrix entries. Each connected component has at least four links. There are at most $N^3 6^{2m}$ connected sets of $m$ links, since doubling every edge gives a closed tour of length $2m$ covering the set (follow unused edges and splice closed tours until all are used). Weight the set by $z(r)^m$. Summing over unordered collections of components and dropping exclusions costs at most the exponential of the sum of these weights. This proves (27) by (26). In particular, for large $r$, $z(r)\le C e^{-r\gamma l_1}$ uniformly for the allowed fine steps. Use (12) or its increment lower bound, and $\gamma$ bounded away from zero in (19).

Thus the excitation contribution tends to zero at time proportional to $N$ in dimensionless lattice units. In fact $N^3 e^{-4r\gamma l_1}\to0$ is sufficient at fixed parameters. This estimate handles a periodic time circle as well. For example, write $A_r$ for the transfer at dimensionless time $r$ divided by its vacuum eigenvalue, $P_0$ for the vacuum projection, $Z_r=\operatorname{Tr}A_r$, and take two bounded multiplication operators $F,G$. At period $R$ and separation $r$ the difference between
$\operatorname{Tr}(A_{R-r} F A_r G)/Z_R$ and the vacuum expectation $\operatorname{Tr}(P_0 F A_r G)$ is at most
\[
       \|F\|_\infty\|G\|_\infty
             \big[(Z_{R-r}-1)+(Z_R-1)\big] .                    \tag{28}
\]
Use $A_{R-r}-P_0\ge0$, $\|A_r\|=1$ and $Z_R\ge1$. Use the same argument for the one-point functions to center. The times here are whole steps when the step is positive. Even the factor $N^3$ from two bounded normalized plaquette sums in (28) is harmless for $R-r$ proportional to $N$.

## 7. Spatial variation and higher neutral responses

A uniform field need not be assumed for this part. The same calculation controls the logarithm of the partition function with *independently varying* spatial plaquette coefficients throughout space and time.

Use dimensionless time as in §5. A mark $z=(p,s)$ specifies a spatial plaquette and a time. Use counting measure on $p$, and Lebesgue measure in time or mass $\tau$ per allowed time. Write $d z$ for this measure. Allow a bounded real source $a(z)$ with $|a(z)|\le h$ in place of the constant $h$ in $V$. Take free time ends on a finite interval, i.e. the matrix element between constant functions, and insert $\sum_p a(p,s)W_p$ in the evolution, or multiply by $\exp(\tau\sum_p a(p,s)W_p)$ at each discrete time. Temporal plaquette parameters are unchanged. Write $C_k^a$ for the joint cumulant of the $k$ readings $W_{p_i}(s_i)$, equivalently the kernel of the $k$th logarithmic derivative with respect to $a$ using this measure. In continuous time one can use time-ordered insertions, including repeated readings at a time, by differentiating the bounded multiplication perturbation series. Explicitly each order is an integral of products of free contractions and multiplications over an ordered simplex. Its norm is bounded by the corresponding exponential series term. This gives the derivatives and their moment interpretation also by time slicing, since the free rotation heat kernel is Markov (the maximum principle and preservation of constants). At discrete time these are ordinary derivatives of a finite integral.

Let $d_P(z_1,\ldots,z_k)$ be the least number of spatial plaquettes in a connected set containing all marked plaquettes, connecting two if they share a link. Let $\Delta s$ be the span of the marked times. For one mark set $d_P=1$.

**PROVED.** Fix $\nu,m,\xi>0$ such that
\[
 0<m<4,\qquad
            4\kappa\,3(h+\xi)e^\nu <(1-m/4)^2 .               \tag{29}
\]
Such choices exist in the range of (3). Then for a finite $C$ independent of volume, time interval, admissible source and all sufficiently fine steps,
\[
 \sum_{k\ge1}\frac{\xi^k}{(k-1)!}
  \int e^{\nu d_P+m\Delta s}
      |C_k^a(z_1,z_2,\ldots,z_k)|\,dz_2\cdots dz_k\ \le C .      \tag{30}
\]
The first mark is fixed, almost everywhere in continuous time. The same bound holds at constant source in the infinite-time vacuum. This is an estimate on an actual spatial and temporal response, including the nonlinear orders. It uses no hypothesis about the signs of connected readings.

**Proof.** For either evolution start the nonconstant logarithm at zero in the past. In (18) use the source in place of the fixed jump and take the initial-value solution with no periodic condition. In continuous time use $D$ in place of $\Lambda$, $\mathcal B(R)=\Gamma(R,R)$ and add the source directly to the derivative. After the last source continue freely to time $+\infty$. The logarithm of the desired matrix element is the integral over root time of the all-zero coefficient of $\mathcal B(R)$, since the inputs have zero mean and the free generator preserves constants. Here **root time** means the time of the final multilinear operation in the expansion. We justify the convergence and this identity below.

Expand by repeated substitution in the initial-value integral equation. Each term is a rooted tree with leaves the input plaquettes. The output of a nonconstant operation with label $F$ travels forward for time $s$ with factor $e^{-L(F)s}$. Each internal vertex uses $B_n$ with ordered children (only $\Gamma$ in continuous time), including the final vertex taking the constant component. Drop constant outputs before the last vertex. This follows inductively by multiplying the lower-degree sums and integrating their sources. Recall that all inputs to a nonzero $B_{n,e}$ must have positive spin at its marked link. Each output has support in the union of its inputs. Hence the spatial plaquettes in every tree are connected, by induction including the last vertex. Give every leaf an extra factor $e^\nu$. Give every propagation of duration $s$ a factor $e^{ms}$, including from a leaf to its first operation. These dominate the weight in (30) since the path from the earliest leaf to the root alone covers the time span.

For the absolute majorant allow leaves at all times. Give each leaf strength $H>h+\xi$ so close to $h+\xi$ that (29) holds with $H$. Use the full translation- and rotation-invariant list of expansions at each degree, regardless of which terms will later be used. Symmetrization can be applied to the expansion rule with its leaf labels carried along. Bound the integral of the absolute coefficients over all input locations and times for each network term before taking the supremum over its output time. One can keep the discrete spatial labels and tree shape separate, and integrate just the nonnegative time factors for each of them. In particular this procedure bounds the total variation of the coefficient measures without any cancellation between different input assignments.

For a nonconstant output its propagation costs $L/(L-m)\le1/c_x$ in the weighted link sum of §4.3, where $c_x=1-m/(4\lambda_1)$, with $\lambda_1=1$ in continuous time. The leaf cost in that sum per link is
\[
 U_x=3H e^\nu\frac{4\lambda_1\tau}
                   {1-\exp(-(4\lambda_1-m)\tau)}
 \quad\text{or}\quad U_\infty=3H e^\nu/(1-m/4).
\]
The discrete formula sums over past impulses at the allowed times. Thus a common upper bound $v$ on the link sums follows from
\[
                   U_x+\Phi_x(v)/c_x <v ,
\]
where $\Phi_\infty(v)=\kappa v^2$. The limiting strict inequality is possible by (29), and the finite one follows for large $x$. As before, iterate by degrees or tree depth. The cost at the constant root per unit time, summed over every spatial assignment, is now at most $|E|\Phi_x(v)$ by (15). This last bound counts the time before the final operation through the incoming propagations and requires no inverse on the constant mode.

Here are details of converting the bound into one with a fixed mark. Keep the majorant for *all* times before restricting the leaves to the source interval. At each degree make the leaf measure symmetric by averaging over orderings. Mark in turn each of its $n$ leaves. Per unit of time, integrating over root times with the marked time fixed costs the same as integrating over marked times with root time fixed, averaged over a period in discrete time. In continuous time this is the change from absolute times to time differences relative to the marked time, by simultaneous translation. In the discrete case write the root time as $l\tau+s$, $0\le s<\tau$. Summing over the relative integer between $l$ and the marked index and integrating $ds/\tau$ gives the same per-unit bound, since a fixed time site carries mass $\tau$. These changes use nonnegative integrals. Spatial symmetry spreads the total equally among $|P|=|E|$ possible marked plaquettes. For instance, if the degree-$n$ cost per unit root time divided by $|E|$ is $b_n$ (using its period average), the marked density summed over choices of that leaf is at most $n b_n$. We have $\sum_n b_n\le\Phi_x(v)$ with the factors $H^n$ already included.

These estimates prove absolute convergence integrated over root time for sources on a finite interval. Restrict at least one leaf to this interval and use the spare ratio $h/H<1$ to sum the marked bounds. They also justify the logarithmic identity. On compact time intervals the nonconstant expansion and its equation converge as in §§3–4, with arbitrary bounded time dependence interpreted by the integral equation. Including the scalar integral of the constant coefficient makes the exponential solve the linear evolution with the prescribed multiplications, by the product rule or (14). After the last source its nonconstant logarithm tends uniformly to zero. Indeed the time weights on any such tree reach from an input before the end to the output time, giving at least $e^{m s}$ at delay $s$. Its exponential thus tends to the constant determined by the integrated scalar equation. The linear free evolution meanwhile converges to the constant projection. This proves the asserted formula for the log partition function.

Finally differentiate the absolutely convergent leaf expansion at the given $a$. A degree-$n$ term with $k$ selected leaves has normalized cost at most
\[
 k {n\choose k}\xi^k h^{n-k}/H^n
\]
times its original absolute measure when one of the selected leaves is fixed, by symmetry and the factor $1/(k-1)!$. Summation over $k$ gives $n\xi(h+\xi)^{n-1}/H^n$. Thus one can take for $C$ a uniform upper bound on $\Phi_x(v)$ times the supremum of this last sequence. The spare ratio also justifies the differentiated series, and restricting to the original time interval can only lower this majorant. This proves (30). With constant source move both free ends to infinity. At fixed volume the vacuum projection follows by the spectral results, with nonzero overlaps at the ends by positivity. Joint moments hence cumulants converge, and Fatou gives the assertion.

## 8. Keeping the spin-two term

**PROVED.** In (3), (7), (8), (10), (21) and (25)–(28) one may use
\[
 \Delta=1-4\kappa(A-\epsilon A^2),\qquad \epsilon=217/1620,
 \qquad A=9b^2/32, \qquad 0<b\le13/10,                       \tag{31}
\]
in place of $1-5b^2/8$, with the changed contraction factor below. The proof in fact needs $A<1/(2\kappa)$ and $\Delta>0$ on the branch from zero. At $b=13/10$ the original discriminant is negative but (31) exceeds $1/100$. Thus in (10) one may take $\mu=2/5$ throughout this larger interval, with a sufficiently fine time step. The constants in §5 can be enlarged. There is a corresponding extension of (30) stated below.

**Proof.** Use the smaller link cost $w_2=42/25$ in the vacuum series, and $w_j=c_j$ on other labels. The free inverse still divides by the full energy. In (2) one has $B(j,l)\le\kappa w_j w_l$. Indeed
\[
 B(1,2)=(3\cdot3+5+7\cdot2)/(2\cdot15)=14/15,\qquad
 B(2,2)=(6+3\cdot5+5\cdot3+9\cdot4)/(2\cdot25)=36/25 .
\]
For the second formula the spin-three output has multiplier zero. These obey the claim. For $l\ge3$, $B(2,l)\le\sqrt{c_l}\le(14/15)c_l$. In (15) use $w_{x,2}=14\lambda_2/25$ and $w_{x,j}=\lambda_j$ elsewhere in the *denominators* defining the bounds. Their limiting values are unchanged by the calculation above. The factorial majorant is still valid after enlarging its exponential base. All convergence and regularity arguments with the original energy remain valid by $w_{x,j}\ge(14/25)\lambda_j$, and likewise in continuous time. For the excitation, one argument in the derivative bound carries the full free energy as before.

Here is the cost of degree two in detail. Normalize the plaquette network to $F_p=\chi_1(U_p)/9=W_p/3$. At each link the four incident plaquettes occur equally. In an ordered pair of these inputs the same plaquette therefore has share $1/4$. In the continuous calculation its product is
\[
                   F_p^2=(1+\chi_1(U_p)+\chi_2(U_p))/81 .
\]
The constant is dropped. For each marked link of this plaquette both remaining absolute multipliers are $1/2$. Since $\chi_k$ costs $d_k^2$ on the square and the ratio of the new weight to the full output energy is $14/25$ for spin two, the price per marked link after the inverse is at most
\[
                          \frac{9+25(14/25)}{162}=\frac{23}{162}.
\]
The two distinct incident squares have six other links, all distinct, each carrying spin one. The output spin two at the common link costs at most $5/18$ in (2) before the inverse. Its new weight divided by the full energy is $(6+42/25)/9=64/75$. Hence the total price here is at most $5/9-11/270$. These are upper bounds term by term in the output labels. Subtracting the savings from the *upper bounds* for the labels is valid even if their coefficients do not saturate (2). The decrease in the majorant is
\[
 \frac14\left(\frac59-\frac{23}{162}\right)+
 \frac34\,\frac{11}{270}=\epsilon .                            \tag{32}
\]
On an interval of length $\tau$ in (18) take the same two calculations with $\lambda$ in the multipliers, the modified link weights in the numerator of the output ratio, and the full $\lambda$ in its denominator. Divide by $\lambda_1^2$ for the two inputs. The result converges to the two prices above since only finitely many labels occur. More precisely use the weighted sum of these prices as the bound at degree two, and write it as $K_2(x)-\epsilon_x$ with $\epsilon_x\to\epsilon$. The free integration was already bounded by dividing by the full output energy. There is no need to assume the generator is quadratic at finite $x$.

Thus in the scalar recursion the degree-one input is $A$ and the degree-two coefficient is $(\kappa-\epsilon) A^2$. At higher degrees use the old quadratic rule with the new weights. The resulting generating equation at input $t$ is
\[
            y=At-\epsilon A^2t^2+\kappa y^2 .
\]
At $t=1$ the smaller root $u'=(1-\sqrt{\Delta})/(2\kappa)$ is above $A$ when $0<A<1/(2\kappa)$ and $\Delta>0$, by testing $A$ in the equation. Partial sums are bounded above by this root by induction starting with degree one, since the negative correction applies only at degree two and the resulting coefficients are nonnegative. A small increase in $t$ is allowed by strict slack. In (19) use $A_x-\epsilon_x A_x^2+\Phi_x(v)<v$ with $v>u'$ close enough. Again $v>A_x$ and the partial-sum argument applies. The continuous contraction factor in (25) is $1-2\kappa u'=\sqrt{\Delta}$ and the discrete one uses the modified $\eta$. For (30) the same two prices apply to the absolute tree coefficients. With $c_m=1-m/4$ and $U=3(h+\xi)e^\nu/c_m$, replace (29) by $0<m<4$ and the existence of $v>U$ with
\[
                U+(\kappa v^2-\epsilon U^2)/c_m<v .
\]
Indeed $1/c_m$ bounds the time-weight loss on all degree-two outputs as well. This holds for small positive $m,\nu,\xi$ throughout (31) by continuity.

**PROVED, arithmetic.** On this interval $A\le1521/3200$, $A-\epsilon A^2$ is increasing since $2\epsilon A<1$, and $\Delta$ at the upper endpoint is $1013737/92160000$. The elementary checks are also recorded in [work/Prices.lean](work/Prices.lean), unrun. No floating point enters the proof.

## 9. Infinite-space response and comparison with light

**PROVED.** Take $Y$ of §5 with all phases one. Its centered vacuum correlation $G_N(r)$ has a limit $G(r)$ along *all* side lengths, at fixed spatial spacing and separately for each of the allowed time spacings, including continuous time. In (31)'s interval, at physical times $t$ and $t+s$ in the allowed time set, put $G_{\rm ph}(t)=G(tg^2/a)$. Then
\[
    0<G_{\rm ph}(t+s)\le e^{-16s/(13a)}G_{\rm ph}(t) .          \tag{33}
\]
In particular a full additional spatial spacing in time costs a factor below $1/3$ even when the initial separation is already large. In discrete time take any allowed increment at least $a$. This observable needs no subtraction other than centering at each size.

**Proof of the limit.** By translation invariance $G_N$ is the sum over spatial positions of the connected pair with the first square fixed. To compare two volumes first take free time ends at the same times and constant input on the interval. Expand the pair at zero source as in §7, marking two leaves. The coefficient of any given list of leaves is the cumulant at zero source, with the factorial from differentiating the exponential series. At zero source every spatial link evolves independently. For discrete time use the product of the single-link convolutions between invariant functions, keeping both Haar ends. The gauge projections act as the identity on the evolving invariant functions, so this product description holds for the marked expectations. In continuous time use the product free heat semigroup. Thus the coefficient depends only on the marked squares, their incidence with the links and their times. It vanishes unless the squares are connected by shared links, since the generating function otherwise factors between disjoint sets of links.

In two tori of sides $N,N'$ the contributions with fewer than $\min(N,N')/8$ leaves coincide exactly after anchoring the first square and summing the other positions. Indeed lift the connected list outwards from that square, a new square at a shared link at a time. Each step changes every vertex coordinate by at most two beyond the old coordinate range. All vertices lie within $2n+1$ of the starting vertex for $n$ leaves. For the stated cutoff the range is smaller than both periods (the comparison is empty at small sizes). There is no ambiguity from a second lift, and the projected lists preserve coincidences of links. Time integrations and weights agree. The tail is bounded in the integral over the second time by $C' e^{-c'\min(N,N')}$ uniformly in the time interval, by the marked bound in §7 with the spare ratio of input strengths (two markings cost at most $n^2$). In continuous time one may integrate the first time over a unit interval to avoid exceptional sets. Move both ends to infinity, use Fatou and stationarity, obtaining the same Cauchy estimate on positive time differences. Discrete time at fixed $\tau$ now gives pointwise convergence. In continuous time the correlations are uniformly Lipschitz with constant $16/9$ by the spectral representation and the Dirichlet energy in §5. The integral Cauchy bound therefore implies uniform convergence, including at zero.

For finite $N$ the ratio estimate follows directly by integrating the extra time factor against the positive spectral measure, using $\mu=2/5$ and $g^2\ge40/13$. Pass to the limit using (21), which keeps the denominator positive. The estimate on $1/3$ follows already from $1+y+y^2/2+y^3/6>3$ at $y=16/13$. In continuous time the limiting correlation retains a positive finite spectral measure by tightness, using the common first moment bound and total mass bound. Its support is bounded below by (3) with (31), and (21) rules out escape of all its weight to arbitrarily high energy. Uniqueness follows by taking moments in $e^{-E}$ and polynomial density. There is no claim of an isolated pole.

**PROVED, photon control.** At positive separation take the transverse free photon, with a fixed spatial momentum cutoff $\Lambda_0>0$ for the equal-time products. At spatial momentum $p\ne0$ each transverse oscillator has covariance $e^{-|p|t}/(2|p|)$, the decaying solution of $(-\partial_t^2+|p|^2)f=\delta_0$ by the jump of the derivative. Taking the third component of the curl at both ends gives $(p_1^2+p_2^2)$ times this covariance, since the curl row is perpendicular to $p$. Thus for the centered magnetic square, the zero spatial momentum connected pair per unit volume is
\[
  2\int_{|p|\le\Lambda_0}
    \frac{(p_1^2+p_2^2)^2}{4|p|^2}\,e^{-2|p|t}
        \frac{d^3p}{(2\pi)^3}.                                  \tag{34}
\]
The two cross contractions give the factor two (differentiate the Gaussian generating function). The spatial integral equates the momenta up to sign. Equivalently use periodic Fourier sums and their Riemann limit, omitting the zero mode. Scaling $p$ by $1/t$ gives a strictly positive finite limit after multiplication by $t^5$. Hence the ratio at any fixed additional time tends to one. This violates (33), including on equally spaced observations. The same reasoning for the free massless scalar shears in item 83 replaces the numerator by $p_1^2 p_2^2$. In that component both improvement terms with spatial derivatives integrate to zero at zero spatial momentum, independently of the parameter. The analogous universal neutral estimate (7) fails for both choices.

**ARGUED, controls of item 82.** The cell signs in row 2732 §4.9 multiply the density by products involving several time slices. Knowing all short slabs would not justify composing (11) for them. In its hidden-photon variant the extra plaquette is on a separate coarse variable of the cells, not the link convolution in (11). In the tube construction of §4.10 some local weights are singular constraints and others are removed. There is no common temporal multiplier with (12), nor the stated bounded spatial source on the full graph. The proof uses the weight at unbounded orders through (13), (18) and composition. One need not assume the record's claims about critical exponents to distinguish these hypotheses. An independent tensor factor with arbitrarily slow excitations would also invalidate the density of the networks used in (6) and the count in (25). A bound on one pair alone could survive that enlargement.

### 9.1 The time limit is joint with the spatial volume limit

**PROVED.** In (33) one can send $N\to\infty$ and $\tau\downarrow0$ together to obtain the same continuous-time function at every fixed dimensionless time $r$ (choose allowed times tending to $r$). Space still has spacing $a$.

Here are details. The tail estimate in the proof of §9 for the anchored pair is uniform also in $\tau$ when the second time is integrated with its step mass. The same is true on retaining only terms in which *all* leaves lie within $R$ of the first mark, at error at most $C e^{-mR}$ by the time weight on the original tree. Both estimates pass to the infinite-time expansion: at zero source every finite list has stationary moments independent of how far the free ends are beyond that list, since the constants are preserved. The marked bounds allow the restrictions on the other leaves to be removed by absolute convergence.

For a fixed number and bounded span of leaves the anchored lists use a fixed finite spatial region at large $N$. Their zero-source cumulants converge under time discretization. Between successive marked times the multipliers are $e^{-L(F)s}$ for the elapsed time $s$. Multiplication by each next square generates a finite expansion with maximum spin no larger than the total number of leaves. Use (12) at these finitely many labels. Convergence is uniform on each compact ordered time simplex. The limits agree at ties by commutativity of multiplication. Thus the sums with mass $\tau$ converge to the corresponding integrals, also after testing the second time against any continuous compactly supported function. The tails just proved give convergence against these tests for the whole pair. Finally (24) and the nonnegative spectrum give $0\le G_N(q\tau)-G_N((q+1)\tau)\le C_0\tau$, since $y^q(1-y)\le 1-y^2$ for $0\le y\le1$. Linear interpolation is uniformly Lipschitz and bounded. Convergence against tests therefore yields the asserted convergence, including the value at zero.

## 10. What can change in the action, and what cannot yet be reached

**PROVED, additional spatial interactions.** The contraction has strictly positive tolerance for additional spatial interactions. Let $J$ be a real invariant potential with an absolutely summable network expansion at each volume. Subtract constants and suppose it has the cubic symmetries. Add $J$ to $V$ in the continuous evolution or $\tau J$ to each spatial exponent in (9). Write $J=\sum_i b_i F_i$ with nonconstant terms and set
\[
 P(J)=|E|^{-1}\sum_i |b_i|,\qquad
 P_\tau(J)=|E|^{-1}\sum_i |b_i|\,
              \frac{\tau L(F_i)}{1-e^{-\tau L(F_i)}} .
\]
For (31), the continuous spectrum bound (3) holds with $\Delta$ **further reduced by $4\kappa P(J)$**, if the result stays positive. At positive step one can use any $\mu$ strictly below $4\sqrt{\Delta-4\kappa p}$ when $P_\tau(J)\le p$, uniformly in volume and all sufficiently small steps. This is a tolerance in the log weight itself and permits terms of arbitrary diameter.

Indeed keep separate lists for the original squares and the extra inputs and symmetrize their expansions. The order-one majorant increases by at most the displayed price by the free inverse or jump formula. At order two keep exactly the saving (32) on the original pair. Estimate all other pairs by the full product bound, including pairs with overlapping supports. Thus the continuous scalar right side becomes $A+P(J)-\epsilon A^2+\kappa y^2$ at $t=1$, with analogous changes in (19). The smaller root is above the total linear input: that input is below $1/(2\kappa)$ since the increased price is less than $1/(4\kappa)+\epsilon A^2$ and $A<1/(2\kappa)$, $\epsilon<\kappa$. Testing there gives the strict sign. The same partial-sum and excitation arguments apply. Countably many inputs are allowed by the absolute bounds. No spatial locality or higher differentiability of the extra inputs is needed for this spectral conclusion.

For example, at $b=13/10$ the added price can be $1/250$ with positive slack. This includes adding the same coefficient $d$ times the normalized spin-two trace on every spatial square for $|d|\le 1/1500$, at all sufficiently small steps. Its continuous price is $5|d|$ and the finite-step price tends to that uniformly since the support and labels are fixed. The assertion concerns perturbations of the spatial potential. There is no estimate here that an action produced by integrating out a spatial sublattice has this form.

**FAILED, continuing these estimates to the physical crossover.** Even with (32) the scalar majorant already fails at $b=4/3$. There $A=1/2$ and $A-\epsilon A^2>1/(4\kappa)$. There is no real fixed point with that price. This is a loss of the estimate only. Also the direct jump calculation is insufficient at equal spacings at $b=13/10$. For the degree-one input (19) it costs $A_x\ge4 A\tau\lambda_1=4A(-\log q_1)$, with $q_1\le x/(1+x)$ and $x=13/40$. Thus it already costs more than $4A$ since $1+1/x>4>e$. The limiting small ball near $u'$ of §8 has radius below $1/(2\kappa)$. The fine-step convergence argument cannot be read at that step.

**PROVED, physical limitation.** With $b$ in (31), (33) forces $G_{\rm ph}(t+s)/G_{\rm ph}(t)$ to vanish at any fixed $s>0$ as $a\downarrow0$ in continuous time. Multiplying both readings by any common nonzero normalization does not change this. A limiting correlation finite and strictly positive at two such times cannot be obtained on that trajectory. The state-count estimate (27) is also in lattice units. The fact that the coupling $g$ itself is of order one at the endpoint does not place the result at an order-one **renormalized** coupling in the spatial continuum theory. The gap of that theory is open.

## 11. A signed return to one square

**PROVED.** In the continuous-time expansion of §3 the entire degree-three term has
\[
                \int W_p S_3\,dU=0\quad\text{for every }p.       \tag{35}
\]
This holds separately for every choice of real input coefficients on the squares in the formal degree-three calculation. In particular a computation of the first return based only on unsigned propagation through one of the intermediate spins gives the wrong answer.

**Proof.** Denote Haar scalar products by parentheses. For any two squares $p,q$ and any centered finite sum $Z$, the product rule and $DW_p=4W_p$, $DW_q=4W_q$ give
\[
        (W_p,\Gamma(W_q,D^{-1} Z))=\tfrac12(W_pW_q,Z).
\]
Indeed the two terms with eigenvalue four cancel by self-adjointness. Put $Z=Q\Gamma(W_r,W_s)=(4-D/2)Q(W_r W_s)$. These scalar products cover the projection in (35), since $S_3=2D^{-1}Q\Gamma(S_1,S_2)$. If a square occurs just once among the four, it has a link absent from the other three: two distinct elementary squares share at most one link. Haar integration at that link kills the product, also with $D$ applied since it preserves each link label. Subtracting a constant causes no exception since a nonzero mean requires equal squares.

With two repeated squares and $p=q\ne r=s$, the two squared readings are independent under Haar. The centered single-square $Z$ is a function of its holonomy alone. To see independence, fix the possible common link and integrate one private link of each square. With $p=r\ne q=s$ or the exchange, the pairing is
\[
        (W_pW_q,\Gamma(W_p,W_q))
               =\tfrac14\int\Gamma(W_p^2,W_q^2)\,dU=0 ,
\]
since $D W_q^2$ is a mean-zero function of the second holonomy. In the all-equal case use the decomposition in §8. For $W=W_p$,
\[
 W^2=(1+\chi_1+\chi_2)/9,\qquad
 Q\Gamma(W,W)=2(\chi_1-\chi_2)/9 .
\]
The two characters are orthonormal, so the product has zero mean. This proves (35).

**PROVED, uniform slow-source response.** Write $\epsilon(h)$ for the lowest eigenvalue of $D-h\sum_p W_p$. The constant term $h|P|$ in the physical Hamiltonian is excluded here. Then
\[
 -\frac{\epsilon(h)}{|P|}
   =\frac{h^2}{36}+\frac{h^3}{432}
    +\frac{h^4}{256}\left(\frac4{243}+\frac{24}{729}
                     \left[\frac16+\frac3{28}+\frac5{36}\right]\right)
    +O(h^5).                                                    \tag{36}
\]
The expansion is convergent on a common neighborhood of the interval $0\le h\le3(13/10)^2/32$, with a volume-uniform absolute remainder bound. Here the source is constant in space and time, so the derivatives give integrated connected magnetic responses.

To check it, use $S_1=(h/4)\sum W_p$ and $-\epsilon=\int\Gamma(S,S)$. The quadratic term uses $\int W_p^2=1/9$. The cubic term is $2\int S_1\Gamma(S_1,S_1)=4\int S_1^3$ by integration by parts, and $\int W_p^3=1/27$. Distinct cross terms vanish by a private link. The term $2\int\Gamma(S_1,S_3)$ vanishes by (35). It remains to compute $\int\Gamma(S_2,S_2)$. Its inputs $Z_{pq}=Q\Gamma(W_p,W_q)$ are orthogonal for distinct unordered pairs, also with $D^{-1}$ inserted, by the same private-link and independence arguments. The single square gives $(Z_{pp},D^{-1} Z_{pp})=(4/81)(1/4+1/12)$. Only adjacent distinct squares contribute otherwise.

For such a pair the squared norms of the spin-$k$ parts of $W_p W_q$ at the common link are $d_k/729$ for $k=0,1,2$. Indeed, orient both traversals positively, using reality of the traces. The product at that link $U$ is $\operatorname{Tr}[(U\otimes U)(A\otimes B)]/9$ with independent Haar remainders $A,B$. Inserting the orthogonal spin projection gives the corresponding part. Integrating the two independent matrices using $\int A_{ij} A_{lr}=\delta_{il}\delta_{jr}/3$ gives the squared Hilbert–Schmidt norm of the projection divided by $81\cdot9$. The eigenvalues of $D$ are $6,7,9$, so $4-D/2$ has values $1,1/2,-1/2$. This yields the bracket in (36). There are twelve distinct neighboring squares per square, giving six unordered pairs per square, with factor four from the two orders squared. This proves (36). For example at a slightly larger reference input $h_0$ than the interval endpoint allowed by the strict inequalities in §8, the absolute pressure series per square is bounded by $\kappa (u'(h_0))^2$ by (5) and (2) with the new weights. Multiply this bound by $(|h|/h_0)^5$ for the tail. The logarithm of the constant-source matrix element divided by elapsed time converges to $-\epsilon$ by the positive ground state overlap. The derivative interpretation also follows by §7: at fixed order restrict time differences to a bounded interval, then discard the boundary fraction and remove the restriction by the integrable tree bound.

**PROVED, size of one possible saving.** Keep the intermediate common-link spin separate until the outer square has joined. Just the cancellation in (35) removes at least $(13/3888) A^3$ from the previous bound on the **continuous** degree-three vacuum size in §8. To see the normalization use $F_p=W_p/3$ and $\alpha=A/4$, so $S_1=\alpha\sum F_p$. For each intermediate spin in $F_pF_q$, let $m_k=4-L_k/2$ with $L_k$ its electric energy, and let $r_k$ be its squared norm divided by $\|F_p\|_2^2$. For an outer $F_q$ the absolute coefficient on the output $F_p$ before combining spins is $\alpha^3 |m_k|r_k/4$ per ordering of the inner pair, by the first identity of this section and the final inverse. The output has weight four. This coefficient is a lower bound on the absolute cost there, since the elementary spin-one square has only a one-dimensional invariant tensor at each of its four vertices. The discarded total is at least
\[
 \alpha^3\left(\frac4{81}+24\,\frac{1+3/2+5/2}{729}\right)
                  =\frac{13}{3888}A^3 .
\]
Here $r_k=1/81$ for each nonconstant intermediate spin of the coincident pair and $d_k/729$ for the distinct pair by the calculation above and the factor $1/3$ in $F_p$. The factor 24 counts twelve neighbors in two orders. The ratio $|P|/|E|$ is one. All these outputs were included before triangle inequalities in §§3 and 8. Their signed sums vanish and no other coefficients need to be changed. At $A=1/2$ this particular deduction is only $13/31104$, far short of the deficit below.


### The signed-expansion route left open by session one

**ARGUED.** Two different extensions matter. For the scalar bound, the first unresolved calculation at $b=4/3$ is how much of the repeated return to the *same* output network can cancel. In the present normalization $A=1/2$. The majorant overpays the critical input by
\[
           \frac12-\frac{\epsilon}{4}-\frac9{20}
                  =\frac{107}{6480}.
\]
A deduction of more than this amount at the trial value $y=9/10$, with a valid majorizing iteration and a strict excitation bound at a slightly smaller $y$, would cross that point. This is a target for that calculation only. It would not close spatial refinement.

**GUESS, concrete next attack.** Carry §11 beyond the first return. Separate the elementary one-square and two-square components of $S$ as signed functions before expanding the rest in (5). Diagonalize the linear map obtained by joining one more square from the same pair and projecting back onto these supports. Test its resolvent on the return to spin one, counting the cost of its complementary output as well. For the physical question one should also integrate one spatial blocking step on the logarithmic evolution (14). The first missing physical estimate is control of the extra interactions, including terms coupling different times, induced by eliminating spatial links on the weak side. The tolerance of §10 only handles a spatial potential after such an elimination. No claim that elimination preserves (11) is made. There is enough unfinished calculational work to keep the job open.

## 12. A different attack for equal spacings

**ARGUED.** The loss at the jump in §10 occurs before any spatial square can average a temporal one. To avoid it work directly in four dimensions. Use a heat bath as an auxiliary calculation and convert its bound to propagation in the physical time direction below. The useful small quantity will be the transmission from one side of a square to another after the two remaining sides have been integrated.

**PROVED, localization.** Use a four-dimensional periodic grid with periods at least four. Give each face $p$ density factor $\exp(t_p\operatorname{Tr}U_p)$ for SO(3), so equal spacings in (9) give $t_p=b/8$. Write $P_e$ for conditional expectation integrating the variable at $e$, $Q_e=I-P_e$ and $L=\sum_e Q_e$ in the probability space of the field. These letters are local to §§12 ff. For a square set $L_p=\sum_{e\subset p}Q_e$. Condition on all links outside it. The conditional law is
\[
 d\rho=Z^{-1}\exp(t_p\operatorname{Tr}X_1X_2X_3X_4)
                         \prod_{i=1}^4 d\nu_i(X_i),\quad
 d\nu_i(X)\propto \exp\left(\sum_{k=1}^{5} t_{ik}\operatorname{Tr}(XA_{ik})\right)dX .       \tag{37}
\]
Here the $X_i$ are oriented along the boundary and $A_{ik}$ are fixed rotations. Two different plaquettes share at most one link. This fact gives (37) with the five other incident couplings, using transpose and cyclicity. It also makes $P_e,P_f$ commute on pairs in no common square by conditional independence. If $L_p$ on every such four-site law has gap at least $1-c$, then
\[
                    L^2\ \ge\ (1-6c)L .                         \tag{38}
\]
Indeed the off-diagonal terms of $L^2$ inside squares sum to $\sum_p (L_p^2-L_p)$, bounded below by $-c\sum_p L_p=-6cL$. Every omitted pair gives a positive product of commuting projections. At finite volume the nullspace consists of constants, by equivalence to product Haar and successive coordinate averaging there. Thus $6c<1$ gives a uniform gap by the spectral theorem.

### 12.1 Separating one-link dependence

**PROVED.** In (37) first work in $L^2(\nu)$ for $\nu=\prod_i\nu_i$. Let $P_i^0$ integrate against $\nu_i$. Set $R_i=P_i-P_i^0$, which kills functions independent of $i$ and has output independent of $i$. Let $D_0=\sum_i(I-P_i^0)$. The product space decomposes orthogonally by the set of variables on which a tensor is centered, using $P_i^0$ and $I-P_i^0$ in each coordinate. Degree $k$ is set size $k$, the eigenvalue of $D_0$. Denote by $\Pi_j$ the projection on degree one at $j$ alone, and by $\Pi_H$ that on degrees two through four. All norms in this calculation use the product law.

Suppose the following bounds hold, for $g_i$ centered and depending just on $i$, and arbitrary $f$.
\[
 \|R_i f\|\le q\|(I-P_i^0) f\|,\qquad
 \|\Pi_j R_i g_i\|\le u\|g_i\|\ (j\ne i),\qquad
 \|\Pi_H R_i g_i\|\le v\|g_i\| .
\]
Then $L_p$ has gap at least $1-c$ if
\[
       d=(1+c)/2-q>0,\qquad  3u+\sqrt3\,qv/d<c,\qquad 0<c<1.          \tag{39}
\]
To prove it take a candidate spectral point $0<\lambda<1-c$. There are unit approximate eigenvectors orthogonal to constants in $L^2(\rho)$ by self-adjointness. Their equations hold up to $o(1)$ in the equivalent product norm. After subtracting their *product* means and projecting off constants, write them as $g+h$ with $g=\sum_i g_i$, $h=\Pi_H h$. Their norms stay bounded away from zero, since the original distance to constants is one. The projected equation is $(D_0-\lambda)(g+h)=\sum_i R_i(g+h)$ modulo constants and $o(1)$.

Put $J=\langle h,D_0 h\rangle^{1/2}$. Pairing with $h$ gives
\[
 (1-\lambda/2)J^2\le J(v\|g\|+qJ)+o(1)
\]
because $\sum_i\|P_i^0 h\|^2=\langle h,(4-D_0)h\rangle\le J^2$ and only the degree at least two output contributes. Pairing with $g$ gives
\[
 (1-\lambda)\|g\|^2\le 3u\|g\|^2+\sqrt3\,q\|g\|J+o(1).
\]
Indeed $\sum_i\|P_i^0 g\|^2=3\|g\|^2$, and $\sum_{i\ne j}\|g_i\|\|g_j\|\le3\|g\|^2$. Taking convergent subsequences of the bounded real numbers $J,\|g\|$ now contradicts (39). The kernel is again the constants. This proof does not require a discrete spectrum for the four-site heat bath.

### 12.2 Integrate the remaining sides first

**PROVED.** A better way to implement the separation in §12.1 is to use conditional correlations at each number of free sides. It avoids estimating the large block in (39). For $n=2,3,4$, condition on any $4-n$ links of (37). Let $a_n$ bound the absolute correlation of any two real readings on two distinct remaining single links in this conditional law. The means and variances here are in the actual conditional law, and the other $n-2$ links are integrated. Then
\[
                  \operatorname{gap}(L_p)\ \ge\
                         (1-a_2)(1-a_3)(1-a_4).                 \tag{40}
\]
In fact for $n$ free sides the map from the orthogonal direct sum of centered single-side spaces to their sum as functions has squared norm at most $1+(n-1)a_n$. Expand the squared norm and use $2xy\le x^2+y^2$. Its adjoint applied to a centered $f$ gives the list of the conditional means given each one side. Thus
\[
 \sum_i \mathbb E\operatorname{Var}(f\mid X_i)
       \ge(n-1)(1-a_n)\operatorname{Var}(f).
\]
Bound the left side by conditioning on $X_i$ and applying the gap with $n-1$ free links. Each one-link conditional variance is counted $n-1$ times. The one-variable gap is one, which proves (40) by induction.

**PROVED on paper, equal spacings.** For every choice
\[
                 0\le t_p\le1/6
\]
independently, one may use
\[
       a_2=117/1000,\qquad a_3=39/1000,\qquad a_4=14/1000 .
                                                                  \tag{41}
\]
The proof occupies §§13–14. Hence (38) gives
\[
             \operatorname{gap}(L)\ge
       6\cdot .883\cdot .961\cdot .986-5
                     =5024677/250000000>1/50 .                 \tag{42}
\]
All terminating decimals in the proof are exact rationals. This is a statement about the auxiliary heat bath. We will use locality as well to bound the Wilson transfer.

## 13. A rotation tilted by five staples

Use the law $\nu$ of any one of the four factors in (37). A staple here is the fixed product of the other three oriented links of a neighboring square. Write $X$ for the random rotation. We need bounds for *every* choice of these products, including coincident ones. For the Frobenius norm $\|\cdot\|_F$ and Euclidean operator norm $\|\cdot\|_{\rm op}$ we have
\[
 \|\mathbb E X\|_{\rm op}\le .364,\quad
 \inf_{A\in{\rm SO}(3)}\mathbb E\operatorname{Tr}(AX)\ge-.365,
 \quad
 \operatorname{Var}(\operatorname{Tr}(B^t X))\le .494\|B\|_F^2.    \tag{43}
\]

**PROVED on paper.** In the unit quaternion $q$ the trace in each term of the tilt is $4(v\cdot q)^2-1$ with $|v|=1$, by quaternion multiplication. Thus up to a scalar the exponent is a positive quadratic form of trace at most $10/3$. Add a scalar matrix to bring the trace to $10/3$, which only changes normalization, and diagonalize. In those axes the density relative to uniform measure on the three-sphere is proportional to
\[
       e^x,\quad x=(10/3)\sum_{i=1}^4 a_i Y_i,\quad
       Y_i=q_i^2,\qquad a_i\ge0,\quad\sum_i a_i=1.
\]
The entries of $X$ are quadratic forms in $q$ with traceless symmetric matrices. For a unit-vector pair $l,r$, $l^t Xr$ has matrix eigenvalues $1,1,-1,-1$, by rotating the axes on the left and right and using $X_{11}=q_1^2+q_2^2-q_3^2-q_4^2$ in scalar-first coordinates. More generally the matrix for $\operatorname{Tr}(B^t X)$ has squared Frobenius norm $4\|B\|_F^2$. Indeed under Haar its variance is $\|B\|_F^2/3$ by orthogonality of the entries. On the sphere a traceless form with matrix $T$ has variance $\|T\|_F^2/12$ by (44) below after diagonalization.

Write $\mathbb E_0$ for sphere average and $\mathbb E_P$ for the law tilted by $P=\sum_{n=0}^{10}x^n/n!$. The exact moment formula is
\[
         \mathbb E_0 Y^\beta=
         \frac{\prod_i (1/2)_{\beta_i}}{(2)_{|\beta|}} .         \tag{44}
\]
For example integrate the monomials against $e^{-|q|^2}$ first in separate coordinates and then in polar coordinates. The gamma integrals, divided by the constant case, give (44). We have $P\le e^x\le1.001 P$. Bound the tail by $x^{11}/[11!(1-x/12)]$, divide by $P$ and check at $10/3$ since $P/x^{11}$ decreases. This multiplicative bound also controls second moments of deviations from a prescribed center.

The following polynomial inequalities suffice. Write $\theta=7/20$. For $i\ne j$ and $\sum b_i=0$ they are
\[
\begin{split}
 4\mathbb E_P Y_i&\ge .638,\qquad
 2\mathbb E_P(Y_i+Y_j)\le1.362,\qquad
 8\mathbb E_P Y_iY_j\le .493,\\
 4\mathbb E_P[(b\cdot(Y-\theta a))^2]&\le .493 |b|^2.          \tag{45}
\end{split}
\]
Indeed the second moment matrix of $q$ is diagonal by sign symmetry. A rank-two projection has expectation in the quadratic form at most the largest sum of two diagonal entries, since its diagonal lies in $[0,1]$ and sums to two. The complement gives the other direction. The first two inequalities, with the factor $1.001$, now give the first two assertions of (43). For the last one separate the diagonal and off-diagonal parts of $T$. The off-diagonal monomials are mutually orthogonal and orthogonal to the centered diagonal part by sign symmetry. Their squared contribution is $\sum_{i<j}4 T_{ij}^2\mathbb E Y_iY_j$. For the diagonal use the explicit center in (45), an upper bound on the optimal squared error. Combining gives at most $.493\cdot1.001\|T\|_F^2/4$. This proves (43) given (45).

**PROVED, finite calculation for (45).** Here are all details of a small integer enumeration. The [exact implementation](work/bing_exact.py) and [output](work/bing_exact.log) accompany the proof. The corresponding Lean source is [Staples.lean](work/Staples.lean), unrun. Multiply (45) by $\mathbb E_0 P$, homogenize with $\sum a_i$ to degree 12, and scale by $4\cdot6^{10}\cdot13!$. Compare coefficients. Permutations leave 34 quadruples $\alpha$ of nonnegative integers summing to 12, in sorted order. For each one perform the following sums, starting at zero.

For each $0\le\beta\le\alpha$ with $n=\sum\beta_i\le10$, put
\[
 r=\alpha-\beta,\quad l=12-n,\quad h=l!/\prod r_i!,\qquad
 s=5^n6^{10-n}\frac{13!}{(n+3)!}\prod_i{2\beta_i\choose\beta_i},
 \quad w_i=1+2\beta_i.
\]
The scaled coefficients of the mass, first moments and second moments before homogenizing are
\[
 z=4(n+2)(n+3)s,\qquad m_i=(2n+6)w_i s,\qquad
 y_{ij}=w_i(w_j+2\delta_{ij})s.
\]
These follow by expanding the term of order $n$ and using (44). Add $hz,hm_i,hy_{ij}$ to $Z,M_i,N_{ij}$ respectively. For the centered matrix inequality add to $A_{ij}$ the integer
\[
 493\delta_{ij}hz-4000hy_{ij}
   +1400h(r_i m_j+r_j m_i)/l
   -490 h r_i(r_j-\delta_{ij})z/[l(l-1)] .
\]
The factors multiplying $h$ in the last two terms reserve one or two powers of $a$ for the center. The resulting multinomial coefficients are integers, with the prescribed zero when a power is absent. Set $B_{ij}=A_{ij}+A_{44}-A_{i4}-A_{4j}$ for $i,j\le3$, using the basis $e_i-e_4$. The complete comparison loop in pseudocode is

~~~text
for 0 <= a <= b <= c <= d <= 12 with a+b+c+d = 12
    form the sums for (a,b,c,d)
    check 4000 M_i >= 638 Z for each i
    check 2000 (M_i + M_j) <= 1362 Z and 8000 N_ij <= 493 Z for i<j
    write the upper triangle of B in row order as u,v,w,x,y,z
    check u > 0 and u x > v^2
    check u x z + 2 v w y > u y^2 + x w^2 + z v^2
~~~

All 34 pass. The three strict comparisons give positive definiteness by completing squares. Coefficients are thus nonnegative in the required directions, proving (45). No claim about the continuous optimization of the constants is needed.

## 14. The pair calculation

**PROVED.** Use real orthogonal spin matrices $D_j(X)$ as in §2. Write
\[
 e^{p\operatorname{Tr}X}=\sum_{j\ge0} C_j(p)\chi_j(X),\quad
 r_j(p)=C_j(p)/(d_j C_0(p)).
\]
This $p$ is a scalar. Expand the exponential. If $T_{nj}$ is the multiplicity of spin $j$ in the $n$th tensor power of spin one, $C_j=\sum_n T_{nj}p^n/n!$. For $p\ge0$ all coefficients are nonnegative and the series is absolutely uniform by $\sum_j d_j T_{nj}=3^n$. Multiplication in §2 gives
\[
 T_{00}=1,\quad T_{0j}=0\ (j>0),\quad
 T_{n+1,0}=T_{n1},\quad T_{n+1,j}=T_{n,j-1}+T_{nj}+T_{n,j+1}\ (j>0).
\]

For any of the one-link laws $\nu$ in (37), or its translate or inverse, put $m_0=1,m_1=.364$, $m_j=C_j(5/6)/d_j$ for $j\ge2$. Then
\[
 \|\mathbb E_\nu D_j\|_{\rm op}\le m_j,\qquad
 \sup_{j\ge2}m_j\le .148,\qquad \sum_{j\ge0}d_jm_j\le3.15 .    \tag{46}
\]
For spin one use (43). At each order in the numerator of a higher spin average the integral, after expansion into staples, is a sum of integrals of $D_j(X)$ times $n$ factors $\operatorname{Tr}(XA_k)$. Its operator norm for a single ordered list of staples is bounded by $T_{nj}/d_j$. Indeed Haar averaging $D_j\otimes X^{\otimes n}$ projects onto the invariant subspace of rank $T_{nj}$. To get a matrix entry between unit vectors $v,w$ in the first factor, contract the other factors against the tensor of the fixed rotations. For each orthonormal invariant vector in that projection, contracting against $v$ or $w$ leaves norm $1/\sqrt{d_j}$ by the reduced density argument of §2. Cauchy–Schwarz gives the claimed bound. Sum with total tilt at most $5/6$. The denominator is at least one by Jensen and Haar mean zero. Translates and inverses preserve the operator norms.

The following are the exact arithmetic bounds used here and below, for $0\le p\le1/6$.
\[
 C_0(p)\le1.015,\qquad r_1(p)\le .0602,\qquad
 \sum_{j\ge2} r_j(p)\le .00328,\qquad
 \sum_{j\ge2} d_j r_j(p)\le .017 .                             \tag{47}
\]
Here $r_1$ is increasing since it is the mean trace divided by three and its derivative is a variance divided by three. For the sums we simply drop $C_0(p)\ge1$. For reproducibility truncate the $C_j$ after $n=N$, writing $c_j$ for the truncated values **only in this arithmetic paragraph**. The omitted total with weights $d_j$ is at most
\[
                  R=\frac{(3p)^{N+1}}{(N+1)!(1-3p/(N+2))}.
\]
The integer recurrence above and rational substitution give the following comparisons.

| $(p,N)$ | Upper bounds with the tail included |
|---|---|
| $(5/6,14)$ | $\sum_{j\ge2}c_j+R<1.058$, $c_2+R<5(.148)$, $\sum_{j\ge3}c_j+R<7(.148)$ |
| $(1/6,7)$ | $c_0+R<1.015$, $c_1+R<3c_0(.0602)$, $\sum_{j\ge2} c_j+R<.017$, $\sum_{j\ge2} c_j/d_j+R/5<.00328$ |

See [rational recurrence](work/coef.py), [output](work/coef.log), and [Lean comparisons](work/Pair.lean). These bounds give (46)–(47), since $1+3(.364)+1.058=3.15$.

**PROVED, variance on higher representations.** For $B$ real and any single-side law as in (46),
\[
 \operatorname{Var}_\nu(\operatorname{Tr}(B^t D_j))
       \le V_j\|B\|_F^2,\qquad V_1=.494,\quad
                     V_j=3.15/d_j\quad(j\ge2).                 \tag{48}
\]
For $j\ge2$ use even the uncentered square. Let $P_k$ project to spin $k$ in $j\otimes j$. The expectation of the tensor product is block diagonal and has norm at most $m_k$ on that block. The trace norm of $P_k(B\otimes B)P_k$ is at most $d_k\|B\|_F^2/d_j$. Split at $(B\otimes I)(I\otimes B)$ and use the two Hilbert–Schmidt norms, with $P_k$ on the outside. Their squares are each $d_k\|B\|_F^2/d_j$ since the partial traces of the projection are scalar by invariance. The trace pairing estimate follows also by ordinary Cauchy–Schwarz on the entries after the split. Sum over $k$ and apply (46).

**PROVED, (41).** In a conditional $n$-side law distinguish two links $X,Y$ and integrate the other $k=n-2$ links. Relative to the two one-link probabilities $\nu_X,\nu_Y$ the unnormalized pair density $K$ is the integrated plaquette exponential divided by $C_0(t_p)$. Fixed sides give orthogonal matrices. In the expansion of $K$ each further integrated link inserts a matrix of norm at most $m_j$ in the corresponding position around the trace. In particular the constant term is one. Both one-sided averages of $K$ are at least
\[
                  l=.925 .                                      \tag{49}
\]
Indeed hold all other variables fixed when averaging one link and use (43) and Jensen. The result is at least $(1-.365/6)/1.015>.925$. The total $D=\mathbb E_{\nu_X\nu_Y} K$ has the same lower bound.

Take functions $f(X),g(Y)$ centered for their respective *product* factors and of norm one there. Then the matrix $\mathbb E f D_j(X)$ has Frobenius norm at most $\sqrt{V_j}$ by (48) and duality, and likewise for $g$. With the expectations below in the product law, trace Cauchy–Schwarz on the two marked matrices gives
\[
\begin{aligned}
 |\mathbb E f g K|&\le H_k
    =3(.0602)(.494)(.364)^k+3.15(.00328)(.148)^k,\\
 \max\{|\mathbb E f K|,|\mathbb E g K|\}
      &\le B_k
    =3(.0602)(1.22)(.364)^{k+1}+.017(1.78)(.148)^{k+1}.         \tag{50}
\end{aligned}
\]
In the second bound the one marked matrix costs $\sqrt{d_j V_j}$ in trace norm. Use $1.22^2>3(.494)$ and $1.78^2>3.15$. In particular the factors $.364$ on the extra links come from integrating the rotations *before* taking norms.

The covariance in the pair law is $(\mathbb E f g K-\mathbb E f K\,\mathbb E g K/D)/D$. Its marginal variances are at least $l/D$ by (49), taking the infimum over subtracted constants. Shifting and scaling the test functions at the start leaves absolute correlation unchanged. Thus the required correlation is at most
\[
                    (H_k+B_k^2/l)/l .
\]
For $k=0,1,2$ these three rational numbers are respectively less than $.117,.039,.014$ by substitution, proving (41). See [exact calculations](work/roundexact.py) and [fractions](work/roundexact.log). Decimal printouts in the logs are unused. This finishes (42).

## 15. From the heat bath to the physical transfer

**PROVED.** For the **isotropic** action, $0<b\le4/3$, the second invariant eigenvalue of the physical one-step transfer divided by its first is at most
\[
  \begin{cases}
    e^{-1/10} &\text{on even spatial periods},\\
    e^{-1/16} &\text{on arbitrary spatial periods}.
  \end{cases}                                                  \tag{51}
\]
Every spatial period is at least four. We prove a bound also at finite time period. The heat-bath time will not occur in the conclusion.

### 15.1 An ordered product of projections

Call two distinct links neighbors if they belong to the same plaquette. For neighbors $e,f$ we have
\[
 \|Q_e P_f h\|_2\le\|Q_e h\|_2+.117\|Q_f h\|_2 .               \tag{52}
\]
For nonneighbors omit the second term by commutation. To see (52), condition on every variable except the two. Modulo the conditional constants the ranges of $P_e,P_f$ are the centered single-variable spaces for the other variable. Their mutual projection norm is at most $a_2$ by (41). Their sum is closed since $a_2<1$. Its orthogonal complement is the intersection of the ranges of $Q_e,Q_f$. On this intersection $P_f$ vanishes. On the closed sum write a vector as $u+v$ from the ranges of $P_e,P_f$ respectively. We have
\[
 \|Q_e Q_f(u+v)\|^2
    =\|Q_e P_f u\|^2
    =\|P_f u\|^2-\|P_e P_f u\|^2
    \le a_2^2(\|u\|^2-\|P_f u\|^2)
    =a_2^2\|Q_f(u+v)\|^2 .
\]
Indeed $K=P_e P_f P_e$ on the centered first range lies between zero and $a_2^2 I$, so $K-K^2\le a_2^2(I-K)$. Now use $Q_e P_f=Q_e-Q_e Q_f$ on the sum, orthogonal splitting and integration. No independence at distinct times is assumed.

Perform one pass $S$ applying each $P_e$ once to a function, in a fixed order. Let $x_e$ be the norm removed by the projection at its turn. Then
\[
 \sum_e x_e^2=\|h\|^2-\|S h\|^2,\qquad
       \|Q_e S h\|\le .117\sum_f M_{ef} x_f ,
\]
where $M_{ef}$ indicates a neighbor applied **after** $e$. At the turn of $e$ its residual is zero. Apply (52) to every subsequent update. Thus on centered functions, by (42),
\[
        \|S h\|^2\le \frac{K^2}{K^2+1/50}\|h\|^2,\qquad
                        K=.117\|M\|_{\rm op}.                  \tag{53}
\]
The degree is 18, so $\|M\|_{\rm op}\le18$ by row and column sums. A useful saving is possible for even periods.

**PROVED, ordering.** Take the time period even. First update spatial links on odd slices, then all temporal links, then spatial links on even slices. This gives the bound 18 for all spatial periods with any internal order. For even spatial periods one can replace 18 by 12. Within a spatial slice first order the three directions, then the two parities of the starting spatial vertex. Within these six classes there is no adjacency. For the temporal group the bound 6 suffices, by the six parallel neighbors. In the spatial group, in the same direction there are four spatial neighbors of opposite parity. For another direction the four neighbors split two and two between parities. The Euclidean norms on the six classes are therefore majorized by the upper triangular $6\times6$ matrix $B$ with zero diagonal and entries above the diagonal equal to 2 except for 4 at $(1,2),(3,4),(5,6)$. Here and below use the square root of the product of maximum row and column sums for each rectangular block, by Cauchy–Schwarz. Then $\|B\|\le8.2$. Indeed $B^tB$ applied to $(1,50,43,86,75,100)$ gives $(0,3232,2832,5608,4920,6520)$, componentwise below $8.2^2$ times the input. A positive comparison vector bounds spectral radius by taking the maximum absolute coordinate relative to that vector.

Between the two spatial groups there are at most two parallel neighbors. The temporal to spatial blocks have norm at most $\sqrt{6\cdot 4}<5$, since a temporal link sees six spatial links at each end and a spatial link sees four temporal ones. Thus a final upper bound is the norm of
\[
                       B'=\begin{pmatrix}8.2&5&2\\0&6&5\\0&0&8.2\end{pmatrix}.
\]
Its square in the sense $(B')^t B'$ on $(68,86,100)$ is componentwise below $144$ times that vector. This proves the claimed 12.

### 15.2 Keeping physical time separate

**PROVED.** For any two centered square-integrable readings $F,G$ on spatial links at time slices of periodic distance $s$,
\[
 |\mathbb E \bar G F|\le
   2\exp[-2\lfloor s/2\rfloor\,\operatorname{arsinh}(1/(\sqrt{50}\,K))]
                                      \|G\|_2\|F\|_2 .          \tag{54}
\]
Use the corresponding upper bound on $K$ in (53). This works even with the varying nonnegative couplings of (42).

Start with $F$ on slice zero, using that slice as even. For $0\le j\le\lfloor s/2\rfloor$,
\[
              \langle G,(S^*S)^j F\rangle=\langle G,F\rangle .
\]
An update on a link absent from the current function does nothing. An effective spatial update at time $i$ can introduce spatial links only at $i,i\pm1$, and temporal links on the two adjacent intervals. A temporal update can introduce other temporal links in its own interval and spatial links at its ends. Inside either spatial parity group a newly reached time of the opposite parity cannot be updated. In the first pass the odd and temporal groups do nothing initially. The even group can reach distance one. The reverse pass repeats that even group, then uses temporal links, then updates odd slices, reaching distance at most two. Inductively after $j$ such products the furthest spatial distance reached is $2j$, the last actual spatial updates being within $2j-1$. Consecutive repetitions of an odd group at the join do not extend the reachable times. Hence every effective update is on a link absent from $G$ and preserves the pairing by self-adjointness. This argument works also at the half-period.

Now $S^*S$ is positive and its spectrum off constants lies in $[0,R]$, $R=K^2/(K^2+1/50)$. Use the degree $j=\lfloor s/2\rfloor$ polynomial
\[
       p_j(y)=T_j(2y/R-1)/T_j(2/R-1),
\]
where $T_j(\cos t)=\cos(jt)$. It is a polynomial by the cosine recurrence and $T_j(\cosh t)=\cosh(jt)$ by the same recurrence. It is one at $1$, so preserves the pairing above. Its supremum on $[0,R]$ is at most $2\exp[-j\operatorname{arcosh}(2/R-1)]$. The double-angle identity proves (54). For $K=.117\cdot12$ the inverse hyperbolic sine exceeds $1/10$, and for $K=.117\cdot18$ it exceeds $1/16$. Use $\sinh y\le y/(1-y^2/6)$ for these positive $y$ by the factorial series and square the rational comparisons.

For constant couplings send the even time period to infinity with fixed spatial periods. By (11) the symmetric transfer is $T=D_s P D_s$ on invariants with
\[
  D_s=\exp\left(\frac{t_p}{2}\sum_{p\ {\rm spatial}}\operatorname{Tr}U_p\right)
\]
for common coefficient $t_p=b/8$. Here $P$ is the product convolution with one-link density $\exp(t_p\operatorname{Tr}X)/C_0(t_p)$. The character expansion above gives positive multipliers for every spin. The kernel is continuous and strictly positive at finite volume, the top eigenvalue $\rho$ is simple with positive eigenfunction $\psi$, and the vacuum limit follows as in §4.3. For clarity, a nonnegative top eigenvector is obtained by taking absolute values in the Rayleigh quotient. It becomes strictly positive by the integral equation. A sign-changing top eigenvector would strictly improve under absolute values, proving simplicity. The top eigenfunction is invariant since $T$ commutes with the gauge action. These arguments also apply on the whole spatial product before restriction, with the physical transfer given by the restriction.

A nonzero invariant eigenvalue $\lambda$ off the vacuum has continuous eigenfunction $\phi$. Take $F=G=\phi/\psi$ at their respective times. It is bounded and centered in $\psi^2dU$. Its normalized correlation is $(\lambda/\rho)^s$. Use (54) and let $s\to\infty$ to prove (51). Thus for any centered invariant slice reading the positive autocorrelation obeys the ratio bound at **every** later increment, without the prefactor in (54), by the spectral expansion. No restriction on the spatial wavelength was used.

## 16. One slow signal that survives at equal spacings

**PROVED.** Set $n_s$ equal to the number of spatial sites. At fixed common $0<t_p=b/8\le1/6$ take the slice reading
\[
      Y=n_s^{-1/2}\sum_x a_x W_{12}(x),\qquad |a_x|=1 ,
      \qquad Y_c=Y-\langle Y\rangle .
\]
The coefficients may in particular all be one. In the infinite-time vacuum with spatial periods at least four write
\[
       G_N(j)=\langle Y_c\psi,(T/\rho)^j Y_c\psi\rangle,\qquad
       \|\psi\|_2=1 .
\]
There is $B<\infty$ depending on the coupling alone such that
\[
 \frac{e^{-8}}{63}\, e^{-Bj}\le G_N(j)\le400,\qquad
         G_N(j+k)\le e^{-\eta k}G_N(j)\quad(j,k\ge0),             \tag{55}
\]
where the indices are integers and $\eta$ is $1/10$ or $1/16$ as in (51). In particular the energy support of a nonzero fraction of the variance stays in a bounded band in lattice units. The proof of survival below works directly at positive step. It avoids taking any fine-time approximation.

**Equal-time bounds.** Work first with periodic time. Conditional density at any link is at least $e^{-4}$ relative to Haar, by the trace range $[-1,3]$ and six coefficients at most $1/6$. Pick a set of direction-one links on the slice, no two neighbors, of size at least $n_s/7$. Greedily selecting a link removes itself and at most six parallel neighbors. Condition on everything else. These variables are conditionally independent and $Y$ depends on each through two squares. The conditional variance is the sum of the corresponding variances. Replacing each conditional integration by Haar costs at most the factor $e^{-4}$ in a lower bound by the best-constant definition of variance. Each of the two traces has Haar mean zero on this link. In the remaining expectation of the Haar square of their phased sum, integrate a different link of the first square absent from the second, using the lower density bound again. This link is outside the chosen set, since it shares the first square with the chosen link. In taking this second expectation one can use the full original law since the first variable has already disappeared from the integrand. The cross term vanishes and the first normalized trace has mean square $1/9$. Thus $\operatorname{Var}(Y)\ge e^{-8}/63$. On the other hand $\sum_e\|Q_e Y\|^2\le8$ by $2n_s$ affected links with at most two summands of size $1/\sqrt{n_s}$ each. Use (42) for the upper variance bound and pass both bounds to the vacuum.

### 16.1 A local estimate for the inverse transfer

**PROVED.** There is a finite $C=C(t_p)$ such that
\[
 \langle Y_c\psi,(T/\rho)^{-1}Y_c\psi\rangle_{\rm form}
                \ \le\ G_N(1)+C.                              \tag{56}
\]
The benefit is that all pairs of disjoint plaquettes cancel from the difference. No large-volume norm of the vacuum wave function enters.

Here are the domain details. On one link let $p(X,Z)$ denote the positive convolution kernel of $P_e$ at this coupling, using the notation of (11). For $A,B$ multiplication by constants one or by individual matrix entries in spin one (including transposes), the form kernel of
\[
                       P_e A P_e^{-1} B P_e
\]
is continuous with absolute value at most $C_1 p(X,Z)$ for a common finite $C_1\ge1$. To see this, $A(\cdot)p(\cdot,X)$ belongs to the form domain of the inverse uniformly in $X$, continuously in the corresponding norm. Its input spin $j$ before multiplication has Haar norm $d_j r_j$, since a translated character has norm one. Only output spins at distance at most one occur. For $p_*=t_p>0$ the recurrence of §14 gives
\[
 \frac{p_*^l}{l!d_l C_0(p_*)}\le r_l,\qquad
             d_j r_j\le e^{3p_*}\frac{(3p_*)^j}{j!} .
\]
The first bound keeps the top spin at order $l$ and the second sums orders $\ge j$. Hence $\sum_j d_j r_j\max_{|l-j|\le1,\ l\ge0} r_l^{-1/2}<\infty$ by the factorial ratio. This proves uniform convergence in the inverse form norm and continuity from the finite sums. Pairing two such vectors gives the kernel bound since $\min p>0$. When $A$ or $B$ is one the kernel reduces to the ordinary one-sided multiplication times $p$, by cancellation of the inverse on its spectral domain.

Put $R=D_s\psi>0$, so $P R=\rho D_s^{-1}\psi$. At finite spatial volume the preceding form calculation tensorizes for finite products of matrix entries. Indeed the one-link inverse square roots act on simple tensors, and uniform continuity and bounds on the form vectors permit integration against the continuous $R$. The inverse quadratic form of $T=D_s P D_s$ at $v$ equals $\|P^{-1/2} D_s^{-1}v\|^2$, also as an extended nonnegative quantity. This follows by writing it as the supremum over $w$ of $2\operatorname{Re}\langle v,w\rangle-\langle w,Tw\rangle$ and changing variables to $D_s w$. One can use all functions, since the vector is invariant and the projection to invariants commutes with $T$. It follows that the left side of (56) is
\[
            \rho^{-1}\langle R,P\overline{Y_c}P^{-1}Y_c P R\rangle .
\]
For two squares with disjoint link supports the kernel identity is exactly
\[
                   P W_p P^{-1} W_q P=W_q P W_p .
\]
It also holds if either reading is a constant. It follows link by link from the preceding reduction. Replacing each pair by the right side thus gives $G_N(1)$, using real symmetry to interchange the two endpoints. For overlapping squares each left kernel has modulus at most $27^2 C_1^4$ times the product kernel of $P$, by expanding the two normalized traces in matrix entries. Each has at most $3^4$ terms with factor $1/3$ and there are at most four common links. The right kernel costs at most one times $P$. The positive comparison is integrated against $R$ at both ends and $\langle R,P R\rangle=\rho$. There are at most $5n_s$ ordered overlapping pairs in this one orientation, each with coefficient modulus $1/n_s$. This proves (56) with $C=5(27^2 C_1^4+1)$.

Now normalize the transfer spectral measure of $Y_c\psi$ by $\sigma^2=G_N(0)$. Its inverse first moment is at most $1+C/\sigma^2$ by (56). Jensen applied to $x^{-j}$ on positive $x$ with $x$ the inverse eigenvalue gives the lower bound in (55) for $B=\log(1+63e^8 C)$. At least half the variance has $-\log(\lambda/\rho)\le B+\log 2$ by the same moment bound. Equation (51) gives the other side and the ratio. The constants need not be sharp.

## 17. Interactions across time and the spatial limit

**PROVED.** There is room for additional interactions that depend on several times. On the original four-dimensional torus multiply the weight by
$\exp(\sum_A J_A)$ where $A$ runs over nonempty sets of links and $J_A$ are real bounded functions on those sets. Write $\omega_A=\sup J_A-\inf J_A$. If
\[
             \sup_e\sum_{A\ni e}|A|\omega_A\le1/2500,           \tag{57}
\]
the heat-bath gap is at least $1/100$. The bound does not require a sign or gauge invariance of the perturbation. Here and below use the **new** conditional expectations. There is no presumption of a reflection-positive transfer for the perturbed law.

For a square the local perturbation has oscillation at most $4/2500$. Comparing a probability with its tilt of oscillation $h$ costs at most a factor $e^{-h}$ in a heat-bath gap lower bound. Indeed both the variance and each conditional variance after integration are infima of squared errors over the same subspaces for the two laws, so use the lower density ratio in the numerator and upper in the denominator. For two links with no common square the unperturbed conditional law factors. Absorb every tilt depending on only one of them into that product. The remaining joint log tilt has oscillation at most $u_{ef}=\sum_{A\ni e,f}\omega_A$. Thus
\[
 Q_eQ_f+Q_fQ_e\ge -u_{ef}(Q_e+Q_f)
\]
by the same gap comparison on the pair and $1-e^{-u}\le u$. Since $\sum_{f\ne e}u_{ef}\le1/2500$, (38) and (42) lose at most $6\cdot4/2500+1/2500=1/100$. This proves the assertion. In particular the argument does not require a perturbed action to split into a potential and a one-link temporal convolution.

### 17.1 A local covariance bound

**PROVED.** Let $d(e,f)$ denote the periodic $\ell^1$ distance of link midpoints in the four-dimensional lattice, and $\operatorname{diam}(A)$ the maximum such distance. Impose (57) with each term further weighted by $e^{\operatorname{diam}(A)}$. For two local readings $F,G$ whose supports have distance $d$ we have
\[
 |\operatorname{Cov}(G,F)|\le
 e^{-d/600}\sqrt{\operatorname{Var}F\operatorname{Var}G}
         +\tfrac15 e^{-d/6}\mathcal D(F)\mathcal D(G),
 \qquad \mathcal D(F)^2=\sum_e \|Q_e F\|_2^2.                 \tag{58}
\]
The unperturbed bound also holds for any inhomogeneous nonnegative couplings up to $1/6$. The rate in (58) is for use in volume comparison. The physical transfer has the stronger estimate (51).

Here are details. In a two-variable law the heat-bath gap is at most one minus the absolute correlation of any two separate readings. Indeed take their centered variance-one versions with sign chosen for correlation $r\ge0$, and test with their sum. Its variance is $2+2r$ and the two integrated conditional variances sum to at most $2(1-r^2)$ by testing linear predictors. The unperturbed pair gap is at least $1-a_2$ on neighbors by (40)'s two-site proof, and one on nonneighbors. By the pair tilt comparison the new correlations are thus at most
\[
      A_{ef}=.117\,{\bf1}_{e,f\ {\rm neighbors}}+u_{ef}
       \quad (e\ne f),\qquad A_{ee}=0 .
\]
Consequently (52) holds for all pairs with this replacement. Set $v_e(F)=\|Q_e F\|_2$. The nonnegative vector inequality
\[
              v(e^{-sL}F)\le e^{s(A-I)}v(F)
\]
follows by applying (52) to $I-\delta L=(1-\delta |E|)I+\delta\sum P_f$ for $\delta\le1/|E|$, then taking powers with $\delta=s/n$ and $n\to\infty$. The absent diagonal update gives the $-I$. With the weight $w_e=\exp(d(e,\operatorname{supp} F))$ the conjugated matrix $wAw^{-1}$ has row and column sums at most $18(.117)e+1/2500<6$ since neighbor midpoints have distance at most one. It follows that $\|w v(e^{-sL}F)\|_2\le e^{5s}\mathcal D(F)$ by the exponential series.

Center the readings. Integrate the derivative of $\langle G,e^{-sL}F\rangle$ up to $s=d/6$, bounding the integrand by $e^{-d+5s}\mathcal D(F)\mathcal D(G)$ by the projection identity. The remaining pairing is bounded by the heat-bath gap just proved. This gives (58).

### 17.2 Infinite spatial volume, equal spacings

**PROVED.** At fixed $0<b\le4/3$ with the unperturbed action, for phases all one, $G_N(j)$ converges for each $j$ as the shortest spatial period tends to infinity. Write $G(j)$ for the limit. With the lattice spacing $a$ in all directions and $G_{\rm ph}(ja)=G(j)$,
\[
 0< G_{\rm ph}((j+k)a)\le e^{-k/10}G_{\rm ph}(ja)
                   \qquad (j,k\text{ nonnegative integers}).   \tag{59}
\]
In particular an increment of eleven spacings suppresses the surviving signal by more than a factor of three, independently of how late one starts. One can also take the periodic time limit jointly at fixed $j$.

To see this, place any fixed product of finitely many local bounded readings deep inside a common coordinate cube of radius $R$ in two tori. Set all plaquette coefficients crossing from links inside the cube to those outside to zero by linear interpolation. Use, for example, links with both endpoints inside as the inside set. Each expectation derivative is a sum of covariances with the crossing traces times their original coefficients. The number of such terms is bounded by a constant times $(1+R)^3$ and the distance to the fixed readings is $R-O(1)$. In (58) each $\mathcal D$ is bounded by the square root of the support size times the supremum norm. Thus the error tends to zero uniformly in all larger periods by exponential decay. At the endpoint the inside laws are identical since the outside factors cancel. This proves convergence for the local expectations, including products, and hence for their covariances.

By translation invariance the zero-momentum pair is the sum over spatial displacements of the covariance with a fixed square. Use shortest representatives for the displacements. Equation (58) bounds the tail by a summable exponential uniformly in the periods. Pass first on bounded displacements and then in the sum. This also identifies the limit obtained by taking time first by §15. The lower bound passes by (55), and the stronger ratio passes along even spatial periods, which have the same limit. The numerical factor uses $\exp(11/10)>3$ by retaining through degree five. The spectral measures in the variable $\lambda/\rho\in[0,1]$ converge by polynomial density and the uniform mass bound. Equation (56) bounds the integral of the inverse also in the limit, by first truncating it. Thus there is genuine finite-energy weight in this response. The photon calculation (34) violates (59) by its late-time ratio. The comparisons with the missing single-field conditional structure of items 82–83 in §9 apply here through (37), (41) and the product-space kernel of (38).

## 18. Integrating links, including interactions between times

There is a stronger consequence of the four-link calculation. One can integrate **any subset** of the links and still control the dependence of the resulting force on distant retained links. In particular this gives a bound for an exact change of spacing, in the bare interval of §12.

### 18.1 Arbitrary fixed links and a wall of any area

**PROVED.** Freeze an arbitrary subset of links to arbitrary group values. The remaining heat bath for the unperturbed Wilson action still has gap at least $1/50$ for $0\le t_p\le1/6$. In the proof of (38) sum over just the free links in each square. With one such link the conditional gap is one. With two, three or four the proof of (40) uses the corresponding initial part of the product. The fixed rotations inside the square were allowed in (46)–(50). Each free link still belongs to six squares.

For the conditional law of the remaining links we have, for arbitrary square-integrable readings on supports separated by midpoint distance $D$,
\[
 |\operatorname{Cov}(G,F)|\le 2 e^{(1-D)/16}
                            \sqrt{\operatorname{Var}F\operatorname{Var}G}.
                                                                  \tag{60}
\]
To verify this use the graph of free links with the adjacency of §15. It has degree at most 18. Give each link its integer graph distance from the support of $F$. Components never reached are independent of it and may be omitted, integrating out their part of $G$. First update odd distances, then even distances. An update can extend dependence by at most one in distance, even for a whole parity group, since a new neighbor of the same parity has the same distance. The first odd group does nothing. As in §15, $(S^*S)^j$ can reach distance $2j$ with all effective updates at distance at most $2j-1$. Graph distance is at least midpoint distance. Use $j$ equal to the integer part of half the minimum graph distance to $G$ in (54), and (53) with 18. This proves (60). It makes no reference to the number of links in either support.

Let $\mathcal H$ be the logarithm of the density on any specified retained set obtained by integrating the other links. Write $D_v$ for varying the retained rotations by left multiplication with rotations with angular velocity vectors $v_e\in\mathbb R^3$. For two sets of retained links separated by $D>1$,
\[
 \left|D_w D_v\mathcal H\right|
     \le 3600\, e^{(3-D)/16}\|v\|_{\ell^2}\|w\|_{\ell^2}          \tag{61}
\]
when $v,w$ are supported on the respective sets. This is a bound in operator norm, including the response to a constant normalized displacement along an arbitrarily large wall. It is uniform in all values on the retained set.

Indeed $D_v$ of the original log weight is a sum $S_v$ of derivatives of plaquette terms. Each term differentiated in one link $e$ has absolute value at most $2t_p |v_e|\le |v_e|/3$ by the angle formula. For a free link $i$ this gives
\[
  \|Q_i S_v\|\le \tfrac13\sum_{e\ {\rm neighbor\ of}\ i}|v_e|,
  \qquad \sum_i\|Q_i S_v\|^2\le36\|v\|_{\ell^2}^2.
\]
Here one may discard terms independent of $i$ before applying the orthogonal projection. Use the degree bound on both sides of the neighbor matrix. Thus the conditional variance is at most $1800\|v\|_{\ell^2}^2$. Differentiating the finite integral twice gives the mean of the direct second derivative plus the conditional covariance of $S_v,S_w$. The first term vanishes since no square meets both sets. The two scores depend on free links separated by at least $D-2$. Equation (60) proves (61), using the trivial covariance bound when $D\le2$. For a single link at each end the constant 3600 can be replaced by 8, since $\|S_v\|_\infty\le2|v|$ there.

In particular (61) is a bound for the *full* response with fixed boundary links. Row 2746 §30 concerns a different posterior, a different group action and a refinement limit. No assertion about its integral over reports at growing bare coupling is implicit here.

### 18.2 An exact coarse action

**PROVED.** Let each fine period be $L$ times a coarse period of at least four. Retain the ordered product along each straight coarse bond of $L$ fine links and discard everything else. Use this in all four directions. For $0\le t_p\le1/6$ the log of the pushforward density relative to coarse product Haar has an expansion in gauge-invariant real interactions $J_A$ on coarse links. For all sufficiently large integers $L$, with absolute constants independent of periods and couplings,
\[
 \sup_i\sum_{A\ni i}|A|\, e^{\operatorname{diam}_{\rm coarse}(A)}
                    \operatorname{osc}(J_A)
                      \ \le\ C e^{-L/128}.                      \tag{62}
\]
Thus for large $L$ the exact coarse law satisfies the weighted perturbation estimate of §17 with zero plaquette head. Arbitrarily many times can occur in its interactions. There is no assertion that the coarse density is again Wilson. This statement concerns straight products without smoothing.

**Proof.** First consider the fine conditional log density of just one link $e$ given any set of other links $B$. Adding pins at distance at least $r>1$ from $e$ changes this log density by at most $C_0 e^{-r/32}$ pointwise. To see this, fix *all* the pins, integrate the rest, and compare two choices of values of the added pins. Subtract the two log densities as functions of $U_e$. Their oscillation is bounded by the sum over added pins $f$ of
\[
               8\pi^2 e^{(3-d(e,f))/16},
\]
by integrating (61) for individual links along rotations of angle at most $\pi$ in each argument. Normalizing in $U_e$ changes only a constant, and the difference of normalized log densities must take both weak signs. The sum is at most $C_0 e^{-r/32}$ since at most $4(2n+5)^4$ link midpoints are within distance $n+1$ of a given one on any torus. For example take $C_0=32\pi^2 e^{4/16}\sum_{n\ge0}(2n+5)^4 e^{-n/32}$, increasing it if necessary for rounding $r$ down. Finally the less conditioned density is a probability mixture of the densities with the added pins. The same pointwise ratio bound holds against this mixture. In particular this estimate is uniform even in pins arbitrarily close to $e$ which are held fixed throughout.

The retained fine paths are disjoint in their edges and meet only at coarse vertices. In the joint marginal of any subset of complete paths, internal-vertex gauge transformations can put every link except a chosen one on each path equal to the identity, transferring the product to the chosen link. Thus the joint density depends just on the products, with exactly the same value as their density relative to coarse product Haar. This uses the pushforward of path product Haar to Haar, and equality of continuous densities at all representatives. It also proves a useful statement for a conditional density. Given the earlier complete paths, the density on a new product is the conditional density of its middle fine link with all other links of that path fixed to the identity and the earlier paths fixed at their representatives. Indeed the numerator is the complete-path marginal just described, and integrating the middle link gives the earlier-path marginal. This avoids treating a product constraint as a regular one-link tilt.

Order the coarse links arbitrarily. For link $i$ write $f_{i,n}$ for the conditional log density given just its predecessors with coarse midpoint distance at most the integer $n$. Put $f_{i,0}=0$, since a single open path is Haar by endpoint gauge invariance. For each $n\ge1$ take the interaction $f_{i,n}-f_{i,n-1}$ on $i$ and the indicated predecessors within $n$. These telescope and the density chain rule gives precisely the required log density. Each conditional is a ratio of gauge-invariant marginal densities, hence is itself invariant under coarse gauge transformations. Equal sets of arguments can be combined at the end.

The fine midpoint chosen on $i$ is within $1/2$ of its geometric middle. Every different coarse path stays at fine distance at least $L/2-1$ from this link, since transverse paths are at integer coarse coordinates along the direction of $i$, and parallel ones either differ transversely or start beyond the endpoint. A path added at stage $n$ has in addition distance at least $L(n-1)-L/2-1$ by the triangle inequality. The maximum of the two bounds is at least $Ln/4-1$ for every $n\ge1$. Thus the individual oscillation is at most $2C_0 e^{1/32} e^{-Ln/128}$ when $L$ is large enough. Each set has diameter at most $2n$, size at most $4(2n+5)^4$, and for a fixed coarse link there are at most that many possible centers $i$ at that stage. Hence (62) follows by summing
\[
      32 C_0 e^{1/32}\sum_{n\ge1}(2n+5)^8
                                  e^{2n-Ln/128}.
\]
For instance $L\ge512$ leaves a summable series after factoring out $e^{-L/128}$. Further increasing $L$ makes the result less than $1/2500$. This completes the proof.

**Physical limitation.** The fixed-spacing suppression (59) forces a vanishing ratio at any fixed positive physical increment as $a\downarrow0$ within the proved interval. This holds through all normalizations common to the two readings. The small coarse interactions in (62) originate from a law already in this interval. In particular (62) does not transport a weak-coupling continuum construction into the interval.

## 19. Slow posterior response with all wall reports

**PROVED on paper.** The following addresses the quantity in row 2746 §30 for the present SO(3) action. It includes arbitrarily low posterior frequencies and an arbitrary number of reports. It uses neither a lower bound on the posterior gap nor an upper bound on the operator norm of the posterior force covariance.

Take the finite, possibly inhomogeneous Wilson law $\mu$ of §12 with $0\le t_p\le1/6$, log weight $V=\sum_p t_p\operatorname{Tr}U_p$. Let $X$ comprise any set of wall links. Report each of them through an independent rotation heat kernel at time $s>0$, with generator the sum of the three squared unit-angle derivatives. Call the report $Y_s$ and its posterior $\nu=\nu_{s,Y_s}$. For each true wall link and axis $i$ write $\partial_i$ for the derivative under left multiplication and $\sigma_i=\partial_i V$. Use $d$ for the collection of such derivatives on all links. For a smooth positive field density $p$ let $L_p=d_p^*d$ denote its nonnegative weighted scalar Laplacian, with no volume factor. This $L_p$ is a differential operator, distinct from the four-link projection sum in §12.

Let the neutral reading $G$ be supported at link-graph distance at least $R\ge2$ from the wall. For $m>0$ set
\[
                         h=m(m+L_\nu)^{-1}G .
\]
Then for every measurable noise interval $I\subset(0,\infty)$ of finite length,
\[
 \left(\int_I\mathbb E\sum_i
        |\nu[\sigma_i(h-\nu G)]|^2\,ds\right)^{1/2}
     \le C(1+\sqrt{|I|})e^{-cR}\sqrt{\operatorname{Var}_\mu G}.  \tag{63}
\]
Here $C,c>0$ are absolute. The filter in (63) is **one at zero**. The constants are uniform in $m$, so it may tend to zero with the distance. The estimate applies also to any square-integrable reading on the indicated support. The right side pays no wall area. For example $c=e^{-4}/12500$ suffices after increasing $C$. This is a bound on the field before imposing any refinement assumptions.

### 19.1 Locality of gradients of the clean resolvents

**PROVED.** Center $G$ for $\mu$ and put $N=\|G\|_{L^2(\mu)}$. Let $H$ denote either all the links or all the non-wall links. Set $L_H=d_H^*d_H$ in $\mu$, differentiating only in $H$. Its semigroup fixes other links. In the second case this is the direct integral of the clean conditional evolutions with $X$ fixed. On the complement of its kernel $L_H$ has gap at least
\[
                  \delta=e^{-4}/25.
\]
Indeed the single rotation Haar gap is 2 by §2 for the sum of squared derivatives (matrix entries suffice before taking invariants). Comparing to a conditional one-link tilt of oscillation at most four gives gap at least $2e^{-4}$ as in §17. Use §18.1 to sum the conditional variances. Equivalently the energy dominates $2e^{-4}/50$ times the variance with the frozen coordinates fixed, averaged over those coordinates. This last variance is precisely the squared norm off the kernel.

Put $h_H=m(m+L_H)^{-1}G$. If $U$ is any subset of $H$ at graph distance at least $r$ from the support of $G$, then
\[
              \|d_U h_H\|_2\le
        C\,\frac{m}{\sqrt{m+\delta/5}}\, e^{-c r}N ,
                       \qquad c=\delta/500.                     \tag{64}
\]
The norm squares and sums over components before field averaging.

Here is a proof which uses only the **scalar** gap. Start with smooth $G$. For $f_t=e^{-t L_H}G$ and $u(t)=d_H f_t$ the spectral theorem gives
\[
                   \|u(t)\|\le t^{-1/2} e^{-\delta t/2}N.
\]
In the invariant orthonormal frames the differentiated equation has the form
\[
          \dot u=-L_H u+B u,\qquad
   (B u)_i=\sum_{j\in H}
        [(\partial_i\partial_j V)u_j+
             (\partial_j V)[\partial_i,\partial_j]f_t],
\]
with the sums including axes. Indeed the sum of squares commutes with each same-link invariant derivative by the Casimir identity. The bracket is zero on different links, and on one link is zero or a signed third derivative direction of order one. Mixed entries between distinct links are bounded by $1/3$ and vanish beyond neighbors. In a trace two inserted generators cost at most two, by their Frobenius norms $\sqrt2$ and orthogonal matrices between them. Same-link second derivatives and scores each cost at most two. Thus each same-link block entry of $B$ costs at most four. In particular for $w_i=\exp(\operatorname{dist}(i,\operatorname{supp}G))$ the multiplication operator $wBw^{-1}$ has norm at most $70$ by row and column sums $12+18e<70$.

On the support itself the weighted gradient is bounded by the scalar estimate. Outside, its initial value is zero. Apply variation of constants with the componentwise scalar semigroup, which commutes with the fixed weights and coordinate restrictions. Thus
\[
 z(t)=\|w u(t)\|\le t^{-1/2}N+70\int_0^t z(v)\,dv
         \le t^{-1/2}(1+140t e^{70t})N .
\]
The second inequality follows by integrating the first one with integrating factor $e^{-70t}$. Therefore the gradient in $U$ is bounded both by the scalar estimate and by $C t^{-1/2}e^{100t-r} N$. Raise the latter bound to power $\delta/500$ and the former to the complementary power, and multiply. The result is at most $C t^{-1/2}e^{-\delta t/5-c r}N$. Integrating with $m e^{-mt}\,dt$ proves (64). In particular there is no derivative of the initial reading on the right side.

For analytic details, at fixed volume and fixed smooth potentials the weighted Laplacians here are the self-adjoint operators of the closed gradient forms. On each free compact product conjugation by the square root density gives the ordinary sum of negative squares plus the smooth bounded multiplication $\frac14|d_H V|^2+\frac12\sum_{i\in H}\partial_i^2 V$. The positive-time equations used above can also be justified directly by the integral series for this bounded perturbation: the free semigroup is contractive in each norm summing $L^2$ norms of invariant derivatives up to a fixed order by commutation, and smooth multiplication is bounded in each such norm by the product rule. The series on compact time intervals converges there by its factorial denominators, with arbitrary orders for smooth data. Frozen parameters can be held fixed in these equations. Smooth approximation on the original support passes (64) to $L^2$ data by closedness. The analogous one-link free heat semigroup for the reports preserves constants and Haar and has the smooth positive kernel at $s>0$ by the heat equation on the connected compact rotation group (equivalently the character series for smoothing and the strong maximum principle for positivity).

### 19.2 The cost of freeing the wall

**PROVED.** Write $h_a$ for the clean resolvent on all links and $h_f$ for that on the non-wall links alone. The latter is still a function of the true wall. An additional estimate is
\[
       \|d_X h_f\|_2\le
        C\,\frac{1}{\sqrt{m+\delta/5}} e^{-cR}N .               \tag{65}
\]
Differentiate $(m+L_H)h_f=mG$ in a wall coordinate $i$, taking $H$ the non-wall links. The input derivative vanishes. The result is
\[
        (m+L_H)\partial_i h_f
             =\sum_{j\in H}(\partial_i\partial_j V)\partial_j h_f .
\]
There are only mixed blocks, of row and column sums at most 18. All the $j$ on the right are within one step of the wall. Use (64) with $r=R-1$ and the resolvent norm $1/m$. For rigor one can first differentiate the conditional variational equation on the non-wall product. In a neighborhood of a fixed wall value the densities and their inverses are uniformly bounded, the form $m\|v\|^2+\|d_H v\|^2$ is coercive there and its coefficients depend smoothly on the parameters. Subtracting equations and taking difference quotients gives differentiation in the free first-order norm. Testing the original equation against the derivative of the density times a test function gives the displayed mixed term. Approximation now gives (65).

For any field probability $p$ of the type in use let
\[
 \mathcal D_m(p)=\min_v p\,[|G-v|^2+m^{-1}|dv|^2] .
\]
At a fixed clean wall use only the non-wall derivatives. The minima equal $\langle G,G-h\rangle_p$ with their respective resolvents, by the normal equation. Let $D_f$ be the average of the fixed-wall minima and define the difference
\[
 \begin{split}
 \Delta_m&=\mathcal D_m(\mu)-D_f=\langle G,h_f-h_a\rangle_\mu\\
          &= m^{-1}\langle d_X h_a,d_X h_f\rangle_\mu
             \ \le\ \frac{C}{m+\delta/5} e^{-2cR}N^2 .         \tag{66}
 \end{split}
\]
For real inputs test the full equation against $h_f$ and the frozen equation against $h_a$, and subtract. For complex inputs take real parts, or apply the calculation separately. The difference is nonnegative by dropping wall gradients and minimizing conditionally. The upper bound is (64) on the full wall and (65). In particular the apparent small-$m$ denominator has disappeared. The use of the clean **conditional** gap here is what changes the bound for slow frequencies.

### 19.3 Passage to the observed wall

**PROVED.** We give the argument including the heat identity of row 2746 §26.1, with generator normalized as in §19. For each $s$ put $D(s)=\mathbb E\mathcal D_m(\nu)$. A trial independent of the report gives $D(s)\le\mathcal D_m(\mu)$. Conditioning further on $X$ leaves the non-wall law unchanged. Drop just the wall derivatives in the minimizing cost, obtaining
\[
             \mathbb E\,\nu |d_X h|^2
                         \le m(D(s)-D_f)\le m\Delta_m .        \tag{67}
\]
This improvement over a bound using the total energy of the minimizer is important for long noise intervals.

Let $a_i=\partial_{y_i}\log k_s(X_e,y_e)$ for the corresponding report axis and kernel. For real $G$ write $B_i=\nu[(G-h)a_i]$. Then
\[
      2\int_0^\infty \mathbb E\sum_i |B_i|^2\,ds\le\Delta_m.    \tag{68}
\]
Indeed use the joint density $p_s(U,y)$ against Haar, and minimize at each report with this unnormalized density. The density solves the report heat equation. The derivative of the minimum acts only on the density by stationarity. After one integration by parts in $y$, the resulting integrand for each $i$ is twice the integral of
\[
       (\partial_{y_i}p_s)\left((G-h)\partial_{y_i}h
                   -m^{-1}dh\cdot d\partial_{y_i}h\right).
\]
Differentiate the normal equation at a fixed test $v$, then set $v=\partial_{y_i}h$. This turns the integral into twice the joint mean of $|\partial_{y_i}h|^2+m^{-1}|d\partial_{y_i}h|^2$. The constant test also gives $\nu[\partial_{y_i}h]=B_i$. The differentiations on compact positive time intervals follow from the same coercive form argument as in (65). Jensen, $D_f\le D(s)\le\mathcal D_m(\mu)$, and exhaustion by compact intervals prove (68).

The unfiltered likelihood vector $A_i=\nu[(G-\nu G)a_i]$ satisfies
\[
       2\int_0^\infty\mathbb E\sum_i |A_i|^2\,ds
               \le\operatorname{Var}_\mu(\mathbb E[G\mid X])
               \le4e^{(2-2R)/16} N^2 .                        \tag{69}
\]
For the first inequality use the same heat calculation with trials constant in the field. Their minimum is the averaged posterior variance, between the clean conditional and unconditional variances. For the second use (60) on $G$ and its centered conditional expectation on the wall, since graph distance itself was used in that proof.

Finally the kernel is invariant under simultaneous left multiplication of the true link and report, so its true derivative is minus its report derivative. Integrating a true wall derivative of $(h-\nu G)p_s$ gives
\[
             \nu[\sigma_i(h-\nu G)]= A_i-B_i-\nu[\partial_i h].
\]
Here $\nu h=\nu G$ by the constant test. Equations (66)–(69) and the triangle inequality give (63), since $m/(m+\delta/5)\le1$. Conditional kernels are smooth at every positive noise time and the projections and resolvents act continuously on $L^2$ on compact noise intervals at fixed volume. The result extends by approximation and exhaustion to the stated inputs. No lower bound has been imposed on the noise time or on a density ratio uniform in the wall area.

**Scope.** With $m$ of order $R^{-2}\log\log R$ the right side of (63) still decays exponentially for any polynomial noise interval and bounded variance, even after summing all axes. Neither (43) nor (64) has been proved on the diverging bare-coupling trajectory of row 2746. The gapless controls of §9 have no analogue of the uniform conditional estimate used in (65).

## 20. What goes wrong with the same blocking on the weak side

**PROVED, all bare couplings.** For the actual isotropic SO(3) weight, even without (42), long straight products lose information in a fixed coarse box. This is quantitative also for a neutral zero-momentum reading of these products. The effect is strong enough to erase *all* overlap of bounded-variance normalized readings on this grid with the field away from the paths in a refinement limit described below.

Allow $0\le t_p\le t$ with arbitrary finite $t>0$. Retain $M$ straight coarse links on the grid of §18.2 with length $L\ge 7$. Let $\mathcal C$ be the collection of their ordered products. In each path designate its interior $L-2$ fine links. Let $\mathcal O$ consist of all fine variables other than these designated links. Define
\[
 \epsilon_L(t)=\sum_{j\ge1}(2j+1)^2
       \left(1+\frac{j(j+1)}{36t}\right)^{-(L-2)/2},
 \qquad
 \alpha=(1+\epsilon_L(t))^M-1.                                \tag{70}
\]
For every choice of $\mathcal O$ the density of $\mathcal C$ relative to product Haar differs from one in supremum norm by at most $\alpha$. For $\alpha<1$ the maximal correlation between the two sets of variables is at most $\alpha/\sqrt{1-\alpha}$. The same bound holds on using only the retained links of a single spatial time slice, with $M$ counting that slice only.

**Proof.** No two designated links share a square. Along the same path they are collinear. Parallel paths that are not collinear are at least $L$ apart transversely. Distinct perpendicular paths could share a square only through a common vertex, and their only possible intersections are coarse vertices. Thus conditional on $\mathcal O$ these variables are independent even when the exterior coupling is large.

The following estimate avoids a density lower bound that would be exponentially small in $t$. Let $p$ be the conditional law at one such link and $S$ its log density. In the three rotation directions
\[
      \mathbb E_p |dS|^2=-\mathbb E_p\sum_i\partial_i^2 S\le36t
\]
by integration by parts, the spin-one Casimir and the six trace bounds. For unit real $v,w$ let $f(X)=w^t D_j(X)v$ and $c=j(j+1)$. Then
\[
   |df|^2\le c(1-f^2),\qquad
   c\,\mathbb E_p f=\mathbb E_p[dS\cdot df].
\]
Indeed the three derivative vectors of $D_j(X)v$ are orthogonal to that vector and their squared lengths sum to $c$. Project $w$ off the vector first. The second formula is integration by parts. Consequently
\[
               \|\mathbb E_p D_j\|_{\rm op}\le
                      \left(1+\frac{j(j+1)}{36t}\right)^{-1/2}.
\]
This uses $c^2|\mathbb E_p f|^2\le36t\,c(1-|\mathbb E_p f|^2)$. Multiplication of independent matrices along a path takes the product of the bounds. Fourier inversion costs at most $d_j^2$ times that operator norm in spin $j$. Explicitly the density series has terms $d_j\operatorname{Tr}((\mathbb E D_j)^t D_j(X))$, absolutely uniformly summable by (70), with the required moments by orthogonality. Matrix-entry density from §2 identifies the law. The different paths are conditionally independent, so multiplication of the densities gives the claimed $\alpha$ bound.

For the correlation center a function $F(\mathcal C)$ under product Haar. Its conditional expectation given $\mathcal O$ has absolute value at most $\alpha\|F\|_{\rm Haar}$ by Cauchy–Schwarz. Its true variance is at least $(1-\alpha)\|F\|_{\rm Haar}^2$ by taking the infimum over constants. This proves the asserted bound for arbitrary functions, not just traces.

A simpler upper bound, with an absolute $C$, is
\[
       \epsilon_L(t)\le C(1+t)^{3/2}
                    \exp[-(L-6)/(2(18t+1))].                   \tag{71}
\]
Reserve power two in (70) for summability and use $j(j+1)\ge2$ on the rest with $\log(1+x)\ge x/(1+x)$. For the reserved sum split at $J=\lceil 6\sqrt{1+t}\rceil$. Up to $J$ sum $(2j+1)^2\le9j^2$, and beyond it use $9(36t)^2/j^2$ and the integral bound $1/J$ for the tail. Thus even for $t=O(\log L)$ and polynomially many coarse links, $\alpha$ tends to zero faster than any power. In particular on tori with a fixed number of coarse cells and a fixed coarse physical spacing, the full law of the straight path products converges uniformly in density to product Haar on this trajectory.

**PROVED, slow neutral application and limitation.** Take the centered spatial sum of normalized traces of coarse squares in one orientation at one time. Its variance normalized as in §16 before dividing by its standard deviation is between $(1-\alpha)/9$ and $(1+\alpha)/9$ by comparison with product Haar. Indeed distinct squares have a private link and Haar variance is $1/9$ per square. At any different fine slice its normalized correlation with any nonconstant slice reading is bounded in absolute value by $\alpha/\sqrt{1-\alpha}$. In the time vacuum at fixed finite spatial box this follows by taking the periodic time limit, with $M$ the number of links used at the first slice. In particular the fraction of the one-slice sum's variance at dimensionless transfer energies $-\log(\lambda/\rho)\le E$ is at most
\[
                      e^E\alpha/\sqrt{1-\alpha}                 \tag{72}
\]
by positivity of the one-step spectral measure. This is an upper bound on the low-energy *weight of that reading*. It does not place a lower bound on the energies it sees. A very small overlap could dominate every late ratio. The estimate is not uniform in arbitrary area at fixed $L$.

The analogous information loss occurs for compact abelian Wilson rotations: for $f=e^{ij\theta}$, $j\ne0$, integration by parts in the first derivative gives $|j|\,|\mathbb E f|\le(\mathbb E|S'|^2)^{1/2}(1-|\mathbb E f|^2)^{1/2}$ after centering $f$. With density factors $e^{t_p\cos\theta_p}$ one has $\mathbb E|S'|^2\le6t$. The same product argument works. Thus (70) is a control for the blocking method, not the distinguishing estimate for light. The latter is (59). The thin-path calculation relies on the exact single-link conditional laws and their independent product on the designated subset, which do not hold for the auxiliary hidden interactions in item 82.

### 20.1 Averaging and projecting after every step

**PROVED, extending the calculation.** Suppose a long path advances in a coordinate direction in $L$ successive, distinct layers. In layer $s$ choose $1\le K_s\le K$ distinct parallel links $X_{s,u}$ advancing by one, and use transverse connectors to form $Z_{s,u}=A_{s,u}X_{s,u}B_{s,u}$. Connectors may overlap arbitrarily but use none of the chosen longitudinal links. Fix all other variables, including the connectors. Let $Y_s$ be **any** measurable SO(3)-valued function of the $Z_{s,u}$, with fixed exterior parameters, satisfying
\[
               Y_s((R Z_{s,u})_u)=R Y_s((Z_{s,u})_u).
\]
For example one may project a weighted matrix sum to a nearest rotation. To avoid even tie issues, first express the sum in the frame of the first transported link, choose a nearest rotation there, and multiply back by that link. A measurable choice can be made by covering the compact group by finitely many closed sets of diameter $2^{-n}$ at stage $n$, intersecting with the previous chosen compact set and taking the first child containing a minimizer. The minimum on each fixed nonempty compact set is continuous in the matrix. The nested choices therefore have a measurable unique limit. No derivative of the projection will be needed.

Then the product $Y_1\cdots Y_L$ has conditional density within
\[
           \sum_{j\ge1}d_j^2
              \left(1+\frac{j(j+1)}{144Kt}\right)^{-L/2}        \tag{73}
\]
of one in supremum norm for $L\ge5$. A left or right exterior rotation makes no difference. Conditional on the exterior, different layers are independent because parallel longitudinal links in a common plaquette advance through the same layer. Within a layer they can interact. Rotate all its $X_{s,u}$ by left multiplication with $A_{s,u}^{-1} R A_{s,u}$. This preserves product Haar and rotates the output on the left by $R$. In one unit-axis direction the second derivative of the conditional log density has absolute value at most $8t$ per affected square. There are at most two moving matrices in the trace, hence at most four terms with two generator insertions, each bounded by two. There are at most $6K$ affected squares. Integrating by parts in the three simultaneous rotation directions gives mean squared score at most $144Kt$. The three derivatives of the output matrix coefficient along this action have precisely the spin-$j$ formula used in (70). Even for a merely measurable choice this is true by equivariance along the orbits. One may differentiate the Haar change of variables twice, using bounded derivatives along each orbit. Thus the same Fisher information calculation gives the single-layer multiplier bound and independence gives (73). It includes the normalization of the projection.

For $L\to\infty$ with $Kt=o(L/\log L)$ the bound is smaller than every inverse power of $L$ by the sum estimate of (71) with $t$ replaced by $4Kt$. This excludes retention of a signal through such a single tube against exterior observations in that range. For example for $t=O(\log L)$ it applies if $K=o(L/\log^2 L)$. It does not give joint independence of many intersecting tubes or cover a general smoothing flow.



### Continuing the attack

**FAILED.** A small coarse density on a fixed coarse torus is too weak to import a physical mode. Equations (70)–(72) exhibit the failure on the Wilson field itself. Conversely the interaction estimate (62) has a useful uniform-in-volume quantifier, but was proved only on the strong side. The single-plaquette estimate (40) also has an intrinsic limitation. For zero exterior tilts and two free sides the maximal correlation is at least $r_1(t_p)$ by testing matrix entries. This tends to one as $t_p\to\infty$, since the trace has a strict maximum at the identity and the tilted probability of its complement outside any neighborhood decays exponentially. Such zero tilts are possible in the variable-coefficient family. Consequently (40) followed by (38) with a uniform worst-case pair price cannot cover that family at arbitrarily large coefficients. No analogous obstruction for a larger block in the homogeneous theory is claimed.

**ARGUED, next calculation.** The genuinely new estimate needed for the physical problem is loss between separated supports at fixed physical distance with growing bare coupling, while keeping a nonvanishing finite-energy signal. The next case after (73) is a tube with a growing transverse section. At $t$ comparable to $\log L$ try a two-dimensional transverse square of side comparable to $\sqrt L$, using connectors along its tree to the central path and a projection at each layer. Here $K$ is comparable to $L$ and (73) is insufficient. The law of the chosen longitudinal rotations in each layer is a two-dimensional nearest-neighbor model with rotations on the bonds supplied by the connectors and the exterior. The first calculation is the covariance of the collective rotation after projection, including the relative frames of adjacent layers. Even retention of a signal for this construction is open. Another option is smoothing on the full four-dimensional block, for which layer independence is absent. The signed Hamiltonian extension following §11 remains separate. I would keep this job open.

## 21. Width and coherence

**ARGUED, choice of calculation.** In a transverse section of order $L$ sites the collective change of variables in (73) costs too much. Before using such a section to test propagation I want the size of its transported sum under the actual law. A large number of summands need not produce a large coherent sum. Test tree connectors, including the common frame at the exit of one layer and the entrance of the next. The premises for this calculation are just product Haar measure, the Wilson plaquette density and the stated geometry. No model of independence of the plaquette fluxes is assumed.

## Sources and verification status

**CITED, primary passages read directly.** No priority or literature-exhaustion claim is intended. The estimates here have written proofs and do not assume convergence of a truncated expansion.

* Arthur Jaffe and Edward Witten, [Quantum Yang–Mills Theory](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf), §§3–4, especially p. 6 on field identification, the definition of the gap and the problem statement. Used for the target.
* C. H. Llewellyn Smith and N. J. Watson, [The Shifted Coupled Cluster Method: A New Approach to Hamiltonian Lattice Gauge Theories](https://arxiv.org/pdf/hep-lat/9212025), equations (1)–(4), (6)–(11) and the recombination identity immediately following (11). The exponential vacuum and the conjugated excitation equation have this precedent. Their approximation scheme supplies no numerical or convergence input here.
* Nilanjana Datta and Tom Kennedy, [Expansions for one quasiparticle states in spin 1/2 systems](https://arxiv.org/pdf/cond-mat/0104199), pp. 7–8, (21)–(23) and Theorem 1, plus the discussion of the volume limit at pp. 10–11. Related Kirkwood–Thomas method for a different system, including the sum anchored at a site. Consulted for context and attribution. The network bound and multiplier estimates above are derived here.

**CITED, supplied sources read in the indicated parts.** The local credits follow the supplied index. The SHA-256 prefixes identify the files used in this job, in lieu of a git revision. The brief and [index](drafts/push/README.md) have prefixes `f3712541255db967` and `71fe2e663cdb9b02` respectively. In particular I used the index's items 82–87 for orientation.

* Row 2732, Claude Opus 5.6, [An input that fails for a photon and in a fixed box, and what it gives](drafts/push/2732.md#L268), §§4.9–4.10, cell-sign, angle and grid constructions. Prefix 64fc666dd1f44964. The comparisons in §9 use their definitions only.
* Row 2744, Astra, [Start B of plan 2740](drafts/push/2744.md#L35), §14 and the scalar definition in §14.1. Prefix 5014abe455586f04. The zero-mode calculation here is independent of its numerical sign comparison.
* Row 2753, Astra, [What survives integration over the links?](drafts/push/2753.md), §§1–3 and 12, especially the common transfer, color contractions and tensor-factor warning. Prefix e79bb7e95e160959. The normalized convolution calculation here is for the rotation group with its defining trace.
* Row 2746, Astra, [The sign and the saving](drafts/push/2746.md#L468), §§25–26 and §§29–30, in particular (106)–(113) and the displayed target in §30. Prefix 3a2011c476d8ede0. Read directly. Section 19 uses its report and filter construction, the variational heat identity and the comparison of the two minima. The proof here changes the group, normalization and bare-coupling range and supplies the clean conditional gap. Row 2735, Astra, [One sign](drafts/push/2735.md#L631), §63 on the limits of two-point shell estimates. Prefix b64a912355556a27. Used for the choice of question.
* The local lead's [strong endpoint yardstick](record/FINISH.md#L73), opening comparison of the isotropic SU(2) endpoint, for context. No comparison of coupling reach between that action and (9) is inferred.

* OpenAI Yang–Mills release, [Wilson Yang–Mills comparators](_releases/OpenAI-YM-20261104/README.md), “What the comparators verify”, read directly for scope only. No release statement is a premise here.

**Verification.** The external paper readings above are from session one. No outside paper known only through the record is used as a premise. I have not checked the continuum constructions or run Lean. The arithmetic sources [Prices](work/Prices.lean), [Staples](work/Staples.lean), [Pair](work/Pair.lean) and [Sweep](work/Sweep.lean) cover finite integer comparisons only. The analytic proofs are written. Exact computations and logs are linked at their use in §§13–14. Other scripts and logs under [work](work/) are exploratory guides. No floating point enters the proof. No independent referee has checked this note.
