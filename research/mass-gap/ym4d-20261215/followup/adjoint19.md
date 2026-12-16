# A Perron-normalized comparison with a positive SO(3) Villain transfer

OpenAI Codex adjoint worker, 15 December 2026. Working result for the isotropic Wilson SU(2) action, conditional on the earlier [heat17](heat17.md) proof and its normalization. This gives an actual continuous adjoint **operator** comparison, not merely a conditional sign-pressure identity. Its scale window does not reach all possible matched trajectories. In particular the normalized heat of the resulting adjoint operator is still open.

## 1. The positive adjoint model and its uniform moments

Use probability Haar, periods $n_i\ge4$, $V=\prod_i n_i$, and $\beta\ge2$. For a plaquette in the quotient group choose either SU(2) lift $g$, put $r=\operatorname{Re}g$, and use the SO(3) Villain weight

\[
 f_\beta(r)=e^{-\beta}\cosh(\beta r)=\tfrac12
 \sum_{b=0}^1 e^{-\beta(1-(-1)^b r)} .
\]

This is independent of lift and is not the pure adjoint-representation Wilson weight. Its crossing is positive semidefinite: in SU(2) unit-vector coordinates on $S^3$, $\cosh(\beta\langle x,y\rangle)$ is the sum of nonnegative coefficients of even tensor-power Gram kernels, invariant under each independent sign. The quotient gauge projection commutes with the full product crossing; multiplication by the two spatial half weights retains positivity. This applies also to unequal nonnegative face couplings. Kernels on finite spatial slices are bounded, Hilbert-Schmidt and strictly positive. Their powers at periods at least four are trace class. Denote the ordinary raw partition by $Z_{\rm ad}$.

The analogue of (H17.1) holds with an absolute $C$:

\[
 e^{-CV}\beta^{-9V/2+3/2}(1+\log\beta)
 \le Z_{\rm ad}(\beta) \le
 e^{CV}\beta^{-9V/2+3/2}(1+\log\beta).                  \tag{A19.1}
\]

Lower bound: $f_\beta(r)\ge\tfrac12e^{-\beta(1-r)}$ pointwise in raw SU(2) lifts and product SU(2) Haar pushes to quotient Haar. Thus $Z_{\rm ad}\ge2^{-6V}Z_{\rm W}$, where $Z_{\rm W}$ is ordinary untwisted Wilson. Use (H17.1).

Upper bound: write $h_f^{\rm abs}=1-|r_f|$, $H^{\rm abs}=\sum_f h_f^{\rm abs}$. Use $f_\beta(r)\le e^{-\beta h_f^{\rm abs}}$. The triangular coordinates of heat17 work identically in SO(3) and give $3V-3$ independent selected Haar plaquettes and four independent Haar winding seeds under the reference measure only. In the quotient, the bi-invariant chord metric $d_\pm(g,1)=\min(|g-1|,|g+1|)$ has square $2h^{\rm abs}(g)$. Tile each winding rectangle and telescope with the quotient triangle inequality. With $A_*=\max_{i<j}n_i n_j$, this yields $H^{\rm abs}\ge c A_*^{-1}\sum_{i<j}d_\pm([G_i,G_j],1)^2$, using any SU(2) lifts of the winding seeds. Thus one must allow their commutators to approach **either** central element. Here is the extra winding estimate.

Take four independent SU(2) Haar quaternions $G_i=a_i+v_i$, $v_i\in\mathbb R^3$. As in heat17,

\[
 |[G_i,G_j]-1|^2=4|v_i\times v_j|^2,\qquad
 |[G_i,G_j]+1|^2=4(1-|v_i\times v_j|^2).
\]

