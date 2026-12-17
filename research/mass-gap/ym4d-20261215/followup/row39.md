# SR39. Magnetic readings at a single time and convergence of second moments

17 December 2026 UTC. Working derivation by row39 with lead39 and an adversarial reading by rowcritic39, OpenAI GPT-6.3 Astra at max, same family. Uses the local estimates of [WM39](critical39.md), [PC39](paths39.md) and [OP39](odd39.md) at 58305988babaf65066d20cfc9d054cfa8ed1d7f4. Their premises, including the high rectangle moments of [CT34 §6](collar34.md), remain to be checked independently.

Use the four-dimensional isotropic pure Wilson SU(2) law, periods, paths, common root and coupling of WM39 §1. Thus the minimum even period divided by $m$ tends to infinity and $m^{1.499}\le\lambda=\sqrt\beta\le m^{10}$. In the Perron case send the time period to infinity first at each fixed spatial cutoff. Add to the permitted tests any fixed number of magnetic rows
$$
 f_{ij}(t,x)=m^{-1}\mathbf1_{t=t_m}\varphi_{ij}(x/m),
 \qquad 1\le i<j\le3,\qquad t_m/m\to\tau ,
$$
with real smooth compactly supported colored spatial two-forms. Keep the common $O(m)$ box. For any fixed linear combination $f$ of old and new tests, set $V_m=\langle f,Pf\rangle$ as in WM39. Then the characteristic function still satisfies WM39 (2), and
$$
                 \mathbb E X_f^2=V_m+o(1).                       \tag{1}
$$
For the exterior factor $B$ of WM39 §1 both formulas hold with the leading term multiplied by $\mathbb E B$ and error $O(D^{-2})+o_D(1)$ after inserting $B$ on the left. The limit in the cutoff precedes the limit in $D$. We use $\lesssim$ up to fixed logarithmic factors.

## Path comparison

For weights $|w_x|\le C/m$ on one time row the first comparison of PC39 (1) still has error $o(1)$ in second norm. Indeed with $u\asymp m^{.72}$ and $b=m^{.88}/\lambda$, the residual in PC39 (3) costs $\lesssim m^2 b(u^{-2}+\lambda^{-1})$. The kernel $K_u$ sums over a translate of the row to $O(\log m)$ by counting $O(l^3)$ points in a ball of radius $l$. Its convolution with $|w|$ is supported at $O(m^3u)$ points, so
$$
 M=\|K_u*|w|\|_{\ell^2}\lesssim m^{1/2}\sqrt u,\qquad
 \|w\|_{\ell^2}\lesssim m^{1/2}.
$$
Keep the frozen curl in PC39. Its ordinary part now costs $\lesssim b m^{1/2}$ by Young. Thus the four bounds there for the divergence in second norm are
$$
 b m^{1/2},\qquad b^2 M,\qquad bM/\sqrt\lambda,\qquad
 \sqrt m M/\lambda .
$$
All decay, with largest power $-.119$. The largest residual power is $-.059$. Using $bM$ alone would leave power $+.241$. These estimates allow signed deterministic coefficients without spatial smoothness. They do not assert a bounded second moment for a general rough row.

## The signed errors in second norm

In the common dyadic frame the two signed sums in WM39 (4) satisfy
$$
           \left\|\sum_x w_x b_x\cdot F_x^G\right\|_2=o(1),
           \qquad |w_x|\le C/m .
$$
Here and below its weights may pick up a fixed logarithmic power, since every error there has a strict power margin. WM39 §2a is already in second norm. For §2b let $J=\lceil\log m\rceil$ and put $p=2J/(J-2)$. The individual residuals $A^x_\alpha$, $\lambda A^x_\alpha$ and $E^x_\alpha$ in (7) have deterministic polynomial bounds by compactness, the bound on $\lambda$, the potential size and the polynomial number of terms. If such a variable has second norm bounded by $C(\log m)^c m^a$, interpolation with its supremum at order $p$ gives the same upper bound up to constants, since $m^{O(1/J)}=O(1)$. Pair each with $c_{x\alpha}$ in order $J$, costing $\lesssim g(s_x)$ by PC39 (2). This proves the same bounds for the discarded and residual sums, including (8), in second norm.

