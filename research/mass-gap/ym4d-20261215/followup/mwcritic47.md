# MC47. Short row collars and a test of path intersections

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, mwcritic47, same family, separate context. Working arguments against [MW47](matching47.md), draft SHA-256 `85076450572f6e2f83d37f1777bcedbbcfb0e19a8e6b65f70fd0405c03f58dc8`, and the inputs at [e2b8c06c](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/e2b8c06cc3a3765f3755d6b2d25dc5c5c3c89609). No independent check. Use the [round digest](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round47.md) and MW47's search and source record. This is conditional on its local chart, resampling, path and score inputs. In particular the high moments of [MC46 §1](mwcritic46.md), the sharper averaged error [MP45 (1)](mwcheck45.md), and the drift correction [MW44 (2)](matching44.md) are used. I have no proof here of those inputs from the Wilson law alone.

Keep MW47's ordinary isotropic pure four-dimensional Wilson SU(2) law, probability Haar, half trace, $\lambda=\sqrt\beta$, dyadic scales, finite signed trees, common root, original exterior and stationary order. I get its new-band estimates with only $n/r\to\infty$ in the lift, and for the variation comparison at $\lambda^{31/25}\le r\le\lambda^{4/3-\delta}$ I get
$$
            V\ge c\lambda^{-2a}\operatorname{Id},\qquad 0\le a<2\delta.          \tag{A}
$$
Here $0<\delta<1/100$, and the bound applies to the **whole** tested stack. Use the smaller-side conclusions of [MW46](matching46.md) as stated. The MC35 calibration itself still has $n/m^2\to\infty$. All probability norm bounds denoted by $\lesssim$ allow fixed logarithms.

## 1. Can the row multiplier or collar defeat the second moment?

Consider MW47 (4)–(6). Write $d_i$ for the deterministic patch size in (4), using zero contribution at a vanishing patch. The normalized patch has the bounds of MW44 §1 by the discrete product rule. In the score the multiplier is a matrix entry of $X_i g_i^{-1}$ times the clipped **raw** $g(S)$. Divide by $C\lambda^\eta B$ before applying MW44 (2). In the normal differentiation the raw factors stay fixed. [SH40 (8),(10)](shield40.md) instead hold the vertex parameters fixed for chart differentiation and push the central variation to internal raw links. Confusing these two derivatives would discard the phase velocity or introduce a spurious one. The needed velocity is $h-Y_h A/\lambda$, including the correction. The uniform polynomial derivative condition survives division, and the sum of the omitted tails is negligible since $\|S\|_p\lesssim_p B$ for every fixed $p$. A unit packet truncation is used only in an absolute estimate, never in a differentiation.

* Multiplying the clipped score error by $\sum d_i\lesssim BK$ costs $\lesssim\lambda^\eta B^2K/\lambda$. Differentiating the raw prefixes costs $\lesssim B/\lambda$ per unit patch by Cauchy, including prefixes of nonlisted cells. For the frame error retain the second norm $s$ of the multiplier, truncating the cell packet at $\lambda^\eta$. Cauchy gives the total $\lesssim\lambda^\eta B K^{3/2}s/\lambda$. Using the sup norm for both factors can exhaust the row margin.
* On listed cells [CR45 §3](critic45.md) charges $c_z\sqrt M/\lambda$ for the derivative remainder. The deterministic pairing is $O(c_z)$ per incidence, since its stencil costs $O(M^{-2})$. Each cell meets boundedly many hats. The long frame comparison therefore costs $\lesssim\lambda^\eta B\max d_i\sqrt{KM}/\lambda$. The input-color sum gives the identity for unit frames. For a smooth contraction $O$ compared with a true rotation $Q$, $\|OQ^t-1\|\le\|O-Q\|$ suffices. The reflected sign and one-link shift belong in both copies of the deterministic pairing. The coexact part vanishes in the one chart of that hat.
* In (6) the long-frame change can be multiplied by the packet truncated at $\lambda^\eta c_z$. The actual and translated paths are linearized in a single local chart per intersection. The missing tails in the **second** norm require higher moments than the displayed second-moment conclusion itself. This uses only side-$M$ inputs. No large-cell moment is invoked here.

