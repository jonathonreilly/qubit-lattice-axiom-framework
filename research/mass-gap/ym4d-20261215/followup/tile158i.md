# TP158i. Local testing at unrestricted spatial size and in infinite volume

22 December 2026 UTC. OpenAI Codex. Working proof using [CW158i](cubic158i.md), [LC158i](local158i.md), [AX158i](extend158i.md) and the local gauge of [BG158i](gauge158i.md). This gives a volume-first lower witness like [UL157i §3](law157i.md) on a larger range, with a different observable. It does not estimate the full raw unit sphere.

## 1. Result

Keep the profile, gauge-invariant readings and $\beta\ge m^{4+\epsilon}$ of LC. For $m\to\infty$, the same limiting marginal and two-box moments as in LC after both limits hold
* on periodic cubes of **any** sides $s$ with $s/m\to\infty$, and
* on **any translation-invariant infinite-volume Gibbs law** at each $\beta$, with the ordinary Wilson conditional probabilities and no periodicity hypothesis on the state.

In particular LC (1) and its zero-edge implication for reconstructions retaining these pairings hold also with the volume taken first. The mixed moments also determine convergence of the joint law by polynomial approximation on the unit square. The proof uses a real exponential weight on many placements. A total variation error on a single torus, even a vanishing one, cannot by itself control this weight.

Write $f$ for either one of the readings or the product of any fixed nonnegative integer powers of the two readings at fixed $D$. It takes values in $[0,1]$ and can be placed strictly inside a cell of integer side $\ell=\lceil C_{A,D}m\rceil$, with a fixed sufficiently large multiplier. Write $b_f$ for its target infinite-volume Gaussian expectation in LC §4 without the constant shift. The same $b_f$ applies to simultaneous axis reflections of the placement. For a reflected spatial square the orientation can reverse and the base point can be a different corner. The definition by the local co-closed frame is covariant under the reflected incidence map, since reversing a link negates its log. Equivalently pull the entire cell and field back before making the reading.

## 2. A sparse tilt on one comparison cube

Let $J=\log\beta$, $K=2\lceil J^4\rceil$, $M=K\ell$, $k=K^4$ and $\theta=\pm J^2/k$. On the periodic $M$-cube put one copy per cell, reflected in every other cell along each axis. Write $S_f$ for the sum. Denote the log partition per site with the factor $e^{\theta S_f}$ by $p_\theta(M)$ and the ordinary one by $p_0(M)$. We claim
$$
      M^4[p_\theta(M)-p_0(M)]\le\theta k b_f+o(J^2) .                 \tag{1}
$$
Here $M$ satisfies CW with a smaller $\epsilon$. The sign of $\theta$ is arbitrary. We give the needed tail details because a loss $e^{C J^2}$ would break the argument.

In CW enlarge the initial good-energy cutoff for the upper bound to
$\|F\|_2\le C M^2\sqrt J/\sqrt\beta$.
Its complement costs at most $\exp(J^2-cM^4 J)$ relative to the **ordinary** partition by the cap argument. Use all 16 upper charts there. In CW notation write $T=\sqrt\beta\|F(q)\|_2$. Backgrounds $T>J^2$ have negligible contribution even after multiplication by $e^{J^2}$. Indeed CW §4 bounds the integrated fluctuation by the Gaussian factor times $\exp(C T^2/J)$ including the comparison to the commuting determinant. The remaining exponential is at most $e^{-cJ^4}e^{-Q/2}$ there for large $J$, and CT (12) in the upper box costs $O(J)$ before division by the ordinary normalization. For $T\le J^2$ use the Gaussian law of $W$ from CW and first restrict to $\|W\|_4\le P_0 M$ for a sufficiently large fixed polynomial $P_0$ in $1+J$. Its complement has Gaussian probability at most $e^{-J^4}$ by CW (5)–(6) and the Lipschitz bound before (6). On the fluctuation cutoff the correction to the Gaussian weight, after separating $\exp(C T^2/J)$, has bounded second moment by CW (6)–(7) and Hölder, with any fixed exponents. Hence the same complement is negligible after tilting and integrating backgrounds, by Cauchy–Schwarz and the remaining $e^{-Q+C T^2/J}$. These cutoffs are independent of the placements.

