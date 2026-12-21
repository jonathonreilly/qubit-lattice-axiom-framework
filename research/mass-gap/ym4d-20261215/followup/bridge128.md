# BR128. A linear number of annular redraws for the whole slow sector

21 December 2026. Working proof with same-family adversarial readings, no independent or formal verification. Use the supplied four-dimensional pure isotropic Wilson SU(2) action $\beta_m\sum_p(1-\operatorname{ReTr}U_p/2)$ and probability Haar on [MP112 §§1,4](match112.md)'s volume-first phase. Retain its Gibbs, symmetry, positive-transfer, ergodicity, buffer and common fixed-window limit assumptions. Physical time uses both spatial half-weights, temporal integration and actual Perron normalization. No empirical or arithmetic premise.

## 1. The event and the dynamics

Fix $a>0$ and **one** integer sequence $1\le b=b_m=o(m)$, for example $b=1$. Use concentric lattice cubes in four dimensions, offsetting their faces by integer steps. A surface records all links tangent to its cubical boundary. A gate pair comprises the surfaces at offsets $-b,+b$ from a middle surface, with the inner cube of side at least two. Use the following orthogonal conditional projections on the stationary raw space.

* $P$ redraws the open annulus between the two gates from its conditional Wilson law, keeping the closed inner cube and the closed exterior of the outer gate. Boundary links are kept. This redraw includes the middle surface.
* $\Pi$ keeps the middle surface and all links on or outside a further cube at offset $b+m$ from the middle, redrawing the other links. These pins remain in the state. Use $K=\Pi P\Pi$ and $n=\lceil am/b\rceil$. In successive steps the adjacent copies of $\Pi$ coalesce.

Thus $0\le K\le I$ is a reversible Markov operator. Given the stationary window, each conditional draw is finite. Every plaquette is on one side or the other of a closed surface, with boundary links shared. Consequently only the corresponding finite boundary values enter the free regions. Repeatedly redrawing between the **same** gates without refreshing their values would give just $P^n=P$.

For a gauge-invariant event $A$ on the middle surface alone, of probability $p>0$, let
$$
 d(A)=1-\langle1_A,K^n1_A\rangle/p,\qquad
 r_h(A)=\mu(A\cap\theta A)/p
$$
with the latter computed in the original field at one fixed physical clearance as in [VR127 (1)](visible127.md). In particular the time placement for $r_h$ starts at $\lceil mh/2\rceil$ above reflection for some fixed $h>0$. Restrict to all eligible surfaces of side at most $Rm$, any translation. Write $L(R,\eta,m)$ for the infimum of $d(A)$ subject to $r_h(A)\ge\eta$ and the stated probability range, with empty infimum one. Suppose
$$
               \inf_{R\ge1}\lim_{\eta\downarrow0}
                    \lim_\omega L(R,\eta,m)\ \ge e>0 .              \tag{1}
$$
Here $\omega$ is the common refinement of MP112. Ordinary joint limits can use lower limits. The following two versions are separate.

1. Use $p\le1/2$ in (1). Then the **whole** centered raw completion has edge at least
$$
                      \kappa=-\frac{\log(1-e^2)}{2a}.              \tag{2}
$$
2. Under [OC128 (1)](octaves128.md) with $J_*\to\infty$, use only $p\le J_*^{-2}$. The edge on the complementary rare summand is at least (2). Thus the full centered edge is at least the smaller of (2) and $(3-\delta)/C$. At $\delta=2$, $J_*=S/\sqrt w$, the probability ceiling is $w/S^2$.

One can always decrease $e$ before applying the conclusion. Version 1 uses no heat premise. In either version a survivor after any limiting wait loses the corresponding fixed fraction of norm over a fixed further interval. No estimate uniform on prelimit vectors with vanishing limiting norm is claimed. The lower (1) is open. Its time counts **block** draws and does not assert a speedup in individual link updates.

## 2. The midpoint has a fixed Wilson budget

