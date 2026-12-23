# AR186i. Recovering the rotation of a time path from its two rows

23 December 2026 UTC. OpenAI Codex. Working proof on [BF186i §§1–2](boundary186i.md). Use its ordinary Wilson law and coordinate paths. Take $n=4R$, $R\to\infty$ integral, $s/R\to\infty$, $R^7/\beta\to0$. Use time first on the **cover** with repeated links. Let $P$ transport the colour of the spatial origin at row $2R$ back to zero along the forward temporal line, $Q$ along the backward one, both in the adjoint representation. Set $O=PQ^t$. Thus a face transported from one full turn later equals $O$ times the original transported face.

We prove
$$
 \boxed{\qquad E\|O-I\|^2\longrightarrow0 .\qquad}                     \tag{1}
$$
In particular the absolute half trace of the temporal winding at a site tends to one in first mean, by the quaternion rotation formula. Neither central sign is selected. For each fixed $0<a<4$ with $aR$ integral, the adjoint transport from $aR$ to zero along the positive arc can be estimated from the **two raw spatial rows alone**, to vanishing mean squared error. The theory at this scaling of the time circle need not be the desired continuum theory.

The point is to allow the full random twist in the local limit. Estimate a cross covariance on opposite rows that depends on both transports. Independence given those rows then rules out a nontrivial relative rotation without first separating the two contributions.

## 1. Tests on the cover

For smooth compactly supported real two-forms $f$ on $\mathbb R^4$ with three colour components set
$$
              W_R(f)= R^{-2}\sum_{x,p} f_p(x/R)\cdot F_p(x),
$$
where $p$ runs over positive coordinate planes at base $x$ and $F$ uses BF's scaled imaginary part and frame. Time is lifted, so all visits to the same physical cell count. Write $d$ and $d^*$ for continuum exterior derivative and its Euclidean adjoint except on lattice arrays, where we specify differences. For $D\in SO(3)$ define
$$
      f_D(t,y)=\sum_{k\in\mathbb Z} D^{-k}f(t+4k,y),\qquad 0<t<4.
$$
Extend it with twist $D$. Let $\mathcal P_D$ be the orthogonal projection on exact two-forms (closed range understood as closure) in this twisted $L^2$ space. Equivalently diagonalize $D$, use temporal frequencies $(2\pi j+\theta)/4$ in the $e^{i\theta}$ eigenspace, and use the multiplier $dd^*/|\xi|^2$ at nonzero four-frequency $\xi$. Spatial zero has Lebesgue measure zero.

Along any subsequence on which $O$ tends in law to a random $D$, the finite lists $(O,W_R(f))$ converge to $(D,W(f))$ where, conditionally on $D$, the fields are centered Gaussian with covariance
$$
          \mathcal C_D(f,g)=\langle \mathcal P_D f_D,g_D\rangle.       \tag{2}
$$
Their second moments converge too, including products weighted by continuous functions of $O$.

**Norm bounds.** For tests in one time period,
$\limsup\|W_R(f)\|_2\le C\|f\|_{L^2}$. For several periods use the sum of the corresponding norms. Here and below one can include tests smooth up to the boundary on each slab for this bound, by the same estimates. Indeed use the uncentered version of BF (4), splitting each plane's measurement into pieces of length at most one quarter of the relevant period in one of its axes. Use that axis first and temporal gauge on the piece. The spatial profile may extend any fixed multiple of $R$ along the other directions, with the old time direction restricted to a single turn. The proof of BF (4) only needs the quarter-period bound for the variance sum on the crossing axis. Paths on the other axes are simple and of length $O_f(R)$. If needed split old time at the seam first. A common initial transport is an isometry on a sum with one scalar profile in three colours. Reordering coordinate runs costs $O_4(\epsilon R^{3/2})$ per path by at most $C R$ unit-width rectangles with long side $O(R)$ in BF §2. Cutting a run into pieces if necessary gives the same bound. Multiplied by faces in fourth norm and the total absolute weight $O_f(R^2)$ this tends to zero. This also handles a bounded change of starting corner with one common connecting path for the piece, by commuting coordinate runs. Collect profiles one colour and plane at a time. Only boundedly many pieces per period are needed, independently of the spatial support size once $s/R$ is large enough. On adjacent bases the BF (3) errors remain $O_2(\epsilon\sqrt R)$ on each fixed lifted box. A time step past the seam commutes only through the later spatial runs.

