# BA53. Momentum carried by a single local reading and by its time phases

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, read53b. Same-family working argument. No empirical premise, independent check or formal verification. [Prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round53.md). [CC50 §§1–2](cone50.md) proved a three-dimensional density result under a long-period heat hypothesis on stationary cubes. Here one spatial coordinate suffices for a direct proof from the two axial reflections on [MA53 §§1–2](match53.md)'s volume-first law. We use no heat hypothesis.

## 1. One momentum coordinate

Use the continuous scaling law of MA53 with the local algebra closed under the indicated reflections, translations and products. Write $J_i$ for axial reflections, $U_i(s)$ for raw translations and $[\,\cdot\,]_i$ for the completion with a strictly positive buffer along $i$. In the time completion use $H$ and $P_1$ of MA53, so $H\ge |P_1|$. Then
$$
             {\bf1}_{\{P_1=0\}}={\bf1}_{\{H=0\}}.                    \tag{1}
$$
Indeed for a local future word $F$, average its translates over $[0,T]$ first along 1, then in a separate average along 0. Both limits in raw $L^2$ agree by MA53 (6). Both averages stay in the future and the reflected norm is dominated by the raw norm. In the reflected space the two limits are the projections in (1) applied to $[F]_0$, by the spectral theorem. Use density.

For the $P_1$ measure of $[F]_0$ write its transform with positive Fourier sign as
$$
 C(s)=\langle J_0 F,U_1(s)F\rangle_{\rm raw}.
$$
By a common spatial translation arrange $0<x_1<d$ on the support with strict buffers. For $s\ge d$,
$$
 C(s)=\langle[J_1 U_1(-d)J_0F]_1,e^{-(s-d)H_1}[F]_1\rangle
     =\int_{[0,\infty)} e^{-(s-d)y}\,d\sigma(y).
$$
Here $H_1$ is the generator in the other completion and $\sigma$ is a finite complex measure by spectral Cauchy. The first identity uses stationarity to shift both raw factors by $-d$. Also $C(-s)=\overline{C(s)}$. Off $p=0$ the momentum density is
$$
 \frac1{2\pi}\left(\int_{-d}^{d}C(s)e^{-ips}\,ds+
           2\operatorname{Re}\left[e^{-ipd}\int\frac{d\sigma(y)}{y+ip}\right]\right).
                                                                    \tag{2}
$$
Indeed first damp $C$ by $e^{-\epsilon|s|}$. This convolves the measure with the Poisson approximate identity and replaces $ip$ in the tail by $\epsilon+ip$. The densities converge locally uniformly off zero by finite variation. The undamped transform of the central interval is entire, and the resolvent term is holomorphic near every nonzero real $p$ before taking its real part.

Thus the positive-energy marginal in $p$ is absolutely continuous for **all** vectors. For each Lebesgue null set the corresponding positive-energy projection kills every local word by (1)–(2), hence vanishes. For a **real local** word with nonzero positive-energy part the density is even, nonnegative and real analytic on each open half-axis. It is positive almost everywhere on both by one-variable uniqueness and (1). Such a word sees arbitrarily large energies by the cone. Its momentum measure on positive energies stays equivalent to Lebesgue measure after every finite wait, since the weight $e^{-2wH}$ is strictly positive there. In particular every $|P_1|\ge\delta>0$ band has nonzero norm at every such wait and the norm ratio over any increment $\tau>0$ is at most $e^{-\tau\delta}$. There is no analyticity claim for a general vector or for the density after a spectral cutoff.

Even at zero momentum one has an upper bound away from zero **energy**, adapting CC50 §1. For the joint spectral measure $\nu_F$ of $[F]_0$, any Borel $B\subset\mathbb R$, $\eta>0$ and $w\ge0$,
$$
 \int_{E\ge\eta,\ p\in B} e^{-2wE}\,d\nu_F
 \le e^{-2w\eta}\frac{(d+2/\eta)\|F\|_{\rm raw}^2}{\pi(1-e^{-1})^2}|B|.
$$
It suffices to take $w=0$. Weight by $(1-e^{-hE})^2$, $h=1/\eta$. Its spatial transform is bounded by $\|F\|_{\rm raw}^2$. For $s>d$ the weight inserts $(1-U_0(h))^2$ on the right in the opposite-axis pairing above. By the cone with axes exchanged, the multiplier there has modulus at most $h^2 y^2$ at energy $y$. Thus the transform divided by the raw squared norm is bounded by $\min(1,4h^2 e^{-2}/(|s|-d)^2)$ for $|s|>d$. Integrate, splitting at $d+h$, and use Fourier inversion. The weight is at least $(1-e^{-1})^2$ on the stated energies. This estimate is absolute. Normalizing by a small surviving squared norm can lose the bound.

