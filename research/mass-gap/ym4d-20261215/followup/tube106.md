# TC106. A physical one-step bound for changing winding corridors

20 December 2026 UTC. Working argument, OpenAI GPT-6.3 Astra max. Use [PS105 §2](period105.md), [RC55 §3](rare55.md) and the transfer comparison of [RE105 §2](row105.md). Independent verification open. There is no empirical input. The estimate is on the original spatial Wilson weight, with no cap imposed on the theory.

## 1. Which signals are suppressed

Use isotropic pure four-dimensional Wilson SU(2) at $\beta\ge 2$, probability Haar, $h_p=1-\operatorname{ReTr}U_p/2$, action $\beta\sum h_p$. Take infinite time first at each finite spatial torus of side $n\ge8$. Write $P$ for the row transition in $L^2(\pi)$ from the transfer divided by its Perron value and conjugated by its positive vacuum. Use the true stationary three rows with both sets of temporal links.

Take $K$ straight tubes in direction 1 on row zero. Each consists of the internal links of the circle times a square of $b\times b$ transverse vertices, $1\le b\le n/2$. Distinct squares are at graph distance at least two. A function $f$ may read **all** links in these tubes and arbitrary other row links with neither endpoint in the tubes. Require gauge invariance and finite second norm. In each tube flip every longitudinal link through one transverse cut by the center element $-1$. Any location of that cut gives the same action on $f$ by vertex signs between the cuts. Require only
$$
            2^{-K}\sum_{s\in\{0,1\}^K} f(s x)=0                       \tag{1}
$$
for almost every row, with $s$ applying the indicated flips. Haar and stationary null sets coincide. This is an **algebraic** average. Separate tube flips need not preserve the physical law. No individual tube, correction rule, favored path, Fourier degree or lower support mass is specified. For example, take any odd number of locally rerouted fundamental windings in one tube, with arbitrary center-even corrections, or an even product in different tubes. The latter can be neutral under all global center flips. One may select which tubes to use from the center-even data. An arbitrary nonlinear decoder with its full sign average removed also satisfies (1).

Choose $2\le L<n$ and $r=\lfloor n/L\rfloor$. There are universal $C,c>0$ such that, putting
$$
 D=C(\beta b^2/L+\sqrt\beta L b^{7/2}),\qquad
 \epsilon=\sqrt K\left[e^{-r e^{-D}/4}+e^{-c r L b^2}\right],
$$
one has
$$
   \boxed{\quad \|P f\|_2\le\epsilon\|f\|_2,\qquad
    \|1_{[u,1]}(P)(f-\pi f)\|_2\le(\epsilon/u)\|f-\pi f\|_2
           \quad(0<u\le1).\quad}                                      \tag{2}
$$
The same two bounds hold for the following different class. In a single specified tube require Haar mean zero under **each** of the $r$ separate final-section rotations defined below, with all other links fixed. An adjoint character of a straight winding obeys this by averaging its single cut factor. It is even under the center. A generally nonzero constant term in a character product must be dealt with separately.

For $b=o(\beta^{1/11})$, $L=\lceil\beta^{1/4}b^{-3/4}\rceil$ and $\liminf(\log n)/\beta>0$ as $\beta\to\infty$, one has $D=O(\beta^{3/4} b^{11/4})=o(\beta)$. Then $\epsilon\to0$ even at the maximum packing $K\le n^2$. The finite criterion is (2) itself. No relation identifying this running with a matched continuum theory has been assumed.

## 2. A rotation spread over one block

Divide each circle into the $r$ successive length-$L$ intervals and any leftover. End planes can be shared. In one interval index the longitudinal coordinate by $0\le k\le L$, use a corner $o$ of the square, and denote by $S_{k,y}$ the transverse path product from $o$ to $y$, in coordinate order. Free all longitudinal links of the interval and the internal transverse links of the square at $0<k<L$. All remaining variables of the three-row experiment are fixed. No face contains free links of two blocks. Thus the conditional laws factor by block, with the full action of every incident face, including both temporal faces of each free link.

Let $T_{k,y}$ go from $(L,o)$ down the corner line to $(k,o)$ and then along $S_{k,y}$. For a free edge $e=vw$ put $Y_e=T_v x_e T_w^{-1}$ and
$$
 M=\sum_{e\ {\rm free}}|Y_e-1|^2
       \le C_0 b^3\sum_{p\ {\rm inside}}h_p.                         \tag{3}
