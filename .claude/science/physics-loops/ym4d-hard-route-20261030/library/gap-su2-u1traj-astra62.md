# Repo search

**CITED.** Row 1823, research text at `68515b89f`. I searched `origin/main` (`8b11ae2bb9`), `pr/10114`, `pr/10133`, `pr/10134` and `pr/10141`. The terms `U1-TRAJ`, `gap-su2-magsign`, `127/4096`, `flowed magnetic sign` and `sign of the flowed square` returned no lines on these refs. I also searched for Wilson flow, the Coulomb phase, Villain scaling, Garban–Sepúlveda, Fröhlich–Spencer, plaquette scores, Gaussian domination and Fourier discontinuity. A separate search for a principal-angle score or a Bianchi estimate for the flowed square returned no lines on the five refs.

- Main's `docs/PERIODIC_FINITE_CLOCK_VILLAIN_COVARIANCE_AND_OBSERVABLE_MASSLESSNESS_BOUNDED_THEOREM_NOTE_2026-09-14.md`, §§1 and 8–11, controls the curvature covariance and a bounded plaquette score for a periodic **finite cyclic** Villain law under the two bounds $\beta\ge2000$ and $N^2/(4\pi^2\beta)\ge2000$. Main's `docs/MASSIVE_WILSON_LOOP_CURVATURE_NONCOMPACT_COVARIANCE_AND_COMPACT_DEFECT_BOUNDS_BOUNDED_THEOREM_NOTE_2026-09-14.md`, near line 250, credits the implication from a directional Fourier discontinuity to nonsummability to Fröhlich and Spencer. Neither result gives the probability that the two flowed signs agree.
- `pr/10114` and `pr/10133`, `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/HINT2_55.md`, Lemma NOBS, show that exponentiating a non-Abelian Gaussian pure gradient can give strictly positive flowed plaquette energy at every finite flow time. This limits the use of the three-colour free comparison in 5D. The November 8 digest identifies the free retained-covariance assumptions in `pr/10141:research/ym4d/library/tp1.md`, lines 71–88. They concern a blocked background. [November 8 digest](prior/repo-search-2026-11-08.md)
- Searching for DeGrand–Toussaint currents gave main's `docs/MONOPOLE_DERIVED_NOTE.md`, lines 126–142. It distinguishes a bare string action from the free energy of a sector. The local `gap-mini-dualstep2-fable.md`, Lemma T, uses the cube Bianchi identity to bound a partition ratio for a prescribed SU(2) centre twist, conditional on (F3). The integer current here is sampled from the 4D cosine law. Main's `research/mass-gap/library/prior/gap-math-lit.md`, line 85, identifies the Villain Wilson-loop bound discussed below. [Cube comparison](gap-mini-dualstep2-fable.md) · [Literature reading](prior/gap-math-lit.md)
- In this lane, row 1814 defines the read and gives the bridge identity. Row 1817 proves rejection for each fixed compact box as the coupling tends to infinity. Its (12) shows that the small raw chart has probability tending to zero on the required sequence. Row 1820, Theorems 3A and 4B, gives rejection on that sequence for Gaussian fields under **linear** flow. Check 1821 distinguishes these limits. The target-specific prior file is absent. FINISH assigns this question to row 1823. The nearest registry entries concern all whole-slice tests (WMIX-SLICE) and a block posterior (R10). [Direction](gap-purity-direction3-astra62.md) · [Fixed box](gap-su2-magsign-astra62.md) · [Gaussian comparison](gap-su2-magsign-neon.md) · [Joint check](gap-su2-magsign-check-opus.md)

**Finding.** The compact Wilson ensemble gives the photon sign limit for spatial heat applied to the principal plaquette angles, equation (12). For Wilson flow itself, an agreement probability of at least $41/64$ with that sign on one slice would suffice, equation (17). That probability remains open.

## Work plan

1. Check the goal, finish rules, registry, SU2 ladder, and the four assigned rows. Use the outline index to locate the source definitions.
2. Fix the order of limits and recover the observable, the boundary conditions, and the accuracy needed for the strict bound.
3. Seek a volume-uniform estimate for compact Wilson U(1). Check its hypotheses and the effect of the flow on both translates. Test the same argument for 5D SU(2).
4. Check constants, quantifiers, citations, and the implication for S5 test 2. Record the outcome and its evidence grade.

## The limit and the literature

**CITED.** Fix the admissible release data $L,M,g_0$, then integers $r\ge1$ and $b\ge4$. With spacing $a=L^{-K}$, put $s=r/a$, $\ell=2048br$, $n=\ell/a$ and $u=n/512$. The spatial flow time is fixed at $r^2/8$ in physical units. It equals $s^2/8$ in the lattice ODE. The separation is $ua/2=2br$. Take $K\to\infty$ with $\beta=\beta_K\sim[11/(3\pi^2)]K\log L$. Use the short torus, no magnetic twist and the neutral sum over the three spatial half-turn generators. Keep the same numerical sequence in the 5D comparison, with four generators. [Row 1814, (1)–(3)](gap-purity-direction3-astra62.md) · [Check 1821, step 5](gap-su2-magsign-check-opus.md)

**CITED.** On the 4D compact law at lattice time $t$, evolve that spatial slice by minus the gradient of its cosine Wilson action. Let $W_{x,t}$ be its flowed $s\times s$ square in plane 12. Define
$$
 B_i(t)=n^{-3}\sum_x\cos(2\pi x_i/n)\,\operatorname{Im}W_{x,t},
 \qquad F_t=\operatorname{sgn}\big(B_1(t)^2-B_2(t)^2\big).
$$
The common orientation is valid because the axis exchange reverses the square and its power stays the same. Set the sign to zero at a tie. Row 1814 proves that these ties are null. For each fixed choice above, (U1-TRAJ) asks whether $\liminf_K C_K>127/4096$ for $C_K=\mathbb E_u[F_0 F_{u/2}]$. Its negation is $\liminf_K C_K\le127/4096$. At the equality boundary the values can approach the threshold from above. The bridge identity gives $C_K=\mathbb E_{\pi_u}m^2$. The proposed odds bound would give $C_K\le(63/64)(1/64)+1/64=127/4096$. Thus a strict lower margin rejects it for all sufficiently late $K$. [Row 1814, (2), (3) and (7)](gap-purity-direction3-astra62.md)

