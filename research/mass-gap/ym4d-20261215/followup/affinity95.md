# GA95. Lower bound for the cost of the two wirings after noise

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof, independent verification open.

Use the hypotheses and window of [CP95](profile95.md) and the **different** experiment of [FR62 §1](force62.md). On period $2d$ let $p$ be the actual law of two opposite rows, one clean, one displayed by independent round heat at time $\tau=td/\beta$. Number the four records in order $x,z,x',z'$ where $x,x'$ are clean and $z,z'$ are displays. Let $P_+$ use two independent pairs 01,23 from $p$ and $P_-$ use 03,21. Define
$$
  P_F(\tau)=-\log\int\sqrt{P_+P_-},\qquad
  J(t)=\frac{3}{2\pi^2}\int_0^\infty u^2
                 \log\frac{\coth u+4tu}{\tanh u+4tu}\,du .
$$
Then for each $t>0$
$$
                        \liminf P_F(td/\beta)/S\ \ge J(t).         \tag{1}
$$
This uses the true geometric tilt after the noisy observations. [CT95](contrast95.md) supplies a matching upper.

## 1. Spatial tests under the actual tilt

Put $\mathcal W=e^{P_F}\sqrt{P_+P_-}$. For any common law $Q$ on the four records,
$$
    \tfrac12\sum_{\sigma=\pm}D(Q\Vert P_\sigma)
                    =P_F+D(Q\Vert\mathcal W).                      \tag{2}
$$
Thus both costs for $\mathcal W$ are $O(S)$ since $P_F(\tau)\le P_F(0)$ by the common observation channel, and $P_F(0)/S\to p_*=\pi^2/64$ by CB66. For each sign extend $\mathcal W$ by the corresponding short-circle posterior and impose coarse agreement of the two root transports on each short pair at cost $o(S)$ as in [CP95 §1](profile95.md). Use the same independent uniform small roots in the two extensions. One may couple them conditionally independently given the common records and roots.

Apply the display comparison of [FT95](fiber95.md) with heat **only** on the odd rows, using $E$ of AM95. In the measured vector $y$ now use the clean coordinate itself on rows 0,2. Replace $S_P$ by
$$
                   S_\sigma=B_\sigma+2t\,\mathrm{diag}(0,1,0,1),
$$
where $B_\sigma$ is the paired clean covariance of [AM95 (1)](modes95.md) in the indicated wiring. The lift still moves clean and measured rows by $B_\sigma v,S_\sigma v$ respectively, with movements identical on clean rows. The first variation from clean pins is $\langle v,q\rangle$ and heat adds $\sum_{\rm odd}\langle v_j,y_j-q_j\rangle$. The restrictions, chart and likelihood estimates of FT95 therefore give the same uniform density-change estimate with $w_\sigma=E^* y$ in the corresponding frozen and aligned frames and $\varphi_\sigma=\mathcal N(0,E^*S_\sigma E)$. Here and below the error statements refer to a uniformly chosen cube.