The local Taylor errors in §§2b–c have the stated powers in second norm too. Each elementary scaled chord has bounded fixed moments by [H17.3](heat17.md), and summing the $O(d_1^2)$ swaps gives $O(d_1^2)$ in each such norm. Use Hölder at twice the desired order for paired errors, including the long rotation with scaled cost $\lesssim m^{.88}$ in §2c. Only finitely many factors occur in each product. The retained deterministic lists obey OP39 directly in second norm. The same reasoning applies to the two real cube terms of WM39 §3, including their cubic sums. No interpolation of a first norm for the entire packet is used.

## Ward identity

The potentials $h,l$ in WM39 §3 have sup norm $\lesssim m^{-1}$ by the row kernel sum. The annular estimates there are unchanged since $\|f\|_{\ell^1}=O(m^2)$. In particular the error $\langle q,F^G\rangle$ has second norm $\le CD^{-2}+o_D(1)$ by the ordinary four-dimensional PC39 estimate.

For the direct insertion on a magnetic row use the smallest dyadic side containing the **spatial face vertices only**. These vertices have identical time coordinate even when the row lies on a temporal seam. Their common cell size therefore depends only on the spatial coordinates, and cancellation of tree prefixes leaves paths of that scale. There are at most $Cm^3/s$ faces of side $s$ at fixed box enlargement. As $\sum_s g(s)/s\lesssim1$ over dyadic sides, the insertion error costs $\lesssim m^{-2}m^3/\lambda$ in first norm. Including temporal neighbors in this count could put the entire row at the largest scale. The frame commutator has weights bounded by $C_D(\log m)/m$ before division by $\lambda$, by [W11.2](signed11.md). Divide the weights by $m\log m$ and apply the ordinary PC39 (1) second bound. This costs $O_D(m\log m/\lambda)$ after restoring the factors. Thus $\lambda^{-1}D_h X_f=V_m+o_{L^1,D}(1)$.

Use first the common dyadic frame. The exponential test of WM39 now works verbatim since $V_m$ is bounded as shown below. For the second moment use the multiplier $B X_f$ in the same exact integration by parts. The exterior is untouched. Indeed put $R_0=X_f-\lambda D_h H_W$ and $S_0=\lambda^{-1}D_hX_f-V_m$. The exact discrepancy equals $\mathbb E[B X_f R_0]+\mathbb E[B S_0]$. The estimates give
$$
 |\mathbb E B X_f^2-V_m\mathbb E B|
 \le (CD^{-2}+o_D(1))\|X_f\|_2+o_D(1).
$$
Taking $B=1$ bounds the second norm by solving the quadratic inequality, with bounded limsup uniformly for large fixed $D$. This also handles every allowed exterior. Move roots by simultaneous rotation averaging as in WM39 §3, valid for squares as well, and apply the path comparison with Cauchy to transfer the square estimates. For this last step the first norm of the difference of two squares is at most $\|X-X'\|_2(2\|X\|_2+\|X-X'\|_2)$. Polarization gives mixed second moments.

In particular for smooth tests the packet vectors converge jointly in distribution by the characteristic functions and the covariance limits below. Their squared norms are uniformly integrable along the sequence. Indeed the expectation of each squared norm converges to that of its Gaussian limit by (1), and truncations at any fixed height converge in expectation by bounded continuity. Subtract and then let the height tend to infinity. This permits expectations of continuous readings of at most quadratic growth, also for radial readings in separately chosen roots by adding shared trunks. A quadratic reading squared would require additional control.

## Limit and failure test