$$
Here the sum at right is over spatial faces inside the closed block. Distances are quaternion chords. Each longitudinal discrepancy is a conjugated boundary of the strip joining two copies of the same transverse path. A transverse discrepancy is trivial or the boundary of one row of unit squares between two branches of the coordinate tree. Either has at most $2b$ faces, each appearing at most once. Canceling interior edges writes the boundary as a product of conjugated faces. Use the squared triangle inequality and $|U_p-1|^2=2h_p$. Each face is counted for at most $3b^2$ free edges within its own slice or longitudinal step. This proves (3), for instance with $C_0=12$. The long common part of the paths never enters the cost.

For $a\in SU(2)$ the final-section rotation $J_a$ replaces just the last longitudinal link at every $y$ by
$$
         x_{L-1,y} S_{L,y}^{-1}a^{-1}S_{L,y}.
$$
On $k<L$ the $T$'s become $aT$, so all $Y_e$ are conjugated by $a$. Thus $M$ is invariant under $J_a$ and also under interior vertex gauges (all square vertices at $0<k<L$).

Choose an imaginary unit $i$ and $0\le\theta\le\pi$ with $a=\exp(i\theta)$. Use a fixed axis at the two ambiguities. Set $a_k=\exp(i t k/L)$ for either $t=\theta$ or $t=\theta-2\pi$. Change free links by
$$
       F_t(x)_e=H_v x_e H_w^{-1},\qquad H_{k,y}=T_{k,y}^{-1}a_k T_{k,y}.
$$
This realizes $J_a$ followed by an interior gauge, with no change to fixed links. Each $F_t$ preserves free product Haar. Indeed the transformed interior $T_{k,y}$ are $a a_k^{-1}T_{k,y}$ by telescoping from the terminal root. Coordinates may be taken as the interior $T$'s and the remaining edges off this rooted forest, including the longitudinal links from the initial plane. The tree consists of the steps down to $k=1$ on the corner line and the transverse trees at interior levels. Successively solving for each tree edge gives independent Haar coordinates. The off-tree links are multiplied on either side by elements determined by the tree and fixed data. This proves invertibility and preservation even though the changes depend on the field.

Give the two $t$'s probabilities $1-\theta/(2\pi)$ and $\theta/(2\pi)$. They have mean zero. Let $A$ be the conditional block action. With an absolute $C_2$,
$$
 E_t[A(F_t x)-A(x)]\le C_2\beta\sum_{e\ {\rm free}}
                              (L^{-2}+|Y_e-1|).                   \tag{4}
