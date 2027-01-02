# 26 December 2026 · Mathematics for the Yang–Mills gap

**Expert prompt · imagined for David Brydges, my wording, no endorsement.** Build a dated census and work backwards from the first inequality a new method would have to prove. Keyword alerts miss transferable arguments, citation rankings lag, and even a full reading list can hide a fatal loss in scale. For each finalist recover the hypotheses and the proof move, give a calculation a reader can repeat, then try to break the transfer on the smallest honest model. Publish the missing-source ledger too.

**ARGUED · Question first.** Keep the four-dimensional existence and gap target. “An upper bound on the measure” alone leaves the normalization, observable class and order of limits open. Ask which *positive spectral measure* a proposed bound controls, with which constants in physical units, and which nonzero, interacting field survives the same limit. A cutoff estimate can be valuable without settling any of these three questions. Start with SU(2) to exploit the existing tests. Demand a separate argument for other groups.

**CHECKED · Scope.** This is a Saturday scan. [arXiv's schedule](https://info.arxiv.org/help/availability.html#announcement-schedule) has no Saturday announcement. The public [mathematics](https://arxiv.org/list/math/new) and [lattice](https://arxiv.org/list/hep-lat/new) pages still show Friday 25 December. I separate Friday's screen and the Saturday queue, using the displayed date on [Hexagon](https://hexagonmath.org/search) and UTC on repositories. No paid resource or new account is needed. A complete attribution census would require positive disclosures and indexing that the public sources do not supply. I used publication metadata only for the cryptography repository and excluded cryptanalytic work from analysis and routing.

**Key.** PROVED indicates a proof supplied in the named paper for the stated result. CITED indicates a claim or dependency. CHECKED means my source inspection or hand argument, conditional where stated. ARGUED marks proposed applications. I did not run Lean or a proof job. No new machine certificate, human review or solution of the gap is claimed.

## Decision

**CHECKED · Best result for the team.** For a common symmetric array of positive transfer traces I get $p_s\le1/16\Rightarrow p_{256s}<1/100$ at even $s\ge1024$. Section 10 adapts [Ursachi's two-level comparison](https://doi.org/10.5281/zenodo.25653821) by bringing the short time back to half the long side. Section 6 turns this into a sufficient target of $1/32$ nats of mutual information between two full slices. These are hand implications. **I found no proof of the input for the actual physical-scale Wilson law.**

**ARGUED · Two experiments.** Try the full two-slice affinity first for the physical test. At the order-one crossover try the *logarithmic derivative of the ratio of two partition functions*. A nearby zero is expensive only through the poles left after taking this difference. Count distinct poles with their distance from a short real segment. Even a zero with very large multiplicity contributes only one pole location. The stronger version in §1 allows a count $O(N^{1-\epsilon})$ for fixed $\epsilon>0$ under its stated geometric hypotheses. This second experiment only propagates coldness across compact intervals.

**CITED.** [Jaffe and Witten, §§3–4, including the footnote on p. 6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) ask for a theory with strong axiomatic properties for each compact simple group, with a positive, finite lower edge of the positive spectrum. Fix units and a vacuum representation and identify the joint renormalized local gauge-invariant fields, including short-distance behavior. A massless sector invisible to a single field remains a problem. A threshold need not be an eigenvalue.

**CHECKED.** In a reconstructed theory a common rate $m>0$ for $\langle f,e^{-tH}f\rangle\le C_f e^{-mt}$ on a total set off the vacuum excludes all spectral weight in $(0,m)$. For $s<m$, weight in $(0,s]$ would contribute at least that weight times $e^{-st}$ along any unbounded sequence. Use density for the projection. Nonzero weight somewhere in $(0,\infty)$ still needs a witness. Conversely $N$ states of mass $m$ cost $Ne^{-tm}$ in a thermal trace. A lower edge alone gives no uniform bound on this cost.

### Which lattice test

**CITED.** For periodic SU(2) with Haar probability on links and Wilson weight $\exp[-\beta\sum_p(1-\operatorname{ReTr}U_p/2)]$, put
$$
 D_n=16\log Z(n^4)-\log Z((2n)^4),\qquad
 p_n=2\log Z(n\times(2n)^3)-\log Z((2n)^4).
$$
Here $D_n$ is the brief's $\Phi_2$, $p_n$ its $h$. The latter equals minus the log purity of $T^n/\operatorname{Tr}T^n$ on the spatial cube of side $2n$, with every multiplicity. On the Sussman–Alpöge family first fix common admissible data and $g_0$, then an integer physical side $r\ge1$. Seek $p_{rL^k}\le 1/100$ at the prescribed $\beta_k=\mathrm{betaAt}(L,M,k,g_0)$ for infinitely many $k$. The $D$ test is equivalent up to a fixed side enlargement. A sufficient pair uses the neutral excited trace $\le1/2$ and average electric twist ratio $\ge3/4$ at the same $u\ge3$, $16u\le n$. October's one-phase neutral test and November's cube and link tests have their own hypotheses. See `committee-Y/BRIEF-2483.txt` L16–37 and `library/cmtey-crux-fable-check.md` §§8.2–8.3.

**CITED.** The current [lane record](#record) matters more than a fresh bare-coupling increment. The signed rooted Kotecký–Preiss endpoint is $|\beta|\le0.816009490$ on even four-tori of minimum period 26. Transfer out of the forest gauge and entry into the very small effective-action class require care. The weak threshold $y_F>2^{2800}$ is existential. No seed in between is on file. Worst-exterior contraction, pointwise curvature and separate thermodynamic bounds repeatedly lose control. Constant link translations pay transverse area. The pure-electric reduction needs a product of endpoint characters after the final conjugation integral. Even that corner has at least $24n^3$ elementary-square placements, defeating the claimed side proportional to $\beta$. The exact derivative $p'_n=96n^4(\bar u_A-\bar u_B)$ uses mean normalized plaquette traces in the two respective boxes. Bounding their separate means misses a cancellation at order $n^{-4}$.

**CITED.** The 25 December roadmap gives a better intermediate question. Call a coupling cold when some box has $p_n\le1/46$. This threshold serves a different implication from the original $1/100$. On a compact interval starting cold, try to continue coldness. At large coupling one still needs the correct scale. For instance row 2646, Theorem 5, assumes $|p_n'|\le\kappa(\beta)p_n\log(1/p_n)$ for every box with $p_n\le p_0\le1/46$, locally bounded measurable $\kappa$, from a cold $\beta_0$ onward. Its continuum conclusion requires $\liminf_{\beta\to\infty}\beta^{-1}\int_{\beta_0}^\beta\kappa<9\pi^2/22$ and the one-coupling construction inputs, including the extra two-cutoff comparison. A compact crossover result by itself cannot meet that last requirement. An emergent photon remains a serious control. The December 22–23 scans already explored signed forecasts, noisy comparisons and multiplicities. The question here is how to continue a *small finite-size difference* through a region with complex zeros.

## 1 · How close can the zeros come?

[Reperta Laboratory and Jehu Lara, Hexagon 2612.08259v1, pp. 1–3](https://hexagonmath.org/2612.08259v1) · [library entry](tools/fisher-distance.md)

**PROVED · The paper's finite-volume comparison.** Put independent spins of a common probability law on a periodic $d$-cube. Sum translates of bounded real interactions of coordinate extent at most $r\ge1$, with sum of sup norms per site $A$. Write $Z_n(z)=E\exp(zH_n)$, $n>r$. Delete the zeros of $Z_nZ_{2n}$ from $|z|<R$. Measure the distance $d_n$ from 0 to $0<\beta<R$ in the complete curvature $-1$ metric there. For $m=\lceil n/r\rceil$, $\rho=\tanh(d_n/2)$,
$$
 |2^d\log Z_n(\beta)-\log Z_{2n}(\beta)|
 \le 2^{d+2}ARn^d\,\rho^m/(1-\rho).
$$
The short expansion sees only connected cumulants. Below order $n/r$ their supports lift without winding, so the two extensive terms cancel. Pull the two logarithms to the unit disk by a universal covering based at 0. Their real parts have volume upper bounds. Carathéodory bounds each coefficient, the zero of order $m$ survives composition, and summing the tail gives the display. Only the real part is needed at the other end. Changing the path can change a logarithm by an imaginary period without affecting the estimate.

**CITED · Credit and calibration.** The Wilson version is earlier, [Bhattacharjee et al., v4, Theorem 39](https://doi.org/10.20944/preprints202611.1282.v4), as the paper acknowledges. The paper's distinctive result is a planar Ising calculation. At radius 2 the claimed distances are $\log n+O(1)$ at criticality and $2\log n+O_\beta(1)$ beyond it. Its proof needs a uniform bound on the largest hole along the Fisher circle, far stronger than weak convergence of zero counts. I use only Theorem 1 and the sector test, not that uniform bound.

**CHECKED · Use it backwards.** A defect bounded away from zero forces $d_n\ge\log n-\log\log n-O(1)$, since $1-\rho\ge e^{-d_n}$. In the paper's Corollary 5 the terminal zero-free sector about the incoming real ray has half-angle $\phi$, outer radius fixed and inner radius $Kn^{-y}$. Require a zero-free cap of comparable thickness around the last $3Kn^{-y}$ of the segment, and fixed clearance before the sector. Taking logs turns the sector into a strip of width $2\phi$. The cost is at most $\pi y\log n/(2\phi)+O(1)$. Thus a persistent defect forces $\phi\le\pi y/2$. A pointwise nearest-zero estimate misses this angular information. For the Wilson action, treat the outgoing links at each site as one spin. Then $r=1$, $A\le12$ in four dimensions. A real approach from the left with a zero-free half-sector alone cannot contradict $y\ge1$. This is a fast test before undertaking an angular estimate.

### A transfer that tolerates poles

**CHECKED · Conditional hand calculation for this scan.** The nearest-zero criterion can be weakened in two ways on a *fixed compact* real interval. Carry a power of smallness, and clear poles of a derivative. Here are sufficient assumptions and their price. This is my application, not a result attributed to Lara. Treat the lattice doubling input as CITED, with no new numerical proof dependency.

1. On the real axis use $0\le p_n\le D_n$ and $D_{2n}\le C D_n^2$ whenever $D_n\le d_*$, for fixed $C,d_*>0$. These follow at small defect from symmetry and positive transfer. See the 24 December snapshot of row 2641, Appendix A, A1–A3 and (E2). In particular one can start with an interval to the left of $b>0$ where the defect is uniformly small at one common even size and $C D_n<1$ with slack. A cold starting point supplies such an interval after enlargement and continuity, using (E1). Equivalently start in a small high-temperature interval.
2. Use geometrically increasing sizes $N_j=4^j n_0$. At step $j\ge1$ write $N=N_j$. Suppose nonincreasing radii $0<r_j\le1$ have divergent sum, $r_j\ge N^{-5}$ eventually, and fit in the initial left interval for all sufficiently late steps. A fixed smaller cap on radii is harmless for the bounded-count version below. The start may be delayed along the same progression. For clarity take $r_j$ no larger than the initial interval length. Choose fixed $\tau\in(0,1)$ so $q=(4/\pi)\arctan\sqrt\tau<1/2$.
3. For the real centers $x$ used below, write $w=(z-x)/r_j$. Let $P$ be the **distinct** poles in $|w|<2$ of
$$
 g(w)=\frac{d}{dw}\log\frac{Z_N(x+r_jw)^{16}}{Z_{2N}(x+r_jw)} .
$$
With $B(w)=\prod_{a\in P}(w-a)/4$, ask for
$$
 \sup_{0\le t\le\tau}\log |B(t)|^{-1}\le K\log N. \tag{P}
$$
A uniform version for $x\in[b,b_1]$ suffices. A zero of orders $m,m'$ gives residue $16m-m'$. Matching orders in this ratio delete the pole. Any nonzero residue costs a single factor.

**Conclusion under these assumptions.** Every point of $[b,b_1]$ is cold. An easy sufficient version of (P) is a bounded number of distinct unmatched zeros in each stated disk, independent of size, even if they have large multiplicity. Indeed for real $u$, $Z_M(u+iv)/Z_M(u)$ is the expectation of a phase with action range at most $12 M^4$. If $12M^4|v|<\pi$ all phases lie in an open semicircle. Thus the imaginary distance of any zero of either factor is $\gtrsim N^{-4}$, and rescaling with $r_j\le1$ only helps. A bounded number of factors loses just a fixed power of $N$ along the real segment.

**CHECKED · Complex bound without a lower bound on $Z$.** For either factor $f(w)=Z_M(x+r_jw)$, $M=N,2N$, on $|w|\le4$ one has $\log |f|\le C_0N^4$ and $\log f(0)\ge-C_0N^4$, uniformly for centers in the compact interval. Jensen on an outer circle gives $O(N^4)$ zeros with multiplicity in $|w|\le3$. Choose a radius in $(5/2,3)$ missing all zeros and divide out the disk Blaschke factors inside it. The logarithm of the quotient has real part still bounded above by $C_0N^4$ by the maximum principle, and at 0 bounded below by $-C_0N^4$. Its derivative is $O(N^4)$ on $|w|\le1$ by the positive-real-part estimate. Each removed factor contributes $1/(w-a)$ plus a uniformly bounded analytic term there. Combine the two expansions **before** estimating. Poles with $|a|\ge2$ are harmless, those inside cancel or are cleared by $B$, and $|B|\le1$ there on the unit disk. Summing absolute multiplicities now gives
$$
 \sup_{|w|\le1}|B(w)g(w)|\lesssim N^4. \tag{1}
$$
The use of log derivatives is essential here. Bounding the original ratio after clearing its poles can cost an exponential in the volume.

**CHECKED · Real input and price of continuation.** Maintain $D_{N/4}\le (N/4)^{-A}$ on the whole interval already crossed, including the initial left interval. This can be initialized for *any fixed* $A$ since repeated squaring beats powers. Two doublings give $0\le D_N\lesssim_A N^{-4A}$ on the old interval. On $[-1,0]$ in $w$, the second derivative of $D_N$ is $O(N^8)$ by the action variance bound. Take a one-sided difference of length $N^{-2A-4}$ toward the longer side of the slit. The quotient error and Taylor error each cost $O_A(N^{4-2A})$. Thus $|Bg|\lesssim_A N^{4-2A}$ on the slit.

The harmonic measure of the outer circle in the unit disk cut along $[-1,0]$, seen at $t\in(0,1)$, is $(4/\pi)\arctan\sqrt t$. The square root maps to the right half disk, then $(1+i\sqrt w)/(1-i\sqrt w)$ maps to a quadrant. Its argument is zero on the diameter and $\pi/2$ on the semicircle. Apply the two-constants theorem to $\log |Bg|$ using (1). At $0\le t\le\tau$ division by $B$ gives
$$
 |g(t)|\lesssim_A N^{4+K-2A(1-q)} .
$$
Choose $A$ so $A(1-2q)>4+K$. Integration from 0 now gives $D_N\le N^{-A}$ on the new piece for large $N$, since its initial value is $O_A(N^{-4A})$. Old points keep the same bound. Advance $x$ by $\tau r_j$ and repeat. The previous slit always fits because the *entire* crossed interval was retained. Divergence of $\sum r_j$ reaches $b_1$ in finitely many steps. No estimate on the number of steps uniform in $b_1$ was used.

**CHECKED · What changed.** Row 2646, Theorem 6, uses fixed clearance. Row 2648, §3.2, propagates a fixed small threshold by a size jump of order $\log n$ in the ratio of sizes, under the sufficient condition $\sum_k\varphi(c k\log k)=\infty$ for all sufficiently large $c$. Here $r_j=\varphi(\log N_j)$ need only be nonsummable along a geometric progression, and (P) admits some poles. For instance $\varphi(u)=1/(u\log u)$ at large $u$ works here while the earlier series converges. This separates the sufficient *profiles*. It does not exhibit a Wilson example realizing one profile and excluding the other. The proof also works with no poles by setting $B=1$.

**ARGUED · What would kill it.** Try the real centers $x_j=b+\tau\sum_{i<j}r_i$ from a sufficiently late starting index, up to the final step, and first count poles for $r_j$ of order $1/(j\log j)$. For that schedule $\gg\log N$ distinct unmatched zeros in one disk along a subsequence already destroy (P) for every fixed $K$, since every factor there is bounded away from 1 on the target segment. A positive density of zeros along a Fisher curve is quite different from an isolated outlier. A first-order two-phase approximation $1+\exp(cN^4(z-x_*))$ gives a vertical train spaced at order $N^{-4}$, with the two sizes' odd half-periods disjoint. That fails decisively at $x_*$. An emergent photon with a finite cold-to-warm transition would also have to defeat the hypotheses. **No Wilson pole budget is known here.** The semicircle bound permits order $N^4$ poles by the elementary counting estimate. Nor does a compact-interval continuation control the physical size at large $\beta$.

### Stronger version · a growing number of poles

**CHECKED · Prefer this version for an experiment.** The power calculation makes the losses visible but uses less smallness than the real doubling gives. Fix $0\le\sigma<s<1$. Take a *fixed* dyadic factor $M$ so large that
$$
 \tfrac12(1-q)M^{1-s}>1 .
$$
Use $N_j=M^j n_0$ in the same setup and replace (P) by
$$
 \sup_{0\le t\le\tau}\log|B(t)|^{-1}=O(N^\sigma). \tag{P'}
$$
The radii must have divergent sum on these sizes. A nonincreasing nonsummable sequence on all dyadic sizes still has divergent sum on every fixed-stride subsequence by grouping into blocks.

Carry $D_{N/M}\le\exp[-(N/M)^s]$ on the whole old interval. The initial exponential in size supplies this for any $s<1$. After $\log_2 M$ doublings the bound is $C^{M-1}\exp[-M^{1-s}N^s]$ for $C\ge1$. The one-sided difference now has step $N^{-4}\exp[-M^{1-s}N^s/2]$ in the rescaled variable. On the slit,
$$
 \log|Bg|\le O_M(1)+4\log N-\tfrac12 M^{1-s}N^s .
$$
The outer circle still costs $4\log N+O(1)$. Propagating and dividing gives
$$
 \log |g(t)|\le -\tfrac12(1-q)M^{1-s}N^s+O(N^\sigma+\log N).
$$
There is strict slack over $-N^s$ to integrate across the new piece. This closes the induction. The imaginary clearance from positivity now shows that **$O(N^\eta)$ distinct unmatched zeros per disk for any fixed $\eta<1$ suffice**. Choose $\eta<\sigma<s<1$ to absorb the logarithm. The lower floor on $r_j$ in the first formulation was unnecessary because the derivative is taken in $w$. It may be dropped in both versions.

**ARGUED · First unmet estimate.** For a fixed compact interval beginning inside a cold region, bound the distinct zeros with unequal weighted multiplicities in disks of radius $2/(\log N\log\log N)$ about the real centers encountered, by $O(N^{1-\epsilon})$ for some $\epsilon>0$. A convenient stronger test uses all centers and dyadic sizes. A family with order $N$ such points in the inner disk at the required centers kills (P′), even at fixed scaled distance from the real axis. Arbitrary close pairs need not cancel exactly. This sufficient condition could still be far too strong. Nothing in the proof obtains the zero count from SU(2), proves a slope bound, or selects a favorable family of physical cutoffs. The argument is conditional analysis for review, with no claim of priority beyond the comparison with the stated lane methods.

## 2 · Keep the signed remainder of the two cubes

[Rivero project, 26 December, §§2–4](https://github.com/arivero/ym-gap/blob/f22d2270e150788236c7bc8b822091e933574414/notes/cube-zeros.md) · [library entry](tools/blaschke-remainder.md)

**PROVED · Analytic part of the note.** Set $\beta(z)=-b\log(1-z)$ for $b>0$. For a cube of side $l$ the Wilson factor $F_l=Z_l\circ\beta$ has $F_l(0)=1$, $\log|F_l|\le A_l=12l^4 b\log 2$ on the unit disk. Take $0<t<r<1$. For each zero $\zeta$ inside radius $r$, counted with multiplicity, subtract the real Taylor polynomial of its disk Blaschke factor's log through degree $k$. What remains is
$$
 H_k(t/\zeta)-H_k(t\bar\zeta/r^2),\qquad
 H_k(v)=\log|1-v|+\operatorname{Re}\sum_{j=1}^k v^j/j .
$$
Sum this to get $B_l$ (different notation from the pole product above). Removing these factors leaves an analytic logarithm. Its real part is bounded above by $A_l$ and its value at zero is real nonnegative. The same coefficient argument as in §1 bounds its tail by $2 A_l (t/r)^{k+1}/(1-t/r)$. Thus the full two-cube Taylor polynomial plus $16B_n-B_{2n}$ has error at most $64 A_n(t/r)^{k+1}/(1-t/r)$. No series evaluation outside its convergence disk is involved.

**CITED.** The note uses SU(3), side $n\ge5$ and a leading neutral tube at order $4n$. It explicitly leaves the signed sum open. Its independent-ring illustration reports very large absolute totals, even with conjugate pairs grouped. I did not rerun its numerics. Its conditional nontriviality argument cautions against wiping out every zero on a fixed *physical* box.

**CHECKED · A Wilson SU(2) version requiring no tube coefficient.** Use $k=n-1$ by the extent-one cancellation of §1. For a trajectory $\beta_n=O(\log n)>0$ set $t=1-c\log n/n$, $r=1-\log n/n$, $b=\beta_n/\log(n/(c\log n))$, with fixed $c>6$ and $n$ sufficiently large. Then $b=O(1)$ and $(t/r)^n\le n^{-(c-1)}$. The whole residual analytic error is $O(n^{6-c}/\log n)$. The signed zero sum therefore approximates $D_n$ with vanishing absolute error, even if a leading-order expansion of the individual cubes would be useless. Strict slack below $1/100$ along the prescribed sequence would suffice for the older target. No bound on this signed sum follows. The coarser truncation changes the zero weights and the region. Applying the SU(3) tube coefficient here would be unjustified.

**ARGUED · Quick stop.** Group zeros by contours shared between volumes and test the *difference* $16F'_n/F_n-F'_{2n}/F_{2n}$. For a contour avoiding 0, $t$ and the reflected singularities, a chosen analytic branch of the weight gives a residue test on each simply connected group. If the group winds around the singularities use separate local branches or the real formula above. Stop an absolute-value majorant as soon as its own cost exceeds the allowed defect. Test the control rings in the note first. A failure of this majorant does not rule out a small signed result. In §1 multiplicities enter only the polynomial prefactor after clearing poles, whereas here each residue matters.

## 3 · Keep the directions in which a spin can actually move

[Dave Goel, 2D $O(N)$, §2 and the appendix on the smooth cone envelope](https://github.com/david44hello/paper_polyakov_mass_gap_2d_on_models/blob/0bd4a9c690d56b69cafa63c6242173bb63b43d36/paper/polyakov_mass_gap_2d_on_models_v1.tex) · [library entry](tools/tangent-envelope.md)

**CITED.** The manuscript claims the exponential scale $-\log m_\sigma/\beta\to 2\pi/(N-2)$ in each fixed nontrivial symmetry charge for $N\ge4$ on the sphere and projective space, under its positivity and stationarity hypotheses. This is a fresh AI-assisted preprint. I read the cone argument. I did not verify the full renormalization group or the asserted mass law.

**PROVED · The reusable lemma.** Give $\mathfrak{so}(N)$ the inner product $-\operatorname{tr}(AB)/2$. An infinitesimal rotation costs $|As|^2$ on a spin $s$, hence zero if it fixes $s$. For $\Sigma\ge0$, $\operatorname{tr}\Sigma=1$, write $P_\Sigma(A,B)=\operatorname{tr}(A^T\Sigma B)$. This is an average of the tangent projections $P_{ss^T}$. In an eigenbasis of $\Sigma$ each rotation plane $ij$ has weight $\sigma_i+\sigma_j$. Demand a *single* $\Sigma$ with $H\preceq hP_\Sigma\otimes I_2$ for a cell stiffness $H$. For $W=\sum_r |A_r\rangle\langle A_r|\ge0$ its support function at unit cost is $\|\sum_{r,\mu}-A_{r,\mu}^2\|_{\rm op}$. A scalar bound spends independently in every plane.

The difficult move is to select an envelope smoothly as the pins change. Maximize over positive matrices $W$ the pairing with $H$, less a log-sum-exp of the tangent tests and less $\operatorname{tr}(W\log W-W)$. The maximizer is interior by the entropy derivative. A small spherical cap near a maximizing spin controls the smoothing error. The stationarity equation is $\log W=H-hP_{\Sigma_*}\otimes I_2$ with $\Sigma_*$ the tilted spin second moment. An upper bound on $W$ then leaves only constant additive stiffness, absorbed by mixing in $I/N$. The derivative of the tilted mean is a positive covariance. This controls the implicit differentiation even when $H$ has large negative eigenvalues.

**CHECKED · A sanity check and a failure.** For $N=4$, a test using planes 12 and 34 once each has support 1, against scalar trace cost 2. This is worth keeping if both left and right rotations survive. But on a single SU(2) link acted on solely by left multiplication, $A^*A$ for a pure imaginary quaternion is scalar. Thus $|As|^2=|A|^2$ for *every* unit quaternion. No gain survives that restriction. For two ends the quadratic form is $|X-\operatorname{Ad}_U Y|^2$. Averaging Haar on a free link kills the cross term. **ARGUED.** Work on the pinned boundary of a cell, with relative frames transported around a loop. Test whether gauge projection and averaging still leave a nonscalar mixed block. If they do not, the cone gives no new screening. Even a gain there owes a variance lower bound in four dimensions. The geometric selection lemma cannot supply the two-dimensional logarithmic shell factor.

## 4 · Predict from a boundary after discarding its fine coordinates

[Dave Goel, quartic field in three dimensions, §4, proof of the prediction proposition](https://mathpreprints.org/BKLBZ.GBSDP/) · [library entry](tools/noisy-boundary-fibres.md)

**PROVED · A finite-dimensional step.** Let $X$ be boundary data, $f(X)$ an interior prediction and $Y=X+k^{-1/2}G$ in orthonormal coordinates. For standard independent Gaussian $G$, the key identity is
$$
 -\nabla^2\log p_Y=kI-k^2\operatorname{Cov}(X\mid Y).
$$
Suppose $E\operatorname{Var}(f\mid Y)\le A/k$, $e(y)=E[f\mid Y=y]$ has gradient norm at most $B$, and the Hessian on $\ker\Pi$ is at least $ckI$ for an orthogonal projection $\Pi$. Conditional on $\Pi Y$, Brascamp–Lieb on the remaining affine space costs at most $B^2/(ck)$. Add the two variances. The same error $(A+B^2/c)/k$ is achievable with $\Pi X$ alone by averaging the predictor over fresh projected noise. Only the directions one wants to discard need positive curvature.

**CITED.** In the source, surface atoms of mass $m_s$ get noise variance $1/(km_s)$ in raw coordinates. Positive association, a covariance comparison and near-diagonal surface estimates make the high-frequency Hessian positive. Patch constants are retained. The result concerns bounded smooth interior cylinders away from a fixed surface at fixed physical volume. Joint weak convergence alone would not preserve the conditional law. The source adapts an earlier noisy-pins argument credited there.

**CHECKED · A Wilson test with no assumed ordering of spins.** On a bounded, gauge-invariant vector of loop readings in an orthonormalized surface basis, the Hessian condition is exactly
$$
 \sup_y\|(I-\Pi)\operatorname{Cov}(X\mid y)(I-\Pi)\|\le(1-c)/k .
$$
For Gaussian $X$ with an omitted eigenvalue $v$, its posterior eigenvalue is $v/(1+kv)$. Thus one needs $kv\le(1-c)/c$. An unresolved mode with fixed positive variance defeats a fixed projection as $k$ increases. More sharply, for a hidden binary sign $X=\pm a$ the posterior at $y=0$ has variance $a^2$. A rare ambiguous reading can defeat the uniform test. **ARGUED.** Try retaining that sign as an extra patch label. Price the sensitivity $k\operatorname{Cov}(f,X\mid y)$ separately. A per-cylinder predictor is useful for the November observation route only after bounding the aggregate error for both separated bands, with the required volume normalization. No FKG comparison for Wilson loops is supplied.

## 5 · Compare two partition functions by extending the same edge data

[Ruonan Li and Chuandong Xu, Hexagon 2612.08224v1, Theorems 2 and 5](https://hexagonmath.org/2612.08224v1) · [library entry](tools/edge-entropy-transport.md)

**PROVED.** On a finite graph with independent vertex references, fix compatible edge marginals. The least relative entropy of any joint extension is the cost of the entire table. Given a graph map, copy the edge table to its source. If a distribution of maps has vertex and edge loads at most $c$ and expected extension cost at most $c$ times the original for every table, then a weighted geometric mean of source partition functions dominates the target to power $c$, with geometrically matched potentials. The proof uses the target Gibbs law to supply the marginals and the entropy minimizers as source trial laws. All mean energy terms cancel. The slack is the unused entropy budget plus the trial laws' divergences from the source Gibbs laws. The striking uniformity step in the paper is that product inputs add log discrepancies, so convex separation can choose one distribution of maps before seeing the data.

**CHECKED · The universal version fails the first test.** Treat complete spatial slices as vertices. A time doubling is the covering $C_{2n}\to C_n$, $n\ge3$. An unconditional cost 2 would force $Z_{2n}\ge Z_n^2$, backwards for a nontrivial positive transfer operator. More explicitly take uniform letters on $m$ values and every neighboring pair equal and uniform. The only joint extension is a single common letter. The doubled entropy cost is $(2n-1)\log m$, above $2(n-1)\log m$ by $\log m$.

**CHECKED · A usable one-sided version.** For a finite strictly positive symmetric transfer, keep the actual short-cycle edge marginals and any compatible trial law $R$ on the long cycle with those marginals repeated. With product references $\mu^n,\mu^{2n}$ and Gibbs laws $P_n,P_{2n}$, direct subtraction gives
$$
 p_n=D_{\rm KL}(R\Vert\mu^{2n})-2D_{\rm KL}(P_n\Vert\mu^n)-D_{\rm KL}(R\Vert P_{2n}).
$$
This identity extends to positive bounded continuous kernels on compact slices with density and finite-entropy hypotheses. The gain is freedom to choose a coupling of paths rather than bounding two pressures separately.

**ARGUED · Reduce the first experiment to four spins of the transfer chain.** For even $n$, let $J$ be the joint law of the opposite slices. Choose any law $Q$ on four successive endpoints with all four circular pair marginals $J$. Fill the four half-intervals by independent exact bridges given their endpoints. The conditional relative entropies cancel against two copies of the short cycle. Thus
$$
 p_n\le D_{\rm KL}(Q\Vert J_{12}\otimes J_{34}).
$$
The expression is the mutual information between the two pairs. The diagonal example attains the cost $\log m$ and forces this trial to fail. A law that simply repeats the same continuous pair is singular. Try smooth couplings with prescribed *cross* marginals first. The next test prices one such construction.


**CHECKED · A computable sufficient condition.** Write $J=(1+u)m\otimes m$ with $m$ the common marginal, $u$ symmetric and centered separately in both arguments. If $u\ge-1/4$, use the density $1+u_{12}+u_{23}+u_{34}+u_{41}$ relative to $m^4$. It is nonnegative, has the four prescribed pair marginals and has squared deviation $4\|u\|_2^2$ by orthogonality. Thus $p_n\le 4\|u\|_2^2-2I(J)$ by $\log v\le v-1$. This is only a sufficient estimate. Even moderately rare endpoint pairs might have density close to zero. A cleaner bound dispenses with the pointwise hypothesis.

## 6 · A square root of a probability table bounds the whole trace

[Yan Ru Pei, Hexagon 2612.08048v1, Lemmas 3–5](https://hexagonmath.org/2612.08048v1) · [library entry](tools/cut-product-affinity.md)

**PROVED.** Use natural logs here. Given a finite probability table $J$, form $A_{xy}=\sqrt{J(x,y)}$ entry by entry. Then
$$
 a(J)=-2\log\|A\|_{\rm op}\le I(J).
$$
The singular vectors may be taken nonnegative, so the norm is the largest affinity to a product law. Jensen on the two marginals gives the displayed inequality. Now split each side into a visible exterior and blocks. Given the two exterior labels $\zeta$, suppose the remaining *pairs* of blocks are independent, with laws $J_i^\zeta$. Then
$$
 e^{-a(J)}\le E_\zeta\prod_i e^{-a(J_i^\zeta)} .
$$
Indeed each exterior block of the matrix is a scalar times a tensor product. Take its norm, then use Cauchy–Schwarz on the resulting scalar matrix, bounding its operator norm by its Frobenius norm. This upper bound on affinity gives a **lower** bound on shared information. It is particularly useful for finding too many weak but detectable correlations.

**CHECKED · The same table as §5.** For $K=T^{n/2}$ and the endpoint reference measure, the joint density of the two diametrically opposite slices is $J(x,y)=K(x,y)^2/\operatorname{Tr}T^n$ for a real symmetric nonnegative kernel. Thus $A=K/\sqrt{\operatorname{Tr}T^n}$ as an operator. The spectrum of $A^*A$ sums to one, its largest member is $\lambda=e^{-a(J)}$, and its squared sum is $e^{-p_n}$. Since $\lambda^2\le e^{-p_n}\le\lambda$,
$$
 a(J)\le p_n\le 2a(J)\le 2 I(J).
$$
The same proof works with integrals for a Hilbert–Schmidt kernel, using the product of actual marginals. In particular just $I(J)\le1/200$ would suffice, with no density floor. This is an identity for the full endpoint observation. A local reading only gives a possible obstruction, since pushing forward to two smaller tables can increase affinity. For instance one fair bit copied at both ends has $a=\log2$ but both constant readouts have $a=0$.

**CHECKED · A cheaper target after §10.** For *any* normalized slice densities $u,v$, it suffices at even $s\ge1024$ to have
$$
 \int\sqrt{J(x,y)u(x)v(y)}\,dx\,dy\ \ge\ e^{-1/64}.
$$
The integral is a trial value for $\|A\|$ and $p_s\le-4\log\|A\|$. The reference measures are those of the kernel. Start with the actual marginals or a variational vacuum density. This condition can handle rare labels much better than the information bound. On a diagonal table with weights $1-\delta$ and $\delta/m$ repeated $m$ times, $p_s\to-2\log(1-\delta)$ while $I$ grows as $\delta\log m$ at fixed small $\delta$. This example has a nonnegative diagonal transfer realization. It tests the information step alone.

**ARGUED.** Search for a lower bound above $1/100$ on the local table to kill a candidate box before trying to upper-bound its whole trace. Independent *exterior-conditioned pairs* are essential. Integrating out the temporal bridges can couple every spatial patch. Conditioning on a hidden parity of the two ends can create correlations even for independent bits. One cannot freely reveal the intervening gauge field and use the displayed block bound. The library's earlier slice-affinity method telescopes a different conditioning.

## 7 · Change of temperature without paying for the mean energy

[Yan Ru Pei, Hexagon 2612.08032v1, §5, Proposition 5.1](https://hexagonmath.org/2612.08032v1) · [library entry](tools/tilted-log-moments.md)

**PROVED.** For an exponential family with score $S$, partition log $F(t)$ and reference probability, if the moments exist on the convex hull of $t,t+h,t+\alpha h$, then
$$
 \log E_t\left(\frac{dP_{t+h}}{dP_t}\right)^\alpha
 = F(t+\alpha h)-\alpha F(t+h)+(\alpha-1)F(t).
$$
Writing both increments as integrals of $F'$ bounds the absolute value by $|\alpha h|\operatorname{osc}F'$ there. The mean energy drops out. Uniform control for $\alpha=2,-1$ controls both directions of change of measure by Cauchy–Schwarz. **CITED.** The source uses near-critical planar random clusters with $2<q<4$ and a log-odds step of order $1/(n^2\Delta(n))$, where $\Delta$ measures the wired versus free change for a central edge at criticality. The hard input is an integrated response estimate including the boundary. No such exponent is assumed here for Wilson theory.

**CHECKED.** For $\alpha=2$ combine twice the short-box log moment minus the long one. This is exactly $p_n(t+2h)-2p_n(t+h)+p_n(t)$. It has no predetermined sign. For $V$ independent fair signs at $t=0$ a single log moment is $V(\log\cosh(2h)-2\log\cosh h)=V(h^2+O(h^4))$. Double the volume and the desired difference vanishes identically. **ARGUED.** Reject any procedure that separately pays these two nonnegative costs at a fixed step. To use this for slow warming one needs a *signed* response comparison plus initial slope control. A second difference alone misses every affine function.

## 8 · Distinguish a reflecting surface from a bulk mass

[requirebuzz, Hexagon 2612.08341v1, §5](https://hexagonmath.org/2612.08341v1) · [library entry](tools/half-space-impedance.md)

**PROVED · Deterministic part.** Fourier transform parallel to a plane. For tangential momentum length $p>0$ and $a>0$, the normal operator on the line is
$$
 -\partial_z^2+p^2+\mathbf1_{z>0}\frac{2a^2}{(1+az)^2}.
$$
The right-decaying solution is $v=e^{-pz}(1+a/[p(1+az)])$ on the right. Substitution gives $-v'(0)/v(0)=p+a^2/(p+a)$. Matching the free left solution to this boundary logarithmic derivative gives, for $z,z'<0$,
$$
 G_p(z,z')=\frac{e^{-p|z-z'|}+R(p)e^{p(z+z')}}{2p},\qquad
 R(p)=-\frac{a^2}{2p^2+2ap+a^2}.
$$
**CITED.** The conditioned free field in the paper leads to this scattering problem in a scaling limit. The probabilistic construction is outside this calculation.

**CHECKED.** $R(0+)=-1$ even though the full operator before tangential transformation has bottom zero. Translate a smooth normalized wave packet of diameter $L$ into the free half-space. Its energy is $O(L^{-2})$. **ARGUED.** Run this control on any claim that a stiff flux boundary alone gaps a bulk photon. A soft transverse polarization supported far from the surface must also be priced. Perfect reflection is compatible with arbitrarily soft modes.

## 9 · Counting spectral lines with an unknown additive background

[Lin Tao, Hexagon 2612.08373v1, §§1–3](https://hexagonmath.org/2612.08373v1) · [library entry](tools/stieltjes-secants.md)

**PROVED.** Read $b+\int(t+x)^{-1}d\mu(x)$ at $r$ fixed distinct positive tags. Compare two positive atomic spectra in $[a,B]$, $0<a<B$, equal known total mass, at most $r$ nodes in their two lists together. Allow a different constant offset in each experiment. The offset difference and moment differences through degree $r-1$ are Lipschitz in the maximum data discrepancy, uniformly through collisions. Multiply their readout difference $G$ by the monic product $D$ of all $t+x$ factors, padding to $r$ by repeats. Then $DG=(b-b')D+N$, $\deg N\le r-2$ by the equal masses. The divided difference of order $r-1$ on the tags kills $N$ and sends $D$ to the sum of tags plus the sum of node positions, bounded below. Interpolate $N$ and compare coefficients at infinity. The hidden nodes occur in the proof of stability, so this is no prescription to divide noisy observations by unknown numbers.

**CHECKED.** With $K$ lines of weight at least $w_*$ separated by $\Delta$ against at most $K-1$ lines, take $2K-1$ tags. Square the monic polynomial vanishing at the rival nodes, padding by repeats to degree $K-1$ before squaring. Some true line is at least $\Delta/2$ from every rival. The difference in polynomial integrals is at least $w_*(\Delta/2)^{2K-2}$. Coefficients are uniformly bounded, which gives the noise scale from below. **CITED.** The paper also proves sharpness and exact aliases with fewer fixed tags.

**ARGUED.** Good for falsifying a small finite-line ansatz on energy windows with known mass. Kill an inference about the gap by moving weight $\epsilon$ from energy 1 to any $x>0$ as close to zero as desired. Every change is bounded by $\epsilon/\min t$. A positive lower bound on the starting support or on all detectable weights would assume part of what we seek. Neither a continuum nor a tower of small weights fits the finite-line premise.


## 10 · A larger target for the actual box

[Andrei Ursachi, Paper I, pp. 7–11 of the PDF in the 26 December bundle](https://zenodo.org/records/25653821/files/01_The_Yang_Mills_Mass_Gap.pdf?download=1) · [library entry](tools/binary-trace-secants.md)

**CITED.** This revision is especially useful. In the paper $Q(s)=1-e^{-p_s}$. Theorem 1 gives, for example, $s\log(\lambda_0/\lambda_1)\ge2.10$ for every spatial triple with sides at least $2s$ when $s\ge128$ and $Q(s)\le1/72$. It assumes a permutation-symmetric partition function with compatible positive transfer traces at all the lengths used. The theorem's excited-trace estimate is stated at times at least the **largest** spatial length. The brief needs time **half** that length. Also a bound on $\lambda_1$ alone cannot control multiplicities. Below I change the time schedule to reach exactly the requested aspect ratio. I did not use the table's numerical verification.

**PROVED · The paper's secant.** At time $L$ let $w_i=\lambda_i^L/Z(L,Y)$ and $F(t)=\log Z(t,Y)$. Put $b=t/L<1$, $\ell(y)=\log(1+e^{-y})$ and $d_b(y)=\ell(by)/b-\ell(y)$. Keep the inequality
$$
 F(t)/b-F(L)\le d_b(y),\qquad y>0. \tag{2}
$$
It says $\sum w_i^b\le m^b+(1-m)^b$ for $m=(1+e^{-y})^{-1}$. The maximum $M$ exceeds $1/2$ because $\sum w_i^b\ge M^{b-1}$. Merging all other atoms then gives $M\ge m$. No weight is in the open interval $(1-m,m)$. For $b<v<1$ the graph of $z^{(v-1)/(b-1)}$ is below its extended secant outside the interval with endpoints $m^{b-1},(1-m)^{b-1}$. Evaluate at $w_i^{b-1}$, weight by $w_i$ and sum over positive entries. The secant slope is positive. For $v>1$ the graph is convex decreasing and both inequalities reverse. Consequently
$$
 \sum w_i^v\ \begin{cases}
 \le m^v+(1-m)^v,&b<v<1,\\
 \ge m^v+(1-m)^v,&v>1 .
 \end{cases}
$$
One may raise $t$ at fixed $L,y$. Raising $L$ to $uL$ with $u>1$ at fixed $t$ allows $y$ to grow to $uy$. These are two different operations on the same trace.

### Returning to time one half

**CHECKED · Hand corollary for this scan.** Suppose the same strictly positive finite array $Z$ is symmetric in the four lengths and, for each fixed triple of even sides, is a sum $\sum_i\lambda_i^t$ with *one* nonnegative spectrum for all even $t\ge2$. Here finite means finite trace, allowing countably many terms. At the same action and normalization,
$$
 \boxed{\quad s\ge1024\text{ even},\quad p_s\le1/16
      \quad\Longrightarrow\quad p_{256s}<1/100.\quad} \tag{3}
$$
All lengths used are even. No interpolation of the partition function between lattice sizes is necessary.

Start with $L=2s$, all spatial sides $L$, and $t=s$. Set $A=6.84$, $c=0.01$ and maintain $y_L=A+cL/s$. Initially $d_{1/2}(6.86)>1/16$. Indeed $x=e^{-3.43}>0.0323$, and $2\log(1+x)-\log(1+x^2)$ is increasing for $x<1$ and at $0.0323$ is at least $2x-2x^2>1/16$. Raise $t$ to the schedule
$$
 t_L=\operatorname{round}_{2}\big(\max\{L/2,\ \min(0.56L,\ 0.56\cdot256s)\}\big),
 \qquad L=2s,2s+2,\dots,512s,
$$
where ties go up to the next even integer. This is nondecreasing. It lets the long period catch up with the chosen fraction before the final reading.

At each $L$ set $u=1+2/L$, $b=t_L/L$. Grow one spatial side from $L$ to $uL$. Reading that side as time at the shorter period gives $F_{\rm new}(t_L)\le uF(t_L)$ by the power-sum inequality. At the longer period symmetry gives $F_{\rm new}(L)=F(uL)$. These hold with any previously grown sides fixed. The new left side of (2) is therefore at most $u\ell(by)/b-\ell(uy)$. This is concave in $u$. On the ranges below $d_b$ is convex and decreasing in $y$. Comparison of the two tangents shows that reducing $y$ by $(u-1)C(b,y)$ suffices, where
$$
 C(b,y)=\frac{\ell(by)/b+y/(1+e^y)}
 {1/(1+e^{by})-1/(1+e^y)} .
$$
It suffices to have $3u C<A$ throughout the step. Then subtract $2A/[3(L+2)]$ for each spatial side. After the third, raise long time to $L+2$ and short time to $t_{L+2}$. The exponent becomes at least $u(y_L-2A/(L+2))=y_{L+2}$.

Here are reproducible bounds for every step. For $r=e^{-by}$ and $g=e^{-(1-b)y}$,
$$
 d_b''(y)=br/(1+r)^2-rg/(1+rg)^2>0,\qquad
 C\le\frac{(1+rg)(1+r/2)/b+(1+r)yg}{1-g}.
$$
The upper bound uses $(1+r)\log(1+r)/r\le1+r/2$, by integrating $(1+r)/(1+tr)$ on $[0,1]$. The sign of $d_b''$ follows from the ranges below. In both cases $yg$ decreases with $y$ at fixed $b$. The bounds allow the full subtraction before testing convexity.

| Stage | $b$ range | lower bound $Y$ on $y$ | $r<$ | $g<$ | $3u C<$ |
|---|---|---:|---:|---:|---:|
| $L\le256s$ | $[.559,.561]$ | 6.84 | .022 | .050 | 6.83 |
| $L>256s$ | $[.499,.561]$ | 9.39 | .010 | .017 | 6.66 |

For example the first bound is $3(1.001)[(1+.022\cdot.05)1.011/.559+1.022\cdot6.84\cdot.05]/.95<6.83$. The second uses the same expression with its own row and $yg\le9.39\cdot.017$. Here $u\le1+1/1024<1.001$ and the rounding error is at most $1/L$ in $b$. All exponential comparisons can be made with $\sum_{j=0}^{18}x^j/j!$ for $e^x$ on $[0,5]$, adding at most $(x^{19}/19!)/(1-x/20)$ for the upper bound. At $512s$, $t_L=256s$ exactly. Hence $p_{256s}\le d_{1/2}(11.96)<2e^{-5.98}<1/100$.

**ARGUED · Consequence.** On an admissible sequence with $s=rL^k$ even and tending to infinity, $1/16$ at infinitely many cutoffs would suffice by taking the *fixed* new side $256r$. For the full opposite-slice law in §6 this relaxes the information target to $I\le1/32$. The argument buys a larger constant, with no claim it has been reached. The fastest failure would be an observable whose two-slice affinity forces $p_s>1/16$ for the proposed seed, or a non-symmetric normalization that breaks the side exchange. This corollary is distinct from the library's two-dimensional coupled-purity recursion. It is a hand calculation pending independent review and formalization.


## 11 · Get a zero-count obstruction from real response data

[Yan Ru Pei, Fisher zeros, Lemma 4.1 and pp. 10–11](https://doi.org/10.5281/zenodo.25650021) · [library entry](tools/even-poisson-jensen.md)

**PROVED.** For entire $F$ normalized by $F(0)=1$, write $M(R)=\max_{|z|\le R}\log|F(z)|$ and $J(R)=\sum_{|a|\le R}\log(R/|a|)$ over zeros with multiplicities. Then $0\le J\le M$ and
$$
 [\log|F(r)|+\log|F(-r)|]/2\le J(R)+\tfrac{16}3(r/R)^2 M(R),\qquad 0<r\le R/2 .
$$
On the circle the mean of the log modulus is $J$. Its mean absolute value is at most $2M$. Removing Blaschke factors gives the harmonic majorant. Opposite points erase every odd Fourier coefficient in the Poisson formula. The surviving nonconstant series is bounded by $2(r/R)^2/(1-(r/R)^2)$. Use decreasing radii when the boundary hits zeros.

The point of the square is that if the left side grows like a scale function $B(r)$ and $M(R)\lesssim B(R)\lesssim (R/r)^\nu B(r)$ with $\nu<2$, then $r=R/T$ with $T$ large forces $J(R)\gtrsim B(R)$. To prevent one very close zero from paying everything, also require $M(\epsilon R)\ll B(R)$ with a small enough constant. Subtract $J(\epsilon R)$ and divide by $\log(1/\epsilon)$ to lower-bound the count. **CITED.** For planar random clusters, $2<q\le4$, the paper obtains a count comparable to the number of correlation areas, uniformly in perimeter identifications on a square, above a multiple of the first-zero scale. This depends on nontrivial real-axis estimates.

**CHECKED · Wilson diagnostic.** At center $x$ take $F(z)=E_x e^{-z(S-E_xS)}$. Then $M(R)$ is exactly the larger real endpoint log moment by positivity and convexity. An upper count in $R$ follows from $M(2R)/\log 2$. In particular a *centered* moment below $O(N^{1-\epsilon})$ in both boxes at twice the required counting radius would suffice for §1. But independent spins already cost order $N^4R^2$ there, even with no local zeros. The Gaussian $F(z)=e^{vz^2/2}$ saturates quadratic growth and has no zeros. **ARGUED.** Use the lower test to identify a phase competition. Then check simplicity and size matching separately. A high multiplicity count for one box is no refutation of (P′). The signed two-size ratio is meromorphic, so the positive majorant cannot be applied to it as written.

## 12 · A retained observation can cost a factorial

[Yoshihiro Takada, Theorems 1.1–1.2 and §4](https://doi.org/10.5281/zenodo.25655678) · [library entry](tools/omitted-star-cost.md)

**CITED.** On the infinite four-dimensional SU(3) lattice at any fixed $\beta>0$, take a gauge-invariant site-reflection-symmetric, reflection-positive Wilson Gibbs measure. Remove the six spatial spokes and outgoing temporal link at every time at roots with mutual spatial graph distance at least four. The paper asserts density in the physical Hilbert space from the remaining links in four consecutive slices. This is a statement about the reflected quotient. It gives neither a stable inverse on path space nor a reconstruction of sampled links.

**PROVED · Cost in Theorem 1.2.** At $k$ removed roots choose $m=1,2,3$ disjoint-spoke squares per root. Use the product $X$ of their degree-$n$ symmetric-power characters, divide by the product $V$ of the $12k$ time-zero spatial face weights, and normalize $f=X/V$ to unit norm. For path error measured in the physical space by $\|[g]-[f]\|\le\epsilon<1$, even the whole retained future costs
$$
 \|g\|_{L^2(\mu)}\ge (1-\epsilon)e^{-12\beta k}
       \left(\frac{n!}{2(3\beta/4)^n}\right)^{2mk}.
$$
Condition on everything except those stars at zero and their adjacent root time links. Division cancels the spatial factors in the numerator. For each used spoke the two remaining time faces give $e^{-2\beta+t}$ with $-\beta\le t\le2\beta$. Chebyshev interpolation of degree $n-1$ costs at most $2(3\beta/4)^n/n!$ in sup error. Every lower-degree term disappears under character orthogonality. Only the product of all the remainders survives. Center averaging and Jensen bound the normalizing integrals. Cauchy–Schwarz against the time-zero state turns weak visibility into a norm lower bound.

**CHECKED · SU(2) transfer of the obstruction.** Use the same geometry and $\chi_n$ of spin $n/2$. Each spoke appears in two time factors with $t\in[-2\beta,2\beta]$. The monic product at the $n$ Chebyshev nodes now has sup norm $2\beta^n$. The derivative of order $n$ of the exponential is at most 1 there. A degree below $n$ in entries of the defining representation and its dual cannot contain spin $n/2$. The disjoint square pairs can be $(+1,+2),(-1,+3),(-2,-3)$. Product Haar on the hidden links gives $\int |X|^2=1$. Both this tilted Haar law and ordinary Haar are invariant under a center sign on any spoke. Each touching plaquette hence has mean normalized trace zero. With $W$ the $12k$ time weights, $Z_*=\int VW\ge e^{-24\beta k}$ and $\int |X|^2W/V\ge1$ by Jensen. Thus the conditional first moment of $X/V$ divided by its conditional root second moment is at most $e^{12\beta k}(2\beta^n/n!)^{2mk}$. Square, integrate and pair as above. The display holds for SU(2) with $3\beta/4$ replaced by $\beta$. This does **not** transfer the density proof.

**ARGUED.** A uniform bounded-cost inverse on *all* unit states fails for these observations. Test a low-energy inverse separately by projecting this family and measuring how much norm remains. If it all goes to high energies the example does not obstruct the low-energy test. A common decay exponent with arbitrarily large vector-dependent prefactors on a dense family can still imply a gap, as in the opening spectral argument.

## 13 · A slow gauge-invariant observable in a fast-looking stack

[Alexander Ross Cohen, registered Saturday, dated Friday, §8.2, Lemma 8.2 and Proposition 8.3(a)](https://doi.org/10.5281/zenodo.25644014) · [library entry](tools/axial-walk-test.md)

**CITED.** This manuscript concerns the reversible link Langevin generator. Its convention is $\exp(2b\operatorname{Tr}U_p)$ on each face, so $\beta_W=4b$ up to the constant normalization. Its Theorem 2 claims a uniform lower bound in arbitrary free boxes with arbitrarily strong couplings in two **disjoint** coordinate pairs $(12),(34)$ and all transverse couplings sufficiently small. The manuscript reports AI authorship and AI checks. I did not verify the all-box lower bound. Periodic planes and strong orientations with a common direction are explicit warnings.

**PROVED · The countertest.** On a free three-dimensional box take $b_{13}=0$ with $b_{12},b_{23}>0$. Fix the direction-2 links to identity. Each transverse link becomes an independent stationary walk along 2, starting Haar, with central increment density proportional to $e^{2b\operatorname{Tr}X}$. The mean increment is $c_2(b)I$, $c_2=I_2(4b)/I_1(4b)$. The trace of a translated 13-square has mean zero and variance one by Haar. Two such traces $d$ steps apart have covariance $\kappa^{2d}$, $\kappa=c_2(b_{12})c_2(b_{23})$, by conditioning the four walks. Average that trace over $L+1$ levels. Its variance is at least $\kappa^{2L}$. The original traces use disjoint links, and the mean squared gradient per link is $3/4$ in the paper's metric. With the factor $1/2$ in the form the energy is $3/[2(L+1)]$. Thus the gap is at most $3\kappa^{-2L}/[2(L+1)]$. Using the cited $c_2(b)\ge e^{-1/(2b)}$ and Jensen at mean separation $L(L+2)/(3(L+1))$ improves this to $4.1/(L+1)$ when both couplings are at least $L$.

**CHECKED.** This defeats a uniform Poincaré inequality under the naive change to overlapping strong planes. The test uses a gauge-invariant observable even though the computation uses axial gauge. **ARGUED.** Before extrapolating any layer method check whether the retained Wilson terms destroy the correlated walk. Turning on the missing orientation at full strength changes its law. Also a stochastic time relaxation rate is a different operator from the physical transfer rate. No implication to the requested periodic isotropic trace follows here.

## 14 · Preserve every measured moment while inserting low energy

[Jun Fan, §1.2](https://doi.org/10.5281/zenodo.25655908) · [library entry](tools/positive-row-compensation.md)

**PROVED.** Suppose a positive spectral density has a spare interval $I$ away from zero on which it is continuous and strictly positive. Finite continuous measurement kernels $f_i$ are independent on $I$. A prescribed finite nonnegative density value at zero can be obtained by blending on width $\ell$, which changes each reading by $O(\ell)$ for a density initially continuous there. Choose a nonnegative interior bump $\chi$ giving an invertible matrix $G_{ij}=\int\chi f_if_j$. For example cover independent evaluation points by positive bumps. For the vector of changes $v$, subtract $\chi\sum_j (G^{-1}v)_jf_j$. This costs $O(\ell)$ uniformly on a compact set with a positive reserve and restores every reading exactly. The source distinguishes a density value, an atom and a window integral.

**CHECKED.** Start with a density supported above 1, positive on $(2,3)$. Add an arbitrarily small nonnegative bump with support $[0,\eta]$, positive inside. Compensate on $(2,3)$ as above. Even including total mass, any fixed finite set of distinct positive-time Laplace readings agrees exactly, since the constant and exponentials are independent on any interval. The new positive spectrum accumulates at zero without adding a vacuum atom. This is a counterexample at the level of measures. I have not realized the pair as Wilson limits. **ARGUED.** A fixed finite list of loop correlators needs either structural control of the admissible spectra or a relation at more scales. The purity test exploits a trace with integer multiplicities and a common transfer law in every direction. Those restrictions explain why §10 can evade this particular objection.

## 15 · Friday carryover · A witness that the positive spectrum is populated

[Shigemi Ohta, arXiv:2612.40437, Propositions III.1 and III.3, Theorems IV.3 and V.2](https://arxiv.org/abs/2612.40437) · [library entry](tools/trace-zero-slot.md)

**PROVED · Logical reduction.** Assume a positive-energy reconstruction with the joint spectrum in the closed forward cone, unique translation-invariant vacuum, a faithful field representation and injective embedding of the trace field. The centered trace $\Theta$ has zero smeared vacuum expectations. Assume the ordered Euclidean two-point function vanishes if an inserted field is zero, and at times $\pm r/2$ and common spatial location
$$
 r^8\log^2(1/r)\ C(\Theta,\Theta)\longrightarrow 3\dim\mathfrak g/\pi^4>0 .
$$
Then $\Theta\ne0$. If no positive energy occurred, the forward cone would force the whole joint spectral measure to sit at the origin. All translations would be trivial and the vacuum unique, so the space would have dimension one. Centering then makes every smeared trace operator zero, contradicting faithfulness. This proves nonempty positive spectrum. That spectrum could still approach zero.

**CITED.** The paper identifies a formalization hazard. A total integral can return zero on a nonintegrable function. Its two-insertion construction uses spatial singularities whose exponential factor damps at imaginary times but grows too fast at displaced real times. Boundary integrals then lose the information needed for uniqueness. The example attacks an intermediate analytic implication, without producing a counterexample to every reconstruction axiom. The paper reports a separate multilinearity argument for the submitted construction and a Lean development. I did not replay it.

**ARGUED.** Keep a direct vanishing or multilinearity hypothesis at the precise field slot, or prove the needed integrability before applying a boundary uniqueness theorem. Check the same normalization survives in the limit in which a lower edge is proved. A trace witness with no common decay rate settles only one half of the spectral question.


## What to try, in order

**ARGUED.** Five tools merit an active test. The others are checks on specific proposals or depend on an additional structure we have yet to identify. In particular I would use §12 as a veto on a uniform observability claim, without making it a sixth proof route.

| Order | Tool | Quantity to obtain | Stop this test if |
|---|---|---|---|
| 1 | Two-level secants (§10) | Verify the common power sums at fixed bare action for every intermediate rectangle. Carry the half-time schedule into the lane's normalization. | The available traces vary with the period in the transfer direction, or the vacuum normalization is changed at each rotation. |
| 2 | Product affinity (§6) | On one scaled box give an explicit normalized product with overlap at least $e^{-1/64}$ with $\sqrt J$. | Some two local readouts already have maximal product affinity below this threshold. This kills that sufficient criterion. |
| 3 | Fisher distance and the pole calculation (§1) | On a compact crossover interval control the unmatched poles at the indicated shrinking radii. | There are order $N$ distinct unmatched poles in a required inner disk. |
| 4 | Even Poisson–Jensen (§11) | Use centered real readings on both sizes to locate a candidate concentration of zeros before counting distinct poles. | All accessible growth is quadratic bulk response or one cannot separate multiplicities. |
| 5 | Signed remainders (§2) | Bound the two-volume weighted sum at the prescribed bare couplings with uniform slack. | A proposed grouping already loses the cancellation on the solvable control. |

**CHECKED · The exact division of labor.** A sufficient box test has to hold for *one fixed* physical side and infinitely many cutoffs. It must include every sector. For §10 use $s\ge1024$ even and the same $\beta$ throughout one enlargement. Taking progressively larger physical sides while increasing $k$ would change the problem. The energy witness of §15 is a separate obligation, as are the construction, matching, normalization and continuum transfer inputs. A negative result for a particular product trial is weaker than a bound on the best product. Failure to reach $e^{-1/64}$ need not refute $p_s\le1/16$, since the estimate uses one side of a factor-two comparison.

### Direct claims and cross-checks

**CHECKED · A same-day formal source.** A third-party fork has [the time doubling inequality](https://github.com/jkidwell40/OpenAI-YM-20261028/blob/fb84d9b140aeded351bc3f4de57dc25910556cbd/WilsonTransferTemporalDoubling.lean) and [axis permutation invariance](https://github.com/jkidwell40/OpenAI-YM-20261028/blob/fb84d9b140aeded351bc3f4de57dc25910556cbd/WilsonTransferAxisPermutation.lean). I read the statements and their relevant proof text at fb84d9b140ae. The cube theorem in the first file takes an explicit slab hypothesis. In mathematical notation that hypothesis follows from these two statements alone. Starting at $(2l,l,l,l)$ successively permute each of the three remaining short sides into the time position, double it and undo the permutation. Each step bounds the new partition function by the square of the old one. Positivity gives
$$
 Z(2l,2l,2l,2l)\le Z(2l,2l,2l,l)^2
 \le Z(2l,2l,l,l)^4\le Z(2l,l,l,l)^8 .
$$
Hence eight times the first logarithmic doubling defect is at most $D_l$. The [eigenvalue-ratio conclusion](https://github.com/jkidwell40/OpenAI-YM-20261028/blob/fb84d9b140aeded351bc3f4de57dc25910556cbd/WilsonTransferTraceRatio.lean) still needs a small defect to have force. The slab observation is a conditional paper-and-pencil implication, with no claim that a corresponding Lean declaration has compiled. The fork is separate from the working group's record.

**CHECKED · Why two one-box claims coexist.** A [two-state construction](https://github.com/PotterSkxawng/Yang-Mills-Swarm-Assault/blob/c41f06e9117960510ad27472ff97c16db1576a9a/research/ONE_BOX_TRACE_BOUND_OBSTRUCTION.md) picks an excited eigenvalue depending on the box so its power at time $\lfloor Ns\rfloor$ stays a small constant. The physical energy then goes as $1/s$. It omits the compatibility in §10. For example at integer $s$, $r=\exp(-10/(Ns))$ gives $\log(1+r^{Ns})<1/8192$ and $-N\log r=10/s$. This does not contradict a common permutation-symmetric transfer array or a theorem with $s$ fixed.

**CITED · Two nonperturbative comparisons.** [Takada's other paper, Theorem 1.1](https://doi.org/10.5281/zenodo.25653854) reports an SU(3) gap of at least $0.70$ in lattice units for $0<\beta_W\le0.80$ in the free-box limit. It bounds two-link maximal correlation by $0.079105$ after gauge fixing and centering. The finite certificates were not run. That state, group and coupling range do not give a periodic SU(2) trace at physical scale. [Struck, abstract and comparison with the continuum construction](https://doi.org/10.5281/zenodo.25643468) needs vacuum estimates and a common string-tension scale. The continuous-time comparison keeps the spatial lattice fixed. Two more [Ursachi manuscripts in the same release](https://zenodo.org/records/25653821) concern a short anisotropic flux torus and sharply peaked weights respectively. Their limits cannot be substituted for isotropic Wilson refinement.

**CITED · Critical controls.** [Xu on critical three-dimensional Ising gauge loops, Theorem 1](https://doi.org/10.5281/zenodo.25655212) derives a perimeter law conditional on uniformly positive noncrossing probability in a wired annulus. A perimeter estimate at criticality is a poor certificate for a mass gap. [Xu on ordered Ising spectra, §§1–3](https://doi.org/10.5281/zenodo.25646184) localizes low-energy directions below a threshold defined in terms of an existing positive mass, using cited scaling and separation inputs. Using that threshold to produce the original mass would be circular. [Chen, Theorem 1.1](https://doi.org/10.5281/zenodo.25647007) puts positive weight above a multiple of inverse lattice spacing for a particular scalar-field regulator. That weight can disappear at every fixed positive Euclidean time.

**CHECKED · Local algebra.** An elementary Wilson square cannot be replaced as a random variable by a sign. With $O=\operatorname{Tr}U/2$, $O^2=(1+3W_{\rm adj})/4$ and $E O^2<1$ by full support of the finite-temperature law. A sign always squares to one. See the [loop-algebra note](https://github.com/PotterSkxawng/Yang-Mills-Swarm-Assault/blob/c41f06e9117960510ad27472ff97c16db1576a9a/research/center-vortex-loop-algebra-no-go.md). **CITED.** The same archive [finds multi-loop terms at fourth order](https://github.com/PotterSkxawng/Yang-Mills-Swarm-Assault/blob/c41f06e9117960510ad27472ff97c16db1576a9a/research/4D_SU2_WILSON_PAIR_LOOP_CLOSURE_FAILURE.md) beyond a linear pair-loop truncation, and [corrects its convention](https://github.com/PotterSkxawng/Yang-Mills-Swarm-Assault/blob/c41f06e9117960510ad27472ff97c16db1576a9a/research/WILSON_SIX_PLAQUETTE_STAR_KERNEL_CUMULANTS.md) to $\beta_W=2x$ when the weight is $e^{x\operatorname{Tr}U}$. That convention differs from §13. I did not replicate its coefficient computations.

**CHECKED · Two audit cautions.** [Brown project, review 115](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/6b556df8065d729ef4b5af1ea15f41efd8ae5b40/docs/certificate-atlas/NOTE-YM4-BLIND-R115-20261226.md) points out that log convexity of even traces holds for every real symmetric matrix. It cannot check that ratios used as probabilities were divided by the largest eigenvalue. [Review 116](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/6b556df8065d729ef4b5af1ea15f41efd8ae5b40/docs/certificate-atlas/NOTE-YM4-BUDGET-R116-20261226.md) corrects a calculation using the same error in two places. If $s_0(1+M e)<1-me$ then $Me<M(1-s_0)/(s_0M+m)$ for $0<s_0<1$, $M,m>0$. Keeping the right side fixed while varying $e$ on the left gave an impossible value above $M/m$. This is why the costs in §10 were checked over *one* range including all three subtractions.


## Laboratory and project watch

**CHECKED · Publication channels first.** [OpenAI math](https://github.com/openai/math/commit/25d68c071b4859f800ddbe07a3d51f37830104d2) remains at the supplied 25d68c071b. [Anthropic formal-math](https://github.com/anthropics/formal-math/commit/6bb031d7ecd6f25331359cd20e5d4333f389da9b) is unchanged at the 2 December head. The cryptography repository's public head metadata is a9d52cd52f43, 22 December. The 11 public [Yang–Mills group repositories](https://github.com/orgs/yang-mills-group/repositories) returned heads no later than November. The [main specification](https://github.com/yang-mills-group/YM/tree/319ecd5274) is at 319ecd5274. The [head ledger](work/heads.tsv) identifies exactly what I compared.

**CHECKED.** [OpenAI research](https://openai.com/research/), its [news feed](https://openai.com/news/rss.xml), [Anthropic research](https://www.anthropic.com/research), [Levent Alpöge](https://alpo.ge/) and [Andrew Sutherland](https://math.mit.edu/~drew/) yielded no confirmed new lab mathematics paper on the 26th in this pass. The OpenAI feed's build date is newer than the latest displayed item. Anthropic's [golden library article](https://www.anthropic.com/research/tools-for-a-golden-library) is dated the 23rd. The [FLT project](https://github.com/AndrewVSutherland2/FLTspeedrun/commit/36fe010eee4d6945c9c74ba70ce6dc64c09f84e3) changed its record and accounting rules on the 26th. I treated this as proof-maintenance activity. Names, project credits and model brands do not establish employment or institutional authorship. I did not infer a lab result from someone invoking its model.

**CHECKED.** After 3932084a9b82 the [Sussman experiment update](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/commit/0507d38d206d678d1fb02133271697bf437178c9) changes the README and points to [QFT at d4fb85792c77](https://github.com/ethanwsussman/QFT/tree/d4fb85792c77f6ee6948da85433e9ea25e289ece). Its challenge file is a template with missing proofs for the continuum limit and strong ultraviolet conditions. It is useful for locating unproved inputs. It is not a gap theorem. On the main channels I found no qualifying new institutional item to put ahead of the other papers. The first queue row is a [third-party deposit with an explicit OpenAI project credit](https://doi.org/10.5281/zenodo.25652294). It assumes results of two earlier preprints. I included the corresponding author-credit signal separately from any institutional claim.

## Record

**CHECKED · Local source map.** I used the supplied read-only lane identified as 372f71cb1. The copied tree did not expose a Git history from which to verify the revision independently. The following are relative to that lane.

- `FINISH.md` lines 73–75, rows 2641, 2642, 2646–2648 and `ROADMAP.md` §§1–2 for the yardstick, failed bounds and current choices.
- `committee-Y/BRIEF-2483.txt` lines 16–37 for the box and sector quantifiers. `library/cmtey-crux-fable.md` §§1–2, 4, 8 with `library/cmtey-crux-fable-check.md` §§8.2–8.3. `library/cmtey-crux-neon.md` §§3–4 with `library/cmtey-crux-neon-check.md` §2.7 and §10 for the corrected electric corner.
- `ym4d-opus56-free/snapshots/onecoupling-20261224.md` Appendix A, especially lines 959–984 and (E1)–(E2), with `library/one-coupling-check-carbon.md` §3.5 and the input table. These are cited inputs to §1.
- `library/opus56-no-gap.md` §9.1 with `library/no-gap-check-carbon.md` on the first two claims. `library/carbon-slope.md` §3.2 supplies the earlier sufficient series for comparison. I have not independently certified that manuscript.
- `library/prior/arxiv-scan-2026-12-22-astra63.md` and `library/prior/arxiv-scan-2026-12-23-astra63.md` for earlier transfer ideas. I checked the tool index for overlap. The binary secant applies to one trace and its rotated copies in four dimensions. The existing `coupled-purity.md` uses two seeds and a different recursion on a two-dimensional array.

## Coverage and limits of the count

**CHECKED · Saturday snapshot.** I counted a screen when I had a title and substantive abstract, first-page text, research-note text or a project description to test for a method, assumption or counterexample. This includes revisions and separately readable research notes. The count is by retained manuscript record after version and mirror matching. It is neither a count of first-ever results nor a count of full proof reviews. I read the relevant proof sections for the entries above. The dated [screen inventory](work/screened.tsv) and [AI reading queue](work/ai-papers.tsv) use the same identifiers. The last line counts Saturday only, and counts all 15 tools taught, including the one Friday carryover.

| Source used for the retained record | Screened | In AI queue | Date rule |
|---|---:|---:|---|
| [arXiv](https://arxiv.org/list/math/new) | 0 | 0 | No Saturday announcement |
| [Hexagon](https://hexagonmath.org/search) | 374 | 367 | Displayed 26 December date, last sweep around 13:26 UTC |
| [MathPreprints](https://mathpreprints.org/u/davegoel/) | 25 | 25 | 32 dated records, seven linked directly to retained Hexagon records |
| [DataCite](https://api.datacite.org/dois) including Zenodo | 414 | 412 | Registration through 13:25 UTC, after selection and matching |
| [GitHub manuscripts and research notes](work/ai-evidence.tsv) | 1,028 | 1,000 | Public changes observed on 26 December UTC, through about 13:00 UTC |
| **Saturday** | **1,841** | **1,804** | **Snapshot, before the day ended** |

**CHECKED · Attribution.** [Evidence by ID](work/ai-evidence.tsv) gives the source of the assistance signal. I included disclosed writing, search, proof development, formalization and substantive checking. A model citation or a Lean file alone was insufficient. Project-wide credits are weaker evidence than a declaration in that exact paper. In particular the 421 GitHub entries from the eidetic-arithmetic projects include many separately titled intermediate drafts in explicitly AI-assisted series. The screen is deliberately broad. Some drafts may be parts of one eventual paper. Automatically extracted titles, translated titles, preprint updates and repository-wide credits can still produce errors. The [alias table](work/aliases.tsv) records 227 suppressed alternatives, including successive editions under one concept DOI. I kept three separately titled manuscripts in the Ursachi deposit, each with its own PDF link. A DOI registration or repository release can postdate the manuscript, as with Cohen and several Hexagon papers. A GitHub upload does not establish first publication.

**CHECKED · Hexagon.** The last pass found 389 items across eight pages. Of those, 216 were tagged mainly AI, 161 mixed and 12 mainly human. I set aside [14 historical editions](work/editions.tsv) and one neural-learning architecture paper. I searched the text of all 12 mainly human items and found explicit help in five, ending 08251, 08254, 08260, 08261 and 08264. The remaining seven were screened without affirmative attribution. I kept the new mathematical problem collection distinct from transcriptions. The [WRS page](https://worldresearchstate.com/research/) still showed the 25th as its latest first-publication date.

**CHECKED · Repository and registration limits.** The public repository search included the named organizations and project owners, topic and disclosure queries and follow-up account checks. The [discovery file](work/fetch/github-discovery.json) has 56 result sets, nine reaching 100 rows. I checked 630 repository candidates, of which 626 had dated activity in the collected data. One candidate repository was empty. Fourteen change listings in the detailed pass were flagged partial. [PDF searches](work/fetch/github-pdfs.jsonl) covered 967 files with first-page extraction and disclosure searches up to 300 pages. Size and file-type filters, changed-file caps, missing source files and unindexed uploads leave gaps. The [additional note pass](work/fetch/more-notes.json) includes one retrieval failure subsequently recovered in [the saved source](work/fetch/n53.md). Project files describing code and scaffolding alone are outside the count.

**CHECKED.** The registration passes yielded 7,793 distinct raw DOI records before type, concept, subject, date-of-work and disclosure checks. That number includes metadata only and does not enter the paper total. The API gave inconsistent page sizes and totals during indexing. A different ordering recovered 155 additional identifiers. There were transient timeouts and some pages unavailable through indexed search. Direct public retrieval supplied the cited manuscripts. See the [request log](work/retrieval.log), [last DOI pass](work/auditdc.log), [last Hexagon pass](work/final.log) and [inventory totals](work/inventory.log). I do not claim exhaustive discovery of uncredited assistance, every researcher affiliation, private work, late deposits or every duplicate across differently titled sources. The queue is for reading, with no endorsement of the claims.

**CHECKED · Friday control, excluded from Saturday totals.** The [20 arXiv lists](work/lists.json) covered math, math-ph, hep-lat, hep-th, hep-ph, hep-ex, quant-ph, cond-mat, gr-qc, nlin, physics, nucl-th, nucl-ex, astro-ph, stat, cs, q-bio, q-fin, econ and eess. They returned 1,771 new-category rows, 419 cross-listings and 1,309 replacement rows. The new rows collapsed to the [1,688 consecutive identifiers 2612.39770 through 2612.41457](work/friday.tsv). I screened titles and abstracts and searched selected PDFs for disclosures. The [24 positive Friday leads](work/friday-ai.tsv) stay separate to avoid relabeling the issue. This supplemental search was selective. The arXiv identifier and a similarly numbered Hexagon identifier refer to different archives.

**CHECKED · Verification boundary.** No proof runs, external submissions, account creation, purchases, changes to the lane or repository operations were performed. Numerical certificates reported by authors are cited only. The mathematical checks above are hand arguments. In particular the proposed extension in §1, the half-time schedule in §10 and the SU(2) obstruction in §12 have no new kernel certificate.

RESULT: 1841 papers screened, 15 tools taught, 5 I would try on the Yang–Mills problem.
