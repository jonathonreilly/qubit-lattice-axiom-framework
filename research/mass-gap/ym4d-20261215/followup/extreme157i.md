# ER157i. Action contraction for extreme returns at fixed aspect

22 December 2026 UTC. OpenAI Codex. Working argument from [BG107 §§2–3](bulk107.md), [BG107a (8) and its proof](bulk107extra.md), [EP155i (1)](endpoint155i.md), and the crossed integral in [SW58 (2)](swap58.md).

Take the ordinary volume-first Wilson SU(2) law with DLR, translation and reflection symmetries and positive normalized time transfer of [MA57 §1](match57.md). We use the full records of [MA59](match59.md) without assuming a last crossing. A gauge-invariant event $E$ uses a box of widths at most $Am$, with nearest time zero. Let $p=\Pr(E)>0$, and $p_d$ its joint probability with the reflected event across an empty gap of $d$ time steps. For fixed $A$, large $\beta$ and large integer $m$ there exist $c,C>0$ independent of both such that
$$
 -\log p\ge C(m^4+m^3\log\beta)\quad\Longrightarrow\quad
                           p_m/p\le p^c.                             \tag{1}
$$
For $m^4+m^3\log\beta=o(\beta)$ this reaches probabilities far larger than the ones excluded by a worst-case $O(\beta)$ log odds. The gain in that regime will matter for [the Gaussian comparison](aspect157i.md). This estimate alone has poor cost at large physical lengths.

## 1. Reconnect through a thick shell

Enclose the second record by a translated $Q_n$, $n=\lceil (A+2)m\rceil$. For $2n\le r<3n$, take outer radius $s=r+4L$, $L=\lfloor n/100\rfloor$. Let $K$ be the Wilson annular integral with both tangential surface actions excluded. For a common factor $I^{k'}$ depending only on the geometry and coupling,
$$
           0\ge\log(K/I^{k'})\ge
               -C[\beta n(Y_r+Y_s)+ n^4+n^3\log\beta].              \tag{2}
$$
As in [CHM58, annular count](chm58.md), partition the strictly intermediate vertices by first coordinate exceeding radius $r$ in absolute value and sign. Inside each rectangular box use a coordinate tree. Each non-tree edge supplies one independent reference Haar plaquette. In detail for an edge in direction $i$ choose the last direction $j>i$ above the minimum in that box, taking the $ij$ square just below in $j$. The other two $j$ edges are tree edges and the $i$ edge below is known in increasing coordinate sum. The count $k'$ is the sum of edges less vertices plus one per box. Drop all other costs for the upper with $I=\int e^{-\beta|1-U|^2/2}dU\le C\beta^{-3/2}$. After fixing just these trees there remain $k'+O(n^3)$ links by counting interfaces. The same gauge fixing is available for any trial.

For the lower, use BG (3)–(4) at each surface separately, tapering to identity through $L$ layers, then undo the gauges. For the inner surface this goes outward. Project each layer radially back to its surface, round vertices and use bounded surface joins with inverse convention. The maps between comparable radii are uniformly bi-Lipschitz before rounding, so bounded local preimage counts hold on each layer in either direction. Bounded projected loops fill locally as in BG. For link chords $a_e$ in the surface gauges the resulting bound per end of radius $t$ is
$$
 C L\left(Y_t+\sum a_e^4+ L^{-2}\sum a_e^2\right)\le C nY_t .
$$
Indeed the face word at common taper weight differs to first order from identity by that weight times the untapered increment, up to $C\sum_{\rm local}a_e^2$ by Taylor near identity and compactness elsewhere. Varying the weight adds $C L^{-1}\sum_{\rm local}a_e$. Use both bounds $\sum a_e^4\le C\min(Y_t,nY_t^2)$ of BG and Cauchy. The gauges at the two ends may be extended arbitrarily to undo them on the glued trial. Take independent chord caps of radius $\beta^{-1/2}$ at all free non-tree values. The action costs at most twice the trial cost plus $Cn^4/\beta$, and the cap masses give (2).

Suppose the first record is outside $Q_{4n}$. Use independent draws from the law conditioned on both events and from the original law. Exchange their interiors through this annulus. The expectation of the two crossed $K$'s divided by the originals is $p^2/p_d$ by disintegration, assigning pure surfaces to their respective closed pieces. This is SW (2) with the first event on one exterior and the second on its interior. Jensen, (2) and averaging over $r$ give
$$
 \log(p_d/p^2)\le C\big[\beta E(H_{4n}\mid E_1,E_2)
                    +\beta E H_{4n}+ n^4+n^3\log\beta\big].          \tag{3}
$$
Each plaquette enters at most twice in each draw in the sum over radii. All constants so far are independent of the distance once the records fit. A zero joint probability needs no estimate.

## 2. Condition in the right order

Set $u=-\log p$, $v=-\log(p_d/p)$. Unconditionally at every radius $l$,
$$
                  \Pr\{\beta H_l>C(l^4+x)\}\le C e^{-cx}.
$$
For $l\le\lceil8\beta^{1/4}\rceil$ use EP (1). Above that use BG107a (8) at $R=l$. Conditioning on an event of probability $e^{-w}$ and integrating this tail costs $C(1+w)$ in addition to $Cl^4$.

Use the pointwise full-taper recursion in the proof of (8) in BG107a, with the error variables defined there,
$$
 H_l\le\theta H_{2l}+C l^4/\beta+\bar U_l,\quad
 0<\theta<1,\qquad E(e^{\beta\bar U_l/2}\mid E_1)\le2               \tag{4}
$$
when $E_1$ is exterior to $Q_{2l}$. The last assertion follows from the individual fixed-surface estimates by convexity. No independence of radii is required. Thus $\beta E(\bar U_l\mid E_1,E_2)\le 2(v+\log2)$ by conditional Jensen. Only the **second** event is charged here.

Take $k$ iterations from $4n$, with $d=Dm$ for an integer $D$ large enough that $E_1$ is outside $Q_{2^k4n}$. For the top action pay for both events, at cost $C(u+v+1)$ on top of the volume term. Summing the errors in (4) gives
$$
 \beta E(H_{4n}\mid E_1,E_2)
       \le C\theta^k u+C'(v+1)+C_k n^4.                            \tag{5}
$$
The coefficients of the two logarithmic prices are independent of $k,D$. But $\log(p_d/p^2)=u-v$. Choose a fixed $k$ so the $u$ coefficient after substitution into (3) is below $1/2$, then fix $D$. It follows that $v\ge c_0 u$ for $u\ge C_A(m^4+m^3\log\beta)$ after increasing $C_A$.

Finally $p_d=\langle [\mathbf1_E],R^d[\mathbf1_E]\rangle$ for the physical lattice transfer, with norm squared at time zero at most $p$ by reflection Cauchy. Log convexity gives $p_m/p\le(p_{Dm}/p)^{1/D}$, proving (1). This last step changes the empty physical gap. No artificial iterate is identified with such a gap. For the artificial reversible contraction $K$ of MA59, positivity gives $\langle\mathbf1_E,K^j\mathbf1_E\rangle\le p_m$ for every integer $j\ge1$.