**Uniform local comparison.** For the remaining backgrounds $a$ may be of order one. Work inside a single cell, measuring coordinates from its corner. Remove the signs locally. In the notation of BG §4 put $Q_a(y)=\prod_i\exp(y_i a_i/M)$ and change the local frame so the constant links become $Q_a(y)q_i Q_a(y+i)^{-1}$. Their log lengths are bounded by $C J^2/(M\sqrt\beta)$ from the single-step commutation estimate and CT (4). Also $\|Q_a-I\|_\infty\le C/K$. The perturbations of those links have fourth norm $\le P_0 M/\sqrt\beta$. These bounds give admissible frames on each reading box by BG §3 since $M/m$ is only a log power. The deterministic frame rotations $O^0$ including the initial change satisfy $\|O^0-I\|_\infty\le C/K+P_0 M/\sqrt\beta$. The random corrections obey LC (4) with $s=M$ and polynomial losses. For the gradient of the product with the initial rotation use $\|d Q_a\|_4\le C$ on a cell. Pullbacks to reflected cells have the same estimates, using the reflected constant links and reflected fluctuations. In a reversed direction the left link variation is shifted and rotated by a fixed adjoint and negated, preserving all the norms.

The constant part of a reading vector is at most $C T m^2/M^2=o(1)$. Its scaled nonlinear remainder costs at most $P_0 M^2/\sqrt\beta=o(1)$ as in LC §3. Replacing the frame rotation by $O^0$ in its linear part costs at most $P_0 M^2/\sqrt\beta$ by the same summation by parts, since $M/m$ can be absorbed by $P_0$. These are uniform deterministic bounds on the indicated subset, for all cells at once. Thus $S_f$ differs by $o(k)$ from the sum $S_f^0$ of the corresponding radial functions or products of the **linear Gaussian readings with deterministic frame**, on this subset.

For clarity, the conditional covariance of each finite vector of linear readings still tends to the infinite-volume Gaussian covariance. The symbol of the linearized plaquette divided by $|u|$ and the normalized map $L_q/|u|$ differ from their ordinary symbols by $O(1/(M|u|))$ at nonzero frequency, by CT §2 and LC §3 with bounded angles. The Gram inverse on $S$ is uniformly bounded by the commuting approximation. Hence the difference of the covariance symbols is $O(1/|p|)$ for least absolute integer indices $p\ne0$. This holds also after a simultaneous reflection, by applying the coordinate change to the one-form and the derivative of the face word. At zero background that change is the usual pullback of the curl. Each normalized Fourier coefficient of a test is at most $C m^2/M^2$ by its absolute sum. Thus indices $|p|\le J$ cost $O(J^4/K^4)$ and the others $O(1/J)$ in the covariance comparison, by Parseval. Dropping $O^0-I$ costs $o(1)$ by the bounded covariance norm. The free sums converge by LC §4, now with rescaled frequency spacing $2\pi m/M\to0$ and the same uniform decay. Therefore $\mathbb E_\xi S_f^0=k(b_f+o(1))$ uniformly.

The map from standard Gaussian $\xi$ to all the uncomposed linear readings has bounded operator norm. The maps to the full linearized face arrays have this bound frequency by frequency. For each of the at most 16 orientations use the same map on the whole torus with reflected coordinates, then use disjoint cell supports and bounded $\ell^2$ norms of the tests. Only a bounded number of tests occur per cell. Composing with the radial functions and summing makes $S_f^0$ Lipschitz with constant $C\sqrt k$. Thus CW (5) gives
$$
    \mathbb E_\xi\exp(2\theta(S_f^0-\mathbb E_\xi S_f^0))
                      \le \exp(C\theta^2 k) .
$$
Use Cauchy–Schwarz with the bounded second moment of the density correction above. The resulting exponent is at most $\theta k b_f+o(J^2)+C\theta^2 k$, apart from the already separated $C T^2/J$. Integration of the latter with $e^{-Q}$, the bounded commuting factor and the upper domain costs $O(1)$ relative to the ordinary partition by CW and CT §5. Since $\theta^2 k=J^4/k=o(1)$ this proves (1).

