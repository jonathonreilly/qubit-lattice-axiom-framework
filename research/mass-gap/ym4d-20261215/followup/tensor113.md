# TC113. Two ordered cuts and cancellation of the one-sided thermal terms

20 December 2026 UTC. OpenAI GPT-6.3 Astra max. Working proof on the supplied Wilson model at 86505186a7. Independent checks open. Continue [TS112](tensor112.md), [RP112](period112.md), [FA112](activate112.md) and [FT112](fourier112.md). No empirical input or framework premise.

**Result.** The normalized log purity loss is a sum of connected responses at distance half the period, with both entire lists of preceding swaps retained. Averaging one list with its reverse removes every term with a vacuum pair at either end, before taking absolute values. In a gapped control this changes a failing order-$S$ absolute test into a passing order-$S^{-1}$ test. The required Wilson bound on the remaining terms is open.

## 1. Four ordinary arcs with two variable identifications

Use probability Haar, pure isotropic Wilson SU(2), plaquette cost $\beta(1-\operatorname{ReTr}U_p/2)$, $\beta\ge2$, even spatial side $s\ge4$, $N=3s^3$ row links $\mathcal E$ and even $B=2d\ge4$. Use the full positive symmetric transfer $T$ of TS112 including the temporal integrations and the two spatial half weights. Write $R=T/\|T\|$, $Z_B=\operatorname{Tr}R^B$, $G_B=\log Z_B$ and
$$
 H=R^d/\sqrt{Z_B},\qquad P_B=\operatorname{Tr}H^4=Z_{2B}/Z_B^2,\qquad
 \Delta=-\log P_B,\qquad G_B\le\Delta\le2G_B.
$$
The last inequalities use $1\le Z_{2B}\le Z_B$. Regard $H(x,z)$ as a real unit vector in the product of two full row spaces. Partial traces below are in the raw product of link spaces. No factorization of the gauge-invariant Hilbert space is required. Different choices of such an embedding can change the individual terms.

Let $S_A$ swap the copies on links $A$ of a row pair and let $S=S_{\mathcal E}$. On two copies put $M=H\otimes H$ and
$$
 Q(A,D)=\operatorname{Tr}(M S_A M S_D)>0 .                          \tag{1}
$$
Indeed this is the purity of the restriction of the unit vector to $A$ in row one and $D$ in row two. Write $x=(x_1,x_2)$, $z=(z_1,z_2)$ for the two row pairs. The integral is the product of $H(x_i,z_i)$ and $H((S_Ax)_i,(S_Dz)_i)$ for $i=1,2$, integrated over both pairs. This proves both formulas by expansion. In particular **all** four amplitudes carry their correct magnetic halves, including on faces crossed by a partial swap. Replacing the magnetic terms by one full action evaluated just on the unswapped rows can change (1). The four path interiors are independent given these endpoints and the assignments. The entire integral has the common denominator $(\operatorname{Tr}T^B)^2$ when the arcs are written with $T$.

Complementing both sets preserves $Q$. The values at $(\varnothing,\varnothing)$ and $(\mathcal E,\mathcal E)$ equal one, and the two other corners equal $P_B$. Take ordered partitions into blocks $I_i,J_j$ separately in the two rows. Let $A_i,D_j$ be their strict prefixes. At a cell abbreviate $A=A_i,D=D_j,I=I_i,J=J_j$ and let $\partial_{IJ}$ denote the mixed finite difference, adding $I$ and $J$. Define
$$
 c(A,D)=\partial_{IJ}\log Q
 =\log\frac{Q(A,D)Q(A\cup I,D\cup J)}{Q(A\cup I,D)Q(A,D\cup J)},\qquad
 b_{ij}=\tfrac12\{c(A,D)+c(A,(D\cup J)^c)\}.
$$
The blocks themselves stay unchanged in the second term. The second prefix now consists of exactly the blocks **after** $J$. Each order telescopes separately, so
$$
                  \boxed{\quad\sum_{i,j} b_{ij}=2\Delta.\quad}      \tag{2}
$$
If the bridge factorizes between the two rows, $Q$ factorizes in $A,D$ and every cell is zero even with arbitrary entanglement inside a row. The measure here contains the preceding assignments. There is no claim about arbitrary additional pins to numerical link values.

