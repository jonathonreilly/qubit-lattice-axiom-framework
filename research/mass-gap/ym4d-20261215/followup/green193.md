# AG193. Exponential spatial decay on every slow state of the Wilson transfer

26 December 2026 UTC. Working proof. The inverse below is the **unshifted color Laplacian**. We control its matrix elements even when the row law is tilted by the squared modulus of an arbitrary slow transfer state. This localizes a gauge projection. It does not give temporal decay for arbitrary gauge-invariant scalars.

## 1. Two row laws and a statement uniform in volume

Use [CL193](laplacian193.md) on a spatial three-torus of side $s$, $B=1+6\beta$, $\beta>0$. Take $s$ large enough depending only on the fixed moment order $p\ge1$. Let $L$ be the fundamental or adjoint covariant graph Laplacian with counting measure, $G=L^{-1}$ and $D$ the nearest-neighbor distance from $x$ to $y$. In both experiments below,
$$
 \boxed{\quad
  \big(E\|G(x,y)\|_{\rm op}^{p}\big)^{1/p}
   \le C_p\left(\frac1{1+D}+\frac{B}{s^3}\right)
                      e^{-c_pD/\sqrt B}.
 \quad}                                                        \tag{1}
$$

* In the ordinary isotropic four-dimensional Wilson SU(2) measure, condition on **all** links off this row. Probability Haar, half trace and the thermal or stationary conventions of CL193 apply. This includes averaging back over any part of the exterior.
* At a cut of [LG192](latent192.md) condition on both physical rows and on both gauge transformations in the positive Gaussian integral. For each spatial link put $U_e=g_e/|g_e|$ and form $L$ on these new unit quaternions. The conditional law has independent $g_e$ with identity covariance and means of length at most $2\sqrt\beta$. This includes arbitrary rows, even on the fixed grid. The point $g_e=0$ is null. There is no identification of this sample with a physical Wilson row.

Constants in (1) are independent of all these conditions. In §4 we transfer this estimate to every ordered slow band and to the full Gaussian representation. First prove (1) with $1$ in place of $1/(1+D)$. Section 3 gives the sharper prefactor.

## 2. A random cost for transport

Partition each direction into intervals of lengths 5 through 9 by merging a remainder. Each of the $K\asymp s^3$ cells uses the two based plaquettes at the center of its first $5^3$ cube from CL193. If $a,b$ are the imaginary parts of the two holonomies, write $z_i$ for the smaller of their two squared distances to the line of the other, set to zero if either is zero. For distinct specified cells $I$ we have
$$
        \Pr(\forall i\in I,\ z_i<u/B)\le(Cu)^{|I|},\qquad 0<u\le1/4 .     \tag{2}
$$
In the physical case this follows by revealing everything except the two private edges per cell, using the tilt and (2) in CL193. These edges share no plaquette. In the Gaussian case, for any orthogonal two-plane projection $\Pi$, the event $|\Pi g|\le r|g|$, $r\le1/2$, implies $|\Pi g|\le2r|(1-\Pi)g|$. The two components are independent, the former has density at most $1/(2\pi)$ and the latter has second moment at most $2+4\beta$. This costs at most $CBr^2$ even after any fixed orthogonal change. Thus the same conditioning gives (2). Averaging preserves this joint estimate. Unconditional independence of the cells would be an unwarranted substitution.

Write $\mathcal E(f)=\langle f,Lf\rangle$. The two-loop estimate and telescoping in CL193 give
$$
 z_i|f(o_i)|^2\le4\mathcal E_i(f)
$$
for root $o_i$ and the internal edge energy of cell $i$. Choose a sufficiently small **constant** $\eta>0$. A cell is good when $z_i\ge\eta/B$. Propagation along paths of bounded length inside it gives
$$
 \sum_{\text{good vertices }v}|f(v)|^2\le C_\eta B\,\mathcal E(f).       \tag{3}
