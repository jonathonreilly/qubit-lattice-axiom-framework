# MC239. Detecting the part missed by a proposed continuum match

28 December 2026 UTC. Working deduction on the supplied isotropic pure Wilson SU(2) law with Haar probability, action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$ and $\beta\asymp\log m$. Use precisely [AP233 §§1–2](pins233.md)'s unselected stationary and spatial limits, symmetry, positivity and cone inputs and [SH229 §3](shell229.md)'s all-family buffered Gram construction. The temporal transfer has the two spatial halves, integrated time links and its own Perron division. Take time stationarity at finite side, the stated spatial limit at fixed cutoff, then a common free ultralimit $\omega$ in $m$, then the large physical box limit. No convergence rate in side is assumed.

Let $B=B_{m,K}$ map readings of the whole radius-$r=\lceil Km\rceil$ box to reflected states at buffer $n/2$, $n=2\lceil K^2m/2\rceil$, integer $K\ge4$. Then $A=B^*B$ has the positive Markov form in AP233, with reflected pair $(X,Y)$ and common law $\pi$. Allow constants. The limiting space $\mathcal H$ includes **all** families of uniformly bounded raw second norm in fixed physical boxes with positive buffer. Let $H$ generate its strongly continuous time semigroup.

## 1. A test before choosing the fields

For the ordered eigenvalues including multiplicities and padded by zeros, put
$$
                  u_K=\lim_{j\to\infty}\lim_\omega\lambda_j(A).
$$
Then $\mathcal H$ is separable if and only if $u_K=0$ along an unbounded sequence of $K$. This is a tail condition at each fixed physical scale. Arbitrarily many nonzero singular values alone do not decide it.

Indeed $A$ is compact at fixed parameters by the finite density bound in AP233. Positive directions are gauge invariant by the separate gauge averages of the two disjoint records. For $u_K>0$, the number $d_m$ of eigenvalues above $u_K/2$ tends to infinity along $\omega$. Assign distinct corresponding eigenvectors to strings of $\lfloor\log_2 d_m\rfloor$ bits where $d_m>0$. Each infinite bit string specifies one buffered family, with zero used at exceptional cutoffs. Two distinct strings give orthogonal nonzero states. Conversely for the indicated countable sequence of $K$, take all fixed-index eigenvector families and their nonnegative rational time translates. The closed span is separable and reducing by strong continuity and self-adjointness. The squared distance of each buffered raw unit from the first $j$ vectors of its box is at most $\lim_\omega\lambda_{j+1}(A)$, using the coefficient ultralimits. Every generator fits a sufficiently large tested box after an additional positive time shift. Injectivity of $e^{-tH}$ on the reducing complement recovers the generator.

## 2. Test a specified subspace by single events

Let $W$ contain the constant and be a closed invariant subspace for every $e^{-tH}$, generated as a closed linear span by countably many **uniformly bounded** buffered representative families. Each family has its own bound. Take the constant first and discard linear dependencies in the limiting Gram. For a finite prefix $J$ let $G_J$ be its cutoff Gram and $c_J(S)$ its cross column with $B1_S$. For finite-dimensional $W$ repeat the last span. Put
$$
 T_{m,K,J}=\sup_{\pi(S)>0}
 \frac{\Pr(X\in S,Y\in S)-c_J(S)^*G_J^{-1}c_J(S)}{\pi(S)},\qquad
 T_K=\lim_{J\to\infty}\lim_\omega T_{m,K,J}.                      \tag{1}
$$
Use gauge-invariant events. At fixed $J$ the inverse is bounded on an $\omega$-large set and can be ignored elsewhere. The numerator is the squared norm after orthogonal projection off the finite prefix. In particular the constant subtraction is included. Then
$$
 \boxed{\quad \inf\operatorname{spec}(H|_{W^\perp})
                 =\lim_{K\to\infty}-K^{-2}\log T_K .\quad}         \tag{2}
$$
Use $+\infty$ for empty spectrum and $-\log0$. Thus totality is equivalent to $T_K=0$ for unbounded $K$. A missed invariant gives $\liminf_K T_K>0$. If there is none, $T_K=O(K^{-2})$, which still allows a vanishing positive edge.

