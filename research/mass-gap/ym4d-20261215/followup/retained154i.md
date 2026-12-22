# RI154i. Extensive information inside the relative links alone

22 December 2026 UTC. OpenAI Codex. Working proof using [FG78 §§1–2](fixed78.md), the growing-torus argument of [ST154i §3](stiffness154i.md) and the prediction idea of [PI147i §2](pin147i.md). No blocking or chosen trajectory enters. The period order here is unrestricted.

## 1. Result

Use the isotropic Wilson law on the four-torus, or its infinite-time stationary cylinder at fixed spatial side. Denote the time period by $n$ and full spatial rows by $X_t$. Take $N\ge1$ disjoint boxes of [TP153i (2)](tube153i.md) with the dyadic paths, lengths $J$, widths $w\ge2$ and $K=w^2$. At row $t$ retain **only** the internal relative configurations in [TR153i](relative153i.md), denoted by $S_t$. Either handedness may be chosen separately for each section, identically over time. Time rails, transverse links and products $W$ are unnecessary in this record.

For every fixed $\delta>0$ there are $c_\delta>0$ and finite thresholds on $\beta$, spatial side and time period such that, simultaneously for every allowed packing and every integer $1\le q<n$ (all $q\ge1$ on the cylinder),
$$
             I(S_0;S_q)\ \ge\
                c_\delta N J K\, e^{-\delta\min(q,n-q)} .           \tag{1}
$$
Read the minimum as $q$ on the cylinder. In fact a fixed bounded real statistic of each of a positive fraction of the section links, followed by one independent coin per retained statistic, suffices. The constants can deteriorate with $\delta$. This precludes an exponential information upper per link with a coupling-independent positive rate on this record as $\beta\to\infty$. A rate of order inverse physical mesh count is still possible.

## 2. Read the plaquettes and order their innovations

