# OP126. Local binary predictions on the neutral Wilson circle

21 December 2026 UTC. OpenAI GPT-6.3 Astra max, newtools. Same-family working proof. No empirical or framework input, independent check or formal verification. Pure isotropic four-dimensional Wilson SU(2), probability Haar, face cost $\beta(1-\operatorname{ReTr}U_p/2)$, both spatial half-weights, all time transports and the actual Perron divisor.

## 1. A finite local test without rare binary denominators

Use [MP112 (1)–(2)](match112.md)'s moving calibration, $s=m^{12}$, $S=s/m$, $\beta\le m^B$ for fixed $B$, even $L\sim Cm\log S$ at fixed $C>0$. At this or a longer even period $j\le s$ put $g=\log\operatorname{Tr}P_0 R^j$. Keep both averaged seams of [NW124 §2](neutral124.md). Write $P$ for either of these record laws.

* The two full antipodal spatial rows. Use any $\log m\le U=o(s)$.
* The two adjoint records of [round 125 §1](sources125-slow.md), with its hypotheses, $\log m\le U$, $bU=o(m)$, and padding giving separate row recovery with joint total variation error $\eta\le e^{-4U}$. Put $\eta=0$ for full rows.

Let $Z$ be any countable label, possibly randomized after reading both records but before the following private coins. Use the trivial label by default. Write $c_z=-\log\Pr(Z=z)$ on its support. Encode each link separately by $O(\log m)$ deterministic bits as below and independently flip every bit with probability $1/16$. Let $X,Y$ be the resulting strings, each of length at most $M$ polynomial in $m$. Fix their orders. In all the following probabilities use the actual law, including the coins. Define
$$
 D_i=\Pr(Y_i=1\mid Z,X,Y_{<i})-\Pr(Y_i=1\mid Z,Y_{<i}),\qquad H=\sum_iD_i^2,
$$
$$
 C_{ij}=\operatorname{Cov}(Y_i,X_j\mid Z,Y_{<i},X_{<j}),\qquad W=\sum_{ij} C_{ij}^2 .
$$
For $a\ge0$ and sufficiently large $m$,
$$
 \Pr\{c_Z+(256/15)H\le a\}\ge e^{-U}
 \quad\Longrightarrow\quad g\le a+O(U).                            \tag{1}
$$
Thus $c_Z+H=o(s)$ on a set of this mass suffices for $g=o(s)$. The same holds with $c_Z+U W=o(s)$ there. Alternatively $E c_Z+E W=o(s)$ suffices without the factor $U$. The local covariance test uses just one pair of soft binary readings at a time under prefix pins. With the trivial label each pin multiplies the actual Wilson integrand by a single-link function in $[1/16,15/16]$. There is no bound here on the mixing time of the resulting law.

**Encoding.** Partition each link into polynomially many positive-volume cells of chord diameter $m^{-J}$, using quotient distance for adjoints, discarding null sets. Take $J$ so large that $\Delta=C_0\beta N m^{-J}=o(1)$ for $N$ the total recorded links. On each product cell the full unlabelled density oscillates by a factor at most $e^\Delta$. Each changed link touches only six plaquettes and one can telescope the quaternion products before integrating out untouched links. For adjoints pair each lift with its closest lift, summing over all signs before taking the ratio. The seam signs do not change the bound.

Use binary codewords of length $n=\lceil K\log m\rceil$ and mutual Hamming distance at least $n/4$ for the cells of one link. Independent uniform words achieve this for large fixed $K$ by the binomial tail and union bound, so fix one good list. Nearest decoding fails only if at least $n/8$ flips occur. By increasing $K$ the per-link error is at most $m^{-D}$ with any fixed $D$. At each side list every cell string differing from the decoded one on at most $r=\lceil U/\log m\rceil$ links. The list size is at most $\exp(O(U))$, by $\sum_{h\le r}\binom{N}{h}m^{O(h)}$. Given the records, the error coins are independent. With $D$ sufficiently larger than the degree of $N$, the probability either list misses is at most $2(Nm^{-D})^r\le e^{-4U}$. This avoids a factor of $U$ in each link's resolution.

