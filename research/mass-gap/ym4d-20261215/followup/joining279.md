# JD279. The pressure at fixed cutoff and remote predictions

29 December 2026 UTC. Same-family argument. [SG279 §§1–3](matching279.md), [ET54 §1](tail54.md), [CU52 §§1–3](continuum52.md) and [GP274 §4](match274.md). [Finite checks](joining279.py). No independent verification. The stationary joining conclusion is already in ET54. Here it identifies the entire linear coefficient of the pressure when the volume can be chosen after the cutoff.

## 1. A bound for every local reading and arbitrary pins

Use the ordinary four-dimensional periodic Wilson SU(2) law $W_s$ at $0<\beta<\infty$, normalized Haar and cost $\beta(1-\operatorname{Tr}U_p/2)$ once per positive face. Use the cube, pitch $P=2b\le s/2$, $V=s^4$ and $R_P$ of SG279 (1) for the mark $h=F-W_sF$ supported within a cube of side $b$ around the origin, $|h|\le H$. For a box of $s^4$ sites and any exterior assignment $\omega$ write $\gamma_\omega$ for the full Wilson conditional on links based in it. Retain its sites $I$ for which the translated reading stays inside. Then for all $v>0$,
$$
 \sup_\omega V^{-1}\sum_{z\in I}|\gamma_\omega h_z|
 \le \frac{R_P(vP^4)}{vV}+C\left(\frac{\beta}{sv}+\frac{HP}{s}\right).       \tag{1}
$$
Indeed fix $\omega$ and take the sign of each conditional expectation as the deterministic mask in SG279 (1), using zero outside $I$. The relative entropy of $\gamma_\omega$ against $W_s$ is at most $C\beta s^3$ by changing the seam faces and normalizer. Apply the entropy inequality. There is no count of boundary data and the absolute values are inside the sum.

In any stationary Gibbs law $\mu$ let $\mathcal B_s$ retain the exterior of the cube of radius $s$ around the origin, using links based outside that cube. Then
$$
 E_\mu|E_\mu(h\mid\mathcal B_s)|
 \le \frac{R_P(vP^4)}{vV}+C\left(\frac{\beta}{sv}+\frac{HP}{s}\right).       \tag{2}
$$
For each $z\in I$ its translated exterior is contained in the conditioning exterior in (1). Use Jensen, stationarity and at most $CP/s$ omitted fraction, paying $H$ on the omissions. This covers any invariant phase without a lower bound on its probability. ET54 (3) used odd readings and local inversion. Here the cost for general $F$ is exactly a signed-grid pressure upper plus the displayed errors.

On the single schedule of SG279 §4 let $s=8\lceil m^5/8\rceil$, $v=m^{-9/2}$ and $F$ any of its normalized moving words, with the tight pitch there. Then (1) and (2) tend to zero as $N$ tends to infinity first, then the stage $j$ tends to infinity, by SG279 (7). In particular, in the volume-first law one may multiply the centered word by **any** bounded exterior choice of absolute value at most one with vanishing pairing in this order. The exterior here is at distance of order $m^4$ in physical units. The estimate for each individual fixed exterior in (1) averages over the origin and does not bound the worst single-site prediction.

## 2. Exact fixed-cutoff coefficient

Now hold $\beta$ and a finite list of real bounded local marks $|F_i|\le1$ fixed, with positive weights $p_i$. The marks may be measurable. Let $\mathcal G_\beta$ be the stationary Wilson Gibbs laws. Use the four-field pressure of GP274 §4 on this list,
$$
 J_{s,\beta}(u)=\frac1{u s^4}\log W_s^{\otimes4}
      \exp\left(u\sum_{z,i}p_i^2
           (F_i^1(z)-F_i^2(z))(F_i^3(z)-F_i^4(z))\right).
$$
Then
$$
 \lim_{\substack{s\to\infty,\ u\downarrow0\\ su\to\infty}} J_{s,\beta}(u)
      =\max_{\mu,\nu\in\mathcal G_\beta}\sum_i p_i^2(\mu F_i-\nu F_i)^2 .    \tag{3}
$$
The choice of common coupling in all four factors matters. There is no prescribed rate uniform in the cutoff.