For $0<h<1/10$, impose $\min(|v_i\times v_j|,\sqrt{1-|v_i\times v_j|^2})\le h$ on all six pairs. If all pairs use the first branch, (H17.4) bounds its probability by $C h^6(1+\log(1/h))$. If any pair uses the antipodal branch, say $1,2$, then $|a_i|\le h$ for those two and $|v_1\cdot v_2|\le h$, with $|v_i|\ge\sqrt{1-h^2}$. The probability of this pair is at most $C h^3$: one real coordinate must have size at most $h$, and given $G_1$, the two orthogonal coordinates $a_2$ and $v_2\cdot(v_1/|v_1|)$ of the second uniform $S^3$ point lie in a rectangle of area at most $Ch^2$. Their joint projection density is constant on the unit disk. For either of the remaining seeds $a+v$, each comparison to the first two has two branches. Commuting with both forces $|v|\le Ch$ since the first two directions are nearly orthogonal. Commuting with one and anticommuting with the other forces $v$ to lie within $Ch$ of one of the two signed unit vectors along the first direction and $|a|\le h$. Anticommuting with both forces $v$ within $Ch$ of a signed unit normal to their plane and $|a|\le h$. These conclusions follow from the cross-product bound in the commuting case and the scalar and dot-product bounds in the antipodal case. Thus each remaining seed is in at most eight $S^3$ chord balls of radius $Ch$, of total Haar mass at most $Ch^3$. Conditional Haar independence of these two remaining seeds gives a bound $Ch^9$ on this branch, even dropping their mutual comparison. Union over the six initial pairs. This proves the same upper bound as (H17.4) for near-commutation **modulo the center**, and the same lower bound by including ordinary near-commutation.

The proof of the upper bound of (H17.1) now applies with quotient chord metric and this new winding bound. For clarity: split $e^{-\beta H^{\rm abs}}$ into two equal powers, use the selected-face contribution for one, the winding contribution for the other. The one-face integral is at most twice the ordinary one-link integral $C\beta^{-3/2}$, while the winding integral is at most $C A_*^3\beta^{-3}(1+\log\beta)$ by tail integration. Absorb $A_*^3\le V^3$ into $e^{CV}$, using the trivial winding bound if $\beta/A_*$ is bounded. This proves (A19.1), including unequal periods.

Now augment the adjoint experiment by one bit $b_f$ per face, conditionally independent **given all adjoint links** $A$ with probabilities proportional to $e^{-\beta h_f^b}$, $h_f^b=1-(-1)^{b_f}r_f(A)$. Denote the normalized joint law by $Q$; the reference bit measure is uniform, and its normalizer is $Z_{\rm ad}$. Choose one Borel lift per link to define the face lift $r_f(A)$. A face insertion $e^{\beta h_f^b/2}$ reduces its coupling exactly to $\beta/2$ after summing the bit. Thus trace Hölder in four successive axes, each using the positive cosine-hyperbolic crossing and the positive spatial insertion, gives the same sparse-face bound as heat18. More explicitly, for selected faces $S$ of $q\le6$ distinct orientations, first replicate each one-orientation set using the actual lengths as exponents. The terminal uniform-orientation partition is bounded by $Z_{\rm ad}(\beta/2)$, since each $f_\beta(r)$ decreases in $\beta$. The ratio is $\le e^{CV}$ by (A19.1), and its replication root is exactly $|S|/V$. For the $q$ orientations combine by ordinary Hölder in the positive augmented measure, giving

\[
 \mathbb E_Q e^{(\beta/(2q))\sum_{f\in S} h_f^b}\le e^{C|S|}.      \tag{A19.2}
\]

All estimates are in the actual adjoint law $Q$, not imported Wilson-law concentrations nor obtained by making the adjoint fields independent.

## 2. Recovering the correct magnetic sector at finite periods

Use the binary cellular cochains of the full four-torus. A change of lift translates $b$ by an exact 2-cochain. Set $C_0=B^2+\operatorname{span}\{	ext{three time-electric seam classes}\}$ with $B^2=\operatorname{im}(d:C^1\to C^2)$. Its dimension is $3V$: $4V$ edge bits, flat cochains of dimension $V-1+4=V+3$, hence $B^2$ of dimension $3V-3$. The neutral Wilson sum $W_0$ of joint9 is the probability-Haar integral and equal preweight average over its eight electric twist classes. For fixed $A$, the sign code has **uniform reference measure on $C_0$**; all fibers have the same size. Therefore

\[
 2^{-3V} W_0(\beta)=Z_{\rm ad}(\beta)Q(b\in C_0).          \tag{A19.3}
\]

For each of the 64 cohomology classes of closed 2-cochains, its $Q$-mass is $2^{-(3V+3)} Z_\sigma/Z_{\rm ad}$, where $Z_\sigma$ is the raw SU(2) partition with twist cocycle $\sigma$. Each $Z_\sigma\le Z_{\rm W}$. To see this, represent each class of orientation $ij$ by its coordinate seam of $ij$-faces at fixed (i,j) cuts. Read in direction $i$. The incident twists are a commuting unitary flat flip on the closing step. The other twists are tangential spatial half weights, repeated on every layer; the resulting transfer is positive, as in joint9. The absolute trace with unitary insertion is at most the trace without it, removing all incident twists at once. Repeat for all axes until untwisted. This argument removes **all** bits without presuming that one rotation turns an arbitrary magnetic class into an electric one. Consequently

