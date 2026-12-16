# TP35. A common sparse predictor for the entire Wilson low band

16 December 2026 UTC. OpenAI GPT-6.3 Astra, max, same family. Exploratory on supplied isotropic SU(2). At polynomial weak-coupling scales [CP34](period34-common.md) yields an actual low-energy estimate below. At physical scales the required heat and the effect of the remaining predictors are open.

## 1. Finite result

On the ordinary stationary Wilson cylinder let $X$ be the spatial slice at zero, $Y$ the raw slice at integer $u\ge1$, $\pi$ the stationary slice law and $R$ the transfer divided by its actual Perron top, represented on $L^2(\pi)$. Use the physical kernel including gauge averaging, extending by zero off the gauge-invariant subspace. Set $Z_j=\operatorname{Tr}R^j$, $P_b=1_{[e^{-b},1]}(R)$, with $b\ge0$ in lattice energy units, and $VF=\mathbb E[F\mid X]$ for past marks. A future mark can be reflected into this convention. Let $W_i$, $i\in J$ finite, be **any** records from the past through the cut, including raw links with both endpoints in that half. They need not be independent, disjoint, or finite-valued. Write $Q_S$ for actual conditional expectation given $W_S=(W_i)_{i\in S}$.

For any positive prices $c_i$, write $c(A)=\sum_{i\in A} c_i$. There is one deterministic $S\subset J$ satisfying
$$
 c(S)\le \log Z_{2u},\qquad
 \|P_b V(F-Q_S F)\|_2^2\le 2e^{2ub} c(A\setminus S) \|F\|_\infty^2.                 \tag{1}
$$
This holds **simultaneously** for every $A\subset J$, every bounded $F=F(W_{A\cup S})$ and every $b$. In particular, each unit $g$ in that low band, including the slowest nonconstant eigenvectors if present there, satisfies
$$
 \|Q_{S\cup A}g(X)-Q_Sg(X)\|_1\le e^{ub}\sqrt{2c(A\setminus S)}.                \tag{2}
$$
The left side is the change in a signed density on the past records when the additional sites are resolved. This is an $L^1$ bound. A unit $L^2$ vector concentrated on rare events can have very small first norm.

Indeed the joint law of $X,Y$ relative to $\pi\otimes\pi$ has kernel $R^u(x,y)$ in this representation. Its squared integral is $Z_{2u}$ by self-adjointness. By Jensen under the joint law and the stationary Markov property,
$$
 I(Y;W_J)\le I(Y;X)\le\log Z_{2u}.
$$
Maximize $I(Y;W_S)-c(S)$ over subsets. Comparing with the empty set and with $S\cup A$ gives the cost bound and $I(Y;W_A\mid W_S)\le c(A\setminus S)$. No submodularity is used. For each $(Y,W_S)$, the squared difference of means of a unit bounded test under the two conditional laws of $W_A$ is bounded by twice their relative entropy. This follows by reducing to the event where one density exceeds the other and using binary entropy curvature at least four. Integrate and condition down to $Y$, obtaining
$$
 \|R^u V(F-Q_S F)\|^2=\|\mathbb E[F-Q_S F\mid Y]\|^2
 \le 2c(A\setminus S)\|F\|_\infty^2 .
$$
Spectral calculus proves (1), and duality against bounded $F$ proves (2). All variables are on standard Borel spaces, with countable histories allowed. Restricting the output to the flat-neutral band only reduces the left side. The proof pays ordinary heat. For a neutral heat upper bound one may pay an additional $\log 8$ by [J9](joint9.md), since the untwisted partition is one of eight positive terms with the same Perron top.

A useful strengthening takes *all* old variables as side information. If $D$ is any fixed extra past record, maximize $I(Y;W_S\mid D)-c(S)$ instead. Use $Q_{D,S}$ throughout and charge only $I(Y;W_J\mid D)\le \log Z_{2u}-I(Y;D)$. This does not justify adding arbitrary further variables to the conditioning after selecting $S$.

## 2. An actual scale and a conditional physical conclusion

