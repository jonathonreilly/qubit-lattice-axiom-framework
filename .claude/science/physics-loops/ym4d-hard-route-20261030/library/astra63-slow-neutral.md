*Row 2754, gpt-6.3-astra max, state during its fourth session, 29 December 2026, 18:25 UTC. Written by the author, NOT CHECKED by another model, Lean drafts not run. The job goes on; the final file will replace this one.*

# Slow neutral response in the Wilson measure

> **Expert prompt in the spirit of Tadeusz Bałaban**, written for this continuation
>
> Start from the exact law of a blocked, gauge-invariant disturbance. Find a term in its conditional variance or energy that survives at long wavelength, and prove a bound with explicit scale and volume dependence. Charged-loop estimates lose the neutral sector, fast-mode estimates lose the infrared, and spectral tests leave the dynamics unpaid. Try to break the bound with Maxwell theory and a gapless nonabelian example before claiming progress.

## Current summary

**ARGUED, continuation from SHA-256 prefix `da051a050d82271e`.** I am testing whether reflection in the spatial planes, together with the noncommuting interior links, can control the variance of a real wave and its prediction. The need is a bound relative to the wave's own size, including the part predictable from the exterior.

**ARGUED.** Keep the Jaffe–Witten goal. The distinction I would add is between a source which varies slowly in space and one which has a substantial response at low physical energy. We can now separate these on the Wilson field, including for a bounded reading with order-one variance. No owner action or paid resource was needed.

**PROVED on paper, main estimate in §§29–32.** Take isotropic SU(2) with exponent $t\operatorname{Re}U_p$ in quaternion notation, spatial period $2N$, $0<t\le A\log N$. Measure the magnetic flux of each two-by-two square by summing the four elementary magnetic vectors transported to its base as in (119). Project on unit axes chosen using the entire two-link coarse grid. The axes may even be selected after a fixed physical amount of spatial Wilson flow on that grid. For a real unit Fourier wave $a_x$ across the box let
\[
     X_N=\sqrt N\sum_x a_x n_x\cdot B_x^\square,\qquad Z_N=e^{iX_N}.
\]
For the centered phase in the time vacuum, including its real cosine component, the fraction of variance at physical energies through $E$ is at most
\[
                  C\exp[\,2aE-cN/(1+t)^2\,] ,
\]
where $a$ is the fine spacing. The complex variance tends to one, the cosine variance to $1/2$. This applies simultaneously to functions of up to $c_0 N^{3/2}$ orthogonal Fourier waves, by (133). It holds also with a slower exponent for modes low in the original coarse covariant Laplacian, (124)–(132). The same lowest-mode example at fixed amplitude has a constant fractional loss at bounded bare coupling, (121).

**Mechanism and comparison.** The inward links in each square still fluctuate when every other link on and off the slice is known. The product of the four holonomies is then fixed. Their magnetic sum has a mixed derivative that cannot disappear. Equations (122) and (131) control its whole conditional characteristic function. Even on the real line, an exterior prediction can hit an interval of width $2h$ with probability at most $C h(1+t)/\sqrt N$ for the full-box Fourier wave. For a linear photon the inward curls cancel exactly. For one period of the cosine at $a=1/N$, the photon has nonzero limiting variance on this same scale and a strictly positive normalized correlation at one physical time unit (§§29.4, 30.3, 32). The Wilson upper bound tends to zero.

**PROVED on paper, separate two-sided time estimate in §§24, 26–28.** For SU(2) or SO(3) take the zero-momentum magnetic square $F_R=(B,e^{-R^2 K_U}B)$ with spatial adjoint covariant heat in the actual connection. For every shortest period at least $R$, spatial volume at most $R^p$, $t_*\le t\le A\log R$ with $t_*>0$, its centered correlation divided by its variance satisfies
\[
   e^{-C S_R}\le G_R(j)\le e^{-c S_R},\qquad
   S_R=R^{6/5}(\log R)^{2/5},\quad 1\le j\le c_6\log R.
\]
The upper bound holds at every later step too. Independent opportunities for noncommuting rotations make small spatial covariant eigenvalues rare. A patch of nearly commuting flux enforces a nonzero projection of the actual curvature. A shorter test detects that patch and can be moved through logarithmically many Wilson layers. Unlike the phases above, this reading has a second moment dominated by rare configurations.

**PROVED on paper, other progress.** Equation (84) bounds the very low spatial covariant part of the gradient of any slow scalar diffusion mode with no volume factor. Equations (103)–(104) bound parts of the slow posterior response of row 2746. The scalar diffusion and the physical transfer have different clocks. Equations (79)–(82) settle the wide transverse tree average left in §20. It loses low-energy overlap even at full transverse width.

**Earlier written results.** For isotropic SO(3) with $0<t\le1/6$, §§12–19 give a volume-uniform physical ratio bound $e^{-1/16}$ per step ($e^{-1/10}$ on even spatial periods), a surviving plaquette signal and a full slow wall estimate (63). Sections 1–11 give a separate Hamiltonian and fine-time result through $4/g^2=13/10$. These bare intervals do not cover renormalized crossover.

**FAILED / checkpoint.** The new estimates show loss of overlap for specific readings. They do not exclude slow neutral states. The magnetic inputs in (119) are bare even when the axes are smoothed. Control of the unwrapped flux relative to its own variance, and of a signal surviving refinement, remains open. See the end of §32. Session four started from SHA-256 prefix 10b187d205586b3c. No independent review or Lean run. No release theorem enters.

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

### 21.1 What adds before projection

Use either of the following four-dimensional Wilson laws on tori of periods at least four. All bounds below allow $0\le t_p\le t$, $T_0=1+t$. The norms in the middle column are Euclidean, Frobenius for matrices.

| group | ambient real space $V$ of a link | log weight per plaquette |
|---|---|---|
| SU(2) | unit quaternion in $\mathbb R^4$ | $t_p\operatorname{Re} U_p$ |
| SO(3) | rotation matrix in $\mathbb R^{3\times3}$ | $t_p\operatorname{Tr} U_p$ |

Use the imaginary quaternion units, respectively the generators of unit angular speed, for the three infinitesimal left multiplications $L_a$. They are skew on $V$. Write $\ell=2$ for a spatial section, $\ell=3$ if the transverse directions include time. In one step in direction 1 transport the $K$ longitudinal links at distinct transverse sites back to a common pair of endpoints. Use a fixed transverse tree rooted at the entrance, and another rooted at the exit. Each tree contains all the corresponding endpoints. The paths on a tree are the simple ones. Write
\[
       Z_u=A_u X_u B_u,\qquad S=\sum_{u=1}^K Z_u .
\]
Here $A_u$ goes out on the entrance tree, $B_u$ returns on the exit tree. Only the entrance paths have to use a common tree for the estimate below. The tree and sites are chosen before seeing the field.

**PROVED.** Even conditional on *all links outside the entrance tree*, with the exit tree in a different plane,
\[
                 \mathbb E |S|^2 \ \le\ C K T_0^\ell .          \tag{74}
\]
Here and in §§21–22 unspecified positive constants are independent of side lengths, $K$, coupling and boundary values. They can depend on the two fixed group conventions. The tree must lie in an $\ell$-dimensional coordinate plane transverse to the advance. This includes the full transverse section.

Indeed the inner product of $Z_u,Z_v$ for $u\ne v$ cancels the shared initial path exactly. What is left is a real part or trace with the entrance path from $u$ to $v$ used once. From its $r$ links select at least $r/19$ in no common plaquette, greedily as in §18.1. Conditional on all the other links their laws are independent. For each, writing $D_a$ for the corresponding derivative, the log density $l$ satisfies
\[
  |D_a D_b l|\le Ct,\qquad \mathbb E\sum_a |D_a l|^2
                 =-\mathbb E\sum_a D_a^2 l\le Ct                  \tag{75}
\]
by the six linear tilts and Haar integration by parts. In the defining representation on the real space (quaternion left multiplication for SU(2)), the expectation of a link has operator norm at most $\exp(-c/T_0)$. For completeness take $f$ the real matrix coefficient between unit vectors. The sum of negative squares acts by $q=3$ for the quaternions, $q=2$ for rotations on $\mathbb R^3$. The three derivatives are inner products with vectors tangent to the unit sphere whose squared lengths sum to $q$, so $\sum |D_a f|^2\le q(1-f^2)$. Apply (75) to $q\mathbb E f=\mathbb E\sum (D_a l)D_a f$ and square. This also handles inverse links by taking adjoints. Multiplying the expectations bounds the cross term by $C\exp(-cr/T_0)$. Tree distance dominates ambient graph distance. For fixed $u$ at most $C(1+n)^{\ell-1}$ sites are at ambient distance $n$, by shortest representatives and counting compositions. Summing the resulting geometric series with this polynomial factor proves (74), including the diagonal.

Thus the root mean square of the unprojected average is at most $C T_0^{\ell/2}/\sqrt K$. Small magnitude alone says nothing about its direction. In particular replacing the average by a rotation of fixed norm requires a separate estimate.

### 21.2 A rotation of the sum at small cost

**PROVED.** Hold all variables fixed except $n$ longitudinal links in the layer, no two in a common square, $n\ge 128 T_0^3$. Absorb their two fixed frames by Haar changes of variables. Write $S=B+\sum_{i=1}^n Z_i$ for the full sum, including the fixed part $B$. Expectations in this subsection are in the resulting product law. Put $m=\mathbb E S$. Let $Y(S)$ be the nearest group element, with any measurable tie rule. For a unit matrix coefficient $f$ of a nontrivial irreducible unitary representation, taking its real part after any constant phase, write $q$ for the positive Casimir in the chosen angular units. Then
\[
    q\,|\mathbb E f(Y)|^2
     \le C T_0^2 (1+|m|^2/n)\,(1-|\mathbb E f(Y)|^2).          \tag{76}
\]
The useful feature is the division of the squared coherent part by $n$. This estimate still allows highly anisotropic tilts at individual sites.

**Proof, random tangent spaces.** Use $\gamma=(i,a)$ for the $3n$ derivatives on the independent links. Form a rectangular matrix $G$ with columns $g_{ia}=D_{ia}S=L_a Z_i\in V$, and put $M=GG^*$, $\lambda=\lambda_{\min}(M)$. We first show
\[
              \mathbb E\,\lambda^{-p}\le C_p(T_0/n)^p,
                    \qquad p=1,\ldots,6 .                      \tag{77}
\]
For any unit $H\in V$, let $h_a(Z)=\langle H,L_a Z\rangle$. The sum of squares of $D_b h_a$ over $a,b$ is bounded below by a fixed positive constant. Indeed the products of two imaginary units span the quaternions, and for rotations $L_a L_b=e_b e_a^t-\delta_{ab}I$ span all matrices. Right multiplication by $Z$ preserves lengths. In particular this lower bound holds even when all three $h_a$ vanish. With $z=\mathbb E\sum h_a^2$, integrate the derivative squares by parts using (75), bounded first derivatives and $\sum_b D_b^2 h_a=-q_{\rm def}h_a$. This gives
\[
           c\le C z+C\sqrt{T_0 z},\qquad z\ge c'/T_0 .
\]
Consequently $\mathbb E M\ge c'n I/T_0$. The probability of $\lambda<c'n/(2T_0)$ is at most $C_r(T_0^2/n)^r$ for any fixed positive integer $r$. Indeed the $2r$-th moment of each centered entry is bounded by $C_r n^r$ by expansion, since every index must occur at least twice. There are at most 81 entries. Take $r=42$, so this probability is at most $C T_0^{-42}$.

We need the far lower tail too. Under Haar,
$\mathbb P(\sum h_a^2\le x)\le C\sqrt{x}$. To see the uniformity, cover the compact product of unit $H$ and group elements by finitely many product charts. In each, a particular $D_b h_a$ has fixed sign and absolute value bounded below. Use a flow coordinate along $D_b$ in a box, shrink to a finite covering with bounded Jacobians, and integrate first along that coordinate. In the tilted law the bound is $C T_0^{3/2}\sqrt x$, since the maximum density is at most $C T_0^{3/2}$. For the latter integrate in a ball of radius $c/\sqrt{T_0}$ around a maximum, using zero first derivative, (75) and the three-dimensional volume element.

If $\lambda<n x$, a unit vector attaining the minimum has at least $n/2$ sites with $\sum h_a^2\le 2x$. Replace the vector by a point of a $\sqrt x$-net, worsening $2x$ to $C x$. The net has size at most $C x^{-\dim V/2}$ by packing disjoint half-radius balls. Independence and the union bound give, for $0<x\le c_0 T_0^{-6}$ with $c_0$ small enough,
\[
 \mathbb P(\lambda/n<x)
 \le C x^{-\dim V/2} 2^n (C T_0^{3/2}\sqrt x)^{n/2}
 \le C x^{n/8-\dim V/2}.
\]
Indeed $T_0^{3/2}\le(c_0/x)^{1/4}$. The exponent exceeds six. Integrate this last tail against $p x^{-p-1}$ up to $c_0 T_0^{-6}$. On the interval up to $c'/(2T_0)$ use $C T_0^{-42}$, and beyond it use one. This proves (77).

**Proof, cost of a derivative.** To move $S$ in direction $L_b S$, use the vector field on all free spins
\[
        v=G^* R L_b S,\qquad R=(M+\varepsilon I)^{-1},
                         \quad\varepsilon>0 .
\]
The actual derivative of $S$ is $M R L_b S$, tending almost surely to $L_b S$. Write $\delta v=-\sum_\gamma(D_\gamma+D_\gamma l)v_\gamma$ for the divergence with reversed sign, $l$ now the joint log density. Direct integration by parts gives
\[
       \mathbb E|\delta v|^2\le
        C\mathbb E\left[\sum_\gamma |D_\gamma v|^2+T_0|v|^2\right].
\]
In detail commute $D_\alpha$ past $D_\gamma^*=-D_\gamma-D_\gamma l$ in $\sum_{\alpha,\gamma}\langle v_\alpha,D_\alpha D_\gamma^* v_\gamma\rangle$. The interchanged term is bounded by the derivative square by Cauchy–Schwarz. The commutator is $-[D_\alpha,D_\gamma]-D_\alpha D_\gamma l$. It vanishes at distinct sites. At each site the bracket is a bounded linear combination of the three derivatives and the multiplication term is bounded by (75). This proves the inequality.

Now $\|G^*R\|\le\lambda^{-1/2}$, $\|R\|\le\lambda^{-1}$. Each $D_\gamma G$ has only three possibly nonzero columns of bounded length and $D_\gamma M$ has bounded norm. Differentiating the three factors, with $D_\gamma R=-R(D_\gamma M)R$, gives
\[
 |v|^2\le C\lambda^{-1}|S|^2,\qquad
 \sum_\gamma |D_\gamma v|^2\le
 Cn\left[(\lambda^{-2}+\lambda^{-3})|S|^2+\lambda^{-1}\right].
\]
Independence gives $(\mathbb E|S|^4)^{1/2}\le C(n+|m|^2)$ by the same centered expansion. Apply Cauchy–Schwarz and (77), using $n\ge T_0$. Uniformly in $\varepsilon$ this yields
\[
                \mathbb E|\delta v|^2\le C T_0^2(1+|m|^2/n).   \tag{78}
\]
For a smooth test $H$ of $S$ integrate once against $v$, then send $\varepsilon$ to zero using $\|M R\|\le1$. Thus $|\mathbb E\,\partial_{L_b S}H(S)|$ is at most the square root of the right side of (78) times $\|H(S)\|_2$.

**Proof, passing through projection.** Equation (77) makes the sum map a submersion almost surely. In countably many submersion charts it is a coordinate projection, so $S$ has a Lebesgue density. In the quaternion case the projection is normalization away from zero. For matrices with distinct positive singular values it is unique and continuous. Indeed in singular coordinates maximize $\sum d_i O_{ii}$ for $d_1>d_2>d_3>0$ and orthogonal $O$ of prescribed determinant. For determinant $+1$ the maximum is at $I$. For $-1$ use $\operatorname{Tr}O\le1$ and $O_{ii}\le1$ to get the unique maximizer $\operatorname{diag}(1,1,-1)$. The excluded matrices are in polynomial zero sets of measure zero by the determinant and discriminant (integrate one coordinate at a time). Continuity at uniqueness follows from compactness. Hence the projection is left and right equivariant almost everywhere.

Take $H(S)=(D_b f)(Y(S))$, first convolved on $V$ with a smooth radial approximate identity. Convolution commutes with the orthogonal action, so its angular derivative is the same convolution of $(D_b^2 f)(Y(S))$, by equivariance and bounded group derivatives. Both converge almost surely and boundedly. Apply (78) in the form just derived. Sum in $b$ and use $\sum D_b^2 f=-q f$, $\sum|D_b f|^2\le q(1-f^2)$, the latter by realifying the unitary representation and projecting off the current unit vector as in (75). This proves (76).

## 22. An estimate independent of transverse width

**PROVED on paper.** Form a product $Y_1\cdots Y_L$ as in §21, projecting the unweighted sum after each step. Allow different positive widths $K_s$ and trees. The entrance at a step can use exactly the exit tree of the preceding step. Assume $L$ consecutive advances through distinct cuts of the torus, with successive roots matched. In particular the final plane may equal the initial plane. Let $h$ be the number of alternate steps taken from the interior, say steps $2,4,\ldots\le L-1$. Uniformly conditional on the links outside the tube (all the paths and connectors), the product has density differing from Haar in supremum norm by at most
\[
     \epsilon(h,T_0)=
       \sum_{j>0} (2j+1)^2
          \left(1+\frac{j(j+1)}{C T_0^{\ell+2}}\right)^{-h/2}
       \le C' T_0^{3(\ell+2)/2} e^{-c(h-4)/T_0^{\ell+2}},
                         \qquad h\ge 5.                         \tag{79}
\]
The spins run in integer steps for SO(3), half-integer steps for SU(2). The right side does not count the sites in any cross-section. An arbitrary deterministic choice of the geometry is allowed. This includes a section of side $\sqrt L$, the case proposed after (73), and even the full transverse torus. There is **no** assertion about frames optimized on the same field.

**Proof.** Use the following two conditionings in order.

1. Freeze everything except for selected longitudinal links at the alternate steps. At a step with $K\ge896 T_0^3$ select $n\ge K/7$ links no two sharing a square, possible by the six parallel neighbors. Use (76) with $m_s$ the conditional mean of the *full* sum. At a smaller step leave all $K$ links free. The layers are independent under this conditioning. Write $r_s(j)$ for the operator norm of the conditional mean of the spin-$j$ matrix of $Y_s$. In either case
\[
           r_s(j)\le \sqrt{\frac{a_s}{a_s+j(j+1)}} ,\qquad
   a_s=
   \begin{cases}
      C T_0^2(1+|m_s|^2/n)&\text{large step},\\
      C K T_0&\text{small step}.
   \end{cases}                                                 \tag{80}
\]
Indeed take the phase and unit vectors maximizing the mean coefficient in (76). For the small step use the simultaneous rotation of (73). In the two conventions every touched square has angular second derivatives bounded by $Ct$, there are at most $6K$ such squares, and integration by parts gives the score bound $C K T_0$. The projected sum is equivariant along the simultaneous rotation orbit almost surely. To see uniqueness also for small $K$, the quaternion sum is nonzero almost surely and for a single rotation the claim is immediate. Two rotations sum to an invertible matrix of positive determinant unless their relative rotation has angle $\pi$. For $K\ge3$ the matrix determinant and squared-singular-value discriminant are each nonzero almost surely. The determinant test works at equal rotations. For the discriminant take $K-2$ identities and two half turns about axes with generic inner product $z\in(0,1)$. The eigenvalues of the sum are $K-2\pm 2z$ and $K-4$, with distinct squares for generic $z$. These polynomial tests can be made in stereographic coordinates on the quaternion spheres, clearing denominators. All joint densities are absolutely continuous. The orbit argument now gives (80) without any derivative transverse to an orbit. The Casimir is $j(j+1)$ or $4j(j+1)$ respectively by the weight calculation of §2, with quaternion imaginary units generating twice the spin rotation angle.

2. Unfreeze the entrance tree of each alternate step as well. Conditional on all remaining variables, the groups consisting of a tree and its selected longitudinal links are independent across alternate steps. No square meets two such groups. A coefficient $a_s$ involves only the remaining data and the corresponding tree, since the staples of the selected links are on that step. By conditional Jensen and (74), $\mathbb E |m_s|^2\le C K T_0^\ell$ under this second conditioning. Thus $\mathbb E a_s\le C T_0^{\ell+2}$ in either case since $\ell\ge2$. The function $a\mapsto\sqrt{a/(a+u)}$ is concave for $u>0$ by composition of increasing concave functions. Before unfreezing trees the norm of the entire conditional matrix product was at most $\prod_s r_s(j)$ over the alternate steps, since the other matrices were unitary. The other matrices can depend on the trees. Take the norm bound **before** averaging over those trees, then apply independence and concavity to (80). This gives the power in (79). Further averaging over any remaining interior data preserves the bound.

Finally invert the matrix expansion as in (70). The cost per spin is at most its squared dimension. For SU(2) all symmetric powers on the cover are allowed, and the fundamental matrix entries and their conjugates generate a dense algebra by separation. The unitary matrix orthogonality used here follows by averaging a rank-one operator between two representation spaces, obtaining zero for inequivalent spins and its trace times $I/(2j+1)$ for equal spins. The series converges uniformly. The last estimate in (79) reserves two powers for the sum as in (71) and uses the smallest nonzero spin for the rest. This proves the claim.

### 22.1 Taking a neutral reading

**PROVED.** In a spatial slice take disjoint tube interiors on the middle parts of coarse edges. Allow fixed end pieces, meaning any paths or products on the links outside all interiors which connect the roots to the coarse vertices. Each complete coarse variable consists of its interior product with these factors on the left and right. Require that the sets of links used inside different tubes are disjoint and that no end piece uses any of those links. A sufficient geometry is to reserve a middle half of each coarse edge of length $L_{\rm coarse}$ and fit its tubes within transverse distance $L_{\rm coarse}/10$ of that half. Ordinary straight end pieces can enter at the roots. This works also with a tree spanning a transverse square of side proportional to $L_{\rm coarse}$ with sufficiently small proportionality constant.

Take $M_0$ such edges, with (79) bounded by $\epsilon<1$ for each. Put $\alpha=(1+\epsilon)^{M_0}-1$. Conditional on *any data outside all interiors*, the joint density of the resulting coarse variables relative to product Haar is between $(1-\epsilon)^{M_0}$ and $(1+\epsilon)^{M_0}$. Indeed (79) for one tube holds even given everything outside that tube. The other coarse variables are then known, and endpoint multiplication preserves Haar. Use successive conditioning and the chain rule. This argument needs no independence between tubes.

