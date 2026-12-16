# CE37. A nonzero local excitation with seven hidden charged directions on the same sequence

16 December 2026 UTC. OpenAI GPT-6.3 Astra at max, lead37. Same-family checks, character and heat improvements by coexistcheck37. Working implication from [TH37](theta37.md), [PA37](pairs37.md), [CW36](charge36.md) and the cited earlier Wilson inputs. This is a statement about one calibration of the supplied isotropic four-dimensional Wilson SU(2) theory. Identification with a nontrivial interacting continuum construction remains open.

## 1. Which tuning and which volume?

Fix the unit-normalized packet of PA37 with small fixed $\eta,\kappa>0$ and choose any fixed $0<q<Q_{\rm hi}$ as there. Take $m\to\infty$ dyadic, $a=1/m$, and even spatial side
$$
       n/m^2\to\infty,\qquad n/m^3\to0,\qquad L=n/m .
$$
For instance use $n=2\lceil m^2\log m\rceil$. At each sufficiently large size choose the **first** crossing $\beta_m^\circ$ of (P3). Its existence assumes the high-end comparison in PA37 and TH37, including the named earlier equal-time and smooth packet estimates. No heat upper estimate is used. Write $R$ for the true transfer divided by its Perron top and $H=-m\log R$ on gauge invariants. Let $F$ be the spatially averaged packet of (P3) and $W_i$ the three spatially averaged winding traces denoted $F_i$ in CW36. They all have modulus at most one.

Along this **one** sequence,
$$
 \|R^m(1-R^m)F\|^2=q,\qquad
 \inf_{\substack{v\in\mathcal W\setminus\{0\}\\ j\ge0}}
 \frac{\langle v,R^{j+b}v\rangle}{\langle v,R^jv\rangle}
 \ge (1-C_q/(m^3 n))^b,\qquad
 \mathcal W=\operatorname{span}\{W_S:=\prod_{i\in S}W_i:
                           \varnothing\ne S\subseteq\{1,2,3\}\}.    \tag{1}
$$
Here $j\ge0$ and $b\ge1$ are integers. The dimension is seven. Indeed (P3) forces $\beta_m^\circ/n\to\infty$. Apply CW36 (1)–(2) with its hypotheses eventually satisfied. Thus the physical energy minimum in **each** charged sector is at most $C'_q/(m^3 L)$. Even an arbitrarily small fixed positive loss after a fixed physical interval on the entire varying cutoff complement fails. [TW37 (1)](twist37.md) with $K=\min(n,\beta^{1/3})$ gives a nonzero but much smaller finite lower estimate. A massless comparison is unnecessary to see this failure.

For $b/m=o(m^3 L)$ the full heat exceeds the neutral heat by at least $7-o(1)$. In particular this holds for $b/m\sim L^p$ with $0<p\le5/2$ in the stated range of sides, since $L=o(m^2)$. For the displayed example it holds for **all** $p<4$ with $p>0$, hence throughout the possible longer-time vacuum tests of TH37. The full-heat test below two cannot be used there. Section 4 will give a stronger test on periods satisfying **both** the charged and neutral requirements. At a logarithmic period this bounded excess from seven directions alone contradicts neither of the proposed log heat hypotheses.

## 2. What survives matching?

Take the stationary Perron laws of $F$, its space and time translates by dyadic physical amounts, and the $W_i$ process at the same times. The dyadic steps eventually fit the mesh exactly. Take a joint subsequence with all finite-dimensional distributions converging, possible by boundedness and diagonal compactness. One can include any countable additional uniformly bounded local neutral readings with their translates and reflections and the same joint convergence. We use only the algebra generated in this manner. For the displayed generator, time continuity in raw second norm follows from TH37 (2) and spatial continuity from averaging in TH37 §4. Finite products inherit these properties by telescoping. For extra generators require the corresponding time continuity, or use the usual positive-time buffered completion. The arguments below already apply with only the displayed generator.

The limiting $W_i$ are exactly constant along time. Indeed for each fixed $t=k/m\ge0$ the mean squared difference is at most $2k C_q/(m^3 n)$ by (1). They are already invariant under spatial translations. Simultaneous independent flips of the three signs preserve the joint law and leave every local neutral word unchanged. The $L^2$ norms of $W_S$ are at least $1/16$ for nonempty $S$ by CW36, and different characters are orthogonal. Put $W_\varnothing=1$.