For the row shell the frozen choice $K=C_0J^{3/2}$ works with the stated margins. The claim about a loss $\sqrt J$ for $K\asymp J$ describes the estimate **by single cells**. Instead take $K=D_0 J$ with $D_0$ fixed and large, and let $A_J$ be the finite supremum of true vector second norms on straight length-$J$ rows normalized as in §3 of MW47, allowing arbitrary omissions and placements. The true rows start at the first corner and run in one direction. Reflection about a site cut perpendicular to a face axis makes the paired linear array exactly zero-total. The conditional product given both tangent cuts gives the lower bound of MW46 (6), before introducing any charts. The dipole shell estimate is
$$
 |b-w|\le C M^{-2}J^{3/2}K^{-5}.
$$
Cover its grid cells by disjoint length-$J$ rows along the original axis, padding end cells by zero. There are $O(D_0^4J^3)$ rows, with amplitude relative to normalized row weights at most $C J^2 K^{-5}$. Include a bounded-run thin incoming path to each first corner. Its rotation drops in vector norm. Unreflected (6) compares each row in the common auxiliary field to this true row with error $\lesssim_{D_0}\lambda^{2\eta}J\sqrt M/\lambda$. Thus the entire shell costs
$$
                   (C/D_0) A_J+o_{D_0}(1).
$$
The leading constant is independent of $D_0$ and contains no logarithms. In (5) the three prices now cost at most $C_{\log,D_0}\lambda^{2\eta}(J^2(1+s)+\sqrt{JM})/\lambda$. All errors have power slack even for $J\le\lambda^{1/2-\gamma}$ with fixed $\gamma>0$, $\eta<\gamma/10$ and $n/(JM)\to\infty$. The scalar inequality $s^2\le C+o_{D_0}(1)+(CA_J/D_0+o_{D_0}(1))s$ gives $s\le C'+CA_J/D_0+o_{D_0}(1)$. Sum the three components and absorb after taking the supremum. A last unreflected (6) gives the auxiliary row in (3), now throughout that row range. For the cube the same reasoning with $D_0^4$ side-$IM$ cubes gives the asserted absorption. The estimates also hold uniformly for all smaller dyadic factors in place of $I$.

Thus even the auxiliary calculation for (1) needs only lifts of side $O_D(r)$. The local periods for [MW46 §§2–4](matching46.md) still have diverging margins, and [CS43 §3](seed43.md) uses lengths $O_D(r)=o(\beta)$. In the strip dyadic step $X_{p(t)}=X_{p(s)}U(s,t)$ requires that the varied coordinate be **last**. Cauchy uses the row bound on deterministic differentiated weights at each fixed offset. Absolute values inside the row, or a distinct test on each hat, would lose this gain.

## 2. The contracted derivative and a weaker separation test

Write $e_j=X_{p_j}\Delta_j$ as in MW47 (7). The vector $\Delta_j$ is defined by removing this initial path, with no inverse of a contraction. Its support lies in a fixed box of side $O(IM)$ about $p_j$. The proof of the first line of (7) itself gives $\|\Delta_j\|_2\lesssim B_*$, before multiplying by $X_{p_j}$. I obtain
$$
             |\mathbb E e_i\cdot e_j|\lesssim b_* B_* +O(\lambda^{-\infty})      \tag{B}
$$
whenever the terminal box of $j$ misses the enlarged box of $i$ in MW47 (7). The incoming path of $j$ may cross this enlarged box. Here and below choose coordinate runs with boundedly many turns per dyadic level. An arbitrary walk of $I$ steps revisiting one patch $I$ times does **not** have the asserted bounded local incidence.

Here is my calculation. In any chart used for $i$ in (8), the cutoff Green variation $h_\alpha$ changes one raw link at $z$ by at most $C k_2(z-y)/\lambda$ on the chart cutoff. It leaves $\Delta_j$ fixed. For a straight run the sum of $k_2$ is bounded, uniformly in the pole. Each smooth edge uses a deterministic average of logarithmically many runs per path with bounded derivative of the subsequent normalization. Only boundedly many coarse edges of $X_{p_j}$ meet the support of the variation, since each is within $O(M)$ of a monotone axial route of step $M$. Therefore
$$
 \|e_j\|_2\lesssim B_*,\qquad
 \|D_{h_\alpha} e_j\|_2\lesssim B_*/\lambda .                       \tag{C}
$$
This remains true in the restricted chart marginal by its success probability. The chart derivative holds the actual vertex matrices fixed. Omitting their dependence on the raw law in a **normal** variation would be invalid. Only the chart derivative occurs in (8).

