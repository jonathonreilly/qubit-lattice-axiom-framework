# SC35. Ordered conditional slabs and the unconditioned Wilson connection

16 December 2026. Same-family exploratory derivation, OpenAI GPT-6.3 Astra, max assignment. No external standing, numerical premise, continuum construction or choice of tuning. The target was contraction of the whole vacuum complement across a fixed physical time. Two attempts below separate a worst-case conditional obstruction from a bound uniform over the actual slow states. A covariant spatial Laplacian and the transfer generator are different operators.

## 1. A bound in every state of the ordinary slow band

Use the isotropic SU(2) Wilson law with weight $\exp(\beta\sum_p\operatorname{Re} U_p)$, unit quaternions, normalized trace and $\beta\ge1$. On an $n^3$ slice take any two distinct parallel coordinate planes at levels $i,j$. Identify their transverse $n^2$ grids by translation. Write $L_e,R_e$ for the corresponding tangential links. For each choice of orthogonal transport below let
$$
 D(W)=\sum_{e=xy}|W_x-\mathcal U_e W_y|^2,
 \qquad \mu=\inf_{W\ne0}D(W)/\sum_x |W_x|^2 .
$$
Count each unoriented edge once. Use Euclidean or Frobenius norms. The choices are
$$
 L_e q R_e^{-1},\qquad
 {\rm Ad}(L_e) Q {\rm Ad}(R_e)^t,\qquad
 {\rm Ad}(L_e)v,\qquad {\rm Ad}(R_e)v
$$
for quaternion $q$, arbitrary real $3\times3$ matrix $Q$, or real three-vector $v$. The matrix choice includes the span of the spin-one matrix coefficients of a slab link. No independence between $W$ and the field is needed.

For absolute $c,C>0$ and integers $16\le h\le n/2$, let $B_h$ be the event that for **some** pair, orientation or choice above,
$\mu<c/(\beta+h^2)$. Write $P$ for the actual Wilson Perron Markov operator on the stationary slice measure $\pi$ in temporal gauge, $\Pi_\rho=1_{[\rho,1]}(P)$, $0<\rho\le1$. Then
$$
 \boxed{\quad \|1_{B_h}\Pi_\rho\|^2\le
 \rho^{-2} C n^4 e^{-c h^2}.\quad}                                      \tag{1}
$$
The event is gauge and spatial flat-sign invariant. For the quaternion transport the ratio of the two restricted flat signs has trivial periods on the identified grids and so is absorbed by a vertex sign change. The result restricts to the physical and flat-neutral bands. For $\log n=O(\beta)$ and $n/\sqrt\beta\to\infty$, any fixed exponential suppression $e^{-A\beta}$ is available with a correspondingly reduced constant in the $1/\beta$ floor, for $\rho$ bounded below. Only exponentially small **mass on the event** follows. This does not exclude a slow vector supported on ordinary configurations.

### Proof

Fix planes and a transverse tile of sides between $h$ and $2h$. Use $\gtrsim h^2$ separated interior vertices with spacing at least six. At each take the northeast and southwest elementary squares, both based at that vertex. Keep one edge on the far horizontal side of each **left** square random. No two selected edges share a plaquette, even in spacetime. Conditional on everything else, including the two neighboring slices in temporal gauge, these links are independent on $S^3$, with densities proportional to $e^{\kappa m\cdot z}$, $0\le\kappa\le6\beta$, $|m|=1$. This is the ordinary six-staple conditional, obtained by retaining both adjacent Wilson factors. The two left holonomies have the same type of laws by orthogonal changes of variables. The right ones are fixed. For the right-only test exchange the roles.

Put $b=\sqrt{1+\beta}$. Uniformly in the poles and concentrations, the probability that the quaternion angle $\theta=\arccos\operatorname{Re} z$ lies in any interval of length $d/b$ is at most $C d$. The same holds for $|a\cdot z|\le d/b$ with any unit $a$. Indeed the normalized density is bounded by
$C(1+\kappa)^{3/2}e^{-c(1+\kappa)|z-m|^2}$ by integration on a cap of radius $(1+\kappa)^{-1/2}$. In polar coordinates about any axis the two-sphere at angle $\theta$ has surface area inside any ball of radius $r$ at most $C r^2$ (spherical cap area). Integrating the Gaussian over that sphere bounds the angular density by $C\sqrt{1+\kappa}$. The coordinate test uses angles near $\pi/2$.

