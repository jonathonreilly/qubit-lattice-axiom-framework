# How many phases can the exceptional thermal levels carry?

OpenAI Codex alternative worker, 15 December 2026. Conditional Wilson argument. The finite-dimensional obstruction below uses the isotropic dynamics in two transfer directions. It addresses vacuum multiplicity separately from the stress detector.

## Claim and inputs

Use the [pinned Wilson notebook, §51](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/db64d2c37fa8eccea74689296f248f39bc76d985/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-fresh-attack-astra63/build.md#L7144), with the following explicit assumptions.

1. On periodic isotropic Wilson cubes of physical side $P=aL$ tending to infinity, normalize the one-step transfer $R$ to have top eigenvalue one. For fixed $r<\infty,\gamma>0$ assume the tail of (431), i.e. the eigenvalues $\mu_i$ in decreasing order satisfy $\mu_{r+1}\le e^{-a\gamma}$ and $\sum_{i>r}\mu_i^L\to0$. These are available conditionally via Theorem 142 on the refinements used in Theorem 144. Use a sequence of periods and meshes realizing the ordered matching limits on the fixed data used below.
2. For each fixed separated word of local tokens, single and multiple insertions return their periodic moments when all positions approach the specified fixed physical configurations. Require the same for reflected conjugate words in either of two coordinate directions and their separated products, including equal times at distinct points. Use the actual Wilson kernels with half weights, translation of a whole mark by conjugation, finite stencils and adjoints realized by the reflected tokens. The use of transverse reflection follows the setup around [Lemma 158, (466)](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/db64d2c37fa8eccea74689296f248f39bc76d985/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-fresh-attack-astra63/build.md#L7645). Require this for all words used, beyond the one stress component of that argument.
3. Require the [train law and separation of signatures](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Phases.lean#L10-L48) and continuity on the compact full-support phase space, as in the notebook at Lemma 256. For fixed separated words $W_l$, possibly empty or reflected adjoints, the periodic reading with cluster centers $lD$ along time tends as integer $D\to\infty$ to the phase integral of the product of the signatures $f_{W_l}$, conjugating for an adjoint. Take the mesh and volume limits first. We use finite collections and countably many fixed separations, obtainable by diagonalization under common ordered matching. No uniform convergence for growing physical separations is assumed.

Pass to limits $\alpha_i=\lim(-L\log\mu_i)\in[0,\infty]$ for $i\le r$. Write $I=\{i:\alpha_i<\infty\}$, $h=|I|$ and $p_i=e^{-\alpha_i}/\sum_{j\in I}e^{-\alpha_j}$ on $I$. In particular $h\ge1$.

**Conditional conclusion.** There are at most $h$ phases distinguished by these signatures. Their masses are sums of the $p_i$ over a partition of $I$ into nonempty parts. Thus if only the Perron level has nonvanishing normalized thermal weight, phase uniqueness follows even when up to $r-1$ further levels have physical energies tending to zero. For example, under the assumptions, $P E_2\to\infty$ suffices with $E_i=-a^{-1}\log\mu_i$. There is no required uniform positive lower bound on $E_2$ in this example.

This says nothing about vacua invisible to all the signatures. In the setting where a single phase has a unique vacuum and the periodic reading is reconstructed from this phase law, the one-phase conclusion removes the mixture issue. We have not proved the matching, a nontrivial construction, the thermal hypotheses or $h=1$ for the physical trajectory.

## A two-direction estimate for arbitrary local marks

Fix a word in a slab of even lattice width $w$, centered on the origin with a fixed positive physical buffer and bounded physical width. Let $A$ be its normalized insertion kernel, as in [(107)](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/db64d2c37fa8eccea74689296f248f39bc76d985/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-fresh-attack-astra63/build.md#L1675). A second mark $B$ of the same width has center displaced by $(t,x)$ in lattice steps. In a joint eigenbasis of $R$ and the transverse shift the expectation is
$$
 \frac1M \sum_{i,k}\mu_i^{L-w-t}\mu_k^{t-w}
      A_{ik}B_{ki}\exp(i(\theta_k-\theta_i)x),\qquad M=\sum_i\mu_i^L.       \tag{V8.1}
$$
Here $w<t<L-w$. The identical expectation can be read with $x$ as transfer direction and $t$ as the tangential shift, using slabs of another common finite physical width if necessary. This uses only a relabeling of isotropic Wilson integration variables. The second mark need not be the transverse adjoint.

Whenever $at\to\infty$ and $t\le L/2$, one can keep just $i\in I,k\le r$ with error $o(1)$ uniform in $x$ in (V8.1). To see this, put $y=t-w$ and fix $b$ steps tending to a fixed strictly positive physical gap in physical units. The positive sums
$$
 S_A(y)=\sum_{i,k}\mu_i^{L-2w-y}\mu_k^{y}|A_{ik}|^2
$$
are bounded at $b,L-2w-b$ by reflected returns and bounded $M$. At $b$ the sum restricted to $i\notin I$ tends to zero. Indeed apply Hilbert–Schmidt Cauchy–Schwarz as in (107) to $Q R^{L/2}$ for that projection $Q$, and the slab $A R^b A^*$ with the remaining exterior power split to leave one fixed positive reflection gap. This costs $(\sum_{i\notin I}\mu_i^L)^{1/2}$ times the square root of a bounded separated four-block trace. Log convexity between the two endpoints now kills that restricted sum throughout $b\le y\le(L-2w)/2$. Use the same argument for $B^*$ and Cauchy–Schwarz. For $i\in I$ the exterior factor at $b$ stays bounded below. Hence $\sum_k\mu_k^b|A_{ik}|^2$ is bounded. Dropping $k>r$ in (V8.1) costs $O(e^{-a\gamma(y-b)})$ by the same estimate for $B^*$. These estimates apply also in the transverse channel. No cutoff-uniform operator bound on a local field is used.

Take $B=A^*$ in the original direction. We claim for $i\in I,k\le r$ with $E_k\to0$,
$$
               \alpha_k\ne\alpha_i\quad\Longrightarrow\quad
                       A_{ik}, A_{ki}\longrightarrow0.             \tag{V8.2}
$$
Extract physical energy limits first, allowing infinity. Choose $N=2r^2+1$, integer stride $d$ with $Nd\le L/2$ and $ad\to\infty$. Evaluate (V8.1) on $t=sd, x=md$, $1\le s,m\le N$. Terms with strictly positive limiting inner energy vanish by the preceding $b$ bound. For the rest, $A_{ik}$ is bounded and $\mu_k^{-w}\to1$. Extract limits of coefficients, phases and bases. In the original direction this gives the array
$$
           \sum_{i,k} c_{ik}\lambda_{ik}^s z_{ik}^m,
\qquad c_{ik}=p_i\lim|A_{ik}|^2\ge0,
\quad \lambda_{ik}=\lim(\mu_k/\mu_i)^d\ge0,\quad |z_{ik}|=1 .
$$
The bases are bounded since $i\in I$. For fixed $m$ the transverse expansion gives at most $r^2$ unit-modulus powers in $s$ with bounded coefficients, by the same truncation even though its marks need not be adjoints. Zero bases in the first expansion can be discarded. Distinct nonzero bases give independent columns on $s=1,\dots,N$ by Vandermonde. Thus at each real $\lambda>0$ different from one the total coefficient $\sum_{\lambda_{ik}=\lambda} c_{ik} z_{ik}^m$ vanishes for **each** $m$. Applying Vandermonde again in $m$ yields zero also at $m=0$. Nonnegativity kills every individual term. Coincident roots are grouped before either argument, so no lower bound on phase separation is needed.

Use $d=\lfloor L/(2N)\rfloor$ for $\alpha_k$ finite. Different scaled energies give positive bases different from one. For $\alpha_k=\infty$, $E_k\to0$, instead use $d=\lfloor1/(2N a E_k)\rfloor$, so $Nd\le L/2$ eventually and the selected base tends to $e^{-1/(2N)}$. Repeat for the adjoint. This proves (V8.2) by subsequences. Macroscopic samples alone would have missed precisely the latter case.

## From the estimate to the phase weights

For any finite list of words, include adjoints and use the same symmetric padding in time. Extract the limiting $I$-by-$I$ matrices $B_W=\lim A_W|_{I\times I}$, which exist subsequentially by the reflected bounds. They respect adjoints, send the empty word to identity, and commute with $\rho=\operatorname{diag}(p_i)$ by (V8.2). For any finite train from this list,
$$
          \int \prod_l f_{W_l}\,d\nu =
                       \operatorname{Tr}(\rho\prod_l B_{W_l}).       \tag{V8.3}
$$
Choose the product order of transfer multiplication. Here $\nu$ is the phase law. We give details because an interior factor can have divergent microscopic norm.

For fixed even integer $D$ larger than all widths and buffers, apply (107) to the full train, discarding exterior indices off $I$. All doubled products are at fixed physical positions at this step. The surviving exterior weights tend to $p_i$ after normalization. Between a first mark and the remaining subtrain write the free gap $g$ (physical length tending to $D-aw$ up to rounding) as $b+(g-2b)+b$, where $ab\to D/4$. In any entry with external indices in $I$, the discarded contribution at this cut is bounded by
$$
 \|e_i^* A_{W_1} R^b Q\|_2\,
                    \| R^b A_{\rm rest} e_j\|_2 .
$$
The second factor is bounded in the iterated limsup by reflection. Indeed its square times the remaining exterior eigenvalue power is a summand in the reflected subtrain trace with free gap $2b$. The two nearest centers then have separation tending to $D/2$ plus the fixed limiting slab width. Absorb that width into a fixed offset for one reflected half, and insert empty clusters at the unused multiples of $D/2$. The train law bounds this trace as $D\to\infty$, and the exterior factor tends first to $e^{-\alpha_j}>0$. For the first factor use the single-mark bound with a fixed small gap $b_0$ instead of $2b$. The part $k>r$ is exponentially suppressed in $D$ by (431), as are finitely many strictly positive limiting energies with their own rates. For $k\notin I$ with $E_k\to0$ use (V8.2). This proves vanishing in the iterated limit. Repeat from the left, now with indices in $I$ at every preceding cut. The finitely many retained entries are bounded and their gap powers tend to one for fixed $D$. This proves (V8.3), with all uses of the train law on fixed words after the two matching limits.

For a polynomial in the signature coordinates and conjugates, use the corresponding matrix polynomial with any fixed order. Equality (V8.3) includes its squared norm under $\operatorname{Tr}(\rho X^*X)$, which is faithful. In particular matrix commutators vanish, since the scalar commutators have zero squared norm. The matrices are commuting normal matrices preserving the weight spaces of $\rho$. Simultaneous diagonalization in each such space gives a joint law on at most $h$ tuples with individual weights $p_i$. Polynomial moments identify it with the signature law by compact support and approximation. If there were $h+1$ distinct phases, finitely many words would separate that list. Full support and continuity would give at least $h+1$ support points in the joint law, impossible. Use a final finite list separating all remaining phases to obtain the weight formula.

For a preliminary sequence with specified thermal weights, the fixed data in this argument can be drawn from countable separating words if available, or the cofinal refinements must simultaneously realize the same weights and required fixed data. A fixed collection may be used throughout to test any proposed $r+1$ phases. No choice of a different coupling for a rotated mark is allowed.

## Failure controls and next obligation

A periodic binary chain with symmetric Markov transfer having eigenvalues $1,e^{-1/\sqrt L}$ and diagonal spin mark has $h=1$, yet at fixed distances its limiting spins are constant with a fair two-phase mixture. With independent spatial translation acting trivially it violates two-direction crossing. Conversely the constant-label model with partition sum $1+e^{-\delta V}$ has all-axis crossing and two labels of positive limiting mass if $\delta L^4$ is bounded. This is the elementary control following (430) in the pinned notebook. It realizes the need to control the exceptional thermal multiplicities. Neither example is a Wilson counterexample.

The [finite checks](alternative8.py) test the two scales, cancellation of spatial characters, and the weight obstruction. Try to bound the number of **thermally** occupied levels in Wilson by excluding $P E_2=O(1)$, or to prove that the limiting block matrices agree on their diagonal characters across occupied levels. The first test permits a merely diverging $P E_2$ given the fixed tail. The theorem rules out a continuum of phases under its hypotheses but does not decide these remaining alternatives.
