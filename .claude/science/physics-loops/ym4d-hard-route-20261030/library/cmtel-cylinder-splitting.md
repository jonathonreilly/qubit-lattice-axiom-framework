# Row 2309 · Two time intervals on one calibrated SU(2) torus

Record revision `f4e2ffe6073d91725e02ced87e06dc52772c7bc4`. The question concerns the full periodic Wilson transfer on one spatial cube.

## First test · two levels

**PROVED by hand.** If the two one-step eigenvalues are 1 and $u$, put $x=u^{mD}$. The time-fold ratio is $(1+x)^2/(1+x^2)$. For $u=\exp(-1/D^2)$, the excited count at cube energy at most one is one for $D\ge1$, and the time-$D$ excited trace is $e^{-1/D}\le1$. For every fixed positive integer $m$, $x=e^{-m/D}\to1$, so the ratio tends to 2. For $u=\exp(-c/D)$ it is independent of $D$, with $x=e^{-mc}$, and decreases to 1 as $m$ increases. In fact the two-level pass is equivalent to $x^2-4x+1\ge0$, hence to $mc\ge\log(2+\sqrt3)$ in this model. This spectrum also has bounded count and bounded time-$D$ excited trace. Choose $c=\log2$, $m=2$. The second ratio is $25/17<3/2$ at every $D$, while its one-shape expression (9) at ordinary time is $u^{D/2}u^{D/2}=1/2>1/6000$. This compares the tests on the stated model spectra. **CITED** for the one-shape definition and cutoff, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtej-cruxledger-openai.md`, lines 148–154.

**GUESSED diagnostic, recorded before the run.** At fixed $m=2$ the first ratio should approach 2 from below while the second stays at $25/17$. A projected time boundary which forgets one independent almost-vacuum label should give a misleadingly good overlap. The test of that mechanism must also measure what its periodic closure costs.

**CHECKED by the author, numerical guide.** At $D=8,128,2048$ the first ratio was $1.96954363,1.99987794,1.99999952$. The second was $1.47058824$ in every case. Both counts were one. Script and complete output are `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtel-cylinder-splitting/controls.py` and `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtel-cylinder-splitting/controls.out`.

## The full Wilson transfer and what a pass means

**CITED, checked by OpenAI Codex in row 2306.** Fix a sufficiently large admissible odd $L$, the single pair $M,\delta$ from the Sussman–Alpöge (SA) construction in row 2306, and then one $0<g_0<\delta$. Use $\beta_k=\mathrm{betaAt}(L,M,k,g_0)$. On a whole tail of $k$ the same run table gives $y\le x_k\le W$ for the terminal inverse coupling and $|x_{j+1}-x_j|\le 2B$ for $0\le j<k$, with $x_0=\beta_k$. Choose $32L\mid r$ with $r/4>n_*$. Set $b=L^k$, $D=rb$, $a=b^{-1}$. In particular $x_{k-1}\le W+2B$ for $k\ge1$ and $\beta_k\le W+2kB=O(\log D)$. For the full spatial cube $\theta(D)\le C=\exp(S_0 r^4/8)-1$ on that tail. Here $C$ is only required to be finite. The same $r,M,\delta,g_0$ are used at both time lengths. Sources are `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtek-checkuvanchor-astra62.md`, lines 70–96 and 98–112, and `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtek-checkslowlevels-astra62.md`, lines 114–118 and 143–166. [SA, run and one-step estimate, lines 16–17 and 108–112](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/ContinuumLimit/RunAboveTheFloor.lean#L108-L112).

**PROVED by hand.** Write $dx$ for product Haar on the $3D^3$ positive spatial links of a slice and $s(x)$ for the square root of its spatial Wilson weight. One layer has kernel

$$
 T(x,y)=s(x)s(y)\int\prod_{e=(v,w)}e^{-\beta_k(1-\operatorname{Re\,tr}[x_e(h_v y_e h_w^{-1})^{-1}]/2)}\,dh.
$$

The integral is over a vertex Haar gauge at the interface. Each temporal plaquette appears once. The two half weights at a shared slice restore every spatial plaquette there. Convolution gives the Haar kernel $T_t$ of $T^t$. In particular two actual open $t$-intervals sew to $Z(D^3\times 2t)=\int T_t(x,y)T_t(y,x)\,dx\,dy$, with $Z(D^3\times t)=\int T_t(x,x)\,dx$. Periodic closure integrates every pin including the temporal gauge across the seam. The positive semidefinite electric operator follows by expanding the exponential of the quaternion dot product into tensor Gram kernels. The diagonal of the electric Gram kernel is one, hence its feature map has finite integrated squared norm and it is trace class. Spatial multiplication and the commuting orthogonal gauge projection preserve trace class and positivity. The kernel is strictly positive and continuous. The Rayleigh quotient improves under absolute value for a real sign-changing maximizer, and the eigen-equation makes a nonnegative top eigenfunction strictly positive. This gives a unique normalized vacuum $\psi$, $\lambda_0>0$. All three spatial centre flips commute with $T$ and preserve $\psi$. Keeping the whole slice in these formulas includes each centre character and all multiplicities. The kernel on the larger link space kills the gauge-noninvariant complement. **CITED** for the earlier constructions, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtek-checkslowlevels-astra62.md`, lines 17–38, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-solve38-astra62.md`, lines 127–135, and `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-checkcrossing-opus.md`, lines 52–65 and 109–135. The replica identity and the earlier neutral open-cylinder equivalence are prior work.

**PROVED by hand, same-set equivalence.** For $v_i=(\lambda_i/\lambda_0)^{mD}$, including $v_0=1$, write $s=\sum_i v_i$. Then $1\le\sum_i v_i^2\le s$ and $R_k(m)=s^2/\sum_i v_i^2$. Thus $s\le R_k(m)\le s^2$. On any infinite set where one fixed $m$ passes, $v_1\le s-1\le1/2$, giving $E_{1,k}=-D\log(\lambda_1/\lambda_0)\ge(\log2)/m$. Conversely, if $E_{1,k}\ge c>0$ on the common set, then

$$
 \theta(mD)\le e^{-(m-1)c}\theta(D)\le C e^{-(m-1)c}.
$$
Choose one integer $m$ such that the last quantity is at most $\sqrt{3/2}-1$. This proves the fold bound on the same late indices. Dropping a finite prefix preserves infinitude, or the constant can be enlarged for that prefix. Rank one gives $R=1$ for every $m$ and no excited level. It can be included using $E_1=+\infty$. A bound in physical energy divides $E_1$ by $r$.

**PROVED by hand, volume control.** For a continuum free massless scalar on a spatial torus of side $r$, remove the spatial zero oscillator on every slice. Nonzero momenta have energies $2\pi|n|/r$, $n\in\mathbb Z^3\setminus\{0\}$. The vacuum-normalized thermal trace at time $mr$ is $\prod_{n\ne0}(1-e^{-2\pi m|n|})^{-1}$, counting a real sine and cosine for a conjugate pair. Its log tends to zero as $m\to\infty$ by domination by the summable $m=1$ series. Summability follows from $-\log(1-x)\le x/(1-x)$ and exponential decay in $|n|$. It passes the fixed-aspect fold for sufficiently large fixed $m$ whereas its first energy vanishes as $r\to\infty$. On the lattice the same domination holds with $D\omega(2\pi n/D)\ge c_*|n|$ uniformly on centered representatives. Here $\omega(p)=2\operatorname{arsinh}\sqrt{\sum_i\sin^2(p_i/2)}$, and $\omega(p)/|p|$ has a positive minimum after extension at zero on the Brillouin cube. This also gives one fixed $m$ across refinements. **CITED** for the oscillator normalization and dispersion, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtek-checkslowlevels-astra62.md`, lines 178–193.