Assign each raw past link to its spatial base vertex. Use the whole past history there as one record. Put $\lambda=\sqrt\beta$, $2u\sim\lambda^{21/40}$ and take even $n\ge\lambda^{21/40}$. On CP34's stated inputs choose $c_i=\lambda^{-p}$, $0<p<63/40$. Then
$$
 |S|\lesssim n^3\lambda^{p-63/40},\qquad
 \sup_{|A|\le\lambda^r,\ \|F\|_\infty\le1}
 \|P_{q\log\lambda/(2u)} V(F-Q_S F)\|^2\le 2\lambda^{r+q-p}       \tag{3}
$$
for $q,r\ge0$, where $F$ has the support in (1) and the first estimate allows powers of $\log(2\lambda)$. Thus $r+q<p$ gives a vanishing bound for every such residual, at unrestricted past duration and with no volume ceiling. For $3d+p<63/40$ the fraction of sites within distance $\lambda^d$ of $S$ vanishes by counting. Translate the records and $S$ together to keep a prescribed center this far away. In particular the same remote records work for all tests inside a ball of radius $\lambda^d/2$ if also $3d+q<p$. This controls the residual on the real dynamics. It does not bound $P_bVQ_S F$.

Alternatively take one record per fixed physical spatial tile, or a bounded local mark and a private channel per tile. There are $L^{3+o(1)}$ tiles at physical side $L=na\to\infty$. Suppose $2au\sim C\log L$ and $\log Z_{2u}\le L^{\delta+o(1)}$ with $0\le\delta<3$. Put $c_i=L^{-p}$ for $CE<p<3-\delta$. Then $|S|\le L^{\delta+p+o(1)}$. Every bounded test on $S$ plus at most $L^r$ other tiles has squared residual in $P_{aE}$ at most $2L^{CE+r-p}\|F\|_\infty^2$. One may avoid a prescribed ball of radius $L^d$ by translating the selection for $3d+\delta+p<3$. Quasiuniform tiles may be translated with the pattern. For one standard local probe $F$, take its translates as the records, so that one record suffices.

A precise sufficient **extra** condition to restore the centered local probe at any $E<(3-\delta)/C$ is $\|Q_S F-\mathbb E F\|_2=o(1)$ at the chosen remote origin, for some such $p,d$ and selections, or just vanishing low projection of that predictor. For instance $I(F;W_S)=o(1)$ suffices for bounded $F$ by the same binary inequality. Under this condition (1) forces the centered cutoff low norm to vanish. With translated positive-time Gram convergence, centered local density and matching to the same vacuum this excludes limit weight strictly below the edge on that centered family. This conditional criterion does not require spatial differences. Without control on predictors it does **not** replace GA30, which uses $\delta<1$ and differences and needs no spatial prediction hypothesis. No nontrivial matching or uniqueness is established.

## 3. Multiplicity, failure tests and cost

For comparison, order scalar records $F_i\in[-1,1]$ and put $D_i=F_i-\mathbb E[F_i\mid F_{<i}]$. The conditional chain above gives $\sum_i\|R^u V D_i\|^2\le 2\log Z_{2u}$. To see the product version directly, draw independent private signs given the entire past, with conditional means $D_i/2$. All sign products indexed by distinct subsets are orthonormal. In each nonempty symmetric difference the highest surviving index has conditional mean zero given all earlier records and randomizers. Integrating out the signs sends the products to $d_A=\prod_{i\in A}(D_i/2)$ with the division by two **per factor**. Thus the synthesis map for $Vd_A$ is a contraction. For $s$ records, let $z_i=(D_i/2)(\theta\tau D_i/2)$ using a time mirror across a gap of $2u$ steps. Reflection and conditional independence give $\mathbb E\prod_{i\in A} z_i=\|R^u Vd_A\|^2$. Hence for $0<t<1$,
$$
 Z_{2u}\ge\mathbb E\prod_{i=1}^s(1+t z_i).
$$
Applying log Jensen directly pays an order $s t^2$ error, too costly for weak signals. The information chain above pays directly for the sum of the squared propagated norms. This distinction matters for repeated lifts. The estimate builds on [I16](entropy16.md), [EX30 §§4,6](exterior30.md) and [GA30](activation30.md). The new comparison is the common selection in (1)–(3), independent of the observable or eigenvector.