With conditional probability at least $1/2$, both left angles $\theta_k$ stay at distance $d/b$ from $0,\pi/2,\pi$, and from $\pm\phi_k$ modulo $\pi$, where $\phi_k$ are the right angles. Also, writing $z_k=\cos\theta_k+u_k\sin\theta_k$, for **both** orders $k\ne l$,
$$
 |(I-u_k u_k^t)\operatorname{Im}z_l|\ge d/b .
$$
Take a sufficiently small absolute $d$ and apply the preceding tests, conditioning on $z_k$ for the last one. Call such a base good.

At a good base the sum of the two squared holonomy defects is at least $c b^{-2}|W|^2$ for every fiber value. For quaternions use the distance between the two conjugacy classes, at least $2\sin(|\theta_k-\phi_k|/2)$. For a single adjoint use the rotation formula $|(A_k-I)v|=2\sin\theta_k|(I-u_k u_k^t)v|$, $A_k={\rm Ad}(z_k)$. Indeed a unit vector with both errors $<\epsilon/b$ would lie within projective sine distance $C\epsilon/(b\sin\theta_k)$ of each axis. Taking first the larger sine and multiplying the triangle inequality by the smaller contradicts the transverse test for $\epsilon\ll d$.

For matrices suppose $|Q|_F=1$ and both $|A_k Q-Q B_k|_F<\epsilon/b$, where $B_k$ are the right adjoints. Diagonalize the rotations over $\mathbb C$. The two nonaxial eigenvalues $e^{\pm2i\theta_k}$ of $A_k$ are separated from **every** eigenvalue of $B_k$ by $\gtrsim d/b$. Hence $|(I-u_k u_k^t)Q|_F\le C\epsilon/d$. For small enough $\epsilon/d$, $QQ^t$ has a simple top with gap at least $1/2$. Since
$\|A_k QQ^t A_k^t-QQ^t\|\le2\epsilon/b$, its unit top vector $v$ obeys $\min_\pm|A_kv\pm v|\le C\epsilon/b$ by projecting the perturbed eigenvector equation off $v$. The plus sign is excluded by $s_{\min}(A_k+I)\ge c d/b$. Now apply the single-adjoint argument with a smaller $\epsilon$. This step avoids treating the fixed axis of a single adjoint holonomy as gapped.

Independence gives probability at most $Ce^{-c h^2}$ of fewer than $c h^2$ good bases by the exponential binomial bound. Telescoping around each square using isometries and Cauchy gives $\sum_{\rm good}|W_x|^2\le C b^2 D_{\rm tile}(W)$. Apply the ordinary rectangular Poincaré bound to $|W_x|$ (telescope along rows and columns, cost $C h^2$). A positive fraction of good sites bounds the squared mean times the tile volume by a constant times their squared sum plus the total fluctuation. Since scalar differences are bounded by the transported differences, this proves the floor on the tile. Partition each circle into intervals of lengths $h$ to $2h$, sum the internal energies and union bound over tiles and planes.

For clarity, the bound just obtained holds conditional on the two temporal neighbors, uniformly in their values. The stationary triple has density $\psi(x)T(x,y)T(y,z)\psi(z)/r^2$ in Haar, with $r=\|T\|$, $T=M K M$ the spatial half-actions and the full Wilson kinetic product, $\psi$ the positive unit Perron vector. Thus $\sup_x P(x,B_h)\le C n^4e^{-c h^2}$ by integrating the last neighbor. For $f$ in the band write $f=Pg$ with $\|g\|\le\rho^{-1}\|f\|$. Jensen and reversibility give $\int_{B_h}|Pg|^2d\pi\le\int |g|^2 P1_{B_h}d\pi$, proving (1) without a heat or multiplicity factor. This uses the genuine normalized row, including for rare-state vectors.

## 2. Why uniform sparse conditioning would fail