$$
Here and below every vertex of a good cell is counted. Let $d_*$ be the pseudometric on the cell graph charging one for a step between two good cells and zero otherwise. Within a cell it is zero. Uniformly in the initial cell, except with probability at most $C e^{-cR}$, every simple path from it of length $n\ge R$ has cost at least $n/2$. Indeed a violating path has at least $n/4$ distinct bad cells since a vertex meets at most two path edges. Sum $6^n 2^{n+1}(C\eta)^{n/4}$ using (2). A shortest path may be taken simple since all costs are nonnegative. An ordinary path of $n$ cell steps joins endpoints at lattice distance at most $27(n+1)$. In particular $d_*(x,y)\ge cD$ except with probability $C e^{-cD}$, with constants allowing bounded $D$. There is no sum over all initial cells.

**Diagonal control.** On this scalar torus write $L_0$ for the ordinary positive graph Laplacian and $G_0$ for its inverse on the mean-zero space, zero on constants. Its diagonal is bounded by an absolute constant. Indeed the sum of $s^{-3}/(4\sum_j\sin^2(\pi k_j/s))$ over centered nonzero frequencies is bounded by $C s^{-1}\sum_{1\le l\le s} l^2/l^2$ using shells. Applied to $|f|$ this gives
$$
         \big||f(x)|-|f(y)|\big|^2\le C\mathcal E(f)
$$
by scalar energy Cauchy and the reverse triangle inequality on each edge. When at least half the cells are good, average the inequality with $y$ at their roots and apply (3). Thus $|f(x)|^2\le C(1+B/s^3)\mathcal E(f)$. Always use the best root to get $C(1+1/\max z_i)$ in place of this constant. In particular $L$ is invertible almost surely by (2), and these constants bound $\|G(x,x)\|$ by energy duality. The exceptional probability for the half-cell estimate is at most $2^K(C\eta)^{K/2}$. From (2),
$\Pr(1/(B\max z_i)>v)\le(C/v)^K$ for $v\ge4$. Integrating beyond $v\ge\max(4,2C)$ gives a bounded moment of each fixed order once $K$ is sufficiently large. By Hölder, the exceptional contribution to the $p$-norm of the diagonal is at most $C_p(1+B)e^{-c_pK}$. Hence
$$
          \big\|\|G(x,x)\|_{\rm op}\big\|_{L^p}\le C_p(1+B/s^3).       \tag{4}
$$
No lower bound on the infinite-volume bottom is required.

**Weighted energy.** Write $R_{ij}$ for the unitary transport from vertex $j$ to $i$. For $u=Gk$ and $F_i=\exp(\alpha d_*(i,\mathrm{supp}\,k)/\sqrt B)$, expansion edge by edge gives
$$
 \mathcal E(Fu)=\operatorname{Re}\langle F^2u,k\rangle+
       \sum_{\{i,j\}}(F_i-F_j)^2\operatorname{Re}\langle u_i,R_{ij}u_j\rangle .
$$
The first term is $\langle k,Gk\rangle$. Only good-good edges contribute to the second. For $0<\alpha\le1$, $(F_i-F_j)^2/(F_iF_j)\le C\alpha^2/B$. By (3) the absolute error is at most $C_\eta'\alpha^2\mathcal E(Fu)$. Choose $\alpha$ small and absorb to obtain, for every other source $h$,
$$
 |\langle h,Gk\rangle|\le
      \sqrt{2\langle F^{-1}h,G F^{-1}h\rangle\langle k,Gk\rangle}.   \tag{5}