**Proof.** The lower follows by restriction of $\mu\otimes\nu\otimes\mu\otimes\nu$ with the seam prices of GP274 (4). Local Gibbs expectations are continuous even for these bounded measurable marks on the set of Gibbs laws. Indeed conditional on neighboring links the density on a fixed patch against Haar is continuous jointly in its arguments with a common bound, so integrating a bounded local test against it gives a continuous function of the neighbors. The DLR equations pass to weak limits by the same continuity, using continuous local tests. Thus the stationary Gibbs set is compact and the maximum exists.

For the upper take the exponentially tilted four-field law. Its normalized log moment is at most the tilted expectation of the score at the origin by stationarity and relative entropy. Every local subsequential limit is jointly stationary and Gibbs for the sum of the four separate Wilson actions. On any fixed finite patch only a bounded number of terms in the tilt touch the patch. Hence conditional densities there against the unperturbed specification are between $e^{-C u}$ and $e^{C u}$ with $C$ depending on this patch and list. This proves the DLR passage and convergence of expectations of bounded measurable local scores along that subsequence by the preceding continuity argument. Wrapping is absent on each fixed neighborhood eventually.

For completeness take the joint ergodic decomposition. Its components still satisfy the DLR rule, since invariant events are exterior measurable modulo null sets by translating cylinder approximations outside any fixed patch. Apply this observation to countably many continuous determining tests. Each single-field marginal in a component is stationary, ergodic and DLR. By ET54 (1) it is tail trivial, hence extremal among **all** Gibbs laws. Conditional on the other three fields its law is again Gibbs for the same specification, by the product DLR rule and disintegration on the same countable tests. Extremality forces this conditional law to be constant almost surely. Otherwise splitting at a threshold of the expectation of a separating test gives a nontrivial decomposition into Gibbs laws. Apply this argument to each factor. Therefore the four fields in a component are independent, possibly with four different stationary laws. In that component the mean score is the inner product of two differences of the vectors $(p_i\mu F_i)_i$. Cauchy bounds it by the squared diameter on the right of (3), as needed.

## 3. What adaptive boxes do and do not settle

On the GP274 tuning include the finite list at each depth, with every fixed test eventually present. Let $\Delta_N$ be the weighted squared diameter on the right of (3) for that list and cutoff. Then $\Delta_N\to0$ is equivalent to the existence of sides $s_N$ through multiples of eight, $s_N\ge m^5$, and $u_N\downarrow0$ with $\beta/(s_N u_N)\to0$ for which $J_{s_N,\beta}(u_N)\to0$. For the forward implication choose the two parameters at each depth within $1/N$ accuracy in (3), imposing the stated slack. For the reverse use GP274's lower at those parameters. The seam fraction $O(m\log m/s_N)$ still vanishes. By summability this diameter condition is equivalent to agreement up to $o(1)$ over **all** pairs of stationary Gibbs laws separately for each fixed test. It implies simplicity on HM273's unselected match by conditioning on invariant events. That implication is not reversed.

This removes a potential independent obstruction due to correlations between replicas in the volume-first derivative. Neither (3) nor this diagonal selection implies an upper at the prescribed $s\asymp m^5$ and $u=m^{-9/2}$. A finite two-phase comparison with an exponentially disfavored bias shows why the order matters. On a common sign with probability $e^{-aV}$ of $+1$, unit weight and mark the sign, the pressure at fixed $a>0$ tends to zero for $u\downarrow0$, $uV\to\infty$. A positive product requires at least two rare signs. If instead $a/u\to0$ at growing $V$, $uV\to\infty$, a favorable pair of differences already yields pressure tending to four, provided also $|\log(1-e^{-aV})|=o(uV)$. This tests the interchange only. It is not a Wilson example.

Compared ET54 (1)–(4), CU52, SG279, GP274 and [VG264 §§1–2](vacuum264.md). Default-branch and open-PR searches on Wilson DLR stationary joining, periodic Gibbs replicas and overlap stationary Gibbs extremal gave no matching result. The earlier branch argument in ET54 is essential here.

**Decision.** To use (1) at a fixed physical word estimate the signed grid pressure before changing the exterior. To use (3) without any quantitative side bound, show agreement of the stationary Gibbs means at that physical word on the chosen tuning. The moving estimate in §1 does not give either claim. Interacting totality and a physical energy bound remain open.