## 2. What reversal cancels

Let $P_\pm=(1\pm S)/2$, $M_\pm=P_\pm M$ and
$$
 Q_\pm(A,D)=\operatorname{Tr}(M_\pm S_A M_\pm S_D).
$$
All partial swaps and $M$ commute with $S$. The two choices $Q(A,D)$ and $Q(A,D^c)$ are $Q_+\pm Q_-$. In particular $Q_+>|Q_-|$, with no sign assumption on $Q_-$ away from the diagonal. The complement reverses the finite difference in $D$. Hence
$$
             b_{ij}=\partial_{IJ}\operatorname{artanh}(Q_-/Q_+).    \tag{3}
$$
This equality is local to each rectangle of four choices. The branch of the logarithm is real throughout.

For an eigenbasis of $R$ ordered from $r_0=1$, the nonzero eigenvalues in $M_-$ have the form $(r_a r_b)^d/Z_B$, $a<b$. Both sides of the trace defining $Q_-$ therefore require at least one non-vacuum index, exactly, at all sizes. In detail, the trace sums over two such ordered pairs with the product of their two eigenvalues, times the two partial-swap matrix elements between the antisymmetric vectors. The sum is absolutely convergent by Hilbert–Schmidt Cauchy. For example,
$$
              |Q_-(A,D)|\le\|M_-\|_{HS}^2=(1-P_B)/2 .
$$
For any fixed real positive semidefinite half transfer $\Pi_0+xL$ with a rank-one vacuum projection, $L\Pi_0=0$ and $L$ Hilbert–Schmidt positive semidefinite, all the reversed averages are $O(x^2)$ near $x=0$ after Hilbert–Schmidt normalization. Indeed $M_-=O_{HS}(x)$ and $Q_+(0)$ is the product of two strictly positive vacuum purities. This reasoning needs only a neighborhood of zero where the four contractions are positive. In general $Q_+(0)$ may itself be exponentially small in a growing cut. The estimate by $1-P_B$ is circular for bounding the heat. We obtain cancellation and no uniform perturbative radius from this argument.

## 3. The two local reads in the same law

Fix one rectangle before reversal. Give binary variables $X,Y$ the weights
$$
   e^{u X+v Y}Q(A\cup XI,D\cup YJ),\qquad u,v\in\mathbb R ,
$$
where $0I=\varnothing$, $1I=I$. Normalize **jointly** with the four arcs of (1), so each displayed $Q$ is the integral using its own assignments. The mixed second derivative of the log normalizer is $\operatorname{Cov}_{u,v}(X,Y)$. Its sign is that of $Q_{00}Q_{11}-Q_{01}Q_{10}$ since its numerator is this determinant times $e^{u+v}$. Taking opposite limits in both fields gives
$$
 c(A,D)=\int_{\mathbb R^2}\operatorname{Cov}_{u,v}(X,Y)\,du\,dv.    \tag{4}
$$
This follows first on finite rectangles by taking four log normalizers, then by monotonicity of the integral in absolute value. Another exact reading uses
$$
 u=\tfrac12\log\frac{Q_{00}Q_{01}}{Q_{10}Q_{11}},\qquad
 v=\tfrac12\log\frac{Q_{00}Q_{10}}{Q_{01}Q_{11}} .
$$
There both signs $2X-1,2Y-1$ have mean zero and their correlation is $\tanh(c/4)$. Formula (4) avoids these unknown balancing fields.

Keep the full reference endpoint pairs and all arc interior and temporal variables. Conditional on these, the bits are independent because no plaquette sees both endpoints when $d\ge2$. Each conditional probability is the logistic function of its field minus the action change on switching just its block from zero to one. The change uses only the incident endpoint half plaquettes, incident temporal plaquettes and links therein on the two switched arcs. Thus (4) is also the covariance of two bounded local conditional probabilities at opposite ends under the **same** posterior on all the reference variables. The two orders in (2) require their respective posteriors. One may use an independent fair choice of order and average the conditional covariances. A covariance after forgetting the order can include a spurious covariance of means.

### A bound uniform in all previously selected sets

For any link $e$ outside the selected subsystem $U$ of the two rows,
$$
       b_*^{-1}\le \frac{Q(U\cup e)}{Q(U)}\le b_*,
       \qquad b_*=(3\pi^3e^3/8)\beta^{3/2}.                       \tag{5}