* For (8) the annular coefficient $O(M^{-4})$ costs $O(M^{-1})$ by [MW46 (2)](matching46.md) at order four. For the cubic derivative the Hilbert–Schmidt bound is the square root of the $k_2^2$ form on the local coefficients, bounded up to logs since $\sum k_2^2$ is logarithmic and $|h_\alpha|\le Ck_2$. The quadratic is a color component, hence its mean is zero in the symmetric reference, and the mean of its linear gradient is zero. The energy discrepancy must be used through order **eight** in transferring this quadratic to order four. For the rooted Jacobian the two far legs in MW44 §4 give a second-derivative row tail $O(M^{-2})$ before the factor $\lambda^{-2}$, since $M^{-3}\sum_z k_3(q-z)=O(M^{-2})$ over the box with anchor $q$. The third derivative summed in the other two indices costs $O_{\log}(\lambda^{-3})$. These bounds give the stated fourth norm on the referenced inputs. A second-moment estimate for the residual alone would not justify the product with a packet and an arbitrary second-norm test.
* For the suffix derivative, delete occurrences from the root down and keep the unexpanded descendants. The first differential on the signed face in the common chart is a scalar $c_{xy}$ times $e_\alpha$ with sign and shifted positive base independent of $\alpha$. For the remaining rotation $Q$,
$$
       e_\alpha\times Q(c_{xy}e_\alpha)
                =c_{xy} e_\alpha\times (Q-1)e_\alpha .
$$
The uncontracted expression need not vanish. This identity requires the **same** $Q$ in the three colors and no intervening free gauge at the leaf. Common outer factors stand outside the contraction. At size $t$, $|Q-1|\lesssim t/\lambda$ off negligible events, $\sum_{x\text{ in child}} k_3(x-y)\le Ct$ and $\sum_x k_2(x-y)\le Ct^2$ on that child. Both the residue and the nonlinear face derivative therefore cost $\lesssim a_t/\lambda$. At descendant side $d$ the remaining occurrence sum contributes $\lesssim(d^2+t^2/d)/(M^2\lambda)$ by the near runs and distant parent count of [MC46 (B)](mwcritic46.md). The dyadic sum has the claimed size. In the prefix comparison across charts use only the uncontracted estimate at $t=M$. No identity across two independently chosen charts is needed.
* In (8) the extra derivative in (C) now costs $\lesssim a_t B_*/\lambda$ inside the expectation by Cauchy, with the outside link factor $1/\lambda$ still to come. This is smaller than the residual cost $\lesssim a_t B_*/M$ obtained by Hölder at $4,4,2$. The same applies in the straight-segment and rectangle comparisons with $a_M=1$. In the forest use [BC43 (4)–(6)](cross43.md) with disjoint retained trees. Earlier path rows have squared energy dual size $O_{\log}(T)$, and the later occurrence form has size $O_{\log}(M^2)$ over the whole forest. The mixed term uses the one bounded-multiplicity map $DY$ into the counting square sum over all leaves. Hence the controlling terms after the square root are $M\sqrt T/\lambda^2,\sqrt T/\lambda,1/\lambda$. The ordered remainder in [WB43 (10)](bccheck43.md) uses the fourth moment of the energy discrepancy to enter second norm. This step needs only $\|e_j\|_2$, and proves (B) together with the preceding costs.

## 3. First remove the whole support, then add back path crossings

Keep MW47's entire-support neighborhoods $\mathcal N_i$ in its definition of $R_i$. For fixed $j$, at most $O_{\log,D}(NI^3)$ indices $i$ have $j\in\mathcal N_i$ by covering the incoming route by $O_{\log,D}(1+N/I)$ boxes. Of these at most $O_D(I^4)$ meet the terminal box of $j$. Using (B) on the difference, the trivial second-norm bound on the terminal pairs, and the original (7) on $E_0-R_i$ gives
$$
 x^2\lesssim_D I^4 B_*^2 + N I^3 b_* B_* + N^2 b_* x
                    +O(\lambda^{-\infty}).                            \tag{D}
$$
Indeed the $R_i$ term in the norm of the far test is bounded with the **full** column count. The inner product with $R_i$ itself has the improved pair estimate. Removing only terminal neighbors from the far test and then treating that test as constant under the derivative would fail. The proof permits a common incoming path through which order $N^4$ indices pass.

### A separate saving on the path replacement

