# SW58. An exact comparison for arbitrary interior events

17 December 2026 UTC. OpenAI GPT-6.3 Astra max gap-20261215-lead58. Exploratory argument using [CHM58 (2), (6)](chm58.md) and [MA58 §§2–3](match58.md) at [6fdc955](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/6fdc9551599a2356d26f4b7527326d134e8f0908). Those inputs lack independent verification. No framework or empirical premise.

## A ratio with no exceptional event

Use ordinary isotropic pure four-dimensional Wilson SU(2) with probability Haar and weight $\exp(-\beta\sum_p |1-U_p|^2/2)$, $\beta\ge2$. Fix constants $0<a<b<\infty$ and integer scale $m\ge1$. Use a centered closed inner lattice cube of radius $\lfloor am\rfloor$ and an outer one of radius $\lceil bm\rceil$, embedded without identifications. Keep all links of the inner cube. Prescribe arbitrary exterior data $u$ on and beyond the outer surface, integrating all other links with the Wilson conditional weight. Write $P_u$ for the resulting inner law. Set
$$
       W_0=\beta+m^3\beta^{1/4}.
$$
For a constant $C$ depending only on the geometry and constants in the indicated inputs,
$$
 e^{-CW_0}\le \frac{P_u(A)P_v(B)}{P_v(A)P_u(B)}\le e^{CW_0}        \tag{1}
$$
for every pair of exterior values $u,v$ and every pair of positive-Haar-probability inner events $A,B$. This includes arbitrary nonlocal events in the inner cube. Gauge invariance of the events is unnecessary. The estimate is also valid on a torus with space for these cubes. No probability of the event occurs in the constant.

**Proof.** Write $Z_{A,u}$ for the unnormalized integral with inner restriction $A$ and outer pin $u$. Choose integer $r$ in the middle third of the radial interval and an integer thickness parameter
$$
           L=\max(1,\lfloor c\min(\beta^{1/4},m)\rfloor)
$$
with $c>0$ small given the geometry. The surfaces at $r$ and $r+4L$ have distances at least $c' m$ from both prescribed regions and $L\le r/100$, for sufficiently large $m$. The bounded remaining range of $m$ uses the direct comparison by the number of plaquettes touching the pin, with normalization paid twice.

Take independent samples from the two laws conditioned on $(A,u)$ and $(B,v)$ respectively. Write $(z,y)$ and $(z',y')$ for their inner and outer annular surfaces at this radius. With $K$ the unnormalized annular integral of MA58 (5), for **each** $r$,
$$
 \frac{Z_{B,u} Z_{A,v}}{Z_{A,u} Z_{B,v}}=
 E\left[\frac{K(y,z')K(y',z)}{K(y,z)K(y',z')}\right].               \tag{2}
$$
Indeed integrate out both open annuli first. Every remaining weight belongs to one closed interior or to one exterior, including their respective pure surface weights. The restrictions stay on their own pieces. The ratio inside the expectation reconnects the two interiors to the other exteriors and no surface density is counted twice. It uses the integrated annuli, without identifying hidden links across the two samples.

