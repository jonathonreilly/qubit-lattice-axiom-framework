# DS138. Exact separation by finite Wilson strips, including the rare patches

21 December 2026 UTC. Working proof on [CG137 §§4–5](period137.md), [AC116 §3](affine116.md), [FB137 §§1–4](band137.md) and [NP137](project137.md). Same family, separate context. For isotropic Wilson SU(2) in four dimensions use probability Haar, face cost $\beta |1-U_p|^2/2$, both spatial halves, integrated temporal links, gauge projection and division of the full transfer $R$ by its own Perron top. Write $P_0$ for the eight-sign spatial average, $\theta(n)=\operatorname{Tr}P_0 R^n-1$, $V=s^3$ at even spatial side. Neither the required small total nor a matched gap is proved.

## 1. A short strip with no residual error

Take CG137 (8), including its local tail inputs, at least three boxes per spatial axis and large $\beta$. Given any fixed $a>0$, choose its tail exponents sufficiently large. Use
$$
  w=\lceil K_a h^2\log(2\beta)\rceil,\quad d=w+1,\qquad
  2\le h\le c_a(\beta/\log(2\beta))^{1/8}.
$$
In a padded interval $[0,d]$ use **only** vertex layers $1,\ldots,w$, links internal to these layers and independent coins. Augment CG137's record there to a record $B$ satisfying
$$
  \text{left exterior}\ \perp\ \text{right exterior}\mid B,
  \qquad
  \#\text{coarse products}=O_a(V\log(2\beta)/h^2),\quad
  E\#\text{exceptional links}+\mathcal H(\text{flags})\le C_aV\beta^{-a}. \tag{1}
$$
Separation refers to an open cylinder with separate exterior factors. More precisely the integrated strip weight at each record factors into two one-ended weights. On a circle one must cut **both** routes. The size bounds are in the stationary cylinder or with the projected-circle placement of §3. The coarse count is in quaternions. All flags, positions and exact exceptional values remain in the record. At the largest allowed $h$, the coarse fraction is $O_a(\beta^{-1/4}\log^{5/4}(2\beta))$, tending to zero even at logarithmic running. Width has no $\log V$.

**Construction.** First record the four-dimensional rooted corner products, cap failures, incident pins, face coins and rejected-face pins exactly as in CG137 §5. In the tree frames integrate out the forest, acting also on the outgoing links. The gauge changes are internal to the padded interval. Given this first record, let $U,D$ denote the two end lists of still free spatial chart variables, ordered deterministically. Write $\Psi(U,D)$ for the log integral over all other free strip variables, including the internal temporal links. Keep all strip factors, placing exterior factors outside. Rejected faces have fixed arguments. For the remaining coordinates the domain is a product of balls with centers denoted by zero. All subsequent integrations keep the first flags and choices of charts fixed.

For any further fixed chart coordinates, the mixed derivative of the log integral in two fixed blocks $i,j$ a base-point distance $l$ apart has norm at most
$$
                  C\beta h^4 e^{-cl/h^2}.                            \tag{2}
$$
Use lattice distance with spatial torus convention. The derivative is the direct mixed action derivative with a minus sign plus the covariance of the action derivatives. The direct term is $O(\beta)$ only for neighbors. The two free gradients have norms $O(\beta)$ within bounded distance of the two sites. Apply AC116 §3 with CG137 (9)'s lower Hessian $c\beta h^{-4}I$, extending restricted variations by zero. Use weights $\exp(\gamma\,\mathrm{dist}(i,\cdot))$, $\gamma=c'/h^2$. The logarithmic weight differences on a common face are at most $2\gamma$, so the symmetrization error $O(\beta\gamma^2)$ is absorbed. This proves (2) also on irregular restrictions. Empty integrals use just the direct term.

For each near-end link $i$ and integer $r\ge0$ take the spatial ball of radius $r$ around its base through all strip times. In $\Psi$ freeze every free interior coordinate outside that cylinder at zero and set exterior-to-ball end coordinates to zero too. Write $\Psi_r$ for the resulting log integral, suppressing $i$. Define
$$
 A_{ir}=\Psi_r(U^{\le i},D)-\Psi_r(U^{<i},D)
       -\Psi_r(U^{\le i},0)+\Psi_r(U^{<i},0),
 \qquad F_{ir}=A_{ir}-A_{i,r-1},