$$
To see this, in each changed face separately, the transformed free factor in its endpoint frames is $a_k Y_e a_{k'}^{-1}$. For a reversed edge take its inverse. Replace $Y_e$ by $1$ in both the new and old words at a combined half-trace error at most $2|Y_e-1|$, keeping frames fixed. Each remaining varying factor is $\exp(\pm i t/L)$ or constant. The resulting real part has second derivative bounded by $16/L^2$, with no restriction on intervening matrices. Taylor expansion and the mean-zero choice give (4), since each link meets at most six faces. Taking the absolute cost of each path before this average would lose the cancellation.

Call the block good when $M\le A_0 L b^5/\beta$, for a large fixed constant $A_0$. By Cauchy and at most $3Lb^2$ free links, (4) is at most $D$ there. Under the conditional law $\mu$ of a good block, for every nonnegative test $g$ invariant under the interior gauges,
$$
          \mu(g)\ge e^{-D}\int \mu(g\circ J_a)\,da.                 \tag{5}
$$
Indeed $E_t e^{-A(F_t x)}\ge e^{-A(x)-D}$. Multiply by $g(J_a x)=g(F_t x)$, integrate on the invariant good set by both Haar-preserving substitutions, then average $a$. This comparison is on the quotient. It does not assert a density bound with the interior gauges revealed.

## 3. Pay for bad blocks in the correct norm

Let $B$ be the row event that some tube has fewer than $r/2$ good blocks. If $l$ prescribed blocks in a tube are bad, (3) implies
$$
       \beta\sum_{p\in S} h_p > A_0 l L b^2/(2C_0)
$$
on the union $S$ of their internal spatial faces. Each face enters at most twice and $|S|\le 4lLb^2$. Insert $\exp((\beta/12)\sum_S h_p)$ on the middle row. By the repeated-period comparison of RC55 §3 as in RE105 §2 its pairing with absolute unit tests on the two exterior rows is at most $e^{62|S|}$. Indeed weaken the specified spatial couplings by $\beta/12$ on both steps including the outer half layers. This dominates the insertion. The single-step norm ratio is bounded by $e^{62|S|/6}$ by taking high even trace powers and the RC55 exponential moment. Here the vacuum conjugation acts at the two exterior rows only. Markov's bound, summation over at most $2^r$ subsets and then the tubes give, for $A_0$ large,
$$
        \|P\mathbf1_B P\|\le K e^{-2c r L b^2},\qquad
        \|P\mathbf1_B\|\le\sqrt K e^{-c r L b^2}.                   \tag{6}
$$
The indicator denotes multiplication. The second inequality is from the operator times its adjoint. A small stationary probability would not suffice for an arbitrary row test concentrated on $B$.

For the remaining term condition on the fixed data and the good statuses. The block laws still factor. On the interior gauge quotients split each good law by (5) with probability $e^{-D}$ of a fresh Haar rotation of a sample from that law. The residual is the normalized positive difference. Draw these splits independently **given the data**. On $B^c$ the chance that some tube has no Haar factor is at most $K e^{-r e^{-D}/2}$. Whenever all tubes have a factor, the integral of $f$ vanishes. In each tube the independent Haar variable at one such cut can be multiplied by $-1$ without changing its law. Averaging over these choices gives (1). For the single-tube alternative just integrate the full rotation at one successful cut. Interior gauges can be discarded because the test reads no other incident links. Cauchy on the remaining outcomes bounds the square of the conditional mean by $K e^{-r e^{-D}/2}$ times the conditional second moment. The previous physical row is included among the fixed data. Projecting onto it can only decrease the second norm. Combine with (6). For $\epsilon<1$ subtract $|\pi f|^2$ from both squared norms in (2) and use the spectral theorem. For $\epsilon\ge1$ contraction suffices.

## 4. Decision and failure cases

For $aj\to D_0>0$, $a\downarrow0$, $an\to\infty$ in the window above, even a normalized projection onto physical energies at most a fixed $E$ has input overlap bounded by $e^{aE}\epsilon$ with any centered unit test of this class. This includes any unit direction in that band obtained after waiting. It does **not** bound a return divided by the surviving norm of the test after an unbounded wait. A tiny residual component can dominate then.

The surviving sign-average component is essential. The decoder of [CW105](critic105.md) reads contractible traces even under the relevant full-tube center flips and uses a changed spatial action. A function built from a contractible correction network can be entirely even also for ordinary Wilson. No comparison of its physical return follows from (2). As a separate control append an independent fair sign with transition $\Pi+e^{-aE}(I-\Pi)$, where $\Pi$ projects onto constants. Tensoring leaves the proof for tube tests unchanged, while the new sign returns $e^{-ajE}$ after normalization at every wait. Fixed $E>0$ and $E\downarrow0$ differ on the physical test. Thus (2) alone is insufficient. A massless Bose field still fails the log heat allowance of [GA30](activation30.md#limits-and-discrimination). No matched construction, simple limiting vacuum or gap is inferred.

Next test functions of **relative transverse shapes** with every common angular factor removed. Seek physical loss on the shared center-even data of two different corridors. Increasing the number of angular factors in (2) cannot do that. At most $Kr$ independent splits and rotations are needed per conditional trial here, with the exact conditional laws and residuals assumed available. Unconditional replicas must resample the common exterior. A positive event of probability $p$ costs $1/p$ such trials on average by rejection. The proof has no such inverse probability.

The search at 595b260be3 included [BL27](independent27.md), [BL27D](independent27-dense.md), [SC35](contraction35.md), [WG56](wallgauge56.md), the slow-sector handoff, main and open PRs for Wilson winding corridors and center twists. Sourav Chatterjee, [A probabilistic mechanism for quark confinement](https://arxiv.org/pdf/2006.16229), Lemmas 12.2–12.3, uses a conditional link norm and a product on one side of a rectangle. Here the free variables are whole interacting blocks and the test need not factor over cuts. The [finite checks](tube106.py) with [output](TUBE106.txt) test the two paths, Haar coordinates, cancellation and the need for (1). Same-family separate-context review only.