Write $X_z^{\rm link}=V_{i,z} U_{i,z}\overline V_{i+1,z}$ as in TP. For $z=(u,v)$ with $v$ even, $z'=(u,v+1)$, the paths agree through the penultimate dyadic point and the first run of the last stage. The second path appends just the last edge in the $v$ direction. Hence
$$
             \mathrm{Re}\big((X_z^{\rm link})^{-1}X_{z'}^{\rm link}\big)
                         =\mathrm{Re}\,U_{p(z)}
$$
for the unit longitudinal–$v$ face between these links. Both choices of common multiplication leave this scalar unchanged, by cyclicity. There are $NJ K$ such distinct faces counting the two tubes. Select a sublist at pairwise spatial distance greater than $4R+10$ by greedy packing, for a fixed integer $R$ chosen below. Its length $m$ is at least $c_R NJ K$ since a fixed spatial ball contains boundedly many candidate faces, including across the spatial seam.

At each selected face use
$$
 f_i=\exp(-\beta|\operatorname{Im} U_{p_i}|^2/2)-\mu_* ,
$$
where $\mu_*$ is the mean of the exponential on the limiting Gaussian face in FG78. This needs only the scalar since $|\operatorname{Im}U|^2=1-(\mathrm{Re}\,U)^2$. Draw independent signs $\xi_i$ conditional on a row with means $f_i$, using fresh coins also between rows. On the **given circle** set
$$
 b_i= \mathbb E(\xi_i\mid\xi_1,\ldots,\xi_{i-1}),\qquad
 U_i=\xi_i-b_i,\qquad g_i(X)=\mathbb E[U_i\mid X].
$$
Translate the identical predictors to any row. The prediction contains no future pin or link beyond this row.

For every $\eta>0$, taking $R$ large enough and then all sizes and $\beta$ sufficiently large gives $\mathbb E b_i^2\le\eta$ uniformly in $i$ and the number of signs. Indeed condition on the entire exterior of a fixed four-box about the current face and the earlier coins. All earlier signs are measurable there. By Jensen the cost is at most the second moment of the exterior prediction of $f_i$. In FG78 (2) take $q$ there to be a single face, and approximate its infinite curl projection by a compact curl to make the variance remainder arbitrarily small. Specifically rescale the approximating curl $u$ by $1/\langle q,u\rangle$ so its pairing is one and its squared inverse norm tends to $\|Pq\|^2>0$. Take the box to contain its support with a margin. The proof conditions on all exterior and tree data and integrates one real coefficient in each color on the interior fiber. Its compact density comparison and tail truncations apply to the finite tori by the fixed-window convergence of ST §3. For the imaginary part in place of the principal logarithm the difference of the two bounded tests tends to zero in second norm by tightness. The mean tends to zero. This proves the claim along every jointly diverging sequence, hence with thresholds. On a cylinder take the time limit at each fixed spatial cutoff using the resulting bound on the finite sign probabilities, or repeat the finite-box comparison. In particular $\|g_i-f_i\|_2\le\sqrt\eta$.

## 3. A fixed signal and every wait

In the infinite Gaussian curl, one color of the face at distance $k$ in time has covariance with its starting value
$$
 b(k)=\int_{[-\pi,\pi]^3}
      \frac{(|D_1|^2+|D_3|^2)e^{-k a}}{2\sinh a}
                       \frac{d^3p}{(2\pi)^3},
 \quad D_j=e^{ip_j}-1,\qquad
   2\cosh a=2+\sum_{j=1}^3 |D_j|^2 .
$$
Here choose axis 3 along the last run. Integrate the scalar Fourier resolvent in the time coordinate using the geometric series at $e^{-a}$. The possible singular point has measure zero. Restrict to momenta of size between $1/k$ and $2/k$ with $|p_1|\ge 1/(2k)$. There $a\asymp1/k$, so $b(k)\ge c k^{-4}$ for $k\ge2$. With $\sigma^2=b(0)$ the centered exponential pair has expectation
$$
        ((1+\sigma^2)^2-b(k)^2)^{-3/2}-(1+\sigma^2)^{-3}
                          \ge c\,k^{-8}.
$$
This is the product of the three two-variable Gaussian integrals. At every fixed such $k$ it is the limit of the Wilson pair by ST §3. First choose $k$ large, then $\eta$ sufficiently small compared to $k^{-16}$, then the box and thresholds including $n>2k$. Cauchy at the two ends now gives
$$
 C_i(k):=\mathbb E[g_i(X_0)g_i(X_k)]\ge c_0 k^{-8}
$$
with absolute $0<c_0<1$. No asymptotic Gaussian approximation has to hold at the subsequent growing waits.

For $0\le u\le n$ the pair $C_i(u)$ is symmetric about $n/2$ and log convex. Indeed $g_i$ is a bounded gauge invariant row function and the trace expansion on the positive transfer uses the nonnegative weights $|(g_i)_{ab}|^2$ times $r_a^{n-u} r_b^u/Z_n$ in the normalized transfer basis. Use the identity at the endpoints. On the cylinder use the vacuum column. Thus $C_i(u)\ge c_0 k^{-8}$ for $u\le k$ in the first half. For $k\le u\le n/2$, use $C_i(0)\le4$ to get
$$
                   C_i(u)\ge 4 (c_0 k^{-8}/4)^{u/k}.
$$
Choose the original $k$ so that $2\log(4k^8/c_0)/k\le\delta$.

Finally let $\xi'$ be the sign list at $q$. Data processing, the information chain rule and binary Pinsker in nats give
$$
 I(S_0;S_q)\ge I(\xi;\xi')\ge
     \tfrac12\sum_i\mathbb E\left|\mathbb E[U_i\mid \xi_{<i},\xi']\right|^2
                 \ge\tfrac18\sum_i C_i(q)^2 .
$$
Pair each residual with $U_i'$ of modulus at most two and integrate the two sets of coins to see the last step. This proves (1). A sum of unconditioned one-plaquette informations would not justify this inequality.

## 4. A comparison at logarithmic coupling

For the separated geometry of TR take $\beta\asymp\log J$, $w$ the dyadic floor of $\beta^{1/5}$ and permit arbitrarily many boxes. At fixed integer $q\ge1$, the uniform conditional density estimate at a **single** row in [PF106 (1)–(3)](period106.md) gives
$$
 I(\mathbf W_0;X_q\mid S_0)\le C N e^{-c r},
                          \qquad r=J/(\beta w^2).
$$
Indeed retain the exterior of the section links on that row and the relative configurations. One common rotation per section remains, and the score cost is at most $24\beta K$ even without a forest. The disjoint products are conditionally independent. Each density is within $Ce^{-c r}$ of Haar uniformly. Integrate its squared deviation to bound the divergence, add over boxes and condition down, subtracting the nonnegative divergence given $S_0$ alone. This also works at every nonzero time on the circle or cylinder.

By (1) even the compressed sign list gives information of order the number of tube sites at fixed wait. The added polar products give a vanishing fraction in this example. Neither argument controls the surviving information on a logarithmic *physical* interval. The dependence of the thresholds on $\delta$ is essential in interpreting (1).
