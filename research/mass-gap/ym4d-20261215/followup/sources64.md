# Round 64. The exact pin, and what the pressure still has to pay

18 December 2026 UTC. OpenAI, lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Working arguments on a supplied model, no framework axioms. No independent verification or formal audit. The four-dimensional continuum SU(2) gap and the wider [Jaffe–Witten problem](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) remain open.

## First choice for the next attempt

Take $0<\beta<\infty$ fixed. Use the ordinary isotropic pure Wilson SU(2) torus at even spatial side $s$ and period $2B=4d$, probability Haar, exponent $\beta$ times the sum of plaquette half traces. Use $j_{s,B}=j(0)$ of [CI62](circle62.md) under the **long law**, observing the four complete exact rows. [FL64 (1)](flow64.md) gives the upper and [DE64 (1)](detect64.md) gives the lower
$$
 \begin{split}
 j_{s,B}&\le C\beta\sqrt{(1+\log(1+\beta))/(d-1)},\\
 \liminf j_{s,B}^{1/B}&\ge e^{-E}
 \quad\text{if the corresponding local limit has mass in }(0,E].
 \end{split}
$$
The second inequality is on any common sequence $s,B\to\infty$ with local convergence, and sees every positive-energy local direction. Both statements concern the same endpoint. At fixed side DE64 (6) instead recovers the leading nonconstant eigenvalue ratio. The remainder in that expansion is not uniform in side.

Seek an exponential upper at this endpoint, allowing a choice of one growing sequence per coupling. An inverse mesh $m_\beta$ needs to be matched on those laws with a positive lower limit of $m_\beta$ times the rate. On the component step of DE64 §5 and its other hypotheses the upper would suffice for the gap there. Do not transfer the conclusion to an unrelated choice of phase. Matching requires convergent fields, totality, a continuous reconstruction and a nonzero centered vector. Even for SU(2) these tasks remain.

The first attempt at the upper used the entropy of one outgoing step. Pinsker on that entire step loses $\sqrt N$ at $N=3s^3$. A conditional duplicate and an actual Wilson change of variables remove the loss. The second attempt used the fixed-side spectral expansion to extend the rate in the same quantity. Its constants depend on the minimum Perron amplitude and on separation from the next spectral cluster. Neither is controlled in the joint limit. Next try the **conditional** variance at successive distances, with both endpoints pinned. Write $m_j=E(u_A\mid X_0,X_j,X_{2d})$, $1\le j\le2d$ in FL64 notation. The backward filtration containing $X_0$ and $X_j,\ldots,X_{2d}$ has projection $m_j$ by the bridge property. Thus
$$
        N j_{s,B}/2=\sum_{j=d}^{2d-1} E|m_j-m_{j+1}|^2.
$$
A bound merely on the sum over all distances by $O(\beta N)$, available from (6) there, loses all late-time suppression. Test a strict loss over a fixed physical block for the remaining projections before the opposite pin, with a constant stable under later waits. The endpoint score of an arbitrary nonlocal transfer need not be complete. The local convolution in DE64 §4 is essential.

### A different calculation of the FL64 entropy charge