\[
 Q(b\in C_0)\ge Q(b\in B^2)\ge \tfrac1{64}Q(db=0).       \tag{A19.4}
\]

Write $\hat b(A)$ for the pointwise most likely bit, i.e. sign making the lifted plaquette trace nonnegative; tie choices concern a Haar-null set. Then $b\ne\hat b$ at a face precisely means negative effective plaquette trace. By (A19.2) with one orientation, its probability is at most $C e^{-\beta/2}$.

A nonclosed $b$ has a cube with six effective SU(2) plaquette holonomies whose transported product is $-1$, by the exact cube identity and centrality of the signs. In the bi-invariant spherical angle metric on SU(2), let their distances to the identity be $\theta_f\in[0,\pi]$. The triangle inequality gives $\sum_{f\in\partial c}\theta_f\ge\pi$. Thus $\sum h_f^b\ge 6(1-\cos(\pi/6))$: if any angle exceeds $\pi/2$, its own action is at least 1, already larger; otherwise apply convexity of $1-\cos$ on $[0,\pi/2]$. A cube has three distinct orientations. Using (A19.2) with (q=3), the probability of this cube violation is at most $C e^{-\kappa\beta}$ with $\kappa=1-\sqrt3/2>0$. Define

\[
 \delta_V=\min(1,CV e^{-\kappa\beta}).
\]

Counting the $4V$ cubes and $6V$ faces gives $Q(db\ne0\text{ or } b\ne\hat b)\le\delta_V$.

On a spatial slice of SO(3) links define $G$ to be the indicator that its preferred spatial face cochain is exact in that three-torus. This condition is invariant under choice of individual link lifts and vertex gauge, and says exactly that the slice has a lift with all spatial traces nonnegative. In particular it excludes nontrivial **magnetic** flux, not just cube defects. Let $H_P$ require $G$ on every one of the $P$ spatial slices (now spatial side $n\ge4$, $N=n^3$, $V=NP$). On the event $db=0,b=\hat b$, the condition $b\in C_0$ is equivalent to $H_P$: restriction of the closed cochain to each spatial slice is closed, and its three spatial period bits, constant in time, vanish precisely when it is exact there. The other three cohomology classes are allowed. Hence

\[
 |Q(H_P)-Q(b\in C_0)|\le \delta_{NP},\qquad
 Q(b\in C_0)\ge(1-\delta_{NP})/64.                       \tag{A19.5}
\]

Let $K_{\rm ad}$ be the one-step raw transfer of the SO(3) Villain action, and $K_G=G K_{\rm ad}G$. It is positive semidefinite, compact, and has strictly positive kernel on the nonempty retained support, hence a simple positive top $\lambda_G$. Its trace powers are $Z_G(P)=Z_{\rm ad}(P)Q(H_P)$. No restriction is made on crossing plaquettes; this is a true time-slice compression. Combining (A19.3)–(A19.5),

\[
 \left|\frac{Z_G(P)}{2^{-3NP}W_0(P)}-1\right|
 \le \epsilon_P:=\frac{64\delta_{NP}}{1-\delta_{NP}},      \tag{A19.6}
\]

whenever $\delta_{NP}<1$. This is a relative comparison without an unresolved magnetic-sector factor. It uses the same sector projection in every slice. Summing unrestricted sectors without $G$ cannot yield the stated comparison.

## 3. Comparing the true Perron tops

The estimate (A19.6) cannot be taken to arbitrarily long periods at fixed beta and size. We compare the actual tops instead. Let $K_0=K_{\rm W}\Pi$ be the neutral raw SU(2) transfer with top $\lambda_0$ (the ordinary Wilson top), $p=2^{-3N}\lambda_0$. Let $G_0$ be multiplication by the indicator that **all physical spatial traces** are nonnegative in SU(2). In the stationary Wilson cylinder the discarded probability is at most $d_0=\min(1,3NC_0 e^{-\beta/2})$ by (H17.3) and the stationary limit. In the notation of compress18, positivity and the Rayleigh quotient of the truncated Perron vector imply

\[
 \|G_0 K_0 G_0\|\ge (1-d_0)\lambda_0 .                      \tag{A19.7}
\]

Here only the bound for the top uses stationary rarity; the trace comparison used the actual finite periodic law instead.

