# TW132. Four replicas and odd winding at a Wilson edge

21 December 2026 UTC. Working argument, same family, no independent check. Pure isotropic four-dimensional Wilson SU(2), probability Haar, cost $\beta H_f$ with $H_f=1-\operatorname{ReTr}(U_f)/2$. Ordinary spatial torus of side $s\ge 8$, volume $V=s^3$, even period $n\ge4$. Retain temporal integrations, the gauge projection, both spatial half weights and the actual Perron divisor as in [FR62](force62.md). No arithmetic or empirical premise.

The signed contribution to the log heat comes only from a rooted component with **odd temporal winding**, after exact integration of every dangling temporal tree. This gives a uniform small-$\beta$ bound of order $(C\beta)^{4n}$. At large $\beta$ the unsigned probability fails the physical exponential test even on average over uniformly ordered edges. The signed estimate there remains open.

## 1. A local comparison at arbitrary coupling

Let $T$ be the symmetric time transfer on the link tensor product, zero off invariants, $G_n=\log\operatorname{Tr}(T/\|T\|)^n$. For a subset $A$ of spatial edges, close two copies after $n$ steps, swapping their terminal assignments on $A$ at the join ending at zero. Denote the partition by $Z(A)$, and put $P(A)=Z(A)/(\operatorname{Tr} T^n)^2$. This is the purity of the reduction to $A$ of $T^n/\operatorname{Tr}T^n$, by the link partial trace as in [TH131 (2)](thermal131.md). For $e\notin A$, $B=(A\cup\{e\})^c$, define
$$
 r_A=P(A+e)/P(A),\qquad
 d(A,e)=\frac{1-r_A r_B}{1+r_A r_B}.
$$
Take any order of the $3V$ edges, with $A$ the prefix before $e$. Let a bar mean averaging over the positions and optionally over an order fixed or drawn independently of the fields. Since $B$ is the reverse prefix,
$$
 G_n\le 2G_n-G_{2n}=-\log P(\mathrm{all})
             =3V\,\overline{\operatorname{atanh} d}\le 2G_n .          \tag{1}
$$
There is no sign assumption on an individual increment.

Uniformly in every mask,
$$
 D^{-1}\le r_A\le D,\qquad D=C(1+\beta)^{3/2}\ge 2.                  \tag{2}
$$
For the lower bound let $M(a,u;a',v)$ be the reduced kernel on $A+e$ with $u,v$ at $e$. In the last variable it is a positive mixture of $\exp(b\cdot v)$ on the unit quaternion sphere with $|b|\le 3\beta$ by the incident endpoint weights. For each fixed $u$, average over the spherical ball about $u$ of radius $(1+\beta)^{-1/2}$. The mean vector is within $C/(1+\beta)$ of $u$ by rotational symmetry. Jensen gives average at least $cM(a,u;a',u)$. The ball has Haar volume at least $c'(1+\beta)^{-3/2}$. Apply Cauchy there, then to the diagonal integral in $u$, and integrate $a,a'$. This gives $P(A)\le D P(A+e)$. For the reverse bound purify by the positive kernel $T^{n/2}/\sqrt{\operatorname{Tr} T^n}$. Apply the lower bound on the complementary registers, including the entire purifying row, adding the same $e$. The same endpoint estimate holds on the untraced edge. Opposite reductions of a pure state have equal purities, by the singular values of the reshaped vector. No dimension bound for the link Hilbert space is used.

**Normalized experiment.** In each of two independent runs $h=0,1$, include $A$ at zero, offer a fair prior switch $i_h$ for adding $e$ and include a full swap at the join ending at $n/2$ only in run 1. Draw the fields and switch jointly, normalizing separately at each $h$. Moving the full swap around the arc complements the zero mask in run 1, as in [RMJ131](remote131.md). Thus the posterior odds of adding $e$ are $r_A$ and $1/r_B$. Condition the pair on different switches, **at fixed $A,e$**. Write $i_h=h\oplus c$. Then
$$
 \Pr(c=0):\Pr(c=1)=Z(A)Z(B):Z(A+e)Z(B+e),\qquad E(-1)^c=d.
$$
The probability of differing is at least $2D/(1+D)^2$, by minimizing the bilinear probability at the corners of the range from (2). Costs of $k$ independent accepted pairs add in expectation. Requiring $k$ simultaneous successes without retrying separately raises the probability to its $k$th power. Each preselection run by joint Haar and switch rejection costs at most $\exp(24\beta nV)$ proposals in expectation. Fixing the switch during rejection would keep its prior. Reusing one pair to estimate $d^2$ would give one.

## 2. Cancellation after removing trees