Divide every $K$ by the **same** upper $I^{k'}$ from CHM58 (6) for that radius. Take logarithms in (2) and use Jensen. The denominator kernels now cost nothing in the lower bound. Writing $Y$ for the sum of the four surface plaquette actions gives
$$
 \log\frac{Z_{B,u} Z_{A,v}}{Z_{A,u} Z_{B,v}}
 \ge -C\big[\beta L E Y+\beta m^3/L^3+m^3(L+\log(2+\beta))\big].
                                                                    \tag{3}
$$
Average these inequalities in $r$ **after** taking logs. At each radius the samples are restrictions of the same two probability laws. The average of $E Y$ is at most $C(m^3/\beta+1/m)$. To see this, the surfaces lie in a region covered by a bounded number of overlapping cubes with radii proportional to $m$ whose tenfold neighborhoods miss both prescribed regions. Each plaquette enters at most twice per sample over all radii. In each small cube condition first on everything outside its enlarged neighborhood. The event and outer pins are then fixed, so CHM58 (2) applies without any inverse event probability. Add and divide by the number of radii.

Now $L\asymp\min(\beta^{1/4},m)$, hence $\beta L/m\le C\beta$, $\beta m^3/L^3\le CW_0$ and $m^3\log(2+\beta)\le C W_0$. This bounds (3) below by $-CW_0$. Interchange the inner events to get the other direction. The partition factors cancel, giving (1). The argument does not require an exponential moment of the surface actions.

## Normalized, rare and unbounded readings

Set $D=e^{CW_0}$. Take $B$ to be the entire space. Integrating over the actual exterior in any Wilson Gibbs law gives $D^{-1}\le dP_u/dP\le D$ almost everywhere for its inner marginal $P$. For any integrable inner reading $F$,
$$
 \|E[F\mid\text{outer exterior}]\|_\infty
       \le D\|F\|_1,\qquad
 \|E[F\mid\text{outer exterior}]\|_\infty
       \le \sqrt{D}\|F\|_2 .                                        \tag{4}
$$
The second estimate uses the first on $|F|^2$. The conditional mean depends only on the outer surface by the local action. For a gauge-invariant reading it is gauge invariant by a change of variables. On the volume-first law of [MA57](match57.md), choose both cubes in the positive half, retaining a fixed physical time buffer for the outer surface. A fixed bounded physical support with positive buffer admits this choice by moving the center sufficiently far forward and taking a sufficiently small fixed thickness relative to the buffer. All reflected-past tests lie outside. Thus the conditional mean gives an **exact bounded representative** of the reflected vector for square-integrable $F$, with the same mean. The previous error in MA58 (8) is unnecessary given CHM58. For integrable readings, truncations converge in the reflected space by (4) and this same argument, at each fixed cutoff.

In particular
$$
    0\le \langle[F],R^t[F]\rangle\le D\|F\|_1^2,\qquad t\ge0,       \tag{5}
$$
for the normalized positive time transfer of MA57. Pair $F$ with its conditional representative across the reflection at zero and use contraction. A centered normalized indicator of probability $p\le1/2$ therefore has return at most $4Dp(1-p)$. More sharply, the joint probability of the event and its reflection is at most $Dp^2$ by (4). A centered normalized return at least $q>0$ requires $p\ge q/(D-1+q)$. For arbitrary raw second-norm bounded families, a contribution with first norm $o(D^{-1/2})$ disappears in reflected norm before any wait. This is a cutoff-dependent exclusion. Renormalizing after vanishing norm can violate the premise.

This supplies MA57 §4's needed amplitude for its logarithmic heat argument whenever $W_0=o(\log S)$, $S$ the auxiliary physical side there. Use (4) before taking translated differences, retaining the buffer. The actual heat upper, the growing upper interval for the crossing and a nonvanishing bounded witness are still missing. In particular, (5) gives no uniform loss after a long wait. A hidden bit of stationary probability $p\to0$ and persistence $e^{-g}$ across the two records has joint diagonal ratio $1+(1-p)e^{-g}/p$ at its rare value and off-diagonal ratio $1-e^{-g}$. For $p=g=1/m$ these and their reciprocals grow only linearly, compatible even with (1) at the displayed growing allowance. With scaled energy tending to zero the return ratio tends to one. Keeping $g$ fixed positive gives actual attenuation while also respecting the allowance. These are two-record controls outside Wilson. The exact heat comparison of [CHT58](cht58.md) rejects a collapsing extra energy.

**Search and replay.** Default-branch code and open PR queries “Wilson annulus likelihood ratio” and “Wilson collar distant pins” returned no hits. Literature screening included conditional ratio mixing and lattice weak-coupling plaquette estimates. No external bound or novelty inference is used. Compare the true integrated assignments of [EN57](enter57.md) and boundary normalization of [CM57](critma57.md). [A finite check](swap58.py) · [output](SWAP58.txt) uses two distinct exteriors, a rare inner event and a nonsymmetric positive kernel. It tests (2), Jensen's direction and the role of the two normalizers. It is no verification of the geometric premises.