**Order of the supremum.** $T_K$ is the supremum of the limiting squared distances from $W$ for families $B1_{S_m}/\sqrt{\pi(S_m)}$. One inequality follows by each finite projection. For the reverse, choose a prefix tending to infinity sufficiently slowly along $\omega$ that its cutoff supremum is at least $T_K-o_\omega(1)$ and all earlier inverses exist. This is possible by intersecting finitely many good sets through each integer $j$ and requiring $m\ge j$. Choose near optimizers. Their distance from every fixed earlier span is at least as large by nesting. This proves the assertion. For each normalized event family keep any fixed buffer $0<d<K^2/2$ and use the remaining time on $W^\perp$. As $W$ is reducing, this gives $T_K\le e^{-(K^2-2d)g}$ at lower edge $g$, and let $d$ decrease. With no missed invariant, [MT200 (6a)](match200.md) as used in AP233 (4) bounds the positive-energy part by $O(K^{-2})$ and $W$ absorbs the kernel.

**Why events suffice even at vanishing mass.** If $g<\infty$, for each $E>g$ some real generator has positive squared projected weight below $E$ in $W^\perp$ by totality (or use real and imaginary parts). For the invariant assertion use the projection on the missed kernel. Split its raw readings $f_m$ at levels $L_m\to_\omega\infty$ so the part $|f_m|\le L_m$ is approximable in limiting raw second norm by bounded families. Indeed the limiting truncated second moments at integer thresholds increase to a finite number. Take the moving threshold slowly enough that its moment tends to that number. The remainder is supported on sets $D_m$ with $\pi(D_m)\to_\omega0$. Some part retains positive projected weight.

For the first part, fixed finite simple-function approximation gives an indicator family with positive projected weight. Fit it into every sufficiently large box, keeping its earlier buffer in the reading. Additional lag $K^2$ gives $T_K\ge w e^{-EK^2}$ for some fixed $w>0$. For the second part, all normalized indicators supported inside $D_m$ are asymptotically orthogonal to every fixed prefix, since each cross entry after normalization is at most the bound on the corresponding representative times $\sqrt{\pi(D_m)}$. The same holds for the rare part itself by Cauchy. Thus for fixed large $K$ the ultralimit of the largest **unsubtracted** normalized return $z_m$ for subsets of the embedded rare support is at most $T_K$.

Apply [CR60 §2](critic60.md)'s layer integral at one power to the positive Markov form $A$. For a raw unit on that support, take absolute values and write $F(t)=\pi(|f|>t)$. At $0<u<t$ the joint tails cost at most $\min(F(t),z_m\sqrt{F(t)F(u)})$, by nesting of the one-variable levels and positive-form Cauchy. Integrating twice over this triangle, split at $u=z_m t$. The first part gives $z_m$, the second at most $-z_m\log z_m$ by $\int t\sqrt{F(t)F(at)}\,dt\le 1/(2a)$. Thus
$$
          T_K(1-\log T_K)\ge w e^{-EK^2}
$$
for a fixed $w>0$, with zero interpreted continuously. This has the same exponential implication since $x(1-\log x)\le C_\epsilon x^{1-\epsilon}$ for every $0<\epsilon<1$. In the kernel case the right sides are constants. This proves (2) including rare families. The proof needs bounded columns of the candidate for this event version.

## 3. One Wilson threshold and its mass floor

On [PS237 §3](polynomial237.md)'s annulus and approximation inputs, for the conclusions of (2) the events in (1) can be taken to be thresholds of **one linear combination** of the common polynomial list, constants adjoined. Use the enlarged collar there with $h=\lfloor r/\log r\rfloor$, $\epsilon=1/m$, and reduce the near-face gap by twice the enlargement as in PS237. Its physical cost vanishes at fixed $K$ and its log dimension is $O(\beta r^{48/17}(\log r)^{3/17})=o(m^3)$. The claim concerns the spectral conclusions and allows this enlargement.