Take a real centered local raw generator $F$ with positive time buffer. In version 2 take a representative of the rare summand supported with probability $o(J_*^{-2})$, without requiring exact centering. For fixed $T>0$ translate forward by $\lceil Tm\rceil$ layers. Enclose the translate in a slightly larger cube and use shells $0,\ldots,2l$ at outward strides $b$, $l=\lfloor Tm/(2b)\rfloor$. One may start with rectangular supports inside a cube extending only in the forward time direction from their first time, with a fixed number of spare lattice layers on the inside. Every shell retains a positive buffer for large $m$.

Let $h_i=E(F_{\rm translated}\mid\text{closed exterior of shell }i)$, $Q_i=\|h_i\|_2^2$. Each conditional mean depends only on the surface by DLR. Its reflected vector is the same translated vector since every past test is exterior. In particular these are all representatives of $y=e^{-TH}[F]$ in the limit. Costs and identities below are on the actual stationary field. For $i$ odd use the gate experiment at $i$. The conditional mean is the best predictor, so
$$
 \begin{aligned}
 B_i&=\langle h_i,(I-K_i)h_i\rangle=\|(I-P_i)h_i\|_2^2\\
 &\le \left\| h_i-(h_{i-1}+h_{i+1})/2\right\|_2^2
             =(Q_{i-1}-Q_{i+1})/4,\\
                 4\sum_{i\ {\rm odd}}B_i+Q_{2l}&\le Q_0.           \tag{3}
 \end{aligned}
$$
Indeed $\Pi_i h_i=h_i$ and both neighboring means are fixed by $P_i$. The two differences at $i$ are orthogonal by the tower property on decreasing exteriors. This estimate is simultaneous across the shell list. The lower in (1) is asked only on individual middle surfaces. No independence between different gates in the field is used.

## 3. Visibility does not cost a time step

For vectors with a local representative in the indicated class define
$$
       q(x)=\inf_{[f]=x}\lim_\omega \|f_m\|_2
$$
over such representatives of bounded raw norm in any fixed physical box and with any strictly positive buffer. Use centered families in version 1 and the stated small supports in version 2. Then $q(x)\ge\|x\|$ and a positive time translate belongs to the same domain. No attainment or bounded right inverse of the reflected map is needed.

Fix $0<e'<\min(e,1)$ and the box size needed for this finite $T$ and this input. Choose $\eta_m\downarrow_\omega0$ slowly so all eligible events at that threshold have $d(A)\ge e'$ on an $\omega$-large set, by (1). On each odd shell form a compression $g_i$ of $h_i$ as follows.

* In version 1 split around a median into two disjoint positive parts, each of support mass at most $1/2$. In each part delete levels failing the visibility threshold by VR127 §2 and subtract the resulting parts from one another. This is a nondecreasing 1-Lipschitz transform of $h_i$. Recenter for representing the vector.
* In version 2 first soft-threshold to support $o(J_*^{-2})$ as in [PR127 §§2,4](period127.md). For any sequence of indices $i=i_m$ the vector of $h_i$ belongs to the rare summand. Diagonal clipping at multiples of $J_*$ splits it into a height-span term and a disjoint-in-Hilbert-space rare term, so the former has zero reflected vector. Apply VR127's signed deletion to the remainder using levels of its absolute value. The composite scalar map is 1-Lipschitz. It suffices to do this for a single selected sequence of indices, as below.

The compressed mark represents $y$ after recentering when appropriate. Indeed the deleted levels give zero limiting reflected norm by VR127 (2) **after** a common extra forward translation by $h$ if necessary. The translated vector is the physical semigroup applied to the original deleted vector by the common fixed-window construction. Injectivity of $e^{-hH}$ at every fixed $h>0$ proves the assertion at the original buffer. The deleted means then vanish by pairing with the constant. This uses fixed positive buffers and avoids any cumulative visibility clearance. Almost every nonempty level of the new absolute mark (of the separate positive parts in version 1) is a retained level of the old one, by the absolutely continuous level substitution of VR127.