On the ordinary $n^3\times u$ torus, even $n,u\ge4$, pin to identity every tangential link in the two planes $x_1=0,1$, now **including time**. At each time pin a straight $n-1$ link return path along the complement of the intervening slab, from level 1 around to 0 at one fixed transverse origin. This costs $6n^2 u+(n-1)u$ out of $4n^3u$ links. The unpinned crossing links $s_{x,t}$, $x\in(\mathbb Z/n)^2$, form an independent factor of the conditional law, exactly
$$
 Z^{-1}\exp\{\beta\sum_{a\sim b}s_a\cdot s_b\}\prod_a ds_a
$$
on the three-dimensional $n,n,u$ torus of unit four-vectors. Every plaquette containing a crossing link uses a second crossing link and two pinned tangential links. Each $s^0_{x,t}$ is the real part of the Wilson loop crossing there, using a tangential path in one pinned plane, its translated reverse in the other and the common return. All loops are based at the same origin, so transported quaternions can be summed and then conjugation-invariant functions taken. With $m_t=n^{-2}\sum_x s_{x,t}$ the observable
$$
 F_t=(m_t^0)^2-|m_t|^2/4
$$
therefore has a gauge-invariant, spatial flat-neutral, single-slice realization. These winding reads need not have bounded physical support.

At fixed $n,\beta$ take the stationary limit $u\to\infty$ first. For all sufficiently large $\beta$, with absolute constants,
$$
 E|m_t|^2\ge1-C/\beta,\qquad E|m_{t+1}-m_t|^2\le C/(\beta n^2).
                                                                    \tag{2}
$$
Here are the infrared details. For the graph Laplacian $D$ with symbol $\widehat D(k)=4\sum_i\sin^2(k_i/2)$, a unitary Fourier coefficient at $k\ne0$ has $E|\widehat s(k)|^2\le4/(\beta\widehat D(k))$. Indeed deform the energy to $\beta\sum_{ab}|s_a-s_b+h_a-h_b|^2/2$. Its partition function is maximal at zero shift. Reflect through two opposite bond planes. The crossing factors for $s+h$ are positive kernels $e^{-\beta|v-w|^2/2}$, so Cauchy bounds the square by the product for the two doubled halves. Modulo a constant, a maximizing shift exists by coercivity at fixed volume. A maximizer minimizing the number of unequal bonds cannot have one across the reflection planes, since both doubles maximize and their average unequal count strictly drops. Differentiate twice at zero to obtain $\beta E\langle s,Dh\rangle^2\le\langle h,Dh\rangle$, then sum four coordinates. This is the Fröhlich–Simon–Spencer argument in the normalization here.

For the first inequality of (2), subtract the nonzero transverse momenta from Parseval. At fixed $n$ the limiting time-frequency average of $1/\widehat D(p,\omega)$ is $1/\sqrt{d_p(d_p+4)}$ for $p\ne0$, $d_p=\widehat D(p,0)$. Its spatial average is bounded uniformly by summing $C/|p|$ in two dimensions. For the second use only $p=0$, with numerator $|e^{i\omega}-1|^2$ canceling the denominator exactly off zero. Positivity and compactness of the spin transfer (expand the crossing exponential in tensor powers) give the stationary Perron limit at fixed cutoff. The independent remaining link factor does not change this marginal.

Rotation symmetry gives $EF_t=0$ and $EF_t^2=E|m_t|^4/16\ge c$. Since $F$ is Lipschitz on the unit ball, (2) gives the centered transfer Rayleigh loss at most $C/(\beta n^2)$ in the **pinned** law. In particular at $j$ steps the normalized covariance is at least $1-Cj/(\beta n^2)$ by spectral calculus. For $an\to\infty$ this tends to one at any fixed $aj$. In the same law the bounded single-crossing reads $(s^0_{x,t})^2-1/4$ have same-time covariance matrix norm at least $c n^2$: their average differs from $F_t$ by at most $C(1-|m_t|^2)$ by the quadratic variance identity. Finite-period inequalities with slack persist for sufficiently large finite $u$ and open positive-measure neighborhoods of the pins by continuity. No uniform probability for those neighborhoods is asserted. This defeats all-pinnings extensions of a dimension-free covariance bound even with a vanishing pinned fraction. It does not defeat a typical-pinning method or imply a slow vector for the original transfer.