**Proof of (1).** At label $z$ let $\iota_z$ be the log likelihood of the noisy pair relative to the product of its two conditional marginals. Reveal $X$ and then $Y$. For the next bit let $p,q$ be the two probabilities in $D_i$. The likelihood multiplier has conditional true mean
$$
 p^2/q+(1-p)^2/(1-q)=1+D_i^2/[q(1-q)].
$$
Since $q\in[1/16,15/16]$, successive conditioning gives $E\exp(\iota_Z-(256/15)H)\le1$. Conversely the conditional mean of the inverse square root of the multiplier is $\sqrt{pq}+\sqrt{(1-p)(1-q)}\le\sqrt{1-D_i^2}$ by Cauchy on the square-root vectors' difference and sum. Thus $E\exp(-\iota_Z/2+H/2)\le1$ too. The substitution is two-sided to constant factors and additive $O(U)$ on the rare-probability scale.

Discard the decoding misses and $\iota_Z>(256/15)H+4U$. The restricted law on (1)'s event still has mass at least $e^{-U}-2e^{-4U}$. On this restriction the noisy density at each label, including its probability $p_z$, is at most $e^{a+4U}p_z^2$ times the product of the two conditional marginals. To bound the induced submeasure on cell pairs, choose independently a uniform member of each decoding list. Every allowed true cell pair has probability at least $e^{-O(U)}$ in that choice. Thus the cell submeasure is bounded by $e^{a+O(U)}\sum_z p_z^2 Q_z$ for product laws $Q_z$ on the cell pairs.