Let $F$ be any centered square-integrable reading of the coarse variables and $G$ any reading off the interiors. For $\alpha<1$ the comparison of conditional means with Haar in §20 gives
\[
 |\operatorname{Cov}(F,G)|\le
       \frac{\alpha}{\sqrt{1-\alpha}}
                \sqrt{\operatorname{Var}F\operatorname{Var}G}.    \tag{81}
\]
In particular take the sum in §16 on this coarse graph, normalized by the square root of its spatial volume, with the trace divided by the representation dimension, two or three. Coarse periods are at least four. Endpoint covariance of the projections makes this a gauge invariant. With all coefficients one it has zero coarse momentum for a periodically repeated construction. Its variance lies between $(1-\alpha)/d^2$ and $(1+\alpha)/d^2$ for $d=2,3$, by testing with the best constant and using orthogonality of distinct squares under Haar. It is a substantial *equal-time* signal.

For homogeneous $t>0$ take the time vacuum as in §15.2. In SU(2) the same construction uses the quaternion kernel $e^{t\, x\cdot y}$ up to normalization. Positivity follows by expanding in tensor powers of the real vectors $x,y$ with positive coefficients. Strict positivity of the quadratic form follows by density of polynomials. Equivalently the normalized character coefficients are positive since every spin occurs in some tensor power of the fundamental. Compactness, positivity of the pointwise kernel and the temporal gauge average then give the same transfer argument. Apply (81) with $G$ the next-slice translate. For any invariant $F$ as above of positive variance, and physical spacing $a$,
\[
 \frac{\|\mathbf 1_{[0,E]}(H_{\rm ph})F\psi\|^2}{\|F\psi\|^2}
       \ \le\ e^{a E}\frac{\alpha}{\sqrt{1-\alpha}},
       \qquad H_{\rm ph}=-a^{-1}\log(\mathcal T/\rho).           \tag{82}
\]
Here $\mathcal T$ is the physical transfer, $\rho$ its top eigenvalue, $\psi$ its normalized vacuum. This follows by bounding the transfer below by $e^{-aE}$ on the stated spectral subspace. The estimate also bounds the fraction at any fixed energy in lattice units upon replacing $a E$ by that energy.

With $a L_{\rm coarse}$ fixed, $t=O(\log L_{\rm coarse})$, and a polynomial number of these tubes, this fraction tends to zero faster than every inverse power. This answers the question about retention for tree averages in §20. The shared frames do not suffice. The proof of (82) concerns low spectral **weight** and cannot be used as a lower bound on spectral **support**. Like (72) it is a check on a proposed observable. Suppression through bare connector noise would also occur in compact abelian transport. Section 23 takes up the distinction between that loss and a dynamical bound.

## 23. Noncommuting fluxes and the spatial form of the slow response

**PROVED on paper, SU(2) or SO(3), all bare couplings.** A slow scalar excitation of the Wilson diffusion has exponentially little of its gradient in the very low spectrum of the spatial adjoint Laplacian. The bound is relative to the gradient's own norm. It has no volume factor, allows arbitrary linear combinations and holds in a posterior with arbitrary reports on other slices. The adjoint index here is produced by differentiating a **neutral** reading. No charged state is inserted in the transfer matrix.

Use the four-dimensional laws of §21. Extra smooth positive one-link factors are allowed on any specified set of links, for example the likelihoods in row 2746. Denote the resulting probability by $\nu$, the nonnegative scalar diffusion by $L=d_\nu^*d$ in the angular convention (75). Call a slice clean if its spatial links carry no extra factors. On each such slice form the positive spatial operator $K_U$ on triples at sites by
\[
       (v,K_U v)=\sum_{x,i=1,2,3}
         |v(x)-\operatorname{Ad}(U_{x,i})v(x+\hat i)|^2.       \tag{83}
\]
The sum is over all sites $x$ and the three directions $i$. A rotation acts by itself, a quaternion by conjugation on the imaginary space. Use (83) separately on each of the four components of a link field, based at the initial vertex. Use the direct sum over any choice of clean slices. Write $\Pi_\lambda(U)$ for its projection through $\lambda$, extended by zero elsewhere. This is an orthogonal multiplication projection in the full space of one-forms. The three components at a link are the derivatives for left multiplication. Under a gauge change a neutral function's gradient rotates at the initial vertex, exactly as required in (83). In a posterior one transforms the reports also.

Let $b$ now denote an integer block length, unrelated to the coupling variable in (1). For $b\ge b_0$, all spatial periods at least $b$, there are absolute constants $c,C>0$ such that
\[
 \boxed{\displaystyle
   \|\Pi_{c/(T_0+b^2)}(U)\,d f\|_{L^2(\nu)}
         \le C e^{-c b^3}\|d f\|_{L^2(\nu)},\qquad
      f=\mathbf1_{[0,T_0]}(L) f .}                            \tag{84}
\]
This is uniform in the number of clean slices, including just one, and in all strengths and values of the extra one-link factors. For one slice the norm on the right still includes the entire field. There is a stronger variant with a diffusion cutoff of order $b^3 T_0$, given below. No assumption of independence between $d f$ and $U$ is possible here. For comparison with numerical work on covariant Laplacians see the source list. Neither localization of individual eigenfunctions nor a mobility edge is used.

### 23.1 Two rotations at one site

**PROVED.** At a site pick two spatial plaquettes in planes 12 and 13 starting there. Let $R_1,R_2$ be their adjoint rotations. For a sufficiently small absolute $\eta>0$ call the site defective when
\[
       \min_{|z|=1}\sum_{j=1}^2 |(1-R_j)z|^2
                                      <\eta^2/T_0 .             \tag{85}
\]
Choose one private link of each plaquette, for instance the outgoing links in directions 2 and 3. For every $\epsilon>0$ one can take $\eta$ so small that, uniformly in all other links and for every smooth scalar or array $w$ in fixed left frames,
\[
  \int {\bf1}_{\rm defective}|w|^2\,d\nu
     \le\epsilon\left(\int |w|^2\,d\nu+
          T_0^{-1}\int |d_{\rm private} w|^2\,d\nu\right).       \tag{86}
\]
Here the two private links must be clean. They need not be independent.