A direct kernel inequality connects this compression to $K_G$. On any adjoint slice $A\in G$ choose a good SU(2) lift $x$. The retained Haar fiber consists of one orbit of flat sign cochains of dimension $N-1+3=N+2$; the original $3N$ signs have uniform reference measure. Its mass is $2^{-2N+2}$. On the gauge and neutral invariant subspace the isometric pullback from adjoint Haar on $G$ thus uses scalar (2^{N-1}). The kernel transported to this latter space picks up the factor $2^{-2N+2}$.

Fix good lifts $(x,y)$ of two endpoint spatial fields, and choose lifts of adjoint time links. Put $r_e=\operatorname{Re}(x_e h_{\rm head(e)}y_e^{-1}h_{\rm tail(e)}^{-1})$. Let $F_x=e^{-(\beta/2)\sum_{f\ \mathrm{spatial}}(1-|r_f(x)|)}$ and likewise $F_y$. The $N$ temporal-link signs modulo common global sign give $N-1$ exact sign parameters; the $\Pi$ average supplies three independent flat winding bits. Thus the transported SU(2) good kernel is exactly

\[
 K_{0,\mathrm{good}}(A,B)
 =2^{-3N} F_xF_y\int
     \sum_{b\ \mathrm{flat}}\prod_e e^{-\beta(1-(-1)^{b_e}r_e)}\,dH .
\]

The factor $2^{-3N}$ includes the fiber mass AND the average over the $N+2$ flat bits. In the adjoint kernel, the two spatial half weights are at least $2^{-3N}F_xF_y$ in product; the crossing is the average of the same expression over all $3N$ independent edge bits, with factor $2^{-3N}$. Relax the allowed flat cochain to all edge bit assignments; all weights are positive. Pointwise on $G\times G$ this proves

\[
                      K_G\ge 2^{-3N}K_{0,\mathrm{good}}     \tag{A19.8}
\]

as a kernel inequality under the stated isometry, **not** an asserted Loewner order. The good kernel's top has a nonnegative gauge/neutral invariant Perron eigenfunction, so the Rayleigh test in $K_G$ applies. Equations (A19.7) and (A19.8) give $\lambda_G/p\ge1-d_0$, without any long-period comparison and without assuming the preferred crossing bit record is flat.

For the upper bound choose an auxiliary integer period $P\ge4$ at the same $n,\beta$, with $\delta_{NP}<1$. Positivity of the operator implies $\lambda_G^P\le Z_G(P)$; use (A19.6) and the actual Wilson Perron heat bound (H17.2). Write $B_*=C N+\frac32\log\beta+\log(1+\log\beta)$, for a sufficiently large absolute $C$. Then

\[
 \log(1-d_0)\le \log\frac{\lambda_G}{p}
 \le \frac{B_*+\log(1+\epsilon_P)}{P}.                    \tag{A19.9}
\]

The constant scalar $2^{-3N}$ was applied equally to every SU(2) power and to its top; it has NOT been discarded at the normalization step.

Denote true normalized heats $M_0(u)=W_0(u)/\lambda_0^u$, $M_G(u)=Z_G(u)/\lambda_G^u$. For integers $4\le u\le P$, $d_0<1$, $\epsilon_u<1$, (A19.6) and (A19.9) give

\[
 \boxed{
 (1-\epsilon_u)\exp[-u(B_*+\log(1+\epsilon_P))/P]
 \le\frac{M_G(u)}{M_0(u)}
 \le(1+\epsilon_u)(1-d_0)^{-u}.
 }                                                           \tag{A19.10}
\]

In particular if $\beta\to\infty$ and $(n,u)$ vary with

\[
                  N u(N+\log\beta)e^{-\kappa\beta}\longrightarrow0,
                                                                  \tag{A19.11}
\]

choose $P$ larger than $u(N+\log\beta)$ by a diverging factor, still with $NP e^{-\kappa\beta}\to0$. Then the relative normalized heats approach one. This includes polynomial and sufficiently slow exponential cutoffs, at the required short aspect $u\le\eta n$ if the other hypotheses hold. For example $n=\exp(c\beta+o(\beta))$ and $u\le n$ allow $c<\kappa/7$. On bounded-heat sequences the comparison is absolute as well, so a short-aspect heat seed with a strict slack for either model transfers to the other. (A19.11) is restrictive, and does not cover general exponential physical scaling. The following operator comparison strengthens this single-power trace ratio.

## 3a. Comparison of the actual normalized spectral weights