## Sewing calibrated cubes with their actual SA histories

**PROVED by hand.** Start with $n$ independent Wilson $D^4$ cubes. For $n\ge1$, in cube $j$ let $x_j$ be the spatial configuration at fine time zero, $y_j$ the configuration at time $D-1$, and $h_j$ the temporal links at that last interface. Let $w(y,h,x)$ be the product of the $3D^3$ temporal plaquette weights there, with the convention in $T$ above. Extend each cube by its normalized $k$-step SA history conditional on its fine field. With $x_n=x_0$, put

$$
 J_{n,k}=\mathbb E_{\mathrm{cube}^{\otimes n}}\prod_{j=0}^{n-1}
        \frac{w(y_j,h_j,x_{j+1})}{w(y_j,h_j,x_j)} .
 \qquad
 Z(D^3\times nD)= Z(D^4)^n J_{n,k}.                                      \tag{1}
$$

Indeed multiplying by the displayed ratios replaces exactly the plaquettes that close each cube. Spatial plaquettes and all other temporal plaquettes occur once on the resulting tube. All old and new interface links still have Haar probability as reference. The old denominators are strictly positive. Integrating the attached histories gives one for each fine configuration. Thus (1) uses actual Wilson intervals of $r$ release units and works for $n=m,2m$ with the same sewing rule. The factor $Z(D^4)^n$ cancels exactly. The cyclic product retains histories going around the whole time circle. Adjacent factors share the fine data of a cube, even after conditioning on its top field.

**PROVED by hand from the pinned bond formula.** Write $\alpha=p.\mathrm{coupling}$ for the fixed parameter in the SA averaging kernel. At the last step, conditional on the penultimate field and an admissible base, each output bond $g$ has Haar density

$$
 f_H(g)=\frac{\exp[\alpha x_{k-1}\operatorname{Re}(Hg^{-1})]}
                    {\int \exp[\alpha x_{k-1}\operatorname{Re}(Hu^{-1})]\,du},
 \qquad \|H\|\le1.
