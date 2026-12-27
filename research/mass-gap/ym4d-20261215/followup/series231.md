# RS231. Exponential suppression outside the individual collar readings

27 December 2026 UTC. Use the true isotropic SU(2) Wilson law, geometry and working inputs of [RA231](rare231.md) on each of $k$ disjoint nested cubical collars. Write $S_0,\ldots,S_k$ for the full tangential link records at concentric separating surfaces ordered from inside out, with collar $j$ between $S_{j-1}$ and $S_j$ and both clearances at least $b_0+1$. We use one collar at a time. The observed adjoints can still transmit everything.

## 1. A loss for the hidden part

Let $F$ be any raw $L^2$ reading on or inside $S_0$, and let $Y$ be the whole exterior including $S_k$. Put
$$
        e_j(F)=\|G_j E(F\mid Z_j)\|_2,\qquad
        \eta=\max_j C r_j^3 d_j e^{-c\beta d_j}<1/4
$$
using the unrounded RA231 record $Z_j$ and success indicator $G_j$. Increase $C$ to cover the error of RA231 (4c). Then
$$
             \|E(F\mid Y)\|_2
              \le \eta^k\|F\|_2+\sum_{j=1}^k\eta^{k-j}e_j(F).       \tag{1}
$$
Indeed let $F_j=E(F\mid S_j)$. Wilson separation gives $E(F\mid Y)=F_k$, $F_j=E(F_{j-1}\mid S_j)$ and $E(F_{j-1}\mid Z_j)=E(F\mid Z_j)$. Apply RA231 (4c) with $F_{j-1}$ and the whole next surface. Iterate, starting with $\|F_0\|\le\|F\|$. At no step is the collar estimate required conditional on the observed adjoints of the other collars.

At inverse spacing $m$ suppose $\beta\ge c_*\log m$, all radii are comparable to $m$, and take a common fixed $d$ sufficiently large. Then $\eta\le m^{-J}$ for any prescribed $J>0$ by choosing $d$ accordingly. One can fit $k=\lfloor c_1 m\rfloor$ in a fixed positive physical clearance for sufficiently small fixed $c_1>0$. If a raw unit is orthogonal to the accepted readings of **each** collar, its entire remote prediction costs at most $\exp(-Jk\log m)$. For a gauge-invariant future reading in a cube fitting this geometry with reflected copy in the remote exterior at lag $h$, positivity gives
$$
 \|1_{[0,E]}(-m\log R)[F]\|^2
 \le e^{Eh/m}\left(\eta^k\|F\|^2+\|F\|
                              \sum_j\eta^{k-j}e_j(F)\right).       \tag{2}
$$
Here $R$ is the positive one-step reflected contraction of [SH229](shell229.md), and norms of the raw readings on the right are unreflected. Pair with the reflected reading and use the spectral lower on $[0,E]$. For any prior wait $w$ the left for $R^w[F]$ only decreases. Renormalization costs an additional divisor $\|R^w[F]\|^2$ on the right. Even an exponentially small absolute bound need not survive this division. On the all-family buffered completion, (2) applies to each fixed bounded-raw-norm generator, with $h/m$ fixed in the limit. This does not assume every normalized long-wait representative has bounded raw norm.

## 2. Multiplying relative errors on the same Wilson trajectory

Run the surface kernels inwards. Let $K_j(s,dx)$ be the true law of $S_{j-1}$ given $S_j=s$, determined by the finite Wilson interior with these pins. Write $P_s$ for this specification. Take
$$
 Q_j(s,dx)=\frac1{1+\eta}
      \int P_s(G_j=1,A_j\in da)\,\Gamma_a(dx)
$$
using the RA231 decoder for the preceding surface. Include its relative rounding error in $\eta$ for finite records. By RA231 (1) with arbitrary such pins,
$$
 0\le D_j:=K_j-Q_j\le \frac{2\eta}{1+\eta} K_j =:\xi K_j .
$$
The division by $1+\eta$ enforces the sign. These residual kernels are artificial. They are not the kernels conditioned on failure. Wilson separation gives the product of actual kernels. Expand
$$
 K_k\cdots K_1=
 \sum_{j=1}^k D_k\cdots D_{j+1}\ Q_j\ K_{j-1}\cdots K_1
       +D_k\cdots D_1 .                                          \tag{3}
$$
The last positive term is at most $\xi^k K_k\cdots K_1$ **as kernels**. This gives the same relative bound under every nonnegative joint test of the endpoints, including arbitrary rare selections. In $L^2(\pi_0)\to L^2(\pi_k)$ for true marginals $\pi_j$ its norm is at most $\xi^k$ by domination and Jensen. Normalizing the sum row by row gives a Markov kernel within factors $1-\xi^k,(1-\xi^k)^{-1}$ of the true kernel. Subtraction of two positive pairings costs the sum of their absolute bills, without a relative claim for a vanishing difference.

On rounding with at most $b$ bits per successful collar, the sum in (3) factors positively through at most $k2^b$ labels, one collar index and one rounded record. Indeed each $Q_j$ is a sum of products of a nonnegative function of $s$ and a measure on $x$. Compose with the two flanking positive kernels. The first $l$ residual factors carry at most a fraction $\xi^l$ even under a joint endpoint selection. At $\beta\asymp\log m$ and fixed physical aspect choose $a=m^{-4-J}$ in RA231 and $d$ as above. Then $b=O_{d,J}(m^3\log m)$ with constants depending also on aspect. No optimal rank or efficient simulation is asserted. The important part for a slow mode is the actual observable estimate (1).