**Proof.** Choose as fixed rotation the one with **larger** rotation angle, with axis $a$. For a unit axis $a'$ of the other, write $s_j=2\sin(\theta_j/2)$ with $s_1\ge s_2$. A rotation of angle $\theta_j$ moves a unit vector by $s_j$ times the sine of its angle to the axis. For a minimizing vector $z$, choosing the sign of $a$ nearest $z$ gives
\[
              s_2 |a\times a'|
                \le s_2\big(|z\times a'|+|z-a|\big)
                \le (1+\sqrt2)\eta/\sqrt{T_0}.
\]
If the larger angle is zero take any axis. Thus on the event with this ordering the **other** rotation moves the fixed axis by at most $3\eta/\sqrt{T_0}$. Take the union of the two possible orderings, dropping the ordering condition after this implication. This step is specific to noncommuting color.

For fixed $a$, the map sending the other link to the transported axis on the unit two-sphere is a submersion. Indeed the plaquette depends on this link by translations and possibly inversion, and the orbit derivatives span the tangent plane. Uniform charts follow also by rotating $a$ to the north pole. In such charts the exceptional set lies in a strip of width $C\eta/\sqrt{T_0}$ in one real coordinate. For a function $g$ supported in a chart,
\[
 \int_{\rm strip}|g|^2\,dU
      \le C\eta\int\big(|g|^2+T_0^{-1}|d g|^2\big)\,dU .
\]
For example extend by zero in that coordinate and bound the supremum of its square by $2\|g\|_2\|g'\|_2$ on the line, then integrate the other coordinates. A finite smooth partition on the compact group, with bounded derivatives and Jacobians, gives the same estimate globally. Use $g=w\sqrt p$ with $p$ the conditional density of that one link. For $l=\log p$,
\[
  \int |d(w\sqrt p)|^2\,dU
   =\int\left(|dw|^2-\tfrac12(\textstyle\sum D_a^2 l)|w|^2
                         -\tfrac14 |d l|^2 |w|^2\right)p\,dU
   \le \int (|dw|^2+C T_0 |w|^2)p\,dU .
\]
This is one integration by parts and (75). Sum the two possible choices to obtain (86).

We will need a smooth majorant $0\le W_x\le1$ of the defect with (86) and $|dW_x|\le C_\epsilon\sqrt{T_0}$. The square root of the minimum in (85) is Lipschitz with absolute constant by the triangle inequality before minimization. Cut it off linearly between $2\eta/\sqrt{T_0}$ and $3\eta/\sqrt{T_0}$, then average over translations of all its links in a sufficiently small ball of radius $c\eta/\sqrt{T_0}$ with a smooth bump. This preserves the value one on (85), the Lipschitz bound up to an absolute constant and support within the threshold $4\eta/\sqrt{T_0}$. Use (86) with that enlarged threshold.

### 23.2 Bad blocks and a deterministic spectral estimate

**PROVED.** Tile each clean spatial slice by coordinate boxes of side lengths between $b$ and $2b$ (divide each period into $\lfloor N_i/b\rfloor$ nearly equal pieces). In each use the above two-plaquette tests at a grid of sites of stride four, at least two sites from the boundary, so their links are disjoint. There are $n$ tests with $c b^3\le n\le C b^3$ for $b$ sufficiently large. A box is bad if at least half its tests are defective. Each other box has internal Neumann lower bound
\[
                    K_U^{\rm box}\ \ge\ \delta I,\qquad
                 \delta=c_0/(T_0+b^2).                         \tag{87}
\]
In fact the displacement of $v(x)$ by a test holonomy telescopes into four transported edge differences from (83), so the sum of $|v(x)|^2$ over nondefective tests is at most $C T_0$ times the internal energy. For the real function $|v|$ the variance sum about its box mean is at most $C b^2$ times that energy. In one coordinate this follows by telescoping between each pair, squaring with the length cost and averaging. Apply the one-dimensional inequality successively to coordinate averages, using Jensen. The nondefective sites occupy a fixed positive fraction of all vertices. On them twice the sum of $|v|^2$ and twice the variance sum bound their count times the square of the box mean. This proves (87).

Let $\mathcal B$ be the union of bad boxes in a slice, and $P$ its slice operator's projection through $\delta/4$. For every $r\ge0$,
\[
       \|{\bf1}_{\{\operatorname{dist}(x,\mathcal B)>r\}}P\|_{\rm op}
                 \le C e^{-c r\sqrt\delta}.                    \tag{88}
\]
If there are no bad boxes this projection vanishes. Otherwise let $A(r)$ denote the norm on the left. Cut off a vector $v=Pv$ by a scalar $\chi$ vanishing through distance $r+1$ and equal to one beyond $r+1+D$, linear between. Expansion on an edge of (83) gives
\[
 \delta\|\chi v\|^2\le (\chi v,K_U\chi v)
   \le \operatorname{Re}(\chi^2v,K_U v)
                       +C D^{-2} A(r)^2\|v\|^2.
\]
The first inequality drops interbox edges and uses (87). The error on an edge is the squared cutoff difference times the real pairing of the two transported vectors. Both endpoints of any contributing edge are beyond $r$. Since $K_U v=P K_U v$, the first pairing is at most $(\delta/4) A(r)^2\|v\|^2$. Take $D=C_1/\sqrt{\delta}$ large enough and iterate $A(r+1+D)^2\le A(r)^2/2$. This proves (88) for a spectral interval, without counting eigenvectors.

### 23.3 The field can favor bad boxes when differentiated

**PROVED.** Write $\mathscr H=d d_\nu^*+d_\nu^* d$ on one-forms with form $Q$. For each specified box with $n$ disjoint tests, and with $\tau=1/T_0$,
\[
  \|{\bf1}_{\{\rm box\ bad\}}\,e^{-\tau\mathscr H}\|_{2\to2}
                       \le C e^{-c n}.                         \tag{89}
\]
The input can depend on the full field and be concentrated entirely on the rare event. An estimate of the probability of the event alone would be insufficient.

Here are the form details, including the role of an arbitrary posterior. Split a one-form $u$ into its link components $u_e$, using the left multiplication frames. Then
\[
 Q(u)\ \ge\ c_1\sum_{f\ {\rm clean}}\|D_f u\|^2
                              -C_1 T_0\|u\|^2.                 \tag{90}
\]
Here clean means no extra factor on that link and $D_f$ on arrays differentiates their components. Indeed the terms diagonal in the one-form link index are
\[
     \sum_e Q_e(u_e)+\sum_{e\ne f}\|D_f u_e\|^2 ,
\]
with $Q_e$ the one-link form in the conditional measure. Off-diagonal terms are multiplication by mixed second derivatives of minus the log density. This follows by expanding the two squares of the exterior divergence and exterior derivative. For distinct links the cross terms combine to the commutator $[D_f,D_e^*]$ since the frames commute there. Their total absolute cost is at most $Ct\|u\|^2$ by the at most 18 neighbors, irrespective of the extra factors.

Keep $Q_e\ge0$ on observed links. On a clean link, writing $w$ for its three components, $D_a^*=-D_a-D_a l$ and $[D_a,D_b]=\sum_j c_{abj}D_j$, the two squares are
\[
  \left|\sum_a D_a^* w_a\right|^2
   +\tfrac12\sum_{a,b}
       \left|D_a w_b-D_b w_a-\sum_j c_{abj} w_j\right|^2
\]
integrated in the conditional law. Removing the structure-constant terms costs at most $\epsilon_1\|D w\|^2+C_{\epsilon_1}\|w\|^2$ by expansion. After integrating by parts the cross terms again leave $[D_a,D_b^*]$, bounded in the pairing by $\epsilon_1\|D w\|^2+C_{\epsilon_1}T_0\|w\|^2$ using (75) as in (78). This proves (90). It also identifies the second-order part of $\mathscr H$ as the scalar sum of negative squares on components, with remaining terms at most first order within a component link, and order zero between links. The identities can first be applied to smooth forms. On each finite compact product with smooth positive density these elliptic operators have the usual form realizations. For example the form plus a sufficiently large multiple of the norm is equivalent to the first Sobolev norm by the same calculation with nonuniform constants on the remaining links. Smooth cores, the positive-time flow and the commutation $\mathscr H d=d L$ follow by elliptic regularity or on the smooth eigenfunctions of the compact elliptic operators, using $d^2=0$. No uniform regularity constant from this observation is used.

Let $W=\sum_x W_x$ over the tests of the one box. By disjointness, $|d W|^2\le C_\epsilon T_0 n$ and
\[
        \int W |v|^2\,d\nu
        \le\epsilon n\|v\|^2+
          \epsilon T_0^{-1}\sum_{f\ {\rm clean}}\|D_f v\|^2 . \tag{91}
\]
Set $u(r)=e^{-r\mathscr H}u_0$, $\phi=\gamma T_0 r W$, $v=e^\phi u(r)$, $0\le r\le\tau$. Expanding the two exterior squares with scalar weights gives exactly
\[
 \tfrac12\frac{d}{dr}\|v\|^2
       =\gamma T_0\int W |v|^2\,d\nu-Q(v)
                          +\int |d\phi|^2 |v|^2\,d\nu .
\]
Indeed wedge and contraction by $d\phi$ have squared norms adding to $|d\phi|^2 |v|^2$, and the linear terms match the real pairing with $e^{2\phi}u$. First take $\epsilon\le 1/16$ in (91). Then choose $\gamma>0$ so small that $\gamma\epsilon\le c_1$ and $C_\epsilon\gamma^2\le\gamma/16$. By (90)–(91) the derivative of the log norm is at most $C_1 T_0+\gamma n T_0/8$. At the final time $W\ge n/2$ on a bad box. Gronwall gives (89). One can integrate the squared-norm inequality directly at a zero norm.

### 23.4 Removing the count of boxes

**PROVED.** For the link-to-link block of the same semigroup,
\[
         \|(e^{-\tau\mathscr H})_{ef}\|_{2\to2}
                              \le C e^{-\operatorname{dist}(e,f)}. \tag{92}
\]
Use the link graph of §12. Conjugate by the diagonal weights $\exp(\operatorname{dist}(e,f))$ at output index $e$ for fixed $f$. The change of generator is a bounded operator of norm at most $C T_0$ by the off-diagonal calculation above, since adjacent weight ratios are at most $\exp(1)$. Nonnegativity of the original generator and integration of the norm derivative give (92). This step uses locality in the **index of the derivative**, whereas (89) is a bound in the field variables.

First suppose $b^2\ge T_0$. In (88) choose $r=C_2 b^4$ so its right side is at most $C e^{-c b^3}$. For every output link $e$ the event that its initial site lies in the $r$-neighborhood of a bad box on its clean slice is a union of at most $C(1+r)^3$ specified box events. Write $J$ for multiplication by these event indicators in their respective components, zero elsewhere. From (89) by the triangle inequality, and separately from (92),
\[
     \|(J e^{-\tau\mathscr H})_{ef}\|
     \le \min\{C(1+r)^3 e^{-c b^3},\,C e^{-\operatorname{dist}(e,f)}\}.
\]
Use the geometric mean. A graph ball of radius $k$ has at most $C(1+k)^4$ links by the midpoint bound. Both row and column sums are thus bounded by $C e^{-c' b^3}$ after absorbing a polynomial. Cauchy–Schwarz with these block bounds gives the same operator estimate. Away from $J$, (88) and its adjoint apply pointwise, and the flow is a contraction. Thus
\[
        \|\Pi_{\delta/4} e^{-\mathscr H/T_0}\|_{2\to2}
                                \le C e^{-c b^3}.               \tag{93}
\]
If $T_0>b^2$, use the same proof with target side $B=\lceil\sqrt{T_0}\rceil$ in the tiling, using the entire period as a single interval in any shorter direction. The maximum side is at most $2B$, and the fraction of tested vertices is still bounded below. In (87) the variance argument uses only the maximum side. Thus $\delta\ge c/(T_0+b^2)$. Every box has at least $c b^3$ tests. If there is just one box per slice, its failure suffices as the event in (89), with no enlargement. Otherwise each box has at least $c B b^2$ tests as well, since some direction was divided. Take $r=C_2 B b^3$. The polynomial in $B,b$ is absorbed by the bound exponential in the test count. This proves (93) with the stated lower bound on the threshold.

On any form spectral subspace through $c_2 T_0 b^3$, invert the last heat step there at cost at most $\exp(c_2 b^3)$. Taking $c_2$ sufficiently small proves (84) and its stronger variant
\[
      \|\Pi_{c/(T_0+b^2)}\,\mathbf1_{[0,c_2 T_0 b^3]}(\mathscr H)\|
                           \le C e^{-c b^3}.                    \tag{94}
\]
Indeed for scalar eigenfunctions the gradient has the same eigenvalue or is zero. The proof is uniform in the report, provided the spatial transport links on the tested slices are clean.

## 24. A physical transfer estimate for covariantly averaged magnetism

**PROVED on paper.** Here is a different application of the two-rotation estimate. It is about the physical transfer itself. Take the homogeneous isotropic Wilson weight of §21, with either group, and a spatial three-torus with $V_s$ sites. On a spatial slice take
\[
  B(x)=
  \begin{cases}
   \operatorname{Im} U_{12}(x) &\text{on SU(2)},\\
   \operatorname{axial}((U_{12}(x)-U_{12}(x)^t)/2)&\text{on SO(3)} .
  \end{cases}
\]
The axial vector of a skew matrix is the vector whose cross product acts by that matrix. The plaquette is based at $x$. Thus $|B(x)|\le1$. Form the nonnegative reading
\[
       F_R=(B,e^{-R^2 K_U}B)=\|e^{-R^2 K_U/2}B\|^2 .           \tag{95}
\]
The inner product here sums over the entire spatial slice. This is the magnetic square after **linear covariant heat evolution in the actual spatial connection**, with the connection held fixed during averaging. The heat operator sums walks of all lengths, with all their shared links. The reading is gauge invariant, has exactly zero total spatial momentum and uses no preferred tree or choice of gauge. It differs from evolving the connection by Yang–Mills gradient flow.

Let $R$ grow, with shortest spatial period at least $R$, $V_s\le R^p$, and $0<t\le A\log R$, for any fixed $A,p$. Set
\[
         S_R=R^{6/5}(\log R)^{2/5},\qquad
   \widehat F_R=\frac{F_R-\mathbb E F_R}
                          {\sqrt{\operatorname{Var}F_R}}.
\]
For sufficiently large $R$ (constants can depend on $A,p$) and **every** off-slice reading $G$ in $L^2$,
\[
      |\mathbb E[\widehat F_R\,G]|
                   \le C e^{-c S_R}\sqrt{\operatorname{Var}G}. \tag{96}
\]
Off-slice here means that $G$ uses none of the spatial links of the slice. It can use adjacent temporal links. This holds with periodic time of any period at least four and passes to the time vacuum. In particular for the vacuum and every $E\ge0$,
\[
 \boxed{\displaystyle
 \|\mathbf1_{[0,E]}(H_{\rm ph})\widehat F_R\,\psi\|^2
                        \le C \exp(a E-c S_R).}                \tag{97}
\]
The mesh $a$ can equal a fixed physical averaging length divided by $R$. One can even take the energy in lattice units $aE$ to grow as a sufficiently small multiple of $S_R$. There is **no assumption on the mass gap**.

The mechanism is that the second moment of (95) is carried by configurations so atypical that the next slice cannot track the reading. We prove this with a lower bound, because an upper bound on the unnormalized moment would give no such conclusion.

### 24.1 A small eigenvalue costs many aligned plaquettes

**PROVED.** For $b\ge b_0$, shortest period at least $b$, and $b/\sqrt{T_0}$ sufficiently large, uniformly given all off-slice links,
\[
 \mathbb P\left(\lambda_{\min}(K_U)<c_3/b^2
                         \mid\text{off-slice}\right)
     \le V_s \exp[-c_4 b^3\log(b/\sqrt{T_0})].                 \tag{98}
\]
Use the tests of §23.1 with threshold $1/b$ in place of $\eta/\sqrt{T_0}$ before squaring. The strip proof at $w=1$ gives probability at most $C\sqrt{T_0}/b$ per defect conditional on every link other than its private pair. The proof was linear in the width. The probability that a fixed list of tests in a box all fail is bounded by the product of these bounds by conditioning in turn, since their links are disjoint. Sum over at most $2^n$ subsets of the $n$ tests. If no box has half its tests defective, (87) with the new threshold gives the required lower bound $c_3/b^2$ by summing the internal energies. This proves (98). In particular the probability is bounded with **arbitrary values of both neighbors in time**.

### 24.2 A local patch makes a nonzero low projection of the actual curvature

**PROVED.** There are absolute constants $D,C_3,c_5>0$ with the following property. For integral $s$ sufficiently large in a torus of shortest period greater than $4Ds$, a specified cube of side $2Ds+1$ can enforce
\[
        \|\mathbf1_{[0,C_3/s^2]}(K_U)\,B\|\ \ge\ c_5 s^{3/2}  \tag{99}
\]
using only conditions on the links internal to that cube, of conditional probability at least
\[
                  \exp[-C s^3(T_0+\log s)]
\]
given all its other links. In particular cancellation by a much bigger exterior has to be controlled. Testing the Rayleigh quotient on the cube would bound an eigenvalue only.

**Reference field.** Fix a unit color $z$. Choose a group element $q$ preserving $z$ in the adjoint action, the imaginary unit $z$ in SU(2) and a rotation by $\pi/2$ about $z$ in SO(3). In local coordinates put $U_2^0(x)=q^{x_1}$, $U_1^0=U_3^0=1$. Then $U_{12}^0(x)=q$ on the interior and $B^0(x)=z$ there. Extend the links to the whole torus in the subgroup fixing $z$, allowing any seam outside. The constant array $Z(x)=z$ has $K_{U^0} Z=0$ globally. We use this array for comparison, so there is no flux quantization condition on the period.

Require each link internal to the cube to lie within distance $\kappa/s^2$ of its reference, for a small absolute $\kappa>0$ to be chosen. A one-link conditional density is bounded below by $e^{-Ct}$ relative to Haar by its six tilts. A ball of the indicated radius has Haar mass at least $c_\kappa s^{-6}$ by local coordinates. Sequential conditioning proves the stated probability for fixed $D,\kappa$.

**Local spectral cutoff.** Let $H_U=I-K_U/6$. This is a self-adjoint contraction by the six unitary neighbor transports. Choose a fixed smooth real even function $\zeta$ supported in $(-1,1)$, bounded by one and equal to one at zero. On $[-1,1]$ set
\[
   g_s(\cos\theta)=\zeta(s\theta),\quad 0\le\theta\le\pi,
   \qquad g_s(H)=\sum_{k\ge0} a_{s,k} T_k(H).
\]
Here $T_k(\cos\theta)=\cos k\theta$. Ordinary cosine expansion, with repeated integration by parts on the even extension, gives
\[
        |a_{s,k}|\le C_m s^{-1}(1+k/s)^{-m}
\]
for every fixed positive integer $m$. The series is absolutely convergent and equals the function by uniqueness of Fourier coefficients. The terms have propagation distance at most $k$. The multiplier vanishes except at $K$-energies at most $3/s^2$ since $1-\cos\theta\le\theta^2/2$. Thus one may take $C_3=3$.

Let $A_s$ be the cube of radius $s$ at the center in maximum coordinate distance. For any array of pointwise norm at most one,
\[
 \|{\bf1}_{A_s}T_k(H) v\|\le C(s+k)^{3/2},
\]
since we can truncate the input to the $k$-neighborhood and the polynomial is a contraction. Terms $k>(D-2)s$ in the comparison of $g_s(H_U)B$ with $g_s(H_{U^0})Z$ on $A_s$ therefore cost at most $C_m D^{5/2-m}s^{3/2}$ in total for $m>3$. Fix $m=6$ and take $D$ sufficiently large.

For the remaining terms replace the exterior of the actual configuration by the reference for the operator comparison. No path from $A_s$ in those terms can see the replacement, including the two steps needed to read a plaquette for large $s$. The modified operator $H'$ differs from $H_{U^0}$ by at most $C\kappa/s^2$ in norm by the bounded degree, and the magnetic input within reach differs from $Z$ pointwise by at most $C\kappa/s^2$. For self-adjoint contractions
\[
                 \|T_k(H')-T_k(H^0)\|
                         \le k^2\|H'-H^0\| .
\]
Indeed the difference obeys the Chebyshev recurrence with initial terms $0,H'-H^0$ and forcing $2(H'-H^0)T_j(H^0)$ at step $j+1$. Its propagator at lag $i$ is the second-kind polynomial $\sin((i+1)\theta)/\sin\theta$ of $H'$, of norm at most $i+1$ by the geometric sum. Summing gives $k+2\sum_{j=1}^{k-1}(k-j)=k^2$. Truncate both input arrays to the reachable sites for each term. The bound on the coefficients now gives total cost at most
\[
         C\kappa\sum_{k\ge0}|a_{s,k}|
                      (1+k^2)s^{-2}(s+k)^{3/2}
                    \le C'\kappa s^{3/2}.
\]
Since $g_s(H_{U^0}) Z=Z$, first choosing $D$ and then $\kappa$ makes the two errors together less than half $\|{\bf1}_{A_s} Z\|$. The spectral support and norm of $g_s$ prove (99). This argument uses neither independent magnetic inputs nor a replacement of $B$ by a probe unrelated to the connection.

### 24.3 Comparing two different scales

**PROVED.** Take $s=\lceil (R^2/\log R)^{1/5}\rceil$. The required cube fits for large $R$. By (99) and positivity,
\[
     F_R\ge c_5^2 s^3 e^{-C_3 R^2/s^2}
         \ \text{on that event},\qquad
     \|F_R\|_{L^2}\ge e^{-C_A S_R}.                           \tag{100}
\]
Indeed both $s^3(T_0+\log s)$ and $R^2/s^2$ are at most $C_A S_R$. Now use a **smaller** length $b=\lfloor \xi s\rfloor$ with fixed $\xi>0$. Outside the exceptional event $\mathcal E$ in (98),
\[
             0\le F_R\le V_s e^{-c_3 R^2/b^2}.
\]
Choose $\xi$ so small that this is at most $e^{-S_R}\|F_R\|_2$ for large $R$ by (100). Meanwhile $b^3\log(b/\sqrt{T_0})\ge c_\xi S_R$, and the power of $R$ in (98) is absorbed into the exponential. Thus for any off-slice $G$,
\[
 \begin{split}
  |\mathbb E F_R G|
  &\le \|F_R\|_2
        \big(\|{\bf1}_{\mathcal E} G\|_2+ e^{-S_R}\|G\|_2\big)\\
  &\le C e^{-c S_R}\|F_R\|_2\|G\|_2 .                         \tag{101}
 \end{split}
\]
Take $G=1$ first. This proves $\operatorname{Var}F_R\ge (1-C^2e^{-2cS_R})\mathbb E F_R^2>0$. Apply (101) to $G-\mathbb E G$ to prove (96). The constants are independent of the time period. The adjacent-time estimate passes to its vacuum limit at each spatial size as in §22.1. The one-step spectral inequality used for (82) proves (97).

**Further scope.** One can compute the heat evolution in a fixed spatial subcube of side comparable to $R$ with Dirichlet exterior (zero extension), and sum the heat-averaged square there. Equations (96)–(97) then hold in all larger ambient tori without any upper bound on their volume. Use only whole plaquettes in the subcube for $B$, taking it zero at missing plaquettes. For (98) use the internal boxes and drop the nonnegative boundary energy. For (99) compare on the central cube with the reference on a larger torus. The contraction property persists by compression. The terms of range at most $(D-2)s$ are unchanged there and the same tail bound applies. The volume entering the upper bound on $F_R$ is now only that of the subcube. This version describes a physical window rather than a total momentum eigenvector.

### 24.4 Light in the same geometry

**PROVED.** Take a real free lattice Maxwell field, on the spatial torus of period $N=4R$ for integer $R$, with infinite time, unit lattice mesh in this calculation and spatial constant mode omitted. Write $d_i(k)=e^{i k_i}-1$, $h(k)=\sum_i|d_i(k)|^2$, $k_i=2\pi n_i/N$ with shortest integer representatives. At each nonzero momentum use the two transverse Gaussian components with quadratic form the sum over time of the squared time difference and $h(k)$ times the square, divided by two. The magnetic curl $d_1 A_2-d_2 A_1$ kills the longitudinal direction $d$ and has covariance at integer time separation $j$ equal to
\[
    w(k)e^{-j\omega(k)},\qquad
    \cosh\omega=1+h/2,\quad
    w(k)=\frac{|d_1|^2+|d_2|^2}{2\sinh\omega}.
\]
Indeed the inverse time difference operator satisfies $(2+h)u_j-u_{j-1}-u_{j+1}={\bf1}_{j=0}$, giving the formula by substitution. The adjoint action is trivial, so the heat multiplier for (95) is $e^{-R^2 h}$. Using orthonormal Fourier coordinates, the centered covariance of (95) is
\[
           2\sum_{k\ne0} w(k)^2 e^{-2R^2 h(k)-2j\omega(k)}.    \tag{102}
\]
The two cross pairings follow by differentiating the Gaussian generating function, with the reality constraint pairing $k$ with $-k$. For each fixed $n\ne0$, $R\omega\to |\pi n/2|$ and $Rw$ tends to $(p_1^2+p_2^2)/(2|p|)$ at $p=\pi n/2$. The summands multiplied by $R^2$ are dominated by $C|n|^2 e^{-c|n|^2}$ by the elementary sine bounds for shortest representatives. Thus the ratio at one step to zero steps tends to **one**. It even has a strictly positive limit at $j=R$. This violates (96). At physical spacing $a=1/R$ the pair $n=\pm(1,0,0)$ alone has a positive limiting share at energies tending to $\pi$. This violates (97) for any $E>\pi$. No continuum identification of the nonabelian field is used in this comparison.

**ARGUED, what distinguished the measures.** A single adjoint rotation always has a fixed axis. Two independent opportunities to rotate that axis at a common base point yield (86). The probability of an arbitrarily large number of such alignments remains small even conditional on the field at other times, by the exact one-link conditional densities. Abelian light lacks this test. For item 83 the scalar stress has no such internal rotation at all. The hidden cell factors of item 82 §4.9 change the one-link law given the full exterior. The tubes of §4.10 use singular constraints and delete interactions. A bounded hidden factor might still permit a version of (98) and (96) on the visible gauge links. In particular equality on a short slab could preserve the adjacent pair. What those examples lack for the stated transfer interpretation is the same single smooth Wilson weight giving **both** the conditional estimates and the one-step composition on the complete physical Hilbert space. The estimate leaves room for additional neutral states even in the pure law.

**FAILED as a proof of a gap.** In fact (101) shows $F_R/\|F_R\|_2\to0$ in $L^1$, while its $L^2$ norm stays one. This is loss of uniform integrability of its square. Any configuration-independent multiplicative subtraction of an adjoint self-energy in the heat operator cancels out of $\widehat F_R$. The calculation explains the failure of this particular transport of magnetism through the unsmoothed connection. It does not bound the late ratio for a reading with a surviving continuum spectral measure.

## 25. Applying the estimate to the slow conditional force

**PROVED on paper.** Return to the actual noise experiment of row 2746 §30, in its SU(2) convention, or §19 on SO(3). We give two estimates. One is on the walls that were observed, and one on the response *between* the reading and the reports. There is no upper restriction on the bare coupling.

### 25.1 The observed walls

Report all spatial links of a fixed collection of time slices. Let $M$ be the total number of reported links, $X$ the true ones, $Y$ the reports. Use independent right heat noises, so $Y_e=X_e Z_e$. Conditional on the reports let $\nu$ denote the full posterior and $L=d_\nu^*d$. Center $G$ under the original Wilson law and assume it uses no reported link. Write
\[
     h=\varphi(L)G,\qquad
     J_i=\nu[\sigma_i(h-\nu h)],\qquad
     \sigma_i=D_i\log(\text{Wilson density}).
\]
Here $\varphi$ is any scalar spectral multiplier of modulus at most one, including $m/(m+\lambda)$ with the $m$ in that row. Let $\Pi^Y$ be the projection in (83) on the **reported** spatial connection, on the three spatial components, up to $c_3/b^2$ with $c_3$ decreased by a factor of two from (98). In the range of (98),
\[
   \mathbb E\,|\Pi^Y J|^2
      \le C T_0^2 M^2 e^{-c b^3\log(b/\sqrt{T_0})}
                                  \operatorname{Var} G .       \tag{103}
\]
This includes selection of arbitrary directions in the projected space after seeing the full report. We make no claim here for a projection built instead from the hidden true links. Its exceptional event need not be known at the report.

To prove (103), $|J|^2\le C T_0^2 M\nu |G|^2$ by the six score terms, conditional Cauchy–Schwarz and contraction. The event that $\Pi^Y$ is nonzero is known at the report, so we need its probability weighted with $|G|^2$. Fix all noises and all true links outside the reported walls. With the noises fixed, the strip argument of (98) still applies. Each of the two private links undergoes an additional fixed translation before entering its plaquette, and the conditional derivative bounds (75) are unchanged in the rotated coordinates. Sum (98) over the slices, then average against $|G|^2$, which was fixed in this calculation. This proves (103). In particular no supremum norm of $G$ or control of exceptional posterior covariances is required.

At wall periods of order $n$, polynomial $M$, $T_0=O(\log n)$, take $b=\lfloor \varepsilon n\rfloor$ with fixed positive $\varepsilon$ fitting the slices. Integration over any polynomial length of noise times preserves a bound smaller than every inverse power of $n$ times $\operatorname{Var}G$. One may instead take $b=\lceil\log n\rceil$ and include more spatial modes. This is a part of the slow force in the physical order of limits for bounded variance at fixed physical period. The cost $M^2$ is explicit. The exceptional event itself is then very rare. The complementary force has not been bounded by (103).

### 25.2 Within the field, with no link count

**PROVED.** Fix every report, keep the clean slices of (84), and take $h=m(m+L)^{-1}G$ with $0<m\le T_0$. Let $d_0\ge1$ be the link-graph distance from the support of $G$ to the tested components, including the time links based there if used. Put $\Pi=\Pi_{c/(T_0+b^2)}$ of (93). Then
\[
  \|\Pi\,d h\|_{L^2(\nu)}
    \le C e^{-c b^3}\|d h\|_{L^2(\nu)}
           +C\,\frac m{\sqrt{T_0}}e^{-c d_0}
                                \|G-\nu G\|_{L^2(\nu)}.        \tag{104}
\]
The first norm on the right is at most $\sqrt m\,\|G-\nu G\|/2$ by the scalar multiplier. The derivative is in the full conditional field. The projected norm sums over the whole clean region at once. In particular (104) does not need the operator to have a nonzero scalar gap uniform in volume or reports.

Indeed set $u(r)=d e^{-r L}(G-\nu G)$, so $\|u(r)\|\le C r^{-1/2}\|G-\nu G\|$ and $\dot u=-\mathscr H u$. For $r\le1/T_0$ weight components by $w_e=\exp(\operatorname{dist}(e,\operatorname{supp}G))$. On the indices outside the support the initial gradient is zero. The compressed generator there is nonnegative before conjugation, and conjugation costs at most $C T_0$ as in (92). The coupling from the support also costs at most $C T_0$ after weighting. Variation of constants therefore bounds the exterior weighted norm by
\[
   C T_0\int_0^r e^{C T_0(r-v)}v^{-1/2}\,dv\,\|G-\nu G\|
                 \le C r^{-1/2}\|G-\nu G\|.
\]
Start with smooth $G$ and use approximation in $L^2$ on its support. Finally split the Laplace integral exactly at $\tau=1/T_0$,
\[
     d h=e^{-m\tau}e^{-\tau\mathscr H}d h
                           +m\int_0^\tau e^{-mr}u(r)\,dr .
\]
Apply (93) to the first term. On the tested slices the second term costs at most $C m\sqrt{\tau}e^{-d_0}\|G-\nu G\|$ before projecting. This proves (104). Both estimates apply to scalar rates arbitrarily close to zero. The spatial projection acts on the derivative, and is different from a cutoff on the scalar's physical momentum. A spatially constant sum of neutral local squares can have rapidly rotating color derivatives.

## 26. A matching lower bound in physical time

**PROVED on paper.** In the full-slice setting of §24 suppose in addition $t\ge t_*>0$. Constants may depend on $t_*$. With $\mathcal P=\mathcal T/\rho$ use the infinite-time vacuum on each finite spatial torus. Then
\[
       \boxed{\quad
     e^{-C S_R}\le
       \langle\widehat F_R\psi,\mathcal P\widehat F_R\psi\rangle
                           \le e^{-c S_R} .\quad}              \tag{105}
\]
Thus the exponent in the normalized one-step response in (96) is correct up to constant factors. This includes every fixed positive coupling and the growing interval through $A\log R$. A one-step effective energy need not be the asymptotic energy at late times.

**A shorter test.** Set $q=\lceil(\log R)^4\rceil$, $W=\operatorname{Tr}_{\rm sites,color}(I-K_U/12)^q$. This is a trace of the indicated matrix power. The base is a positive contraction since $-I\le I-K_U/6\le I$. In the original Wilson vacuum,
\[
                         \mathbb E W=o(1).
\]
Indeed take $b_1=\lceil\log R\rceil$ in (98). Outside the exceptional event $W\le 3 V_s\exp(-c q/b_1^2)$, and the event itself costs less than every inverse power of $R$, while $W\le 3V_s$ always.

On the other hand, (99) gives $\mathbb E F_R\ge e^{-C_A' S_R}$ by the same proof as (100), retaining the full event probability. Use $b=\lfloor\xi s\rfloor$ from §24.3, decreasing $\xi$ if necessary so that the contribution to $\mathbb E F_R$ from the complement of $\mathcal E$ is at most $e^{-S_R}\mathbb E F_R$. On $\mathcal E$ one eigenvalue gives $W\ge(1-c_3/(12 b^2))^q=1-o(1)$. Thus for large $R$
\[
       \mathbb E[\widehat F_R W]\ \ge\
        \frac{\mathbb E F_R}{2\sqrt{\operatorname{Var}F_R}}
              \ \ge\ e^{-C S_R}.                              \tag{106}
\]
For the last step use $F_R\le V_s$. The short test detects the rare fields after reweighting by the long reading. A test based just on the typical smallest eigenvalue would not suffice.

### 26.1 Price of the short test in the inverse transfer

**PROVED.** In either group,
\[
        \|\mathcal P^{-1/2} W\psi\|^2
             \le \exp\{C[\log(2V_s)+q(1+t^2+q\log(q+2))]\}.
                                                                  \tag{107}
\]
The dependence on the volume is essential. We prove this for the actual vacuum, without dividing by a product approximation to its eigenvalue.

Write $P$ for the normalized product convolution in the time transfer, $P_e$ for its one-link factor, and $p_X(Y)=p(X,Y)$ for the one-link kernel. The scalar normalization of $\mathcal T=D_s P D_s$ is chosen accordingly, with $D_s$ multiplication by the square root of the spatial Wilson weight. For the one-link angular expansion use $l=2j$ for SU(2) and $l=j$ for SO(3), with dimension $d_l$ here meaning $2j+1$. For the multiplier $r_l$ the elementary bounds are
\[
    \frac{e^{-C t}(t/2)^l}{l!\,d_l}\le r_l,\qquad
            d_l r_l\le e^{C t}\frac{(C t)^l}{l!}.              \tag{108}
\]
Expand the exponential in powers of the defining character, with coefficient $t/2$ on SU(2) and $t$ on SO(3). The spin first occurs at order $l$ and then with multiplicity one at that order. All multiplicities are nonnegative and at most the full tensor dimension. Bound the normalizer between $e^{-C t}$ and $e^{C t}$ and sum the factorial tail. This proves (108).

Let $D$ be a product of at most $q$ entries of adjoint link matrices or their transposes on one link. It has supremum norm at most one. Multiplication by $D$ takes spin $l$ into indices at most $l+2q$ in either convention. The $l$ part of $p_X$ has Haar norm $d_l r_l$ by character orthogonality. Thus, uniformly in $X$,
\[
 \begin{split}
   \|P_e^{-1/2}D p_X\|
    &\le \sum_{l\ge0} d_l r_l
                             \max_{k\le l+2q} r_k^{-1/2}\\
    &\le \exp\{C(1+t^2+q\log(q+2))\}.                         \tag{109}
\end{split}
\]
To verify the last bound use $t\ge t_*$ in the inverse, absorbing the dimension in an exponential in $l+2q+1$. Use
$\sqrt{(l+2q)!}\le 2^{(l+2q)/2}\sqrt{l!(2q)!}$.
The remaining sum $\sum_l (C t)^l/\sqrt{l!}$ is at most $\sqrt2\,e^{C^2t^2}$ by Cauchy–Schwarz with $2^{-l/2}$. The series converges also in the inverse form norm.

For a single monomial $D_{\rm all}$ on at most $q$ links the form kernel of $P D_{\rm all}^*P^{-1}D_{\rm all} P$ is a product. At each involved link its modulus is bounded by the square of (109), hence by that bound times $e^{Ct} p(X,Y)$ since $p\ge e^{-Ct}$. On every unused link it equals $p(X,Y)$ exactly. As in §16.1 let $R_0=D_s\psi$. The inverse form at $D_{\rm all}\psi$ for $\mathcal P$ is
\[
        \rho^{-1}\langle R_0,
             P D_{\rm all}^*P^{-1}D_{\rm all}P R_0\rangle .
\]
Work on the full product for individual monomials. Indeed the inverse form for $\mathcal T$ is that of $P$ after multiplication by $D_s^{-1}$, by the quadratic variational formula, and $D_s^{-1}\psi=P R_0/\rho$. The full product top state is invariant by simplicity, and the invariant form is the restriction on invariant inputs. Uniform convergence in (109) justifies the integral pairing, and $R_0>0$, $\langle R_0,P R_0\rangle=\rho$ cancel the remaining product exactly.

Finally $I-K_U/12$ is the walk with probability $1/2$ of staying put and probability $1/12$ of each adjacent step, carrying the adjoint transport. The trace keeps closed walks. Expanding each color trace in entries costs at most $3^{q+1}$ monomials per walk, and the sum of the positive walk coefficients per starting site is at most one. Use the triangle inequality in the inverse square-root norm. This proves (107).

Since the logarithm on the right of (107) is $o(S_R)$, Cauchy–Schwarz between $\mathcal P^{1/2}\widehat F_R\psi$ and $\mathcal P^{-1/2}W\psi$ in (106) proves the lower bound in (105). In particular the correlation at $j$ steps is at least $\exp(-C j S_R)$ by Jensen for the positive transfer. Its upper bound for $j\ge1$ from (96) has no factor $j$ in the exponent. Inferring such a factor from (105) alone would reverse the convexity inequality.

## 27. Smoothing the underlying connection as well

**PROVED on paper.** The two-sided estimate (105) survives a growing amount of spatial Wilson flow before both occurrences of the gauge field in (95). Use the product metric of §21. Define $\Phi_u$ by the gradient ascent of the sum of the spatial plaquette real parts or rotation traces, with unit coefficient, on this slice alone. Thus the sign smooths the field and the flow time is in lattice units. Set
\[
          F_{R,u}(U)=F_R(\Phi_u U).
\]
The field in the measure and the time transfer are still the original ones. There exists an absolute $\gamma>0$ such that (96)–(97) and (105) hold for $F_{R,u}$ with its own centering and standard deviation for
\[
                         0\le u\le\gamma\log R .               \tag{110}
\]
Use the same hypotheses on $t$ as for the respective estimates. The flow is gauge equivariant, since the action is invariant and the metric is preserved. This is still a neutral reading of one time slice. The allowed preliminary smoothing can diverge, though it remains small compared with $R^2$.

### 27.1 Rare configurations after the change of variables

**Proof.** The flow is a smooth diffeomorphism at every finite time by the smooth autonomous equation on a compact manifold, with inverse $\Phi_{-u}$. In real matrix or quaternion entries the velocity at one link is a polynomial in that link and its spatial neighbors. Indeed take first derivatives of each incident plaquette in the three fixed frames and multiply by the corresponding tangent vectors. Inverses of group elements are linear in these coordinates. Thus the degree, sum of absolute coefficients per output coordinate and number of links involved are bounded absolutely. This is also true per summand of the divergence, obtained by another frame derivative since the frames preserve Haar.

For either time sign the derivative of the flow in any single initial unit link direction has the bound
\[
    \sum_e e^{\operatorname{dist}(e,f)}
               |D_f(\Phi_{\pm u} U)_e|\le C e^{C u},            \tag{111}
\]
where $f$ is the starting link. The bound with $e$ fixed and the sum over $f$ holds too. To see both take the nonnegative matrix majorizing the component differences of the velocity, supported on equal and neighboring links with bounded row and column sums. The integral inequality for two solutions is bounded by its exponential series acting on the initial component differences, by iteration. A term of order $k$ travels at most $k$ places, so the distance weight costs at most $e^k$. This proves the claims for differences and hence derivatives.

Condition on all off-slice links. In the new variable $Y=\Phi_u U$ the log density up to normalization is
\[
        V(\Phi_{-u}Y)-\int_0^u
                   (\operatorname{div} Z)(\Phi_{-v}Y)\,dv ,
\]
where $V$ is the original conditional log weight and $Z$ the velocity. The integral follows by differentiating the volume Jacobian in local coordinates including the Haar volume element. Each link occurs in boundedly many original terms and divergence summands. Thus (111) bounds every one-link derivative of this log density by
\[
                          H=C T_0 e^{C u}.                     \tag{112}
\]
In particular there is no $V_s$ factor in this derivative bound.

For fixed values of the other transformed links, a strip of width $C/b$ as in §23.1 has probability at most $C(1+H)/b$. Indeed apply the line supremum estimate there to the square root of the conditional density, bounding its derivative norm by $C(1+H)$ before multiplying by the strip width. This works without a bound on the second derivative. Disjoint tests can still be conditioned one after another. We obtain (98) in the new variable, with $\sqrt{T_0}$ in the logarithm replaced by $1+H$ and changed constants. Choose $\gamma$ small enough that $1+H\le R^{1/48}$ for all large $R$. At $b=\lfloor\xi s\rfloor$ the cost exponent is still at least $c_\xi S_R$.

Use a different argument for the lower probability in §24.2. Fix the global target configuration $U^0$ of that proof and prescribe the initial field near $\Phi_{-u}U^0$ on a cube of twice the indicated radius. By the difference version of (111), a tolerance $\kappa' s^{-2}e^{-C u}$ on all its internal links gives final error at most
\[
                 C\kappa' s^{-2}+ C e^{C u-c D s}
\]
on the required inner links. The second term bounds arbitrary exterior changes by the distance weight. Taking $\kappa'$ small gives (99) on this event. In the initial law the probability cost in the exponent is at most $C s^3(T_0+\log s+u)$ by the one-link bound. The outer cube fits for large $R$. This proves (100) and the first-moment lower bound used in §26, with changed constants. The argument of (101) gives (96) and (97) for the flowed reading.

### 27.2 A polynomial witness despite the nonlinear flow

**PROVED.** Take $b_1=\lceil R^{1/24}\rceil$ and $q=\lceil R^{1/8}\rceil$ in the short test of §26, computed at $Y=\Phi_u U$. By (112) and the modified (98), $\mathbb E W(Y)=o(1)$, since $q/b_1^2$ and $b_1/(1+H)$ grow at least as positive powers of $R$. On the large-scale exceptional event $W(Y)\ge1-o(1)$ since $q/b^2\to0$. It suffices to approximate $W(\Phi_u U)$ **uniformly to a small absolute error**. The pairing is with the positive $F_{R,u}$ before subtracting its mean. Thus error $\varepsilon$ in the witness changes the unnormalized covariance by at most $2\varepsilon\,\mathbb E F_{R,u}$. No approximation to exponentially small relative error in a centered covariance is needed.

Here are details controlling the polynomial size. In the real entries of all spatial links let $\|P\|_1$ be the sum of absolute coefficients of a specified polynomial and $D$ its total degree. The Lie derivative $\mathcal A$ along $Z$ increases degree by at most a constant $d\ge1$ and costs at most $C D$ in this norm. This follows by differentiating each factor of each monomial, using the per-coordinate polynomial bound of §27.1. In particular there is **no** factor counting all links. For $D\ge1$,
\[
 \frac{v^k}{k!}\|\mathcal A^k P\|_1
    \le \|P\|_1(C d v)^k {D+k-1\choose k}
    \le \|P\|_1\,2^D (2 C d v)^k .
\]
Choose a fixed step $v_0>0$ with $2 C d v_0\le1/4$. The Taylor polynomial through $k=K$ for $P\circ\Phi_v$ at $0\le v\le v_0$ has norm at most $2^{D+1}\|P\|_1$, degree at most $D+d K$, and uniform error at most $\|P\|_1\,2^D 4^{-K-1}$. Indeed the integral remainder uses the same bound at group points along the flow, where monomials have modulus at most one.

Start with $W$ and divide the time into $N\le1+u/v_0$ steps. In SU(2) each adjoint entry is quadratic in quaternion entries. In SO(3) it is linear. The walk count as in §26 gives initial
$D+\log(2+\|P\|_1)\le C(q+\log(2V_s))$.
At each step take $K$ the ceiling of a sufficiently large constant times
\[
             D+\log(2+\|P\|_1)+\log(100N).
\]
The single-step error is at most $1/(100N)$, and the indicated size parameter grows by at most a fixed multiplier per step. Exact pullback is a supremum-norm isometry, so errors add. After a possible further decrease of the absolute $\gamma$, the final polynomial $P_*$ has
\[
       \|P_*-W\circ\Phi_u\|_\infty\le 1/100,\qquad
       D_*+\log(2+\|P_*\|_1)\le R^{1/3}
\]
for large $R$. Indeed the factor is at most $C e^{C u}$ on the initial size including $\log(100N)$.

Apply (109) to each monomial of $P_*$. A quaternion coordinate is a linear combination of fundamental entries and changes the spin index $l$ by at most one, so the same bound applies. The logarithm of the squared inverse form price is at most
\[
      C D_*(1+t^2+D_*\log(D_*+2))+2\log(2+\|P_*\|_1)
                       =o(S_R).
\]
The polynomial can be used on the full product as in §26, or averaged over the gauge group, which commutes with the transfer and preserves the desired pairing. The covariance lower bound and Cauchy–Schwarz now give (105) in the claimed range. For linear abelian spatial smoothing by heat of time $u$, (102) merely replaces $R^2$ by $R^2+2u$ and has the same limiting ratios.

## 28. The same price through a growing time interval

**PROVED on paper.** In (105) one can replace $\mathcal P$ by $\mathcal P^j$ for **every** $1\le j\le c_6\log R$, including the preliminary flow (110). In particular with
$G_R(j)=\langle\widehat F_{R,u}\psi,\mathcal P^j\widehat F_{R,u}\psi\rangle$
we have
\[
        e^{-C S_R}\le G_R(j)\le e^{-c S_R}
                \qquad(1\le j\le c_6\log R).                   \tag{113}
\]
The exponent in the lower bound has lost its factor $j$. The spectral distribution cannot be a single level at the large energy inferred from one step. This proof also supplies a different check on the lower bound in (105). We approximate a short reading by a conditional prediction from future slices. We will never apply a high inverse power of the transfer to a polynomial.

### 28.1 Moving a polynomial forward

Use the stationary chain of spatial variables with invariant density $\psi^2$ and transition kernel $\mathcal T(X,Y)\psi(Y)/(\rho\psi(X))$ relative to Haar, on the full spatial product before gauge restriction. Its operator on functions is denoted by $M$. This chain is legitimate also for the intermediate noninvariant functions. Its correlations on invariant functions are the physical ones by the temporal gauge average. Given $X,Z$ at times $k,k+2$, the intermediate configuration $Y$ has density proportional to
\[
          P(X,Y)\,D_s(Y)^2\,P(Y,Z).                            \tag{114}
\]
All dependence on the vacuum cancels.

**PROVED.** Suppose $P_0(X_0)$ is a real polynomial of degree at most $R^{1/3}$ in the real link entries with coefficient sum in absolute value at most $\exp(R^{1/3})$. For $J\le c_7\log R$, there is a polynomial $P_J(X_J,X_{J+1})$ of supremum norm at most $\exp(o(S_R))$ such that
\[
       \|\mathbb E[P_J\mid X_0]-P_0(X_0)\|_\infty\le 1/100 .   \tag{115}
\]
All errors and growth bounds are uniform in this range. The only coupling restrictions here are $t_*\le t\le A\log R$.

**One step.** Keep a specified sum of monomials, without combining identical terms if their histories differ. Consider one monomial $p(X) b(Y)$ of coefficient one in $P_k$. Its support at $X$ is a set $I$ of links. With $I$ empty keep the term as it stands at $Y$. Otherwise freeze $X,Z,Y_{I^c}$ in (114). The remaining conditional density relative to Haar on $Y_I$ is
\[
    \frac{P_I(X_I,Y_I)w(Y_I)}{(P_I w)(X_I)},\qquad
    w=e^V ,
\]
where $P_I$ is the normalized product convolution. $V$ is the sum of the spatial terms meeting $I$ at $Y$ and the unnormalized temporal log weights from $I$ at $Y$ to $I$ at $Z$. It has degree at most four, with $\|V\|_1\le C t |I|$, including all parameter entries. In particular it is independent of $X$. If $w_h$ is the degree-$h$ Taylor polynomial of the exponential in $V$, form
\[
             A_h=P_I^{-1}\big[p\, P_I(b w_h)\big].             \tag{116}
\]
Here $P_I$ inside acts from $Y_I$ to $X_I$, and the inverse returns to $Y_I$. All functions in brackets are polynomials. The new reading is $A_h w_{h'}^-$, where $w_{h'}^-$ is the Taylor polynomial for $e^{-V}$. It uses only $Y,Z$. With $e^{-V}$ exact, its conditional mean would be $p\,P_I(bw_h)/(P_I w)$, differing from the desired conditional mean by at most $e^{\|V\|_1}\|w_h-w\|_\infty$. Replacing $e^{-V}$ costs at most $\|A_h\|_1\|w_{h'}^- -e^{-V}\|_\infty$ by probability normalization. The inverse cost therefore enters only the **second** truncation.

**Growth.** For a polynomial of total degree $l$ in variables and parameters, convolution in $I$ preserves the degree bound. Its coefficient cost is at most $C^l$ by writing $Y_i=X_i U_i$ and integrating over $U_i$. The inverse also preserves the degree bound, with coefficient cost at most
\[
            \exp\{C[t |I|+(l+|I|)\log(l+2)]\}.                \tag{117}
\]
Indeed in the tensor spin expansion only multi-indices with $\sum_i l_i\le l$ occur, using the conventions of (108). Each entry is a fundamental coordinate in SU(2) or a defining matrix entry in SO(3). Projection onto those spins is a convolution in $I$ by the product of dimension times character, of $L^1$ norm at most $\prod_i d_{l_i}^2$. Such convolution costs at most $C^l$ times this norm by the same substitution. Multiply by the inverse multipliers in (108) and sum at most $(l+1)^{|I|}$ choices. Bounding $\sum_i l_i\log(l_i+2)\le l\log(l+2)$ gives (117). The convolution representation also shows why no new links need enter in taking the inverse.

The spatial support of each descendant monomial lies within $k$ spatial link-neighbor steps of the spatial support of **one** original monomial after $k$ moves, ignoring the time coordinate. For (116) adds only spatial plaquettes touching $I$ and copies of the same links on the next slice. Consequently
\[
       |I|\le C R^{1/3}(1+k)^3,\qquad
              \|V\|_1\le C A R^{1/3}(1+k)^3\log R .
\]
It is important that the enlarged degree is not used for this count.

Here is an explicit growth induction up to $k\le\log R$. Let $d\ge R^{1/2}$, $d\le R^{4/5}$ bound the current degree and let $d\log R$ bound the logarithm of the sum of absolute coefficients, using $\log(1+\|\cdot\|_1)$ for definiteness. For $h=\lceil H d\rceil$ with fixed $H\ge1$, each exponential Taylor error is bounded by
\[
       e^{\|V\|_1}\left(\frac{e\|V\|_1}{h+1}\right)^{h+1}
                       \le e^{-H d\log R/10}
\]
for all sufficiently large $R$, since $\|V\|_1/d\le R^{-1/6}$ times a fixed power of $\log R$ and a constant. The factorial bound follows by integrating $\log x$. Take $H=60$ first. The Taylor polynomial costs at most $e^{\|V\|_1}$ in coefficient norm. Equation (117) at degree $d+4h$ now bounds $\log(1+\|A_h\|_1)$ by $C_8 d\log R$. Take $h'=\lceil H'd\rceil$ with $H'>10(C_8+5)$. Both errors combined after summing the original coefficients are at most $e^{-2d\log R}$ for large $R$. The new degree and log coefficient price are bounded by $C_9 d$ and $C_9 d\log R$ respectively, with fixed $C_9>1$. Ceilings can be absorbed into $C_9$.

Start with $d=R^{1/2}$ and multiply by $C_9$ each time. A sufficiently small fixed $c_7>0$ keeps $d\le R^{4/5}$ through all the indicated steps. Thus the final sup norm is at most $\exp(R^{4/5}\log R)$. For each step condition first as in (114) including $X_0$ in the past and then on $X_0$ alone. The conditional law (114) is unchanged by the past given $X,Z$. Each uniform expectation error survives with no amplification, so their sum gives (115). This proves the polynomial assertion.

### 28.2 Detection from later slices

**PROVED.** Use $P_*$ from §27.2 for $P_0$, also when $u=0$. Together its approximation and (115) cost at most $2/100$ in uniform norm. As in §27.2 the error in the covariance with $F_{R,u}$ is at most $4\mathbb E F_{R,u}/100$. Thus
\[
        \mathbb E[\widehat F_{R,u}(X_0) P_J(X_J,X_{J+1})]
                                            \ge e^{-C S_R}.
\]
Condition on $X_J$. By the Markov property and reversibility the conditional mean of the first factor is $M^J\widehat F_{R,u}$. Its squared norm is $G_R(2J)$. Cauchy–Schwarz and the sup norm in (115) give the lower bound for $2J$. Monotonicity from positivity gives the intermediate steps, and (96) gives the upper bound throughout. This proves (113).

**PROVED, what has slowed down.** Write $\mu_R$ for the probability spectral measure of $\widehat F_{R,u}\psi$ in lattice energy $x=-\log(\lambda/\rho)$. For $J=\lfloor c_6\log R\rfloor$ and large $R$,
\[
 \tfrac12 e^{-C S_R}
    \ \le\ \mu_R[0,2C S_R/J]\ \le\ e^{-c S_R/2} .             \tag{118}
\]
Use (113) at $J$, bounding the contribution above the interval by $e^{-2C S_R}$, then (97) at its upper endpoint. Moreover $-\log(G_R(j+1)/G_R(j))$ is nonincreasing by Cauchy–Schwarz. At $j=0$ it is at least $c S_R$, and by step $J-1$ at most $C S_R/J$ by averaging the log decrements. This demonstrates a change in the spectrum sampled by the same neutral reading, using both bounds on the actual Wilson law. The energies on the right of (118) can still diverge in lattice units. The lower bound is exponentially small. No positive amount of variance at fixed physical energy has been obtained along refinement.

## 29. A slow magnetic direction with variance bounded below

**PROVED on paper.** We can avoid the rare normalization of §24. The following is a **constant fractional loss** for a bounded neutral reading. It holds for the isotropic SU(2) Wilson measure at **every** bare coupling in every spatial cube of even period $2N$, $N\ge4$. It uses a coarse spatial mode of the connection which can itself be selected after looking at the field. At fixed coupling, or with $t=O(\log N)$, the example below has spatial covariant Rayleigh quotient tending to zero in probability. A free photon with the same spatial envelope has fractional loss tending to zero.

### 29.1 What is measured

On the even spatial grid of a slice use the two-link product $U^c$ on each coarse bond. At each coarse vertex $x$ take the square of side two in directions 1 and 2 based at $2x$. Use **all four** elementary magnetic squares within it. Transport them to the base as follows. Let $m_1,\ldots,m_4$ be its four edge midpoints in the order met when going round the boundary in the positive orientation. Denote the boundary path from the base to $m_i$ by $P_i$, and the inward link from $m_i$ to the central site by $S_i$. Use $H_i=P_i S_i$ and let $W$ be the full boundary product. Put
\[
    A_i=H_{i+1}H_i^{-1}\ (i=1,2,3),\qquad
    A_4=W H_1 H_4^{-1},\qquad
    B_x^\square=\sum_{i=1}^4\operatorname{Im} A_i .           \tag{119}
\]
Each $A_i$ is the corresponding elementary holonomy conjugated by the boundary path to its starting midpoint. Their ordered product $A_4 A_3 A_2 A_1=W$ is known on the coarse grid. Their **sum** in (119) is a different quantity. For linear abelian curls it is exactly the flux through the boundary.

Take any real adjoint vector $v=(v_x)$ covariant at the coarse sites, measurable from $U^c$, with $\sum_x|v_x|^2=1$. Define the unit-modulus neutral reading
\[
           Z=\exp\left(i T_0\sum_x v_x\cdot B_x^\square\right),
                         \qquad T_0=1+t .                       \tag{120}
\]
Its real and imaginary parts can equally be treated as a two-component reading. For a fixed positive coupling the normalization in the exponent is fixed. We also give the dependence on a different amplitude below.

For a concrete slow choice take a real unit eigenvector $u$ at the bottom of (83) on $U^c$. Multiply by $a_x=1+\tfrac12\cos(2\pi x_1/N)$ and renormalize, giving $v$. This envelope keeps a nonconstant long wave also when the connection is abelian. One gauge-covariant measurable choice of $u$ uses the bottom eigenspace projection of a list of vectors supported at single sites, taking the first nonzero projection and normalizing. Use at each site the imaginary parts of two coarse plaquettes in planes 12 and 13 and their cross product. Almost surely they span color there, since the law is absolutely continuous with respect to Haar on the coarse links and the two plaquettes have private links. The exceptional set can be ignored in $L^2$. The projection is measurable, for instance by taking the limit of the matrix exponential after subtracting its bottom energy. The rule is covariant even at multiple eigenvalues. The ordering and the envelope need not preserve translations. This example is a spatially slow packet, whereas (95) has exact zero total momentum.

**Claim.** For a numerical $c>0$ independent of all sizes and $t$, and for any off-slice reading $G$,
\[
 \begin{split}
    & c\le \operatorname{Var}Z\le 1,\\
    &|\operatorname{Cov}(Z,G)|^2
       \le (1-c)\operatorname{Var}Z\,\operatorname{Var}G .
 \end{split}                                                   \tag{121}
\]
In particular in the time vacuum at $t>0$, the centered reading normalized by its standard deviation has at least $c/2$ of its spectral weight at lattice energies $a E\ge c/4$ (decreasing $c$ if necessary). This is a loss from a signal that exists with bounded amplitude and variance of order one.

### 29.2 Two private rotations force a loss, even with feedback from the grid

**Proof.** Freeze every link except the inward links in (119) at all coarse sites on the chosen slice. The variables in distinct squares are conditionally independent. Each in-plane plaquette lies in one square and the other plaquettes can meet inward links from only one such square since successive selected planes in direction 3 are two apart. The inward links are absent from the retained grid. Thus the vector $v$ can be chosen using **all** those grid variables. With the exterior fixed, the $H_i$ are just Haar changes of coordinates up to inversion of the oriented links. The conditional log density $l$ of the four rotations has first and second derivatives bounded by $C t$ by the six staples, and $\int |dl|^2\,d\nu\le C T_0$ by integration by parts. Here $\nu$ denotes the conditional law in this one square.

For an arbitrary unit $z$ put $f=z\cdot B_x^\square$. We show
\[
           1-|\nu e^{i\theta f}|^2
                   \ge c\,\frac{\theta^2}{T_0^2+\theta^2}
                                \quad(\theta\in\mathbb R).     \tag{122}
\]
First $|d f|\ge c_0/\sqrt{T_0}$ with probability at least $1/2$. To see this, fix $H_1,H_3,H_4$ and differentiate in $H_1$ in any one unit frame direction. As a function of $H_2$ the derivative has the form
\[
                 \langle h,H_2\rangle_{\mathbb R^4}+\alpha,
                                   \qquad |h|=1 .
\]
Indeed only $A_1$ contains both links, and the derivative of $H_1^{-1}$ is a unit quaternion, so multiplication by it is orthogonal. The other term comes from $A_4$. For a uniform bound even near the poles use **all three** frame derivatives in $H_1$. Their three coefficient vectors $h$ are orthonormal, since the three derivatives of $H_1^{-1}$ are orthonormal and multiplication by a unit imaginary $z$ and conjugation are isometries. At any $H_2$ some one of the three linear coordinates has absolute value at most $1/\sqrt3$. On this region its spherical derivative has norm bounded below. The probability that it lies within $\eta/\sqrt{T_0}$ of any prescribed value there is at most $C\eta$, by the one-coordinate strip argument of (86) with the conditional law of $H_2$, using $w=1$. The chart bound is uniform by orthogonal rotation on the three-sphere, and the derivative norm of the square root density is bounded by (75). A union over three choices and small enough $\eta$ proves the assertion. This argument retains a mixed derivative that disappears if the four fluxes are replaced by their linear sum in an abelian potential.

To pass from derivatives to oscillations use the real vector field
\[
             h_0=\frac{d f}{|d f|^2+T_0^{-1}}
\]
in the invariant frames, identifying vectors and covectors. We have $|h_0|\le C\sqrt{T_0}$, $|D h_0|\le C T_0$ since all second derivatives of $f$ are bounded. Its reversed divergence $\delta$ in $\nu$ satisfies $\|\delta h_0\|_2\le C T_0$ by the score bound. Moreover $0\le h_0\cdot d f\le1$ with mean at least $c_1>0$. With $g=e^{i\theta f}$, bilinear integration by parts gives
\[
    i\theta\,\nu[h_0\cdot d f]
           =\nu[(g-\nu g)\,\delta(\bar g h_0)] .
\]
The second factor has norm at most $C T_0+|\theta|$ by the product rule. Cauchy–Schwarz proves (122). This controls large angular excursions as well as small ones.

Use $\theta=T_0 |v_x|$ in (122) and multiply the conditional characteristic functions. The squared modulus of the full conditional mean of $Z$ is at most
\[
        \prod_x\left(1-\frac{c |v_x|^2}{1+|v_x|^2}\right)
                            \le e^{-c/2}.
\]
Thus the expected conditional variance is at least $1-e^{-c/2}$. The conditioning contains any off-slice $G$. The variance decomposition and Cauchy–Schwarz give (121) with a changed constant because $\operatorname{Var}Z\le1$. With amplitude $a_0$ in place of $T_0$ the loss in the squared conditional mean is at least $1-\exp[-c a_0^2/(T_0^2+a_0^2)]$. In particular no rescaling is needed on a compact interval of bare couplings.

In the vacuum (121) bounds the norm squared of the one-step prediction of the centered reading by $1-c$ times its variance. For its normalized spectral probability this says $\int (1-e^{-2a E})\,d\mu\ge c$. Below $c/4$ in lattice energy the integrand is at most $c/2$, proving the spectral assertion. The passage from periodic time to the vacuum is valid even for the measurable choice above. At fixed spatial size the bounded one- and two-slice functions integrate against densities converging in total variation, by the continuous bounded kernel and the rank-one limit of transfer powers. For example sandwich the operator-norm limit by one kernel on each side to obtain uniform kernel convergence by Cauchy–Schwarz. The conditional variance proof also allows observation noise applied independently after the exterior is fixed.

### 29.3 Is the chosen direction slow on the actual field?

**PROVED.** For the choice in §29.1,
\[
      \sup_{t\ge0}\mathbb E (v,K_{U^c}v)\longrightarrow 0
                    \quad (N\to\infty) .                      \tag{123}
\]
This is true in periodic time uniformly in its length at least four and in the vacuum. The claim is about lattice covariant differences. There is no assertion of an $O(N^{-2})$ rate at fixed bare coupling. In particular (123) does not imply covariant smoothness at fixed physical spacing after refinement.

Here is the proof. Multiplying a unit array by the indicated envelope and normalizing costs at most a constant times its previous energy plus $C/N^2$ by (83), because $1/2\le a_x\le3/2$ and neighboring values differ by at most $C/N$. It suffices to treat the lowest eigenvalue, which is bounded by 12. Fix a target $\epsilon>0$. In a sufficiently large but fixed cube of coarse side $l$, a sufficiently flat connection has a trial vector of energy below $\epsilon$. In the exactly flat case use a constant color in a parallel frame with scalar amplitude the product of the three first Dirichlet sine waves, zero outside. Its energy quotient is at most $3\pi^2/(l+1)^2$ by the discrete sine recurrence. For nearby connections use continuity. The boundary terms with one endpoint outside are independent of the outside links.

At bounded $t\le t_1$ each of a growing number of disjoint fine cubes can realize such a trial vector by putting all its interior links near the identity, with conditional probability bounded below by a positive constant depending only on $l,\epsilon,t_1$. Use the one-link estimate before (99) on the fixed number of links. Sequential conditioning bounds the probability that no cube succeeds by a geometric power tending to zero.

For unbounded $t$ we give a separate uniform argument. Write $S=\sum_p(1-\operatorname{Re}U_p)$ on the full four-torus, with $V_4$ vertices. For $t\ge1$ the unnormalized partition function $Z_0(t)=\int e^{-tS}$ satisfies
\[
          -\log Z_0(t)\le C V_4\log(2+t).
\]
Indeed restricting every link to a ball of radius $t^{-1/2}$ about one costs at most this much in log volume, and each plaquette then costs at most a constant in the exponent by the angle triangle inequality. The expectation of $S$ decreases with $t$ by the negative variance derivative, so $t\mathbb E S\le-\log Z_0(t)$. By translation invariance and nonnegativity every fixed plaquette has mean deficit at most $C\log(2+t)/t$. No equality between orientations is needed.

In a specified finite cube all plaquettes therefore approach the identity in probability as $t\to\infty$, uniformly in all larger periods. Flat plaquettes on a coordinate cube imply a parallel frame. To see this, transport from its lowest corner by monotone paths. All interchanges of adjacent different steps agree by flatness, and every forward edge can be appended to a monotone path. Compactness of the finite cube then ensures that sufficiently small deficits on its plaquettes give the preceding trial-vector bound for its coarse connections. Otherwise a convergent subsequence would have a flat limit violating continuity of the minimum Dirichlet quotient. Given any desired error probability take $t_1$ sufficiently large for this fixed cube, then use the bounded-$t$ estimate up to $t_1$. This proves (123).

### 29.4 Comparison using the same four elementary squares

**PROVED.** Take the spatial free photon of §24.4 on the fine torus of period $2N$. The coarse adjoint transport is identity, so its lowest unit vector is constant. Take the same envelope and replace each elementary imaginary part by the linear curl. Their sum is precisely the coarse curl of the two-bond sums of the potential along the four sides. It is important to check the high momenta introduced by sampling at every other vertex.

Use unitary Fourier normalization. Before multiplication by $T_0$ let the scalar in the exponent be $L_N$. For a fine frequency $k$ the two curl coefficients, up to signs, are
\[
       (e^{2ik_1}-1)(1+e^{ik_2}),\qquad
       (e^{2ik_2}-1)(1+e^{ik_1}).
\]
They kill the longitudinal mode with the corresponding incidence signs. The coarse envelope selects $2k=0$ or $2k=(\pm 2\pi/N,0,0)$ modulo $2\pi$. The first gives zero, and only the first coefficient above contributes on the others. In particular $k_2=0$ is required for a nonzero term. The normalized envelope's sum against each surviving Fourier wave, including the fine Fourier normalization, is a fixed nonzero constant in modulus. This follows from the two cosine coefficients $1/4$ and $\sum_x a_x^2=9N^3/8$ for $N\ge4$. The two modes $k=(\pm\pi/N,0,0)$ have squared curl coefficient of order $N^{-2}$ and $1/\sinh\omega$ of order $N$. Each other alias has squared coefficient at most $C/N^2$ and $1/\sinh\omega$ bounded, and there are only boundedly many aliases. Thus with $D_j=\mathbb E[L_N(0)L_N(j)]$,
\[
          D_0\asymp N^{-1},\qquad
          0\le D_0-D_1\le C N^{-2},\qquad
          D_N/D_0\longrightarrow e^{-\pi}.
\]
Use §24.4 for the time multiplier. For the phase (120) its own centered autocorrelation divided by its variance is
\[
          \frac{\exp(T_0^2 D_j)-1}{\exp(T_0^2 D_0)-1}
\]
by the Gaussian characteristic function. For $T_0=O(\log N)$ the one-step ratio tends to one, contradicting the uniform fractional loss (121). The ratio at $N$ steps tends to $e^{-\pi}$. The comparison uses the actual Fourier envelope and all aliases. Simply dropping every other magnetic square would not justify it.

**Scope.** Equation (121) uses the exact four-link blocks in the true law with the entire exterior fixed, the non-additivity in (119) and the composition on a single Wilson slice. The cell interactions and singular tube modifications described in §24.4 lack this combination, and the scalar models have no such mixed rotation. A local loss could still hold on the visible observables of a model with another slow sector. The comparison is with linear Maxwell theory. The calculation does not exclude all microscopic link noise mechanisms in compact abelian models. In (121) the estimate controls a fraction of the variance. The conditional expectation left after integrating the inward links could still carry the whole late response.

## 30. A bounded reading at the scale of the photon

**PROVED on paper, main comparison.** In (120) use the same slow $v$ but replace $T_0$ by $\sqrt N$ in both theories. This is the normalization at which the linear photon gives a finite nonzero variance by §29.4. Denote the resulting unit complex number by $Z_N$ and the exterior of the inward links by $\mathcal O$. For SU(2), uniformly at $0<t\le A\log N$ and all sufficiently large $N$,
\[
 \begin{split}
      &\mathbb E|\mathbb E[Z_N\mid\mathcal O]|^2
                           \le C e^{-c(\log N)^{2/9}},\\
      &1-C e^{-c(\log N)^{2/9}}\le\operatorname{Var} Z_N\le1,\\
      &\boxed{\displaystyle
        \frac{\|\mathbf1_{[0,E]}(H_{\rm ph})
                         (Z_N-\mathbb E Z_N)\psi\|^2}
             {\operatorname{Var} Z_N}
                       \le C e^{2aE-c(\log N)^{2/9}}.}
 \end{split}                                                   \tag{124}
\]
As before, the first two claims hold also in periodic time. The physical interpretation uses the vacuum. In contrast to (95), **no exponentially rare normalization** is involved. At spacing $a=1/N$ the slice has fixed physical size. The two real components of $Z_N$ are jointly bounded by one at every cutoff. The mechanism uses the nonlinear dependence on the four interior rotations at each site. The reading's dominant fluctuations are at the cutoff. The proof does not show that this bare flux defines a continuum field.

### 30.1 A tail for spatial variation, uniform in the coupling

**PROVED.** Put $l=\lfloor(\log N)^{1/9}\rfloor$. In the geometry of §29,
\[
  \mathbb P\left((v,K_{U^c}v)>C/l^2\right)
                  \le C e^{-c l^2}\qquad(0\le t<\infty).       \tag{125}
\]
We supply the large-$t$ tail needed to improve (123). The argument also explains why positivity in all four directions can be useful here without a claim of a mass gap.

Write $s_p=1-\operatorname{Re} U_p$ as in §29.3. We first show
\[
            \mathbb E \exp(t s_p/2)\le (2+t)^C .              \tag{126}
\]
In any one coordinate of period $m$ view the lattice as a chain of slices in that direction. A mark consisting of reducing from $t$ to $t/2$ the coefficients on a specified set of same-orientation faces, at one position in this coordinate, changes one factor in a trace of $m$ positive transfers. For faces along the coordinate it changes one convolution step, including the scalar normalizations. It preserves positivity because the individual convolution coefficients are positive by (108) and the product commutes with gauge projection by left and right invariance of each copy. For faces transverse to the coordinate it inserts a positive multiplication $D$ at a slice. In this case put $B=\mathcal T^{1/2}D\mathcal T^{1/2}$, and for a changed step put $B$ equal to that step's symmetric transfer. Keep the scalar plaquette constants in the transfer at their actual values. In both cases the modified partition function is $\operatorname{Tr}(B\mathcal T^{m-1})$ and on repeating the change at every position it is $\operatorname{Tr} B^m$ by cyclicity. The kernels are bounded on compact products and the powers used in the traces are summable. For a multiplication insertion one can also use the positive trace-class convolution, by (108) at fixed volume.

In an eigenbasis of $\mathcal T$, scalar Hölder and
$\langle e,B e\rangle^m\le\langle e,B^m e\rangle$ for unit $e$ bound the ratio to the original partition function by
$\big(\operatorname{Tr}B^m/\operatorname{Tr}\mathcal T^m\big)^{1/m}$.
Disseminate the one face along each coordinate successively. At each stage the enlarged set is still at one position for the next coordinate. The final ratio, with all faces of that orientation weakened, is at most $1/Z_0(t)$ because each remaining action cost is nonnegative. The original single-face ratio is at most its $1/V_4$ power. The partition bound of §29.3 gives (126), with bounded $t$ also immediate. This proof works with arbitrary periods at least four.

For $t\le c_0\log N/l^3$, try at least $c(N/l)^3$ disjoint fine cubes of side $2l+O(1)$. The conditional chance that all their individual internal links in any one cube are within $1/l$ of the identity is at least
\[
             \exp[-C l^3(t+\log(2l))]\ge N^{-1}
\]
for small fixed $c_0$ and large $N$. As in §29.3 the probability that all cubes miss is at most $\exp[-c N^2/l^3]$. In a successful cube the same sine trial costs at most $C/l^2$ since each two-link transport is within $C/l$ of identity.

For $t>c_0\log N/l^3$ we have $t\ge c_0 l^6$. In a specified fine spatial cube of the same size, the probability that any spatial plaquette has $s_p>l^{-4}$ is bounded by
$C l^3 (2+t)^C\exp(-t/(2l^4))\le C' e^{-c l^2}$
by (126). In the other case choose frames by coordinate-ordered monotone paths from one corner. To compare with the frame at a neighbor, append that step and exchange it past at most $C l$ other steps. Each adjacent exchange changes the product by a conjugate or inverse of a plaquette within $C/l^2$ of identity, by the deficit bound. Hence in these frames the fine links and two-link products differ from identity by at most $C/l$. The trial and envelope estimates prove (125). In both cases this also bounds the lowest eigenvalue without the envelope.

### 30.2 Many rotations contribute

**PROVED.** For the scalar array $w_x=|v_x|$ the ordinary difference energy is at most $(v,K_{U^c}v)$ by the reverse triangle inequality. On a three-torus,
\[
        \|v\|_\infty^2\le C\big(N^{-3}+(v,K_{U^c}v)\big).       \tag{127}
\]
Indeed the mean of $w$ is at most $N^{-3/2}$. Apply Cauchy–Schwarz in unitary Fourier coordinates to the nonzero frequencies with weights $h(k)$ of §24.4. The other squared factor $N^{-3}\sum_{k\ne0}1/h(k)$ is bounded by a constant, using $h(k)\ge c|n|^2/N^2$ and at most $C j^2$ representatives with $j\le |n|<j+1$. This proves (127).

In (122) use $\theta=\sqrt N\, |v_x|$. Conditional independence gives a squared mean at most
\[
     \exp\left(-c\sum_x
                    \frac{|v_x|^2}{T_0^2/N+|v_x|^2}\right)
              \le \exp\left(\frac{-c}{T_0^2/N+\|v\|_\infty^2}\right).
\]
Equations (125)–(127) now prove the first line of (124), since $T_0^2/N=o(l^{-2})$. The same estimate holds for every nonzero integer harmonic $Z_N^k$, uniformly in $k$, since the fraction only increases with $|k|$. The mean bound gives the variance claim, and also implies that the two real components each have limiting variance $1/2$ by the second harmonic. Thus one can use just the cosine, a real neutral observable, with changed constants. Conditional expectation onto the next spatial slice is a further orthogonal projection. Its centered squared norm is the two-step transfer correlation, which bounds the low-energy share as in (82), now with $e^{2a E}$. This proves (124).

More generally every fixed continuous function on the circle with zero Haar mean has prediction tending to zero in $L^2$ by trigonometric polynomial approximation and the harmonic estimate. In particular the limiting one-slice phase is uniform. The result allows arbitrarily complicated feedback through the coarse connection, including a sign convention for the mode, since all of it was fixed before (122).

### 30.3 Photon and limits of the comparison

**PROVED.** In §29.4 we have $N D_0\to d>0$ by the two low modes and the negligible other aliases. With the present amplitude the complex variance tends to $1-e^{-d}$. The normalized correlations at one and $N$ steps tend respectively to
\[
                  1,\qquad
            \frac{e^{d e^{-\pi}}-1}{e^d-1}>0 .
\]
For the centered cosine replace $\exp(x)-1$ by $\cosh(x)-1$ in the numerator and denominator by the same Gaussian calculation. At $a=1/N$ this forces a positive fraction at bounded physical energy. Indeed the correlation at $N$ steps is at most the fraction through $E$ plus $e^{-E}$, so take $E$ large and fixed. The Wilson fraction in (124) tends to zero. For the photon we have used the linear curl, including the exact cancellation at the interior links, and the trivial adjoint action. This comparison would not follow from ordinary zero total momentum alone.

**ARGUED.** There are two different losses here. In (95) the normalization is supported by rare fields. In (120) and (124) the independent conditional variation takes place on ordinary fields and the normalized reading stays bounded. Both exclude preservation of a photon-like signal by their particular measurement. Neither establishes a lower bound on the support of the full physical Hamiltonian. A very small projection onto a slow state can govern the late ratios, as the finite interval of §28 already cautions.

## 31. The unwrapped flux and simultaneous long waves

**PROVED on paper.** The conclusion does not depend on confusing a large real flux with its value modulo $2\pi$. Set
\[
           X_N(v)=\sqrt N\sum_x v_x\cdot B_x^\square .
\]
Keep the geometry and coupling interval of (124), $l=\lfloor(\log N)^{1/9}\rfloor$. Except on a grid event of probability at most $C e^{-c N^2}$, the conditional distribution of this **real** variable given $\mathcal O$ has density at most $C T_0/\sqrt N$. In particular, for every exterior predictor $D$ and every $h\ge0$,
\[
       \mathbb P\{|X_N(v)-D|\le h\}
                   \le C e^{-c N^2}+ C h T_0/\sqrt N .          \tag{128}
\]
This includes arbitrary additive corrections computed from the full coarse connection or from all other times. In the photon comparison $X_N(v)$ is already known from coarse links and has variance tending to $d$. In the Wilson law (128) rules out tightness on the real line after any such additive correction on this scale. Multiplicative renormalization or a different definition of the field is a separate question.

There is also a joint version of (124). On the good grid one may take $r\le c_8 l^3$ orthonormal long waves $v_1,\ldots,v_r$ as specified below. Their joint phases given $\mathcal O$ have density relative to product uniform circle measure differing from one in supremum norm by at most
\[
                            C e^{-c (\log N)^{4/3}} .           \tag{129}
\]
In particular the right sides for the squared prediction error from uniformity and for the spectral weight in (124) can use $(\log N)^{4/3}$ in place of $(\log N)^{2/9}$ with changed constants. These conclusions use the true four-rotation distribution even for very high harmonics.

### 31.1 Many small spatial eigenvalues with a stronger probability bound

**PROVED.** Except with probability at most $C e^{-c N^2}$, the spatial operator $K_{U^c}$ has at least $l^3$ eigenvalues at most $C_0/l^2$ for a fixed $C_0$. For the lower-$t$ part of §30.1 use cubes separated by at least two coarse steps, retaining at least $c(N/l)^3$ trials. To obtain the stated exponent, strengthen the lower bound $N^{-1}$ there to $N^{-1/2}$ by taking $c_0$ smaller. For any list of $m$ trials the chance of no success is at most $\exp(-m/\sqrt N)$ by the same conditioning. Split the trials into $l^3$ lists of comparable size. The union bound for a failing list gives the claim since $N^{5/2}/l^6$ dominates $N^2$.

For $t>c_0\log N/l^3$ let $S_{\rm sl}$ sum the deficits of **all spatial plaquettes in the slice**. Apply the trace estimate in §30.1 only in time, now simultaneously marking the entire spatial slice. It gives
\[
                 \mathbb E e^{t S_{\rm sl}/2}
                              \le \exp(C N^3\log(2+t)).
\]
Consider the same separated cubes and denote the total spatial deficit internal to one by $S_C$. If $S_C\le l^{-2}$, use the coordinate frames of §30.1. For any forward fine edge in direction $i$ the squared deviation of the framed link from the identity is at most $C l$ times the sum of the deficits exchanged along its path. Each exchanged face has its lower $i$ coordinate equal to the starting $i$ coordinate of the tested edge. In a fixed direction this permits at most $C l^2$ edges for any one face. A given appended step crosses each such face at most once. Consequently the **sum** of the squared link deviations inside the cube is at most $C l^3 S_C$, and the same bound holds for the two-link transports by the triangle inequality. The squared sup norm of the normalized Dirichlet sine trial is at most $C/l^3$, from the one-dimensional sine square sums. Its quotient is at most $C(l^{-2}+S_C)$. This saves a power compared with requiring every individual face to pass a maximum test.

If fewer than half the cubes qualify, $S_{\rm sl}\ge c N^3/l^5$. The probability is at most $\exp(C N^3\log(2+t)-c t N^3/l^5)$, at most $e^{-c'N^3}$ for large $N$ uniformly in $t\ge c_0 l^6$. The ratio $t/\log(2+t)$ is increasing. In either range the successful trial vectors have disjoint supports with no edge between them. Every linear combination satisfies the same quotient bound. The finite-dimensional variational principle proves the assertion.

Define the good grid by this eigenvalue count, which is measurable from $U^c$ alone. Let $V$ be the spectral space through $C_0/l^2$. For every unit vector $u$ in $V$,
\[
                            \|u\|_\infty^2\le C/l^3.             \tag{130}
\]
In fact $u=e^{-l^2 K_{U^c}} w$ with $\|w\|\le e^{C_0}$. Expand the exponential as $e^{-6l^2}$ times the exponential series of the adjacency transports. The pointwise norm is dominated by ordinary spatial heat acting on $|w|$. The squared norm of a row of that heat kernel is
$N^{-3}\sum_k e^{-2l^2 h(k)}\le C/l^3$
by the sine bound of (127) and comparison of each one-dimensional Gaussian sum with its integral. This proves (130) without a cost for the number of modes. It also holds on the whole space $a V$ obtained by multiplying by the envelope of §29.1, since the envelope is between $1/2$ and $3/2$.

Take any real orthonormal list from $aV$ on this event, chosen using the coarse links. The list can start with the specified $v$ of §29.1, with other vectors obtained by projecting the same generating list and orthogonalizing. One may complete it arbitrarily in the full space on the exceptional event, keeping the first vector. This gives the asserted number of directions. All unit combinations have energy at most $C/l^2$ and satisfy (130) on the good grid.

### 31.2 A high-frequency estimate in the same conditional law

**PROVED.** Uniformly in the exterior and the unit $z$ of (122) there is $c_9>0$ such that
\[
          |\nu e^{i\theta f}|
                       \le (1+\theta^2/T_0^2)^{-c_9}.          \tag{131}
\]
The strip proof in §29.2 gave $\nu\{|d f|\le y/\sqrt{T_0}\}\le C y$ for all $y>0$. In the vector field there replace $T_0^{-1}$ in the denominator by $\eta^2/T_0$ with $0<\eta\le1$. Its divergence has norm at most $C T_0/\eta^2$ by the same derivative calculation. The mean deficit of its pairing with $d f$ from one is at most $C\eta$. Indeed integrate first on $|d f|\sqrt{T_0}\le\eta$, and then on the intervals $[2^j\eta,2^{j+1}\eta]$ using $2^{-2j}$ times the strip bound. Direct integration by parts on $e^{i\theta f}$ therefore gives
\[
       |\nu e^{i\theta f}|\le C\eta+C T_0/(|\theta|\eta^2).
\]
For $|\theta|\ge T_0$ take $\eta=(T_0/|\theta|)^{1/3}$. For sufficiently large $|\theta|/T_0$ this yields (131) with a small exponent. On the remaining bounded interval use (122), since $x/(1+x)$ dominates a fixed multiple of $\log(1+x)$ on each bounded nonnegative interval.

### 31.3 Real density and all harmonics

**PROVED.** For the list above and $\xi\in\mathbb R^r$ take the characteristic function in direction $\xi$. On the good grid apply (131) to the unit combination $v'=\sum_j \xi_j v_j/|\xi|$ for $\xi\ne0$. Put $m=C/l^3$ from (130). Concavity of $\log(1+u x)$ on $[0,m]$ bounds it below by $x\log(1+u m)/m$. Summing over the sites gives
\[
  \left|\mathbb E\left[e^{i\sum_j \xi_j X_N(v_j)}
                                      \mid\mathcal O\right]\right|
          \le (1+m N|\xi|^2/T_0^2)^{-c_9/m}.                  \tag{132}
\]
For one reading integrate the right side over the real line. After the change of variables $y=\sqrt{mN}\xi/T_0$ the integral in $y$ is at most $C\sqrt m$. Use $\log(1+y^2)\ge y^2/2$ up to one and $1+y^2\ge2|y|$ beyond it. Fourier inversion gives the claimed density bound (or convolve first with a narrow Gaussian and pass to the limit in intervals). This proves (128).

For the torus of phases sum (132) over nonzero integer vectors. Set $P=c_9/m$ and $L=mN/T_0^2\ge N^{1/2}$ for large $N$. In the shell $|\xi|_\infty=k\ge1$ use the upper bound $(3k)^r$ on the count and $(L k^2)^{-P}$ on each value. With $c_8$ sufficiently small, $r\le P$, so the sum is at most $C 3^r L^{-P}\le C e^{-c(\log N)^{4/3}}$. The absolutely convergent Fourier series has the required density, by uniqueness on trigonometric polynomials. This proves (129). The exceptional grid event has probability at most $C e^{-c N^2}$, so the improved prediction and spectral bounds follow for the bounded phase and its two components. The same argument bounds the prediction of any uniformly bounded, product-Haar-centered function of the chosen phases, even if that function is chosen using the coarse grid. A lower bound on its Haar variance is needed to pass to a normalized statement.

## 32. Waves across the full physical box

**PROVED on paper.** There is a simpler and stronger estimate if the wavelength is prescribed for a neutral scalar. It needs no spatial eigenvalue estimate. In the SU(2) geometry of §29 choose unit color axes $n_x$ by **any** gauge-covariant rule on the entire coarse grid. Form the gauge-invariant scalar
\[
                       b_x=n_x\cdot B_x^\square .
\]
For example first run spatial Wilson flow on the **coarse** connection for time $\alpha N^2$ in coarse lattice units, $\alpha>0$ fixed, and take the unit direction of the imaginary part of its 12 plaquette at each site. This prescription is translation covariant on the coarse grid. At each finite size the coarse link law is absolutely continuous, the smooth flow is invertible and the zero imaginary parts have Haar probability zero. These directions are well defined almost surely. This example allows a physical flow time for **selecting the measuring axes only**. All four elementary magnetic readings are still taken on the original fine field.

Let $a_1,\ldots,a_r$ be any real orthonormal spatial Fourier waves on the $N^3$ grid, using real sine and cosine representatives or the constant wave. Use waves with $|a_j(x)|\le\sqrt{2/N^3}$, and put
\[
         X_j=\sqrt N\sum_x a_j(x)b_x,\qquad Z_j=e^{i X_j}.
\]
For $0<t\le A\log N$ one may take up to $c_{10} N^{3/2}$ such waves simultaneously. With **every exterior fixed** for which the axes are defined,
\[
  \boxed{\displaystyle
   \left\|\frac{d\,\operatorname{Law}((Z_j)_{1\le j\le r}
                       \mid\mathcal O)}{d\,\mathrm{Haar}}-1\right\|_\infty
                   \le C\exp[-c N/(1+t)^2].}                  \tag{133}
\]
Each real $X_j$ also has conditional density bounded by $C(1+t)/\sqrt N$. In particular these statements have no rare grid exception. For a single $j$ the physical low-energy share in (124) is at most
\[
                         C e^{\,2aE-c N/(1+t)^2}.              \tag{134}
\]
This follows also for the real sine and cosine readings. In the joint version any function of the phases with uniform-circle-product mean zero and norm one has conditional mean at most the right side of (133) and conditional second moment within that bound of one, by integration against the density. Thus (134) holds for this entire subspace after centering in the Wilson law. There is no requirement of polynomial degree or bounded amplitude on the functions of the phases. The conditional assertions apply also for axes chosen with additional parameters known in the exterior. The physical claim uses axes on a single spatial slice.

**Proof.** For $v_j(x)=a_j(x)n_x$ the squared pointwise norm of every unit combination is at most $m=2r/N^3$ by Cauchy–Schwarz. Equation (132) holds with this $m$ for all exteriors by its proof. The real density estimate follows as before. For the Fourier sum put $P=c_9/m$, $L=m N/T_0^2$. We have $P L=c_9 N/T_0^2$, and $P\ge4r$ for sufficiently small $c_{10}$. In the range $L|k|^2\le1$ each nonzero integer vector contributes at most $e^{-P L |k|^2/2}$. The sum is bounded by $(1+C e^{-PL/2})^r-1\le C e^{-PL/4}$ for large $N$, by the one-dimensional geometric tail and $r\le N^{3/2}$. In the other range use shells
$2^j\le\sqrt L |k|<2^{j+1}$, $j\ge0$.
The multiplier is at most $(1+4^j)^{-P}$. Counting points by a containing cube would cost a growing logarithm in the exponent per coordinate when $r$ is as large as $c_{10} N^{3/2}$. Use the following ball count instead.

For radius $D$ in $\mathbb R^r$ disjoint unit cubes give at most
$(C(1+D/\sqrt r))^r$ lattice points. Enclose the cubes in a ball enlarged by $\sqrt r/2$ and bound the volume of the unit ball by $(C/\sqrt r)^r$ by integrating $e^{-r|x|^2}$. Thus the shell cost is at most
\[
              2^{jr}\big(C(1+1/\sqrt{Lr})\big)^r .
\]
Now $1/\sqrt{Lr}=T_0 N/(\sqrt2 r)$. For $r\le N^{5/4}$, $r/P\le C N^{-1/2}$ absorbs even $C\log N$. For $N^{5/4}<r\le c_{10} N^{3/2}$ the expression inside the parentheses is bounded absolutely, and $r/P$ can be made sufficiently small. Hence the parenthesis to power $r$ costs at most $2^{P/2}$. Using $1+4^j\ge2^{j+1}$ and summing gives $C 2^{-P/2}$. Since $P\ge c N^{3/2}$, the first range dominates the resulting upper bound. Absolute Fourier inversion proves (133).

**Photon control.** Take just the real cosine through one period along direction 1, with the abelian direction $n_x=1$. The calculation in §29.4 is unchanged except for the constant amplitude of the two surviving Fourier coefficients. Thus the conclusions of §30.3 hold with another strictly positive $d$. The scalar wavelength is the whole box. No claim is made that the selected nonabelian axes are parallel in the original connection. For such a claim one must use a transport estimate such as (125).

### Continuing the physical calculation

**FAILED / first unproved step.** For (95) the loss bound is sharp in the exponent through logarithmically many steps, while (134) reaches arbitrary later times as an upper bound for a different class of measurements. Neither result controls the spectrum seen by a neutral reading whose signal survives refinement. In particular (134) applies to a phase or functions of phases, and (128) to the resolution attainable on the real line. They do not bound the correlation of the real flux divided by its own standard deviation. A growing random conditional mean could dominate that variance.

**ARGUED, next calculation.** In (119) set $D_x=B_x^\square-\operatorname{Im}W_x$. This difference is lost by linear abelian integration. In the Wilson law the term $\operatorname{Im}W_x$ is known on the coarse grid, so subtracting it leaves (128), (132) and (133) unchanged up to the known translation. For the unwrapped disturbance the next quantity to evaluate is
\[
        \mathbb E\left|\sum_x a(x)n_x\cdot
                  \big(\mathbb E[D_x\mid\mathcal O]
                            -\mathbb E[D_x\mid U^c]\big)\right|^2 .
\]
First compare it with the sum of the conditional variances from the inward links, for one Fourier wave and an axis selected on a coarser grid. The four-link calculation controls the latter. The former contains the simultaneous dependence on both neighboring time slices. A useful next attack is to condition on the fine boundary paths also and vary the two temporal staples, keeping the antisymmetric commutator in the four-face product before taking absolute values. The subsequent task is to control the surviving coarse conditional mean across scales. Neither quantity has been assigned a decay rate here. This is a reason to continue the job.

## 33. Making the time and diagonal reflections coexist

**ARGUED, change of attack.** For the variance question in §32 I will constrain the *whole* predicted part by its correlations, without estimating the two terms of its conditional mean separately. A spatially odd reading has a negative spatial correlation in a coordinate direction. If one can fold a pair separated in time through a diagonal, the magnitude of that negative correlation can pay for positive time correlations. This gives a time sum, including times arbitrarily far from the source. It will work even for a nonlocal plane of the field. A second step uses the actual local curvature law to compare this sum to the variance of one long real wave.

**FAILED geometry.** On an ordinary equal-sided torus the diagonal through the origin has a nonseparating fixed set. On the parallel cut a half-period away the reflection can act by a translation within the cut. Treating the second boundary as pointwise fixed in a reflection proof would be an error. Nor will I presume the uniqueness of an infinite-volume state.

**PROVED, state construction.** For each $0<t<\infty$ there exists a translation-invariant SU(2) Wilson Gibbs state on $\mathbb Z^4$ with the following properties. Label the coordinates $(u,x,y,z)$, with time $u$. The log weight per plaquette is $t\operatorname{Re}U_p$. There is reflection invariance and reflection positivity in all coordinate site planes, and in the diagonals $u\pm x=j$ for every integer $j$. There is also time reflection positivity about half-integers on gauge-invariant functions. This is one state for all readings used below, with no limit involving their separation in its construction. One can keep $y,z$ periodic of any even periods at least four instead. In the fully infinite case the construction singles out the pair $(u,x)$. I do not claim full hypercubic invariance or equality with any particular periodic limit.

### 33.1 Removing the boundary in two directions

**Proof.** Keep $y,z$ periodic for now. On the remaining infinite two-dimensional lattice penalize a face $p$ by assigning it coupling
\[
 b_p=t f_L(w_p),\qquad
 f_L(w)=
 \begin{cases}
  1 & |w|\le 1,\\
  1-\log |w|/\log L & 1< |w|< L,\\
  0 & |w|\ge L ,
 \end{cases}                                                    \tag{135}
\]
where $w_p$ is the $(u,x)$ projection of the face center. Use product probability Haar for all links including the free exterior. There are finitely many nonzero couplings. On every translate of the unit square lattice occurring here,
\[
                  \sum_w|\Delta_2 f_L(w)|\le C/\log L .
\]
Indeed in the fixed inner disk of radius three all differences are $O(1/\log L)$. Within distance two of the outer circle they are $O(1/(L\log L))$, at $O(L)$ points by disjoint unit squares. Elsewhere inside, the two continuous second derivatives sum to zero. Taylor expansion of the two symmetric second differences leaves an error bounded by $C |w|^{-4}/\log L$, since all fourth derivatives of $\log |w|$ have that decay before dividing by $\log L$. Summation in unit annuli proves the claim. The cancellation is in the **sum over the two directions before the absolute value**.

Let $P$ denote the law and $P_e$ its integer translate by a unit step in this pair of directions. The normalizers agree. For the relative entropy $D$ one has
\[
 0\le \sum_{e=\pm\hat u,\pm\hat x}D(P\Vert P_e)
    =-\sum_p t\,\mathbb E_P[\operatorname{Re}U_p]\Delta_2 f_L(w_p)
    \le C\,t\,|\Lambda_{yz}|/\log L .                            \tag{136}
\]
Here $\Lambda_{yz}$ is the transverse torus. Each entropy is nonnegative by Jensen. Each translate is thus close in total variation. For densities $p,q$, Jensen gives $\int\sqrt{pq}\ge e^{-D(p\Vert q)/2}$ and Cauchy–Schwarz on $(\sqrt p-\sqrt q)(\sqrt p+\sqrt q)$ gives the assertion. This proof has no assumption on how the fields respond to an exterior perturbation.

Take a subsequential weak limit by compactness of the countable product of compact link spaces. It is translation invariant by (136), and gauge invariant. On every finite set of links the conditional expectation operator integrating those links against their incident plaquettes converges on continuous cylinder functions uniformly in the other links, by uniform convergence of the finitely many coefficients and positivity of the normalizers. Passing its integral identity against any continuous exterior cylinder function to the limit proves the exact homogeneous Gibbs specification, by approximation and the measure uniqueness on cylinder sets. After the first limit, take the transverse periods to infinity by another subsequence, using local marginals. The same conditional identity holds once the neighborhood embeds, and the symmetries and positivity below pass as well. The factor $|\Lambda_{yz}|$ in (136) is harmless in this order.

### 33.2 Positivity and the time Hilbert space

**PROVED.** Write $\theta$ for a geometric reflection acting on functions by pullback with oriented links inverted when necessary. Positivity means $\mathbb E[\overline{\theta F} F]\ge0$ for functions of links in the closed positive half, with the stated gauge restriction for half-integers. For coordinate site planes through zero the halves in (135) factor given the links in the plane, yielding an averaged absolute square. In a periodic transverse direction take both fixed site planes. For the diagonal $u=x$, links have both endpoints on one closed side. A plaquette meeting both open sides must be a $ux$ face. Its two diagonal vertices on the plane are joined by the two paths around it with products $A$ and $\theta A$, oriented from the same endpoint. Its weight is
\[
           \exp(b_p\, A\cdot\theta A)
        =\sum_{k\ge0}\frac{b_p^k}{k!}
                  \langle A^{\otimes k},(\theta A)^{\otimes k}\rangle ,
\]
in real quaternion coordinates. Expand all such weights, absolutely at each finite $L$. The remaining weights are reflected pairs or on the plane. Integrate separately on the two sides given plane links to obtain a sum of nonnegative multiples of absolute squares. This also treats $u=-x$ by an axis reflection. The symmetries of (135) suffice. Integer translations in the limit give all the translated planes.

For the plane $u=1/2$ take the normalized geometric mean of the densities of $P$ and $P_{\hat u}$. It has the arithmetic mean couplings, is reflection symmetric about that plane and is still close to $P$ in total variation by the affinity estimate after (136) and Cauchy–Schwarz. Set the crossing time links to one by a change of gauge on the upper half. More explicitly, condition on those links and multiply at their upper endpoints by the group elements that make them one, changing all incident half links accordingly. Product Haar is unchanged and gauge-invariant half readings are unchanged. The crossing plaquettes now have the same dot-product kernel on their two spatial links. The preceding expansion proves positivity. The limit therefore has both kinds of time positivity. All statements pass first on continuous local functions. Extension to square-integrable local readings follows by density and ordinary Cauchy–Schwarz, averaging approximants over vertex gauges if needed.

Use invariant functions supported on $u\ge0$, with inner product $\mathbb E[\overline{\theta_0 F}\,G]$ for reflection at zero. Quotient out null vectors and complete. Forward unit translation $P_1$ is symmetric by translation invariance, and positive by the half-plane argument. It is contractive. Indeed $h_n=\|P_1^n F\|_{\rm refl}^2$ is bounded by the ordinary second moment and $h_n^2\le h_{n-1}h_{n+1}$ by symmetry and Cauchy–Schwarz for $n\ge1$. A strict increase would force unbounded growth, and $h_0=0$ forces $h_1=0$. Thus the translation descends and extends to a positive self-adjoint contraction. For a time-zero reading $F$ its squared norm equals $\mathbb E|F|^2$ and
\[
       G_F(j)=\mathbb E[\overline F\,\tau_{j\hat u}F]
              =\int_{[0,1]}\lambda^j\,d\sigma_F(\lambda).       \tag{137}
\]
Here $\tau_v$ translates a reading to $v$ and $\sigma_F$ is its spectral measure for $P_1$. Use $aE=-\log\lambda$ with a possible zero eigenvalue assigned infinite energy. No assumption of a simple vacuum, injectivity or a continuum limit is involved.

## 34. A time sum from a negative spatial correlation

**PROVED on paper.** In the state of §33 let $F$ be any square-integrable gauge-invariant time-zero reading in $-r\le x\le r$, $r\ge1$ integral, odd under $x\mapsto-x$. There is **no restriction** on the size, variation or order of the reading in the transverse plane. It has mean zero. Put $V_F=\mathbb E|F|^2$. Then
\[
 \boxed{\quad
   \sum_{n\ge1}G_F(2rn)\le 3 V_F,\qquad
   \sum_{j\in\mathbb Z}G_F(j)\le 14r V_F .\quad}                \tag{138}
\]
Use stationary extension to negative times. In particular
\[
     \sigma_F\{aE\le s\}\le 3(e^{2rs}-1)V_F,\qquad
     G_F(j)\le\frac{6r}{j}V_F\quad (j\ge1).                    \tag{139}
\]
There is no coefficient growing with $t$ or the transverse area. For instance, $ar$ can stay fixed and the reading can change completely with refinement, including smoothing within the slab. Its variance can be divided out on both sides *before* taking any limit.

### 34.1 Two cuts

**Proof.** Abbreviate $d=2rn$ for $n\ge1$ and set
\[
      A_n=G_F(d),\qquad B_n=-\mathbb E[\overline F\,\tau_{d\hat x}F].
\]
Spatial reflection through $x=d/2$ and odd parity give $B_n\ge0$. The square of the norm of the sum of $m$ successive translates at spacing $2r$, divided by $m$, gives $V_F-2\sum_{1\le n<m}(1-n/m)B_n\ge0$. Thus $\sum_{n\ge1}B_n\le V_F/2$. This applies also to complex $F$.

The useful inequality is
\[
                          A_{2n}\le\sqrt{A_n B_n}.              \tag{140}
\]
Fold the pair at $(u,x)=(0,0),(2d,0)$ through the diagonal $u-x=d$. The supports are on opposite sides. Reflection Cauchy–Schwarz bounds the absolute correlation by the geometric mean of two self-pairings, each with the diagonal image of one insertion. The reflected centers are $(d,-d)$ and $(d,d)$. Each image has time support in $[d-r,d+r]$, and is **odd in time about its own center**. In the first self-pairing use ordinary time reflection Cauchy–Schwarz about $u=d/2$. This separates the supports since $d\ge2r$. The original half has reflected square $A_n$. The image half has reflected square $B_n$, because the diagonal conjugates this time reflection to a spatial one at displacement $d$ between centers and the insertion changes sign. In the second self-pairing use $u=3d/2$ with the same result. This proves (140), including when supports touch the reflecting plane. It uses neither a rotational interpolation nor a sign for an off-axis two-point function.

Set $A_0=V_F$ and $S_m=\sum_{n=1}^m A_n$. By (137) the sequence is nonnegative, decreasing and convex. Bounding each odd term by the average of its even neighbors yields
\[
 S_{2m}\le V_F/2+2\sum_{n=1}^m A_{2n}
          \le V_F/2+\sqrt{2V_F S_{2m}} .
\]
For $V_F>0$ the upper root for $S_{2m}/V_F$ is $(3+2\sqrt2)/2<3$. For $V_F=0$ the assertion is immediate. Send $m$ to infinity. Convexity on each interval of $2r$ time steps bounds the full two-sided sum by $2r(V_F+2\sum_{n\ge1}A_n)\le14r V_F$. By (137) the first sum in (138) integrates
\[
                 \frac{\lambda^{2r}}{1-\lambda^{2r}}
                    =\frac1{e^{2raE}-1}.
\]
This gives the first part of (139), including no atom at zero energy. For $j\ge2r$, put $q=j/(2r)$, $v=\lambda^{2r}$. Since $v^{q-1}(1-v)\le1/q$ by integration of $w^{q-1}$ on $[v,1]$, the same integral bounds $G_F(j)$ by $3V_F/q$. For $j<2r$ use $G_F(j)\le V_F$.

### 34.2 Spreading the reading and retaining the time sum

**PROVED.** Let $D$ be any of the spatial coordinates. For any finite family $H_i$ supported in $|D|\le r_D$ and odd there, with arbitrary dependence on every other coordinate, one has
\[
       \left\|\sum_i\tau_{2r_D i\hat D}H_i\right\|_2^2
                             \le2\sum_i\|H_i\|_2^2 .            \tag{141}
\]
Here take infinite directions and use ordinary probability norms. For $k\ge1$ the forms $B_k(H,J)=-\mathbb E[\overline H\,\tau_{2r_D k\hat D}J]$ are positive semidefinite by reflection. Their sum on equal arguments is bounded by half the squared norm as above. Each cross term between indices $i,i+k$ costs at most $B_k(H_i,H_i)+B_k(H_{i+k},H_{i+k})$ including its conjugate. Sum to get (141). No hypothesis on signs of the coefficients is required.

In the all-infinite state let $F_i$ be time-zero readings supported within half-widths $r_x=r,r_y,r_z$ and odd separately in those three coordinates, with $i\in\mathbb Z^3$ in a finite list. They need not be translates of the same function. Set $p_i=(2r i_x,2r_y i_y,2r_z i_z)$ in space and $Y=\sum_i\tau_{p_i}F_i$. Then
\[
   \boxed{\displaystyle \sum_{j\in\mathbb Z} G_Y(j)
                       \le 112 r\sum_i\|F_i\|_2^2 .}            \tag{142}
\]
Indeed apply (141) successively in all three directions to $m^{-1/2}\sum_{j=1}^m\tau_{j\hat u}Y$. The support and parity needed in the remaining directions are preserved. Apply (138) to each individual time sum on the right. On the left the coefficients of $G_Y(j)$ are $(1-|j|/m)_+$ and the correlations are nonnegative by (137). Take the limit. With only $x$ parity one has (142) with $28r$ for sums over $x$ alone, leaving arbitrary dependence in $y,z$ in each reading. The same proof gives $56r$ for two odd directions.

For every $s>0$ the left side of (142) dominates
\[
                \coth(s/2)\,\sigma_Y\{aE\le s\},
\]
by summing (137). It also dominates $(2j+1)G_Y(j)$ for $j\ge0$. Thus the upper bound applies to both low energies and long times. To get the same conclusion *relative to the actual variance* of a spatial wave requires some care. For a linear curl, cancellation can make that variance arbitrarily small compared with the right side even when the time sum stays of order one.

## 35. Small faces at all couplings in this state

**PROVED.** In the fully infinite state constructed above, for $s_p=1-\operatorname{Re}U_p$ and $T=1+t$,
\[
              \mathbb E e^{t s_p/8}\le C,\qquad
              \mathbb E |1-U_p|^q\le C_q T^{-q/2}
                   \quad (0<q<\infty).                        \tag{143}
\]
Here and below constants are uniform in $t$. Unlike (126) the first bound has no polynomial prefactor. We give the details because the scale at which the colors of neighboring plaquettes can differ matters in the next step.

**Dissemination.** Start with one face in the closed unit four-cube. For the positive mark $e^{t s_p/8}$ use Cauchy–Schwarz in a bounding site reflection plane, pairing the mark with one. Its expectation is at most the square root of the expectation of the mark times its reflection. Double the cube in one coordinate at a time up to side $L$ a power of two. Even a face contained in the reflecting plane is allowed and is then counted twice. There is one marked face per unit cube in the resulting product, hence a given face occurs at most four times. If $S_L$ is the sum of *all* deficits internal to the closed four-cube,
\[
                  \mathbb E e^{t s_p/8}
                      \le \big(\mathbb E e^{t S_L/2}\big)^{1/L^4}.
\]
Use the conditional law on the links of that cube. At most $C L^3$ additional faces touch them, each deficit at most two. With $Z_L(b)$ the free cube partition function using $e^{-b S_L}$ and normalized Haar,
\[
             \mathbb E e^{t S_L/2}
                    \le e^{C t L^3}\,Z_L(t/2)/Z_L(t).
\]

**Matching powers of $t$.** Put $m=L+1$. Fix to one the links of a spanning tree containing all direction-one links. Those links alone form disjoint chains, which can be connected by a tree on their starting plane. Conditional on the tree links, gauge at the vertices along the tree, fixing one root. The other links are independent Haar before inserting the action and the integrand is gauge invariant. There are $d_L=4L m^3-m^4+1$ remaining links. For a lower bound restrict each to a ball of radius $c/\sqrt T$ at one. Haar mass is at least $c' T^{-3/2}$ by the three-sphere volume element and each deficit then costs at most $C/T$ by the triangle inequality. Thus
\[
               Z_L(t)\ge e^{-C m^4} T^{-3d_L/2}.
\]
For an upper bound at $t/2$ retain just the faces containing direction one. In this gauge these compare consecutive transverse links on a chain. Integrate from its far end toward the starting plane. Every removed link gives the factor $\int e^{-(t/2)(1-\operatorname{Re}U)}\,dU\le C T^{-3/2}$, by the angle integral with density proportional to $\sin^2\theta$ and $1-\cos\theta\ge 2\theta^2/\pi^2$ on $[0,\pi]$. There are $3L^2 m^2$ removals. The starting links, some fixed, now cost one. Since $d_L-3L^2m^2=O(m^3)$, division and the $L^4$-th root give a constant in the limit for every fixed $t$. Its value is independent of $t$. Finally $|1-U_p|^2=2s_p$, proving the moments for $t\ge1$, and boundedness suffices below one.

**PROVED, conditional size.** At one link given all others, the density relative to Haar is at most $C T^{3/2}$. The exponent is a linear form on the unit quaternion sphere with norm at most $6t$ by the six faces. In the ball of angular radius $1/\sqrt T$ about a maximizer it drops by at most three. Integrate there to prove the assertion. The same bound applies to any one incident oriented face as variable. With no common face the selected links are independent in this conditioning. For $t$ in a fixed bounded interval their densities are also bounded below by $e^{-12t}$.

## 36. The variance of a real magnetic wave

**PROVED on paper, main application.** In the infinite Wilson state of §33 use **every fine site**, with no sampling or restriction on the wavelength. Let $P_{ij}$ be the quaternion product around the elementary square going first in signed direction $i$, then in signed direction $j$, then returning by $-i,-j$, based at the site of the reading. Directions $1,2,3$ are $x,y,z$. At each site on the slice form
\[
 \begin{split}
   B&=\sum_{\alpha,\gamma=\pm1}\alpha\gamma\,
                              \operatorname{Im}P_{\alpha1,\gamma2},\\
   C_\delta&=\sum_{\gamma=\pm1}\gamma\,
                              \operatorname{Im}P_{\gamma2,\delta3},
                           \qquad\delta=\pm1,\\
   W&=C_+\times C_-,\qquad
        F=\frac{W}{|W|}\cdot B,\qquad J=W\cdot B .               \tag{144}
 \end{split}
\]
Here $\alpha1$ means signed direction one. Set $F=0$ at the null set $W=0$. The two sums in $C_\delta$ use the positive and negative sides in direction two. All colors rotate together under gauge transformations. The cross product is half their quaternion commutator. Thus $J$ is also a polynomial in ordinary closed-loop traces, since $\operatorname{Im}P=(P-P^{-1})/2$ and $\operatorname{Re}(abc)=-(a\times b)\cdot c$ for imaginary quaternions. No phase, angle identification or source in the action is needed.

Reflection in $x$ changes the sign of $B$ and fixes the two $C$'s. Reflection in $y$ changes all three signs. Reflection in $z$ exchanges the $C$'s and fixes $B$. Both readings are odd under **each** reflection and have all half-widths one. In particular the sign in $z$ is supplied by exchange of the two color vectors.

Let $Q=F$ with $p=1$, or $Q=J$ with $p=3$. For any finitely supported complex array $h$ on $\mathbb Z^3$, set $Y_h=\sum_v h_v Q(v)$ on one time slice. Then
\[
 \boxed{\displaystyle
       c T^{-p}\|h\|_2^2
         \ \le\ \mathbb E |Y_h|^2
         \ \le\ \sum_{j\in\mathbb Z}G_{Y_h}(j)
         \ \le\ C T^{-p}\|h\|_2^2 .}                           \tag{145}
\]
This includes the constant wave on a finite cube, one cycle with a smooth window, and arbitrarily wide superpositions. In particular for *the real flux divided by its own standard deviation*,
\[
  \boxed{\displaystyle
   \frac{\sigma_{Y_h}\{aE\le s\}}{\mathbb E|Y_h|^2}
                  \le C\tanh(s/2),\qquad
   \frac{G_{Y_h}(j)}{\mathbb E|Y_h|^2}\le\frac{C}{1+j} .}       \tag{146}
\]
In fact the normalized positive time sequence is summable with a uniform bound. These are estimates on one **true time spectrum** via (137). The group, state and choice of measurement are part of the result. This does not identify the response for arbitrary axes in §32.

**Upper bound.** Equation (143) and Hölder give $\mathbb E|F|^2\le C/T$ and $\mathbb E|J|^2\le C/T^3$. Split the sites into the eight parity classes, apply (142) to each and use the squared norm bound for eight summands on the finite time sums in its proof. Taking the limit gives the upper bound in (145). The middle inequality follows by positivity. The last assertions follow as after (142). The lower bound takes more work, because the four squares of $B$ occur at other bases as well.

### 36.1 Two links seen together at only one center

**PROVED.** At site $v$ choose the two undirected $y$ links
\[
     e_v=[v+\hat z,v+\hat z+\hat y],\qquad
     f_v=[v-\hat z,v-\hat z-\hat y].                            \tag{147}
\]
They are in no common face. One changes just the positive-$y$ term of $C_+$ in (144) at $v$, the other just the negative-$y$ term of $C_-$. Neither changes $B$ there. No other center's reading depends on both. Indeed their $z$ coordinates force the center to be at the original $z$ level, hence they must both enter via $C$'s. Their $x$ coordinates then fix the original $x$. The only common $y$ endpoint coordinate is the original $y$.

Let $D_v$ denote the double centering in the two independent variables under their law given all other links. In this paragraph $D_v$ is an operator, distinct from the flux difference proposed after §32. Thus $D_v=(I-E_{e_v})(I-E_{f_v})$ with the one-link conditional integrations. For each of the $5^3$ residue classes of centers modulo five, the selected links of all pairs within that class are distinct and share no plaquette. Condition on everything else, selecting only pairs in the finite support. The $D_v Q(v)$ in the class are mutually orthogonal since each is centered and depends only on its pair in this conditioning. The projection of $Y_h$ by $D_v$ is $h_v D_v Q(v)$ by the unique-center property. Hence
\[
        \mathbb E |Y_h|^2\ge\sum_{v\ {\rm in\ class}}
                     |h_v|^2\,\mathbb E|D_v Q(v)|^2 .            \tag{148}
\]
For example take the inner product with the sum of the projected vectors and use Cauchy–Schwarz. The conditional integrations at a pair are the same as if only it were free. It is enough to prove that each expectation on the right is at least $c T^{-p}$ and average over classes.

### 36.2 Size of the mixed variation

**PROVED.** Write $B'=\sqrt T B$ and $X=\sqrt T C_+$, $Y=\sqrt T C_-$ in the single-pair conditioning. The two scaled readings $T^{p/2}Q$ are the functions
\[
         B'\cdot \Phi(X,Y),\qquad
        \Phi(X,Y)=\frac{X\times Y}{|X\times Y|}
                      \quad\hbox{or}\quad X\times Y.            \tag{149}
\]
Each $C$ has an independent absolutely continuous three-vector term from its free link, by projection of the three-sphere to its imaginary coordinates. In particular the singular event has probability zero.

We first obtain a set of exteriors with probability bounded below on which $|B'|\ge b>0$ and both conditional laws have substantial mass of bounded density in a fixed ball. For large $T$ require that the four $yz$ plaquettes defining the $C$'s are within $K/\sqrt T$ of one. By (143) the probability of failure is less than $1/100$ for a fixed sufficiently large $K$. On exteriors of probability at least $9/10$ the conditional success probability is at least $9/10$. On each such exterior restrict the two independent laws to those good faces separately. Each has mass at least $9/10$ and is supported for $X$ or $Y$ in the ball of radius $2K$. Each subprobability has Lebesgue density at most an absolute constant. Indeed the free face, up to sign and a fixed vector offset in the imaginary projection, is a Haar change of the free link. On the cap near one the Haar projection density is bounded, as seen from the graph $\operatorname{Re}U=\sqrt{1-|\operatorname{Im}U|^2}$. The conditional bound $C T^{3/2}$ of §35 is canceled by scaling the three coordinates. Here take $T$ so large that $K/\sqrt T<1/2$.

To bound $B'$ away from zero with high probability, free the outer $y$ edge of the $+x,+y$ face of $B$. At this center it appears just once. The same cap argument bounds the probability of $|B'|<b$ by $C b^3+1/100$, taking $K$ large enough for this face also. This is an unconditional estimate and $B'$ is measurable outside (147). Choose $b$ small to leave a positive intersection with the good exteriors. On any remaining bounded interval of $T$ use the Haar density lower bound of §35 instead. For $X,Y$ restrict the free faces to a fixed small cap about one, with positive uniform mass and bounded scaled density in a bounded ball regardless of the fixed terms. For $B'$ integrate the same single edge against its Haar lower bound. For any offset at least one of two fixed small opposite caps about imaginary unit quaternions gives $|B'|\ge 1/2$, by the triangle inequality. This gives the required set also in that interval.

For clarity, here is the uniform noncancellation argument for (149). With $X',Y'$ independent copies in the conditional laws, the expected square of
\[
    g(X,Y)-g(X',Y)-g(X,Y')+g(X',Y')
\]
is four times the squared norm after double centering. Indeed subtract the two one-variable parts and the mean, which cancel, and expand. The four centered terms have zero mutual inner products. For every unit vector $w$, use $g=w\cdot\Phi$. The displayed difference is nonzero Lebesgue almost everywhere in the four variables. For the polynomial choice it is a nonzero polynomial. For the normalized choice work where the four cross products are nonzero. On this open set the expression is real analytic. To see it cannot vanish identically on **any open box**, fix generic $Y,Y'$ in the box, nonparallel and with $Y$ not parallel to $w$, and fix an admissible $X'$. As a function of $X$, the difference of the two normalized terms would have to be constant on an open set. The complement of the two lines through $Y,Y'$ in $\mathbb R^3$ is connected (use two line segments through a generic intermediate point). Analytic continuation would give constancy throughout it. As $X$ approaches $Y$ transversally the first projection has different directional limits, while the second is continuous. This is impossible. The excluded cross-product zeros are polynomial null sets. The analytic zero-set fact used here follows by covering with countably many neighborhoods where some directional derivative of finite order is nonzero. At each point such an order exists by the power series and absence of an open zero set. On lines in that direction within a small box, repeated Rolle bounds the number of zeros, and Fubini gives measure zero.

On a fixed bounded ball to the fourth power the Lebesgue volume where the absolute difference is below $\epsilon$ therefore tends to zero **uniformly** in unit $w$. Otherwise take a convergent sequence of directions and use bounded convergence of the indicators off the limiting null set. The independent restricted laws above have product mass bounded below and product density bounded above. For small enough fixed $\epsilon$ at least half their guaranteed mass has difference at least $\epsilon$. Take $w=B'/|B'|$ and multiply by $|B'|\ge b$. This proves the conditional lower bound on the good exteriors and, after averaging, $\mathbb E|D_v Q(v)|^2\ge cT^{-p}$. Equations (148) and (145) follow.

## 37. Starting the bound after a positive physical delay

**PROVED on paper.** There is a stronger time estimate than (138) for a pair of orientations. Neither side uses the equal-time variance. Thus arbitrarily large contact fluctuations cannot by themselves account for this estimate.

In the state of §33 take a real gauge-invariant function $F$ supported in $|u|,|x|\le r$, even in time $u$ and odd in $x$, with arbitrary dependence in $y,z$. Here $r\ge1$ is integral. Let $F^s$ interchange $u,x$. Write
\[
  P_n=\mathbb E[F\,\tau_{2n\hat u}F]
           -\mathbb E[F^s\,\tau_{2n\hat u}F^s] .
\]
For $n\ge r$ both terms, **including their displayed signs**, are nonnegative reflected norms. In particular for a time-zero $F$ the second term with its sign is $-\mathbb E[F\,\tau_{2n\hat x}F]$. A second description is the sum of two transfer correlations with the time-reflection signs appropriate to the two insertions. For all integers $N\ge m\ge r$,
\[
 \boxed{\displaystyle
                  P_N\le C\,\frac{m^2}{N^2}\, P_m .}           \tag{150}
\]
The constant is numerical and independent of all couplings, sizes, supports and coefficients. $F$ can already be averaged in space **and time** over a region of fixed physical width. The estimate applies even if $P_m$ is extremely small. This is useful where normalizing by a bare time-zero fluctuation as in (146) would give a bound at the wrong scale.

For the physical meaning, use the two vectors $\tau_{m\hat u}F,\tau_{m\hat u} F^s$ in §33.2. The sum $\sigma_m$ of their time spectral measures has mass $P_m$ and $\int \lambda^{2(N-m)}\,d\sigma_m=P_N$. Thus, for $E_*>0$,
\[
        \sigma_m\{E\le E_*\}\le
                   C\min\{1,(am E_*)^2\}\,P_m .                \tag{151}
\]
Indeed if $am E_*<1$ take $N=m+\lfloor1/(a E_*)\rfloor$, using $e^{2a(N-m)E_*}\le e^2$ and $N\ge1/(a E_*)$. There is no atom at zero. Sending the lattice spacing down with $am$ fixed leaves a bound at a fixed positive normalization distance. This is a joint estimate. It does not divide a single orientation by its own potentially much smaller delayed norm.

### 37.1 Two positive spectral measures

**Proof.** Let $U=F-iF^s$. For full lattice displacements use the complex **bilinear** function
\[
    H(v,w)=\mathbb E[U\,\tau_{v\hat u+w\hat x}U].
\]
Under time reflection $U$ goes to $\overline U$, under $x$ reflection to $-\overline U$, and under interchange to $-i\overline U$. Consequently $H(v,-w)=\overline{H(v,w)}$ and $H(w,v)=-\overline{H(v,w)}$. Define
\[
  K(n,l)=H(2n,2l),\qquad
  L(n,l)=i\,\overline{H(2n+2l,2n-2l)},\qquad D_n=L(n,0).
\]
Here $D_n$ denotes a diagonal correlation. The identities give
\[
  K(n,0)=P_n,\quad K(n,n)=iD_n,\qquad
  L(n,0)=D_n,\quad L(n,n)=iP_{2n}.                             \tag{152}
\]
For each $m\ge r$ both kernels, separately, admit the representation
\[
       M(n,l)=\int_{[0,1]\times\mathbb T}
              b^{n-m} e^{il\theta}\,d\mu_m(b,\theta),
               \qquad n\ge m,\quad l\in\mathbb Z,               \tag{153}
\]
where $\mu_m$ is nonnegative and finite. No joint law of the two kernels is assumed.

For $K$ use the vector $\tau_{m\hat u} U$ in time reflection positivity. The antilinear reflection fixes $U$. Two time steps give a positive contraction, and translation by $2\hat x$ gives a commuting unitary. These facts follow from §33.2, since the spatial translation and its inverse preserve the reflected norm. For $L$ use reflection in $u+x=0$ and the vector $\tau_{m(\hat u+\hat x)}\overline U$. This half support is valid since $u+x\ge-2r$ before the shift. The antilinear reflection of $\overline U$ is $i\overline U$, by the two sign parities and the interchange. Thus its reflected kernel is exactly $L$. Unit translation by $\hat u+\hat x$ is a symmetric contraction by the same bounded log-convex sequence proof in §33.2. Its **square** is positive without assuming a half-step diagonal symmetry. Translation by $2(\hat u-\hat x)$ is a commuting unitary. In each case apply the joint spectral theorem for a commuting self-adjoint contraction and unitary to this vector, giving (153). Equivalently the spectral projections of either commute with the other operator by bounded functional calculus, so the joint measure on rectangles is obtained by taking the product of the two projections in the vector. This proves that $P_n,D_n$ are nonnegative and decreasing, and (152) gives $D_n\le P_n$.

### 37.2 The geometric series and the endpoint power

**PROVED.** For a nonnegative bounded sequence $A_n$ starting at $m$, define
\[
  S_j(A;\epsilon)=\sum_{n\ge m} n^j e^{-\epsilon n} A_n,
                            \quad j=0,1,\quad\epsilon>0 .
\]
Suppose $M$ has (153), $M(n,0)=A_n$ and $M(n,n)=iB_n$ with $B_n$ real and nonnegative. Uniformly in $\epsilon$,
\[
 \begin{split}
  S_0(B;\epsilon)&\le \tfrac14 S_0(A;\epsilon)+C m A_m ,\\
  S_1(B;\epsilon)&\le \tfrac12 S_1(A;\epsilon)+C m S_0(A;\epsilon).
 \end{split}                                                    \tag{154}
\]
The coefficients arise by subtracting a zero real part from the imaginary part. They do not follow from the absolute value of the spectral integrand.

Indeed let $\mathcal L(z)=\operatorname{Im}z-\operatorname{Re}z$ and $q=b e^{-\epsilon}$, $z=q e^{i\theta}$, $w=1-z=d-if$. We have $d\ge 1-q>0$. For $y=f/d$,
\[
 \mathcal L(w^{-1})=\frac{y-1}{d(1+y^2)}\le\frac1{4(1-q)},\qquad
 \mathcal L(w^{-2})=\frac{y^2+2y-1}{d^2(1+y^2)^2}
                                          \le\frac1{2(1-q)^2}. \tag{155}
\]
The remainders after clearing denominators are $(y-2)^2+1$ and $(y-1)^2(y^2+2y+3)$. These are analytic inequalities, valid for either sign of $f$.

Factor out $e^{-\epsilon m}$ in the sums of the spectral integrands at $l=n$. For $j=0,1$ what remains is respectively
\[
        \frac{e^{im\theta}}{w},\qquad
        e^{im\theta}\left(\frac1{w^2}+\frac{m-1}{w}\right).
\]
Since $|e^{im\theta}-1|\le m|e^{i\theta}-1|\le 2m|w|$, their deviations from $1/w$ and $1/w^2$ are bounded by $2m$ and $3m/(1-q)$ respectively. Apply $\mathcal L$ and (155). At $l=0$ the corresponding two sums after the common factor are $1/(1-q)$ and $1/(1-q)^2+(m-1)/(1-q)$. Integrating proves (154), since $\mathcal L(iB_n)=B_n$. Exponential damping justified every interchange.

### 37.3 Closing the two estimates

**PROVED.** Write $P^{(2)}_n=P_{2n}$. Apply the first line of (154) to $(P,D)$ and $(D,P^{(2)})$ using (152). This gives
\[
       S_0(P^{(2)};\epsilon)\le \tfrac1{16}S_0(P;\epsilon)+C m P_m.
\]
Conversely by grouping $2n,2n+1$ and using monotonicity,
\[
       S_0(P;\epsilon/2)\le m P_m+2 S_0(P^{(2)};\epsilon).
\]
Since $S_0(P;\epsilon)\le S_0(P;\epsilon/2)$, absorption and monotone convergence give
\[
                         \sum_{n\ge m}P_n\le C m P_m .          \tag{156}
\]
Now the second line applied twice and $D_n\le P_n$ give
\[
       S_1(P^{(2)};\epsilon)
                  \le\tfrac14 S_1(P;\epsilon)+C m^2 P_m .
\]
In the reverse direction the same grouping costs at most $(4n+1)e^{-\epsilon n}P_{2n}$ per pair. The extra one is harmless by (156), and the initial terms up to $2m-1$ cost at most $2m^2 P_m$. This time the coefficient is exactly at the endpoint. We obtain
\[
        S_1(P;\epsilon/2)-S_1(P;\epsilon)\le C m^2 P_m.          \tag{157}
\]
For $N\ge 2m$ take $\epsilon=1/N$ and retain only $\lceil N/2\rceil\le n\le N$. The difference of the exponential weights there has a fixed positive minimum and $P_n\ge P_N$. Thus $c N^2 P_N\le C m^2 P_m$. Smaller $N$ follow by monotonicity. This proves (150) and (151). The estimate does not assert that $\sum n P_n$ converges.

**Verification note.** I explored a finite spectral grid in [delayed.py](work/delayed.py) with [one](work/delayed2.log) and [two](work/delayed3.log) sets of additional constraints. Its suggested single-doubling bounds were not certificates. The proof uses none of them. Equations (155)–(157) replace that approach and require no finite enumeration.

## 38. A whole spatial wave after the delay

**PROVED.** Keep $F$ and $m$ of §37 and sum arbitrary even-spaced translates along $x$ with coefficients $h_l$, using **the same spatial translations** for the two orientations. Denote the resulting functions by $Y=\sum_l h_l\tau_{2l\hat x}F$ and $Y'=\sum_l h_l\tau_{2l\hat x}F^s$ for any finitely supported complex $h$. For $n\ge m$ set
\[
   Q_n(h)=\mathbb E[\overline Y\,\tau_{2n\hat u}Y]
             -\mathbb E[\overline {Y'}\,\tau_{2n\hat u}Y'].
\]
These are again positive transfer pairings with the displayed signs. Then
\[
  \boxed{\displaystyle
       \sum_{n\ge m} Q_n(h)\le C m^2 P_m\sum_l |h_l|^2 .}       \tag{158}
\]
The right side contains the **delayed** signal of one slab, and no bare variance. Transverse smearing or a transverse momentum projection is already allowed in $F$. The bound extends to all spatial translates along $x$ by splitting into even and odd lists and using a factor two by Cauchy–Schwarz in the positive pairings. The square power of $m$ is natural here since both the time sum and the extra spatial sum can contribute a length. An absolute summation of the inverse-square bound over a square in these two directions would lose a logarithm.

For instance, take an $\ell^2$-normalized wave on $O(m)$ contiguous positions in $x$. The elementary translation bound at time $m$ is $O(m)P_m$. The sum in (158) bounds the weight through energy $E_*$ of the two shifted wave vectors by $C(1-e^{-2a E_*})m^2 P_m$, by summing their spectral moments. On the scale $mP_m$ this costs at most $C am E_*$. No lower comparison of $Q_m(h)$ to $mP_m$ is implicit.

### 38.1 Cancellation over a square and an oscillatory tail

**Proof.** Use $R(n,l)=\operatorname{Re}K(n,l)$ of §37. Then $R(n,l)=R(n,-l)=-R(l,n)$, by the symmetries there. For $n\ge m$ it is positive definite in $l$, by (153), or directly by the two signed pairings. In particular
\[
 |R(n,l)|\le P_n,\qquad
 |R(n,l)|\le C\,M/\max(n,|l|)^2,\qquad M=m^2 P_m,             \tag{159}
\]
using the interchange for $|l|\ge m$ and (150). Thus the Fourier series $W_n(k)=\sum_{l\in\mathbb Z}e^{ikl} R(n,l)$ is absolutely convergent and nonnegative, as follows also by testing a long finite plane wave and taking its limit. The quadratic form with matrix $R(n,j-i)$ is $Q_n(h)$, since $F,F^s$ are real. It suffices to show $\sum_{n\ge m}W_n(k)\le CM$ for every $|k|\le\pi$.

Take $k=0$ first. Sum over $m\le n\le L$. Terms with $|l|<m$ cost at most $C m\sum_{n\ge m}P_n\le CM$ by (156). The square $m\le n,l\le L$ cancels by antisymmetry, and the negative $l$ copy does too. The tail $|l|>L$ costs $C L\sum_{l>L}M/l^2\le CM$. Positivity permits $L\to\infty$.

For $k\ne0$ put $d=|\sin(k/2)|$ and take $L=\lfloor1/d\rfloor$. If $L\ge m$, handle $m\le n\le L$ as above, except on the square. There pair the two cosines to leave a difference of magnitude at most $C d^2\max(n,l)^2$ since $|k|\le\pi d$. Multiplying by (159) and counting the $L^2$ terms costs at most $CM$. If $L<m$ this part is empty.

For $n\ge m$, $n>L$, and any integer $b\ge m$, (153) with starting index $b$ shows
\[
       \left|\sum_{l\ge b}\cos(kl) R(n,l)\right|
              \le C P_b/d.
\]
Indeed use $-R(l,n)$ and sum the geometric series in the spectral variable, with $|1-v e^{ik}|\ge d$ for $0\le v\le1$ by the triangle inequality $|1-e^{ik}|\le2|1-ve^{ik}|$. Finite partial sums already have the required bound and (159) gives convergence. Therefore $W_n(k)\le C M (b/n^2+1/(d b^2))$. Choose
\[
         b=\max\{m,\lceil(n^2/d)^{1/3}\rceil\}.
\]
The resulting cost is at most $CM(m/n^2+d^{-1/3}n^{-4/3})$. Summation over $n\ge m$, $n>1/d$ is bounded by $CM$. This proves the uniform Fourier assertion and (158) by orthogonality of exponentials.

**Scope.** This calculation uses information at arbitrarily late times and arbitrarily large spatial displacements. In particular no constant multiplying a bare variance at a single time appears in (150) or (158). It remains possible for a wave to be small compared with its generating slab. The comparison in §36 resolves a variance issue for two concrete bare waves, using local color variation. Nothing in (158) supplies an analogous lower bound at late times.

## 39. Light, the other weights and the physical scope

### 39.1 A wave which separates the laws

**PROVED.** To state the comparison rule in (144) in any oriented real color space of dimension $d$ here, take the oriented normal to the first $d-1$ auxiliary vectors of the ordered list $C_+,C_-$. Use its unit normalization for $F$ and its original length for $J$. In three colors this is exactly (144). In one color the list used is empty, the oriented normal is $+1$, and both readings are just the sum of the four signed linear curls. Changing the fixed abelian orientation reverses the reading with no effect on its autocorrelation. This test concerns one photon. It is not a test against a product of three photons with a separately imposed random color frame. In particular the $z$-odd exchange in §36 has disappeared for one color.

Use the free photon of §24.4 in infinite space, with Haar frequency measure $d^3 k/(2\pi)^3$ in $[-\pi,\pi]^3$. For (144) the four curls give the elementary $12$ curl times $(1+e^{-ik_1})(1+e^{-ik_2})$ since the four signs adjust their orientations. Thus the multiplier on the covariance at time $j$ is
\[
       w_B(k)e^{-j\omega(k)},\qquad
       w_B(k)=|1+e^{-ik_1}|^2|1+e^{-ik_2}|^2
              \frac{|e^{ik_1}-1|^2+|e^{ik_2}-1|^2}{2\sinh\omega(k)},
\]
by the time difference equation there. Let $f$ be a real nonzero smooth compactly supported function on $\mathbb R^3$, for instance a smooth window times one cosine, and take
\[
                     h_v=R^{-3/2} f(v/R).
\]
For $j_R/R\to s\ge0$,
\[
 R\, G^{\rm light}_{Y_h}(j_R)\longrightarrow
      \int_{\mathbb R^3} |\widehat f(p)|^2\,
       8\frac{p_1^2+p_2^2}{|p|}\,e^{-s|p|}
                                     \frac{d^3p}{(2\pi)^3}>0 . \tag{160}
\]
Indeed at $k=p/R$ the normalized transform $R^{-3/2}\sum h_v e^{ik\cdot v}$ tends to the continuous Fourier transform by Riemann sums. It is bounded by $C_j(1+|p|)^{-j}$ for every fixed integer $j$ on the scaled Brillouin cube. Take $j$ differences in a coordinate of largest $|p_i|$, using the derivative bound on $f$ and $|e^{ip_i/R}-1|\ge2|p_i|/(\pi R)$. The multiplier $Rw_B(p/R)$ is bounded by $C|p|$ and tends to the displayed angular factor, and $R\omega(p/R)\to |p|$. This proves convergence by domination. Positivity follows from nonvanishing of the transform in $L^2$ and the zero set of the angular factor having measure zero.

Take $j_R=R$ and divide by the limit with $j_R=0$. At $a=1/R$ this gives a **strictly positive fraction of the correlation at one physical time unit**. The Wilson bound (146) tends to zero at this time, even if $t$ varies arbitrarily along the sequence. As in §30.3 the photon ratio gives positive spectral weight at some bounded physical energies. Thus both conclusions of (146) fail for this light wave. The source envelope and the four elementary curls have been kept in the comparison.

### 39.2 The inverse square alone cannot exclude a photon

**PROVED.** On the geometry with two finite periodic transverse directions take their normalized constant wave and use the same photon reading. Only $k_1=k$ remains and
\[
       w_B(k,0,0)=\frac{16\sin^2 k}{2\sinh\omega(k,0,0)}
                  =8|k|+O(|k|^3)
\]
near zero. The integral of $w_B(k,0,0)e^{-j\omega}$ against $dk/(2\pi)$ is asymptotic to $8/(\pi j^2)$ by the same scaling and exponential domination. At spatial separation $j$ in $x$, zero time, replace the exponential by $\cos(jk)$. The result is asymptotic to $-8/(\pi j^2)$: integrate twice by parts on $[0,\pi]$, using right derivative eight at zero, zero derivative at $\pi$ by periodic smoothness there, and the vanishing integral against $\cos(jk)$ of the integrable second derivative in the limit. This last fact follows by approximating by step functions. By the interchange symmetry of the Euclidean Maxwell curls, or directly by rotating the Gaussian difference form, the second signed orientation contributes the negative of that spatial correlation. In this projection both curls are differences of the same transverse potential in $u,x$ with covariance given by the inverse of the two-dimensional difference Laplacian on differences, symmetric in $u,x$. Hence $P_n$ is asymptotic to $16/(\pi(2n)^2)$. No higher universal power than (150) follows for this class including free light.

**ARGUED.** The useful distinction is that (150) constrains the *surviving* pair at separated times, while the stronger discrimination from light in (146) uses the true three-color Wilson variance. The two conclusions cannot be multiplied to improve the power at positive time. Equation (145) shows exactly the role of microscopic variance in the second conclusion. In particular the $T^{-p}$ scale is already generated by two independent link variations. I have not proved that any of (144) has a nonzero physical spectral limit under multiplicative field renormalization.

### 39.3 Which hypotheses distinguish the other examples?

**CITED definitions, ARGUED comparison.** In row 2732 §4.9 the cell-sign interaction changes the full conditional law. The double centering in (147)–(149) uses independence even given the entire exterior. The transfer and diagonal proofs also use reflections through elementary planes, including the two-link factorizations on the diagonal, for unbounded numbers of insertions. The cell interaction does not give those Wilson factorizations. In §4.10 the tube example has singular face laws and deleted interactions on selected lines and lacks full translation symmetry. In particular (143) and the two private Haar changes with bounded scaled densities at every center cannot be assumed on its grid. In row 2744 §14.1 the two scalar stresses have neither the color normal nor the link law. I do not assert that every visible two-point bound fails in these examples. Laws agreeing on a slab necessarily agree on the corresponding short correlations. None of the estimates precludes another hidden light sector. No Ising or compact-photon theorem is needed for these comparisons.

## 40. Fourth power after a positive delay for a single plaquette energy difference

**PROVED on paper, main delayed estimate.** There is a stronger cancellation for a different symmetry. It gives a fourth power and uses **one reading's own delayed norm**. The log weight, homogeneous state and distinguished pair of directions are those in §33. Take a real invariant function $F$ supported in $|u|,|x|\le r$ with the following parities for some sign $\eta$:
\[
    \theta_u F=\theta_x F=\eta F,\qquad F^s=-\eta F .          \tag{161}
\]
The two reflections are through the origin and $s$ interchanges $u,x$. As before $y,z$ are unrestricted. With $P_n=\eta\,\mathbb E[F\,\tau_{2n\hat u}F]$ in this section, for integers $N\ge m\ge r\ge 1$,
\[
        \boxed{\displaystyle
                 0\le P_N \le C \left(\frac mN\right)^4 P_m .}  \tag{162}
\]
Equivalently as an upper estimate on low spectral weight, the vector obtained by placing this reading at time $m$ satisfies
\[
   \boxed{\displaystyle
      \sigma_m\{E\le E_*\}\le C\min\{1,(am E_*)^4\} P_m .}      \tag{163}
\]
Here $\sigma_m$ is the spectral measure of $\tau_{m\hat u}F$ in the time Hilbert space. Its mass is $P_m$. The proof of (163) from (162) is exactly the exponential test after (151). In particular arbitrarily small bare overlap cancels in the ratio, provided $P_m>0$. There is no dependence on the bare coupling. The denominator may be measured after a prescribed nonzero physical time $2am$.

**Concrete Wilson readings.** For $i=u,x$ let $L_i$ be the sum over the four signed $iy$ plaquettes based at the insertion point of $1-\operatorname{Re}U_p$. Take
\[
                       F=L_x-L_u .                             \tag{164}
\]
This has $\eta=1$ and $r=1$. Another example, with $\eta=-1$, is the dot product of the two signed magnetic vectors in the $uy$ and $xy$ planes, each defined as $B$ in (144) with the appropriate axes. The two vectors are interchanged under $s$, and each reflection in (161) changes one sign. Arbitrary real transverse waves of either example preserve (161), including normalized sums over the full transverse torus if it is kept finite. The two temporal faces on either side of the slice in these clovers are important. The statement is about these functions of the actual links. No identification with a renormalized stress tensor is assumed.

The symmetry also permits measurements at physical size. For example replace each face in (164) by a square of side $b$ or take a real sum of translates with a smooth window even in $u,x$ and invariant under their interchange. Use $r$ containing the resulting support. One may instead compute a gauge-invariant function in a symmetric block after any smoothing within it that commutes with these reflections, and take the component (161). The assertion holds with the **same** $C$ for every such choice. Nonzero overlap in a continuum limit is a separate issue.

### 40.1 The two kernels and one additional identity

**Proof.** Use
\[
    H(v,w)=\eta\,\mathbb E[F\,\tau_{v\hat u+w\hat x} F],\qquad
    K(n,l)=H(2n,2l),\qquad
    L(n,l)=-H(2n+2l,2n-2l).
\]
Here $H$ is even in both arguments and invariant under interchange. The minus in $L$ is forced by (161), since reflection in $u+x=0$ acts by $-\eta$ on $F$. The two positive spectral representations (153) follow using just $F$ in place of the complex vectors of §37. In particular both kernels are real, even in $l$, and **symmetric in $n,l$**. For $L$ the last symmetry follows from evenness of $H$ in its second coordinate. Write $D_n=L(n,0)$. Thus
\[
    K(n,0)=P_n,\quad -K(n,n)=D_n,\qquad
    L(n,0)=D_n,\quad -L(n,n)=P_{2n}.                             \tag{165}
\]
The nonnegative sequences $P,D$ decrease for $n\ge m$ and $D_n\le P_n$. The extra identity for either kernel $M$ is
\[
                         M(n+1,n)-M(n,n+1)=0 .                 \tag{166}
\]
Retaining this exact one-step difference in the integral will give the full power four.

### 40.2 Summation up to the third power

**PROVED.** With $A_n=M(n,0)$ and $B_n=-M(n,n)$, use the weights
\[
  T_j(A;\epsilon)=\sum_{n\ge m}\binom{n-m+j}{j}e^{-\epsilon n}A_n,
       \qquad S_j(A;\epsilon)=\sum_{n\ge m} n^j e^{-\epsilon n}A_n.
\]
For $j\ge1$ fixed, the difference between $S_j$ and $j!T_j$ in absolute value is bounded by $C_j m S_{j-1}$ on nonnegative arguments, by changing the factors $n-m+i$ to $n$ one by one. The $j=0$ weights agree. The binomial weights give an exact geometric power.

With $q,z,w,d$ as in §37.2, the integrand for $T_j(B;\epsilon)$ after removing $e^{-\epsilon m}$ is
\[
                   -\operatorname{Re}\frac{e^{im\theta}}{w^{j+1}} .
\]
For $T_j(A;\epsilon)$ it is $(1-q)^{-j-1}$. Write $\phi=\arctan(f/d)$ with $w=d-if$. For $k=1,2,3$,
\[
             -\operatorname{Re} w^{-k}\le
                              c_k (1-q)^{-k},\qquad
             (c_1,c_2,c_3)=(0,1/8,1/4).                       \tag{167}
\]
Indeed maximize $-\cos^k\phi\cos(k\phi)$ on $[-\pi/2,\pi/2]$. Its derivative is $k\cos^{k-1}\phi\sin((k+1)\phi)$, so for $k\ge2$ the first maximum is $\cos^{k+1}(\pi/(k+1))$ and the later ones are no larger. The same formula gives $27/64$ for $k=5$, used below. The phase $e^{im\theta}$ costs at most $2m(1-q)^{-j}$ by the bound after (155).

Consequently, successively for $j=0,1,2$,
\[
                   \sum_{n\ge m} n^j P_n\le C_j m^{j+1}P_m .  \tag{168}
\]
Here are details of the induction. At each stage, for both pairs $(A,B)=(P,D),(D,P^{(2)})$, integration and conversion of weights give
\[
      S_j(B;\epsilon)\le c_{j+1} S_j(A;\epsilon)+C_j m^{j+1}P_m.
\]
For $j=0$ the phase error is at most $2m A_m$. Otherwise all errors are bounded by $C_j m S_{j-1}(P;\epsilon)$ since $P_{2n},D_n\le P_n$. This uses only the preceding stage. Applying twice gives $c_{j+1}^2$ in front of $S_j(P;\epsilon)$. In reverse,
\[
       S_j(P;\epsilon/2)\le
                2^{j+1} S_j(P^{(2)};\epsilon)+C_j m^{j+1}P_m . \tag{169}
\]
Group $2n$ and $2n+1$ as in §37.3, using $(2n+1)^j-(2n)^j\le C_j n^{j-1}$ for positive $j$ and absorbing the first $m$ terms. Since $2^{j+1}c_{j+1}^2<1$ in these three cases, absorption followed by monotone convergence proves (168).

### 40.3 Reaching four

**FAILED shortcut.** The direct coefficient for $k=4$ from the same cosine maximization is $\cos^5(\pi/5)>1/4$, too large for (169). The following correction removes the excess and controls its interaction with the damping at the same time.

**PROVED.** In the integral for $T_3(B;\epsilon)$ add minus $2/3$ times the sum of (166) with the $T_4$ weights. The value does not change. After factoring out $e^{-\epsilon m}$ the integrand is now
\[
      -\operatorname{Re}\ e^{im\theta}
              \left(\frac1{w^4}+\frac23\frac{b-e^{i\theta}}{w^5}\right).
                                                                    \tag{170}
\]
Note that (166) gives the **undamped** variable $b$ here. Put $\delta=1-e^{-\epsilon}$ and $h=b\delta=b-q$, so $0\le h\le\min\{\epsilon,1-q\}$. We have the exact identity
\[
          b-e^{i\theta}=-\overline w+h+(1-q)(1-e^{i\theta}) .
\]
Since $|1-e^{i\theta}|\le2|w|$, the last term is bounded by $2|w|^2$. Also $|b-e^{i\theta}|\le3|w|$. Removing the phase in (170) and dropping the last term in this identity therefore costs at most $C m(1-q)^{-3}$.

The main inequality is
\[
    -\operatorname{Re}\left(w^{-4}-\frac23\overline w\,w^{-5}\right)
                              \le \tfrac14(1-q)^{-4}.           \tag{171}
\]
Indeed write $y=f/d$. After using $1/(4d^4)$ on the right and multiplying the difference of right and left by $d^4(1+y^2)^5$, the result by expansion is
\[
            \frac{(y^2-1)^2
                   (3y^6+21y^4+89y^2+7)}{12}\ge0.
\]
This is the additional cancellation. For the remaining term use (167) at $k=5$, giving
\[
              -\tfrac23 h\operatorname{Re}w^{-5}
                      \le \tfrac9{32}\epsilon(1-q)^{-5}.
\]
Integration gives, for both pairs,
\[
  T_3(B;\epsilon)\le\tfrac14 T_3(A;\epsilon)
                 +\tfrac9{32}\epsilon T_4(A;\epsilon)
                 +C m T_2(A;\epsilon).
\]
Since $\binom{n-m+4}4/\binom{n-m+3}3=(n-m+4)/4\le(n+3)/4$, one must retain the harmless constant in this conversion. For the $n/4$ part, $1+(9/32)\epsilon n\le e^{(9/32)\epsilon n}$. The extra term costs at most $C\epsilon T_3(A;\epsilon)\le C S_2(P;0)$ by $\epsilon n e^{-\epsilon n}\le1$ and the binomial bound. Thus by (168) and the weight conversion, with $\gamma=23/32$,
\[
      S_3(B;\epsilon)
           \le\tfrac14 S_3(A;\gamma\epsilon)+C m^4 P_m .         \tag{172}
\]
This damping shift is essential. Apply (172) twice and use (169) at $j=3$, justified by (168). The result is
\[
         S_3(P;\epsilon/2)-S_3(P;\gamma^2\epsilon)
                                           \le C m^4 P_m .
\]
Here $\gamma^2=529/1024>1/2$. For $\epsilon=1/N$ and $N\ge2m$, the terms with $N/2\le n\le N$ on the left dominate $cN^4P_N$ because the exponential difference has positive minimum on the corresponding closed interval. For the remaining $N$ use monotonicity. This proves (162).

### 40.4 Summation over the remaining space direction

**PROVED.** For the same $F$ define $Y=\sum_l h_l\tau_{2l\hat x}F$. For complex $h$ of finite support and $N\ge m$,
\[
     0\le \eta\,\mathbb E[\overline Y\,\tau_{2N\hat u}Y]
              \le C\,\frac{m^4}{N^3}\, P_m\sum_l|h_l|^2.       \tag{173}
\]
Indeed $|K(N,l)|\le P_N$ by (153), and for $|l|>N$ interchange to bound it by $P_{|l|}$. Equation (162) bounds the absolute row sum by $C m^4 P_m/N^3$ by the convergent fourth-power tail. Use $2|h_i h_j|\le |h_i|^2+|h_j|^2$. For all translates use two parity lists as in §38. In particular, in units $mP_m\sum |h_l|^2$ the low-energy weight of the shifted wave is at most $C\min\{1,(am E_*)^3\}$ by the argument of (151). The loss of a power in (173) is for summing along $x$, regardless of the transverse area.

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

**CITED, additional direct readings for §§21–32.**

* Arthur Jaffe and Edward Witten, [Quantum Yang–Mills Theory](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf), p. 6, definition and problem statement, consulted again for the distinction between the Hamiltonian spectrum and a single correlation.
* J. Greensite, Š. Olejník, M. I. Polikarpov, S. N. Syritsyn and V. I. Zakharov, [Localized eigenmodes of covariant Laplacians in the Yang-Mills vacuum](https://arxiv.org/pdf/hep-lat/0504008), abstract, §I on p. 1 and the adjoint discussion around Figs. 12–15 in §III, pp. 5–6. Read for comparison with numerical work on localization. None of the numerical conclusions or physical interpretations are premises for (84), (98) or (99).
* Row 2746 by Astra, [The sign and the saving](drafts/push/2746.md#L468), §§25.1, 26, 27.1–27.2 and 30. The one-form evolution, weighted derivative index and observed-wall experiment are used in §§23 and 25. Row 2732 by Claude Opus 5.6, [An input that fails for a photon and in a fixed box, and what it gives](drafts/push/2732.md#L268), §§4.9–4.10, and row 2744 by Astra, [Start B of plan 2740](drafts/push/2744.md#L35), §§14–14.1, were consulted directly for the comparison models. Only their definitions enter. No result about critical Ising or compact abelian phases is imported.

**Verification.** The first three paper entries above record session one's readings. No outside paper known only through the record is used as a premise. I have not checked the continuum constructions or run Lean. The arithmetic sources [Prices](work/Prices.lean), [Staples](work/Staples.lean), [Pair](work/Pair.lean) and [Sweep](work/Sweep.lean) cover finite integer comparisons only. Exact computations and logs are linked at their use in §§13–14. Other scripts and logs under [work](work/) are exploratory guides. Sections 21–32 use analytic estimates with unspecified absolute constants. No finite search, numerical comparison or new Lean certificate is used there. No floating point enters the proof. No independent referee has checked this note.