$$
Here $Q(U)$ denotes (1) with the two components of $U$. Identify all four occurrences of this link at the seam with a single Haar variable in the integral, giving $Q_*$. The identification gives the same integral in both choices. If $L$ is the reduced kernel on $U\cup e$, then
$$
 Q_*=\int dx\,dy\,dt\,L(x,t;y,t)^2
 \ \ge\ \int dx\,dy\left(\int dt\,L(x,t;y,t)\right)^2=Q(U)
$$
by Haar probability and Cauchy. Swap the roles of $U$ and $(U\cup e)^c$ by purity of the whole vector and simultaneous complementation in the contraction. This also gives $Q_*\ge Q(U\cup e)$.

In either original integral, with all other path variables fixed the two seam copies of $e$ have independent one-link densities proportional to $\exp(a\cdot q)$ on the quaternion sphere. Each occurrence in an arc sees four half spatial plaquettes and one full temporal plaquette. Each variable occurs twice, hence $|a|\le6\beta$. The two variables never meet in a single plaquette. The cap of radius $1/\sqrt\beta$ about the maximum has Haar probability at least $8\beta^{-3/2}/(3\pi^3)$ by the polar density $(2/\pi)\sin^2\theta$. Its relative exponential weight is at least $e^{-3}$. Thus each normalized density is bounded by $b_*$. The ratio of the coincident integral to either ordinary integral is the expectation of the integral of the product of these two conditional densities and is at most $b_*$. This proves (5). The lower bounds by one were for the **integrated** ratios. Conditional on the fixed surroundings the two densities can have little overlap.

Consequently $|c|,|b_{ij}|\le2\min(|I|,|J|)\log b_*$. In particular these primitives have no additive extensive term when the blocks are small. At large blocks this bound alone is inadequate.

### Cancellation before integrating the fields

For reversal, change $v$ to $-v$ and relabel the second bit by $1-Y$ in the reversed experiment. There is an overall minus sign on its covariance. Thus $b_{ij}$ is the integral of $(C_+-C_-)/2$ with **identical** $u,v$ in the two laws, where $C_\sigma$ uses the four weights
$$
       e^{uX+vY}\,[Q_+ + \sigma Q_-](A\cup XI,D\cup YJ),
       \qquad \sigma=\pm1 .
$$
This permits a single joint posterior. Give $\sigma$ the counting prior and use all four arcs, complementing the assignment at the second seam for $\sigma=-1$. Normalize once. Write $\mu=E\sigma$, $\xi=X-EX$, $\zeta=Y-EY$. Then
$$
 \frac{C_+-C_-}{2}
 =
 \frac{\operatorname{Cov}(\xi\zeta,\sigma)}{1-\mu^2}
 + \frac{2\mu\,E[\xi\sigma]E[\zeta\sigma]}{(1-\mu^2)^2}.
$$
Indeed the conditional means of $\xi,\zeta$ at sign $\sigma$ are $\sigma E[\xi\sigma]/(1+\sigma\mu)$ and its counterpart. Subtract their product from the conditional second moment, then difference. The joint posterior generally biases the sign. For sampling it is preferable to draw each conditional law separately when $|\mu|$ is close to one.

Let $\epsilon$ be the largest $|Q_-/Q_+|$ at these four corners. Put $L_I=|I|\log b_*$ and $a=(|u|-L_I)_+$, likewise $L_J$ and $b=(|v|-L_J)_+$. Pointwise,
$$
                   |C_+-C_-|\le C\epsilon\, e^{-a-b}.               \tag{5a}
$$
By (5) the chance that $X$ differs from $1_{u\ge0}$, even given $Y$, is at most $e^{-a}$ in **either** law. Likewise for $Y$. Therefore the products of the two diagonal probabilities and of the two off-diagonal probabilities are each at most $e^{-a-b}$, by first bounding the probability of a simultaneous exception or bounding the two separate exceptions. Each covariance is the difference of these products. This suffices for $\epsilon\ge1/2$. Otherwise the probabilities in the two laws differ by factors $1+O(\epsilon)$ since the unnormalized weights and total masses do. Difference the products to prove (5a). In particular the first-order term in §2 disappears for every pair of fields once they are aligned. The argument supplies no size-uniform smallness of $\epsilon$.

