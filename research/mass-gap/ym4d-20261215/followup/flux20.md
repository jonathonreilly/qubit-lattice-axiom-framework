# Local repair and magnetic flux transfer pinching at exponential box sizes

R20 lead, 16 December 2026 UTC. Supplied isotropic SU(2) and its augmented SO(3) cosh model of [adjoint19](adjoint19.md), with probability Haar. This result is conditional on the mixed-orientation sparse signed-action tilt (S19.3) of [sharpen19](sharpen19.md) and the finite-transfer identities in A19.1–6. No continuum matching or spectral gap is claimed. The new estimate is a sector-selective **actual adjoint transfer** comparison, without conditioning on the global absence of small defects; it does not yet compare the zero-flux block to neutral Wilson.

## A local repair for two adjacent time-slices

Write spatial side $n$, $N=n^3$, time period $P$, and $V=NP$. All periods at least four. In the unrestricted adjoint law $Q$ use the random face bits $b$ conditional on the entire adjoint field $A$. Fix measurable lifts as in A19.1 and let $\hat b(A)$ be the preferred sign on each face. The signed action is $h_f^b=1-(-1)^{b_f}r_f(A)$.

We use the conservative mixed-face bound (S19.3)
$$
 \mathbb E_Q e^{(\beta-1)\sum_{f\in S}h_f^b}\le(C\beta^{9/2})^{|S|}
 \tag{F20.1}
$$
for every deterministic face set $S$ and all $\beta\ge2$. Let $D=db$ be the dual Eulerian set of cube edges. For any deterministic set $U$ of $k$ cubes, simultaneous defects cost at least $\alpha k/4$ on their union of boundary faces, where $\alpha=6-3\sqrt3>0$, since each face meets at most four cubes. By F20.1,
$$
 Q(U\subset D)\le(C\beta^{27}e^{-\alpha\beta/4})^k .
\tag{F20.2}
$$
The factor $e^{\alpha k/4}$ is absorbed into $C^k$. This is a joint estimate, not independence of cubes. Rooted connected dual-edge sets of size $k$ number at most $14^{2(k-1)}$ by a spanning-tree traversal of their adjacency graph. Consequently the chance that a specified dual edge belongs to a defect component of size $\ge K$ is at most $r_\beta^K$, where $r_\beta=C\beta^{27}e^{-\alpha\beta/4}$ with larger $C$; take a connected rooted subset of exactly $K$ edges.

Take adjacent spatial slices $t,t+1$ on the circle and fix $K\ge4$, with $n,P\ge 8K+20$. Let $U_t$ consist of all spatial cubes in either slice and mixed time-spatial cubes in the intervening slab. There are at most $5N$ such cubes. Let $E_t$ mean that every component of $D$ meeting $U_t$ has size strictly less than $K$. Then
$$
 Q(E_t^c)\le5N r_\beta^K .\tag{F20.3}
$$
On $E_t$, fill precisely these components by dual two-chains, not the components far away in time. Each short component lifts to $\mathbb Z^4$: root a spanning tree and each remaining cycle has length less than the shortest period and therefore zero period displacement. As in O19.3–4, split into Eulerian circuits and commute different-axis signed steps to group coordinate letters, cancelling opposite-direction pairs; each commute contributes a unit dual square with boundary the old path plus the new path. A circuit of length $s<K$ fills in at most $s^2$ squares, each inside the coordinate box of radius at most $2K$ in graph distance from its root (any reordered intermediate path of length $s$ starts from the same vertex). Reduce mod two and project to the torus. The total correction two-cochain $d_t$ is the dual chain of the sum of these fills, and $d d_t$ is exactly the union of the repaired components. Make choices deterministic for each $b$; locality below uses support only, not the choice of root or a product distribution. Thus $b'=b+d_t$ is closed on every cube of $U_t$, including each spatial slice and between-slice cubes. Its spatial magnetic cohomology classes at $t,t+1$ agree, since restriction to a coordinate two-torus and its time translate differ by the boundary of their product with the time edge. This is just a two-slice construction, not a global closed-bit conditioning. In particular the many unrepaired far-away components remain.

