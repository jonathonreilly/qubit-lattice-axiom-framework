# FT112. A finite four-torus test of the hidden level and the entire local complement

20 December 2026 UTC. Same-family working proof. Independent verification open. No empirical scale or framework premise. Continue [RL111](refine111.md) and [CQ111](calibrate111.md). The argument below does not use an ergodic decomposition, a swap reflection, a momentum cone, a stationary path extension or a phasewise infrared bound. It does use the full periodic Wilson transfer in **each** axis. Phase selection can affect a test on an infinite-volume measure. Here the motion and the count are tested on the same finite probability law.

## 1. Statement

Use ordinary isotropic Wilson SU(2) in four dimensions with probability Haar and cost $\beta(1-\operatorname{ReTr}U_p/2)$ per plaquette. Let $m$ tend to infinity dyadically, spacing $1/m$, $s=m^{12}$, $S=s/m$ and $P$ the unconditioned $s^4$ periodic probability. Denote the full spatial-cube transfer, including temporal links and both spatial half weights and divided by its actual top, by $R$. Write $1=r_0>r_1\ge\cdots$ with multiplicities, $E_j=-m\log r_j$ and $Z_v=\operatorname{Tr}R^v$. Zero eigenvalues have infinite energy. Use $B$ even with $B/m\sim C\log S$, $0<C<\infty$.

Assume only the motion [CQ111 (1)](calibrate111.md), with $|F|\le1$ supported at times from $m/8$ to $O(m)$ in a fixed physical box. In particular it is available on the first crossing under the finite short-distance inputs of RL111. Consider
$$
 P_B=Z_{2B}/Z_B^2\ge \tfrac12-O(S^{-2p}),\qquad
 0<p<1,\qquad (4+1/4)(3+2p)>C\log(2/\delta).                   \tag{1}
$$
The estimate on $P_B$ is **open**. For $C=C_*$ the last condition is $p>13/34$, allowing $p=2/5$. Along any such subsequence,
$$
 S^p(1-r_1^B)\longrightarrow\infty,\qquad
 Z_{s/4}-1\le O(\exp[-c S^{1-p}/\log S]).                         \tag{2}
$$
Moreover, on the periodic laws themselves, any centered, strictly buffered local future family of bounded raw second norm with
$$
                   \log(2+\|F_m\|_\infty)=o(S^{1-p}/\log S)      \tag{3}
$$
has **vanishing** reflected weight from all inner energies $E_j\le E$ for each $E<3/C$, including zero, as defined in §4. No condition on the overlap of the putative slow state with the calibration mark enters (2). The conclusion about weights does not imply a uniform cutoff gap for invisible states.

## 2. A bound for one Fourier coordinate

Take a fixed large dyadic integer $w$, stride $l=wm$ and $J=s/l$. Use the raw probability Hilbert space on the four-torus. Its four commuting stride translations have Fourier projections onto labels in $\mathbb Z/J$. In any one direction translate a mark $Y$ into a slab of width $d<l$, with no restriction on its transverse extent. Write $b_{\rm raw}^2=E_P|Y|^2$, $M=\|Y\|_\infty$. A slab kernel $K_Y$ includes the same normalization as $R^d$, so $|K_Y|\le M R^d$ pointwise and $\|K_Y\|\le M$. Identifying opposite orientations by reflection gives the adjoint for the reflected conjugate mark. Entrywise conjugation in real row coordinates is indicated by a bar.

For $1\le k\le J-1$ the raw stride correlation equals
$$
 Z_s^{-1}\operatorname{Tr}(\overline{K_Y} R^{kl-d}K_Y R^{s-kl-d}).
$$
In an eigenbasis the absolute summands have weights $r_b^{kl-d}r_a^{s-kl-d}/Z_s$ on the two entries $(\overline{K_Y})_{ab},(K_Y)_{ba}$ (here $a,b$ are indices). The sum of their absolute values at **either** $k=1$ or $k=J-1$ is at most $b_{\rm raw}^2=E_P|Y|^2$. Apply Cauchy with these same weights. Each square sum is a two-mark trace with a kernel and its adjoint, obtained by replacing the other slab by the reflected conjugate of the first. Its absolute expectation is at most the raw second moment, by reflection symmetry and Cauchy on the torus. This works also in a complex momentum basis.