$$
where an omitted coordinate is zero, $A_{i,-1}=0$ and $r$ stops at the spatial diameter. Summing the $F_{ir}$ gives exactly $\Psi(U,D)-\Psi(U,0)-\Psi(0,D)+\Psi(0,0)$.

Here is a local bound needed to price the expansion. First (2) and integration over the $D$ blocks give $|A_{ir}|\le C\beta h^4(1+r)^3 e^{-cw/h^2}$. Second, for $r\ge1$, differentiate each near-end difference along block $i$. The derivative for radius $r$ is a conditional average of derivatives with the added **interior** shell fixed, using its actual conditional measure at that point of the segment. Fixing all added blocks, including the two end shells, at zero gives the derivative for $r-1$. The fixed-shell derivatives differ by at most $C\beta h^4 w(1+r)^3 e^{-cr/h^2}$ by (2), varying one added block at a time. This does not differentiate the averaging measure or assume that it is unchanged. Integrate the derivative, repeat with the far end zero and take the geometric mean of the bounds. Including $r=0$ by the time bound,
$$
 |F_{ir}|\le a_r=C\beta h^4 w(1+r)^3 e^{-c'(w+r)/h^2}.             \tag{3}
$$
The increment uses only the end variables within the ball. Terms entirely outside cancel in each log difference. The first record and original field needed to compute the coin are confined to that cylinder with an $O(h)$ spatial collar for incident factors, frames and flags.

Given the strip, independently mark $(i,r)$ with probability $1-\exp(-a_r-F_{ir})$. Record the marks. For each mark pin the **far** end variables in that ball. These coins depend on the first record and the two ends, so the interior integration giving $\Psi$ is unchanged. In the expanded weight an unmarked term contributes $e^{-a_r}$ and a marked one contributes $e^{F_{ir}}-e^{-a_r}$. The latter depends on just the near end once the patch is given. All other factors are one-ended or known. This proves exact separation, also when a patch is pinned more than once. Recording the marks alone would leave two-ended terms.

The new expected pin count is at most $CV\sum_r(1+r)^3\min(1,2a_r)$. The additional discrete entropy is at most $CV\sum_r C\sqrt{2a_r}$ by subadditivity and the binary entropy bound, padding absent sites by zeros. Both are $O_a(V\beta^{-a})$ since the radial sums cost only fixed powers of $h$ and $K_a$ can be increased. CG137's original exceptional estimates absorb the factor $w$ by increasing their exponent first. These unconditional estimates do not permit dropping even a single unlikely record at an arbitrary pin.

## 2. All stationary singular values

Let $P$ be the Perron Markov conjugate of $R$ in the stationary row law. Place two records $B,C$ on padded intervals $[0,d]$ and $[d+p,2d+p]$, $p\ge1$. Use one independent uniform flat flip **in the gap**. This inserts $P_0$ once, leaving the two individual stationary strip marginals unchanged. Let $\sigma_j$ be the singular values on centered second-norm spaces of conditional expectation between these records. Let $\lambda_j$ be the positive centered eigenvalues of $P_0P$ counting multiplicity, padding zeros. Then
$$
 \boxed{\quad \lambda_j^{p+2d}\le\sigma_j\le\lambda_j^p,\qquad
 \theta(2p+4d)\le \chi^2(\mathcal L(B,C)\Vert\mathcal L(B)\otimes\mathcal L(C))
                     \le\theta(2p).\quad}                              \tag{4}
$$
Indeed the outer rows and records in order form a Markov chain by (1) applied at both strips, integrating the flip in the middle component. In the other direction the records are joined through the two inner cut rows by the ordinary Markov property. Thus $P_0P^{p+2d}$ factors through the record operator by two conditional contractions and the latter factors through $P_0P^p$ by two more. Restricting to centered spaces respects both factorizations. Compose any rank less than $j$ approximation with the contractions to prove the singular value bounds. The centered Hilbert–Schmidt norm squared is exactly the displayed divergence by subtracting the constant kernel. Summation uses the individual bounds, without summing a uniform additive operator error.

Equivalently use the unflipped stationary pair and restrict both record spaces to invariant neutral functions as in FB137 §4. The rooted gauge and flat-sign action there preserves all chart origins and orthogonally transforms each ball. Thus every restricted integral defining an increment is unchanged with its arguments transformed, and the marks are unchanged at fixed coins. Averaging independent root gauges and a flat sign on one slab projects onto its invariant neutral readings. Root gauges may already be integrated separately on either slab by gauge invariance. The relative sign average is precisely the inserted flip since the intervening transfer commutes with all flips and the joint law is invariant under a common flip. Consequently the nonzero singular values coincide.

At center separation $u=p+d$ this gives
$$
 (1-d/u)(1-\lambda_1^u)\le1-\sigma_1\le(1+d/u)(1-\lambda_1^u)
$$
by concavity in time. Also $\|E[f(X_0)\mid B]\|_2\ge\|P^d f\|_2$ in a single untwisted padded interval by its separated ends. Both statements cover arbitrary prior waits, replacing $f$ by $P^j f$ and using its own norm. This shortens FB137's volume-dependent window by changing the record. It does not imply its sharper $O(h^2)$ representative estimate for the unaugmented observation. At $p=M/2-2d\ge1$, a squared Hilbert–Schmidt bound $1/4$ already supplies [CR137 (1)](critic137.md). A norm bound alone does not count levels.

## 3. The actual projected suffix

Use the projected circle of [NP137 §1](project137.md), $8\mid M$, $M>4d$. Put two padded strips immediately on the two sides of each antipode with the antipode as a padding row. Denote the resulting pairs of records by $B_X,B_Y$. Place one projection seam in each gap of length $p=M/2-2d$ between their hulls. This preserves the antipodal law, with one independent average on each arc **before taking the square**. To price the first flags around either antipode use its own seam-free central half in NP137 (3), choosing the seams at the arc midpoints. The second moment is at most eight, so doubling the input tail exponents with slack suffices. By (1) the exact law factors as
$$
              P_{B_X,B_Y}\,P_{X\mid B_X}\,P_{Y\mid B_Y}.             \tag{5}
$$
Both seams are in intervening components. The conditional factorization is obtained before normalizing, then summing the two labels there. In particular CG137 (11) is now exact with zero error using $B_Y$ and its two respective posterior measures, including at every earlier pin in [SH137](shell137.md).

Let $C_B$ denote NP137's clipped mean revealing $B_X$, then $B_Y$ in any fixed measurable finite list that recovers it. Use its **own** marginal product. For instance read the coarse links, a discrete flag string, then the patches and exceptional links with null padding. Let $C_{XY}$ be the original all-link clipped cost. Then
$$
 \begin{split}
  C_B\le1/45 &\ \Longrightarrow\ \theta(M)<1/4,\\
  C_{XY}&\le 6 L_1 C_B,\qquad L_1=4/(1-e^{-2}),\\
  C_B&\le72\theta(M-4d).                                             \tag{6}
 \end{split}
$$
Thus $C_B\le1/1400$ suffices even for the original $1/48$ projected remaining bound with a strict margin for [LC135](local135.md)'s $o(1)$ errors. A direct $I(B_X;B_Y)\le1/49$ suffices by the information chain rule and (5). The less restrictive first test in (6) goes straight to the seed. It does not assert that every original order has clipped mean $1/48$.

For the first implication the Hellinger affinity of the pair against its marginal product is at least that of the records by (5) and at most $(1+\theta(M))^{-1/2}$ by NP137. Apply NP137 (2) to the records. All the joint and product record laws are equivalent by positivity of the two connecting kernels and the disjoint coin laws. For the second implication write $D$ for NP137's triangular discrimination. For any such two laws and any order, the clipped mean $C$ obeys
$$
                       C\le 6D\le 6L_1 C .
$$
Indeed use $z=H_{<i}/F_{<i}$, $b(z)=(z-1)^2/[2(1+z)]$ and current clipped cost $c$. By [ST134 (2)](stopped134.md) the conditional expected increase of $b$ is at least $k(z)v_i$, $k(z)=4\min(z^2,z)/(1+z)^2$. Direct expansion gives $2k(z)+4b(z)\ge1$ for all $z\ge0$. Hence $(2+4c)b(z)-c$ is a submartingale since $c'-c\le v_i$ is predictable. It starts at zero and ends at most $6b(z_{\rm end})-c_{\rm end}$. The other direction is NP137 (2). Apply data processing to $D$ under (5).

Finally freeze two independent stationary hulls of length $2d$ with their own coins. Write $\phi$ for the positive unit Perron vector. Relative to these independent slabs the projected law has density
$$
  ab/(1+\theta(M)),\qquad
  a=\frac{(P_0R^p)(X_+,Y_-)}{\phi(X_+)\phi(Y_-)},\qquad
  b=\frac{(P_0R^p)(Y_+,X_-)}{\phi(Y_+)\phi(X_-)}
$$
using the extreme rows of the two hulls. This follows by multiplying the four transfer kernels and canceling the Perron factors. Each of $a,b$ has mean one and centered second moment $\theta(2p)$ under the independent law. They need not be independent. Since $\sqrt{ab}$ lies between them, its squared distance from one integrates to at most $2\theta(2p)$. Normalizing this square root of norm at least one can only decrease that distance. Pass to records and use the triangle inequality for the distance between density roots. Replacing the independent reference by the product of the actual marginals costs a factor at most $1+\sqrt2$ in distance by marginal contraction and multiplication of affinities. Thus $D_B\le2(1+\sqrt2)^2\theta(2p)$, proving (6).

## 4. What can be paid now

For the full original link order, and hence every suffix retaining all earlier pins, the unconditional estimate is
$$
 \sum_i E v_i\le I(X;Y)\le I(B_X;B_Y)
      \le C_a V\log^2(2\beta)/h^2 .                                 \tag{7}
$$
The first step uses the conditional entropy chain rule, the second (5). For the last step, in the rooted frame let $Q$ be the $k$ coarse crossings of $B_X$, $S$ its full flag pattern and $L_S$ its exceptional link set. Before the flags at $X$, any fixed set of $l$ nontree links there has conditional density bounded by $D_*^l$ against product Haar, $D_*=C(1+\beta)^{3/2}$, including with $B_Y$ and other prescribed links. Indeed a single six-face conditional is proportional to $e^{A\cdot U}$ with $|A|\le6\beta$. A cap of radius $(1+6\beta)^{-1/2}$ about its maximizer gives this bound by integration. Mix and condition successively. The raw rooted change fixes the tree and turns each coarse product into one crossing. The two other strips and their coins are disjoint. Given $Q,B_Y$ and $S=\sigma$ the bound for the selected links gains at most $1/\Pr(S=\sigma\mid Q,B_Y)$. Comparing first the coarse values and then the selected values with product Haar and charging $S$ costs at most
$$
           (k+E|L_S|)\log D_*+2\mathcal H(S).
$$
This proves (7), including the price of selection. A binary prefix code for $S$ can use lengths $\lceil-\log_2 \Pr(S=\sigma)\rceil$ by the Kraft inequality. Thus binary flag gates and continuous gates together still have the order of the coarse count in expectation plus one. The length and the selected locations may themselves carry the signal. At the largest $h$ the upper per site in (7) is $O_a(\beta^{-1/4}\log^{9/4}(2\beta))$, inadequate for the total on the physical boxes.

**A projected terminal alternative.** CG137 (1) also holds in NP137's projected law at the same powers, on CG137's own order, with its own $R,h,\rho$. For that comparison write $k_a=R_{\rm tr}^{M/2}(Y,S_aX)$ and let $D_a$ be the ordinary conditional log gradient in the terminal chart plus the Gaussian comparison gradient $b+Bq$ there. It includes the common chart Jacobian. The projected discrepancy is $\sum_a k_aD_a/\sum_a k_a$, since the pinned normalizer is independent of the differentiated coordinates. Its integrated square is at most $Z/Z_0\le8$ times the ordinary one, by cancellation of the denominator against the projected pair density and Cauchy on eight terms. The Gaussian comparison is unchanged because it depends only on the complementary links. Apply CG137's log-Sobolev step and subtract the divergence of the mixture as there. This preserves $C|J|h^8\rho^2$ without a fourth-moment hypothesis on the ordinary error. The alternative requires its own known skeleton. The argument does not justify attaching it to an arbitrary SH137 prefix.

## 5. Prices and limits

One record realization uses $O(Vw)$ initial tests and at most $O(Vs)$ extra coins, with first-record data and local **integrals** for (3). Each increment uses at most eight partition integrals on $O(w(1+r)^3)$ variable blocks after constants cancel. There is no unit-cost oracle for these numbers assumed in (1). Given an integral oracle one can draw the coins by independent uniforms. One can instead take increasingly accurate enclosures on finite products of compact balls for smooth positive accepted weights with computable data and cutoffs, stopping a comparison when it is decided, almost surely for a continuous uniform. This gives no uniform time bound. Exact stationary sampling also requires the Perron law.

On the finite projected circle a brute Haar proposal for the remaining rooted links and the two seam labels costs at most $e^{12\beta MV}$ trials in mean before flag selection by the face range. At specified continuous rooted pins add the reciprocal conditional probability of any required pattern of flags, testing the same coins after drawing the pinned field. This probability can be very small. A signed posterior square in (5) requires two independent copies of the contrast. At each pinned history use independent draws of $B_Y$ given $(x,z)$ and given $z$, then independent completions given $(B_Y,z)$ in each term. Refresh all latent labels from their relevant conditionals. Reusing one record for both factors adds a conditional variance. In (4), for any finite orthonormal list $g_j$ of centered functions of $C$, the sum of $\|E[g_j(C)\mid B]\|^2$ uses two independent completions at the **same** $B$. Its supremum is the squared Hilbert–Schmidt norm. Finite lists alone give lower bounds. Independent replication of a normalized pair likelihood with squared norm $1+t$ gives $(1+t)^k$ on $k$ independent pairs, without a gain from sharing a sign.

At $M/m\to A>0$, $s/m\to D<\infty$, $M\le 2^{-30}s$, use $h$ of the order of $\min((\beta/\log(2\beta))^{1/8},m^{1/5})$ with a small constant for polynomially bounded $\beta\to\infty$. Then $d=o(m)$. A seed from (4) or (6) at each large cutoff gives the [CR137](critic137.md) conclusions on its inputs, including the rate $1/(2^{19}A)$ on [DB130 (3)](doubling130.md)'s phase hypotheses. Take space first at each cutoff and period, then the late periods at fixed pitch before increasing pitch, then the common fixed-time Gram refinement. In the separate stationary norm test, a bound $\sigma_1\le q<1$ at $u/m\to A'>0$ uniform on growing physical sides gives rate $-\log(q)/A'$ for $0<q<1$ on the corresponding neutral limits. Neither assertion identifies the interacting theory, its total space or all vacua.

A neutral level of energy $o(1/m)$ forces the first singular value to one and contributes $1-o(1)$ to the lower trace, even with arbitrarily rare overlap. Omitting such an independent bit from the record would violate (1). At the stated aspect the zero-mode-deleted scalar's parity-even second excitation alone has limiting weight $e^{-4\pi A/D}>1/4$. A massive free gas with the two lengths increased at fixed aspect has $\theta(M-4d)\to0$ in the iterated refinement and large-length limit by exponential momentum-shell summation as in ST134 §2. These are spectral tests. No Wilson strip hypotheses are assigned to the gases.

**Decision.** Seek a bound on the joint coarse products and selected patches by the first line of (6), retaining the actual conditional law of the flags. The stationary alternative (4) has a simpler geometry and a stronger tail price. The count and cap argument (7) misses a single persistent bit and does not decide either test. Reverse preference if a bound on the full stationary singular-value sum or a uniform growing-side norm becomes available.

**Sources and checks.** [Finite diagnostic](dense138.py) uses rational strip kernels and planted failures. No lattice measurement or independent check. Main code search for Wilson posterior mutual information and an open PR search for Wilson projected gave no direct input. Compare A. Galves, N. L. Garcia, E. Löcherbach and E. Orlandi, [Theorem 1 and §3](https://arxiv.org/pdf/1008.2740#page=7), decomposing continuous rates by finite-range lower envelopes. The split here acts on a positive **integrated weight** and retains any activated patch. No high-noise simulation conclusion is used. In OpenAI's [Arithmetic tensor geometry, lines 432–514](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L432-L514) a surviving identity block and a divisible minor protect rank. Here an exact conditional factorization protects each singular value across a cut in (4). There is no integral coefficient lattice, divisibility estimate or finite rank bound for exact continuous pins. The December Alpöge–Anonymous–Claude [M62381, lines 21–67](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62381.lean#L21-L67) in the unofficial mirror takes a ceiling of a square root after using a strict exponent margin for logarithmic losses. Here that margin is present for the radial sums in (3), absent for the remaining $V$ in (7). No arithmetic theorem or Lean replay enters.