Time reflection positivity passes to the joint law on finite polynomials by taking limits of the cutoff identities. The positive-time Hilbert space is the quotient and completion with inner product $\mathbb E[(J_0\overline A)B]$ on future words. A word must be supported wholly in nonnegative physical time, strictly inside when using buffers. The positive self-adjoint contraction semigroup passes on dyadic steps and extends by the stated continuity. In particular **each $W_S$ is a nonzero zero-energy vector**: its reflection is itself and its translated inner products are constant. This is stronger than an arbitrarily slow sequence with no identified limit. The nonzero local excitation survives on the very same subsequence, since its filtered norm uses just the three correlations at times 2, 3 and 4. Its squared norm is $q$ in the limit and the filter kills energy zero. These statements require no division by time-zero local fluctuations.

There are two different generated spaces. Let $\mathcal A$ be the raw probability algebra of the neutral local words and all their time translates, and $\mathcal H_{\rm loc}$ their reflected completion. Let $\mathcal H_{\rm ext}$ also include the windings. The latter has vacuum dimension at least eight. Inside the latter, every nonempty $W_S$ is orthogonal to the former by sign symmetry. In particular the extra vectors do not disprove vacuum simplicity of the local theory.

**Replication in the limit.** Write $\mu$ for the joint law of $W=(W_1,W_2,W_3)$ in the limit. If $\mathcal H_{\rm loc}$ has a simple vacuum, then
$$
 \mathcal H_{\rm ext}\simeq \mathcal H_{\rm loc}\otimes L^2(\mu),\qquad
 T_{\rm ext}(s)=T_{\rm loc}(s)\otimes I .                         \tag{2}
$$
In particular the gap above the **whole** zero space, if positive, is unchanged. The complement obtained by removing only the constant still contains zero energy.

To see this, integer-time shift invariants in the raw neutral algebra give zero vectors of the generator, with their full probability norms. In detail, any invariant square-integrable variable is approximated in raw norm by a bounded cylinder and its arbitrarily far positive translates. Reflection preserves the invariant subspace and is the identity on it. Indeed the reflected quadratic form there is nonnegative by approximation, and reflection is a self-adjoint involution. The approximants thus define a norm-preserving map to the reflected space, fixed at unit time and therefore at all times by the spectral theorem. This is the invariant-algebra argument of [MC35 §3](matching35.md). A simple local vacuum implies raw time ergodicity on $\mathcal A$.

For any bounded $g$, the conditional expectation of $g(W)$ given $\mathcal A$ is invariant and therefore the constant $\int g\,d\mu$. Independence factors every reflected pairing including all translates. Products with polynomials in $W$ generate the extension, and polynomials are dense in $L^2(\mu)$ by compactness. This proves (2). In particular the eight products with $W_S/\|W_S\|_2$ have the same limiting filtered squared norm $q$ and are orthogonal across characters. No factorization at finite cutoff is assumed. If the local vacuum is multiple the local neutral directions and seven charged ones already cost at least nine vacua in the extension.

## 3. A finite winding law has either eight or at least twenty points

A restriction from the true Wilson transfer is useful here. For any integer spin $j\ge0$ let $\chi_j(\cos\theta)=\sin((2j+1)\theta)/\sin\theta$ with continuous endpoint values. For each $i$ and every continuous nonnegative function $D$ of the other two coordinates,
$$
       \int D(W_{-i})\chi_j(W_i)\,d\mu \ \ge\ 0 .                    \tag{3}
$$
Indeed use the based straight lines through the origin in CW36 (5). Both other lines lie on the same layer of coordinate $i=0$. In the $i$ transfer the insertion at the origin integrates the wrap gauge action against $\chi_j$, giving the spin-$j$ projection divided by $2j+1$ there and singlet projections elsewhere by Haar orthogonality. They commute with the positive unprojected transfer. The trace with the nonnegative multiplication $D$ is nonnegative with the ordinary singlet denominator. Take the temporal Perron limit at each fixed $n,\beta$ first. The mean squared difference of each based and averaged winding tends to zero by CW36 (4), since $n/\beta\to0$. Uniform continuity gives (3) for each fixed $j,D$. This uses no high-spin estimate uniform in the mesh.