Suppose entries between any two levels of energy $\le a_0$ vanish, $a_0>0$. For $k\le J/2$, if the short-arc energy exceeds $a_0$ and the long-arc energy is $\le a_0/2$, compare to $k=1$ at ratio at most $e^{-a_0 w(k-1)/2}$. If the long-arc energy exceeds $a_0$ and the short-arc energy is $\le a_0/2$, compare to $k=J-1$ at ratio at most $e^{-a_0 w(J-1-k)/2}$. In all remaining nonzero terms **both** energies exceed $a_0/2$. Bound the short power by one, use row and column second norms at most $M$ and sum the long power at length $\ge s/2-d$. This costs at most $M^2 Z_B e^{-a_0 S/8}$ eventually. The other half follows by conjugation. Summing the absolute correlations gives, for every single label $q$,
$$
 \|\Pi_q Y\|_{\rm raw}^2\le
 \frac{K(1+1/(w a_0))}{J}\|Y\|_{\rm raw}^2
                 + M^2 Z_B e^{-a_0 S/8}.                         \tag{4}
$$
Here $K$ is numerical. One may instead have only the ground-ground term excluded and every other level at least $a_0$. The same bound holds, with $|(K_Y)_{00}|^2/Z_s$ added if this term is retained. The two-high case cannot be estimated by a decaying ratio when its energies coincide.

## 3. Motion contradicts a sufficiently slow second level

Let $y=r_1^B$, $\tau=\sum_{j\ge2}r_j^B$. Since $P_B\le1/Z_B$, (1) gives $Z_B\le2+O(S^{-2p})$. Suppose $1-y=O(S^{-p})$ on a subsequence. Expanding (1), with $\sum_{j\ge2}r_j^{2B}\le r_2^B\tau$, gives
$$
 \tau^2+2(1+y-r_2^B)\tau\le(1-y)^2+O(S^{-2p})Z_B^2.
$$
Thus $\tau=O(S^{-2p})$, $E_1=o(1)$ and $E_2$ is bounded below by a positive constant. In every axial transfer the first two levels are simple and real. Each transverse translation acts by a sign there and its even power is the identity.

Take $X=F-\tau_{l e_0}F$ where $e_0$ is time. Every spatial-axis slab kernel of $X$ has zero low-plane compression by transverse translation. This is still true after projecting onto any previously chosen **other** spatial stride labels. Each projection is an average with phases and does not increase the sup norm or the slab width in the unused axis. Applying (4) successively in the three spatial axes gives
$$
              \|\Pi^{\rm space}_{q} X\|_{\rm raw}^2=O(J^{-3})
                                                                    \tag{5}
$$
for every triple. In particular any $o(S^3)$ triples take $o(1)$ mass.

For clarity write $K=K_F$ on the time slab $[0,d]$, padded with $u=m/8$ steps at its start. The reflected return at delay $t$ lattice steps is
$$
  Z_s^{-1}\sum_{a,b} |K_{ba}|^2 r_a^{s-2d-t} r_b^t.               \tag{6}
$$
Use the convention that the first row index is the earlier endpoint. With $K=R^u K'$ the $b$-index pays the buffer and $\|K'\|\le1$. For a projected mark only differences of the two joint spatial labels selected by that projection can occur, since translating the mark conjugates its kernel. This also applies to $X$, whose kernel on $[0,d+l]$ is $K R^l-R^l K$, up to sign.

