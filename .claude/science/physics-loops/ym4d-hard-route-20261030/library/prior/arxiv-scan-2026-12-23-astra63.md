# 23 December 2026 · New mathematics for the Yang–Mills gap

**Expert prompt · David Brydges (my reconstruction, not a quotation).** Build a transfer test around the first inequality a new theorem would have to prove for the actual gauge measure. Subject searches miss transferable ideas, citation rankings lag, and even a broad daily reading list hides missing hypotheses. Reconstruct the argument, price every constant under a change of scale, and give the smallest example that could disqualify it. Audit coverage separately from the mathematical verdict.

**ARGUED · Question.** Keep Jaffe–Witten as the goal. The brief's risky premise is that one lattice upper bound is *the* remaining problem. Ask which estimate survives the continuum limit on a separating family of physical observables, and separately what keeps a nonzero state at finite energy. A bound is worthless if all those states disappear. Use SU(2) as the first place to check the price of changing scale. An argument for one group still owes the other groups.

**CHECKED · Access and scope.** No purchase or new account was needed for the methods below. A complete census would require disclosures by authors who do not say what they used, and a current searchable copy of every text. Neither is available here. I recorded the new Anthropic cryptography repository's publication metadata only. I cannot analyze or forward cryptanalytic work. The census at the end gives the other limits. No proof jobs or Lean checks were run.

**Reading key.** PROVED refers to a proof in a source, at the indicated scope. CITED reports a statement or a dependency. CHECKED marks my source inspections and hand calculations, including *conditional* implications, without any new kernel certificate. ARGUED marks proposals and assessments. An AI disclosure is about provenance, never a correctness check.

## Where I would spend the next hour

**ARGUED.** Start with the *joint distribution after noise* in the current two-resolution comparison. There is a way of paying exactly for what survives the noise. It turns the comparison into a question about conditional means along a common observation, and then into a one-sided bound involving conditional covariances. There is no need to reconstruct every hidden link. The difficult part is controlling the covariances after data from **both** bands have accumulated. Below I give an example that passes every single-band test and fails that comparison.

**CITED.** [Jaffe and Witten, §4 and footnote 1](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) require a nontrivial theory and a finite, strictly positive lower edge above the vacuum. Identifying Yang–Mills calls for a joint family of local curvature observables with renormalization, the appropriate short-distance behavior, stress and operator products, and axiomatic control. I would specify the vacuum representation, physical units and field matching before estimating an edge. I see no defect in the problem that calls for discarding it. No pole at the edge or proof of confinement is needed for the stated gap.

### Two distinct places an estimate could be used

**CITED · The older target.** On the periodic SU(2) lattice use Haar probability per link and weight $\exp[-\beta\sum_p(1-\operatorname{ReTr}U_p/2)]$. On the Sussman–Alpöge family first fix common admissible construction parameters and $g_0$, then one integer physical side $r\ge1$. On infinitely many of its cutoffs $k$, take $D=rL^k$ and the prescribed $\beta_k=\mathrm{betaAt}(L,M,k,g_0)$. On spatial side $2D$, write $Z_v=\operatorname{Tr}T^v$ at time extent $v$. One wants
$$
 h=2\log Z_D-\log Z_{2D}=-\log\operatorname{Tr}[(T^D/Z_D)^2]\le 1/100.
$$
Keep every sector and multiplicity. The recorded $\Phi_2=16\log Z(D^4)-\log Z((2D)^4)$ criterion is equivalent at the level of existence of a side, allowing a doubling. A sufficient split is a neutral excited trace at most $1/2$ and average twist ratio at least $3/4$ at **one common** $u\ge3$ with $16u\le D$. October's neutral test for one phase and November's cube and link tests have different consumers. See `committee-Y/BRIEF-2483.txt` L16–37, `library/cmtey-crux-fable.md` L31–59, 685–707 and `library/cmtey-crux-fable-check.md` L255–289.

**CITED · What still costs too much.** `FINISH.md` L73–75 records bare signed rooted Kotecký–Preiss control through $|\beta|=0.816009490$ on even rectangular four-tori of minimum period 26. The available perturbation class is very small. The weak threshold $y_F>2^{2800}$ is existential. No intervening seed is recorded. Fixed link translations pay transverse area. The mean-plaquette integral costs $96D^4$ times a signed integral, so small separate errors are expensive. The surface argument loses seam cancellations and its axis bound needs nonwrapping hypotheses. A flat connection gives no typical-field curvature bound. The check also corrects the electric bond kernel, invalidating the proposed cheap starting box. See the Fable files above and `library/cmtey-crux-neon.md` §§1.4, 2.4, 3.4 with `library/cmtey-crux-neon-check.md` §§8, 10.

**CITED · The current target.** Read `library/next-plan-2583-astra63.md` §§1.2, 5.3–5.7 with its check §§2–4 and `library/plan-2583-R-astra63.md` §10 with its check §4. These are later than the shell experiments in the 21–22 December scans. At even dyadic $D$, let $A=T/\lambda_0$, $M(v)=\operatorname{Tr}A^v$, $s=M(D)-1$, $w=-\log s$, $x_i=-D\log(\lambda_i/\lambda_0)$ and $k_i=D\lambda_i'/\lambda_i$ for positive levels. Differentiate at fixed lattice, diagonalizing the compressed derivative inside each degeneracy. The new $u$ is a **fixed threshold**, unrelated to the time above.

* **R** asks on $u\le w\le\gamma u$, $1<\gamma<2$, for $(\sum_{0<x_i\le b\log D}e^{-x_i}|k_i-k_0|^2)^{1/2}\le Kw\sqrt{s}$. **H** pays for the omitted levels, for instance $\log M(D/2)\le B\log D$ and $b>4(B+8)$. A full sum would dispense with H. The check of row 2585 reports losses growing with $D$ even after the Ward subtractions. No finite $K$ follows there.
* **X** uses the matched November construction and joint noisy readings in two time bands, width of order $\log t$ at fixed observation resolution, on spatial side $L=L(t)\ge2t$. Use a reference with inverse spacing $d\to\infty$, $d\le t^{1/\alpha}$ and $\limsup\beta/\log d\le\kappa=11/(3\pi^2)$. Reference bands must have disjoint source slabs, margins $td/4$ on both arcs and separate local kernels, with private noises. At fixed geometry take fine mesh then tuning-period upper limits $\mathcal L$. For aligned dyadic $t\to\infty$ the target is
$$
 \mathcal L\, (t^3/L^3)\,D_{\rm KL}(P_{\rm fine}\Vert Q_{\rm ref})\longrightarrow0 .
$$
* The conditional full-density budget is $\kappa(K+K_{\rm tail})\log2/\log\gamma<1+\alpha$. It retains the plan's window, start, common sequence, posterior locality, pressure, observation and supported-phase reconstruction hypotheses. I use no unverified input to assert a gap. A usable fraction $q$ in the plan's sparse version multiplies the right side by $q$.

**CHECKED · A distinction that matters.** A common exponential rate on a total set of centered physical probes suffices in a reconstructed theory. Weight below any smaller positive energy would give a positive lower bound on a diagonal matrix element decaying too slowly. Density then excludes that projection. But $N$ states at the *same* energy $m$ contribute $Ne^{-tm}$ to a trace. Probe decay alone need not pay H. Conversely a single probe can be blind to all states of a decoupled theory. Each transfer below is assigned to one task.


## 1 · Compare two transition laws without comparing either to a free field