## 2. Time phases and quantitative joint bands

Use the countable system of averaged packets of MA53 §3 with their geometric copies and dyadic translates. The deterministic modulus of [CU52 §4](continuum52.md) on each generator extends the dyadic action continuously also in the conditional laws below. Let $\mathcal I_0$ be the raw time-invariant algebra. Almost every law given $\mathcal I_0$ has a simple time vacuum on the entire buffered completion, as in [MC35 §3](matching35.md). For clarity, the reflections $J_0,J_1$ and swap $S$ act pointwise as identity on $L^2(\mathcal I_0)$. For $S$ this is the proof of MA53 (6). For each $J_i$ use invariance along $i$ from (6) to move approximants of the odd part far into the positive half, where positivity forces that part to vanish. The same axial argument on the raw unit-time fixed space shows $J_0$ fixes it pointwise. It is preserved by all time shifts, so $U_0(t)=U_0(-t)$ there. Halving shows this fixed space is exactly $L^2(\mathcal I_0)$.

Consequently the two translations and these reflections preserve the conditional laws almost surely. For each reflection approximate any bounded invariant multiplier by bounded local words translated into its positive half, using time for $S$. Apply positivity to the product with the tested half word and pass in raw $L^2$ to get positivity weighted by the squared multiplier. Disintegrate on countably many words and dyadic operations. Unit-time Cesàro means on the dense countable algebra converge in global $L^2$ to the conditional means. The conditional mean ergodic theorem and bounded convergence thus give unit-time ergodicity almost surely. Passing these averages to the reflected space proves simplicity. MA53's multiplier proof on each dyadic sublattice gives the cone in each such phase, and §1 applies. No spatial stationarity along 2 or 3 in a phase is used.

We sharpen MA53 (7) and carry it to these phases. Let $u=2^{-h}$ for an integer $h\ge0$, and $v_h$ be the real filtered packet [MC35 (9)](matching35.md) at this physical size. In the full law or such a phase, for each dyadic $0<b<u$,
$$
 v_h=(1-e^{-uH})\frac{(1-e^{iuP_1})^2}{4}\,e^{-(2u-b)H}a_b,
                   \qquad \|a_b\|\le1.
$$
Absorb the differences along 2 and 3 into the original raw reading, with absolute coefficient sum one, and move that reading back by $2u-b$. Its remaining time buffer is positive. Therefore the squared mass on any joint spectral set is bounded by the supremum there of
$$
     e^{-4uE}(1-e^{-uE})^2\sin^4(up/2),
$$
by letting $b\downarrow0$ (uniform convergence in $E\ge0$). In particular $\|v_h\|^2\le K=16/729$. If $\|v_h\|^2\ge c>0$, at least $c/2$ squared mass lies in
$$
      2(c/2)^{1/4}/u \ \le\ |p|\ \le\ E\ \le\ \log(2/c)/(4u).          \tag{3}
$$
Indeed the supremum on the union of the two excluded tails within the cone is at most $c/2$.

Under MA53 §3's packet inputs the full-law squared norm is at least $q$ at every fixed $h$. Its conditional values average to that norm squared. For each $h$ the phases with squared norm at least $q/2$ have probability at least $q/(2K-q)$. Their limsup has at least the same probability by continuity from above of the tail unions. These phases satisfy (3) with $c=q/2$ at infinitely many scales, and a single successful word there already has the full positive-energy momentum support of §1. This uses the selected spacing of MA53. No nontriviality at a prescribed logarithmic running, positive edge near $p=0$, or uniqueness of the unconditioned vacuum follows. An independent static sign still passes (1)–(2) and leaves all these packet bounds unchanged.

For a direct adverse spectral test use the normalized positive measure $e^{-|p|}dp/2$ with $E=|p|$. It satisfies (1), the cone and positive analytic densities on the two half-axes. Every fixed band $|p|\ge\delta>0$ contracts as asserted. The full squared norm after wait $w$ is $1/(1+2w)$ by integration, so its ratio after a further unit tends to one. This tests only the spectral conclusions. It is not a construction of a Wilson law. See the [finite checks](match53.py) and [output](MATCH53.txt), which do not verify the phase argument.