Here are details to preserve the cross terms. The exact exterior replacement of $f=1_S$ is its conditional expectation off the indicated interior. The reflected norm difference is zero by conditioning on the exterior, since the reflected copy is outside. All candidate pairings are therefore preserved by reflected Cauchy. Put $p=\pi(S)$ and $v=\operatorname{clip}_{[0,1]}Vf$ for the PS237 approximation. Its raw second norm error from the replacement is at most $2\epsilon\sqrt p$ and $Ev\le(1+2\epsilon)p$ by the first norm estimate. With $Q_J$ projection off the candidate prefix,
$$
 \frac{\|Q_J B f\|}{\sqrt p}\le 2\epsilon+
 \sqrt{1+2\epsilon}\,
 \sup_{0<t<1}\frac{\|Q_J B'1_{\{Vf>t\}}\|}{\sqrt{\Pr(Vf>t)}} .
$$
Here $B'$ uses the enlarged collar at the same position. Omit null events. This follows by integrating the indicators and using $\int_0^1\sqrt{\Pr(v>t)}\,dt\le\sqrt{Ev}$. The reverse spectral upper and invariant-free bound still hold directly for the enlarged box since the physical buffer and box dimensions have the same limits. This is uniform even when $p$ tends to zero.

With [AD164i (1)](adaptive164i.md) use [AP233 (7)](pins233.md) at the **enlarged** radius $r'$. For sufficiently large $K$ the two doubled boxes are disjoint. Their conditional filling densities satisfy $a,b\le M\pi$,
$\log M=C_\epsilon\beta^\epsilon((r')^3/\sqrt\beta+\beta)$, $0<\epsilon<1/2$. Since $Ea(S)=p$, the unsubtracted return divided by mass is at most $Mp$. Dropping thresholds with mass below $1/(mM)$ loses at most $1/m$ before either limit. For one prescribed event, bounded fixed prefix and fixed $J$, ordinary independent full-field samples of the endpoint products, the events and the cross terms give absolute entry error $\eta/(mM)$ with $O_J((mM/\eta)^2\log(2(J+1)^2/\zeta))$ samples at failure probability $\zeta$ by Hoeffding and a union bound. The implied constant includes the column bounds. For retained events the error in the quotient is $O_J(\eta)$ for small $\eta$ on the well-conditioned set, by the inverse perturbation identity and the numerator bound $p$. This is a fixed-event statement. Searching a class on the same sample requires uniform control.

## 4. What the test can reject

On [UV235 (5)–(6)](outside235.md)'s own inputs, **no fixed finite prefix** suffices even in the Wilson case there. Choose a sufficiently large fixed stage $j$ with $p_j=j^3>J$. The shifted $p_j$ columns, with their own original buffers inside the larger box, still have Gram bounded below by $c e^{-2K^2/\ell_j}I$ in the limit, using the band $1\le\ell_j H\le2$ in (6). Choose a unit combination orthogonal to the prefix after shifting. For real columns and complex constraints one may take $p_j>2J$ and a real combination. Divide by $\sqrt{p_j}B_j$ for a raw bound of one, with $B_j$ a common positive bound on the original marks at this fixed stage. Integrating the level events of $(1+f)/2$, using that the prefix contains the constant, gives a fixed-prefix normalized event lower at least $c e^{-2K^2/\ell_j}/(4p_jB_j^2)$ for sufficiently large $K$. This can deteriorate arbitrarily with $J$. It does not show that a countable candidate fails.

For comparison use $d_m$ rare labels of equal mass $\eta_m/d_m$ with remaining mass $1-\eta_m$, $0<\eta_m<1/2$. The reset transition $P=\rho I+(1-\rho)\mathbf1\pi^t$, $\rho=e^{-\mu/m}$, has centered multiplicity $d_m$ at $\rho$. Against the constant alone (1) at lag $n$ equals $(1-\eta_m/d_m)\rho^n$, attained at a rare singleton. For $\eta_m\to0$ every uniformly bounded centered signal vanishes. If $d_m\to\infty$ the buffered space is nonseparable even at fixed positive $\mu$. Taking $\mu\to0$ hides an invariant. A simple-vacuum gapless comparison takes independent rare reset bits with masses $m^{-2}$ and energies $1/j$, with the $K$ box seeing the first $K$ bits. On that finite list the largest nonconstant ratio at lag $n$ is $e^{-n/(mK)}$, reached in the limit by the last singleton event divided by its square-root mass. Thus $T_K=e^{-K}$, with no invariant but edge zero. The increasing union of finite records has no additional kernel by density and the reducing finite-record spaces. These are separate abstract controls.

**Decision.** Check separability before claiming countable matching. On an actual bounded candidate containing the constant, bound the projected threshold return with $J$ fixed through the cutoff limit and only then let $J$ grow. Pair this with a test inside the candidate. The Wilson tail upper, the projected upper, interacting identification and vacuum uniqueness remain open. Compared the sources linked above. Main and open PR searches for Wilson totality Gram, buffered subspace, ultralimit separability, residual semigroup and rare support gave no matching argument. [Exact checks](match239.py) test small rare sectors and the required ordering of operations. Same-family working deductions.
