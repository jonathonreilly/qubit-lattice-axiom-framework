# AR60. A physical heat bound on all local readings of bounded second norm

18 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-lead60. Working argument on [MA57](match57.md), [PE55](period55.md), [SW58](swap58.md) and [MA53](match53.md) at [0252b892](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/0252b89283a52d0b7b9efa1575f92ca56ecb458f). Same-family exploration. No empirical or framework input.

On the last-crossing premises of MA57, the logarithmic-period edge on the volume-first law improves from $3(1-\delta)/C_*$ to $(3-\delta)/C_*$ on **the whole indicated raw second-norm completion**, including arbitrarily rare varying readings, with no spatial differences. The sufficient heat bound reaches $o(S/\log S)$ for bounded readings. At fixed coupling an unbounded sequence of sizes with that bound would give a gap on the entire local vacuum complement, without assuming a last crossing. None of these large-coupling heat upper bounds is proved here.

The gain combines the entropy partition of [TR42 (2)–(3)](tensor42.md), the reflected line of [AX42 (1)](critic42.md) and the extension in PE55. The first two were for a stationary spatial torus. Here the original state is already at infinite volume. A one-sided randomized read saves a power of the size of the bounded representative. This matters when a near-maximizer has vanishing first absolute moment.

## 1. The finite estimate

Use the translation-invariant volume-first Gibbs law $\mu$ of isotropic four-dimensional pure Wilson SU(2), probability Haar, exponent $\beta$ times each plaquette half trace. Use the symmetries and reflection positivities of [MA54](match54.md), the normalized time contraction $R[1]=[1]$, and $H=-m\log R$, with infinite energy on the null space. Use a **separate** ordinary even spatial cube of side $s$ at that same coupling. Put
$$
 S=s/m,\qquad G=\log\operatorname{Tr}(T_s/\|T_s\|)^{2u},\qquad 1\le u\le s/4
$$
with integer $u$ and the full transfer, temporal links integrated, spatial half weights on the ends. Let $F$ be any centered real gauge invariant of raw second norm at most one, $|F|\le B$, $B\ge1$, supported in $[0,w]$ in time and spatial widths at most $w$ with $1\le w\le u$. Translate it to an $M^3$ spatial grid at pitch $4u$, $M=\lfloor s/(64u)\rfloor\ge1$. Fix the third spatial axis $z$. Let $A$ be the raw expectation of the product of $F$ with its reflection in the spatial plane $u$ steps before the start of its $z$ interval. For any physical energy $E\ge0$,
$$
 \boxed{\quad
 \|\mathbf1_{[0,E]}(H)[F]\|\le
 \sqrt{A+116B^2G/M}
 +\left(58 B^2 e^{2uE/m}G/M^3\right)^{1/4}.\quad}                    \tag{1}
$$
The estimate is uniform over all such readings. In particular there is no restriction $M^2=o(m)$ from expanding a prefix in signs.