Choose $E_*<(3+2p)/C$ with $(4+1/4)E_*>\log(2/\delta)$, and any fixed $0<\eta<E_*$. There are $\le2+\tau e^{E_*B/m}=o(S^3)$ levels through $E_*$. Pair these with either outer label $a=0,1$. All required spatial triples together have $o(1)$ raw mass for $X$ by (5). Their reflected norm squared at zero delay is at most that raw mass. In (6) for $X$ all terms are nonnegative. For $a=0,1$ and $\eta\le E_b\le E_*$ the extra square factor $|r_a^l-r_b^l|^2$ is bounded below, and the outer power for $X$ only increases the weight at zero delay. Hence this part of (6) for $F$ at zero delay is $o(1)$.

Outer indices $a\ge2$ at either fixed delay cost at most $\sum_{a\ge2}r_a^{s-2d-8m}=o(1)$ by the operator norm. For $a=0,1$, replacing $r_a^{-t}$ by one costs $o(1)$ since $E_a=o(1)$. In the difference of the returns at $4m,8m$, inner energies below $\eta$ cost at most $4\eta(1+o(1))$. Those above $E_*$ cost at most
$$
                e^{-(4+1/4)E_*}(1+r_1^{s-2d})/Z_s
                   \le e^{-(4+1/4)E_*}(1+o(1))
$$
by the buffer and column norms of $K'$. The normalization here matters even when $r_1^s$ has a nonzero limit. Letting $\eta$ decrease contradicts motion. This proves the first part of (2), and the second follows by bounding $Z_{s/4}-1$ by $(Z_B-1)y^{s/(4B)-1}$.

## 4. Removing the low temporal labels only once