**CITED.** J. Fröhlich and T. Spencer, *Massless phases and symmetry restoration in Abelian gauge theories and spin systems*, Commun. Math. Phys. **83** (1982), 411–454, give a large-coupling perimeter lower bound and a massless field-strength channel. The on-file source reading distinguishes their detailed Villain proof from their stated Wilson extension. Their preprint §2.11, (2.90)–(2.92), uses a directional covariance comparison. The cited source reading treats fixed boundary data and an infinite-volume limit. It supplies no uniform two-slice theorem on the neutral torus. A. H. Guth, *Existence proof of a nonconfining phase in four-dimensional U(1) lattice gauge theory*, Phys. Rev. D **21** (1980), 2291–2307, gives a Coulomb-form Wilson-loop lower bound for the Villain action at $g^2<0.168$ in his convention. C. Garban and A. Sepúlveda, *Improved spin-wave estimate for Wilson loops in U(1) lattice gauge theory*, IMRN (2023), arXiv:2107.04021, Theorem 1.3, give an improved perimeter upper bound for Villain loops. Each result concerns different insertions or a different law. The claimed exponentially small relative stiffness correction for the **cosine** weight in row 1820 is **UNVERIFIED** here. The proof below uses the on-file comparison with free curvature. I verified the bibliographic references and scopes against the repository readings. The primary papers' proof details are **UNVERIFIED** in this row. [On-file literature reading](prior/gap-lit-u1.md) · [Fröhlich–Spencer](https://doi.org/10.1007/BF01213610) · [Guth](https://doi.org/10.1103/PhysRevD.21.2291) · [Garban–Sepúlveda](https://doi.org/10.1093/imrn/rnac356)

**CITED.** Sussman and Alpoge, with Claude and Codex as authors of their text, give the exact lattice curl projection at outline lines 1735–1762. I use that projection below. Their chart estimate GCB48 at 28085–28099 uses a Gaussian cutoff measure. CA-I 49495–49511 requires a separate background admission estimate to apply its operator theorem under Bałaban's gauge clauses. Neither passage compares the law of a flowed square with its Gaussian law. [Index, chunk 02](sa-index/chunk-02.md) · [Index, chunk 25](sa-index/chunk-25.md) · [Obligations](sa-index/obligations.md)

## A Gaussian projection in the compact Wilson law

**PROVED by hand.** Let $d$ be the spacetime coboundary from real links to real plaquettes on the short torus. Use counting measure for inner products. Write $P$ for the orthogonal projection onto $\operatorname{ran}d$. Write $f_p$ for the physical plaquette angle, including the electric cut, and $j_p=\sin f_p$. The density in each cut is proportional to $\exp(\beta\sum_p\cos f_p)$. The factor $\beta j_p$ is the derivative of the negative log weight with respect to this angle. Put $\epsilon_K=\max_p\mathbb E(1-\cos f_p)$. The neutral fine-energy estimate of row 1797 gives $\epsilon_K\to0$ on these rectangles. Only this qualitative limit is needed. Equation (4) below also gives it directly by Jensen's inequality on one plaquette. [Row 1797, (3) and the mean bound](gap-su2-cell2-astra62.md) · [Check 1802](gap-su2-cell2-astra62-check-opus.md)

For any real unit vector $h\in\operatorname{ran}d$, even one that varies with $K$, let $X_h=\sqrt\beta\langle h,j\rangle$. Then
$$
 \left|\mathbb E e^{itX_h}-e^{-t^2/2}\right|
 \le \epsilon_K(1-e^{-t^2/2}),\qquad
 \mathbb E X_h^{2m}\le(2m-1)!! \quad(m\ge1).                 \tag{1}
$$
Choose a real link vector $v$ with $dv=h$. Translate every link by the circle element $e^{izv_e}$. This preserves Haar in every cut. Differentiate the integral at $z=0$. For any smooth observable $G$ one obtains $\mathbb E(X_hG)=\beta^{-1/2}\mathbb E\partial_v G$. This identity survives the sum over cuts with their actual partition weights. For $G=e^{itX_h}$ it gives $\varphi'(t)=-t\mathbb E[e^{itX_h}\sum_p h_p^2\cos f_p]$. The sum differs from one by a nonnegative random variable with mean at most $\epsilon_K$. Multiply by $e^{t^2/2}$ and integrate from zero to $t$. This gives the first bound for both signs of $t$. Now take $G=X_h^{2m-1}$ and use $\sum h_p^2\cos f_p\le1$. Induction gives the moment bound. Thus a fixed number of projected coordinates with convergent Gram matrix converge jointly to a centred Gaussian with that matrix. Apply (1) to each normalized linear combination. Combinations whose norms tend to zero converge to zero in mean square.

**PROVED for the following comparison read in the actual compact measure.** First form the real exact two-form $Pj$ on the spacetime torus. On slice $t$ heat its spatial restriction for lattice time $T=s^2/8$. Sum this real curvature over each $s$-square. Call the resulting flux $V_{x,t}$. Form the two cosine-weighted means of $\sin V_{x,t}$ and compare their squared powers, just as in row 1814. Denote this sign by $F^P_t$. The projection uses all time slices. The original $F_t$ uses one slice.

To see the limit, let $w_{i,t}$ be the spacetime test that puts the spatial square weights on slice $t$, averages over the bases with weight $n^{-3}\cos(2\pi x_i/n)$, and vanishes on every other face. Take $i=1,2$ and the same 12 orientation for both means. Exchange of the axes reverses that orientation, which leaves the squared power unchanged. With $\lambda=4\sin^2(\pi/n)$ the test after spatial heat is $e^{-T\lambda}w_{i,t}$. The linear mean of $V$ is $\langle h_{i,t},j\rangle$, where $h_{i,t}=e^{-T\lambda}P w_{i,t}$. The covariances of the unit Gaussian on $\operatorname{ran}d$ are precisely the Gram entries of these tests. The common norm $H_K=\|h_{i,t}\|$ is bounded above and away from zero for fixed $b$. Indeed the square multiplier at this wave has magnitude $s|\sum_{l=0}^{s-1}e^{2\pi i l/n}|$. At temporal frequency zero the projection on the 12 component equals one. This term alone gives $H_K^2\ge e^{-2T\lambda}s^2|\sum_l e^{2\pi i l/n}|^2/(2n^3u)$, with positive limit since $s/n=1/(2048b)$. Different axes are orthogonal. For a fixed axis the temporal symbol is proportional to $\lambda/[\lambda+4\sin^2(k_0/2)]$. The normalized Gram entry at the midpoint is $\rho_K=\operatorname{sech}(u\operatorname{arsinh}(\sin(\pi/n)))\to\operatorname{sech}(\pi/512)$. These are the projection and the periodic Green function used in rows 1814 and 1820. [Outline index](sa-index/chunk-02.md) · [Row 1820, (4.1)](gap-su2-magsign-neon.md)