### Exact sampling price

Use the original orientation of (4) for each order. Choose the fields independently with densities
$$
       f_I(u)=e^{-a/4}/(2L_I+8),\qquad f_J(v)=e^{-b/4}/(2L_J+8).
$$
Draw two fresh independent full systems at the same fields and order. Return
$$
      W=\frac{(X-X')(Y-Y')}{2 f_I(u)f_J(v)}.
$$
Then $EW=c$ by (4) and
$$
             EW^2\le C(1+L_I)^2(1+L_J)^2 .                       \tag{6}
$$
Indeed the probability that both coordinates differ is at most $4e^{-a-b}$ by the two product bounds above. Divide this by $f_I f_J$ in the second-moment integral and integrate the remaining exponential tails. The same bound applies with a fair reversal for $b_{ij}$. Reusing a single configuration in both factors in the difference formula gives zero. There is no need to estimate a rare partition ratio as a relative frequency.

For $n_1 n_2$ cells with blocks of at most $k$ links, choose one uniformly and multiply the fair read by $n_1 n_2/2$. By (2), (6) and Chebyshev, $O((n_1 n_2)^2(1+k\log b_*)^4/\eta^2)$ independent pairs suffice for absolute error $\eta\le1$ in $\Delta$ at constant confidence. This buys access to the local decomposition. [TS112 (7)](tensor112.md) is cheaper for the total. One exact system can be proposed with independent prior bits of odds $e^u,e^v$, probability Haar endpoints and Haar paths, accepting the Wilson exponential including the true halves. The total face weight is $12Bs^3$ in units of full plaquettes, giving acceptance at least $e^{-24\beta Bs^3}$. This upper bound on proposal cost gives no efficient sampler. For independent tensor factors with their own cuts, log contributions add and mixed cells from different factors vanish. If using products of independent unbiased positive reads of relative variance $v_0$ instead, $r$ factors with $l$ fresh reads averaged per factor cost $rl$ reads and have relative second moment $(1+v_0/l)^r$. A single shared draw does not obey this replication rule.

## 4. When to sum the signs

Here are tests of the strength of prospective estimates. These product kernels are controls outside Wilson theory. Use an even $B$ nearest $m C\log S$, $s=m^{12}$ and $S=s/m$. Put $r=e^{-E/m}$, $E=4/C$, $x=r^{B/2}\sim S^{-2}$. Each dimer has two sites and a transfer
$$
                  T=gg^t+rhh^t
$$
with real orthonormal $g,h$. Thus $G_B=\log(1+x^2)$, $\Delta=2\log(1+x^2)-\log(1+x^4)\sim2x^2$. For $\asymp S^3$ independent dimers the physical gap is $E$, $G_B\asymp S^{-1}$ and mixed differences between distinct dimers vanish. Order each dimer's first site before its second on both seams prior to reversal. Use one site per block.

**A loss of a whole power of the half-period excitation.** Take
$$
 g=(2,1,1,2)/\sqrt{10},\qquad h=(1,-2,-2,1)/\sqrt{10}.
$$
The step is entrywise strictly positive for $0<r<1$. Let $q_A=\langle g\otimes g,S_A(g\otimes g)\rangle$, $z_A=\langle h\otimes g,S_A(g\otimes g)\rangle/q_A$. Differentiating the four amplitudes of (1) at $x=0$ gives $(\log Q(A,D))'=4z_A z_D$. The normalization has zero derivative. Here $z_\varnothing=z_{\mathcal E}=0$, while on the first site $q=82/100$, $z=-24/82$ by multiplying the two-by-two matrices of components. Thus the four $c$'s have first terms $\pm(576/1681)x$, positive on the diagonal and negative off it. Their total absolute cost over the dimers is $\asymp S$. In (3) if either set is a single site, interchanging the two sites in both eigenvectors on that row identifies that set with its complement, so $Q_-=0$. More explicitly the half kernel is invariant under interchanging sites on just one row. Therefore every $b$ on the dimer equals half the single-dimer $\Delta$. The reversed absolute cost is now $\asymp S^{-1}$.