Treat the two runs as four sheets with labels $(j,h)$, $j=0,1$ the replica. Given $c$, group the four weights for each temporal plaquette or each occurrence of a spatial half plaquette into $W$. This is one group per base plaquette occurrence. Expand each as
$$
 W=a+(W-a),\qquad a=e^{-8\beta w},\quad
 w=1\ \text{or}\ 1/2.
$$
Mark the second term. Conditional on all fields and $c$, the independent mark probabilities are $1-a/W$. This is a positive expansion under the **discordant** law above, with its original denominator. Compare [BR27.1](bridge27.md) for a different split and two copies.

In each time step form the spatial graph of marked temporal plaquettes, one edge per marked base plaquette. Repeatedly delete degree-one edges. Indeed, integrating the four time links at a leaf gives the constant
$$(\int e^{-\beta H(U)}\,dU)^4-e^{-8\beta}$$
in place of its marked factor. Each link occurs once in the corresponding plaquette, even with the terminal assignments, and no other surviving factor uses it. Keep this constant for the whole mark pattern. Isolated unused links integrate to one.

Connect the remaining marked groups to their base link variables by incidence, including the marked spatial halves, projecting away sheet labels. A terminal spatial incidence runs from the step to the next row. Starting spatial and time-link incidences stay at the starting time. Let $W_e$ be the event that the component of the spatial link $e$ at zero has a closed walk with an odd number of terminal crossings of the remote join. Equivalently its signed temporal winding is odd. Then
$$
 \boxed{\quad d=E[(-1)^c 1_{W_e}],\qquad
  G_n/V\le C\log D\ \overline{\Pr(W_e)} .\quad}                      \tag{3}
$$

For each fixed mark pattern off $W_e$, assign a bit $l$ to every link and group vertex in that component. It changes across remote terminal incidences only. This is consistent by the closed walk test. On the component relabel $(j,h)\mapsto(j\oplus l,h\oplus1)$, using each vertex's bit, and toggle $c$ globally. Elsewhere keep labels unchanged. At a remote terminal the change in $h$ is compensated by the change in $l$. At the terminal $e$ at zero, $h\oplus c$ is unchanged. Every other zero assignment is independent of $h,c$. Thus all surviving factors agree under this Haar permutation, including mixed spatial halves. Deleted constants agree too. This bijects the two **unnormalized** contributions, proving the first equality. By (2), $|\operatorname{atanh} d|\le\log D$, so convexity on the positive half interval gives $|\operatorname{atanh} d|\le C\log D\,|d|$.

A winding component must cross every step through a remaining temporal plaquette. Indeed a terminal spatial half alone touches only the terminal row, and a starting half only the starting row. All temporal groups in each connected surviving spatial graph of that step belong to the same component via the common time links. Each nonempty such graph has minimum degree two and hence at least four edges on this torus. The component therefore contains at least $4n$ marked groups. In the group adjacency graph via shared base links the degree is at most 36, since a link has at most ten incidences. There are at most $10\cdot144^{k-1}$ connected sets of $k$ groups touching the root, by encoding an ordered rooted spanning tree and a neighbor for each child. Keep a connected subset of exactly $4n$. The conditional mark probabilities are at most $1-e^{-8\beta}$. Thus
$$
 \Pr(W_e)\le [144(1-e^{-8\beta})]^{4n}.                            \tag{4}
$$
This is uniform over both orientations and every fixed prefix, without conditioning the fields again. In particular at fixed finite $s$, taking $n$th roots gives the second eigenvalue of $T/\|T\|$ at most $[144(1-e^{-8\beta})]^4$ whenever the base is below one, since $G_n\ge\log(1+\lambda_2^n)$. This small-$\beta$ regime does not reach the selected refinement.

## 3. The unsigned test fails after averaging

For the split above there are absolute $\beta_0,c_0>0$ such that for every $\beta\ge\beta_0$ and sufficiently large even $n$,
$$
 \liminf_{s\to\infty}\ \overline{\Pr(W_e)}\ \ge c_0               \tag{5}
$$
for a **uniform random order**. We give the counting details because a bad first edge alone would have zero weight in this limit.

First use one ordinary $n$- or $2n$-circle. In each step of a chosen $n$-block, retain each temporal plaquette independently given the field with probability $1-e^{-\beta(2-H_f)}$. In the $2n$ case use consecutive steps along one sheet path through the remote swap. Project the retainments to the base. For any deterministic set of $k$ such faces the probability all are missing is at most
$$
 e^{-2\beta k} E\exp(\beta\sum H_f)\le (K e^{-\beta})^k .          \tag{6}