For a single unaveraged heated square the squared norm of its projected test equals its free variance at unit inverse coupling. It is bounded at fixed $b$ by the heat estimate in row 1820 §4.2. This also upper bounds $H_K^2$ by the triangle inequality. Since $Pj$ is exact, its spatial restriction is closed and the spatial Hodge heat used here agrees with the linear curvature flow on it. The sixth moment in (1) now gives $\sup_{x,t}\mathbb E|V_{x,t}|^6=O_b(\beta^{-3})$. The inequality $|\sin z-z|\le |z|^3/6$ bounds the root mean square error of each weighted mean by $O_b(\beta^{-3/2})$. Divide the four amplitudes by $H_K/\sqrt\beta$. Equation (1) gives two independent standard Gaussian pairs, each with midpoint correlation $\rho=\operatorname{sech}(\pi/512)$. The tie planes have zero limiting mass. The sign formula of row 1814 then gives
$$
 \lim_K\mathbb E_u[F^P_0F^P_{u/2}]
 =[(2/\pi)\arcsin\rho]^2>99/100 .                            \tag{2}
$$
Equation (2) uses the compact action, the actual neutral weights and both directions at the same wavelength. Identifying this spacetime projection with the actual spatial Wilson flow is a separate estimate.

## The cost of an integer magnetic current on the original torus

**PROVED by hand for the 4D cosine action.** Use the representative $\alpha_p\in(-\pi,\pi]$ of each physical plaquette. The oriented sum around a cube is $2\pi m_c$ with $m_c\in\mathbb Z$. The product of the cut signs around a cube is one. The dual edges with current $*m$ form an integer circulation since $d^2\alpha=0$. For any specified dual edge $e$, with a numerical constant $C$ independent of $K$,
$$
 \Pr((*m)_e\ne0)\le C(1+\beta)^{12}e^{-11\beta/2}.
                                                               \tag{3}
$$
In particular this is $O(n^{-2-\delta})$ on the prescribed trajectory. One can take $\delta=1/120$. With probability tending to one, every connected component of the current has at most 57 edges. Here connectivity means sharing a dual vertex.

First take any set $A$ of plaquettes. Remove their couplings. In the untwisted integral the Fourier expansion of $e^{\beta\cos\theta}$ has nonnegative coefficients. Keeping the constant Fourier coefficient $I_0(\beta)$ on each removed plaquette shows that the untwisted full integral is at least $I_0(\beta)^{|A|}$ times the untwisted integral after removal. All other surviving character products are nonnegative. In any cut, triangle inequality bounds the integral after removal by its untwisted value. The neutral denominator contains the untwisted full integral. Consequently
$$
 \mathbb E_{u}\exp\!\left[\beta\sum_{p\in A}(1-\cos\alpha_p)\right]
 \le 8[e^\beta/I_0(\beta)]^{|A|}.
                                                               \tag{4}
$$
This removal argument uses the same positive Wilson character expansion as rows 1801 and 1817. The earlier estimate (1817, (8)) flips the couplings of a set of faces close to $-1$. Here the energy can be spread over faces with positive cosine. The Fourier coefficients are nonnegative by expanding the two exponentials in $e^{\beta(e^{i\theta}+e^{-i\theta})/2}$. Integrating over $|\theta|\le(1+\beta)^{-1/2}$ gives $e^\beta/I_0(\beta)\le \pi e^{1/2}\sqrt{1+\beta}$.

A charged cube has $\sum_{\partial c}|\alpha_p|\ge2\pi$. For $k$ angles in $[0,\pi]$ with assigned sum, a minimum of $\sum (1-\cos x_i)$ either has an entry at $\pi$ or has all entries equal. For the sums and $k\ge3$ used here, an entry zero next to an interior entry cannot minimize, by moving some angle to the zero. At an interior stationary point all positive sines are equal. Two angles above $\pi/2$ give a negative second variation when varied oppositely. One such angle and $k-1$ complementary angles give a negative second variation when the latter share the compensating change equally. Angles at $\pi/2$ in the interior stationary case are all equal. These observations also apply after deleting any saturated entry.

By monotonicity in the sum, a lower bound for one charged cube is the minimum of $6(1-\cos(\pi/3))$, $2+5(1-\cos(\pi/5))$ and $4$. Each exceeds $11/4$ because $\cos(\pi/5)=(1+\sqrt5)/4<33/40$. Two charged cubes that share no plaquette therefore cost more than $11/2$.

Starting from the given charged dual edge, follow four edges **in total** along the directed current. At each vertex there is an outgoing current. Immediate reversal is impossible. The shortest periods exceed four at late $K$. If the first and third edges belong to a common plaquette, they are opposite sides, and the first three edges are consecutive sides of that square. Indeed they have distinct endpoints, and the connecting edge joins one endpoint of each. If also the second and fourth belong to a common plaquette, the fourth closes the square. Thus the four edges either contain a pair whose cubes have disjoint face sets, or surround one dual plaquette. In the square case the four cubes share the one central face. All twenty other faces are distinct. If the central angle has modulus $x$, each group of five outer faces has angle sum at least $2\pi-x$. Its energy is at least $\min\{2,5[1-\cos((2\pi-x)/5)]\}$. The total is therefore at least the minimum of $8$ and
$$
 1-\cos x+20[1-\cos((2\pi-x)/5)].
$$
This function decreases on $[0,\pi]$ because its derivative is at most $1-4\sin(\pi/5)<0$. Its value at $\pi$ is $2+20(1-\cos(\pi/5))>11/2$. In both cases the union of at most 24 faces pays $11/2$. There are only a bounded number of such paths from the root. Apply (4) and Markov's inequality to each union. This proves (3). On the given trajectory $(11/2)\,11/(3\pi^2)>2$ follows from $\pi^2<10$. A fixed power of $1+\beta$ uses less than this strict margin at late $K$.