**PROVED · [Peroni and Weber, Proposition 3.1](https://arxiv.org/pdf/2612.37339#page=23).** In their finite-dimensional approximation the generator has second-order part $\Delta$ in the mesh inner product. Write $P_t$ for its semigroup and $J_t^z$ for the derivative of the flow started at $z$. Put $h=x-y$ and $z_t=y+th/T$. For $0<T\le1$,
$$
 D(P_T(x,\cdot)\Vert P_T(y,\cdot))
 \le {1\over4T^2}\int_0^T\sup_{0\le a\le1}E\,|J_t^{y+ah}h|^2\,dt .
$$
To reproduce the argument, take $g_t=P_{T-t}e^\psi$ and differentiate $P_t(\log g_t)(z_t)$. The backward equation cancels the linear time derivative. The remainder is the expectation of
$-|\nabla\log g_t|^2+\langle\nabla\log g_t,J_t^{z_t}h/T\rangle$.
Complete the square and take the supremum over bounded smooth $\psi$. The endpoints are $P_T\psi(x)$ and $\log P_Te^\psi(y)$, in that order.

**CITED · Why it mattered.** In three dimensions a free Gaussian reference is singular with respect to the interacting scalar equilibrium in question. Compare solutions of the same equation, then mix the second initial condition over equilibrium. The hard work is a mean-square linearized estimate after regularization, [§§1.6, 3.2](https://arxiv.org/pdf/2612.37339#page=14). The authors credit conversations with Claude for the change of method [on p. 16](https://arxiv.org/pdf/2612.37339#page=16). The crude pathwise derivative bound in the paper diverges with the cutoff. It justifies differentiation at fixed mesh.

**ARGUED · Try for X.** A fine and a coarse Wilson lattice have different generators and dimensions. Applying this proposition directly across lattices is invalid. The common space we actually have is the space of observations. Run the same noise experiment there with different hidden laws. The next section gives a version where the comparison is exact. Reject an initial-condition coupling which already costs order one per output or pays for the whole four-volume without a compensating power.

## 2 · A stopped noise experiment for X

**CHECKED · Conditional calculation here.** This is my transfer of §1's entropy idea, not a claim in the scalar paper. Use precisely the final channel of row 2583 §5.7. Identify an SU(2) output with $y\in S^3$ with uniform probability $\sigma$. Given the full list $Z=(Z_e)_{e=1}^n$ of natural parameters in $\mathbb R^4$, the outputs are independent with density
$$
 k_z(y)=\exp(z\cdot y-A(|z|)),\qquad
 A(c)=\log\int_{S^3}\exp(cy_1)\,d\sigma(y).
$$
Let $\mu,\nu$ be the fine and reference laws of that **whole** list. Only $|Z_e|\le C$ is required initially. This includes the actual final noise coefficient. Write $P,Q$ for the output laws. No independence of the $Z_e$ is assumed.

**CHECKED · Reveal the directions gradually.** Start independent standard four-dimensional Brownian motions at zero. Give coordinate $e$ constant drift $Z_e$ and stop it at its first exit $\tau_e$ from the unit ball. Let $X_e(v)$ denote its stopped position at observation time $v$. This time is internal to an integral on the output space. The observed direction at exit is exactly a draw from $k_{Z_e}$. Indeed at fixed drift $z$ the likelihood relative to zero drift is
$$
 \exp\{z\cdot X_e(v)-\tfrac12 |z|^2(v\wedge\tau_e)\}.
$$
It is bounded above by $e^C$, hence survives stopping. Under zero drift the exit time and uniform exit direction are independent by rotations. Normalization therefore gives $E_0 e^{-c^2\tau/2}=e^{-A(c)}$. This proves the channel claim and shows exactly which extra observation the exit time supplies.

For a partial path $X$ put $H_v=\operatorname{diag}(1_{\tau_e>v}I_4)$, using the predictable version at the stopping instant. Under each prior $\lambda=\mu,\nu$ compute the conditional mean $m_\lambda$ and covariance $C_\lambda$ of **all** $Z$ by weighting that prior with
$$
 W_v(z)=\exp\sum_e[z_e\cdot X_e(v)-|z_e|^2(v\wedge\tau_e)/2].
$$
Evaluate both on the same path drawn under $\mu$. Let $\delta=m_\mu-m_\nu$. Then
$$
 \boxed{D(P\Vert Q)\ \le\ {1\over2} E_\mu\int_0^\infty |H_v\delta|^2\,dv.} \tag{1}
$$
There is **equality** when each radius $|Z_e|=c_e$ is deterministic and common to the two priors. No coupling or common random seed is supplied to the two reference bands.

**CHECKED · Derivation.** Relative to the driftless path law the two likelihoods are $L_\lambda=\int W_v\,d\lambda$. Itô differentiation gives $dL_\lambda/L_\lambda=m_\lambda\cdot dX$ under that law. Under the fine mixture, $dX=H_v(m_\mu\,dv+dB)$ with an innovation Brownian motion $B$ (subtract the conditional drift, use the stopped quadratic variation and add independent unused increments). Thus the drift of $\log(L_\mu/L_\nu)$ is $|H_v\delta|^2/2$. Take expectations up to a deterministic time. Increasing to the stopped paths gives the integral by monotone convergence of the costs and the increasing-information limit of relative entropy. Equivalently, log likelihoods are bounded in absolute value by $nC+(C^2/2)\sum_e\tau_e$ and these times have finite mean by the same bounded change of law. Forget the paths except for exit directions. With common fixed radii the factors in the exit times cancel in the likelihood ratio, giving equality.

**CHECKED · Different radii.** For two deterministic radius lists $c,c'$ subtract from the right of (1) the *known* quantity
$$
 \sum_e\left[A(c_e)-A(c'_e)-\tfrac12(c_e^2-c_e'^2)E_{c_e}\tau_e\right]
$$
to get equality. The term is the divergence of the independent time laws, each with density $e^{A(c)-c^2\tau/2}$ relative to its zero-drift time law. For a uniformly random hidden direction at each site, both output laws are uniform whatever the radii. This subtraction is then the entire path cost. Use (1) alone for general random radii.

### A sufficient test involving only two-point responses under the partial data

**CHECKED.** Let $G_v=C_\mu-C_\nu$. Quotient differentiation of $\int zW_v\,d\lambda/L_\lambda$ gives
$$
 d\delta=G_v H_v\,dB-C_\nu H_v\delta\,dv .
$$
The sign is useful. In $|H_v\delta|^2$ the drift from $C_\nu$ is nonpositive because $C_\nu\succeq0$, while removing a stopped block can only decrease this squared norm. Consequently, for any $T>0$,
$$
 D(P\Vert Q)\le {T\over2}|\delta_0|^2+
 {1\over2}\int_0^T(T-v)E_\mu\|H_vG_vH_v\|_{\rm HS}^2\,dv+
 C_1 n e^{-c_1 T}.                                                   \tag{2}
$$
For the tail, an active coordinate has squared mean discrepancy at most $4C^2$. Its survival probability is at most $e^C$ times the driftless probability. From any point in the ball a single unit-time first-coordinate increment greater than two forces exit, giving a uniform geometric bound by iteration. The constants in this tail depend only on $C$. No product of $n$ density lower bounds occurs. This argument keeps the two masks in the covariance cost and uses the fine expectation throughout.

**ARGUED · What to ask X for.** If gauge covariance of each reading and the two laws gives zero one-link means, $\delta_0=0$ (an independent central sign at one endpoint suffices for a non-loop bond). Otherwise keep it. Use $T=A_0'\log t$ with $c_1 A_0'>3$. There are at most $C_m L^3(1+\log t)$ outputs. A sufficient estimate, for some $p>3\alpha$ and $d=t^{1/\alpha+o(1)}$ within the prescribed bound, is
$$
 \mathcal L\left({|\delta_0|^2\over n}
  +{1\over n}\int_0^T E_\mu\sum_{e,f\ {\rm active}}
   \left\|\operatorname{Cov}_\mu(Z_e,Z_f\mid X)-
          \operatorname{Cov}_\nu(Z_e,Z_f\mid X)\right\|_F^2\,dv\right)
 \ \le\ d^{-p+o(1)} .                                                 \tag{3}
$$
Multiplication by $t^3/L^3$ costs at most order $t^3(1+\log t)^2$ on this error. The test is an **average row sum of squares**, not an entrywise supremum. Even a good per-pair estimate can lose a second volume. Measure the cross-band part first. If the partial data make a single long-range ambiguity visible in many coordinates, that part can dominate.

**CHECKED · Fast countertest.** Give the two scalar signs hidden in two bands common value $\pm1$ with equal probabilities in the fine law and independent fair values in the reference. Multiply by the same fixed nonzero vector $z$ to form the two natural parameters. The marginals, mean and all one-site conditional-free tests agree. At the start the off-diagonal covariance discrepancy is $zz^\top$. The output statistic $(\hat z\cdot Y_1)(\hat z\cdot Y_2)$ has mean $A'(|z|)^2>0$ versus zero. Independent repetition across pairs gives extensive KL by additivity. This example tests the information comparison only. It is not offered as a gauge ensemble.

**ARGUED · What is new in the calculation.** Row 2583 (19) conditions on the reference list and earlier noisy outputs, and (20) compares all retained conditional tensor moments in a chosen order. Equation (1) reveals all coordinates continuously and needs two posterior means. Equation (2) uses the sign of the reference covariance, so that following the wrong filter under the fine data produces no growing stability factor. Higher moments still affect those posteriors. I have no bound on (3) for the Wilson priors and no proof that it is strictly easier on that family.


## 3 · Get spatial decay from the relaxation of just a local tilt

**PROVED · [Peroni and Weber, Theorem 1.10, Lemma 1.11 and Corollary 1.12](https://arxiv.org/pdf/2612.37339#page=11).** For the three-dimensional scalar $\Phi^4$ model, fixed $\lambda>0$, and $\mu>\mu_c(\lambda)$ as defined by lattice susceptibility, the paper obtains exponential clustering and a reconstructed Hamiltonian gap. The inequality is strict. This gives no statement at criticality. The auxiliary stochastic time and the reconstructed time play different roles.

**CHECKED · Reusable part.** If $|U|,|V|\le1$ are real, tilt the stationary measure by $(2+U)/\mu(2+U)$ to get $\nu$. Let $Q_T$ preserve $\nu$ and $P_T$ preserve $\mu$. Exactly
$$
 {\operatorname{Cov}_\mu(U,V)\over\mu(2+U)}
 =\nu(Q_T-P_T)V+(\nu P_T-\mu)V .
$$
The initial entropy costs at most $\log3$. If the two terms cost $A e^{vT-bR}$ and $B e^{-\rho T}$ in absolute value for $T\ge1$, choose $T=bR/(v+\rho)$ at large separation $R$. The covariance is at most $3(A+B)e^{-b\rho R/(v+\rho)}$. In the paper $U$ is a sine or cosine of a smeared field. A uniform bound on the strength of the source gives a common rate. Exponential moments then let the authors continue in the source amplitude, so the small-source vectors are total.

**ARGUED · Try.** Use a fixed bounded gauge-invariant reading with a slightly tilted Wilson heat bath. Only updates meeting its support change explicitly. Test first whether the cost of a unit perturbation reaching a distant slab has a physical speed. In a raw finite-range update scheme with speed order one link per sweep and diffusive relaxation $\rho\sim a^2$, the balanced rate is of order $a$ per physical length when $b,v$ are order one in lattice units. It vanishes. A physical block estimate, or acceleration with a justified finite range, is essential. The latter idea already appears in `library/gap-solve-fresh-astra62.md` L51–79 and the 21 December scan §2. I would use the tilt to eliminate the need to initialize from arbitrary rough exteriors. I would not infer a uniform logarithmic Sobolev inequality from §1. The scalar paper imports one. No analogue at the required Wilson scale was found.

## 4 · Compactly supported field words suffice under the pinned W1

**PROVED · [Lucas and Claude, Theorems 1–2, §§3–5](https://github.com/michaelClucas/WightmanToAlgebra/blob/3e6c6824432d4c03dee9b4784f08b34192e94551/paper/note.pdf).** Use the unital polynomial algebra of fields supported in a bounded causally convex open region, acting on the common invariant domain. Formal adjoints reverse the words there. Commuting generators give commuting algebras in causally disjoint regions, and covariance moves each generating set to the translated or transformed one. The Yang–Mills specialization assumes the input theory. The authors report formal verification, which I did not replay. Their [B2](https://github.com/michaelClucas/WightmanToAlgebra/blob/3e6c6824432d4c03dee9b4784f08b34192e94551/BLOCKERS.md) explicitly leaves open whether the closure of the union of these algebras applied to the vacuum is the original Hilbert space.

**CHECKED · Hand deduction for B2.** The [pinned definition, lines 105–142](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/PublicTheory.lean#L105-L142) and [W1, lines 280–284](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/PublicTheory.lean#L280-L284) suffice mathematically. Fix every test of a vacuum word except one. With the prefix $B$ and the suffix vector $v$ fixed, consider the everywhere defined linear map
$$
 F:\mathcal S(\mathbb R^4)\longrightarrow\mathcal H,\qquad F(f)=B\phi(l,f)v .
$$
One cannot apply the unbounded $B$ to a norm limit without proof. Suppose $f_j\to f$ in Schwartz space and $F(f_j)\to h$ in Hilbert norm. For every common-domain $u$,
$$
 \langle u,h\rangle=\lim_j\langle B^\dagger u,\phi(l,f_j)v\rangle
 =\langle B^\dagger u,\phi(l,f)v\rangle=\langle u,F(f)\rangle .
$$
The reversed formal adjoint preserves the domain. The middle limit is exactly single-field temperedness. Density of the domain gives $h=F(f)$. The graph is closed, and the Fréchet closed graph theorem gives continuity in this slot.

Now take any vector orthogonal to every compactly smeared word. Every finite union of compact supports fits a sufficiently large double cone. Approximate the first arbitrary Schwartz test by smooth cutoffs equal to one on expanding balls. Leibniz and rapid decay give convergence in each Schwartz seminorm. Orthogonality extends to that slot by the continuity just proved. Repeat with all previous slots held fixed. Cyclicity and density in W1 leave only the zero vector. Hence the **closed** cyclic subspace is $\mathcal H$. This avoids a joint-continuity formalization. It does not assert equality with the algebraic domain.

**ARGUED · Try this handoff.** A common gap estimate on all compact polynomial words in the *same* physical representation now has a short route to totality. Check the domain and adjoint of the prefix first. Projection onto a few bounded test functions, a single time slice, and restriction to one region each require more. This gives neither the time-slice axiom nor strong commutation of unbounded closures. It is an analytic observation about their hypotheses, not a new Lean result or a verification of the upstream existence claim.

## 5 · Test for missing finite-energy states by commutators

**PROVED · [Guerrieri, Miscioscia and Rastelli, equations (1)–(6)](https://arxiv.org/pdf/2612.35624#page=2).** In a Hamiltonian lattice theory with continuous time and a ground state, form two matrices of vacuum data on suitable bosonic words,
$$
 S_{ij}=\langle[O_i^\dagger,O_j]\rangle,\qquad
 K_{ij}=\langle[O_i^\dagger,[H,O_j]]\rangle .
$$
Assume finite energy forms for the words and their adjoints. A lower threshold $w>0$ in the created channel implies $K-wS\succeq0$. For $A=\sum a_i O_i$, positive-energy components of $A\Omega$ are weighted by $E-w$ and those of $A^\dagger\Omega$ by $E+w$, with energy relative to the ground state. Vacuum terms cancel. For finite-range interactions commutation also truncates the spatial sums of local words at fixed momentum.

**CHECKED · Direction.** Excluding all moment data allowed by an outer relaxation at $w$ proves an **upper** bound on the first excitation. Feasibility does not certify a lower bound. A single Hermitian test has $S=0$. Pairing a Hermitian word with its time derivative can avoid this degeneracy. On a discrete spectrum each negative direction requires a state below the threshold, by restricting to the kernel of the low-energy amplitude map.

**ARGUED · Try as the complementary test.** A matched physical upper bound could prevent the claimed gap from being vacuous. Start by asking for one nonzero limiting norm for a compact gauge-invariant word and bounded energy per norm. For a Euclidean check use a positive-time diagonal $C(t)=\int e^{-tE}d\nu(E)$ with vacuum removed. If $C(t+u)>e^{-wu}C(t)$ there is weight below $w$. Insist that a positive difference survive the limit. This latter calculation needs no Hamiltonian-lattice dictionary. Neither test supplies R or a lower edge. The paper's lower-dimensional examples and numerical optimization do not certify a four-dimensional Wilson statement.


## 6 · A cutoff in degree can fail to buy any fixed fraction of decay

**PROVED · [Heilman and Ivanisvili, Theorems 1.1–1.2](https://arxiv.org/pdf/2612.36345#page=3).** Fix $1\le q<2$, $U<\infty$ positive and $\epsilon>0$. Even for the uniform sign cube or standard Gaussian measure, in growing dimension there are arbitrarily large $d$ and nonzero real polynomials supported on degrees $\ge d$ for which, simultaneously for $1\le p\le q$ and $0\le u\le U$,
$$
 \|Nf\|_p<\epsilon d\|f\|_p,\qquad
 \|e^{-uN/d}f-f\|_p<\epsilon\|f\|_p.
$$
Here $N$ is the Walsh or Hermite number operator. With any fixed $p<2$ in that range the best universal norm ratio at positive rescaled time is one. In $L^2$ the upper bound is $e^{-u}$.

**CHECKED · How the example evades orthogonality.** Follow [Lemma 2.1 and §§3–4](https://arxiv.org/pdf/2612.36345#page=6). First simulate Gaussian chaos by symmetric multilinear blocks of independent $\sqrt{2}\cos\theta_i$. Their Fourier frequencies have squared length equal to their degree. Dilate the trigonometric polynomial by $r$. Under the Gaussian $\gamma_s$ of variance $s>1$, each dilated character has squared Hermite weights given by a Poisson distribution with mean $sr^2|\ell|^2$. Project away levels below $D=\lfloor br^2d\rfloor$ with $1<b<s$. This is exponentially cheap at fixed polynomial as $r$ grows. Multiply the remainder by $w=d\gamma_s/d\gamma_1$. Pairing against a polynomial of degree below $D$ now gives exactly zero under $\gamma_1$. The change from $L^2(\gamma_s)$ to $L^q(\gamma_1)$ costs a finite factor by Hölder if $s<\min(2,q'/2)$, with $q'=\infty$ at one. Indeed one needs $\int w^{q/(2-q)}d\gamma_1<\infty$. This spare variance disappears at two.

**CITED.** In the leading generator term the dilation costs $r^2$ while the new degree cutoff gains $br^2$. Averaging the oscillations, approximating by polynomials and iterating gives the strict repeated gain. Integrate the semigroup derivative, choosing the generator error small compared to $1/(1+U)$, for the second assertion.

**ARGUED · Reject this shortcut to R.** Removing finitely many representations or Ward directions and then moving below two to handle large densities needs extra structure. A uniform gain based only on degree already fails in a product model. The current squared spectral estimates remain legitimate. The example says nothing adverse about a calculation that uses the actual $L^2$ spectral measure.

## 7 · A revised direct claim and the correct two-neighbour test

**CITED · Revision matters.** The [new Foss manuscript, Theorem 4.3, pp. 16–17](https://github.com/wirkung-research/ym4d-all13/blob/64d401c108761c6111abc75f9bb364caf9726df8/paper/Wirkung_4D_Yang_Mills_Existence_And_Mass_Gap_All13_2026.pdf) has changed the calculation examined on 22 December §2 at 326c0bf008ac. The old squared recursion gave a denominator $2d$. The new calculation uses a sum along a chain and under an appropriate hypothesis really does give $d$. The new hypothesis needs checking.

**CHECKED · A version including continuous spectrum.** Take a stationary reversible two-sided Markov chain of slices with nonnegative self-adjoint transition $S=T^d$ in probability normalization. Suppose every finite cylinder satisfies
$$
 (1-2q)\operatorname{Var} F\le\sum_i E\operatorname{Var}(F\mid X_j,\ j\ne i),\qquad 0<q<1/2. \tag{4}
$$
Here and below use the full centered sector for which the hypotheses hold. For any spectral point $s$ there, choose centered unit approximate eigenfunctions $f$ by the spectral theorem. For fixed $M$ the covariances of $f(X_i),f(X_j)$ tend to $s^{|i-j|}$. Use $F=\sum_{1\le i\le M}f(X_i)$. In the $i$-th conditional variance only $f(X_i)$ needs prediction. Try
$$
 {s\over1+s^2}\big(f(X_{i-1})+f(X_{i+1})\big).
$$
Its limiting squared error is $1-2s^2/(1+s^2)$. Conditional expectation minimizes the **error**. The left variance per site tends, first along the approximate eigenfunctions, to $1+2\sum_{j=1}^{M-1}(1-j/M)s^j$. Already $M=1$ rules out $s=1$. Then send $M$ to infinity. This gives
$$
 1-2q\le {(1-s)^2\over 1+s^2},\qquad
 q\ge {s\over 1+s^2},\qquad
 m_{\rm lat}\ge d^{-1}\operatorname{arcosh}(1/(2q)).
$$
Thus the argument needs no distinguished second eigenvector. The last bound applies to the top centered spectral value $s=e^{-dm_{\rm lat}}$.

**CHECKED · Two independent checks of the input.**

* On a ring let $Q_i$ be the single-slice residual projections and $H=\sum Q_i$. Nearest-neighbour anticommutator bounds and commutation beyond neighbours give $H^2\ge(1-2q)H$. This controls distance to **the kernel**. For variance one needs constants as kernel, or a corresponding sector argument, and a passage from the rings to (4). A fair choice between the two constant sign chains has every $Q_i=0$ and retains a centered invariant sign. It shows exactly why that qualification matters. Strictly positive finite-ring densities avoid this example at fixed ring.
* In part (2) the printed Haar formula uses two unbarred characters and matches equal labels. Take $G=\mathrm{SU}(3)$, $V=W=I$, both labels fundamental. The stated right side is one. Multiplying the integration variable by the central primitive cube root of unity multiplies the integrand by its square, leaving Haar measure fixed. The integral is zero. Pair with the dual, or conjugate the second character. This objection does not affect self-dual SU(2) characters. Correct orientation still gives a single integral. It does not by itself bound the full conditional angle at all pins.

**ARGUED · Try (4) as a rejection test.** If $m_{\rm lat}\sim a m_{\rm phys}$ with fixed $d$, even the optimal allowed $q$ must be at least $1/2-(d a m_{\rm phys})^2/4+o(a^2)$. A fixed margin at fixed $d$ would conflict with any surviving finite positive energy. At $d\asymp1/a$ a fixed margin is meaningful. Test a second invariant channel and the kernel before pricing the margin. I found no verified estimate of the requisite full angle. This is a local audit, not a verdict on all claims of the archive.


## 8 · Recover a definite saving from a random denominator

**PROVED · [Yan Ru Pei, Lemma 2 and Theorem 1](https://hexagonmath.org/pdf/2612.06266v1#page=2).** On a finite zero-field Ising graph with independent standard normal couplings, maximum degree $\Delta\ge2$, the paper proves exponential decay of the *sum* of expected squared spin correlations from a vertex to distance at least $r$ when $(\Delta-1)\beta^2\le0.617$. The reported bound is $(e^{4(0.617)}-1)(0.998)^{r-1}/(2(1-0.998))$. The portable step is the treatment of the normalizer before summing paths.

Delete a degree-$D$ spin. At fixed remaining couplings let $\mu$ denote the remaining Gibbs law, $s$ the vector of neighbouring signs, $B$ a set of remaining vertices and $g$ the deleted Gaussian couplings. Summing out that spin gives the ratio
$$
 P(g)/d(g)={\mu[\sigma_B\sinh(\beta g\cdot s)]\over\mu[\cosh(\beta g\cdot s)]}.
$$
Put $a=D\beta^2$, $c=12/7$, $h(a)=[E(c-\operatorname{sech}^2(\sqrt a Z))^{-1}]^{-1}$ for standard normal $Z$. Then
$$
 E_g(P/d)^2\le cE_gP^2-h(a)|E_g gP|^2.
$$

**CHECKED · Why a subtraction survives.** Convexity bounds $d^{-2}$ by the spin average of $\operatorname{sech}^2$. Fix the pattern $s$ and use weight $w=c-\operatorname{sech}^2(\beta g\cdot s)$. The largest eigenvalue of $E[gg^\top/w]$ is at most $1/h$. The orthogonal coordinates are independent of $w$. In the parallel direction $Z^2$ increases with $|Z|$ while $1/w$ decreases. Apply Cauchy–Schwarz and average. The vector paid back is $\beta e^{a/2}\mu[\sigma_B s]$. Expanding the sinh by odd subsets of edges gives orthogonal terms by sign parity. Only the singletons pay back, and their coefficients remain nonnegative by the same projection inequality and $h\le c$. The total weight is $c(e^{2a}-1)/2-h(a)ae^a$. The first step may have degree $\Delta$. Subsequent steps have lost a neighbour, which is where the improved threshold applies.

**CHECKED · Transfer without Gaussian independence.** In the *actual* law of any remaining variables, if $d>0$, $w=c-d^{-2}>0$, define $A=E(\psi\psi^\top/w)$ and $b=E(\psi P)$ for a real column of probes and scalar numerator. With finite second moments of the weighted factors,
$$
 E(P/d)^2\le cEP^2-b^\top A^\dagger b.                       \tag{5}
$$
Minimize $E|\sqrt w P-v^\top\psi/\sqrt w|^2$ over $v$. This includes singular $A$ because $b$ annihilates its kernel. For one probe the subtraction is just a squared moment divided by an inverse-weighted second moment.

**ARGUED · Try for R.** After integrating a Wilson link with its other links fixed, the normalized Haar denominator is $\int e^{J\cdot U}dU\ge1$. Choose $c>1$. The first target is a conditional one-link score numerator with its centering term subtracted **inside** $P$. Use real parts of closed staples or contract a covariant staple against a matching boundary frame. An invariant $P$ has zero projection on a lone open fundamental entry in the unpinned law, by the sign at one endpoint. For that probe the trick loses immediately. Even with nonzero $b$, demand $b^\top A^\dagger b>(c-1)EP^2$ to beat the elementary bound $d\ge1$. This is a local test. There is no proved positive subset recursion for Wilson variables here.

## 9 · Cut a pair of matchings at the first exit

**PROVED · [Heeney, Lis, Ryan and Ueltschi, Theorem 2.1(b), (2.4), pp. 4–5 and 13–14](https://arxiv.org/pdf/2612.37706#page=5).** Take a finite connected weighted graph $\Lambda$ with nonnegative edge weights, an induced $S$, $o\in S$, $x\notin S$, and positive perfect matching sums on both graphs. Write $M_D(u,v)=Z_{D\setminus\{u,v\}}/Z_D$ for distinct vertices and set $M_D(u,u)=0$ in this formula. Then
$$
 M_\Lambda(o,x)\le
 \sum_{y\in S,\,y'\notin S,\, y\sim y'}w_{yy'}M_S(o,y)M_\Lambda(y',x).
$$

**CHECKED · Recover the input from its image.** Pair a perfect red matching on $S$ with a blue matching on the whole graph missing $o,x$. The red-blue multigraph has degree two in $S$ except degree one at $o$. Its unique path out of $o$ must leave, on a blue edge $yy'$. Delete that edge and switch the colours along the rest of the path. The two defects on each side are now exactly those on the right. In the image, follow the component from $o$ to $y$ inside $S$ to undo the switch and use the recorded exit edge. This inverse works on the image. Counting every possible output can only increase the sum. The weights multiply correctly. No comparison of nested-domain correlations enters.

**ARGUED · Hold.** This refines the separator search in the 22 December scan. First demand a decomposition of two Wilson defects with a recoverable first exit and a positive residual measure. Already four fundamental SU(2) legs allow two singlets, from the spin-zero and spin-one pair channels. A picture that keeps just one colour pairing can lose state information. Without control of the inverse multiplicity and the signs after recoupling, the dimer bound cannot price the seam. It remains useful in a genuine positive loop representation with labelled exits.


## 10 · Localize on the symmetry quotient, then ask for just one response

**PROVED · [Bandeira, Chen and Rödder, Lemma 2.6 and Proposition 3.11](https://arxiv.org/pdf/2612.35953#page=10).** In the finite spin setting of the paper let $G$ act orthogonally preserving the law and commute with the positive semidefinite reversible chain. Uniform group averaging $\Pi$ is a projection. The Rayleigh infimum for $\Pi P\Pi$ on centered functions reduces to invariant functions (the orthogonal complement has transition zero). Take a symmetry-compatible positive semidefinite observation matrix $\Sigma$ on the ambient Euclidean space and
$W=\Sigma X+\Sigma^{1/2}g$ with fresh standard normal $g$. Write $H=\operatorname{im}\Sigma$. In the single-site Glauber setting, if the posterior chains have gaps at least $g_*>0$ almost surely, the observed law satisfies a Poincaré bound $C$ on smooth invariant functions, and $\|\operatorname{Cov}(\operatorname{proj}_H X\mid W)\|_{\rm op}\le B$, the symmetrized gap is at least $g_* /(1+CB)$.

**CHECKED · Why it works.** The posterior weights are proportional to $\exp(w\cdot X-X^\top\Sigma X/2)$ times the prior. For invariant $f$, the regression $F(w)=E[f(X)\mid W=w]$ is invariant. Its gradient is the conditional covariance of the projected spin with $f$. Consequently $\operatorname{Var} F\le CB\,E\operatorname{Var}(f\mid W)$. Use total variance. Averaging a posterior heat-bath form only decreases the original form, by conditioning on more data in each local conditional variance. An unobserved symmetry-breaking slow mode need not enter the estimate. A genuine invariant slow mode does.

**ARGUED · Which symmetries.** Compact site gauges act orthogonally on link quaternions, and Haar averaging is still an orthogonal projection. Keep every sector needed by the observable or trace. In particular, averaging an additional global center action can erase precisely the charged states whose contribution the older test has to count. Conditioning on $W$ can break gauge symmetry at a fixed observation. A posterior gap only on functions invariant under the stabilizer needs its own argument.

### A sufficient Wilson test at the expense allowed by row 2585

**CHECKED · My deduction.** Use the actual $L^2$ Wilson law of that row. Its $Y$ is the centered, scaled negative cost on the time slab, $P$ the average of the eight colour conditional expectations, $\Lambda=I-P$, and $\mathcal V$ the volume factor of the row. Their (V3) seeks $\|P^{\lfloor1/a\rfloor}\Lambda Y\|_2^2\le C_F\mathcal V a^4$ for each listed dyadic frequency $a$. Here $a$ is a frequency, unrelated to the physical lattice spacing. Work directly with
$E_a=1_{(a/2,a]}(\Lambda)$.
For each $a$, take an observation $W_a$ with arbitrary conditional law, a square-integrable trial $U_a$ and $R_a=Y-\Lambda U_a$. Suppose
$$
 E\operatorname{Var}(f\mid W_a)\le C_a\langle f,\Lambda f\rangle
 \quad\text{on the invariant band containing }E_aY.
$$
It suffices to know this for $f=E_aY$. A uniform posterior inequality for the same colour updates implies it by the preceding argument. Then
$$
 \boxed{\|E_aY\|_2\le
 a\|E_a U_a\|_2+
 \|E(R_a\mid W_a)\|_2+
 \min(1,\sqrt{aC_a})\,\|R_a-E(R_a\mid W_a)\|_2.}                  \tag{6}
$$
Pair $Y$ with the normalized $E_aY$ when nonzero. Move $\Lambda$ to the latter in the first term. Split the residual pairing into the inner product of regressions and the conditional covariance. Use conditional Cauchy–Schwarz. This proves (6) with no independence or approximation of the Wilson density.

**CHECKED · Payment.** If the right side is at most $B_0\sqrt{\mathcal V}\,a$ on every listed band, including those **below** $D^{-2}$, substitute the band mass directly in the filter preceding (V2). The dyadic sum is at most $32 B_0^2\mathcal V/(3n^4)$, $n=\lfloor D/32\rfloor$, in addition to the row's high-frequency error $O(D^{-16})$. Indeed sum $a^2\min(1,(2/(n^2a))^4)$ on either side of $2/n^2$ as two geometric tails. This avoids the factor 64 from bounding a band by its smoothed moment. It supplies no numerical $B_0$.

**ARGUED · Try (6).** Keep $U_a$ a sum of local invariant trials, beginning with the exact link integrations in §8. Take $W_a$ to be noisy physical block readings. The middle term is measurable in principle as the root mean square score of their output law under the normalized tilt by $\exp(\theta R_a)$ at zero, for bounded trials and a fixed channel. This follows by differentiating the density. If $C_a=O(1)$, the unobserved residual can have norm of order $\sqrt{a\mathcal V}$, but its visible regression must already be of order $a\sqrt{\mathcal V}$. A bound $C_a\gtrsim a^{-1}$ pays no power. Try these two measurements in that order before iterating a block construction. Choosing the exact nonlocal inverse for $U_a$ simply hides the missing band bound in the first term.

**CHECKED · Failure test.** For a centered unit invariant eigenfunction of frequency $a$ with overlap $r$ against $Y$, (6) cannot give a bound smaller than $|r|$. Making an almost perfect observation of that slow mode forces its overlap into the visible term unless the trial pays. This is consistent with the soft quadratic example of row 2585 §13.1. The test reorganizes the cost, without solving the scalar slow-mode problem.


## 11 · Choose the spatial weights before asking for a local gap

**PROVED · [Tan, Zhang and Liao, Theorems 1–2 and §IV A](https://arxiv.org/pdf/2612.35848#page=2).** In dimension $D\ge2$ on a periodic side $L$, let a finite-dimensional Hamiltonian be a sum of orthogonal nearest-neighbour bond projections with a common zero vector other than zero. Disjoint bonds commute. Every translated open box of $\ell+1$ sites per direction has all its positive eigenvalues at least $\gamma_\ell$. Write $K=D+5$, $U_D=(e/2)(D+5)^3/(D+3)^2$. For $4K\le\ell<L/2$ a lower bound on the periodic positive gap is
$$
 e^{-1-(D-1)/\ell}\left(\gamma_\ell-
 {U_D\over\ell^2}(1+18K/\ell)e^{(D-1)/\ell}\right)
$$
when the bracket is positive. The optimal large-box threshold coefficient in their product class has leading slope $e/2$ as dimension grows **after** the box limit. The paper reports Lean proofs. I have not run them.

**CHECKED · Recipe.** Form a weighted box sum using longitudinal bond weights $c_j$ and transverse site weights $d_i$, multiplied over directions. Take $r=\ell/(\ell+K)$ and
$$
 c_j=1-{r^{j+1}+r^{\ell-j}\over1+r^{\ell+1}},\quad
 d_i=(c_{i-1}+c_i)/2+z,\qquad c_{-1}=c_\ell=0.
$$
The difference equation $2c_j-c_{j-1}-c_{j+1}=(1-r)^2(1-c_j)/r$ smooths the boundary. Write $Q_u=\sum u_i^2$, $A_u=\sum u_iu_{i+1}$, $P_0=\sum c_id_i$. Raise the common shift $z$ to the first positive root of $A_cQ_d-P_0^2$ or $Q_cA_d-P_0^2$. The constraints align the largest parallel-pair overlap with the perpendicular one. Expand the sum of squared translated boxes. Disjoint products are positive. The dangerous collinear anticommutator costs at most the sum of its two projections from below, by positivity of their squared sum. This is why endpoint smoothing matters.

**ARGUED · Hold at the operator check.** A four-dimensional elementary Wilson link update and the opposite link of its plaquette have disjoint endpoints but share a conditional interaction. The required commutation cannot be inferred from the drawn bond graph. A regrouping would also owe a gap for almost every frozen exterior and a justified passage to continuous spins. In the applicable geometry the large-box price in four dimensions begins at $U_4/\ell^2$, about $20.22/\ell^2$ for this trial. A typical or periodic local gap on a different graph does not pay that price.

## 12 · Use a spatial Green function without paying the inverse smallest eigenvalue

**PROVED · [Fan Yang and Jun Yin, Lemma 4.1, pp. 21–22, and application after (4.47)](https://arxiv.org/pdf/2612.36895#page=21).** On a $d$-dimensional discrete torus with $d\ge3$ use counting norms and the unscaled positive graph Laplacian $\Delta$. For mean-zero vectors $v_j$,
$$
 \sum_j\langle v_j,\Delta^\dagger v_j\rangle
 \le C_d\left(\sum_j\|v_j\|_1^2\right)^{2/d}
         \left(\sum_j\|v_j\|_2^2\right)^{1-2/d}.
$$
The single-vector statement suffices by Hölder. The paper uses this after separately estimating two norms of the increments of a resolvent observable. The estimate itself has no random-matrix hypothesis.

**CHECKED · Scale.** At nonzero frequencies up to $r\le1$, Fourier coefficients are bounded by $\|v\|_1/\sqrt{L^d}$ and the sum of inverse symbols costs at most $C_d L^d r^{d-2}$. The high modes cost $C_dr^{-2}\|v\|_2^2$. Balance at $r=(\|v\|_2/\|v\|_1)^{2/d}$ for $v\ne0$. In four dimensions this gives a geometric mean of the two sums. A column supported in $M$ sites pays at most $C\sqrt M$ times its squared norm, independently of the rest of the volume. A first Fourier mode spread over the whole torus really can cost order $L^2$.

**ARGUED · Hold for R.** This would price a sum of localized, mean-zero Ward sources if their inverse were the ordinary spatial Laplacian. In the current problem the slow resolvent acts on **functions of the configuration**. A comparison of those two quadratic forms would be a theorem. Row 2585 §13 already tests a closely related free comparison. Check the constant mode, then the soft scalar insertion, before invoking a spatial inverse. The source's Anderson conclusion does not supply this comparison.

## 13 · Test mixing with a deliberately rare boundary reading

**PROVED · [Capel, Alhambra and Pérez-García, Main results 1–3 and (12)](https://arxiv.org/pdf/2612.37553#page=5).** In one dimension they give a four-state quantum spin chain with two-site interactions decaying as $\exp(-s^\gamma)$, $0<\gamma<1$. At sufficiently low positive temperature the supremum change of a norm-one distant observable under a positive local postselection is two at every separation, and the multiplicative mixing quantity is infinite. The supremum permits intervals of unbounded length. For their translation-invariant exponentially decaying class at every positive temperature both quantities decay exponentially. For stretched tails they get an upper estimate at high temperature.

**CITED · Mechanism.** In addition to $0,1$ use a blank and an emitter. Occupation flips spins to the right with stretched-exponential coefficient. An emitter flips them to the left with exponential coefficient. Choose many widely separated empty intervals amidst blanks on the left and ask for no blanks on the right. In the positive closed-path expansion compare a blank to an emitter at one right site. For a path touching every selected interval the first flips give a loss at most $(1-\eta_r)^{m-1}$ with $\eta_r=(1-e^{-1})e^{-2r}$ and $m=\lceil e^{3r}\rceil$. Paths missing an interval need a different argument, the return-weight estimate in [Appendix B](https://arxiv.org/pdf/2612.37553#page=16). The left interval is extraordinarily long. Ordinary two-point testing does not see this adversary.

**CHECKED · Which bound fails.** If $P(B)\to0$ while $P(B\mid A)\to1$, then $2\,1_B-1$ has norm one and changes expectation by nearly two, while the unconditional covariance of the indicators is bounded by $P(A)$. Thus the effect is compatible with small additive correlations for rare $A$.

**ARGUED · Hold as a warning.** Keep the fine-law expectation in (2) and (6). Replacing it by a supremum over conditioned outputs can introduce a stronger task. This example involves noncommuting spins, long tails and growing supports. It is no counterexample to finite-range Wilson mixing. A proposed proof using effective stretched tails alone should first price the largest allowed conditioning set and the probability of its exceptional values.


## 14 · Make deletion and contraction use the same proportions

**PROVED · [Wu and Yang, Theorem 1.2 and §§5.1–5.5](https://arxiv.org/pdf/2612.37386#page=2).** In a finite random-cluster law with $1<q<2$ and arbitrary edge probabilities, put nonnegative mass on vertices. Call a cluster large at mass at least $n>0$. Let $D$ mean there are **distinct** large clusters meeting $A_-$ and $A_+$ respectively. Let $V_S$ mean no large cluster hits $S$. The sets may overlap. Then
$$
 P(D\cap V_S)\le P(D)\,P(V_S)^{((2-q)/500)^2}.
$$
Merging two clusters can destroy $D$, precluding a direct monotonicity argument. If the last factor is at most $1/5$, then $4P(D)/5$ is at most the sum of the analogous probabilities for $(A_-,S)$ and $(S,A_+)$. On $D\setminus V_S$ the large cluster at $S$ differs from at least one of the original two.

**CHECKED · The adjustable split.** Give each cluster an active mark with probability $1/q$. The resulting cluster weights are $1$ and $q-1$. With a root forced active, contracting an edge to another active cluster costs no cluster factor. For edge odds $w$ each auxiliary partition sum initially splits into deletion plus $w$ times contraction. Increase the field at the far vertex on the deletion branch by $x$. For a signed field multiplier $\sigma=\pm1$ the deletion sum gains exactly $(e^{\sigma x}-1)$ times the contraction sum. Replace the coefficient $w$ by $1+w-e^{\sigma x}$ to preserve the total. For $\sigma=1$, $0\le x\le\log(1+w)$ sweeps the contraction share down to zero. The paper brackets a second share within that interval, so Hölder on the two branches can be made exact on the necessary side. Its second field controls the price of doing this repeatedly. The bracketing and the other multipliers need the source's full induction.

**ARGUED · Hold.** This is a useful prescription when a comparison loses at each merge. Find a positive label of merger weight exactly one, then test whether the two desired shares are ordered. The exponent is zero at $q=2$ and tiny nearby. Even at $q=1.5$ the example threshold requires $P(V_S)\le5^{-10^6}$. A center sign with two values does not justify the hypothesis, much less the induction for a nonabelian weight.

## 15 · Complete a fluctuating stiffness by adding exactly the missing covariance

**CITED · [Goel, 2D principal chiral models, §2.2, (3)](https://github.com/david44hello/paper_one_loop_mass_gap_2d_principal_chiral_models/blob/963aec77aed55fe6f1dec7e6d8babb24d2b82cf4/one_loop_mass_gap_2d_principal_chiral_models_v3.pdf).** This is an updated repository paper also listed late on 22 December. The transferable identity comes from conditioning a large square on the boundaries of its $L^2$ cells. It is a component of a proposed long-scale step with further inputs. I do not certify its mass law.

**CHECKED · General form.** Condition on a separator $B$. At fixed separator let the negative log partition function, including any boundary energy, be $F_B(t)$ under a vector twist $t$. Suppose the separator base measure is fixed and differentiation under both integrals is valid twice. Let $j=\nabla F_B(0)$ and $H_B=F_B''(0)$. Use the actual marginal of $B$ at zero. For the full stiffness,
$$
 H=E H_B-\operatorname{Cov}(j).
$$
If $H_B\preceq V$ almost surely for a deterministic matrix $V$, take fresh standard Gaussian $g$ and set $J=j+(V-H_B)^{1/2}g$. Then
$$
 H=V-\operatorname{Cov}(J).
$$
In the paper the constant twist seen by one cell is divided by $L$. This gives $j=L^{-1}\sum j_c$ and $H_B=L^{-2}\sum H_c$. Independent cell noises with covariance $vI-H_c$ enter with coefficient $1/L$, precisely producing $vI-H_B$. Omitting the factor on either current or noise destroys the identity.

**ARGUED · Try on the twist side.** A lower bound on variance can be obtained with a single test. For a real centered probe $Q$ with variance one and a direction $u$, $u^\top H u\le u^\top V u-|E[Q\,u^\top J]|^2$. Use a separator current for $Q$ and check whether it sees the holonomy after conditioning. If the separator response is identically zero by a change of variables, only the noise rebate remains. If $V$ requires worst pins with a cost proportional to transverse area, compare that cost to the squared overlap before the next blocking. For a finite twist one still needs the curvature along the entire interpolation, the initial slope, and compatibility with the neutral bound at the same scale. This complements the two-copy lower bound in the 22 December scan §3.

## 16 · A small Wilson box and a transferable error calculation

**CITED · [Canli, version 10, §§3 and 8](https://github.com/arhancanli/yang-mills-mass-gap/blob/f81981ce12f300b2d2bbd07cade68eb933ec13e2/paper/PAPER.md).** There are two different claims here.

* On a fixed $2\times4^3$ SU(2) box the report gives $2\log Z_2-\log Z_4\le0.0444$ through bare $b=4/g^2=0.91$, with a size-specific sufficient threshold $0.0445$. The [new interval note, §§0, 3–7](https://github.com/arhancanli/yang-mills-mass-gap/blob/f81981ce12f300b2d2bbd07cade68eb933ec13e2/seeds/v3/interval/INTERVAL.md) reports $0.04424$ on $[0.85,0.91]$ by the first route. Its next chord to $0.92$ fails. This is a failure of an upper estimate. Two codes use different recouplings but share shell data and some formulas. I have neither audited those data nor run either code.
* The continuum implication uses a different test, for example a strict limiting upper bound $0.058$ on a matched running-coupling window at a fixed physical side with growing lattice size, relative to a stipulated construction. Version 10 leaves the input open. The tiny bare box cannot establish it. A gap in lattice units from a box is also a different output from the signed polymer and perturbation control in the lane. I would track $0.91$ separately and retain the record's $0.816009490$.

**CHECKED · Portable step from the interval note §2.** Consider a straight-line polynomial calculation with sums and products. Expand it as a tree including repetitions of shared factors. Suppose each resulting monomial carries at most $N$ relative perturbation factors $1+\delta$, $|\delta|\le u$, **counting multiplicity**, $Nu<1$. Underflow, overflow and errors in elementary input functions need separate treatment. Replace inputs by absolute values and every subtraction by addition to compute a majorant $M$. With $g_N=Nu/(1-Nu)$ the absolute error is at most $g_N M$, since $(1+u)^N-1\le g_N$. If even the positive majorant is computed with the same allowance and $g_N<1$, use $\widehat M/(1-g_N)$.

For a signed overlap suppose an omitted tail costs $\sqrt{d\,\tau_a\tau_b}$ and the rounding allowance costs $\sqrt d\,g h_a h_b$ with all factors nonnegative. By Cauchy–Schwarz on two coordinates their sum is at most
$$
 \sqrt{d\,(\tau_a+g h_a^2)(\tau_b+g h_b^2)}.
$$
So every subsequent operation using the one-sided tail budgets can use the same proof with the enlarged budgets. This keeps cancellations in the retained overlap. The unsigned sum only pays for the arithmetic error.

**ARGUED · Try in any direct finite-box comparison.** Check a low-spin block against an orthogonal recoupling and a rotation of the box, keeping track of which terms are omitted in each orientation. A planted missing dimension factor should be detected near saturation. The note reports three cases where even that error was hidden by slack. Reject the arithmetic certificate if the majorant swamps the desired signed margin or a repeated product is charged only its dependency depth. This tool may reduce the verification burden. It gives no asymptotic reduction of the number of states.


## 17 · Choose common Euclidean samples before comparing two Hilbert spaces

**CITED · [Yu Tong, GPT-generated paper, Theorems 1.1–1.2](https://hexagonmath.org/pdf/2612.06184v1#page=5) and [repository release](https://github.com/YuTong94/LatticeDiscretizationLGT/tree/4b5f90bbf94df75a6b63cdf6c2f266980d7199f1).** This arrived after the previous snapshot. It concerns thermal SU(2) Kogut–Susskind theory with **two** spatial dimensions, fixed physical torus, parameters and finitely many grid-aligned rectangular loops at fixed positive spatial flow times. The claimed equal-time comparison, coarse mesh $a$ against any finer mesh in its refinement sequence, costs $C\exp[-c(\log(L/a))^\kappa]$, $\kappa=10^{-11}$. For $m$ insertions at ordered product positions and real times in a fixed bounded box, the claimed estimate uses $1+\lfloor m/2\rfloor$ successive logarithms. Its [short-slab estimate (K1)](https://hexagonmath.org/pdf/2612.06184v1#page=12) spends $O(a^5)$ per cell on the regular event, hence $O(a^2)$ for $O(a^{-3})$ cells. Removal of restrictions is a separate Proposition 6.1. The constants need not be uniform in the physical parameters, flow times or supports.

**PROVED · Portable argument in [Lemma 12.1 and §12.4](https://hexagonmath.org/pdf/2612.06184v1#page=79).** Suppose a scalar analytic test $f$ has sup norm $\le M$ and samples at prescribed $y_j$ all bounded by $M/A$. Suppose these two facts imply $|f(z)|\le\epsilon M$ with $A>0$. Assume this homogeneous statement on the whole test space for arbitrary $M$. To make **one** linear rule valid even on large samples, embed the space by
$$
 f\mapsto (f,A(f(y_j))_j)
$$
in the maximum norm. The evaluation at $z$ has norm at most $\epsilon$ on this graph. Extend it to the product by Hahn–Banach and write the extension as $\lambda(f)+\sum b_j u_j$. On the graph take $c_j=A b_j$. This yields
$$
 |f(z)-\sum c_j f(y_j)|\le\epsilon\|f\|_\infty,\qquad
 \sum |c_j|\le A\epsilon .
$$
**CHECKED · Small sharpening.** The last estimate uses the exact dual of the finite maximum norm, choosing phases in all sample coordinates at once. The text's coordinatewise estimate $N A\epsilon$ suffices there. A common rule works in unrelated Hilbert spaces by applying it to every scalar matrix coefficient against a unit test vector, then taking a supremum.

**CITED · The real cost.** In the source, $A=e^{38N}$, $\epsilon=3e^{-c_*Nu}$ at a small positive real displacement $u$ from the imaginary axis. Removing $u\asymp N^{-1/2}$ uses a Euclidean continuity bound. Replace the two outside vectors of an ordered correlation together, **bound their joint error before expanding either**, then expand. For two unit vectors approximated within $\eta$ across a contraction, the error is at most $2\eta+\eta^2$. Only earlier coefficient sums multiply this error. The remaining comparison on Euclidean samples pays every coefficient sum.

**ARGUED · Hold for field matching.** This is relevant if comparing Euclidean data against the real-time compact words of §4. First test whether the two cutoffs share a strip and a modulus for vectors approaching its boundary. If a single sample error times the common coefficient budget diverges, scalar interpolation does not fix the comparison. Even the source's single-log bound is slower than any positive power of $a$. It cannot, just by substitution, pay (3) on the prescribed polynomial scale. The theorem also gives no thermodynamic ground-state limit.

## 18 · Encode an entire countable model by two parameters in an extension

**CITED · [Glazer repository, ChatGPT manuscript, Theorems A–B](https://github.com/elliotglazer/astra-6-3-math/blob/b9573a37ff06921524e682c0bf228411b8c83d29/sequential-tightness/manuscript/sequential-tightness.pdf).** The 23 December release considers countable sequential theories in countable signatures. Its main conclusion upgrades isomorphism of bi-interpretable models to definability with parameters of an isomorphism in a given presentation. The [project record](https://github.com/elliotglazer/astra-6-3-math/blob/b9573a37ff06921524e682c0bf228411b8c83d29/sequential-tightness/README.md) describes model-assisted reviews. I have not checked the full transfer through the constructible universe.

**PROVED · [The first lemma in §2](https://github.com/elliotglazer/astra-6-3-math/blob/b9573a37ff06921524e682c0bf228411b8c83d29/sequential-tightness/manuscript/sequential-tightness.tex#L191-L222).** Let $B$ be countably infinite. Assume a parameter-free relation $R(x,u)$ on the domain codes an empty column and adjoining any point to any column. Some countable elementary extension has parameters $(b_0,c)$ from which every old element is individually definable using just $R$.

**CHECKED · Why.** Finite sets are columns. Encode an ordered pair via columns for $\{x\}$ and $\{x,y\}$ and then their pair, using equality of represented sets where necessary. Repeated codes do not cause ambiguity in recovering the endpoints. Enumerate the old elements without repetition. Require the graph coded by column $c$ to have $b_i$ as the unique endpoint of a walk of length $i$ from $b_0$ for every standard $i$. Every finite list of requirements is met by an initial path long enough. Apply compactness to the elementary diagram and take a countable model. The formula for each old endpoint uses a fixed finite walk length.

**ARGUED · Hold.** This is a neat way of replacing countably many parameter names in a formal interface. The extension and the individual formulas are essential. It neither bounds the length needed uniformly nor takes a norm limit back to the original representation. In particular it cannot turn estimates for every fixed loop into a common physical rate for words of growing degree. The §4 argument really needs its topological input.


## Other direct claims and decisions

**CHECKED · Read the hypotheses of the Lean declarations.** The [SU(N) manuscript, Theorem 1.1](https://github.com/umpolungfish/yang-mills-lean4/blob/2cf13466d9a9a6ca3119ba06ee76298e8ed73488/paper/yang-mills-formalization.pdf) uses a [master declaration with two explicit core arguments](https://github.com/umpolungfish/yang-mills-lean4/blob/2cf13466d9a9a6ca3119ba06ee76298e8ed73488/Imscribing/YangMills/BalabanRGToClayMaster.lean#L282-L295). The [first structure](https://github.com/umpolungfish/yang-mills-lean4/blob/2cf13466d9a9a6ca3119ba06ee76298e8ed73488/Imscribing/YangMills/BalabanRGToClayMaster.lean#L39-L115) requires a positive $\Delta$, convergence, a strict variance witness and, at lines 99–107, exponential contraction of the finite-volume shifted forms at rate $2\Delta$ for every vacuum-orthogonal input and all nonnegative times. The field named for separated nontriviality at lines 67–70 quantifies disjoint $f,g$ but does not tie the nonzero two-variable test $F$ to them. A second [unconditional declaration](https://github.com/umpolungfish/yang-mills-lean4/blob/2cf13466d9a9a6ca3119ba06ee76298e8ed73488/Imscribing/YangMills/MassGapInstances.lean#L213-L244) inhabits a spectrum on two elements with energies 0 and 2. Neither displayed declaration supplies the missing estimate. I did not run the files or establish a negative claim about every other file in that repository.

**CITED · Related theories.** [Francescato's revised three-dimensional SU(2) note](https://github.com/altair-veyr/su2-3d-lattice-gap/blob/5c88519c8559e01e7922325afd29680813f8ca6d/note-continuum-2026-v3/note.pdf) also leaves a physical seed conditional. The [three-dimensional abelian Higgs manuscript](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/paper/mass_gap_abelian_higgs_3d.pdf) reports a small-coupling result at fixed classical mass ratio without monopoles, including a positive truncated four-point witness. It has a massive comparison field after blocking. [Li's planar sine-Gordon manuscript, Theorem 1](https://github.com/mengkunli-byte/sine-gordon-mass-gap/blob/069442d801df3d991b617be3f59d8ec550c93dbe/D3.pdf) treats a particular Dirichlet limit at $0<\beta^2<8\pi$. [Goel's magnetic Ising manuscript](https://github.com/david44hello/paper_3d-ising-magnetic-mass-gap/blob/14b1891ffa4ef98c8f511a0575a574c5c429c010/paper/3d_ising_magnetic_mass_gap_v3.pdf) uses a nonzero scaled magnetic field. I have not certified these programs. The respective first obstacles are the same seed, a massive starting field, a scalar Fourier representation, and a nonzero external perturbation.

**CHECKED · Direct arXiv screen.** The three new primary hep-lat listings address [one-loop operator matching](https://arxiv.org/abs/2612.35849), [finite-temperature two-colour screening](https://arxiv.org/abs/2612.36933) and [estimation of energy levels from numerical data](https://arxiv.org/abs/2612.37505). None provides a uniform pure-gauge vacuum bound in four dimensions. The strongest transfer I found today came from a scalar stochastic evolution. I also kept [the hard-core transition](https://arxiv.org/abs/2612.37337) and [correlation inequalities on ordered lattices](https://arxiv.org/abs/2612.36052) on the shortlist. High-dimensional phase coexistence and a partially ordered state space are both substantive hypotheses to check before importing those arguments.

## What to try, in order

**ARGUED · Ten tools, five concrete checks.** The count includes hand transfers and diagnostics. The first two checks bear directly on the current plan.

| Priority | Tools | First calculation | Stop this attempt if |
|---|---|---|---|
| 1 | [§1](tools/log-harnack-flow.md) and [§2](tools/stopped-sphere-channel.md) | At fixed output scale and a shared partial path, estimate the off-diagonal fine-minus-reference covariance square sum per active row. Verify deterministic radii or price the exit times. | The comparison loses a full output volume or only bounds separate marginals. A slow upper estimate rejects this proof route, without disproving X. |
| 2 | [§8](tools/denominator-projection.md) and [§10](tools/invariant-localization.md) | Contract one centered score against closed staple probes. Test the visible regression and posterior variance in (6) around $a=D^{-2}$. | The gain misses $(c-1)EP^2$ or the regression exceeds the band budget. A successful single band still owes both tails. |
| 3 | [§3](tools/local-tilt-cone.md) and [§7](tools/two-neighbour-rayleigh.md) | On physical blocks compare propagation speed to relaxation. Use an invariant Rayleigh trial to rule out optimistic slab constants. | The physical decay rate tends to zero or the angle is too large. |
| 4 | [§4](tools/compact-word-density.md) and [§5](tools/commutator-pencil.md) | Match compact words to the same reconstructed representation and retain a nonzero norm with bounded energy per norm. | The probes fail totality, or the only upper witness disappears in the limit. |
| 5 | [§15](tools/stiffness-completion.md) and [§16](tools/overlap-roundoff.md) | On the older twist or box route measure the separator overlap and the signed arithmetic margin. | The noise accounts for all the variance, or the certified allowance already exceeds the margin. |

**ARGUED · Keep in reserve.** [§6](tools/subquadratic-tail.md) and [§13](tools/rare-boundary-reading.md) are warnings. [§9](tools/matching-first-exit.md), [§11](tools/helmholtz-knabe.md), [§12](tools/torus-green-interpolation.md) and [§14](tools/random-cluster-separation.md) require a missing representation or comparison. [§17](tools/common-sample-rule.md) is for later field matching. [§18](tools/elementary-path-code.md) belongs in the general library. No new value of the continuum mass, crossover estimate or admissible cutoff-uniform Wilson constant follows from this scan.


## Source and coverage ledger

**CHECKED · Snapshot.** Wednesday 23 December 2026 by arXiv announcement date, which can be weeks after initial deposit. The last [Hexagon](https://hexagonmath.org/search) refresh was 11:31:28 UTC, 06:31:28 in New York. GitHub is a change scan against the previous pins, supplemented by new discoveries since roughly 10:00 UTC on 22 December. Sources were read at different times. No forecast of later releases is included.

**CHECKED · Lab sources first.**

* [OpenAI math](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2) is unchanged at 25d68c071b, dated 20 December. The [OpenAI organization](https://github.com/orgs/openai/repositories), [research page](https://openai.com/research/) and [feed](https://openai.com/news/rss.xml) supplied no new qualifying paper I could identify. The feed's latest items were financial services, safety cases and Canada. All eleven visible [Yang–Mills group repositories](https://github.com/orgs/yang-mills-group/repositories) had last pushes in November or earlier.
* [Anthropic formal math](https://github.com/anthropics/formal-math/tree/6bb031d7ecd6f25331359cd20e5d4333f389da9b) remains at 6bb031d7ecd6 from 2 December. The [organization](https://github.com/orgs/anthropics/repositories) shows the initial crypto-notes publication at a9d52cd52f43, 22 December 18:49:43 UTC. Publication facts only, excluded from the reading queue. The [research page](https://www.anthropic.com/research) links a [22 December account by Ben Safdi](https://www.anthropic.com/research/will-claude-discover-dark-matter) of finite-element modelling for an axion experiment. Its [linked numerical project](https://github.com/bsafdi/axionMultiPhysics/tree/127e8ff8e050c4207d4f81457054b72a667c3887) last changed on 9 December. Its arXiv links predate this issue. No new mathematics paper identified there.
* [Levent Alpöge](https://alpo.ge/) matched yesterday's saved page byte for byte. [Andrew Sutherland](https://math.mit.edu/~drew/) lists the FLT contest on 21 December. I found no later qualifying item on the page. The [Sussman experiment](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/tree/3932084a9b82fc79466b4a2faad9ec032b637445) is unchanged at 3932084a9b82. The three main math or experiment heads were rechecked near the end. I used the first 100 repositories ordered by push at each large lab, searches of current author and affiliation evidence and the linked collections. I have no complete staff roster or guarantee of recovering anonymous work.
* I found no new in-scope paper I could attribute to either lab as publisher on those pages. The queue opens with [the Glazer collection's new release](https://github.com/elliotglazer/astra-6-3-math/tree/b9573a37ff06921524e682c0bf228411b8c83d29/sequential-tightness) and [the Lucas–Claude paper](https://github.com/michaelClucas/WightmanToAlgebra/tree/3e6c6824432d4c03dee9b4784f08b34192e94551), then prominent named collaborations and identifiable model assistance. Model use does not establish employment or institutional endorsement. Other examples worth reading for provenance are [Pisier's dichotomy](https://arxiv.org/abs/2612.36542), [a Hamiltonian-cycle proof](https://arxiv.org/abs/2612.37713) and [an operator-theory counterexample](https://arxiv.org/abs/2612.37573).

### Count one paper once

**CHECKED.** A screen means title, subject and abstract or repository description, with targeted searches and selected proof sections. This is not a count of full mathematical reviews. The [paper inventory](work/screened.tsv) has one line per counted item. The [raw listing manifest](work/manifest.tsv) retains version information and machine flags. A separate HTML parser using link attributes reconciled the daily identifiers. I consolidated version numbers, checked normalized titles and looked for similar cross-source titles. Different descriptions of one work and unmarked revisions can still evade these checks.

| Source | Papers screened | In [AI reading queue](work/ai-papers.tsv) | Scope |
|---|---:|---:|---|
| [arXiv](https://arxiv.org/list/math/2026-12) | 2,227 | 687 | 2,332 new listing rows, continuous identifiers [2612.35529](https://arxiv.org/abs/2612.35529) through [2612.37755](https://arxiv.org/abs/2612.37755) |
| [Hexagon](https://hexagonmath.org/search) | 259 | 255 | 260 distinct dated versions, latest per base ID. 242 v1 and 17 updated works |
| [Repository manuscripts](work/repo-papers.tsv) and [additional releases](work/extra-papers.json) | 102 | 86 | New or materially updated papers, notes, reviews and separately readable volumes, with one combined graceful-tree comparison. Excludes superseded copies and standalone code changes |
| **Total** | **2,588** | **1,028** | Latest dated version per work, with matched cross-posts combined |

**CHECKED · arXiv detail.** The 21 lists were math, math-ph, hep-lat, hep-th, hep-ph, hep-ex, quant-ph, cond-mat, cond-mat.stat-mech, gr-qc, nlin, physics, nucl-th, nucl-ex, astro-ph, stat, cs, q-bio, q-fin, econ and eess. 662 cross-list rows and 1,643 replacement rows were kept out of the new-paper count. There were 17 distinct extra cross-list identifiers and 1,242 distinct replacements. The [shortlist](work/shortlist.tsv) follows method, gauge, mixing and provenance signals. The new arXiv method flags are deliberately overlapping, with 19 gauge, 54 mixing, 51 other method and 132 AI or formal signals, 245 unique with at least one flag.

**CHECKED · Disclosure search.** In addition to the full metadata pass, 1,311 selected arXiv papers had a usable text search or a directly extracted body. These include all 564 new primary math listings, 21 math-ph, 67 hep-th, three hep-lat and three nlin, with overlaps, plus cross-disciplinary candidates. I searched for AI disclosures and varied the model names and wording on subsets, supplementing indexed finds with 131 arXiv PDFs and 15 HTML extractions. A successful text query does not show that every page, footnote or spelling was indexed. One numerical-paper disclosure came directly from the listing outside this focused set. The [evidence index](work/ai-evidence.tsv) points into the saved extractions and queries. Its numeric field groups papers for reading order. It does not measure the extent of AI assistance. L and P markers follow the indexed text, PDF and HTML numbers refer to lines of local extractions, and meta refers to listing evidence.

**CHECKED · Inclusion.** I counted disclosed research, verification, coding, plotting, drafting and language help, even where the authors explicitly reserve every proof for themselves. For instance [2612.37568](https://arxiv.org/abs/2612.37568) qualifies for proofreading. [2612.36562](https://arxiv.org/abs/2612.36562) gave no affirmative use in its declaration. I included mathematical statistics, theoretical computation and substantive mathematical models, including papers that also study AI if there is a separate mathematical contribution with disclosed assistance. I excluded model benchmarks and incidental citations. This boundary is a judgement call. Hexagon had 150 primarily AI and 103 mixed records. Two other records had affirmative evidence, [06502](https://hexagonmath.org/2612.06502v1) and [06379](https://hexagonmath.org/2612.06379v1). No positive use was located for the other four. Primary text labels do not measure human understanding or authorship of the argument.

**CHECKED · Repository detail.** Public search and follow-up author searches returned 773 distinct repository names. The [initial comparisons](work/github.tsv) and [author follow-up](work/author-heads.tsv) cover 171 distinct candidate repositories in total. The first pass had 26 matching heads, 20 changes, 55 newly examined heads and one inaccessible repository. Supplementary collections include [Lopez](https://github.com/Javilop), [Rusakiewicz Serna](https://github.com/jrusakie), [the Mandelbrot audit](https://github.com/elliotglazer/mlc-audit), [the cubic-surface drafts](https://github.com/elliotglazer/cubic-rational-solubility), and [the digit review](https://github.com/eldernos/MathematicsResearch/blob/c4cac31130434e490ffc1970884824e136cd8652/review/Review.pdf). For the cubic project I kept B, C and the extended working compilation, omitting superseded A and the shorter overlapping D. Earlier paper dates can occur when a new public deposit or revision arrives. I kept 16 repository manuscripts without a located positive disclosure out of the queue, including the revised Foss paper. Yesterday's queue alone is insufficient evidence of its provenance.

**CHECKED · Catch-up and failures.** The [separate 22 December catch-up list](work/ai-carryover-2026-12-22.tsv) has 332 lines and is outside both totals. Of 347 records absent by identifier from the previous queue, 341 carried an AI or mixed text label. Eight also have releases in the main queue and one was outside permitted scope. Prior-day records may include updates. A guessed MIT papers URL returned 404 and the main page was used. The public repository nihilist-narwhal/yang-mills also returned 404. Several indexed finds failed and were supplemented with direct reads. The standalone PDF text program was unavailable, so I used text extraction from the local PDF library. A process-priority request failed. A scratch script name initially shadowed a Python module and was corrected. None of the reported mathematical checks is a new proof-assistant run.

**CHECKED · Reproduction trail.** The supplied read-only lane was identified as 3af9000cc. The source copy has no local history from which I could verify that identifier. See [source fingerprints](work/source-sha256.tsv), [retrieval log](work/retrieval.log), [listing log](work/listings.log), [coverage audit](work/audit.log) and [checkpoint](work/checkpoint.md). The full-text queue is a high-recall screening result. Undisclosed use, unsearched bodies, ambiguous affiliations, unindexed or private repositories, later posts and the scope exclusion above prevent a claim of completeness. No changes were made to the record.

RESULT: 2588 papers screened, 18 tools taught, 10 I would try on Yang–Mills.