$$
Here $H$ is the mean quaternion of the selected path holonomies, zero for an empty list. The denominator is the release's `partitionFn` at $\alpha x_{k-1}\|H\|$, by Haar rotation. Both numerator and denominator are in $[e^{-A},e^A]$ for $A=\alpha(W+2B)$. Conditional on that base the bonds are independent. Summing the allowed bases uses the reciprocal of their actual cardinality for that field. The set is nonempty on the admissible table. Integrate out the unused bonds and then the normalized preceding levels. Consequently the whole terminal **spatial slice** $Z$ of $d=3r^3$ bonds has conditional density in

$$
                  [\ell,\ell^{-1}],\qquad \ell=\exp(-2Ad)>0                 \tag{2}
$$
against product Haar, uniformly in $k$. This holds given the original fine field and also after a mixture over such fields. In (1) the seam factor depends only on the fine field, so (2) survives the actual change of closing condition. Even conditioning on other top bonds in the cube only changes the mixing law over penultimate histories and bases. Bound (2) concerns an output law of spatial bonds. The incoming fine histories still enter the temporal plaquette ratio in (1). **CITED**, [SA bond, base average and field integral, lines 52–78](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/ClusterExpansionOfAStep/LumpsOnATorus.lean#L52-L78), [norm of the contour mean, lines 10–34](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/ResponseInTheExpansion/SizeOfTheMeanOfABond.lean#L10-L34), [existence of bases, lines 358–373](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/ClusterExpansionOfAStep/BasesExistProof.lean#L358-L373), [normalized bond product, lines 53–112](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/ClusterExpansionOfAStep/TheMeanKernelHasMassOneProofForm.lean#L53-L112), and [joint law along blocking depth, lines 11–49](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/ResponseInTheExpansion/JointLawOfTheChain.lean#L11-L49).

**PROVED by hand, marked Wilson intervals.** Let $\mu_x$ be the probability obtained by dividing the unnormalized pinned Wilson integral, with its conditional SA history attached, by $T_D(x,x)$. In that cube put $F(v)=w(y,h,v)/w(y,h,x)$ with the last layer $(y,h)$ as in (1). The true marked $D$-interval with fine ends $x,v$ has kernel, as a measure in $z$,

$$
 T_D(x,v)\,q_{x,v}(dz)
   =\frac{s(v)}{s(x)}T_D(x,x)\,\mathbb E_{\mu_x}[F(v)\,{\bf1}_{Z\in dz}].
                                                                            \tag{2a}
$$
In this notation the mark is drawn using the original cube closing at $x$ before the temporal weights are changed. In the bridge it is given this same conditional sampling rule on its fine links. To verify the formula, replacing the last temporal weight opens the cube at $v$. The pinned cube had spatial factor $s(x)^2$ at its cut. Multiplication by $s(v)/s(x)$ restores $s(x)s(v)$ at the two exposed ends. Integrating (2a) in $z$ yields exactly $T_D(x,v)$. Thus $q_{x,v}$ uses the conditional tilt by $F(v)/\mathbb E_{\mu_x}F(v)$. The closed-cube law at this incoming pin is $q_{x,x}$. Both are bounded as in (2) because the tilt depends on fine links alone.

For example the true two-interval join, marked at both intervals, has measure

$$
  \int dx\,dv\, T_D(x,v)^2 q_{x,v}(dz)q_{v,x}(dz').
$$
This also follows from (1) with $n=2$. The two half-weight corrections at each pin cancel in the cyclic product. At general $n$ these marked kernels are multiplied around the circle with each entire fine pin shared by its two neighbors. The ratio $q_{x,v}/q_{x,x}$ is bounded between $\ell^2$ and $\ell^{-2}$ relative to their common Haar reference, but marginalizing the last-step noise on each actual bridge costs exactly zero. It is the subsequent identification or independent redrawing of *fine* pins that changes a trace. The marked kernels therefore locate the fine variable still shared by the two blocks after the terminal bond estimate.

**CHECKED by the author against the pinned source.** The state of this recursion is a field on a whole torus, with site type `Fin 4 → ZMod n`. The expansion at cold fields uses $\log D(U)-\log D(1)$, and at general fields the hull representation retains $D(1)$, a sum over admissible hulls, integrals over their labels, a sum of local densities, and factors for connected hull components. A component meeting both sides of a proposed time cut has one shared label integral. The locality comparison of the densities requires agreement of fields and labels in a box, with its diameter smaller than both torus periods. The cited free-energy theorem compares two cubic sides and carries a volume-size error. Reading the recursion as a time transition on the last spatial slice would require factorizing these shared terms and tracking the scalar. For example, for a proposed rectangular density divided by its value $d_{n,k}(1)$ at the trivial field, the term $2\log d_{m,k}(1)-\log d_{2m,k}(1)$ must still be included. A common term linear in $n$ cancels. With arbitrary log errors bounded by $\varepsilon_k(n)$ the fold costs up to $2\varepsilon_k(m)+\varepsilon_k(2m)$. Formula (1) avoids assigning an unknown rectangular normalization. Using just $|\log[w(y,h,x')/w(y,h,x)]|\le 2\beta_k(3D^3)$ there costs order $n\beta_k D^3$, far above $\log(3/2)$. **CITED**, [field and level action, lines 30–44, 83–101](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/ClusterExpansionOfAStep/FieldsOnATorus.lean#L30-L101), [cold and hull expansions, lines 29–51, 118–146, 153–189, 197–210](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/ClusterExpansionOfAStep/EffectiveDensityOfAStep.lean#L29-L210), [chain integral and positive density, lines 13–36](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/ClusterExpansionOfAStep/TheFlowIsTheLawOfTheChain.lean#L13-L36), and [free-energy statement, lines 6–15](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82fc79466b4a2faad9ec032b637445/YM4%20Lean/YangMills/Construction/FreeEnergiesOfTheFlow/GrowthOfTheFreeEnergy.lean#L6-L15).

## A uniform estimate on part of the sewn Wilson trace

**PROVED by hand.** On a fine spatial slice retain the holonomy of *each* straight edge of the $r^3$ periodic coarse grid. An edge is a string of $b=L^k$ fine links. Denote the vector of all $d=3r^3$ holonomies by $Y$. It includes the edges that close across the periodic spatial cuts. Let $\pi(dx)=\psi(x)^2dx$ and define the normalized physical transition density and operator by

$$
 p_t(x,u)=\frac{T_t(x,u)}{\lambda_0^t\psi(x)\psi(u)},\qquad
 P_tf(x)=\int p_t(x,u) f(u)\,\pi(du).
$$

The eigen-equation makes $P_t$ Markov, and symmetry gives reversibility. Ground-state conjugation sends $(T/\lambda_0)^t$ to $P_t$. Equivalently the joint law $\pi(dx)P_t(x,du)$ is the fixed-$k$ limit of $T_t(x,u)T_j(u,x)\,dx\,du/Z(D^3\times(j+t))$ as $j\to\infty$. Indeed the normalized powers converge in Hilbert–Schmidt norm to the simple vacuum projection by summing the squared eigenvalue ratios, and $Z(D^3\times(j+t))/\lambda_0^{j+t}\to1$. This gives convergence of the joint densities in $L^1$ by Cauchy–Schwarz against $T_t$. The construction uses only a fixed-cutoff limit. Write $\Pi$ for projection onto constants in $L^2(\pi)$ and $\Pi_Y$ for conditional expectation given $Y$. There is a sequence $\rho_k=o(D^{-N})$ for every fixed $N>0$ such that, on the common tail,

$$
 G_k(2t):=\|\,\Pi_Y P_t-\Pi\,\|_{\rm HS}^2\le \rho_k^2
                     \qquad\text{for every integer }t\ge1.                  \tag{3}
$$
This estimates the sum of the excited weights accessible to **all** square-integrable readings of those links, including arbitrary products and spatial windings. The terminal SA slice and this bare grid are distinct observations.

**Proof of (3).** Use a stationary Wilson path with the two indicated slices at times $0,t$. One can use the finite interval from $-1$ to $t+1$ with factors $\psi$ at the two ends, the ordinary Wilson layer kernels inside, and overall factor $\lambda_0^{-(t+2)}$. Integrating its ends gives $\pi(dx)P_t(x,du)$. Keep the temporal Haar links before their integrations. At time $t$ choose the $b-2$ interior links of each grid path, omitting its first and last link. For $b\ge5$, no plaquette contains two chosen links. Parallel edges of a spatial plaquette differ by one in a transverse coordinate, which must be zero modulo $b$ for each chosen edge. Perpendicular edges share a vertex. Both endpoints of a chosen $i$-edge have nonzero $i$-coordinate modulo $b$, whereas a chosen $j$-edge with $j\ne i$ lies in coordinate $i=0$ modulo $b$. A temporal plaquette has just one spatial edge in this slice. The residue argument holds across the periodic cuts. Condition on all remaining links, in particular the full slice at time zero. Each of the chosen links appears in at most six plaquettes. The conditional law is a product of translates of Haar densities $h_\kappa(g)=e^{\kappa\operatorname{Re}g}/\int e^{\kappa\operatorname{Re}u}\,du$ with $0\le\kappa\le B_k=6\beta_k$. Indeed the real half-trace of each plaquette is a real linear functional of the selected unit quaternion, also for an inverse traversal. The total staple vector has norm at most six. All spatial weights at $t$ are whole weights because it is an interior slice. The factors $\psi$ are at other slices. This uses the Wilson action on the original links. **CITED** for the private-link argument on neutral cylinder events and its check, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-nexito-astra62.md`, lines 110–137, and `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-checkcrossing-opus.md`, lines 76–107.

For completeness, let $N_k=\lceil\pi\sqrt{1+B_k}\rceil$ (the ceiling uses the circle constant). On the class-angle ball $\vartheta\le1/\sqrt{1+B_k}$, $h_\kappa\ge e^{-1/2}$ by $1-\cos\vartheta\le\vartheta^2/2$. The principal $N_k$th root of a Haar quaternion lies in this ball, with density at most $N_k^3$ relative to Haar. In angle and axis coordinates its radial Jacobian is $N_k\sin^2(N_k\vartheta)/\sin^2\vartheta$, bounded by $N_k^3$. The ambiguity at angle $\pi$ is Haar null. For a mean-zero $f$, telescope $N_k$ unitary right translations and integrate. This gives

$$
 2\|f\|_2^2=\int\|R_g f-f\|_2^2\,dg
 \ \le\ N_k^5\int_{\vartheta\le1/\sqrt{1+B_k}}\|R_u f-f\|_2^2\,du .
$$
Hence convolution by $h_\kappa$ has centered norm at most $q_k=1-e^{-1/2}/N_k^5$, by the reversible Dirichlet form and positivity of its exponential dot-product Gram kernel. A translation of the density has the same centered norm. Each $h_\kappa$ is central and $\|h_\kappa-1\|_2\le e^{B_k}$ from $\sup h_\kappa\le e^{2B_k}$. Given the exterior, each path product has the translated convolution density of its $b-2$ independent draws. Fixed intervening transports commute through central convolutions up to a translation. Removing the Haar constant, use the first and last centered densities in $L^2$, Cauchy–Schwarz for their convolution, and the centered norm on the other $b-4$ factors. The density differs from one pointwise by at most

$$
                    s_k=e^{2B_k}q_k^{\,b-4}.
$$
Since $B_k=O(\log D)$ and $b=D/r$, this is $o(D^{-N})$ for every fixed $N>0$. The $d$ paths have disjoint random links in this conditional calculation. Thus the joint density is bounded by $a_k=(1-s_k)^d$ and $b_k'=(1+s_k)^d$ below and above, respectively, at late $k$. No independence of overlapping *observables* made from these paths is required.

Integrate the exterior to get the same two bounds against product Haar for the law of $Y(X_t)$ given $X_0=x$, for $\pi$-almost every $x$, and for its stationary marginal $\nu_Y$. Their likelihood ratio differs from one by at most $\rho_k=b_k'/a_k-1$. This joint likelihood minus one is the kernel of $P_t\Pi_Y-\Pi$ viewed from $L^2(\nu_Y)$ to $L^2(\pi)$. Squaring and integrating proves (3), also for its adjoint. This step converts the pointwise density estimate into a trace estimate with no multiplicity factor.

**PROVED by hand, remaining allowance at the actual cut.** For $t=nD/2$ and $\pi_y=\pi(\,\cdot\mid Y=y)$ define

$$
 H_{n,k}=\frac12\int \pi(dx)\,\nu_Y(dy)\,\pi_y(du)\,\pi_y(dv)
                  [p_t(x,u)-p_t(x,v)]^2 .                                 \tag{4}
$$
All objects here are defined by the original full transfer. The expression is the variance of its half-cylinder density when the coarse links at its endpoint are held fixed. The integral of $(p_t-1)^2$ against $\pi\otimes\pi$ equals $\|P_t-\Pi\|_{\rm HS}^2=\theta(2t)$. The law of total variance at the endpoint splits this square exactly as

$$
 \theta(nD)=G_k(nD)+H_{n,k}.
$$
In particular, for any orthonormal excited eigenbasis $f_i$ of the normalized transfer, $\sum_{i>0:E_{i,k}\le E}\|\Pi_Y f_i\|^2\le e^E\rho_k^2$ by (3) at $2t=D$. If almost-vacua occur, the sum of their squared projection norms on this grid algebra vanishes along that sequence. There is a quantitative estimate directly on the requested logarithm. Put $J^H_{m,k}=2\log(1+H_{m,k})-\log(1+H_{2m,k})$. Then

$$
 -\log(1+\rho_k^2)\ \le\ \log R_k(m)-J^H_{m,k}
                    \le\ 2\log(1+\rho_k^2).                                \tag{5}
$$

Indeed each log trace has a nonnegative omitted term $\log(1+G_k(nD)/(1+H_{n,k}))\le\log(1+\rho_k^2)$. The sufficient remaining budget on $J^H_{m,k}$ is $\log(3/2)-2\log(1+\rho_k^2)$. A simpler sufficient bound on one positive integral is $H_{m,k}\le\sqrt{3/2}-1-\rho_k^2$. The time separation in (3) is uniform, so the same estimate applies at both lengths for any choice of fixed $m$.

**PROVED by hand, the high-energy part of (4).** Write $E_{i,k}=-D\log(\lambda_i/\lambda_0)$ for each positive excited eigenvalue. At the same $\beta_k$ let $\Phi_j(s)=j^4\log Z(s^4)-\log Z((js)^4)$. The spatial-doubling estimate at the quarter side gives
$\theta(D/4)\le\exp(\Phi_4(D/4)/2)-1\le C_{1/4}$, with
$C_{1/4}=\exp([16 S_0(r/4)^4+S_0(r/2)^4]/2)-1$. In the eight successive doublings from $D/4$ to $D$ in all four directions, double the three spatial directions twice each before time. The seventh defect has weight two and bounds $\log(1+\theta(D/4))$ from below on the spatial $D^3$ cube. All other defects are nonnegative by the same trace inequality. The two pressure bounds apply since $\Phi_4(s)=16\Phi_2(s)+\Phi_2(2s)$ and $r/4$ exceeds the side threshold. **CITED**, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtek-checkslowlevels-astra62.md`, lines 143–166, and `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtek-checkuvanchor-astra62.md`, lines 74–83.

In the exact eigenbasis,
$H_{n,k}=\sum_{i>0} e^{-nE_{i,k}}(1-\|\Pi_Y f_i\|^2)$, by taking the squared Hilbert–Schmidt norm of $(I-\Pi_Y)P_{nD/2}$. Let $H^{\le1}_{n,k}$ denote the part with $E_{i,k}\le1$. The others contribute at most $C_{1/4}\exp[-(n-1/4)]$. Thus even for the part of the true within-grid variance below energy one, a sufficient remaining allowance is

$$
 H^{\le1}_{m,k}\le\sqrt{3/2}-1-\rho_k^2-C_{1/4}e^{-(m-1/4)}.               \tag{5a}
$$

The last subtracted term can be made arbitrarily small by one fixed choice of $m$. At most $e^{1/4}C_{1/4}$ slots occur on the left and (3) bounds their total projection onto the grid. Their weights in the complementary boundary fields remain unestimated.

## A common positive transfer on the observed boundary, and its sewing error

**PROVED by construction.** For the terminal observation use the SA rule on a cube. At a shared fine pin $u$, define $q(u,dz)$ to be the law of the terminal spatial slice at time zero in a Wilson $D^4$ cube conditioned on the fine spatial slice $u$ at time zero. Its numerator integrates the other fine links with the Wilson weight and the normalized SA history. Its denominator is the closed, pinned integral $T_D(u,u)>0$. Both use the same fine pin and the same Haar convention. Formula (2) bounds this ratio of measures by $\ell$ and $\ell^{-1}$ times Haar, even though no cutoff-uniform lower bound on $T_D(u,u)$ was used. This construction is a fixed measurement attached at a pin. In the exact block rule (1), the other links in the cube change their conditional law under sewing.

Write $o=(Y(u),z)$, let $A(u,do)$ sample this measurement, put $\nu=\pi A$, and write $\pi_o(du)$ for the conditional fine law under $\pi(du)A(u,do)$. Explicitly, if $a(u,z)$ is the density in (2) for the pinned sensor and $h(dz)$ is grid Haar, the posterior normalizer is $c_y(z)=\int a(u,z)\pi_y(du)\in[\ell,\ell^{-1}]$. Then $\nu(dy,dz)=\nu_Y(dy)c_y(z)h(dz)$ and $\pi_{y,z}(du)=a(u,z)\pi_y(du)/c_y(z)$. On functions, $A:L^2(\nu)\to L^2(\pi)$ takes conditional means, and $A^*$ samples $\pi_o$. The observed one-interval transition is

$$
 Q=A^*P_D A,\qquad Q(o,do')=\int\pi_o(du)\,P_D(u,dv)\,A(v,do').            \tag{6}
$$
It is reversible, positive semidefinite and Markov. Its input and output are on the same fixed pair of $r^3$ grids for every period. Equation (6) contains one genuine Wilson interval of $D$ layers. At any $n$ one can carry $v$ as well as $o'$ across each cut. On the enlarged stationary space the exact one-step kernel is $P_D(u,dv)A(v,do')$. The isometry that lifts a fine function to this joint space by ignoring $o$ identifies its nonzero part with $P_D$ (apply the adjoint, the conditional mean at fixed $u$). Hence its trace at $n$ steps is $Z(D^3\times nD)/\lambda_0^{nD}$. The row overlap of this enlarged kernel equals that of the fine $P_D$ rows, since the marks conditional on $v$ have the same law in each row. A power of (6) independently redraws the fine pin conditional on the observed cut.

**PROVED, uniform overlap in (6).** Given the starting fine pin, the next $Y$ after one interval has density at least $a_k$ against its grid Haar law. Conditional on the next fine pin, the separately sampled $z'$ has density at least $\ell$. The joint endpoint law therefore dominates $a_k\ell$ times the product of the two grid Haar probabilities. Its marginal $\nu$ is at most $b_k'\ell^{-1}$ times this same reference. The lower bound survives the initial posterior mixture. Thus, for all late $k$,

$$
                        Q(o,do')\ge\eta\,\nu(do'),\qquad \eta=\ell^2/2>0 .   \tag{7}
$$
Versions can be chosen on the full-measure state space. This gives at least $\eta$ common mass for two observed boundary laws after $r$ release time steps. Subtracting $\eta$ times the stationary refresh leaves $1-\eta$ times an invariant Markov contraction, so all centered eigenvalues of $Q$ are in $[0,1-\eta]$. Define $P=P_D$, $B_0=P_{D/2}A$ and $M_0=B_0B_0^*$. Since $A$ is a contraction, $0\le M_0\le P$. Also $Q=B_0^*B_0$ has the same nonzero eigenvalues as $M_0$. In particular $\operatorname{Tr}Q-1\le C$. This bounds the trace of the observed transfer with the original cube constant.

**PROVED, price of redrawing a fine pin.** Put $z_n=\operatorname{Tr}P^n$ and $\widehat z_n=\operatorname{Tr}Q^n$. Then

$$
 1\le\widehat z_n\le1+C(1-\eta)^{n-1},\qquad
 V_{n,k}\le z_n-\widehat z_n\le n V_{n,k},\qquad
 V_{n,k}=\int\pi(dx)\nu(do)\operatorname{Var}_{u\sim\pi_o}p_{nD/2}(x,u).
                                                                            \tag{8}
$$
To see the second pair of inequalities set $M=M_0$. Cyclicity gives $\operatorname{Tr}[(P-M)P^{n-1}]=\operatorname{Tr}[P_{nD/2}(I-AA^*)P_{nD/2}]=V_{n,k}$, by the conditional-variance identity. The following argument avoids assuming that $P,M$ commute. For $n\ge2$, in an eigenvector $e$ of $M$ with eigenvalue $s$, Jensen gives $\langle e,P^{n-1}e\rangle\ge\langle e,Pe\rangle^{n-1}\ge s^{n-1}$. Summing after multiplication by $s$ proves $\operatorname{Tr}M^n\le\operatorname{Tr}MP^{n-1}$. In an eigenvector $v$ of $P$ with eigenvalue $w$, Jensen and the tangent line to $s^n$ give $\langle v,M^n v\rangle\ge w^n-nw^{n-1}(w-\langle v,Mv\rangle)$. Summation proves the other direction. The $n=1$ statement is an equality. All traces here are finite by domination or the Hilbert–Schmidt factorization.

There is one hidden-boundary estimate in the two comparisons. For any fine test $f$,

$$
 \ell\,\mathbb E\operatorname{Var}(f\mid Y)
 \ \le\ \mathbb E\operatorname{Var}(f\mid Y,Z)
 \ \le\ \mathbb E\operatorname{Var}(f\mid Y).
$$

The upper bound is conditioning. For the lower bound, split $q(u,dz)$ into a Haar refresh of probability $\ell$ and a residual probability of weight $1-\ell$. Revealing the independent choice can only reduce the average conditional variance. On a refresh, observing $z$ supplies no information about $u$ given $Y$. Apply this to $f(u)=p_{nD/2}(x,u)$ and integrate over $x$. It proves $\ell H_{n,k}\le V_{n,k}\le H_{n,k}$, including the label and field fluctuations left within each observed cut. This variance survives the contraction of the observed transfer in (7).

**PROVED, remaining allowance in log units.** Fix $m$ so large that $C(1-\eta)^{m-1}\le (3/2)^{1/4}-1$. It depends only on the chosen data and $r$. Then $\log(\widehat z_m^2/\widehat z_{2m})\le\tfrac12\log(3/2)$. With $d_n=\log z_n-\log\widehat z_n$, the exact remaining cost is $2d_m-d_{2m}$, where $0\le d_n\le\log(1+nV_{n,k}/\widehat z_n)$. The common extensive term $nD\log\lambda_0$ was removed from both partition functions and cancels identically in their fold. A sufficient payment of the remaining half-budget is $m V_{m,k}\le(3/2)^{1/4}-1$. Equations (4)–(5) give the sharper direct budget without the factor $m$ from redrawing every cut. The value of this variance in the calibrated Wilson theory is open.

**CHECKED by the author, scope of the failed step.** Replacing the true two-interval join by (6) would replace one shared fine field by two draws from $\pi_o$. Equation (8) prices this replacement in positive variance integrals. In the history representation (1), the same issue arises if one averages the successive ratios separately conditional on their terminal marks. They share a fine history around the circle. The source's localized cold derivatives, the hull price and the conditional bound (2) give no estimate here on the oscillation of $p_{mD/2}(x,u)$ among those fine fields. The Wilson integral in (4) is the first term for which this calculation lacks the required bound.

## Test with an additional almost-vacuum label

**PROVED in a transfer model.** Tensor any visible transfer with the two-state positive stochastic matrix

$$
 U_D=\Pi_{\pm}+e^{-1/D^2}(I-\Pi_{\pm}),
$$
where $\Pi_{\pm}$ is the uniform refresh on two labels. Let every coarse or SA-type observation depend only on the visible coordinates. The label can be assigned the trivial centre action. A centre involution exchanging the two labels instead puts its antisymmetric excitation in an odd sector. The hidden argument applies to either assignment when the trace is full. At time $D$, the new normalized trace is the old trace times $1+e^{-1/D}$, preserving a uniform count bound and a uniform excited-trace bound whenever the visible model has them. The visible coordinates still obey (2), (3) and (7), with exactly their original observed transition (6). On a true $mD$ interval the label rows have common mass $1-e^{-m/D}\to0$.

For a rank-one visible transfer with independent Haar readings the ratios of all observed conditional densities to their marginals are one. Here $G_k(nD)=0$, $\widehat z_n=1$, and

$$
 H_{n,k}=V_{n,k}=e^{-n/D},\qquad d_n=\log(1+e^{-n/D}).
$$
For example $p_{nD/2}(\sigma,\tau)=1+e^{-n/(2D)}\sigma\tau$ for $\sigma,\tau=\pm1$ relative to label probability $1/2$. Squaring its conditional fluctuation proves the displayed values in (4) and (8). The factor remaining in the fold is

$$
 2d_m-d_{2m}\longrightarrow\log2>\log(3/2).
$$
This extra scalar is a time-winding label trace. All visible draws can take place on the same compact space at every cutoff. The test isolates the invalid inference from their overlap to that of the full state. **CHECKED by the author** in the first numerical guide, `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtel-cylinder-splitting/controls.out`. The displayed model gives the limits analytically.

## Verification

**GUESSED computational check recorded before the four-state run.** Raise the transition matrix on the visible state and hidden label by ordinary matrix multiplication. Average both endpoint labels to construct the observed transfer. Compute the within-group variance by summing over all four fine pins. Test (3)–(4), the folded ratio, and the full-state overlap against the analytic hidden-label example at $m=2$, with absolute rounding tolerance $2\times10^{-10}$.

**CHECKED by the author, four-state guide.** All six comparisons were within the declared tolerance at all five sizes. At $D=2048$ the within-grid variance was $0.99902391$, the true ratio was $1.99999952$, and the observed transfer gave $1.00000000$. The measured log cost was $0.69314694$. Run `controls.py --matrix` in `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtel-cylinder-splitting`. The full output is `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtel-cylinder-splitting/hidden-label.out`.

**GUESSED computational check recorded before the three-state Lean run.** Test (8) at $n=3$ with the symmetric half-step $H/12$ whose rows are $(8,3,1),(3,7,2),(1,2,9)$. Let $E$ average the first two coordinates and fix the third. The full step $P=(H/12)^2$ and the observed step $M=(H/12)E(H/12)$ must fail to commute and satisfy $\operatorname{Tr}M^3<\operatorname{Tr}(MP^2)$ and $3\operatorname{Tr}(MP^2)<2\operatorname{Tr}P^3+\operatorname{Tr}M^3$. A reversed sign or a missing factor in the proposed price could fail this test.

**CHECKED by the Lean 4.36.0 kernel.** `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtel-cylinder-splitting/Controls.lean` uses Init and plain `decide` for the two-state rational fold, the ordinary threshold comparison, the limiting fold comparison, the incident-plaquette arithmetic, and the noncommuting three-state trace comparison. For the last one the kernel verifies the off-diagonal inequality between $PM$ and $MP$ and both strict trace inequalities, after clearing their common denominators. The complete output is `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtel-cylinder-splitting/lean.out`. Free memory on the Mini was 67% at launch. The requested SSH alias did not resolve, and authentication over verified loopback was unavailable. The runner was already on the Mini, so the check ran directly there in the assigned replay directory, with one job and a 4000 MB limit. The axiom reports were

```text
'Row2309.separatedFold' does not depend on any axioms
'Row2309.ordinaryThreshold' does not depend on any axioms
'Row2309.collapsingFold' does not depend on any axioms
'Row2309.incidentPlaquettes' does not depend on any axioms
'Row2309.noncommutingSew' does not depend on any axioms
```

**CHECKED by the author.** Both numerical guides ran at reduced scheduling priority with single-thread settings. Each used less than 14 MiB peak resident memory. The source inspection used the clean tracked SA tree at `3932084a9b82fc79466b4a2faad9ec032b637445`. The estimates of the Wilson integral and operator traces are hand proofs. They have not received an independent review for this row.

RESULT: PROVED the fixed-box equivalence and a uniform Wilson bound (3) for the excited trace visible to the entire bare spatial grid. Equation (5) gives its log allowance in the requested fold. The terminal SA marks have uniform overlap on the true marked bridges (2a), and the common observed transfer (6) mixes uniformly. The Wilson inequality remains open. The first unproved step is to bound the within-grid half-cylinder variance (4) at one fixed aspect along infinitely many common cutoffs, or its signed log combination within the allowance in (5). Equation (5a) pays for energies above one. An extra almost-vacuum label can consume log 2 at precisely this cut.