For the component claim, select 58 connected edges from any component of size at least 58. A dual edge lies in six dual plaquettes. At most 18 other edges share one of those plaquettes with it. Greedy deletion produces four edges from the subset with pairwise disjoint primal face sets, since $58>3\cdot19$. Their union costs more than $11$. The number of shapes of fixed size through a prescribed root on this bounded-degree graph is bounded independently of $n$. Bound (4), applied to the 24 faces, gives a failure probability at most $C n^4(1+\beta)^{12}e^{-11\beta}$. It tends to zero since $11\cdot11/(3\pi^2)>4$.

**PROVED consequence for the two initial magnetic waves.** On the event $G$ that every component has at most 57 edges, there is an integer two-form $N$ with $dN=m$ and
$$
 \sup_p\mathbb E[\mathbf1_G|N_p|]=O(n^{-2-\delta}).
                                                               \tag{5}
$$
To construct it, lift each dual component to a box of bounded side in the cover. No such component winds at late $K$. Each dual edge has multiplicity at most three. Pair incoming and outgoing units at each vertex to write the component as a sum of closed walks of total length at most $3\cdot57$. Move coordinate steps of each walk into coordinate order. Each interchange of perpendicular steps contributes one signed unit plaquette. Opposite steps in the same direction cancel as oriented edges. The ordered closed walk reduces to zero. These fillings have bounded area, multiplicity and distance from their component, with absolute bounds. Dualize their sum, choosing orientations so $dN=m$. A face can receive a contribution only from a charged edge at bounded distance. There are a bounded number of such edges. This and (3) give (5). Ties in the construction can be settled by any fixed order.

Thus $\alpha-2\pi N$ is closed on $G$. Its component orthogonal to exact cochains is constant, by the torus Fourier decomposition. It pairs to zero with each $w=w_{i,t}$ of nonzero spatial frequency. Therefore
$$
 \langle w,\alpha\rangle-\langle Pw,\alpha\rangle
     =2\pi\langle (I-P)w,N\rangle \quad\hbox{on }G.             \tag{6}
$$
Here $\|w\|_1\le s^2$. Also $\|Pw\|_1\le C_b s^2$. To check the latter, take one of the two spatial Fourier exponentials in the cosine. Put $k=2\pi/n$, $\lambda=|e^{ik}-1|^2$ and let $g$ solve $(\lambda+\Delta_{\rm time})g=\delta_t$ on the time circle, with positive Laplacian. The projection has only the original spatial component with time profile $\lambda g$ and one time–space component with profile of magnitude $\sqrt\lambda\,|\nabla g|$. The Green function is nonnegative, decreases from its maximum to the antipode, and $\sum g=1/\lambda$. After translating the source to the origin its maximum there is $\coth(u\omega/2)/(2\sinh\omega)$ with $\omega=2\operatorname{arsinh}(\sqrt\lambda/2)$. Hence $\sum |\nabla g|\le2g(0)$ and $\sqrt\lambda\,g(0)$ stays bounded at this fixed aspect. The spatial coefficients of the square have total absolute weight at most $s^2$ for each exponential. This proves the bound. Equations (5)–(6) now give
$$
 \sqrt\beta\big(\langle w,\alpha\rangle-\langle Pw,\alpha\rangle\big)
       \longrightarrow0 \quad\text{in probability}.             \tag{7}
$$
The estimate uses no independence of currents. It controls the failure of closure of the **initial** principal curvature in these waves. The raw chart of row 1817 (12) can still fail with probability tending to one.

## Replacing the projected sine by the principal curvature

**PROVED by hand.** On the same compact cosine torus, for every real deterministic plaquette test $h$ and all sufficiently large $\beta$,
$$
 \mathbb E\langle h,\alpha-j\rangle^2\le C\beta^{-2}\|h\|_2^2,
 \qquad
 \mathbb E\exp(t\sqrt\beta\langle h,j\rangle)
       \le \exp(t^2\|h\|_2^2/2).                              \tag{8}
$$
The bounds are uniform for periods at least five. The discontinuity of the principal angle at $\pi$ enters in (10)–(11).

Write $b_m(B)=(2\pi)^{-1}\int_{-\pi}^{\pi}e^{B\cos x-imx}dx$, and write $b_m=b_m(\beta)$. Expanding the partition function gives a probability $Q$ on integer plaquette arrays $M$. Its weight is $\prod_p b_{M_p}$. Link integration imposes zero boundary on $M$. Summing the electric cut characters imposes their even parities. Each surviving weight is positive. For the second bound in (8), combine $\beta\cos x+t\sqrt\beta h_p\sin x$ into a shifted cosine of radius $R_p=(\beta^2+t^2\beta h_p^2)^{1/2}$. Dropping its Fourier phases bounds the partition function by the unshifted one at these radii, with the same parities. Pointwise comparison with the original integrand costs at most $e^{\sum(R_p-\beta)}\le e^{t^2\|h\|^2/2}$.

Put $g(x)=x-\sin x$ on $(-\pi,\pi]$. Define real $a_m$ by $i a_m b_m=\widehat{g e^{\beta\cos}}(m)$ with the same Fourier convention. At two distinct plaquettes, insertion of $g$ multiplies the corresponding two Fourier coefficients by $ia_{M_p}$ and $ia_{M_q}$. Hence
$$
 \mathbb E\langle h,g(\alpha)\rangle^2
 =\sum_p h_p^2\{\mathbb E g(\alpha_p)^2+\mathbb E_Q a_{M_p}^2\}
       -\mathbb E_Q\langle h,a_M\rangle^2.                     \tag{9}
$$
Fejér sums for the two inserted functions justify the identity at the branch cut. They converge almost everywhere and stay uniformly bounded on each fixed torus at fixed $\beta$. On the dual side the second-moment bounds proved next allow dominated convergence. Since $|g(x)|\le |x|^3/6$ and $x^2\le(\pi^2/2)(1-\cos x)$, (4) for one plaquette gives $\mathbb E g(\alpha_p)^2=O(\beta^{-5/2})$ by $y^3\le C e^y$ for $y\ge0$.

Two bounds on the dual marginal control $a_m$. Write $B_m=b_m(5\beta)$. Then
$$
 Q(M_p=m)\le 8\frac{b_m}{b_0},\qquad
 Q(M_p=m)\le8\frac{b_m}{b_0}\left(\frac{B_m}{b_0^5}\right)^4 .
                                                               \tag{10}