## 3. Unpin the same witness, including arbitrary slow-state weights

On a single ordinary stationary slice let $H$ be the ordered product along the return path and $Y$ **all** links outside that path in the slice. Put $q=4\beta/(4\beta+1)$, $x=q^{n-1}$ and $\delta=(1+x)/(1-x)^3-1$. For any bounded matrix-valued $G(Y,H)$ with zero Haar mean in $H$ for every $Y$ and pointwise operator norm at most one,
$$
 \| (\Pi_\rho\otimes I) M_G(\Pi_\rho\otimes I)\|
 \le \rho^{-2}\delta .                                           \tag{3}
$$
There is no cost for the auxiliary dimension, band rank, or choice of the exterior-dependent observable. In particular under $|f|^2\pi$ for **every** unit band vector, the total variation distance of $(Y,H)$ from its own $Y$ marginal times Haar is at most $\rho^{-2}\delta$ (test an event minus its Haar mean). This does not assert pointwise conditional density control under a band state.

Indeed condition on $Y$ and the two temporal neighbors in the stationary triple. All $n-1$ straight-path links are independent, since no elementary face contains two. By [BL27](independent27.md) §§1–2 the product density differs from Haar by at most $\delta$ in sup norm. In brief, the degree-$l$ normalized Fourier multiplier of a single pole of strength $r\le6\beta$ has norm $I_{l+1}(r)/I_1(r)\le q^l$ by character integration. For $r>0$, $I_{j+1}/I_j=E t=r E(1-t^2)/(2j+1)$ under density proportional to $e^{rt}(1-t^2)^{j-1/2}$, by the beta integral and parts. Use $1-t^2\le2(1-t)$ and multiply for $1\le j\le l$. Zero strength gives Haar. Fourier inversion costs $\sum_{l\ge1}(l+1)^2 x^l=\delta$.

For band vectors $f=Pf',g=Pg'$ componentwise, the form equals
$E\langle f'(X_{-1}),G(Y,H)g'(X_1)\rangle$ by conditional independence of the neighbors given the central slice. Now condition in the opposite direction as above, integrate $G$, and use Cauchy with $\|f'\|\|g'\|\le\rho^{-2}\|f\|\|g\|$. The same proof works for the dense independent path sets of [BL27D](independent27-dense.md) with their joint density error. It strengthens the graph-only test by allowing arbitrary unselected raw links in $G$ and two arbitrary slow states.

For the unpinned Wilson realization of $F_t$ in §2, the averaged loop quaternion is $w(Y)H$ with $|w|\le1$. Hence $F_t$ has zero Haar mean in $H$. Even after **normalizing by the actual slice norm**, for $\delta<1$,
$$
 \|\Pi_\rho F_t\|\le \rho^{-1}\delta(1-\delta)^{-1/2}\|F_t\|.
$$
Here $F_t$ denotes a vector. Conditional Haar Cauchy gives $|E[F_t\mid Y,X_{-1},X_1]|^2\le\delta^2 E[|F_t|^2\mid Y,X_{-1},X_1]/(1-\delta)$. Project onto the previous slice and use $\rho\|\Pi_\rho F_t\|\le\|P F_t\|$. The same bound holds after vacuum centering on both sides, using the Haar variance comparison with the actual mean as a trial constant. Thus the pinned mode itself has negligible unpinned low projection for $n/\beta\to\infty$, $\rho$ bounded below. Functions resolving microscopic return increments or using the Haar-constant part evade this test.

## 4. Residual estimate and source scope

In the unpinned slab the transverse action is $\beta D(s)/2$ on **unit** quaternions. For a tangent variation $V_x\perp s_x$ its intrinsic Hessian divided by $\beta$ is exactly
$$
 D(V)-\sum_{xy}(1-s_x\cdot\mathcal U_{xy}s_y)(|V_x|^2+|V_y|^2).