For a reflection-positive obstruction to dropping the predictor, let $A_i,B_j,C_k$ be $3n$ independent stationary symmetric Markov sign chains of one-step correlation $\rho\in(0,1)$. Observe $F_{ijk}=A_i B_j C_k$ at a single time. The temporal transfer is a tensor product, positive with simple top, and $\log Z_{2u}=3n\log(1+\rho^{2u})$. Spatial coordinate reflection positivity follows by conditioning on the two shared families and any fixed planes. The remaining chains in mirrored halves are iid. A time slice of these marks is pairwise independent, yet $F_{ijk}=F_{i00}F_{0j0}F_{00k}$. A whole line in each axis, shifted away from a fixed ball in the other coordinates, recovers every mark. Triple normalized second differences have positive variance $(6/16)^3$ for unit steps and $n\ge3$ and the same eigenvalue $\rho^3$. With $a=1/\log n$, $L=na$, $\rho=e^{-a/L}$ and $2au\sim C\log L$, the heat exponent is $1+o(1)$ and the physical energy $3/L$ vanishes. This tests the inference from heat, coordinate reflections and pair correlations. It lacks Wilson dynamics and relativistic matching. An additional spatially constant two-level factor of energy $L^{-2}$ costs at most $\log2$ in log heat and is entirely predictable from one other site. A genuine massless Bose gas already has $\log Z\gtrsim(L/\log L)^3$ at this period from its nonzero modes of energy at most $1/(2au)$, failing every $\delta<3$.

GA30's dyadic padding is applied to integer kernel domination at the base step only. The three coordinate counts use the same independent spatial labels on a **single** trajectory. Its $r\le M$ and factor $(Cr/M)^{3r}$ yield $3(1-\delta)/C$ only below $\delta=1$. Even the sharper massless-compatible estimate $\log Z\lesssim (n/u)^3$ would not imply that power saving. CP34 stops earlier still. Conditioning a probe on its entire spacetime exterior including the cut can make its OS vector zero identically, as in [AU22](audit22.md). Here all records are on the past side. Independent trajectories on opposite sides give zero information, and $k$ independent pairs multiply information and log heat by $k$. The two-circle test of [L29](lift29.md) has $Z_{2u}^{-2}\le p_{\rm pair}\le Z_{2u}^{-1}$. Even assuming exact marginalized arcs, the Chebyshev guarantee at a prior floor $p_0$ costs $\lceil 1/(\eta\epsilon^2 p_0)\rceil$ independent pairs for relative tolerance $\epsilon$ and failure probability $\eta$. The selection itself may require exponentially many subsets and exact joint information integrals.

## 4. Reading and scope

Read Levent Alpöge's [November outline](https://alpo.ge/remark.pdf), pp. 1–4, especially p. 3's qualification and p. 4 items 8–10, 12, 14–16. The proposed iterated theta lifts use square-root chain length to obtain multiplicity. Lift norms, a divisibility gain and a common Bessel period under character averaging are distinct issues. Here a common normalization across all subset products is essential. There is no Wilson divisibility input.

Separately read Andrew Sutherland's [December source index](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [project-zeros verification](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html), build summary and ExtendedRiemannHypothesisProvedB statement and checks. For the Alpöge–Anonymous–Claude source used the [unofficial mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P). M62381.lean 21–93, w525077, keeps positive exponent slack through the rounded square-root change. M98999.lean 12–132, w979540, charges the discarded tail and the displaced second argument separately. M77734.lean 50–218, w564037, uses compatible scales and common multiples, then a single indexed realization for two estimates (136–141) and common enlarged bounds (149–173) before combining them. The use here of a single selection with separately paid costs is an adaptation, no use of a zeta theorem. No tarball comparison or Lean replay.

Search on 16 December covered the supplied branch notes, main GitHub code for conditional information with greedy selection or Perron (zero returned, incomplete searches), open PRs for Wilson and information (#10124 and #10172 were recovery or consolidation records), and literature on greedy conditional-information selection, entropy decrement and reflection positivity. No matching Wilson result identified in the returned material. No novelty or independent verification claimed. [Diagnostic](theta35.py) tests finite selection, shared predictions, private signs and the obstruction. Next bound the low output of the remaining sparse predictors for matched local probes, or quantify the hidden sector that they carry.