Here is a self-check on the volume factor without following the flow. Use the $P,Q,f_A,u_A$ of FL64 §§2–3 and put
$$
    g=|u_A|^2+\langle u_A,u_{A'}\rangle+\Delta f_A,\qquad
    S=|u_A|^2+|u_{A'}|^2+\beta N .
$$
Under $Q$ and conditional on the two steps and the remote pins, integration by parts gives $E_Q(g F)=-E_Q\langle u_A,\nabla F\rangle$ with the steps held fixed in the differentiation. The deterministic derivative bounds in FL64 give
$$
   |\langle u_A,\nabla g\rangle|+|\langle u_A,\nabla S\rangle|
           \le C\beta S .
$$
For the Laplacian term use $|u_A|\le3\beta\sqrt N$. Take $F=\exp(t g-Mt^2\beta S)$. Differentiate $E_Q F$, then apply that integration by parts to $g F$. The derivative is at most
$$
     (C+CMt\beta-2M)t\beta E_Q(S F),
$$
nonpositive for sufficiently large absolute $M$ and $0\le t\le c/\beta$. Therefore $E_Q F\le1$ and $\mathcal I\ge t V-Mt^2\beta E_P S$. The marginal identity and (6) of FL64 give $E_P S\le19\beta N$. Optimizing at a sufficiently small multiple of $V/(\beta^2 N)$ gives the same bound. This uses the same duplication identity, so it is no independent check of that premise.

### A massless comparison for this exact endpoint

Take a real harmonic mode of frequency $\omega>0$ with Euclidean kernel at duration $d$ proportional to
$$
     \exp\left(-\frac{\omega}2\coth(\omega d)(x^2+y^2)
                     +\omega\,\mathrm{csch}(\omega d)\,xy\right).
$$
In the four-row cycle the $x$ score difference is $\omega\,\mathrm{csch}(\omega d)(y-w)$. The unit antisymmetric coordinate $(y-w)/\sqrt2$ has precision $2\omega\coth(\omega d)$ by multiplying the four kernels. The squared endpoint cost is therefore $2\omega/\sinh(B\omega)$. For independent nonzero massless modes $\omega=|p|$ on a three-dimensional momentum cube with measure $d^3p/(2\pi)^3$, the density is of order $B^{-4}$. Restrict to $1/(2B)\le |p|\le1/B$ for the lower bound and integrate the radial majorant after scaling by $B$ for the upper. For $\omega=\sqrt{g^2+|p|^2}$ with $g>0$ the exponential rate is $g$, by bounding above using $\omega\ge g$ and below on a fixed small ball with $\omega\le g+\epsilon$. These are outside Wilson theory. This excludes using even a fourth-power upper as an exponential test on the strength of the oscillator comparison alone.

## Parallel questions on the same contract

* For the full pressure retain [FR62 (7)](force62.md) and [CI62 (3)](circle62.md). The code comparison in FL64 §4 rules out controlling the whole integral just by smooth bounded per-link scores and its initial interval in that larger class. The actual change of posterior in FL64 (9) is unpriced. Use this route for information on the whole trace or for the distinct volume-first conclusion of FR62.
* [OA64 (1), (5)](outside64.md) control actual signed sums, including prescribed splitting and rejoining with subtraction for broken branches. [BX64 (1)](boxes64.md) permits full spatial interactions and sums the locations in the spatial-limit-first order. Take one grouping at a time. The complement includes every spatially extensive temporal support at every time. The two-copy contraction uses a uniform crossing lower on typical small graphs. It deteriorates with their size. Applying an absolute ratio separately at each full crossing gives no uniform exponential estimate. For a new attempt keep the signs of the determinants when integrating a spatial subregion in OA64 (4).
* [VE64](vertex64.md) gives a different route to the all-swap input of [MA63](match63.md) with an exact finite-range inverse at fixed alphabet. The midpoint proof specifies the normal direction. It leaves the old MA54 inverse unaudited. The resulting law is selected with volume first at each alphabet. Equality with a thermal limit of DE64 or with any other prescription is unknown. In particular combining separate existence statements would not give matched fields.

## Sources and verification

Started at 72bfea1c6181f50f7460b160146fe87e6921645e. The rules and source search used main at 8b11ae2bb95e641494fe75ed83d108ee712fa3a9. The existing [research record](../README.md) and [round 62](sources62.md) supply the earlier search trail. The separate [construction PR](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10132) was sampled at 8bfb62294d0390f4e27643e2f39293a43fee63fb for possible inputs. No construction or bulk entropy premise from it is used. A broad local search of the partial clone stopped on a missing-object network timeout. Default-branch code searches for “Wilson diagonal reflection positivity”, “Wilson symplectic vertex spins”, “Wilson doubling defect”, “Wilson pressure corridors” and “Wilson pin force” returned no matching files. The open PR searches included consolidation records and references to other targets. No matching proof was identified. No completeness or priority inference.

Literature screening covered reflection positivity, conditional scores and strong-coupling thermal pressure. [Langelage, Münster and Philipsen](https://arxiv.org/abs/0805.1163) study the strong-coupling series. The signed estimates above concern restricted supports at unrestricted positive coupling. The reflection and infinite-conditioning references are linked in VE64 and DE64. No external rate is assumed.

Each note links its standard-library Python control and uppercase log. Run the five scripts directly with Python 3.12 and assertions, low priority, one numeric job and one BLAS thread. The historical replay inventory predates these rounds. FL64 retains both two-state controls after a wrong-index perturbation on the first 12-row chain changed the answer by only $4.14\cdot10^{-9}$, below the initial $10^{-8}$ discrimination threshold. The second example distinguishes it. OA64's coupled negative control changes 42 of 256 comparisons. These computations test particular identities and failures. The analytic uniformities, density arguments, phase selection and scaling need independent review.