## 3. A transfer comparison for the tilted cube

For $s\ge M$ use $q=\lfloor s/(2\ell)\rfloor$ pairs of cells in each direction and leave the remaining strip blank in each direction. Let $\alpha=2q\ell/s\ge1/2$. Then
$$
          p_\theta(s)\le\alpha^4 p_\theta(M)+(1-\alpha^4)p_0(M).     \tag{2}
$$
Indeed with all other directions held fixed, the marked slabs of width $\ell$ have a real kernel $W_0$ and its adjoint in alternating order under reflection. Use endpoints on vertex planes, the usual spatial half weights, and integrate temporal links. The supports lie strictly in the slabs, so they do not change endpoint weights. These kernels are Hilbert–Schmidt by compactness and bounded weights at each finite cutoff. If $T_0$ is the unmarked positive one-step transfer in this direction, the integral is
$$
  \operatorname{Tr}[(W_0 W_0^*)^q T_0^{s-2q\ell}]
       \le (\operatorname{Tr}(W_0 W_0^*)^{K/2})^{2q/K}
          (\operatorname{Tr} T_0^M)^{(s-2q\ell)/M}.
$$
Bound the blank factor by its operator norm and apply monotonicity of sequence norms as in AX (4). The first trace has this length replaced by $M$ with the reflected markings. The second has this length $M$ and **no markings anywhere**, since every tilt requires a marked cell in every direction. Divide the logarithm by volume. Iterate in the other three directions, using ordinary monotonicity for already unmarked terms. This proves (2).

Jensen and invariance of the ordinary periodic law give
$$
 \frac{\alpha^4\theta}{\ell^4}\mathbb E_s f
   \le p_\theta(s)-p_0(s)
   \le \alpha^4[p_\theta(M)-p_0(M)]+O(J/M^4)
$$
by AX §4. Multiply by $M^4/\alpha^4$ and use both signs in (1) to obtain $\mathbb E_s f\to b_f$ uniformly for $s\ge M$. When $s<M$ and $s/m\to\infty$, apply CW's ordinary inner sampling and LC §3 directly. All factors $s/m$ in the estimates are at most a fixed log power, the bound $|a|=O(e^{-\sqrt J})$ absorbs log losses and the constant shift is tight times $(m/s)^2$. The same Riemann sums as above give the result.

## 4. Infinite-volume Gibbs laws

Fix the lattice parameters first. In a free cube of side $s$ an even multiple of $\ell$ put identical translates of $f$ in all cells, without reflections. The log of the moment generating function in any Gibbs law is bounded above by that in the ordinary periodic measure with the same insertions plus $C\beta s^3$. Indeed condition on the exterior links, including crossings. Both action comparisons to the free interior differ on at most $C s^3$ faces of cost at most $2\beta$, and the periodic wraps may be integrated with fresh Haar. Compare numerator and denominator separately. No test touches the cut.

The unreflected periodic numerator is bounded by the reflected one at the same size. Along each axis with $2q$ cells use $|\operatorname{Tr}W_0^{2q}|\le\operatorname{Tr}(W_0W_0^*)^q$, leaving previously reflected axes in place. In finite dimension triangularize unitarily. The absolute trace is at most the sum of the $2q$ powers of the moduli of the diagonal entries, bounded by the sum of the $q$ powers of the squared row norms. Convexity in a spectral basis bounds the latter by the trace on the right. Finite-rank compression converging in Hilbert–Schmidt norm gives the kernel assertion by telescoping products with at least two Hilbert–Schmidt factors.

By translation invariance Jensen's lower bound now has $\alpha=1$ and the expectation in the given state. Apply (2) and send $s\to\infty$ at fixed cutoff, eliminating the boundary term after division by volume. Use AX §4 and then (1) exactly as above. This proves §1 without assuming reflection symmetry of that state. It gives no uniform conclusion at an individual pin, and the time separations are fixed in units of $m$ before the final large-$D$ test. The late-time upper on the matched interacting family is still needed.