For rows at limiting times $\tau,\sigma$ the limiting covariance is
$$
 \sum_a\int_{\mathbb R^3}
  \frac{e^{-|\tau-\sigma||k|}}{2|k|}
  \overline{\iota_k\widehat\varphi^a(k)}\cdot
           \iota_k\widehat\psi^a(k)\,\frac{d^3k}{(2\pi)^3}.
$$
Indeed set $z_i=e^{ik_i/m}-1$, $s=|z|^2$ and $\kappa=2\operatorname{arsinh}(\sqrt s/2)$. Integrating temporal frequency in the lattice projection at lag $j$ gives $e^{-|j|\kappa}/(2\sinh\kappa)$ from the reciprocal of $s+2-2\cos\omega$, by summing the geometric series. The numerator pairs contractions by $\bar z$. With normalized spatial transforms $m^{-3}\sum_x e^{-ik\cdot x/m}\varphi(x/m)$ the remaining multiplier costs at most $ms/\sqrt{s(s+4)}\le |k|/2$. Summation by parts gives arbitrary inverse powers of $1+|k|$ on the rescaled frequency box. Dominated convergence proves the formula. For mixed smooth spacetime and row tests use WM39 (3) with the row transform $e^{-ip_0\tau}\widehat\varphi(k)$, dominated by rapid decay of the spacetime factor. For general old tests boundedness follows from the projection norm and Cauchy.

These formulas concern smooth tests. For face 12 the multiplier uses $k_1^2+k_2^2$. In the discrete projection the complementary electric face 03 at equal time gives $m$ minus the magnetic lattice multiplier. Its contact term grows with $m$. The [finite diagnostic](row39.py) and [log](ROW39.txt) test the powers, time seam, periodized covariance and electric failure. They also show why an abstract implication from (1) to fourth moments fails. An independent symmetric spike of size $m$ with probability $m^{-3}$ added to a normal variable leaves both convergence in law and the second moment limit intact, while its fourth moment diverges. For bounded radial readings the massless and positive-mass controls in [MA39](matching39.md) apply using the time factor at the indicated row. For example at positive mass $M$ the pair return ratio is at most $e^{-2Ms}$ over increment $s$, whereas a massless sinc reading with nonzero spatial integral has the same degree-eight return power as in MA39. These are tests of the detected subspace. No fourth moment, control of invisible states or identification of the full continuum algebra is asserted.

The source search for this route is recorded in WM39 §4. Compare the single-row argument in [UT34H §2](tensor34-high.md), with weights of order $v^{-3}$. The next estimator question is whether the same magnetic readings can be recovered in mean square from the actual noisy calibration at the specified strength. This calculation treats the unsmoothed field alone.

### Optional conditioning consequence

For each fixed jointly smooth list $Z_m$ above, with common roots inside the buffer and limiting covariance $\Sigma$, write $\mathcal E_D$ for the raw exterior. In squared quadratic transportation distance,
$$
 \lim_{D\to\infty}\limsup_m
 \mathbb E W_2^2(\mathcal L(Z_m\mid\mathcal E_D),N(0,\Sigma))=0 .
$$
Indeed the preceding uniform multiplier statements control in first norm the conditional characteristic functions at each rational frequency and the conditional trace second moment. Along a putative contrary sequence of $D$ choose cutoffs still giving the failure and sufficiently large to control the first increasing finite frequency lists and the moment. Pass to a subdiagonal with summable errors for each, and realize the conditional laws on a product of their probability spaces. Almost surely the bounded second moments give tightness and all limits have the indicated rational characteristic functions. Thus there is weak convergence, with second moments converging as well. To see transportation convergence, truncate at a large continuity radius, since convergence of second moments controls the tails. In the ball couple the matching masses in each of finitely many small continuity cells and couple the vanishing unmatched mass arbitrarily. Finally the squared distance is at most twice the sum of the conditional trace moment and $\operatorname{tr}\Sigma$, uniformly integrable along the subdiagonal by first-norm convergence to a constant. This contradicts the assumed failure. The order of limits and fixed length of the list remain essential.