$$
For two point sources take the supremum over unit colors. Use (4) at orders through $2p$ and Hölder on the short-cost event to prove the stated preliminary bound. This is a block-unitary version of a weighted energy calculation. Compare M. Filoche, S. Mayboroda and T. Tao, [§4, (4.1)–(4.2), Lemma 4.3 and Corollary 4.4](https://arxiv.org/pdf/2101.01672#page=14). Their double commutator follows by expanding the products of symmetric matrices. The sign step for a real Z-matrix and constant-sign entries would fail for general transports here. The good-cell form (3) pays for the absolute value instead.

## 3. A spatial prefactor by two first exits

Bounded $D$ already follows. For large $D$ put $R=\lfloor D/24\rfloor$. In the cube $|z-x|_\infty<R$ let $\pi_x$ be the ordinary simple random walk exit law. With $L_0$ the scalar Laplacian and $G_0$ its inverse off constants, zero on constants,
$$
                      \langle\pi_x,G_0\pi_x\rangle\le C/R .
$$
Indeed let $v$ be the Dirichlet inverse applied to $\delta_x$ inside this cube, extended by zero. Counting the exit step gives $\pi_x=\delta_x-L_0v$. Expansion gives $G_0(x,x)-v(x)+2s^{-3}\sum v$ for the left side. The sum is at most $R^2/2$ by symmetry of the inverse and comparison of the solution with right side one to $(R^2-(z_1-x_1)^2)/2$ in the cube. The first two terms approximate the same normalized integral of $[2\sum_i(1-\cos k_i)]^{-1}$. The torus diagonal is the periodic sum on $[-\pi,\pi]^3$ omitting zero. The cube diagonal is the midpoint sum on $[0,\pi]^3$ with $R$ subdivisions per axis, by the sine basis with squared center weights $R^{-3}$ on triples of odd indices and zero otherwise. Evenness equates the integrals. For either mesh $h$ the cells within $O(h)$ of zero cost $O(h)$ directly. On other cells the midpoint errors are bounded by $Ch^2$ times cell volume times the supremum of $|k|^{-4}$ there, by the Hessian. Summing costs $O(h)$.

When at least half the cells are good, write $g$ for uniform probability on good roots. Then $\langle g,G_0g\rangle\le C/s$ by $\|g\|_2^2\le C/s^3$ and the scalar Fourier eigenvalues. For any color source $h$ with $|h|\le\pi_x$,
$$
 |\langle h,f\rangle|\le\langle\pi_x,|f|\rangle
 \le \langle\pi_x-g,G_0(\pi_x-g)\rangle^{1/2}\mathcal E(f)^{1/2}+\langle g,|f|\rangle
 \le C(R^{-1}+B/s^3)^{1/2}\mathcal E(f)^{1/2}.
$$
Here the scalar energy of $|f|$ is at most $\mathcal E(f)$ and the root estimate bounds the last term. Thus $\langle h,Gh\rangle\le C(R^{-1}+B/s^3)$.

Each column of $G$ is covariantly harmonic off its source. Stop the averaging equation at first exit in both disjoint cubes, using self-adjointness for the second. This gives
$$
 G_{xy}=\sum_{z,w} H_{xz}G_{zw}H_{yw}^*,\qquad
 H_{xz}=E_x[\rho(U_{\rm path})1_{\{\text{exit at }z\}}],
 \qquad \|H_{xz}\|\le\pi_x(z).
$$
One may first stop at a bounded time and then pass to the limit on the finite cube. A unit-color matrix element is therefore $\langle h,Gk\rangle$ with sources bounded by the respective exit laws. Take $F=\exp(\alpha d_*(\,\cdot\,,\operatorname{supp}\pi_y)/\sqrt B)$. The same weighted energy identity gives $\mathcal E(FGk)\le2\langle k,Gk\rangle$ because $F=1$ on the second exit set. On $d_*\ge cD$ between the exit sets, apply the source inequality to $F^{-1}h$ after extracting $e^{-\alpha cD/\sqrt B}$. This proves the new prefactor.

The two exit sets are separated by ordinary distance at least $D-6R$. The path bound costs at most $CD^3 e^{-cD}$ by a union over starting cells on the first exit set only. On this failure with at least half good, use the point-source bound $C(1+B/s^3)$. Its extra factor at most $1+D$ is absorbed by exponential decay. On fewer than half good the preceding rare-event estimate absorbs the same polynomial factor by $D\le 3s/2$. [Finite algebra tests](exit193.py).


## 4. The tilt by any slow state, before or after waiting

Let $P$ be the physical stationary Markov transfer. Equivalently divide the symmetric Wilson operator by its true top, then conjugate by its positive unit Perron function as in [OM42](outside42.md), keeping the vertex gauge projection. Let $\pi$ be the stationary row law, and $\Pi_\lambda$ the projection on the entire band $[\lambda,1]$, $0<\lambda\le1$. If a nonnegative row reading $W$ has conditional expectation at most $a$ given the row exterior, then
$$
      \|\sqrt W\,P^{1/2}\|^2\le a,\qquad
      \|\sqrt W\,\Pi_\lambda\|^2\le a/\lambda .                     \tag{6}
$$
Indeed conditioning down to the preceding row gives $PW\le a$. For bounded $W$, the integral operator $\sqrt W P\sqrt W$ has norm at most $a$ by Schur with weight $\sqrt W$ on its positive support, using reversibility. It has the squared norm in the first bound. Truncate and use monotone convergence. The second bound follows by spectral inversion on the band.

In particular (1) holds against $|f|^2d\pi$ with an extra factor $\lambda^{-1/p}$ on the right for **every** unit $f\in\operatorname{Ran}\Pi_\lambda$. Use $W=\|G(x,y)\|^p$. No dimension or overlap enters. There is also a direct version after any number of previous steps applied to any input. For a nonzero normalized survivor $f$, even without a band restriction,
$$
           E_\pi W|Pf|^2\le a\langle f,Pf\rangle .
$$
For a spatial link unit derivative $D_e$ in a fixed invariant frame, $|D_e Pf|^2\le4\beta^2P|f|^2$ on invariant inputs. Indeed in temporal gauge differentiate the conditional ratio with kernel $e^{\beta X\cdot Y}$, whose centered score on one link has modulus at most $2\beta$. The true ground-state and spatial half factors on the other row are unchanged. For invariant $W$, this gives $E_\pi W|D_e Pf|^2\le4\beta^2 a\|f\|^2$ by reversibility. The same estimate for $D_e f$ on unit band states costs an extra $\lambda^{-2}$. These are absolute derivative bounds.

For the Gaussian cut let $F$ denote the factor mapping the Gaussian space to the row space as in LG192, divided by the square root of the actual top of the chosen row operator, so $FF^*$ has norm one. Formula (1) in the second experiment gives
$$
       0\le (F W F^*)(X,Y)\le a(FF^*)(X,Y)
$$
entrywise, with $a$ the right side of (1) to power $p$. Apply positive domination to absolute values of both test vectors. Thus $\|\sqrt W F^*\|^2\le a$, and the same band bound (6) holds for $F^*F$ by polar decomposition. This statement uses the positive **two-row** integral before spectral subtraction. It holds on the common Gaussian space for both the continuous and fixed-grid normalizations. The spatial grid itself has no Haar conditional law assumed here.

**A local consequence.** On adjoint colors define $(d_U u)_{ij}=u_i-\operatorname{Ad}(U_{ij})u_j$ on oriented positive links. The orthogonal projection on infinitesimal gauge motions in left coordinates is $d_U G d_U^*$, since $d_U^*d_U=L$. Each block is a sum of at most four endpoint terms with unitary factors. Thus (1) and (6) give exponential decay in the link separation in all the indicated moments for this projection too. For example, given a deterministic unit input on one link, the expected sum of norms of the output beyond distance $R$ under any such band state is at most
$$
      \frac{C}{\lambda}\left(B+\frac{B^{5/2}}{s^3}\right)
                                     e^{-cR/\sqrt B}.
$$
Sum shells of size $O((1+D)^2)$ with half the exponential reserved. The projection can be truncated in **output distance** in this sense. Computing a retained matrix element still involves the whole configuration. At $B=O(\log m)$, $s/m\to\infty$, $R=C_A\sqrt B\log m$ suffices for any prescribed inverse power $m^{-A}$ on bounded physical energies. This does not give a relative bound for a direction selected using the field or a gradient lower bound for scalars.

## 5. Removing exceptional configurations at the slowest rate

For a row event with the conditional bound $p_0<1$, use $W$ equal to its indicator. Delete the event at every row. With $M=1-W$, the new unnormalized transfer $MPM$ has the positive spectrum of $P^{1/2}MP^{1/2}$ by exchanging the factors, extending by zeros. The latter is below $P$ by a positive operator of norm at most $p_0$ by (6). Write $r_i,\theta_i$ for the ordered original and killed eigenvalues, starting with $r_0=1$. Min-max gives $0\le r_i-\theta_i\le p_0$. Thus
$$
  |r_i-\theta_i/\theta_0|
   =|(r_i-\theta_i)-(1-\theta_0)\theta_i/\theta_0|\le p_0.         \tag{7}
$$
The same argument for a Gaussian event uses $FMF^*$ directly. If both events are imposed together, first replace $FF^*$ by $FM_{\rm Gaussian}F^*$, then compress by $M_{\rm row}$, or reverse the order. Compression costs no increase of norm differences. The two errors add before top division, so (7) holds at their sum below one. No invariance of the top eigenvector through a nearly closing splitting is assumed.

For example on a polynomial spatial side $s$ at $\beta=O(\log m)$ take all spatial coordinate boxes of side lengths at least $b=\lceil C_A(\log m)^{1/3}\rceil$, including the periodic torus. Impose separately on both row types, in both representations,
$$
                   \lambda_{\min}(L_{\rm box})
             \ge c_A/(B+(\log m)^{2/3}).
$$
Use CL193 (1) with $r^2=\eta/B$, and its proof using (2) here for the Gaussian law. For $O(s^6)$ choices use the union bound. With $C_A$ large the combined probability cost is at most $m^{-A}$ for any fixed $A$ and fixed polynomial growth bound. Therefore for the **continuous** Wilson transfer with both deletions, and for the fixed grid with just the Gaussian deletion, the worst centered norm ratio after any prior wait and $\lceil mh\rceil$ further steps changes by at most $\lceil mh\rceil m^{-A}$ at fixed $h>0$. This is the second normalized eigenvalue to that power as in [SP192 (3)](spectrum192.md). The separately killed spaces each use their own top. Choosing $A>1$ suffices. For unrestricted volume growth use $\log(s+m)$ in both scales instead, or apply the volume-uniform local (1). A single lower for every box on an infinite slice is unavailable by CL193 §3.

There is a simultaneous heat statement. On a thermal circle of $j\ge8$ steps the ratio of unnormalized traces is the probability of avoiding all deletions on that circle, including the independent Gaussian cuts given their endpoints and frame variables. The union bound gives $[1-jp_0,1]$, using the combined cost. Normalizing the killed top costs at most $-j\log(1-p_0)$ in log heat, and the lower costs at most $-\log(1-jp_0)$ when $jp_0<1$. For the continuous experiment this preserves the physical logarithmic-period test of [GA30](activation30.md#limits-and-discrimination) when $jp_0=o(1)$. For the grid use only the Gaussian event. This comparison does not sum an absolute eigenvalue error over a growing number of levels.

**Controls.** For a positive symmetric two-phase chain tending to identity, append a new label at every row with conditional probability $b_i$ of rejection in phase $i$, independently given the phases. The kernel on pairs is $R_{ik}q_k(l)$ from $(i,j)$ to $(k,l)$, with $q_k(1)=b_k$. This lifts the positive semidefinite $R$ isometrically on phase functions and kills their orthogonal complement. Deletion has nonzero spectrum that of $\sqrt{1-b}\,R\sqrt{1-b}$ by the same factor exchange. With $b_+=p_0$, $b_-\downarrow0$ the normalized second-value error tends to $p_0$. With equal rejection it vanishes exactly. Marginal rarity alone also fails. For $P=(1-\epsilon)I+\epsilon\mathbf1\pi$ on two states with one arbitrarily rare, deleting that state gives rank one while $r_1=1-\epsilon$.

The rates in (1)–(7) allow a hidden slow scalar. Tensor the original chain with a refreshed sign of second value $e^{-E/m}$. All conditional color estimates persist, yet $E\to0$ defeats uniform contraction. A static sign adds a vacuum. With a uniformly gapped base and fixed $E>0$ the product stays gapped. The ordinary massless oscillator of SP192 also fails the required contraction. Independent replication costs one copy of log heat per copy, with the slowest centered eigenvalue unchanged on the unrestricted product. Selecting a common field and repeating its read does not give independent copies. Even for independent rows, to see an event of probability $p$ with fixed relative root mean square error $\epsilon$ by a frequency estimate takes at least $(1-p)/(p\epsilon^2)$ samples, by the Bernoulli variance. The exclusion bounds do not assume such sampling.

Next bound the **horizontal** scalar response on these retained configurations, or test whether its coupling to negative curvature prevents such a bound. The gauge projection in §4 removes only a kinematic nonlocality. A strict contraction on the physical complement, total nontrivial matching and simple continuum vacuum remain open. [Finite controls](green193.py) and [exit tests](exit193.py) exercise the algebra, without independent or formal verification.