$$
For the first, fix $m$ in the positive dual series and drop the parities in its numerator. For the second, also expose the other five faces incident on each of the four edges of $p$. These four sets are disjoint. On each set the oriented sum of its five indices is prescribed to be $m$ or $-m$. Summing their weights with only that constraint gives $b_m(5\beta)$ by Fourier convolution. For either bound the remaining integral with prescribed link currents is bounded by the untwisted integral with the exposed faces removed, because its insertion is a character of modulus one. The denominator is at least one eighth of the untwisted partition function, and the latter includes the term with every exposed index zero. This proves (10).

Set $m\ge0$, $y=\operatorname{arsinh}(m/\beta)$, $S=(\beta^2+m^2)^{1/2}$ and $I_\beta(m)=my-S+\beta$. Translate the Fourier contour to $x-iy$. For the periodic uninserted integral,
$$
 c S^{-1/2}e^{\beta-I_\beta(m)}\le b_m\le C S^{-1/2}e^{\beta-I_\beta(m)}.       \tag{11}
$$
Indeed its horizontal amplitude after factoring out $e^{S-my}$ is $e^{-S(1-\cos x)}$, with phase $m(\sin x-x)$. The positive amplitude has integral between $c/\sqrt S$ and $C/\sqrt S$, by the two quadratic bounds on $1-\cos x$ on $[-\pi,\pi]$. Its normalized sixth moment in $x$ is at most $C/S^3$. The cosine of the phase has mean at least $1-Cm^2/S^3\ge1-C/\beta$. This proves (11) for large $\beta$. The same estimate holds with $5\beta$.

For the inserted integral the vertical sides contribute at most $C e^{-\beta}\min(y,1/m)$ when $m\ge1$. The jump of $z-\sin z$ across the two sides is $2\pi$, and their common weight has modulus $e^{-\beta\cosh v-mv}$ at height $-v$. For $m\le\beta^{2/3}$ the horizontal factor $|z-\sin z|$ is at most $C(|x|+y)^3$ on this contour. Dividing by (11) bounds the horizontal contribution to $|a_m|$ by $C(S^{-3/2}+y^3)\le C/\beta$. For larger $m$ the horizontal bound is $C(1+m/\beta)$, since $y\le m/\beta$ and $|\sin(x-iy)|\le\cosh y$. Its squared tail expectation is smaller than any inverse power of $\beta$, using the first bound in (10) and (11). In detail $I_\beta(m)=\beta f(m/\beta)$, where $f(x)=x\operatorname{arsinh}x-\sqrt{1+x^2}+1$. Integrating $f'(x)=\operatorname{arsinh}x$ gives $f(x)\ge c x^2$ on $[0,1]$ and $f(x)\ge c x$ above one. Thus the tail starts with exponential factor $e^{-c\beta^{1/3}}$.

The vertical term divided by $b_m$ alone can be large. Use the second bound in (10). After squaring that term its expectation is bounded by the sum, for $m\ge1$, of
$$
 C(1+\beta)^{11}\frac{\sqrt S}{m^2}
       \exp[-4\beta+I_\beta(m)-4I_{5\beta}(m)].
$$
This follows directly from (11) and $b_0\ge c e^\beta/\sqrt\beta$. The exponent is at most $-3\beta$. To see this, use $f(x)=\sup_v[xv-(\cosh v-1)]$. Taking a supremum first over $x$ gives
$$
 \sup_{x\ge0}[f(x)-20f(x/5)]
 \le \sup_{v\ge0}[20(\cosh(v/4)-1)-(\cosh v-1)]<1 .
$$
In the power series the quadratic coefficient is $1/8$. The quartic coefficient is $-(1-20/256)/24$, and all higher coefficients are negative. The maximum of the resulting quartic upper bound is less than one by completing the square. Finally $\sum_{m\ge1}\sqrt S/m^2\le C(1+\sqrt\beta)$. Negative $m$ have the same bounds, and $a_0=0$. We obtain $\sup_p\mathbb E_Q a_{M_p}^2\le C\beta^{-2}$. Equation (9) proves (8).

**PROVED.** The harmonic fluxes also become small on this trajectory. Let $\bar\alpha_{ij}$ denote the spacetime average of the $ij$ faces, and let $A_{ij}$ be the number of faces on one wrapping $ij$ plane. For the test $h$ computing $A_{ij}\bar\alpha_{ij}$ the norm is $A_{ij}/\sqrt{n^3u}$, bounded at this aspect. By (8), $A_{ij}\bar\alpha_{ij}=O_{\Pr}(\beta^{-1/2})$. By (5), $\mathbf1_G A_{ij}\overline{|N|}_{ij}=O_{L^1}(n^{-\delta})$. On $G$, the closed form $\alpha-2\pi N$ has the same period on every parallel plane by lattice Stokes. This period is $A_{ij}(\bar\alpha_{ij}-2\pi\bar N_{ij})$. The product of link plaquettes on a wrapping plane is one before including the cut. Thus its physical period is an integer multiple of $2\pi$ in a spatial plane, and is congruent to the chosen cut angle in a time–space plane. These discrete periods tend to zero in probability, hence all are zero with probability tending to one. On that event $G_0\subset G$ the cut is trivial and $\alpha-2\pi N$ is real exact. This conclusion uses the cut mixture throughout and includes the possible integer magnetic flux in the untwisted periodic link ensemble.

## A sign on one actual Wilson slice

**PROVED by hand.** Use the principal spatial plaquette angles $\alpha_s$ on that slice. Apply componentwise lattice heat $e^{-T\Delta_s}$ to it. Sum over the $s$-square and take the sine. Define $F^{\rm heat}$ by the same two powers as $F$. Then
$$
 \lim_K \mathbb E_u[F^{\rm heat}_0 F^{\rm heat}_{u/2}]
   =[(2/\pi)\arcsin\operatorname{sech}(\pi/512)]^2>99/100.      \tag{12}
$$
Both signs in (12) are functions of their own slices of the interacting compact ensemble. The single change to the measurement is the evolution of its curvature.

Here is the estimate that transfers (2). Let $w$ now denote the **unaveraged** test for one $s$-square, after spatial heat on slice $t$. Its $\ell^1$ norm is $s^2$ by positivity of the scalar heat kernel. Uniformly in the basepoint,
$$
 \|Pw\|_2\le C_b,\qquad \|Pw\|_1\le C_b s^2.                   \tag{13}