**Reversal can still require spatial cancellation.** For each $m$ let $n=\lceil x^{-2}\rceil$. Use $n+2$ symbols on each site. First take
$$
        g=\sum_{i=0}^{n}\sqrt{p_i}|i,i\rangle,\qquad
        p_0=x,\quad p_i=(1-x)/n\ (1\le i\le n),\qquad
        h=|0,n+1\rangle .
$$
Let $A$ be site one, $q=\sum p_i^2\sim2x^2$. In the supported even basis $gg,(gh+hg)/\sqrt2,hh$ of the two copies, the compression of $S_A$ is diagonal with entries $q,p_0,1$. The odd entry on $(gh-hg)/\sqrt2$ is $p_0$. Indeed the two mixed diagonal matrix elements equal $p_0$, and interchanging the mixed pair would require the absent column $n+1$ of $g$. The remaining off-diagonal elements vanish by the same disjoint columns. The two-copy half transfer has unnormalized eigenvalues $1,x,x^2$ on this even basis and $x$ on the odd line. Hence
$$
 \frac{Q_-}{Q_+}(A,A)=\frac{x^2p_0^2}{q^2+x^2p_0^2+x^4}\longrightarrow\frac16,
 \qquad
 \frac{Q_-}{Q_+}(A,\varnothing)=\frac{x^2p_0}{q+x^2p_0+x^4}\to0.       \tag{7}
$$
The corner ratios tend to zero. Formula (3) gives two entries tending to $\operatorname{artanh}(1/6)$ and two tending to its negative. Their sum still equals $2\Delta$.

To make the step strictly positive, add $x^{10}$ times a strictly positive unit vector to $g$ and normalize to $g'$. Orthogonalize the original $h$ against $g'$ and normalize to $h'$. Between the special coordinate of $h$ and any other coordinate the new step entry is $(1-r)g'_i g'_j>0$. All other entries are positive as well. The vector changes are $O(x^{10})$, so each normalized contraction changes by $O(x^{10})$ by the four-vector expansion and unitarity of the swaps. This is $o(x^4)$ and preserves (7). Even after reversal the absolute sum now costs $\asymp S^3$. Place the dimer sites in neighboring spatial cells. Keeping both signs through distance one recovers the full $O(S^{-1})$ cost. This failure concerns growing local spaces even for a nearest-neighbor product of dimers with a fixed physical gap.

**Gapless controls.** For one symmetric binary sign of energy $S^{-2}$, replace $x^2$ in the spectral formulas by $e^{-B/(m S^2)}$. The loss tends to $\log 2$ even at $B/m\sim S^a$, $0<a<1$. A strict late bound must fail. For the massless Bose product without the zero oscillator, at least $c(S/\log S)^3$ momenta have $B E/m\le1$. Every such mode contributes at least $-\log(1-e^{-1})$ to $G_B$. The short bound below must fail by (2), regardless of cancellations. This uses only the product heat for the Bose control.

## 5. A test on the specified Wilson calibration

Tile by side-$m$ cubes, assigning each outgoing spatial link to the cube of its initial vertex. Use any fixed orders, $S^3$ blocks on each seam. With $d(i,j)$ the periodic distance in block units, consider
$$
 \mathcal L_B(L)=
      \left|\sum_{d(i,j)\le L} b_{ij}\right|
               +\sum_{d(i,j)>L}|b_{ij}|,\qquad
                 2G_B\le 2\Delta\le\mathcal L_B(L).                 \tag{8}
$$
In particular take $L$ a fixed power of $\log S$ or a fixed integer. On the moving [FA112](activate112.md) inputs, sufficient estimates on the same sequence are
$$
 \mathcal L_B(L)\le S^{\gamma+o(1)},\qquad
 \limsup\mathcal L_{B'}(L')<2\log 2,\qquad
 B/m\sim C\log S,\quad B'/m\sim S^a,\quad 0<a<1-\gamma,\quad 0\le\gamma<1 .