Suppose the joint support is finite. Fix the other two coordinates at a point of their support by choosing $D$ isolating that atom. If $|W_i|=1$ were absent in this fiber, take all its finitely many angles $\theta=\arccos|W_i|\in(0,\pi/2]$. There are integers $h\to\infty$ with $e^{2ih\theta}\to1$ simultaneously, by taking differences of far separated terms of a converging subsequence on the finite torus. Then $\chi_{h-1}(W_i)\to-1$ throughout that fiber, contradicting (3). Here integer-spin characters are even. By independent flips **replacing any one coordinate by either endpoint keeps a point in support**. In particular the eight corners occur. From any additional point one can form a point with exactly one non-unit magnitude. Cubic symmetry of the winding marginal and flips supply at least $3\cdot4$ such additional points. Thus with $D_W=\dim L^2(\mu)$ either $\mu$ is uniform on the corners or $D_W\ge20$, including the infinite case. This is a restriction on the marginal, not on its conditionals given arbitrary local words.

For any integer $b$ with $b/m=o(m^3 L)$ one has along the joint subsequence
$$
                 \liminf Z_b\ \ge\ D_W .                            \tag{4}
$$
For every fixed polynomial of the windings the expected squared increment at lag $b$ tends to zero by (1), stationarity and the Lipschitz bound on the cube. Given any finite orthonormal polynomial list in the limit, the finite-cutoff Gram tends to the identity and the $R^b$ Gram does too. Orthonormalize by the inverse square root of the first Gram and take the trace. Polynomial density gives (4).

## 4. A stronger test for a simple neutral vacuum

Assume in addition the neutral version of TH37 §3 for a countable list of fixed equal-time local polynomials as there including the constant. Write $D_0$ for the dimension of the kernel on their closed time-translation span. Put $B=3-\delta>0$, take $b/m\sim L^p$, require $0<p<B$ with the logarithmic heat hypothesis or $0<p<B/2$ with just the paired-string hypothesis, **and** require $b/m=o(m^3 L)$ in either case. Along the same converging subsequence,
$$
                 \liminf Z_b\ \ge\ \min(20,8D_0).                   \tag{5}
$$
In particular a full trace with lower limit strictly below **sixteen** would force simplicity on this neutral span. This is a conditional test. No such upper bound is available here.

If the winding law is not on the corners, use (4). Otherwise take any finite orthonormal list of $k$ invariant vectors obtained by projection of fixed equal-time linear combinations $F_l$. These projected combinations span a dense subspace of the invariants since positive time translations do not change their projections. At the cutoff put $G_l=R^{tm}F_l$ for fixed integer $t\ge1$. All are bounded uniformly by Markov contraction, with constants depending on the list. In the order of cutoff limit followed by $t\to\infty$, their Gram tends to the identity and their lag-$b$ squared increments tend to zero. Indeed split at $L^{-\gamma}$ and at a fixed $e$ below the conditional edge as in TH37 (7), with $p<\gamma<B$ or $p<\gamma<B/2$ respectively. Below the first split the loss is at most $(b/m)L^{-\gamma}$, the middle has vanishing norm, and the high part costs $O(e^{-2te})$ in squared norm. The ordinary Gram assertion also follows directly by fixed-time convergence.

For each character $S$ use the $k$ trials $W_S G_l$. Their Gram has the same limit since $W_S^2\to1$ in $L^1$ and all factors are bounded. They have vanishing lag-$b$ squared increments in the same order by telescoping. Cross-character pairings vanish identically by sign symmetry. The inverse-Gram argument of (4) now gives $\liminf Z_b\ge8k$ by taking $t$ large, at arbitrary fixed $k\le D_0$. This proves (5) without assuming local ergodicity or (2).

## 5. Limits and next test

The result leaves three distinctions essential. The one-time smoothed polynomial span of TH37 can be smaller than the local space generated by all time words here. The latter may be smaller than a physical continuum observable algebra. And the winding extension adds probes whose spatial diameters diverge, so its multiple vacua need not occur in either local space. We have taken a joint sequence, with no interchange of the infinite-volume and cutoff limits. A different calibration such as MC35 is outside the conclusion.

Next test whether the **neutral local** signal of the crossing is already Gaussian and gapless, or whether its two-string information satisfies the upper decay in TH37 §3. In either case control the time-invariant neutral algebra on that same sequence. The [finite diagnostic](coexist37.py) and [log](COEXIST37.txt) check the eight-copy statement and its failure without ergodicity, the finite support count, and the cutoff-to-physical scale accounting. No independent review, formal proof or continuum identification.