$$
For the first bound, Parseval gives $\|Pw\|_2^2=\langle w,Pw\rangle$. Each nonzero spatial wave contributes at most $C n^{-3}s^4 e^{-2T\lambda}\lambda g(0)$, using the Green function from (6). Since $\sqrt\lambda\,g(0)\le C$ and $\sqrt\lambda\le C|j|/n$, the sum is bounded by $C(s/n)^4\sum_j |j|e^{-c(s/n)^2|j|^2}$. This is finite uniformly at fixed $b$. For the second bound, expand in spatial Fourier modes with frequency indices $j$ chosen in $[-n/2,n/2]^3$. The area multiplier is at most $s^2$. Before putting back the normalization $n^{-3}$, its heat factor is at most $e^{-c(s/n)^2|j|^2}$, by the elementary sine lower bound. At each nonzero spatial wave, let $\lambda$ be the sum of the three squared forward-difference symbols. The spatial-to-spatial entries of $P$ applied to the time delta have magnitude bounded by $C\lambda g$. The time–space entries are bounded by $C\sqrt\lambda\,|\nabla g|$ with the same time Green function as in (6). Their time $\ell^1$ norms are bounded, since $u\omega$ at the lowest nonzero spatial wave is bounded away from zero. At zero spatial frequency the projection annihilates spatial inputs. The sum of $e^{-c(s/n)^2|j|^2}$ is bounded at fixed $b$. Taking the absolute spatial sum after inversion gives (13).

Let $V=\langle Pw,j\rangle$ and $U=\langle w,\alpha\rangle$. On $G_0$ exactness gives
$$
 U-V=\langle Pw,\alpha-j\rangle+2\pi\langle (I-P)w,N\rangle .
$$
By (5), (8) and (13), $\sup_{x,t}\mathbb E[\mathbf1_{G_0}|U-V|]\le C_b(\beta^{-1}+n^{-\delta})$. The sine is 1-Lipschitz. Averaging this inequality over square bases and using $\Pr(G_0^c)\to0$ shows that on the scale $H_K/\sqrt\beta$ all four sine means differ from those in (2) by a term tending to zero in probability. The Gaussian limit has zero mass on the two tie planes for each time. This proves (12).

## The nonlinear spatial flow

**PROVED reduction for the original read.** On $G_0$ start the real spatial lift at $a(0)=(\alpha-2\pi N)_s$. Use $D=d_s d_s^*$ and let $a(v)$ solve $\dot a=-D\sin a$. The initial exponentials are the physical plaquettes, so uniqueness of the gauge-flow ODE on plaquette phases gives their actual evolution. The lift stays closed. Hence $\Delta_s a=D a$ and
$$
 a(T)=e^{-T\Delta_s}a(0)+
       \int_0^T D e^{-(T-v)\Delta_s}[a(v)-\sin a(v)]\,dv.        \tag{14}
$$
The loop angle modulo $2\pi$ is the sum of $a(T)$ over the square, by Abelian lattice Stokes. For a square indicator $\chi_x$ denote the pairing of the integral with $\chi_x$ by $J_{x,t}$. Set $J=0$ off $G_0$. Equations (5) and (12) handle the initial term. In particular it suffices to prove this unsigned bound for one square averaged over its bases on each measured slice.
$$
 \sqrt\beta\; n^{-3}\sum_x\mathbb E[\mathbf1_{G_0}
                  |e^{iJ_{x,t}}-1|]\longrightarrow0
       \qquad(t=0,u/2).                                        \tag{15}
$$
Indeed the initial lift correction $2\pi N$ has expected absolute heated square sum on $G_0$ at most $C s^2 n^{-2-\delta}$. For any real $z,J$, $|\sin(z+J)-\sin z|\le|e^{iJ}-1|$. Markov's inequality and Gaussian tie nullity then carry (12) to the requested sign. Bound (15) asks for a local flux error with no sign, no midpoint product and no lower bound on any correlation. It can fail even when both model signs agree, for instance if both sine amplitudes reverse sign at each slice under a common angle shift of $\pi$. This observation only tests the logic of the sufficient condition.

**PROVED for the beginning of the flow.** The portion of $J$ from $0\le v\le v_*=(\log\beta)/192$ already meets (15), even with the absolute real flux error. Each row of $D$ has absolute sum at most 16 because each of the four boundary edges belongs to four spatial faces. From (4), $\sup_p\mathbb E|\alpha_p|^3\le C\beta^{-1}$, using $|\alpha_p|^3\le C(1-\cos\alpha_p)^{3/2}$. The local filling above is uniformly bounded and (5) controls its third moment on $G_0$. Minkowski's inequality in $L^3$, $|\sin a|\le |a|$ and Gronwall therefore give
$$
 \sup_p\mathbb E[\mathbf1_{G_0}|a_p(v)|^3]\le C\beta^{-1}e^{48v}.
$$
For $v\le T/2$, $\|D e^{-(T-v)\Delta_s}\chi_x\|_1\le C_b$. The Fourier proof of (13) now has one extra factor $\lambda$ and a heat time at least $s^2/16$. Specifically $s^2\lambda\le C(s/n)^2|j|^2$ in that sum. For all late $K$, $v_*\le T/2$. Since $|z-\sin z|\le |z|^3/6$, the expected early error, multiplied by $\sqrt\beta$, is at most $C_b(\log\beta)\beta^{-1/4}\to0$. The unestimated part of (14) now starts at a lattice time that itself tends to infinity.

### What remains after the smooth part of the flow is integrated

**PROVED.** Fix $\theta<\pi$, sufficiently close to $\pi$ as specified below. On either measured slice define
$$
 Q(v)=n^{-3}\mathbb E\!\left[\mathbf1_{G_0}
       \sum_{p\ {\rm spatial}}(1+|a_p(v)|)\,
                              \mathbf1_{\{|a_p(v)|>\theta\}}\right].
$$
This uses the continuous lift of (14), with its chosen initial filling. On both slices the square error satisfies
$$
 n^{-3}\sum_x\mathbb E[\mathbf1_{G_0}|J_{x,t}|]
 \le C_{b,\theta}\left[\beta^{-1}
     +\int_0^{T/2} Q(v)\,dv
     +\int_{T/2}^{T}\frac{s\,Q(v)}{\sqrt{1+T-v}}\,dv\right].    \tag{16}