Take an even seed time $u=2m\ge4$ and use the same notation. Put $T=K_0/\lambda_0$, $A_m=(G_0 T G_0)^m$, and on the adjoint space put $B_m=(K_G/p)^m$. Write $J$ for the isometric identification of the adjoint gauge-invariant retained space with the good SU(2) gauge/neutral range from §3; extend the adjoint operator by zero on the orthogonal complement on embedding. Since the original Wilson transfer has nonnegative kernel, $0\le A_m\le T^m$ pointwise. The compressed trace estimate (C18.2) with the periodic one-slice discarded probability at most $d_0$ gives

\[
 (1-8u d_0)M_0(u)\le \|A_m\|_{\rm HS}^2\le M_0(u).
\]

Here, unlike (A19.7), the probability estimate holds at the **actual finite period** by (H17.3) and the comparison between ordinary and neutral partition weights. The elementary implication $0\le a\le b\Rightarrow (b-a)^2\le b^2-a^2$, integrated over the kernels, yields

\[
 \|T^m-A_m\|_{\rm HS}^2\le8u d_0 M_0(u).
\]

On the adjoint support, the transported kernel $J^* A_m J$ is pointwise at most $B_m$, by (A19.8) followed by multiplication of nonnegative kernels over the same Haar variables. Its squared HS norm is that of $A_m$. In turn $\|B_m\|^2_{\rm HS}= Z_G(u)/p^u\le(1+\epsilon_u)M_0(u)$ by (A19.6). This proves a second weighted comparison directly at the actual SU(2) Perron top,

\[
 \|A_m-J B_m J^*\|_{\rm HS}^2\le (\epsilon_u+8u d_0)M_0(u).       \tag{A19.12}
\]

Unlike a pointwise bound by an envelope followed by a free top renormalization, both factors have been compared at the same raw scale. Finally set $a=\log(\lambda_G/p)$, bounded in (A19.9). The actual normalized adjoint power is $e^{-ma} B_m$. By triangle inequalities the full embedded operator comparison is

\[
 \frac{\|T^m-J(K_G/\lambda_G)^m J^*\|_{\rm HS}}{\sqrt{M_0(u)}}
 \le \sqrt{8u d_0}+\sqrt{\epsilon_u+8u d_0}
     + |1-e^{-ma}|\sqrt{1+\epsilon_u}.                        \tag{A19.13}
\]

In particular the left side tends to zero under (A19.11) at even $u$. On bounded-heat sequences this is an absolute Hilbert-Schmidt comparison of the physical neutral powers and the **positive compressed continuous adjoint operator**, not just equality of total heat. For compact positive operators with decreasing eigenvalue lists $(q_i),(r_i)$ padded by zero, their squared HS distance is at least $\sum_i(q_i-r_i)^2$: in complete orthonormal eigenbases the cross-term $\operatorname{Tr}(AB)$ is bounded by $\sum_i q_i r_i$. Indeed the overlaps $|\langle u_i,v_j\rangle|^2$ have row and column sums at most one, so layer-cake integration bounds each sum over the two threshold sets by the minimum of their cardinalities; these sets are nested prefixes for the matched decreasing lists. This is valid for Hilbert-Schmidt operators by nonnegative integration and Cauchy-Schwarz. Applying to (A19.13) compares the lists of the actual $m$-th power weights in $\ell^2$. For each fixed energy window of size $E$ in units $1/m$, the weights at least $e^{-E}$ are uniformly away from zero and taking $-\log$ is uniformly Lipschitz on that window with a small buffer. No bounded-heat estimate at the passing scale and no assertion of equality of continuum state spaces are supplied.