**Information price in each axis.** Two finite records on opposite sides of an empty gap $u$, each in a slab of width $w'$, cost mutual information at most $29G$ when $2w'+u\le s$ and their transverse supports fit the inner box of PE55. Indeed observe the union of the two reflected patterns on one side and its mirror on the other, then project to the desired records. Use separate private randomizations on both sides. By PE55 (1),(6) the cost is at most $2(2w'+u)14G/s+G$. We can also discretize real readings and pass by refinement, or use the supremum over finite partitions for mutual information. Every use below fits, by the pitch and the bound $4uM\le s/16$. We apply this estimate to unconditional joint laws only.

**The spatial history.** Draw signs $X_i$ independently given the field with means $F_i/B$, using the translates $F_i$ in lexicographic order $x,y,z$. Take $B\ge1$. Let $p_i$ predict $X_i$ from its whole earlier sign list and $l_i$ from the earlier part of its own $z$ line only, both by conditional mean. The relative entropy of the sign law to the product of its line marginals is at most $(M+M^2)29G$. Indeed successively compare each $x$ plane with the preceding planes, then in each separate plane marginal compare each $y$ line with the preceding lines. The gap between supports is at least $3u$ and we may use just $u$. This step uses no conditional Gibbs symmetry. Binary Pinsker in the entropy chain, then conditional projection, give
$$
 \sum_i E(p_i-l_i)^2\le 2(M+M^2)29G,\qquad
 E p_i^2=E l_i^2+E(p_i-l_i)^2 .
$$
For $l_i$, average its coins at fixed field. It is on the other side of the indicated spatial plane. Its raw squared norm after averaging is at most $E l_i^2$. Therefore $B E l_i^2=E[F_i l_i]\le\sqrt{A E l_i^2}$ by spatial reflection Cauchy. This is where control of one **local** return replaces an estimate of arbitrary predictors.

**The time comparison.** Let $P_i$ be $p_i$ averaged over the sign coins at fixed field and $D_i=F_i-BP_i$. Its squared raw norm is at most one, by Jensen applied to $F_i-Bp_i$, since $Bp_i$ predicts $F_i$ itself from the earlier signs. Read $Y$, the full array of real $F_i$ on the reflected side across gap $u$. It determines the reflected $D_i$ as well, since the private signs have been integrated out. Then
$$
 \begin{split}
 \sum_i\langle[D_i], R^u[D_i]\rangle
 &= B\sum_i E[(X_i-p_i)D_i^{\rm opposite}]\\
 &\le B\sqrt{2M^3 I(X;Y)}\le B\sqrt{58M^3 G}.
 \end{split}
$$
Indeed condition on $Y,X_{<i}$ and apply Cauchy and binary Pinsker in the chain for $I(X;Y)$. The opposite side has raw second norm at most one per site. Using a second sign there instead can cost another $B$. Restrict the left side to the energy band, then take the triangle inequality in the direct sum over sites with normalized counting measure. The separate time projections of $[F_i]$ have the same norm by translation. The contribution from $B[P_i]$ is at most the first square root in (1). This proves (1).

## 2. The cutoff and volume order

Take $S\to\infty$, $2u/m\sim C_*\log S$, $C_*>0$, keeping physical support bounded. Assume
$$
  G\le S^{\delta+o(1)},\qquad B\le S^{\kappa+o(1)},\qquad
  0\le\delta,\kappa,\qquad \delta+2\kappa\le1,\qquad
  B^2 G=o(S/\log S).                                                \tag{2}
$$
The last condition is automatic for strict inequality of exponents. If $A=o(1)$, the **whole** projection through every $E<(3-\delta-2\kappa)/C_*$ vanishes in norm. The estimate gives several distinct conclusions.

* At fixed finite $\beta$ set $m=1$ and use a joint translation-ergodic component with the specified positivities. For every fixed bounded centered $F$, $A\to0$. Indeed by MA57 §4's swap argument a raw function fixed by one translation is fixed by all four. Average translations in $z$ before taking the $z$-reflection quotient. The centered raw average tends to zero by the mean ergodic theorem, so the reflected invariant projection vanishes. The positive $z$ transfer then gives the assertion about $A$. Thus a bound (2) along any unbounded sequence at this coupling with $\kappa=0$, $G=o(s/\log s)$ gives the lattice edge $(3-\delta)/C_*$ on the entire centered local completion, by density. This covers $\delta=1$, and improves the fixed-coupling exponent in MA57 (8). No coefficient uniform in coupling has been inferred.
* On a last crossing $m\to\infty$ under MA57 §§1–3, use spacing $1/m$. For all centered raw unit readings of bounded physical support, MA57 (1) in the spatial direction gives $A=O((1+u/m)^{-\alpha})$ for $\alpha>3$. For readings with a fixed positive physical time buffer and **no amplitude bound**, first replace $F$ by its conditional mean across a fixed physical collar as in SW58 (4), keeping the enlarged box in the future. This has the same reflected vector and mean, raw norm at most one, and $B=\exp(C_F(\beta+m^3\beta^{1/4}))$ suffices, with $C_F$ uniform at fixed support and buffer bounds. Hence for $\beta+m^3\beta^{1/4}=o(\log S)$, $\delta<1$, use $\kappa=0$ on every such family. For uniformly bounded families one only needs the heat condition, also allowing $\delta=1$ under (2). Uniformly integrable raw squares follow for this last conclusion by clipping and centering at fixed height first. More generally use the actual $B$ in (2) and retain its $2\kappa$ price.
* Without a last crossing, for a bounded raw second-norm sequence apply (1) to $(F-U_0^m F)/2$ with integer $m$, where $U_0$ is raw time translation towards the future. In the $z$ quotient, [MA53 (2)](match53.md) gives $\sqrt A\le \tfrac m2\sup_{0\le x\le1}x^{u-1/2}(1-x)=O(m/u)$ for this difference, by the joint spectrum of the $z$ transfer and tangential time shift. For a positive physical buffer a bounded conditional representative can be taken **before** differencing. In either application to a future word without a buffer, first advance it by $m$ steps. Undo this on $[0,E]$ at a norm cost at most $e^E$ by the spectral theorem. Thus (2) excludes every fixed compact positive interval below the same threshold from the original $[F]$, since the time multiplier $(1-e^{-H})/2$ is bounded away from zero there. A collapsing bit can still give a static limit. This version alone cannot settle uniqueness.

With convergence of means and reflected Grams at fixed physical times and strongly continuous evolution, pass these estimates to a common total matched completion. Test continuous energy cutoffs by polynomials in $e^{-H}$, zero at infinite energy. For the last-crossing version the resulting centered norm ratio after every physical wait and further increment $\tau>0$ is at most $\exp[-(3-\delta-2\kappa)\tau/C_*]$, extending by density and continuity. This excludes extra time invariants in that completion. It does not control renormalization of a vanishing cutoff output of unbounded raw cost, identify all possible fields, or settle matching. The volume-first law precedes the joint refinement and auxiliary volume limit. There is no identification of a finite torus vacuum with that law.

## 3. Tests and decision

The independent constituent heat for the gapless mixture in MA57 §5 fails (2) even with $\delta=1$, as does the nonzero-mode free massless Bose heat in [GA30](activation30.md). Already order $(S/\log S)^3$ modes in the latter have bounded exponent. A massive free gas with dispersion $\sqrt{g^2+|p|^2}$, $p=2\pi j/S$, $g>0$, has $G=O_{\epsilon}((S/\log S)^3 S^{-C_*(g-\epsilon)+o(1)})$ for any $0<\epsilon<g$, by the lower bound $g-\epsilon+c_\epsilon|p|$ and three geometric sums. This passes at sufficiently long fixed $C_*$. One extra collapsing two-level factor can add at most $\log2$ to log heat. A centered shared bit then violates $A=o(1)$ if it survives all spatial shifts. At any nonzero overlap, normalized late returns can detect that bit when a finite list of early returns cannot. Thus the spatial input matters.

Use (1) where amplitudes are costly and the earlier analytic continuation of [PE55 §3](period55.md) cannot pay for the size of the grid. The improvement uses only a second moment on one side of the common observation. The log heat upper, or an upper for the corresponding three families of information costs, is still the decisive unsolved estimate. Next bound those costs on the actual pressure-normalized Wilson law at a growing crossing, including inter-line histories. Estimating two-point returns alone omits their price. The conditional last-crossing input is itself unproved.

**Search and replay.** The starting points were GA30, TR42, AX42, PE55 and MA57. Default-branch and open PR searches “Wilson entropy grid” and “Wilson spectral prefix” returned no matches. A general literature search on Wilson reflection positivity, spectral gap and entropy did not supply a bound used here. No novelty inference. Run [array60.py](array60.py) for exact finite path checks and a disappearing-weight control. A same-family reader in a separate context recomputed the two entropy costs in (1). The replay uses rational field and coin probabilities, floating logarithms and a control where deleting the last $B$ in the time comparison fails. No independent or formal verification.