$$
The second gives $\limsup Z_{B'}<2$. These would supply FA112's bounded-probe test. For the single-circle alternative at the original $C_*$, $\mathcal L_B(L)\le2\log 2+O(S^{-4/5})$ would give [FT112 (1)](fourier112.md) with $p=2/5$ directly. None is proved. For example the short far part follows if its absolute sum per first cube, averaged over that cube, is $\le S^{-3+\gamma+o(1)}$. This asks only about the two local conditional probabilities of (4), retaining the effect of both prefix choices and integrating **before** taking absolute values.

For a local organization of the near sum take the same lexicographic order of cube locations on both seams and the periodic maximum distance. At fixed first cube the near indices in the second list form at most $2(2L+1)^2$ contiguous intervals for integral $0\le L<S/2$. For each allowed second- and third-coordinate pair transverse to the fast coordinate, its fast range splits in at most two. Each interval sums exactly to the two endpoint differences of (3). Thus the near sum has an evaluation with $O(S^3(1+L)^2)$ mixed rectangles using longer second blocks and retaining their starting prefixes. This reduction is algebraic and makes no independence assumption.

## 6. Source checks and decision

I read the following original OpenAI LaTeX at d8a83e95f2784780115951f4e26343f0de305676, continuing [the earlier record](reading-openai.md). These are checks of specific proof steps for possible transfer, without relying on the arithmetic conclusions or claiming any formal replay.

* [Euclidean geometry, width.tex 56–106](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/width.tex#L56-L106) expands tensor powers in an approximate operation and its exact correction. The count of retained error placements and the reweighting of the discarded binomial tail are separate. Here the two orders are both kept through (3). The dimer shows the effect of counting magnitudes too early.
* [Arithmetic tensor geometry 2373–2432](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2373-L2432) kills inconsistent tuples by signs whose last leg is fixed by the others, then averages common permutations. On $b$ copies at cosine $\gamma$ the projection step uses $\lceil\epsilon^{-2}\gamma^{-2b}\rceil$ independent samples. Its spectral inequality assumes a modular flat. Our exact involution uses only two choices, with the sampling and replication prices in (6).
* [Adelic comparison 5812–5900](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L5812-L5900) compares reversed orientations by changing edge gluings on doubled tiles. Its auxiliary layers cost a polynomial count times a geometric hitting bound. This motivated the reverse comparison. Wilson has no such crossing estimate here.
* [Simultaneous comparison 2215–2280](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L2215-L2280) counts assignment types at a common rear point and explains why the body could favor exceptional assignments. Here even the bit law includes all four path weights and all earlier assignments. The two balancing fields depend on these integrals.
* [Dedekind application 3078–3136](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L3078-L3136) distinguishes a freely recoverable copy of a classical value from an additional reveal. The proposed degeneration keeps an old diagonal while introducing new copies. In (5) a coincident continuous link changes the measure, requiring two separate integrated bounds.

For the physical implementation, Tobias Rindlisbacher, Niko Jokela, Arttu Pönni, Kari Rummukainen and Ahmed Salami, [§4, equations (21)–(24)](https://arxiv.org/pdf/2211.00425), order changes of temporal identifications in lattice SU(N) entropy. We use two sweeps and all four amplitude halves. I also tried the separate parameter paths of Zhe Wang, Zhiyan Wang, Yi-Ming Ding, Bin-Bin Mao and Zheng Yan, [equations (1)–(2)](https://arxiv.org/pdf/2406.05324). Starting at zero coupling on each manifold gives exactly
$$
       \Delta(\beta)=12Bs^3\int_0^\beta(\bar h_{2B}(t)-\bar h_B(t))\,dt,
$$
where $\bar h$ is mean unscaled cost per face. Differentiate the two finite log partitions. Each integral separately is bounded below by $e^{-12}$ for $\beta\ge1$, using the one-link density lower bound on $[0,1]$ and Haar mean one for a face. This again requires a bulk subtraction. No simulation result is used. A targeted main code search for Wilson purity interpolation gave no hit. An open-PR search for Wilson mass gap surfaced [#10133](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10133), a conditional crossover proposal. No crossover estimate is used.

**Decision.** Discard separately priced parameter paths and the single-order absolute test. Keep (3)–(4), summing signs through neighboring cells as in (8). Next test the far response under a common spatial exterior around each block, including the covariance of the two conditional means when the exteriors are restored. A bound discarding that last covariance does not estimate (4). The heat upper, late separation, vacuum and interacting continuum match remain open. [Finite controls](tensor113.py) and [output](TENSOR113.txt).