For each selected odd shell, apply (1) to the retained levels of the **uncentered** compressed parts. For a nonnegative part $u$, stationarity and integration of the levels of $u^2$ give
$$
 2e'\|u\|_2^2\le E|u(U)^2-u(U')^2|
 \le 2\sqrt{\|u\|_2^4-\langle u,K_i^n u\rangle^2},
$$
where $U'$ follows $n$ steps from $U$. In version 1 the Dirichlet form of the signed difference dominates the sum on the disjoint parts. In version 2 replacing by absolute value decreases the form. Therefore $\langle g_i,K_i^n g_i\rangle\le\sqrt{1-e'^2}\,\|g_i\|^2$ before recentering. Spectral Jensen on $[0,1]$ and the two-endpoint formula for the Dirichlet form of a 1-Lipschitz transform yield
$$
         B_i\ge\langle g_i,(I-K_i)g_i\rangle
               \ge [1-(1-e'^2)^{1/(2n)}]\|g_i\|_2^2 .              \tag{4}
$$
The power experiment is used only in (4). Its gates and outer padding need not stay in the physical future.

Choose $i_m$ minimizing $B_i$ at each cutoff before compressing. All selected marks are still in a single fixed physical box. Thus $\lim_\omega\|g_{i_m}\|_2\ge q(y)$, since recentering can only reduce the norm. Also $\lim_\omega Q_{2l}\ge q(y)^2$ by the same rare projection if necessary. Combining (3)–(4), $4l[1-(1-e'^2)^{1/(2n)}]\to2T\kappa(e')$, gives after the infimum over representatives and $e'\uparrow e$
$$
                 (1+2T\kappa)q(e^{-TH}x)^2\le q(x)^2 .
$$
Iterate at fixed $T$ in the limiting space. The norm is bounded by this cost. The spectral theorem excludes energies below $\log(1+2T\kappa)/(2T)$ on these vectors. Let $T\downarrow0$ and take the closed span, proving (2). Real and imaginary parts suffice. In particular no threshold needs to kill a growing sum of representation errors.

## 4. What can falsify the route

A stationary Gaussian Markov chain of stride correlation $r=e^{-gb/m}$ has the middle variable's conditional variance given both neighbors equal to $(1-r^2)/(1+r^2)=\tanh(gb/m)$ at unit variance. This follows from the tridiagonal quadratic action, or projecting on the sum of the two neighbors. The middle prediction $r^i X_i$ for $X_0$ therefore has $B_i/Q_i$ of this order. The midpoint upper is asymptotically tight for $gb/m\to0$. On the compressed chain with no distant pins the linear mode has eigenvalue $1-\tanh(gb/m)$, so $n$ steps see a nonvanishing change at fixed $g>0$ and lose it at $g\downarrow0$. Freezing both gates for all steps would erase this distinction.

A separate comparison is a stationary binary Markov chain with one-site rare mass $p_m\to0$ and refresh rate $g$. The normalized rare indicator at physical clearance $c$ has squared reflected norm tending to $e^{-2gc}$ even at fixed positive $g$. Rarity and visibility alone cannot refute a gap. A completely static extra bit has zero bridge escape and nonzero reflected norm. A massless gas with its zero oscillator deleted violates OC128's heat input. On any putative full matched system with that gapless spectrum and all the other inputs of version 1, (1) must fail by the implication just proved. These examples do not assert a Wilson representation.

For one specified event the stationary rejection cost is $1/p$ ideal phase draws in expectation. Given the pins, a finite conditional block involving $f$ faces has Haar rejection cost at most $\exp(2\beta_m f)$ per draw using the nonnegative action. There are at most $2n+1$ such blocks. The lower (1) would have to hold uniformly over the events, so a small sample on preferred observables could not certify it. [Finite checks](bridge128.py) test (3), the compressed operator and a failure with fixed gates. **Decision.** Test (1) at $b=1$ on the visible levels of OC128 (2) first. Compare with the original color sweep on the same near-absorbing events. A failure of this sufficient bound would leave the physical edge open.