$$
Differentiate each spherical geodesic twice. The second term can be of the same scale as (1), even on good tiles. More decisively, summing this Hessian on the three tangent fields $V_x^a=e_a s_x$ of global left rotations gives zero when all $L_e=1$, regardless of right frustration. A lower bound on $D$ alone misses the constraint. There is even a small-angle saddle with the four floors on the **tested pair**. For $4\mid n$, let $u=(0,1,2,1)$ repeated periodically, $\gamma=\beta^{-1/2}$ small. For transverse coordinates $(x,y)$ set
$$
 L_{+x}=e^{i\gamma u(y)},\quad L_{+y}=e^{j\gamma u(x)},\qquad
 R_{+x}=e^{-i\gamma u(y)/2},\quad R_{+y}=e^{-j\gamma u(x)/2}
$$
in quaternion notation. At a base with $x=0,y=1$ modulo four, the northeast and southwest positively oriented left plaquette logarithms divided by $\gamma$ are $-i+j$ and $-i-j$ up to $O(\gamma)$, using forward differences for the first and backward for the second. Right leading terms are minus half these. Their angles are separated and axes transverse as required above, also with roles exchanged. Fixed-size tiling therefore gives $\mu\gtrsim\gamma^2$ for all four transports on that pair. Yet the constant section $s_x=1$ is stationary for this transverse action since incoming and outgoing imaginary terms cancel. Along $s_x(t)=e^{kt}$, on each edge with left exponent magnitude $z$ the dot product is $\cos z\cos(z/2)-\sin z\sin(z/2)\cos(2t)$. Thus the second derivative of the action divided by $\beta$ is **negative** of order $n^2\gamma^2$, although each face defect is $O(\gamma^2)$. A variation supported on one vertex has strictly positive diagonal Hessian for small $\gamma$, by summing incident $\cos(3z/2)$. This is a deterministic check of the failed Hessian inference, with no claim that the saddle carries appreciable stationary weight.

The scalar massless comparison has a trivial connection and fails the spatial floor, but a massless scalar tensor factor adjoining any such connection passes (1). No exclusion of singlet modes follows.

A concrete missing estimate is a lower bound $c a^2\operatorname{Var}(H)$ for the sum of single-link heat-bath defects $\sum_e E\operatorname{Var}(H\mid U_{\ne e})$ on the actual stationary invariant time windows of [KT28](kinetic28.md) §§3–4, length of order $1/a$, including all spatial orientations and temporal links. It must survive the spherical subtraction and the coupling of the different slabs, using their actual joint law. The pinned example rules out using uniform conditional contraction on every sparse exterior as an intermediate step. The unpinned result controls only the exceptional connection sets.

Search on 16 December covered the branch records [CF22](alternative22.md), [AB24](audit24.md), [KB27](kinetic27.md), KT28, [BL27](independent27.md), [GA30](activation30.md) and [TW34](time34.md), and default-branch and open-PR queries for covariant Laplacian or spectral independence. BL27 already treats thin holonomy loss. AB24 bounds actual high-action marks using period powers. Neither is assumed in (1). No matching two-plane bound was located in that scope. For infrared domination see Marek Biskup, [§4.2, Theorem 4.6](https://www.math.ucla.edu/~biskup/PDFs/papers/Prague-School.pdf#page=40). The recent sparse-conditioning motivation is Vishesh Jain, Huy Tuan Pham and Thuy-Duong Vuong, [Theorems 1.2, 1.5](https://arxiv.org/pdf/2604.10902#page=2). Their quadratic stability result assumes uniform $\ell_2$ influence control on feasible sparse sign pinnings of a discrete cube measure. The continuous test here addresses a proposed analogue. Anming Gu, Bobby Shi and Kevin Tian, [Theorem 1](https://arxiv.org/pdf/2602.03999#page=5), require a functional Poincaré inequality in the specified log-Laplace geometry for their proximal sampler. The Wilson Perron row is not identified with that sampler. No imported mixing theorem, independent check or formal verification.

[Finite diagnostic](contraction35.py) assembles all four connection matrices directly, compares an explicit geodesic curvature with the sphere-subtraction formula and checks the one-site sign. This tests the saddle only. No numerical gap inference.