$$
All constants precede $K$.

To prove (16), on $G_0$ take the co-closed, mean-zero spatial potential $A(0)=d_s^*\Delta_s^{-1}a(0)$, with the inverse zero on constants. The spatial periods vanish, so $d_sA(0)=a(0)$. Its mean squared norm per site satisfies
$$
 n^{-3}\mathbb E[\mathbf1_{G_0}\|A(0)\|_2^2]\le C/\beta.
$$
For the contribution of $\alpha$ each coordinate test of $d_s^*\Delta_s^{-1}$ has squared norm bounded by $C n^{-3}\sum_{k\ne0}1/\lambda(k)\le C$ in three spatial dimensions. To see the last bound, group indices $j$ by $l=\|j\|_\infty\ge1$. There are $O(l^2)$ at each $l$ and $\lambda\ge c l^2/n^2$. Apply (8) before restricting to $G_0$. For the contribution of $N$, the operator norm is at most $C n$, and $n^{-3}\mathbb E[\mathbf1_{G_0}\|N_s\|_2^2]\le C n^{-2-\delta}$ by the bounded local filling. This costs $O(n^{-\delta})=o(\beta^{-1})$.

Evolve $A$ by $\dot A=-d_s^*\sin a$. Then $d_sA=a$ and
$$
 \tfrac12\partial_v\|A\|_2^2=-\sum_p a_p\sin a_p,qquad
 \partial_v\sum_p(1-\cos a_p)=-\|d_s^*\sin a\|_2^2.
$$
Write $E(v)=n^{-3}\mathbb E[\mathbf1_{G_0}\sum_p(1-\cos a_p(v))]$. There is a finite $c_\theta$ with $1-\cos z\le c_\theta z\sin z$ for $|z|\le\theta$, since the quotient extends continuously with value $1/2$ at zero. Outside this interval the absolute loss in the inequality is at most $C_\theta(1+|z|)$. Likewise $|z-\sin z|\le C_\theta(1-\cos z)$ inside the interval. Integrating the first identity and using $\|A(v)\|^2\ge0$ gives
$$
 \int_0^{T/2} E(v)\,dv\le C_\theta\left[\beta^{-1}
                                     +\int_0^{T/2}Q(v)\,dv\right].
$$
The second identity makes $E$ decreasing, so $E(v)$ on $[T/2,T]$ is at most $2/T$ times this last integral.

Average the absolute pairings in (14) over the square bases. Translation of their deterministic kernels bounds the average by the integral of $C_\theta\|De^{-(T-v)\Delta_s}\chi\|_1(E(v)+Q(v))$. The early kernel norm is bounded as above. At any remaining heat time $z\ge0$ the norm is at most $C s/\sqrt{1+z}$. Indeed $d_s^*\chi$ has exactly $4s$ boundary edges. The $\ell^1$ norm of one difference of the scalar heat kernel is at most $C/\sqrt{1+z}$. For a proof, the one-dimensional infinite-line kernel $p_z$ is symmetric and decreasing on nonnegative indices. Its differences $p_z(j)-p_z(j+1)$, $j\ge0$, start nonnegative and obey the nearest-neighbour heat equation with an extra killing term at zero, so remain nonnegative. Their two-sided absolute sum is $2p_z(0)\le C/\sqrt{1+z}$ by the Fourier integral. Periodization and taking products in the other directions preserve the bound. Finally $\int_{T/2}^T s(1+T-v)^{-1/2}dv\le C T$ since $T=s^2/8$. These estimates prove (16).