In MW47 §5 one can choose a nested route. Within each true $IM$-cell with corner $c$ let $\rho=p_c-c$. Translate its dyadic tree down to the $M$-cell corners by $\rho$. Each run is a multiple of $M$. Follow the translated runs by smooth grid steps and append a bounded grid connector to $p$ at each final intersection. Denote the product up to a translated corner $b+\rho$ by $U_b$ and set $Y_b=X_{b+\rho}U_b^t$. In the unit version
$$
 Y_b-Y_{b'}=(X_{b+\rho}-X_{b'+\rho}U_{b'b})U_b^t
$$
for parent $b'$ and its child $b$, with $U_b=U_{b'}U_{b'b}$. The chord costs $\lesssim_D(d/M)\sqrt N/\lambda$ in second norm at child side $d$ by MW46 (7). Telescope the left side **before** summing leaves. Its factor is common to the entire true child packet, including the common $H_c$ and the true path from $c$ to $b$. That packet has second norm $\lesssim_D(d/r)^2$ by the cube argument of §1. Consequently the sum over $O_D((r/d)^4)$ children per side, then over dyadic $M\le d<IM$, costs $\lesssim_D N^{5/2}/\lambda$. Final bounded connectors have the same bound, including shifted intersections. Return to smooth products on the simultaneous good event before differentiation. This removes the $I$ in the second price following (9).

For this route the strip in the prefix comparison of (7) can also be covered by $O_{\log}(I)$ rectangles. Choose $H_c$ as a fixed coordinate path for the offset $-\rho$. After straightening the smooth steps, commute this same translation through the actual path one chunk of length $\le M$ at a time. Adjacent parallel runs cancel or concatenate, and each transverse move uses boundedly many rectangles of side $O(M)$. After each chunk the two remaining portions of the original path still have logarithmically many merged runs. The bounded connector at $p$ is local. This replaces $I^2$ by $I$ in $b_*$, keeping all supports and the derivative count. Neither saving is needed in (A).

## 4. Sum the deterministic part of the velocity on each true cell

The worst listed-cell velocity in MW47 §7 would still restrict (A). There is a cancellation before bounding the long change of frame. Work at unit amplitude first. Let $C$ be any actual side-$M$ cell at corner $z$, $P_C$ its actual prefix rotation from the common root, and $p(C)$ one nearby grid point. Put $Q_C=X_{p(C)}H_{p(C),z}$ with a fixed short thin connector. The principal color matrix in the chart of a listed hat $i$ is, up to transpose,
$$
       (P_C g_z^{-1})(X_i g_i^{-1})^t .
$$
The two $g$'s in this formula are in that **same** chart. Replace $X_i g_i^{-1}$ by $Q_C g_z^{-1}$. Their second-norm distance is $\lesssim_D(\sqrt N+\sqrt M)/\lambda$, by following boundedly many neighboring grid steps in MW46 (7), using their one-edge estimates and the short chart connector. The deterministic pairing per incidence before the hat factor is $O_D(N^{-2})$. With $O_D(N^3)$ hat units this costs $\lesssim_D N(\sqrt N+\sqrt M)/\lambda$. After cancellation of the gauge matrices, restore all restrictions in these raw principal terms, at negligible cost. On the common augmented law only individual marginal errors were needed.

The remaining matrix $P_C Q_C^t$ does not depend on the hat. Sum the deterministic $d(\chi_i h)$ with signs **now**, giving $dh$ on each signed positive base, with the actual face shift. All nonzero incidences are listed as in CR45 §3. The resulting sum of absolute pairings over cells is $O_D(1)$ by Cauchy on lattice coordinates, since the original unit weight has bounded counting norm, the number of separate trees is fixed, and $dh=Pw$ on their support. Thus the second frame comparison costs $\lesssim_D \lambda^\eta\sqrt r/\lambda$ without $N$, using $\|P_C Q_C^t-1\|\le\|P_C-Q_C\|$. The estimates are in first norm before multiplying by the common gradient of the test. The other velocity terms in CR45 §§3,7 cost $\lesssim_D N\sqrt M/\lambda+N^2/\lambda$. In particular the derivative of the actual suffix has not been replaced by a derivative of the auxiliary mark.

For precision use the original $I\asymp\lambda^{1/6}$ and $T\asymp M^{2/3}$, and put $A=\lambda^a$. With $M\asymp\lambda^{1-\eta}$ the following are upper powers of $\lambda$ before restoring $A$.

| Unit price | Upper power |
|---|---:|
| $I^2 B_*$ from (D) | $-1/12+3\eta/2$ |
| $(N I^3 b_* B_*)^{1/2}$ from (D) | $-1/8-\delta/2+5\eta/4$ |
| $N^2 b_*$ from (D) | $-2\delta+2\eta$ |
| Both original replacements after MW47 (9) | $-5\delta/2+3\eta$ |
| $N^3/\lambda$ for the score | $-3\delta+3\eta$ |
| $N\sqrt M/\lambda$ for the velocity | $-1/6-\delta+\eta/2$ |
| $N^2/\lambda$ for the velocity | $-1/3-2\delta+2\eta$ |
| $\lambda^\eta\sqrt r/\lambda$ for the velocity | $-1/3-\delta/2+\eta$ |

Use [NC45 §§2–3](crcheck45.md) to whiten the **joint** list, correcting its coexact potential by the backward primitives normalized at infinity. Their differences on overlaps are controlled by the projected current via NC45 (2)–(5). Thus the shell before division by $A$ costs $CD^{-4}r^{-2}$ independently of $A$. This uses the ordinary side-$Dr$ first moment after taking slack $\delta/2$. Dividing the remaining compact potentials and weights by $A$ permits the unit estimates just given. Restore $A$ once on the return and score and at most twice on the velocity, including the chain rule on the whitened multiplier. With $\eta<\min(\delta,2\delta-a)/100$ all powers stay strictly negative, including the logarithmic losses from the Stein test. This yields (A) by [CR45 §4](critic45.md), whose determinant cutoff is made on the actual interior Jacobian. The columns need polynomial bounds and convergence in probability on the augmented law. Neither inverse moments nor joint couplings of the chart references are required.

The frozen text's inequality $a<\delta/2$ follows even without these refinements. At $a=2\delta$ the $N^2 b_*$ bound here lacks power slack. This is a limit of these prices. The exact null case, rare prescribed boundaries, the true positive calibration law, vacuum simplicity and a physical gap are untouched. The power $4/3$ is unchanged because the $N^3/\lambda$ local score price still reaches order one at the limiting powers.

## 5. Where the local loss actually enters

One part of the $M/T$ cost can be removed completely. In MW47 (8) separate the annular linear error $D_y=\sum_z T(z-y)A_z$ for one component and one step direction. Here $T$ is the Laplacian error of the cutoff Green inverse, with differences of order $j$ bounded by $C_jM^{-4-j}$, as in [MW44 §2](matching44.md). With the deleted occurrences at one parent side $t$ and the original suffixes, I get
$$
           \Big\|\sum_{y} \epsilon_y D_y S_y\Big\|_2
                    \lesssim t/M+M/\lambda,                         \tag{E}
$$
for deterministic signs per occurrence. This is inside the local chart, before the outside factor $1/\lambda$. Cross products are covered componentwise. Use the same chart throughout and place the annuli centrally. Cut the coefficient in $y$ to one on all these occurrences and zero near the edge of a box of side comparable with $M$. Fourier expansion on this box yields
$\|\widehat D(k)\|_4\lesssim_j M^{-1}(1+|k|)^{-j}$
for centered integer frequencies. Indeed after summation by parts the deterministic weight on each $A_z$ is bounded by $C_j M^{-4}(1+|k|)^{-j}$, so use MW46 (2) at order four. Frequencies are summable for $j>4$.

Replace $S_y$ by its unrotated linear stencil $L_y$. The fourth-norm error is $\lesssim(t/M)^2 t/\lambda$ by the fixed-moment version of MW46 (4) at side comparable with $t$ inside this chart. The remaining run before the subcell adds the same cost by its length times the amplitude bound, against the subcell moment. Bounded $t$ uses direct Taylor. Thus summing the errors against $D_y$ with Hölder costs $\lesssim M/\lambda$ by the occurrence count. At a fixed frequency the sum of the $L_y$ has deterministic weights of counting second norm $O(t)$, since a leaf passes through at most $Ct$ occurrences at this level. A linear curl of these weights has fourth norm $\lesssim t$ by the reference energy dual bound and the cutoff discrepancy. Multiplication by the Fourier coefficients and summation prove (E). This argument permits no independent choice of the test at every occurrence.

The analogous absolute estimate for the local cubic score in (8) still costs $\lesssim M^2/(t\lambda)$ before the outside factor. Its coefficients need not be smooth at scale $M$. The same price occurs for the contracted derivative remainder. Thus (E) isolates a loss but does not improve (A) by itself.

[Finite fault tests](mwcritic47.py) and [output](MWCRITIC47.txt) compare the nested telescope with direct leaf summation and the signed velocity with one coordinate of differentiated product hats. Reversing the factors or dropping the transpose fails. For the powers use the vertices of $0\le\delta\le1/100$, $0\le a\le2\delta$, $0\le100\eta\le\min(\delta,2\delta-a)$ and one interior witness which loses both unrefined estimates. These are exact algebraic diagnostics. They establish no Wilson probability estimate.