For $l$ independent endpoint experiments, multiplying the positive approximants leaves a relative missed mass at most $1-(1-\xi^k)^l\le l\xi^k$, with at most $(k2^b)^l$ product labels. Overlapping readings on a common path are covered by (3) when inserted as one joint endpoint test, without any independent gain. A test in $[0,1]$ with mean at least $u>0$ needs at most $\lceil1/(\delta\epsilon^2 u^l)\rceil$ independent trials of the $l$-fold product for relative tolerance $\epsilon$ with failure probability $\delta$ by the second moment bound. This counts $l$ independent draws per trial and excludes the cost of exact draws. No uniform relative sampling claim holds for unknown tiny overlaps.

## 3. What this mechanism cannot exclude

Use the two spatial half-weights, the time-link integral, and the factor $\psi(y)/(\lambda_0^h\psi(x))$ on an open $h$-step cylinder with its own positive Perron vector $\psi$. The conditioning in (3) is on closed cubical surfaces in four dimensions, obtained on cylinders with room for the geometry and in their volume-first limits. Its factors are not physical time steps. Independent copies of an interval after $w$ previous steps have total Perron divisor $\lambda_0^{l(h+w)}$. On a tensor product of the Wilson model with a fully observed independent light scalar, include the full scalar separation record in each unrounded successful collar. The conditional Wilson estimate remains valid by independence and scalar Markov separation. The zero spatial oscillator on a finite side has ratio $\exp[-2h\,\operatorname{arsinh}(\mu/2)]$ for every wait as in [PC227 §5](alternate227.md), tending to one for $\mu=m^{-2}$ and to $e^{-4T}$ for $\mu=4/m$ at $h/m\to T>0$. The former violates fixed physical loss. A static label included on success also survives. These are enlarged controls, without a finite-alphabet claim for the oscillator.

**Decision.** Stop looking for a bounded-raw-norm limiting mode completely invisible on the accepted individual collars. Test the measured part. Seek positive overlap of the successful laws of RA231 (5) for arbitrary rare invariant labels and bound the centered joint form on the successful records at fixed physical lag. A relative approximation of a positive kernel can be excellent even when its centered norm tends to one. A nonstatic signal, total interacting match, uniqueness and uniform physical loss remain open.

## 4. What transfers from the two source lines

Targeted continuation of [the OpenAI record](reading-openai.md), [the Alpöge record](reading-alpoge.md) and [CT230's comparisons](source230.md). The following passages were read in the indicated sources. No arithmetic conclusion enters the proof.

* In [OpenAI's build sources](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints), Euclidean geometry in the asymptotic spectrum of tensors, intro.tex 64–117, one common bit costs half the triangle perimeter, whereas separate edge bits cost the perimeter. The direct-sum example for two cuts shows why an average of log cut ranks alone is insufficient. In (3) there is a sum over locations of a single used record. There is no claim about a Euclidean price of the complete Wilson tensor.
* Arithmetic tensor geometry, main.tex 450–503, takes a common identity block with small relative Frobenius error, extracts a minor, and bounds that minor by separating divisible and dyadic rows. Here only the explicit nonnegative expansion is available. The error in (3) has the stronger pointwise form needed to keep a rare test. A normalized Frobenius loss alone can delete a whole distinguished direction, as on an identity matrix with one diagonal entry removed.
* Adelic comparison for tensors and Hodge filtrations, main.tex 410–457, subtracts the product inequality from the height of a common tensor. Simultaneous adelic comparison and arithmetic tensor geometry, main.tex 939–1005, uses two wire evaluations to pay opposite off-diagonal entries. Nonnegative normalized coefficients permit the substitutions, taking the copy limit before each halving. The common price here is domination by the actual surface kernel at every step. Normalization before subtraction makes the residual positive, which permits all remaining positive kernels to act on the bound. No height inequality or arithmetic norms are available here.
* The extended Riemann hypothesis for Dedekind zeta functions, main.tex 6085–6157, compares a minimizing clause after lowering with a maximizing original facet. The error is uniform before the supremum and the original near-optimal sector is used at every place. In (1) a common reading propagates through all actual separators. One cannot optimize independently on each collar to infer a product gain for the measured signal.

Separately [Levent Alpöge's original outline](https://alpo.ge/remark.pdf) pp. 1, 3 note 4 and 4 items 8–10, 12, 14–16 describes a square-root chain of theta lifts for multiplicity, divisibility and norm prices, a common Bessel period and further averaging across integral structures. The author qualifies the outline. On the [November mirror](https://github.com/homeowmorphism/riemann-hypothesis-original/tree/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src) read Formalism/ThetaLiftIndependence/ThetaOrbitSums/ChainScalar.lean in full and Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SeeSawDoubleStepLinearRelationsPeriods.lean 70–120. The induction requires preservation by the adjoints, while the double unfolding keeps both scalar factors and uses spanning, continuity and decay at successive levels. Here the Markov identity for the **same** $F$ forces its invisibility to persist at each conditioned incoming surface if it was invisible to all the measured individual collars. A single observation with that property would give only one gain.

The [December Alpöge–Anonymous–Claude distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's project-zeros record](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) including ExtendedRiemannHypothesisProvedB are distinct. On the [unofficial December mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P) read M40988 in full, M62381 lines 43–116, M98999 lines 34–104 and M71675 lines 40–81. Distinguish finite prime sets from a cutoff, rounding with the allowed prime range and the separate tail and displacement costs using nonnegativity. The finite alphabets, algebraic integers and prescribed local approximations of the last module do not follow from rounding Wilson data. Here rounding is paid before the relative comparison, and a separate error remains on subtracting lags. Neither mirror was compared here to an official archive. No Lean replay or independent review.

[Finite tests](series231.py) check the expansion, failed scaling and the measured slow mode. See RA231 for the collar search, hypotheses and additional controls. Reused [the round-59 recovery](reading228.md) and confirmed CR59 and MA59 are linked in the active part. No new interrupted result identified there. Same-lineage working argument only.