$$
Use $H_f\le2$ to replace half the exponent, then the ordinary fractional fold after [S19.3](sharpen19.md). Even a factor polynomial in $\beta$ in $K$ suffices. Directly, in (S19.2) repeat one crossing layer and one of its two neighboring tangential layers, with weakened couplings $\beta/2$ at those $k$ faces. The crossing convolution is positive by the exponential dot-product series and commuting gauge projection. Schatten Hölder over the period then over the two square-root factors gives that fold. Repeating in all four axes preserves expected mark counts and ends with whole orientation classes weakened. The probability any class is weakened is at most $k/(n' V)$ for actual period $n'$. Each terminal partition is at most one and the ordinary partition is at least $\exp[-C n' V\log(2+\beta)]$ by restricting every link to radius $(1+\beta)^{-1/2}$ about identity. This proves (6) with a polynomial factor, enough below.

Give every spatial edge a test strip. For an $x$ edge take $n$ adjacent $xy$ squares consecutive in $y$, with the square based at that edge in the middle. Use $yz$ and $zx$ for the other directions. Take $s\ge 8n$. Form the cylinder of these $n$ squares versus circular time steps. A site is open when all four temporal plaquettes on the square in its step are retained. Adjacent open sites give connected surviving groups, since their four-cycles survive deletion and share projected links. In particular a vertical winding of odd degree in the open component of the middle site at step zero implies $W_e$ whenever these retainments are included among the marks. Consider failure of this open-site test. All strips use the same family of retainments.

**Witnesses.** Write $b=\lfloor n/4\rfloor$. Failure has a witness consisting of a connected set of closed sites allowing diagonal neighbors, either of size $k<b$ within distance $2k$ of the root, or of size $k=b$ anywhere in the strip. A closed root suffices. Otherwise lift the open component to the strip with time unwrapped. It is finite on failure. Indeed a nonzero winding walk contains a simple nonzero winding cycle, which has winding $\pm1$ on the cylinder by the planar Jordan curve theorem. Surround the finite lift by its outer boundary of neighboring closed cells, counting the sides outside the strip as closed. Tracing the exterior edges of the union of unit open squares gives a surrounding walk of such cells with diagonal steps allowed. If the walk uses a side, follow it from the middle column to the first side for at least $b$ distinct in-strip cells. Otherwise take $b$ connected cells if possible. A smaller surrounding set is within twice its size of the root. Connected subsets of size at most $b$ project injectively by their time diameter. For a specified root and $k$ the number of witness choices is at most $C^k$, by a starting cell and an ordered spanning tree with at most eight neighbor choices. There are $O(k^2)$ possible starts even for $k=b$.

**Many failures.** Temporarily allow up to $4|A|$ deterministic closed sites among all spatial squares and time steps. They are counted once each, even if shared by many strips. Suppose at least $3V/8$ roots fail. For each failed root choose a witness and put an interval of radius $4k$ around the root in its line of squares. This contains every spatial index of its witness. On each line independently keep disjoint intervals greedily, longest first. The discarded centers are within twice a retained radius of the corresponding retained center. Thus the sum $L$ of retained witness sizes is at least $c_* V$ for an absolute $c_*>0$. The selected sites are all distinct. Indeed within a line they belong to disjoint intervals and across lines their based squares differ.

For fixed selected witnesses, at least $L-4|A|$ of the sites must be genuinely closed. Choose one missing face per such site, with at most $4^L$ choices in all. Each time face belongs to at most four spatial squares in its step, so (6) bounds this probability by
$$
 4^L(Ke^{-\beta})^{(L-4|A|)/4}.
$$
There are at most $2^{3V}$ choices of centers, at most $2^L$ compositions of $L$ into their sizes in a fixed center order, and at most $C^L$ choices of witnesses. Summing over $L\ge c_* V$ proves an upper $e^{-c'\beta V}$ for many failures under the ordinary comparison, uniformly for any fixed set of deterministic closures with $|A|\le\delta V$, for small absolute $\delta$ and all sufficiently large $\beta$. This count uses no independence between strips.

**Pay for the prefix.** Now fix any such prefix $A$. Given orientation $c$, the block $h=c$ has **no** additional swap at $e$. Its law is independent of the candidate $e$ and differs from the ordinary comparison only by the $A$ swaps at zero. The normalized field density ratio is at most $e^{C\beta|A|}$ by bounded changes of incident plaquettes in numerator and denominator. Force closed every site at step $n-1$ whose square contains an edge of $A$, at most $4|A|$ sites. All other retention kernels are unchanged for the same fields. The many-failures bound therefore stays exponentially small in $V$ after decreasing $\delta$. Use the same uniforms for the actual group marks as for the retained faces. Since $a/W=\prod_{j,h} e^{-\beta(2-H_{j,h})}$ at each temporal group, marks contain the test's retained faces outside the deletions.

For each $c$ the mean test failure probability over all $3V$ roots is thus at most $1/8+o_s(1)$ at fixed $n$. Restricting to $e\notin A$ costs at most $3V/(3V-|A|)$. The actual orientation weights depend on $e$, so upper bound failure by the **sum** of the two failure probabilities. This still leaves a positive probability of $W_e$ for uniform remaining $e$. Under the random order this holds at every one of the first $\lfloor\delta V\rfloor$ positions, proving (5).

## 4. What is left to estimate

Take $s\to\infty$ first at each fixed period and coupling. For the matched edge via [DB130 (3)](doubling130.md) seek an exponential at rate $g/m$ for the signed mean in (1) on an unbounded sequence of even periods per cutoff, with common $g>0$. A stronger sufficient target is the same rate for the average of $|E[(-1)^c 1_{W_e}]|$, taking the absolute value **after** summing the two orientations. Equation (5) rules out dropping this cancellation for this split and order. Next test the conditional orientation bias on surviving winding components, retaining their actual weights. A gapless pressure $a(n)\gtrsim n^{-3}$ would violate the signed target. Independent binary modes of fixed lattice energy $E>0$ at each site give density $\log(1+e^{-nE})$. One extra mode of arbitrarily small energy, or an additional zero, contributes at most $\log 2/V$ regardless of its visibility. Even a rare stationary state of mass $\epsilon$ can support such a slow mode in a two-state chain $(1-\lambda)\Pi+\lambda I$ with redraw $\Pi$ and $\lambda\uparrow1$. None of the pressure tests alone identifies the total interacting theory or excludes hidden vacua.

**Why retain signs.** Even an entrywise positive, positive-definite transfer can have $d<0$. Use two four-dimensional registers $A,B$ each split into two orthogonal doublets, and a qubit $e$. Take the equal mixture of a maximally entangled pair on $(A_1,e)$ times a uniform $B_2$, and the reverse with $(B_1,e)$ and uniform $A_2$. Use equal positive Bell amplitudes. This density is a projection divided by four and has nonnegative entries, so the projection serves as transfer for every period. Then $P(A)=P(B)=1/4$, $P(A+e)=P(B+e)=5/16$. Both ratios exceed one. Adding a sufficiently small positive multiple of the identity plus uniform redraw preserves the strict result at any fixed period by continuity. This does not claim Wilson locality.

For a signed read of (1), make four independent runs until first success, one for each probability $p_h(i)=\Pr(i_h=i)$. Take $H_F=\sum_{j=1}^F1/j$ with $F$ the failure count. Then $EH_F=\sum_{j\ge1}(1-p_h(i))^j/j=-\log p_h(i)$. Half the difference of the log odds (run 1 minus run 0) gives $\operatorname{atanh}d$. Each waiting time has mean at most $1+D$ and exponential tail on that scale. Each harmonic sum has second moment $O(\log^2 D)$ by $H_F\le 1+\log(1+F)$ and that tail. Averaging $k$ independent repetitions including fresh positions costs $O(kD)$ ideal run draws and gives variance $O(\log^2 D/k)$. This does not infer an asymptotic upper from finite samples.

## 5. Source contacts and controls

After [GE131 §5](geometry131.md), these further passages in the pinned OpenAI TeX informed the proof design. They supply no Wilson theorem.

- [Euclidean, exact.tex 100–139](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/exact.tex#L100-L139) uses the compressor with replica coordinates kept at zero displacement. Here the base incidence graph must be shared before sheet relabelling.
- [Arithmetic, main.tex 2449–2488](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2449-L2488) contracts singleton factors against unit vectors under the common-measure assertion and then invokes the modular bound with both errors. Here tree integrations yield actual constants which must stay in the pattern weights.
- [Adelic, main.tex 14487–14562](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L14487-L14562) subtracts squared baseline distances before estimating tails, then uses the CAT(0) diagonal inequality. The distinction in (3) is between a signed subtraction and its unsigned witness.
- [Simultaneous, main.tex 10459–10489](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L10459-L10489) keeps floor taps in a triangular change with fresh fields before decoupling contexts and charging a mask defect. Here the unchanged block depends on the orientation. Both failure bounds are paid.
- [Dedekind, main.tex 7469–7518](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L7469-L7518) sums separately scaled digit losses before bounding a carry by a lattice count, using the assembly estimates. Here rare simultaneous failures are counted before paying the common change of measure.

Compare Matthew B. Hastings, Iván González, Ann B. Kallin and Roger G. Melko, [equations (10)–(11)](https://arxiv.org/pdf/1001.2335#page=3) on successive swap ratios, and Jens Langelage, Gernot Münster and Owe Philipsen, [Fig. 1, equation (13)](https://arxiv.org/pdf/0805.1163#page=6) on the leading tube of area $4n$. The argument uses neither a truncated series nor a simulation. Targeted main and open PR searches on Wilson local sewing, conditional mutual information and relative entropy swaps returned no matching item. [Finite controls](tensor132.py) test the algebra, winding relabelling, tree deletion and spectral limitations, including a $\mathbb Z_2$ square with exact finite Haar sums evaluated in floating point. Same-family exploration.