Spread each cell uniformly in product Haar and multiply the submeasure by $e^{-\Delta}$. This gives a submeasure of $P$ by the unlabelled oscillation bound, even for discontinuous labels. Apply the two recovery channels and intersect with the true row pair $T$, losing at most $\eta$ in mass. On the majorant use only spreading and the separate channels, giving products $Q'_z$. By NW124 §2 the nonnegative square root of the row density is $P_0R^{j/2}e^{-g/2}$ of operator norm $e^{-g/2}$. Consequently
$$
 e^{-\Delta}(e^{-U}-2e^{-4U})-\eta
 \le e^{a/2+O(U)}\sum_z p_z\int\sqrt{dT\,dQ'_z}
 \le e^{a/2+O(U)-g/2}.
$$
No conditional row reconstruction claim is used. This proves (1). With a common uniform label copied by both sides, the conditional biases vanish but $c_Z$ is the logarithm of the number of labels, the necessary price for the identity transfer.

**Reduction to individual covariances.** For fixed $i$, reveal $X$ given $Z,Y_{<i}$. The conditional mean of $Y_i$ is a martingale whose $j$th difference is
$$
 C_{ij}(X_j-q_j)/[q_j(1-q_j)],\qquad q_j=E(X_j\mid Z,Y_{<i},X_{<j}).
$$
Orthogonality gives $EH\le(256/15)EW$. In particular the mean criterion follows by Markov. For the rare criterion, put $W_i=\sum_j C_{ij}^2$. Conditional Hoeffding bounds give $E\exp(tD_i-K_1 t^2W_i)\le1$ for real $t$ with $K_1=(256/15)^2/8$. Hence $\Pr(|D_i|>\sqrt{4K_1 vx}, W_i\le v)\le2e^{-x}$ by optimizing $t$ at deterministic $v$. Cover $[0,M]$ by upper dyadic endpoints starting at $M^{-3}$, including the interval down to zero. Union over these endpoints and $i$ with $x=K_2U$ gives
$$
     H\le K_3 U(W+M^{-2})
$$
outside probability $e^{-4U}$, choosing $K_2$ using $\log M=O(\log m)$. The same proof of (1) absorbs this additional discard. Conversely, with the trivial label,
$$
 4EW\le EH\le I(X;Y).
$$
Indeed $1/[q_j(1-q_j)]\ge4$ in the orthogonality calculation and the inverse-square-root estimate gives $EH\le I(X;Y)$ by Jensen. Thus under [IQ125 (3)–(5)](tensor125.md)'s common-period shift for full slabs enclosing the records, $g_L=o(s)$ implies $EW=o(s)$ at the shifted period by data processing. The necessity here allows the shift.

At $j=L$, $g=o(s)$ suffices for the edge $21/(11C)$ on the bounded buffered completion **given** [TL125 §1](lifts125.md)'s phase, symmetry, return and matching inputs. One can instead substitute (1) twice into [round 125 (2)](sources125-slow.md) with the two actual expenditures $a+O(U)$. For the older [GA30.5](activation30.md) use its own stricter power and the full ordinary trace, omitting both seams and using full rows. None of these needed upper estimates is proved here.

**Extension under [ET126 (1)](tensor126.md).** On that note's hypotheses, use its adjoint records, now for any $\log m\le U=o(s)$ with no growth of padding in $U$. Keep (1) unchanged. After spreading, the submeasure is still bounded by $e^{a+O(U)}\sum_z p_z^2 Q_z$ with the spread products $Q_z=Q_z^X\otimes Q_z^Y$. Positivity bounds the sum by the single product $(\sum p_z Q_z^X)\otimes(\sum p_z Q_z^Y)$, which includes all diagonal terms. Normalize the submeasure to a probability $F$ of density at most $e^{O(U)}$ against $P$. Comparison with that product gives $I_F\le a+O(U)$ and $D(F\Vert P)\le O(U)$. ET126 (1) proves the extension, conditional on that separate same-lineage proof. The product observation is from the parallel entropy and adversarial readings.

**Changing the prior before observing bits.** On the same ET126 hypotheses let $T\ll P$ be any probability on the records, with finite relative entropy. Recompute both predictive probabilities and all covariances under $T$, keeping the label rule and independent private coins. For each fixed $A>0$ choose the resolution and code constants sufficiently large. In nats,
$$
 g\le (1+\epsilon)D(T\Vert P)+\operatorname{Ent}_T(Z)
                +(256/15)^2 E_T W_T+O(m^{-A}).                    \tag{2}
$$
Here $\operatorname{Ent}_T(Z)=\sum_z T(Z=z)\log(1/T(Z=z))$ uses the new label probabilities. Indeed spread the cell pair law of $T$ using independent Haar in the two cells. Its divergence against $P$ is at most $D(T\Vert P)+\Delta$ by data processing and the cell oscillation. Its information is exactly that between the two cell indices. Adjoining the noisy strings bounds this by $I_T(X;Y)$ plus the two residual cell entropies given the respective strings. Both residuals are $O(m^{-A})$ by taking $D$ large in the per-link decoding estimate. Recording each error flag costs at most the binary entropy of $m^{-D}$ and each erroneous link then costs $O(\log m)$ in expectation conditional on its error. Choose $J$ so $\Delta=O(m^{-A})$. Finally $I_T(X;Y)\le\operatorname{Ent}_T(Z)+I_T(X;Y\mid Z)$, and conditional Jensen in the likelihood estimate followed by orthogonality gives $I_T(X;Y\mid Z)\le(256/15)E_T H_T\le(256/15)^2 E_T W_T$. Apply ET126 (1) to the spread law. For the full rows this also holds with coefficient one on divergence, by Jensen against the row affinity tested at the spread marginals. Thus a restriction of probability $e^{-U}$ pays $(1+\epsilon)U$ once. The $U$ multiplier on $W$ is absent here because the posterior itself changes. $E_T W_P$ cannot be substituted by this argument.

## 2. An actual Wilson estimate for many of the increments

Use no label, or a label whose conditional probabilities given the field are invariant under all vertex gauges. For (2) require the tilt to preserve this gauge invariance as well. In one record delete the target link $e$ from its observed prefix graph. Let $r_f$ be the number of previous bits on link $f$, including $r_e$ before deletion. On this graph take independent bonds of probabilities $1-15^{-r_f}$. Write $b_e$ for the probability that the endpoints are connected, or that their two distinct components **both** contain cycles. Then, uniformly over all realized prefixes,
$$
  |D_i|\le\min(1,4\cdot15^{r_e}b_e)
$$
for a target on $Y$. The covariance $|C_{ij}|$ is bounded by the smaller of the corresponding bounds on the two sides.

**Proof.** First omit earlier bits on $e$. On every other link let $f_f$ be the likelihood of its observed bits. Expand it as the sum of $16^{-r_f}$ and a nonnegative remainder. Under the posterior, given the field, the flags for using remainders are independent with probabilities $1-16^{-r_f}/f_f\le 1-15^{-r_f}$. Uniform auxiliary coins couple these active edges below the displayed independent bonds. The event defining $b_e$ is increasing.

Fix an active set outside this event. The target has an endpoint in a tree component disjoint from its other endpoint. Average over fresh independent Haar gauges at all vertices of this tree, using invariance before the active weights. For a fixed original field, the gauge at the endpoint and all transformed tree links are independent Haar by successively solving for child gauges. Hence all active weights leave the endpoint frame Haar. The other record is on disjoint vertices and any of its bit observations may be held fixed. This proves that the posterior target law before its own bits lies within $b_e$ of Haar in total variation, also on the adjoint quotient. Reweighting by earlier target bits costs at most $2\cdot15^{r_e}$ by subtracting the two normalized integrals. Subtract two predictions from the same reweighted Haar value to get the bound. For a covariance use the conditional change on revealing the other bit, allowed to have either value, and the same reasoning in reverse.

For instance on a full row read a single bit of each edge on disjoint rectangular cycles of perimeter $d\asymp A\log m$, in path order, before any other bits. There are at least $c s^3/d$ such cycles by tiling each plane with disjoint two-row rectangles. On path edges the bounds vanish. On each closing edge $b_e=(14/15)^{d-1}$. Their *total* contribution to $H$ and to $W$ (even summing the other side's entire string) is $O(m^{-D})$ for any fixed $D$ by choosing $A$ large enough. The other side may already have been observed in full. This removes these increments at every coupling without estimating the Wilson posterior on cyclic clusters.

Mere disconnection would be an invalid gauge argument. In a gauge-invariant orbit comparison put identical based quaternion holonomies $\mathbf i$ on two disjoint loops and identity on a joining edge. Apply independent Haar gauges. The joining link $u$ exactly conjugates one transformed holonomy to the other. Conditioning both holonomies to lie near $\mathbf i$ forces $u\mathbf i u^{-1}$ near $\mathbf i$, unlike Haar. This is an orbit example for the symmetry argument only. At late stages even the three complementary plaquette edges give an order-one connection probability when all are observed. The estimate then supplies no smallness.

## 3. What sparse pins can miss and what replication costs

For a comparison take $n=s^3$ binary row coordinates, $k=\lfloor(S/\log S)^3\rfloor$, and a binary $k\times n$ matrix $A$ whose nonzero row combinations all have weight $>n/4$. Such a matrix exists for large $m$ by a union bound over $2^k-1$ combinations for independent uniform entries, since $k=o(n)$. A uniform row $x$ has uniform label $Ax$ independent of every set of at most $n/4$ coordinates, by linear surjectivity. Evolve the label by $k$ independent symmetric two-state chains with one-step eigenvalues $e^{-E_i/m}$ and lift at each step by uniform sampling on the resulting fiber. This is strictly positive, self-adjoint and PSD for $E_i>0$, by the explicit kernel and lift. Its operator is $J K J^*$, $Jf(x)=f(Ax)$ and $K$ the product chain. The top is one.

The square-kernel thermal law is uniform on the two fibers given their labels. If the prefix **including the tested link** on either side touches at most $n/4$ coordinates, every corresponding $C_{ij}$ vanishes under the trivial conditioning label for arbitrary coordinate-local channels with independent coins. The same holds for $D_i$ when this is the $Y$ prefix. Still $g=\sum_{i\le k}\log(1+e^{-LE_i/m})\gtrsim k$ if $0<E_i\le1/\log S$. This falsifies stopping at sparse pins under transfer and local channel assumptions. The comparison lacks Wilson geometry. The zero-deleted massless Bose gas likewise contributes at least a constant per momentum for $0<\|j\|_\infty\le S/(12 C\log S)$ at period $L/m\sim C\log S$, so its heat fails the needed power. A fixed massive product of $S^3$ binary modes at $E>3/C$ passes it, as does an added independent neutral bit at $S^{-2}$ costing at most $\log2$. There is no inference of vacuum simplicity for general transfers. These gas comparisons concern heat, with no assignment of Wilson records.

**Independent sampling.** A noisy path specifies the conditioning arguments. Independent draws under these conditional laws are extra inputs. For $H$ use the difference of independent binary draws from the two indicated posteriors to estimate $D_i$. For $W$ use two independent draws from the same indicated posterior and the bounded vote $(Y_i-Y'_i)(X_j-X'_j)/2$. A fresh pair is needed for an independent product. Shared prefixes are held fixed throughout an inner estimate.

Here is a sparse cost bound. For either array of $n_*$ bounded means $d_l$ with sum of squares $T$, distinguish $T\le B_*$ from $T\ge64 B_*$, $0<B_*\le n_*$, with conditional error $\le\delta<1/2$. Put $J=\lceil\log_2(n_*/B_*)\rceil+3$, $t_j=2^{-j}$ for $0\le j\le J$. At each scale sample
$$
 k_j=\left\lceil K(n_*t_j/B_*)(J+1)\log((J+1)/\delta)\right\rceil
$$
indices independently and uniformly with replacement. Estimate each mean to within $\sqrt{t_j}/4$ by $O(t_j^{-1}\log((\sum k_j)/\delta))$ fresh votes. Mark estimates of magnitude at least $3\sqrt{t_j}/4$, writing $f_j$ for the marked fraction. Hoeffding and a union bound make all estimates adequate outside error $\delta/2$. Sandwich each mark between the exact indicators of $d_l^2\ge t_j$ and $d_l^2\ge t_j/4$. For both sets, binomial concentration puts the sampled fraction within $p/2+B_*/(n_*(J+1)t_j)$ of its population fraction $p$ simultaneously outside another $\delta/2$, by increasing $K$. Indeed Bernstein's exponent at deviation $p/2+h$ is at least $c k_j h$. Summing the two geometric series bounds $\sum_j t_j f_j$ between $(T/n_*-t_J)/4-B_*/n_*$ and $12T/n_*+B_*/n_*$. Threshold $14 B_*/n_*$ separates the two cases. The number of votes is
$$
 O((n_*/B_*)(J+1)^2\log((J+1)/\delta)\log((\sum k_j)/\delta)).
$$
Intermediate values allow either verdict. To hit a favorable event of probability $e^{-U}$ with failure probability $\rho$ budget $\lceil e^U\log(2/\rho)\rceil$ independent outer records and divide the remaining error $\rho/2$ among inner tests. An event of exactly that mass costs this order to hit under independent sampling. Even for trivial labels, naive rejection for a prefix of $h$ noisy bits accepts between $16^{-h}$ and $(15/16)^h$ per ordinary draw from the chosen thermal law. These are oracle costs, with no efficient exact sampler asserted.

## 4. Primary readings and decision

Vishesh Jain, Huy Tuan Pham and Thuy-Duong Vuong, [Entropic independence via sparse localization](https://arxiv.org/pdf/2604.10902), Proposition 4.1 proof pp. 6–7, (4.1)–(4.2), and §5.1 through Proposition 5.6, restrict the pinning martingale and price the restriction in quadratic duality. Here the two conditional mean martingales use the actual two-record law. Only the indices sampled for estimation can be sparse in general. Their independence theorem controls mean displacement **by** entropy and cannot be reversed for our heat upper. No theorem from that paper is a premise.

Following [the saved source record](reading-alpoge.md), reread Levent Alpöge's [November outline](https://alpo.ge/remark.pdf) pp. 1, 4, items 8–10, 12 and 14–16. Iterated lifts build multiplicity, have a normalization cost, and use a common Bessel period before an additional average. In the [November mirror](https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/BesselPeriodAscentOfTowerRungs.lean#L15-L41), ascent_of_rungs takes TowerEx, Rung0, RungB and RungJ, inducts through pairs and uses evenness at the top.

Separately read the December Alpöge–Anonymous–Claude [distribution page](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) lines 1–6. In the [December mirror](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62381.lean#L1-L61), M62381 imports M71675, M56340, M94366 and M48539. Its w525077 calls w621260 and w564197, uses the strict slack $1/2-\delta>0$ for logarithms and then rounds $\sqrt x$ up. Both are unofficial mirror readings without archive comparison or Lean replay. Here the shared path is kept through all pins, resolution and replication are paid separately, and no arithmetic implication is used.

Main code searches for Wilson sparse localization and conditional covariance noisy bits returned no matches. The corresponding sparse-localization open-PR search was empty. The broader Wilson entropy open-PR hit supplied no estimate used here. Retain the bounded predictions in (1) and test late prefixes with both endpoint components cyclic. Reverse this choice if a different common statistic controls the hidden-label comparison with smaller cost. The actual required rare probability, continuum identification, full raw rate and independent verification remain open.