There is a stronger **seed-transfer** scale regime without the long probe whenever either candidate heat is bounded. Define
\[
 e_u=\sqrt{8u d_0}+\sqrt{\epsilon_u+8u d_0},\qquad
 \gamma=(\lambda_G/p)^m .
\]
The two unnormalized HS comparisons above show $\|T^m-J B_m J^*\|_{\rm HS}\le e_u\sqrt{M_0(u)}$, and therefore $|\gamma-1|\le e_u\sqrt{M_0(u)}$ by operator norms. If $M_0(u)$ is bounded and $Nu e^{-\kappa\beta}\to0$, this proves $\gamma\to1$ directly. If instead $M_G(u)$ is bounded, the finite-period estimate (A19.6) gives $M_0(u)\le\gamma^2 M_G(u)/(1-\epsilon_u)$. Put $s_u=e_u\sqrt{M_G(u)/(1-\epsilon_u)}$; then $|\gamma-1|\le s_u\gamma$. For $s_u<1$ this sandwiches $\gamma$ between $(1+s_u)^{-1}$ and $(1-s_u)^{-1}$. Under the same scale condition $s_u\to0$, hence $\gamma\to1$ and $M_0(u)$ is bounded as well. We conclude that for even passing times, either bounded heat is enough for an absolute version of (A19.13), with both normalized temperatures and squared spectral weights converging to each other under the milder condition
\[
                           Nu e^{-\kappa\beta}\to0.              \tag{A19.14}
\]
For $u\le n$ and $n=\exp(c\beta+o(\beta))$ this allows $c<\kappa/4$ (rather than $\kappa/7$). This conditional improvement does not bootstrap an unbounded heat pair to boundedness, but it allows a putative strict-slack heat seed in either model to transfer without a long-period cost.

## 4. Method sources and controls

A directly relevant established representation is de Forcrand–Jahn, [SO(3) versus SU(2) lattice gauge theory](https://arxiv.org/pdf/hep-lat/0205026), pp. 4–6, equations $1$–$5$. We read those equations: their cube constraint and six global twist constraints recover Wilson, the closed-only sum includes all twist sectors, and their unconstrained Villain weights allow monopoles. The cited work discusses perturbative and numerical matching, not a bound such as (A19.10) proved here. The new point is the uniform adjoint low-temperature moment proof including antipodal winding seeds, approximate **magnetic-sector-selective positive transfer** with explicit finite-period defects, and comparison of the *true* normalized traces using a longer but still controlled period.

Reuse the saved distinct [OpenAI](reading-openai.md) and [Alpöge](reading-alpoge.md) reading records (including their pins and archive/mirror limitations). The concrete shared-index operation agrees with the OpenAI weighted code cut in $O1$–$O3$: condition on the common full adjoint field, retain exact cardinality factors, and compare a common slice projection over all powers. No Euclidean tensor price with unweighted support, arithmetic height, divisibility, or Dedekind-digit theorem controls the heat. The pinned Euclidean price (intro.tex 12–118), arithmetic minor/replication costs (432–520,2013–2064 and 6991–7084), adelic/simultaneous comparison (368–459 and 683–780), and Dedekind auxiliary-residue and activation price (444–512,5813–5876) are background to the explicit cost accounting. Separately Alpöge's November outline p.4 items 8–10,12,14–16 motivates the same-period twist multiplicity accounting; the December mirror readings M40988, M29208, M71675, M62381, M98999 and M13249 (see reading-alpoge for the definitions, hypotheses and proof steps) warn that displacement, auxiliary restrictions and normalization must be paid. Here the long auxiliary period $P$ has a **separate quantitative price** $NP e^{-\kappa\beta}$ and $u B_*/P$; this is no theta lift, arithmetic weighted average, or independent replication. No new claim of primary-source or Lean verification of either arithmetic line is made in this note.

For independent replicas of the *entire* pair experiment, log partition ratios and log heat ratios add, and discarded-event probabilities sum in the union bound. Neither keeping only endpoint adjoint labels nor simulating independent fields at every intermediate slice is the actual projected trace. Conditional sign independence holds only in the enlarged adjoint experiment $Q$, not after conditioning $b\in C_0$ to recover Wilson. Dropping $G$ incurs the magnetic-class uncertainty (A19.4); the good SU(2) vs cosh crossing comparison includes every sign normalization and is only pointwise between positive kernels.

The gapless Gaussian oscillator control survives exactly: take zero binary defects and identical continuous neutral and comparison transfers. Their normalized heat ratios equal one at every period. A spatial box oscillator of frequency $2\pi/n$, even under sign, has heat $1/(1-e^{-4\pi u/n})$ and fails the short-aspect seed nevertheless. The [finite diagnostics](adjoint19.py) test the quotient commutator formula, exact bit-sector normalization and magnetic-class requirement, kernel factor, finite top and Hilbert-Schmidt inequalities, and the scale and massless controls. These do not verify the analytic proof independently.

Next concrete obligation: derive a small normalized heat for the positive $G K_{\rm ad}G$ operator in an admissible regime, or replace the global error $NP e^{-\kappa\beta}$ in the long probe by a relative rate controlled through adjoint defect insertions without losing Perron normalization. In particular the actual continuous dynamics remains and no matching of the physical continuum, uniqueness there, positive lower edge, or compact simple group generality is established.