**PROVED at the initial time.** One can choose $\theta$ so that $Q(0)=O(n^{-2-\delta'})$ for a fixed $\delta'>0$. In 4D each face lies in four cubes. Besides the central face their twenty faces are distinct. If its angle has modulus $x$, the signed sum on the other five faces of **each** cube is congruent to $x$ or $-x$ modulo $2\pi$, so their absolute angle sum is at least $x$. The local energy is at least $1-\cos x+4\min\{2,5(1-\cos(x/5))\}$. At $x=\pi$ this exceeds $11/2$ by the square-case energy bound used to prove (3). Continuity gives a fixed $\theta<\pi$ with the same lower bound for $x\in[\theta,\pi]$. Bound (4) on the 21 faces then gives the claimed rate for $\alpha_p$. If $N_p\ne0$, use (5) and its bounded multiplicity. This proves the assertion for the initial continuous lift. The proof at $v=0$ uses the 4D equilibrium density in (4). A corresponding bound on the evolved slice law is missing.

**PROVED comparison with a modified force.** On the above real lift, use $p(z)=\sin z$ for $|z|\le\theta$ and $p(z)=(\sin\theta/\theta)z$ outside. Use an arbitrary sign on $G_0^c$. This evolution has the same limiting sign correlation as (12). In fact $p$ is globally Lipschitz. Its potential $V(z)=\int_0^z p(y)dy$ obeys $c_\theta z^2\le V(z)\le C_\theta z^2$, $V(z)\le C_\theta z p(z)$ and $|z-p(z)|\le C_\theta V(z)$ on the real line. These inequalities follow on $[-\theta,\theta]$ by the bounded quotients above, and from the linear formula outside. The potential norm identity now uses $a p(a)$, and $\sum V(a)$ decreases at rate $-\|d_s^*p(a)\|_2^2$. The proof of (16) bounds the whole error by $C_{b,\theta}/\beta$. This comparison retains the sine force throughout a fixed interval as close to $(-\pi,\pi)$ as desired. Outside that interval it depends on the real lift.

**PROVED failure of a pointwise continuation argument.** Even from zero magnetic current and a trivial cut, the condition $|a_p|<\theta$ on an initial slice need not persist. Choose $\theta=\pi-\eta$ with $0<\eta\le1/64$ small enough for the preceding initial price. Put $a_{12}(x)=z_{x_1}$, all other spatial components zero. Set $z_0=\pi-2\eta$, $z_1=z_{n-1}=\pi/2$, and all remaining $z_i=-(z_0+\pi)/(n-3)$. Their sum vanishes. A periodic direction-2 link potential with forward differences $z_i$ realizes the data. Take the other directions trivial and repeat the slice in time. Initially $N=0$ is the empty filling. On these data (14)'s differential equation reduces exactly to
$$
 \dot z_i=\sin z_{i-1}+\sin z_{i+1}-2\sin z_i .
$$
All rates have absolute value at most four. Up to lattice time $1/16$ the two neighbours of $0$ stay within $1/4$ of $\pi/2$, so their sines are at least $31/32$. While $z_0$ lies in $[\pi-2\eta,\pi]$, it increases at rate at least $2(31/32-1/32)=15/8$. It crosses $\pi$ before $1/16$. The inequalities are strict on a neighbourhood of the initial data. This example rules out propagating the initial angle bound by a scalar maximum principle. It gives no lower bound on the measure of such a crossing on the trajectory.

**ARGUED.** The unproved term is the late-time flux error in (14). One sufficient estimate is that the two weighted integrals of $Q$ in (16) sum to $o(\beta^{-1/2})$. The first interval up to $v_*$ is already controlled. A signed estimate on the actual square sum could also suffice even when this absolute estimate loses cancellations. Total action dissipation bounds $E(v)$, but $1-\cos a$ vanishes at nonzero multiples of $2\pi$ in the lift. The four-cube price in (3) used the equilibrium weight of the original time plaquettes. The spatial flow treats the slices separately. I have no bound on the occurrence or persistence of the lifted excursions under that evolved law, and no lower bound on the sign mismatch that would prove the negation.

## A one-slice test for the original sign

**PROVED.** There is a less demanding route to the strict inequality. It allows the true and heated square amplitudes to differ at leading order. On the same compact Wilson slice put $H=F^{\rm heat}$ and $A_K=\mathbb E_u[F_0H_0]$. Then
$$
 \liminf_K |A_K|\ge 9/32
 \quad\Longrightarrow\quad
 \liminf_K \mathbb E_u[F_0F_{u/2}]\ge9/256>127/4096.            \tag{17}
$$
Thus a lower limit of at least $41/64$ for the one-slice agreement probability suffices. One may assign either binary sign to a heat tie. Equation (12) holds with that convention because the limiting tie probability is zero.

For a real neutral slice observable $Y$ write $m_Y$ for its conditional mean given the two boundary slices at times $-u/4,u/4$. The two half-circle interiors are independent given these endpoints. Reversibility gives the same conditional mean at the centre of each half. Row 1814 (7) therefore gives $C_Y=\mathbb E_u[Y_0Y_{u/2}]=\mathbb E m_Y^2$ for $Y=F,H$. Decompose the one-slice product by this conditional projection as in row 1817 (11). Two applications of Cauchy–Schwarz give
$$
 |A_K|\le\sqrt{C_F C_H}+\sqrt{(1-C_F)(1-C_H)}
         \le\sqrt{C_F}+\sqrt{1-C_H}.
$$
Equation (12) gives $\lim C_H>(255/256)^2$. Indeed $\operatorname{sech}x>\cos x$ for $0<x<\pi/2$, since $\tan x>\tanh x$ there and $\cosh x\cos x$ decreases from one. Thus $\limsup\sqrt{1-C_H}\le\sqrt{511}/256<3/32$. Subtract this from $9/32$ and square to obtain (17). A value $41/64$ for agreement gives $2(41/64)-1=9/32$. Conversely, a subsequence on which $C_F$ tends to a value at or below $127/4096$ must have absolute one-slice overlap below $9/32$ in the limit superior along it.

This test is sufficient only. For example, take two independent fair binary Markov chains on a time circle, with the symmetry reversing both spins. As their probability of a flip per step tends to zero on a fixed circle, each midpoint correlation tends to one and the one-slice overlap stays zero. For the Wilson law the open quantity in (17) is an overlap between two explicit functions of the **same** input, at the same fixed physical time of flow. The references above contain no bound of the required size.

## The five-dimensional comparison

**CITED.** Use four spatial directions, the four half-turn generators, the quaternion-valued transported square, and the numerical $\beta_K$ specified by rows 1814 and 1821. Row 1817 gives a compact fixed-box weak limit above $1/4$. Row 1820, Theorem 4B, gives a diagonal lower bound $16\operatorname{sech}^2(\pi/512)/(3\pi^2)>1/2$ in the three-colour Gaussian model with the specified path products. The reported five-dimensional Wilson phase observations of Creutz and of Knechtli, Luz and Rago are simulations of other observables. [Fixed-box proof](gap-su2-magsign-astra62.md) · [Theorem 4B](gap-su2-magsign-neon.md) · [On-file 5D literature reading](prior/gap-tests-lit.md)

**PROVED limitation of the Abelian shift used in (1).** On a flat slice take constant links $U_1=h$, $U_2=I$. Vary every direction-2 link to $e^{zX}$. The ordinary link increment is constant and its real curl is zero. The 12-plaquette becomes $h e^{zX}h^{-1}e^{-zX}$ with derivative $\operatorname{Ad}_h X-X$, which can be nonzero. In particular $h=i\sigma_1$, $X=i\sigma_2$ gives $-2X$. Thus the deterministic exact-form test in (1) does not describe the derivative of this compact measure. The transported measurement also reads the change of the path to the square. An interacting bound for these colour transports on the growing cube is missing. **GUESSED.** The 5D compact sign rejects on its trajectory. I have neither proved nor refuted the strict lower bound there.

## Ladder update

**PROVED, author hand argument.** In 4D the compact cosine law on the full trajectory rejects with a limit above $99/100$ for the principal-curvature heat read (12). The proof includes the neutral projection, integer defects and global fluxes. For the actual spatial Wilson force, (16) pays the regular part and identifies the remaining large-angle term.

**ARGUED.** S5 remains **UNDECIDED** on crux-card test 2. Rejection for the actual 4D compact $U(1)$ read and its 5D compact $SU(2)$ counterpart are both open. For 4D compact $U(1)$ the argument still needs the lower bound on one-slice agreement in (17), or direct control of the Wilson-flow error. The fixed-box and comparison results favour rejection. A proof of the 4D $SU(2)$ bridge estimate that reads the dimension is also open. All new estimates here are hand derivations. They have no independent proof check or Lean certificate, and this research row grants no status. [Crux card, §3](gap-purity-crux-card.md) · [SU2 ladder](ladders/SU2.md)

RESULT: U1-TRAJ remains open for Wilson flow. The 4D compact heat-flow comparison rejects above 99/100. The 5D compact trajectory remains open. S5 is undecided on test 2.