On either slice let $F_i$ be the set of spatial faces on which the preferred cochain $\hat b_i$ differs from the repaired $b'_i$. On $E_t$, each face $f\in F_i$ has a source: either $b_f\ne\hat b_f$ ($h_f^b\ge1$), or a cube of $D$ within torus coordinate distance $2K+4$ of $f$ (the fill support). There are at most $B_K=C(K+1)^4$ possible sources for a face including the singleton mismatch. For $l$ specified spatial faces with spatial basepoints separated by more than $8K+20$ in the periodic max metric, these sources have disjoint original face sets. For one fixed choice of sources the sum of defects on their combined marks is at least $\alpha l$ (singleton cost 1 is larger than $\alpha$), on at most $6l$ faces. Apply F20.1 and sum over source choices. Uniformly in both periods and locations,
$$
 Q(E_t,\ f_1,\ldots,f_l\in F_i)
 \le p_K^l,\qquad p_K=C(K+1)^4\beta^{27}e^{-\alpha\beta}.
\tag{F20.4}
$$
This estimate remains valid although $b'$ is a deterministic function of a full local defect component. For an arbitrary deterministic $L$ of $l$ distinct spatial faces, greedily select basepoints separated by more than $8K+20$; each chosen face deletes at most $B'_K=C(K+1)^3$ faces, including all three orientations. For $p_K\le1$,
$$
 Q(E_t, L\subset F_i)\le p_K^{l/B'_K}.
\tag{F20.5}
$$
No independence after conditioning on $E_t$ or on a repair is being used. Constants $B_K,B'_K$ can be taken uniform numerical polynomial bounds from counting cubes/faces in coordinate boxes, also when a periodic box is smaller than twice the separation radius.

## Decode the magnetic class from a single adjoint slice

For any spatial adjoint record $A_i$, take a nearest (unweighted Hamming) **closed** spatial face cochain $c_i$ to $\hat b_i(A_i)$ among all closed 2-cochains, not merely the exact class. Set $g(A_i)$ to the magnetic three-bit class of the nearest closed cochains if all minimizers have the same class, and set $g(A_i)=\bot$ otherwise. This finite minimization defines a Borel slice label. Under a lift change all words translate by the same exact 2-cochain; the nearest closed set translates and its magnetic classes are unchanged. Under an adjoint gauge transformation choose lifts of the site gauges and then absorb the individual lift signs; plaquette real parts change sign by the same exact cochain, so the observable is genuinely gauge invariant. At trace zero ties, define arbitrary preferred signs; these are null surfaces at finite coupling and fixed finite lattices because the adjoint law has a density with respect to Haar. The label $\bot$ is retained as a ninth projection, not silently removed.

On $E_t$ the repaired word $b'_i$ is closed. For any minimizer $c_i$, the difference $c_i+b'_i$ is closed spatially. On the spatial dual three-torus, its faces are dual edges and connected components are Eulerian. Each component can be individually toggled in $c_i$ and remain closed, since all magnetic classes are allowed. Minimality forces at least half of the component's edges to be errors $F_i$: if $\gamma$ is a difference component, the Hamming change from toggling it back to $b'_i$ is $2|\gamma\cap F_i|-|\gamma|$, so it must be nonnegative. If $c_i$ has different magnetic class from $b'_i$, a component has nonzero winding and size $s\ge n$. (A connected Eulerian edge set with nonzero homology contains a closed circuit of nonzero winding.) This applies to any minimizer, including a tie of distinct magnetic classes. By F20.5, the probability on $E_t$ that a specified connected $s$-edge support has $\ge s/2$ errors is at most $2^s p_K^{s/(2B'_K)}$. Root count at most $3N\cdot 12^{2(s-1)}$ (degree at most 10, using 12). Define $\theta_K=2\cdot12^2 p_K^{1/(2B'_K)}$. Summing for $s\ge n$ gives
$$
 Q(E_t,\exists\ \text{minimizer of wrong class at slice }i)
 \le 3N\,\frac{\theta_K^n}{1-\theta_K}
 \quad(\theta_K<1).\tag{F20.6}
$$
Two adjacent repair classes are the same. Therefore the **actual** finite-circle adjacent-slice label mismatch has bound
$$
 Q(g(A_t)\ne g(A_{t+1}))\le
 \epsilon_K:=5N r_\beta^K+6N\frac{\theta_K^n}{1-\theta_K}.
 \tag{F20.7}
$$
Likewise the probability of $\bot$ on either specified slice obeys this bound. The estimate does not require every spatial face to have its preferred bits closed, or $Q(db=0)$ to be large. The supplied model has an extensive number of small defects on exponential boxes; the common local repair and minimum weight comparison handle these. The rule is not the earlier exact MAP sign fiber M19.5, which compared exact code labels and relied on Wilson's spatially exact parity. Here the unconstrained adjoint marginal is used throughout.

For instance take $K=\lfloor\beta^{1/4}\rfloor$ (increase $\beta$ to ensure $K\ge4$). For all sufficiently large $\beta$, $\log r_\beta\le-\alpha\beta/8$, $\log p_K\le-\alpha\beta/2$, $B'_K\le C\beta^{3/4}$, whence $\theta_K\le e^{-c\beta^{1/4}}$. Absolute $c>0$ can be very small. Uniformly for $n,P\ge 8K+20$,
$$
 \epsilon_K\le C N[e^{-c\beta^{5/4}}+e^{-cn\beta^{1/4}}].\tag{F20.8}
$$
For every fixed $a>0$ and $b>0$ with $n=e^{a\beta+o(\beta)}$, $u=e^{b\beta+o(\beta)}$, both growing, $u\epsilon_K\to0$. This includes the hypothetical one-loop matched exponents from obstruction19 (not assumed and no claim that these scalings give a continuum). At a fixed microscopic period use a fixed K only when the margin u≥8K+20 permits one (in particular u≥52); no claim for smaller u.

## Positive transfer pinching and *actual* Perron normalization

On the gauge-invariant adjoint slice, let $T=K_{\rm ad}/\lambda_{\rm ad}$ be the original positive compact transfer normalized by its own simple Perron top, from A19.1. Let $G_z$ be multiplication by $1_{g=z}$ for the nine labels. Define the block-diagonal positive compact transfer
$$
 D_g=\sum_{z\in\mathbb F_2^3\cup\{\bot\}}G_z T G_z .
$$
It has norm $r_g\le1$ and nonnegative kernel bounded pointwise by that of $T$ (not an asserted Loewner order). For every integer $u\ge8K+20$ the actual path-kernel representation gives exactly $\operatorname{Tr}D_g^u/\operatorname{Tr}T^u=Q(g(A_i)\text{ constant on the }u\text{-circle})$, including the extra label. Hence this ratio lies between $1-u\epsilon_K$ and 1. At fixed $n,\beta,K$ with the stated size margin, pass $P\to\infty$ first in the pair law. Compactness and a simple positive top give total variation convergence of the two-slice law: the second arc $T^{P-1}$ converges in HS norm to $|\Omega\rangle\langle\Omega|$ and multiply by the HS one-step kernel; this suffices even for Borel labels. In the true stationary Perron measure the mismatch still costs at most $\epsilon_K$. The nonnegative kernel of $T$ then gives $\langle\Omega,D_g\Omega\rangle\ge1-\epsilon_K$. For $\epsilon_K<1$ therefore
$$
 1-u\epsilon_K\le\frac{\operatorname{Tr}(D_g/r_g)^u}{\operatorname{Tr}T^u}
 \le(1-\epsilon_K)^{-u}.\tag{F20.9}
$$
Thus the block separation, with its own normalization, is accurate whenever $u\epsilon_K\to0$, without any bound on either heat or an auxiliary long-period rarity premise. For even $u=2m$, multiplication of nonnegative kernels gives $0\le D_g^m\le T^m$ pointwise. Integrating $(b-a)^2\le b^2-a^2$ proves
$$
 \frac{\|T^m-(D_g/r_g)^m\|_{HS}}{\sqrt{\operatorname{Tr}T^{2m}}}
 \le\sqrt{u\epsilon_K}+[(1-\epsilon_K)^{-m}-1].\tag{F20.10}
$$
This compares actual powers; absolute HS convergence also needs a bounded heat. It separates magnetic blocks, not their individual Perron normalizations or relative free energies. If two different magnetic labels have stationary mass bounded below, their centered indicator functions give a slow adjoint mode by the stationary Dirichlet identity and F20.7; we do not assert that those masses are bounded below or that the mode belongs to the SU(2) neutral sector. The physically relevant block may be the zero-flux one, but proving its normalized dynamics matches Wilson with local defects removed remains open. In particular F20.9 does not show the zero-flux block has small heat or that its Perron top wins the comparison. U-independent local sign probabilities and magnetic-sector isolation cannot exclude a gapless sign-trivial continuous Gaussian control.

## Source and method record

Read the primary de Forcrand–Jahn, [Comparison of SO(3) and SU(2) lattice gauge theory](https://arxiv.org/pdf/hep-lat/0211004), pp. 5–7, eqs. (8), (13)–(17): local sign monopoles and plane-product magnetic flux, with averaging over planes and a threshold; flux can vary with planes. Their numerical/naive-universality discussion is not a rigorous matching theorem. Our classifier instead minimizes Hamming distance over all spatial magnetic classes, and obtains a quantitative adjacent-time bound at growing volumes using F20.1. Read Dennis–Kitaev–Landahl–Preskill [Topological quantum memory](https://arxiv.org/pdf/quant-ph/0110143), the minimum-weight recovery discussion in Sec. V (pp. 17–20), particularly eqs. (47)–(52). Their local errors and homology counting motivate the half-error test, but their noise is not the correlated Wilson field. F20.2–5 explicitly pay the Wilson joint mark cost and the loss from greedy separation. Scoped GitHub search on main for magnetic flux monopole decoder (no hits), open PRs for magnetic and Wilson (three broad unrelated planning/recovery/consolidation hits), and earlier research notes: prior attempt map19 used a different exact-class MAP; no current result providing this repair-and-pinching estimate was identified in the scoped reading. No priority claim.

Re-read the exact saved [OpenAI](reading-openai.md) and [Alpöge](reading-alpoge.md) records separately. In OpenAI math pin d8a83e95f2784780115951f4e26343f0de305676 read Euclidean intro.tex 12–118 (common index, product/direct-sum and incompatible averaged ranks); arithmetic main.tex 432–520 (identity blocks and surviving minors), 2013–2064 (modular approximation, correction entropy and existence of a modular spectral flat), 6991–7084 (abelian code rank as a quotient); adelic 368–459 (height inequality with compatible local norms), simultaneous 683–864 (one diagonal compatible law for all scales and joint midpoint), Dedekind 444–512 (digit masked by an independently varied second digit), 5813–5970 (fixed sensors, nonzero sectors, copy count and binomial occurrence cost). Those arithmetic hypotheses are not available here. The concrete comparison is instead one quotient label after simultaneous correction of the two observations, with a counted loss for selecting the source of every separated error. No conditioning on both a label and its independent masking variable is allowed to manufacture residual freedom.

Separately read Alpöge's [original November outline](https://alpo.ge/remark.pdf), p. 1 and p. 4 items 8–10,12,14–16 (iterated theta lifts of square-root depth, norm/divisibility, common Bessel period, extra averaging); the distinct [December project-zeros checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html), lines 0–23, report all target checks passing. From the unofficial mirror pinned e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92 re-read M40988 w155627/w873176; M29208 w238839,w536640,w761053; M71675 w354439/w327258 (number field, prime-ideal norms, constrained alphabets and approximation failure), M56340 w621260 (five input predicates and square-scale difference), M62381 w525077 (square-root ceiling, logarithmic cost only for $\delta<1/2$), M98999 w979540/w938360/w774344 (nonnegative subset enlargement and displaced arguments), M13249 w528948/w442776; M58923 w085564; M87040 w937773; M80051 w012975. No matching of mirror to official tarball or replay of Lean closure was performed here. The common period is the same actual adjoint thermal circle in F20.7–10, not a separately normalized sample for each cut. The local comparison cost adds for genuinely independent whole experiments; it is not gained by repeated observations in one experiment. Number-theoretic results are not premises of this derivation.

The [finite diagnostics](flux20.py) check closure repair geometry, component disagreement logic including ties, and an exact finite-state positive pinching/normalization control. The same-lineage adversarial reader found no blocking step in F20.1–10, subject to the stated margins and inherited tilt. These diagnostics and that reading are not independent proof certification. Next concrete obligation: use the now stable decoded magnetic flux zero block to compare *locally decorated* constrained Wilson and actual continuous adjoint transfer after stationary pressure subtraction, or directly control the continuous heat and a nontrivial matched reconstruction. The overall SU(2) and general compact simple-group objectives remain open.