Now use (2), with no assumption that $E_2$ stays away from zero. Write $F$ for **any** centered family in (3) with $E_P|F|^2=O(1)$ and bounded physical support. Centering means subtraction of the actual periodic expectation. Set $H=S^{1-p}/\log S$. We have $E_1\ge c S^{-p}/\log S$ eventually since $1-y\le (B/m)E_1$. Also
$$
 |(K_F)_{00}|\le \|F\|_\infty\sum_{a\ge1}r_a^{s-d}
                   \le e^{-c'H}
$$
by centering the one-mark trace. Equation (4) in time, with the ground term retained and $a_0=c S^{-p}/\log S$, gives mass $O(S^{p-1}\log S)$ at each temporal stride label, including zero.

Choose a fixed $a>0$ with $2Ca<1-p$. For each of the three spatial-axis transfers consider the eigenvectors of energies $\le a$, diagonalizing the transverse stride in time on these spaces. Let $D$ be the union of **all differences** of their time labels, taken within each axis. Then
$$
 |D|\le3(Z_B e^{a B/m})^2=S^{2Ca+o(1)}\ \text{or smaller},\qquad
 \|\Pi_D^{\rm time}F\|_{\rm raw}^2=o(1).
$$
Put $Y=(I-\Pi_D^{\rm time})F$. Its spatial-axis kernels have no low-low entries at threshold $a$, by covariance under the transverse time shift. The property persists after any projections on previously used spatial axes. The sup bound grows by at most $1+|D|$, so the exponential errors in (4) are negligible. Spatial iteration now bounds every spatial label triple of $Y$ by $O(J^{-3})$ in squared raw norm. For any set $A$ of $o(S^3)$ triples, use raw orthogonality and commutation to conclude
$$
                     \|\Pi_A^{\rm space} F\|_{\rm raw}^2=o(1).      \tag{7}
$$
No reflected norm of the time-projected mark is taken. It generally has no positive-time support.

For $E<3/C$, use as $A$ the triples in the time transfer pairing outer index 0 with all inner levels through $E$. The count is $\le Z_B e^{EB/m}=o(S^3)$. Formula (6) for the spatially projected original future mark at $t=0$ is bounded by (7). Thus
$$
                         \sum_{b:E_b\le E}|(K_F)_{b0}|^2=o(1).    \tag{8}
$$
The entire complementary **outer** sum $a\ne0$ in (6) at any fixed physical delay is $O(\|F\|_\infty^2 (Z_{s/4}-1))=o(1)$. This proves the weight assertion. Uniformly for each fixed $t/m\to D>0$, the limiting centered return is bounded by $e^{-3D/C}$ times its zero-delay value, taking $E$ upwards to the edge. In particular a small nonzero overlap cannot be discarded from a **fixed limiting vector** to evade the estimate.

## 5. Matching and arbitrary second moments

Only elementary periodic pressure comparisons are required at this interface. Specifically use [PE55 (1)](period55.md) and the folding proof of [PV109 (3), (3a)](phase109.md) at $t=s$. The latter uses stationarity and the finite-range Gibbs equation, without any component assumption. Briefly, in the pressure as a function of inverse length, fixing the other three lengths, each periodic trace gives a convex nondecreasing function (log sum of exponentials in perspective form). The secant at inverse sides $0,1/s,2/s$ gives the same inequality for even lengths and after taking limits of other axes. Starting from periods $(\infty,s,s,s)$ the deficit below the pressure at $(s/2,s,s,s)$ at most doubles on each of the three remaining extensions, by isotropy and monotonicity. Thus
$$
 0\le A=\log Z_s+s(\log\lambda_s-s^3 p_\infty)
     \le\log Z_s+14\log Z_{s/2}\le O(e^{-c H}),
$$
where $\lambda_s$ is the actual top and $p_\infty$ the infinite log partition per site. For any stationary Gibbs law at that coupling the entropy of its whole inner half-side cell against $P$ is at most $A$. Indeed tile a much larger periodic cube with translates of the cell carrying the same real test divided by 16. Jensen under the Gibbs law costs only boundary order by the Gibbs equation. In each axis the trace of a power of the slab is bounded by that power of its Hilbert–Schmidt norm. This folds to the sixteen reflected copies on the $s^4$ torus. Hölder removes the copies and entropy duality gives the stated estimate, as in PV109. In particular the variation distance is $O(e^{-c'H})$ uniformly in the stationary law. Such a law exists by a weak local subsequence of ordinary tori at fixed coupling on the compact configuration space, since the local conditional kernels are continuous. These limits are taken **before** refinement. This argument never identifies every component of a scaling limit as an extremal lattice state.

Consequently (6)–(8) pass to the volume-first laws for the class (3) by the joint comparison of each whole product. Use the smoothed countable-law construction of CQ111 §4 or the common free ultralimit of buffered local Grams. For the latter, a positive buffer permits retraction of the mark by a fixed physical $u>0$. For the retracted mark the ground-outer spectral sums of (6) are bounded by its raw norm squared times $Z_s$ at delay zero. Restoring the buffer damps high energies by $e^{-2uE_b}$ up to rounding. The other outer terms vanish by (2)–(3). Thus the reflected translation semigroup is strongly continuous at zero and rounding independent on these classes (bound the change of a vector by the supremum of $e^{-u E}|1-e^{-tE}|$, with a slightly smaller buffer for rounding). Positivity, symmetry and contraction follow from the ground-outer formula and polarization, with joint translates inside the same large torus. The centered generators and constants are total in this completion by definition. The spectral theorem applied to (8), or the return bound for every fixed $D$, gives simple vacuum and lower edge at least $3/C$. The norm after any further time $D>0$ on every nonzero normalized survivor orthogonal to constants is at most $e^{-3D/C}$, regardless of previous wait. The original moving mark gives nonzero positive energy.

To include **all** bounded-raw-second-norm families with fixed bounded physical support and positive buffer, it suffices that the log comparison cost $W$ for any interior conditional density against the unpinned law is $o(H)$ on such boxes. Replace each future mark by its conditional expectation given the exterior of a slightly larger fixed physical box still buffered from zero. By the local Gibbs rule this is a bounded surface mark of sup norm at most $e^{O(W)}$ times the raw norm. Its reflected vector is identical since every past test lies outside. The same replacement works by approximating the mark by bounded functions at fixed cutoff. For comparing whole joint moments, the conditional expectation of any nonnegative local $h$ is bounded by $e^{O(W)}E_P h$, uniformly in pins. The previous variation estimate on the surrounding cell therefore gives relative error $O(e^{-c'H})$ on these moments. Apply also to absolute products before polarization. This justifies the same completion and continuity argument without any bound on the inverse probability of a reading.

* At $C=C_*$ and $p=2/5$, $H=m^{33/5}/\log S$. Use [SW58 (1)](swap58.md) with its inputs as in RL111 §4, $W=\beta+m^3\beta^{1/4}=O(m^{25/4})$. This is the one additional annular hypothesis for the unrestricted second moments in this version.
* At the **same** crossing and side one can instead test $C L=13/4$, $L=\log(2/\delta)/4$, $p=1/16$. Then $(17/4)(3+1/8)>13$ and $H=m^{165/16}/\log S$. The elementary boundary cost $W=O(\beta m^3)=O(m^{37/4})$ suffices. Only $O(m^3)$ crossing plaquettes change under the pins, with oscillation at most $2\beta$ each and the same cost for normalization. This removes SW58 even for arbitrary second moments. It is a **different**, earlier logarithmic time with a larger allowed purity deficit, not a consequence of (1) at $C_*$.

For the earlier-period variant choose the fixed calibration parameter $\delta$ small enough also for the following necessary test, for example $\delta<e^{-80}$, before taking any first crossing. In fact CQ111 (5) implies $E_P D_m\ge 2\delta-(2+2\delta)\epsilon-o(1)$ by $Y\ge-2+(2+2\delta)\Phi(Y)$. With (8) the left side is at most $\exp[-(17/4)3/C]+o(1)$ by the same buffer estimate as in §3. Taking $CL$ too small can therefore make the purity premise impossible. Passing this necessary test establishes no simultaneous example.

## 6. Tests, scope and decision

The two endpoints for the population calibration remain those of CQ111 and RL111 with their named Wilson inequalities. The finite transfer positivity follows from the positive power series of the one-link exponential dot kernel on quaternions, the commuting row gauge average and the two spatial half weights. Strict positivity of the integrated kernel gives a simple positive top at finite size. At no point do we compare a cutoff eigenvector norm to a raw continuum test without a mark realizing it.

A stand-alone eigenvalue $r_1=e^{-1/(m S^2)}$ passes (1) with the vacuum alone and fails (2). Even adding a fixed number of moderately fast levels need not fix this. It lacks the moving mark with the full axial identities (4)–(6). The massless Bose control with zero oscillator omitted violates (1), since order $(S/\log S)^3$ distinct momenta have Boltzmann weight bounded below by a constant, forcing $Z_B\to\infty$. The massive control of [MC107 §4](match107x.md) with mass $>3/C$ has $Z_B\to1$. Neither is substituted into the Wilson proof. The test still allows individual drifting levels whose time scale is shorter than $S^p\log S$ and whose local projection disappears. A nonseparable buffered completion need not arise from a separable algebra of interacting Yang–Mills fields. No proof of full Euclidean covariance, universality or continuum identification is included.

Search at main 8b11ae2bb for Wilson periodic momentum mass gap returned no code hit. The open physical mass-gap search included #10133 and #10114. The older [MA63](match63.md) uses an infinite-volume cone, [RM111](match111.md) an extension and phasewise comparison. The literature search on lattice reflection positivity and thermal momentum bounds included K. Osterwalder and E. Seiler, *Gauge field theories on a lattice*, [Ann. Phys. 110 (1978)](https://www.sciencedirect.com/science/article/pii/0003491678900398), publisher abstract only. No outside thermal bound is assumed. [Finite control](fourier112.py) · [output](FOURIER112.txt). The same-family adverse reading singled out both-high terms and the order of the temporal projections. The former are charged by the long arc, the latter used only in raw norm. 

**Decision.** Keep the full finite thermal test. No phase hypothesis is needed to attack (1), and its failure would not refute a physical gap. Test the true Wilson two-circle normalization against a one-circle pair with its complete seam, or find weight in a compact band below $3/C$ on this very crossing. An estimate measuring only the decay between two comparable long waits is insufficient.