**Tightness without a prior law for the data.** In either extension $\|w_\sigma\|/\sqrt m$ is tight. Indeed the uniform log density change of FT95 §4 for shifts of length at most $2\sqrt m$ used no bound on $w$. Let $p_i$ be the exact conditional reference density. On $\|w\|\ge R\sqrt m$ use the ball of increments of radius $\tfrac14\sqrt m$ about $-\sqrt m\,\nabla V(w)/\|\nabla V(w)\|$, with $V=-\log\varphi_\sigma$. For $R$ large every such increment gains at least $(cR-C)m$ in Gaussian log density by the two covariance bounds. Up to an event of vanishing probability in the extension, the entire ball is in the chart and the gain in log density is at least $(cR-C-1)m$. The fraction of the centered ball of radius $2\sqrt m$ so obtained is at least $e^{-C'm}$. Consequently
$$
        p_i(w)\le e^{-(cR-C'')m}
                  \fint_{\|\xi\|\le2\sqrt m} p_i(w+\xi)\,d\xi
$$
there, extending the density by zero. The event defined by this inequality alone has conditional reference probability at most $e^{-(cR-C'')m}$ by integration. The conditional product and entropy argument of FT95 §5, with budget $O(S)$, gives an upper limit $O(1/R)$ on the random-cube tail. This proves tightness.

Write $z_*$ for the $E$-coordinates of the four records measured with their **own** trees, before root alignments. By FT95 §3 each $w_\sigma$ is obtained by four rotations of the same $z_*$ up to $o_{\mathbb P}(\sqrt m)$ in this coupling. In particular the normalized quadratic log densities transfer with $o_{\mathbb P}(1)$ error. There is no appeal to long-circle typicality for $\mathcal W$.

## 2. Gaussian affinity allowing for hidden rotations

On one pair, before colour, let $A,B,C$ be the first variance block, second variance block and cross block in the compression $E^*S_+ E$. The other pair has the same blocks. Whiten the two measured spaces separately and diagonalize $A^{-1/2}CB^{-1/2}$ by a singular value decomposition. These common changes on the two copies commute with colour rotations. For a singular value $r$ the two correlation blocks between the even and odd lists are $r$ times orthogonal matrices $O_+,O_-$, block diagonal and block antidiagonal respectively in the two pair indices, with three-dimensional rotation entries. The two covariances have determinant $(1-r^2)^6$ and their precisions have diagonal blocks $I/(1-r^2)$ and cross blocks $-rO_\sigma/(1-r^2)$.

Put $L=(O_++O_-)/2$. The affinity of the normalized Gaussians on this component is
$$
              (1-r^2)^3/\sqrt{\det(I-r^2 L^*L)} .
$$
The eigenvalues of $O_+^*O_-$ come in opposite pairs since conjugation by $\mathrm{diag}(I,-I)$ changes its sign. The corresponding eigenvalues of $L^*L$ are $u,1-u$ with $0\le u\le1$. Each pair of determinant factors has product at least $1-r^2$, attained for the aligned wirings. Thus the maximum affinity, taking all $r$, has negative log
$$
                 J_E=-\tfrac32\sum_r\log(1-r^2),
$$
the mutual information of **one** compressed Gaussian pair including colour. Compression need not respect any spatial eigenbasis.

For the conditional entropy tests choose the same numerator $n$ in the two aligned coordinate lists. Take the uniform mixture of normalized geometric means of the two Gaussian densities after all independent row rotations in both laws on nets of mesh $1/d$. This is a density in the argument of each local conditional test, with $O(\log d)$ log cardinality. For either sign, choose components that return its argument to the common intrinsic frames and then use the rotations of both actual extensions. These choices are for bounding the mixture from below only. Denote by $\ell_\sigma$ the log Gaussian density at $w_\sigma$. The preceding calculation and tightness give simultaneously
$$
          \log n(w_\sigma)-\ell_\sigma
                 \ge J_E+\tfrac12(\ell_{-\sigma}-\ell_\sigma)
                                          -o_{\mathbb P}(m).       \tag{3}
$$
All components have the same dimension and are densities relative to the same Lebesgue measure. The mesh errors divided by $m$ vanish by the uniform precision bound.

Although a single right side can be negative, their sum pays the full price. For detail choose $D$ fixed larger than $2\sup J_E/m$. Clip each **achieved** log ratio divided by $m$ to $[0,D]$. Their sum is at least $2J_E/m-o_{\mathbb P}(1)$ by (3), since the positive parts suffice and if either exceeds $D$ it suffices alone. For each extension apply FT95 §5 with finitely many bins of this clipped quantity and the corresponding lower thresholds on positive bins. Intersect with the density comparison event there. Only the achieved ratio and the reference density inequality enter the event on that sign, so it is measurable in that cube coordinate and the fixed data. The zero bin gets the trivial probability bound. The cost of bin entropy is $O(1)$ per cube, and boundedness permits dropping arbitrarily small exceptional probabilities using tightness. Let the bin width and comparison slack decrease last. Averaging the entropy inequalities, using (2) at $\mathcal W$ and the $o(S)$ extension costs, yields
$$
                          P_F(\tau)/S\ge J_E/m-o(1).
$$

## 3. Limit

Replacing $E$ by the whole annulus changes the mutual information by at most $C_{a,A,t}m/K$ by the bounded covariance and precision norms, the chain rule and AM95 (3), as in CP95 §4. In the limit the two variances of one clean pair before heat are $\coth u/(2u)$, and the cross covariance is $1/(2u\sinh u)$. Heating one adds $2t$ to its variance. The information per mode and colour is thus $\tfrac12\log[(\coth u+4tu)/(\tanh u+4tu)]$. Apply the Riemann sum of CP95 §4, let $K\to\infty$ and exhaust the annulus. This gives (1).