**Identities.** For smooth compactly supported one-forms $h$ and three-forms $b$,
$$
 \begin{aligned}
      W_R(d^* b)&\longrightarrow0\quad\text{in second norm},\\
 E[W_R(d h)\psi(O) L(W_R(g))]
     &= E[\psi(O)L'(W_R(g))\,\langle(dh)_O,g_O\rangle]+o(1),           \tag{3}
 \end{aligned}
$$
where $\psi$ is smooth, $L(x)=x$ or $e^{ix}$. In these pairings using the exact sampled first differences times $R$ in place of continuum derivatives costs $o(1)$ by the norm proof for smooth sampling errors. The first identity now follows by summation by parts using BF (3), with error $O(\epsilon R^{7/2})$.

For the second, after the same summation replace each summand by the corresponding transported action derivative with coefficient $R^{-1}h_e$. Integrate by parts on its physical link, **once for each lifted occurrence**. The derivative of the coefficient's transport costs $O_h(\epsilon/R)$ per occurrence since any link occurs boundedly often on each path. This also bounds the cost for derivatives on $\psi$ and gives total $O(\epsilon R^3)$ using the second norm of $L$. For the measurement paths of $W_R(g)$, each uses $O_g(R)$ links counting multiplicity. At speed $\epsilon/R$ and total absolute test weight $O_g(R^2)$ the total cost in first norm is $O(\epsilon R^2)$. On differentiating the measured faces directly, at each incidence the scaled derivative is the oriented identity in colour up to $O_2(\epsilon\sqrt R)$ after transport, by the neighbouring path estimate and the face chord. If the measured face and varying edge are on different turns, express the edge direction first in the measured turn by the exact power of $O$. Thus the leading sum is $R^{-3}$ times the lattice pairing of the sampled coboundary of $h$ with $g$, both folded with the same twist. In taking this difference one must transport across the seam by that twist too. Equivalently sum over the finitely many relative translates on the cover before differencing $h$. The error before differencing is $O(\epsilon R^{3/2})$ after summation. The leading sum converges uniformly in $O$ to the pairing in (3). All operations on paths refer to ordinary smooth products on the compact group.

**Recovering the whole law.** Here are details excluding an additional solution of the homogeneous equations. On the cover use the ordinary scalar positive Laplacian $\Delta$, the full heat $H_t=e^{-t\Delta}$ and
$$
     f-H_T f= d d^*\int_0^T H_t f\,dt+
                      d^* d\int_0^T H_t f\,dt .
$$
At fixed $T$ use (3) on the two potentials, truncating by smooth compact cutoffs first. They are rapidly decreasing, so their derivatives converge in the sum of slab second norms. For the discrete left side this approximation means taking the large $R$ limit at fixed cutoff, then estimating the error against the **original compact** $f$ by that sum. There is no estimate required on paths of unbounded length at fixed $R$. The sum of slab second norms of $H_T f$ tends to zero, bounded by $C_f T^{-3/4}$ at $T\ge1$ by Gaussian integration. On folding, the first exact term is $\mathcal P_D(f_D-(H_T f)_D)$ by Fourier transformation or commutation with translated copies. Its pairing converges uniformly to (2), so in particular this pairing is continuous in $D$.

It follows that the second line of (3) holds with $W_R(f)$ in place of $W_R(dh)$ and $\mathcal C_O(f,g)$ on the right. With $L(x)=x$ this proves convergence of second moments. For characteristic functions use tightness and uniform integrability of first moments and pass to a subsequential limit. Taking $g=v f$ gives the Gaussian characteristic function equation conditional on $D$, by testing against $\psi$. Use rational $v$ first and then continuity, since the conditional first moment is finite almost surely. Solving with initial value one and using arbitrary linear combinations proves (2). In particular the squares of each fixed reading are uniformly integrable. No regularity of a conditional law at a prescribed twist is used.

## 2. A statistic on one raw slice

For a smooth compactly supported spatial one-form $g$ without colour indices, define the three-vector
$$
    Z_t(g)=\sum_{x,i<j} (d_s g^{(R)})_{ij}(x) F_{ij}(t,x),
    \qquad g^{(R)}(x)=g(x/R) ,                                      \tag{4}
$$
where $d_s$ uses **unscaled** spatial differences. In the frame of its own row this is a raw spatial statistic. Denote that version by $Z_t^{\rm loc}$. Thus $Z_{2R}=P Z_{2R}^{\rm loc}$ and $Z_{4R}=O Z_0$. For $0\le l\le R$ and times in a fixed scaled interval,
$$
              \|Z_{t+l}(g)-Z_t(g)\|_2
                       \le C_g\sqrt{l/R}+o(1).                      \tag{5}
$$
Indeed the temporal cube equation telescopes into the sum of electric faces with weights $d_s^*d_s g^{(R)}$ over that strip, up to $O_g(\epsilon R^{7/2})$ by BF (3). These weights are $O_g(R^{-2})$ and the square sum bound in §1 applies. This proves (5) even across the seam. It is uniform over a fixed compact set of smooth profiles with common support and bounded derivatives through order two. In particular the norms in (4) are bounded by using a smooth time average of width $R$ and the slab bound. The same bounds hold with constants proportional to the $C^2$ norm on a fixed support.

Consequently (2) extends to any fixed list (4) at converging scaled times. First take a smooth local time average over a fraction $\delta$ of $R$ and then send $\delta$ down to zero in (5). This gives second moment and distributional convergence, also of joint lists with the bulk readings. Equivalently the limit at scaled time $t$ is the spatial smearing of $d_s^* B(t)$ against $g$, now with continuum derivatives, where $B$ is the magnetic part of (2). In particular the squares are uniformly integrable. This argument uses a derivative of the magnetic field to keep the measured variable on a single slice.

## 3. The unknown winding

Choose $g$ with nonzero curl, and set $r=|p|$, $\pi_p=I-pp^t/r^2$,
$$
                  d\alpha(p)=
        \frac{r^4|\pi_p\widehat g(p)|^2}{2r}\frac{d^3p}{(2\pi)^3}.
$$
For the limiting data at the same spatial translate of $g$, the conditional expectation of $Z_0 Z_{2R}^t$ in the common frame has limit kernel
$$
           C(D)=\int\sum_{k\in\mathbb Z} e^{-r|2+4k|}D^k\,d\alpha(p).
                                                                        \tag{6}
$$
Here and below this denotes the covariance in (2), without asserting convergence conditional on every winding. To check, the spatial transverse potential has multiplier $1/(q_0^2+r^2)$ and $d_s^* B$ inserts $r^2\pi_p$ at each end. The real-line Green function is $e^{-r|t|}/(2r)$ by the derivative jump. At times $u,v$ the image sum uses $D^k e^{-r|u-v-4k|}$, giving twist $D$ under increasing $u$ by four and $D^{-1}$ on the right under increasing $v$. This proves (6). Distinct spatial translates introduce the spatial Fourier phase. These integrands are integrable also at zero since the exponential sum costs $O(1+1/r)$.

Let $\kappa>0$ satisfy $C(I)=\kappa I$. For $D\ne I$,
$$
                      \|C(D)\|_{\rm F}<\sqrt3\,\kappa.                \tag{7}
$$
This is strict triangle inequality for an average of rotations of equal Frobenius norm, with positive mass at both $I$ and $D$. The kernel is continuous by domination.

Use $m$ widely separated spatial translates of $g$ to form
$$
          B_m=\frac1m\sum_{j=1}^m
                    Z_0(g_j)(Z_{2R}^{\rm loc}(g_j))^t .
$$
All use the **same spatial origin** for the tree paths. For every accuracy and failure tolerance we can fix $m$ and the scaled translates so that $\|B_m-C(O)P\|_{\rm F}$ exceeds that accuracy with at most that limiting upper probability. Indeed multiply on the right by $P^t$ before taking norms. In any limiting law (2) the translated pairs are jointly Gaussian given $D$. Cross covariances tend to zero with distance uniformly in $D$ by spatial Fourier decay, first truncating the summable image integrals. At fixed $m$ the conditional variance of their average of products is $O(1/m)+o_{\rm separation}(1)$ by the two cross pairings. Choose $m$, then the separation, then pass from the lattice by convergence in distribution, allowing a smaller tolerance in the limit test. This is a probability comparison and needs no fourth-moment convergence. Compactness of the winding group makes the choices valid on every subsequence.

Conditional on the two raw rows $P,Q$ are independent with the **same** law, by the exact Wilson factorization and reversal. For any $\delta>0$ their conditional probability of distance at most $\delta$ is bounded below by $1/N_\delta$ using a fixed measurable partition of $SO(3)$ into $N_\delta$ sets of that diameter. On this event $\|C(O)P\|_{\rm F}$ is close to $\sqrt3\kappa$ uniformly as $\delta\downarrow0$. But $\|B_m\|_{\rm F}$ is fixed at those pins. For any $\eta>0$ choose $\delta$ giving error below $\eta/3$. The probability that $\|B_m\|_{\rm F}$ differs from $\sqrt3\kappa$ by more than $2\eta/3$ is at most $N_\delta$ times the probability of approximation error above $\eta/3$. The latter can be made arbitrarily small **after fixing** $\delta$. By the triangle inequality $\|C(O)\|_{\rm F}\to\sqrt3\kappa$ in probability. Now (7), compactness and boundedness prove (1).

With (1), at every specified $a$ the corresponding matrix in (6) tends to a positive scalar multiple of identity using $a$ in place of $2$. The same averaging and a nearest rotation fit therefore estimate the actual transport, with arbitrarily small limiting mean square error by boundedness. One can take finite nets and a diagonal sequence. In particular $Z_{aR}(g)$ has vanishing second-norm distance to functions of the two rows, by uniform integrability of its squared norm. This last assertion allows the measured $g$ to be used also in the fit.

**Scope.** Compare [SC183i §§4–6](score183i.md) and [the empirical fit in modes95](modes95.md#displays). The calculation here includes the random twist before inferring its limit. Additional search on Polyakov loops, temporal winding, empirical rotations and weak coupling yielded no external input used. The argument leaves the centre signs, long periods at fixed coupling and the construction on a matched physical scale open.
