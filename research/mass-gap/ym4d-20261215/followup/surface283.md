# OS283. One-sided prediction and raw motion of a Wilson surface reading

30 December 2026 UTC. Working deduction on [SH229 §§2–3](shell229.md), [MT200 §§1–4](match200.md) and [BC280 §3](binary280.md), including their same-law inputs. The last control answers the question about the frozen strips of [MR282](redraw282.md). [Finite checks](surface283.py). Same family, separate context. No empirical input or independent verification.

## 1. A fixed shift on overlapping cubes

Use unselected isotropic pure Wilson SU(2) in four dimensions, probability Haar, cost $\beta(1-\operatorname{Tr}U_p/2)$ per positive square, $\beta\asymp\log m$ at inverse spacing $m$. Use stationary time on each periodic spatial cylinder with both spatial half weights, integrated time links and division by that cylinder's own Perron value. Take the local spatial limit at each cutoff. Use the stated Wilson conditionals, symmetries, reflection positivities and transfer cones. Take the BC280 §3 all-family buffered completion at one free ultralimit $\omega$. Assume the centered space is nonempty and write $g\ge0$ for its physical bottom, including any extra zero.

Count lengths in units of $l=2\lceil m/2\rceil$ steps. Take positive integers $n$, $n\le r\le 2n$. The future cube of radius $r$ starts at time $n$, with spatial center zero. The other is its mirror, ending at zero. Let $\lambda_r$ denote the mesh limit of the centered reflected norm at this radius and separation, suppressing $n$. At each cutoff choose **any** real centered gauge-invariant raw unit reading $f$ on the tangential boundary of the future cube attaining the supremum to within $1/m$. Use its mirror $a$ on the other cube. Thus $E af\to_\omega\lambda_r$. Here and below the mesh limit comes before increasing $n$. The same norm is obtained with full cubes, by [SH229 (4)](shell229.md). Its proof, conditioning each interior on its pins and gauge averaging, works at each of these sizes. We allow the reading to vary with both indices and the cutoff. We do not restrict the optimizing problem to indicators.

Let $f_1$ be the translate of this very reading one unit later, and $C_1$ its closed cube. Write $\overline{\cdot}$ for the arithmetic mean over the $n+1$ radii. Put
$$
 A_n=\overline{\lim_\omega \tfrac12 E|f-f_1|^2},\qquad
 B_n=\overline{\lim_\omega E\operatorname{Var}(f\mid C_1)}.
$$
One may use just the tangential boundary of $C_1$ for the conditioning in $B_n$. The claim for both choices is
$$
 \boxed{\quad A_n\to 1-e^{-g},\qquad B_n\to 1-e^{-2g}.\quad}       \tag{1}
$$
In addition
$$
 \boxed{\quad A_n=O(n^{-3})\ \text{with an extra invariant},\qquad
 A_n\ge c n^{-2}\ \text{eventually with a simple vacuum}.\quad}   \tag{2}
$$
Thus a positive lower on either mean along an unbounded sequence suffices for a fixed physical loss after **every** wait. For instance $A_n\ge b>0$ there gives norm factor at most $(1-b)^u$ at each physical increment $u>0$ on the entire centered completion, including normalized surviving vectors. Unbounded $n^3 A_n$ already characterizes simplicity. The first statistic uses raw readings on overlapping boxes. Selecting them still requires the long reflected norm comparison.

### Proof

Use also the radius $2n+1$. By inclusion the norms increase with $r$. Uniformly over the indicated radii,
$$
 e^{-gn-o(n)}\le\lambda_r\le e^{-gn}.
$$
Indeed a fixed positive buffer arbitrarily small gives the upper as in SH229 §3. For $E>g$ a fixed raw-normalized centered buffered generator has positive squared weight $w$ below $E$ by totality. It fits even the smallest box eventually and gives $w e^{-nE}$. This proves the asymptotic and permits all divisions below for sufficiently large $n$.

Write $C$ for the larger closed cube of radius $r+1$ starting at time $n$. It contains the supports of both $f$ and $f_1$. In this proof norms and pairings of families denote limits of raw ones. Set
$$
 P=E[a\mid C],\quad d=\|P\|,\quad W=P/d,\quad
 \alpha=\lambda_r/d,\qquad q=e^{-g}.
$$
One can normalize at each cutoff instead, assigning zero when a denominator vanishes. Conditional expectations here always use the true marginal, integrating all unobserved exterior data. By testing $f$ and then applying reflected Cauchy to the two differently sized readings,
$$
 \lambda_r\le d\le\sqrt{\lambda_r\lambda_{r+1}},\quad
 \|W-f\|^2=2(1-\alpha)\le\log(\lambda_{r+1}/\lambda_r).           \tag{3}
$$
In fact the dual maximizer $P/d$ is centered, gauge invariant and supported on $C$. The reflected squared norms at separation $n$ for it and $a$ are bounded by the two displayed $\lambda$'s. No infinite flat-slice Markov property enters. The last bound in (3) has mean $o(1)$ by telescoping.

For either choice of the later conditioning $\mathcal D$,
$$
 \alpha\lambda_r^{1/n}\ \le\ \langle W,f_1\rangle
 \ \le\ \|E[W\mid\mathcal D]\|\ \le\ \alpha q .                 \tag{4}
$$
The left bound follows from $\langle W,f_1\rangle=E[a f_1]/d$ and spectral Jensen on the normalized positive contraction raised to $l$ steps, padding the reflected squared norm to one at zero. For the right bound test any centered unit reading on the later cube. Both vectors buffered by $n/2$ have norms at most $\sqrt{\lambda_r}$. Their remaining one-unit transfer has norm at most $q$ on centered vectors. This argument also works on a sequence of dual maximizers by the all-family hypothesis. Conditional Jensen supplies the middle inequality.

By (3)–(4), $\overline{\|W-f\|^2}\to0$ and
$$
 \overline{\|E[W\mid\mathcal D]-q f_1\|^2}
 \le 2q\,\overline{q-\alpha\lambda_r^{1/n}}\to0.
$$
Projection contracts. Replacing $W$ by $f$ therefore gives (1), even with mean absolute errors tending to zero. A useful alternate implementation of $B_n$ uses the actual prediction $P$ instead of $f$, divided by its own rms. The conditional mean-square loss is twice the variance if implemented by comparing two conditionally independent copies. The factor two must be removed.

With a second invariant, $\lambda_r\ge 1-O(r^{-2})$ uniformly in $n$ by the spatial average of SH229 §3. Its raw error uses the summable-on-lines inverse-square bound on the noninvariant part and is independent of the final transfer power. Consequently the mean log ratio in (3) is $O(n^{-3})$ and $1-\lambda_r^{1/n}=O(n^{-3})$. Since $\|W-f_1\|^2\le 2(1-\alpha\lambda_r^{1/n})$, the squared triangle inequality proves the first half of (2).

With a simple vacuum, the mesh limit of the raw joint invariant part vanishes for every chosen reading by [MT200 (6a)](match200.md) with any fixed forward buffer. Take an integer shift $j=\lceil Dn\rceil$ for a large absolute $D$. The original and translated supports have separating gap at least $(D-4)n$. Reflected Cauchy across this gap gives absolute raw covariance at most $C/(D-4)^2$ in the mesh limit. Indeed apply MT200 (1) to the two reflected orientations with box scale $2nl$ and integrate the positive band bound $C(2nl\,E/m)^2$ against the exponential at this gap, using contraction above the low band. Constants are uniform by this rescaling. Choose $D$ to make the bound at most $1/2$. Then $1\le\|f-\tau_j f\|\le j\|f-f_1\|$ by stationarity, giving the second half.

## 2. An exclusion using the Wilson action

For this same choice of readings, let $Z$ be any centered real linear combination of $\operatorname{Tr} U_p/2$ on $o_m(m^4)$ distinct elementary unoriented faces at each fixed $n,r$. In particular one can use an entire cubical surface. Suppose
$\overline{\lim_\omega\|Z-f\|_2^2}\to0$. Then its coefficients must satisfy
$$
 \boxed{\qquad \overline{\lim_\omega (1+\beta)^{-2}\sum_p c_p^2}\to0.\qquad}   \tag{5}
$$
This excludes every such approximation with $\operatorname{Var}Z\le C(1+\beta)^{-2}\sum c_p^2$ at fixed $C$. The conclusion uses finite $g$, including zero.

To see this, for $0<\delta<1/2$ translate $f$ by an arbitrary lattice vector $v$ with time coordinate in $[0,\delta l]$ and spatial coordinates of modulus at most $\delta l$. Its support remains in $C$. In the joint time-transfer and spatial-translation spectral measure of the reflected vector for $f$, weight by $x^{nl}$, where $x$ is the transfer eigenvalue variable. The total weight tends to $\lambda_r$. On $-m\log x>g+1$ the weight is at most $\exp(-(g+1)nl/m)$, thus a fraction $e^{-n+o(n)}$ in the mesh limit. On the rest the cone in MT200 §2,
$|\sin(p_i/2)|\le\sinh((-\log x)/2)$,
bounds each principal spatial angle by $C(g+1)/m$. Hence the real part of the extra multiplier $x^{v_0}e^{i p\cdot v_{\rm space}}$ is at least $1-C_g\delta$ there. It follows that
$$
 \langle W,\tau_v f\rangle=E[a\,\tau_v f]/d
 \ge\alpha(1-C_g\delta-e^{-n+o(n)}).
$$
Using (3) gives $\limsup_n\overline{\lim_\omega\|f-\tau_v f\|_2^2}\le C'_g\delta$ uniformly even for shifts chosen separately at each cutoff from this deterministic list.

A uniform shift in the list sends each face into the support of $Z$ with probability $o_m(1)$ by counting shifts. Thus some shift leaves $1-o_m(1)$ of the original squared coefficient mass outside the translated support, using the reverse shift in the counting argument. By [MR282 (6)](redraw282.md) applied to $Z-\tau_v Z$, its raw squared norm is at least $c(1-o_m(1))(1+\beta)^{-2}\sum c_p^2$. On the other hand its norm is at most $2\|Z-f\|_2+\|f-\tau_v f\|_2$. Take the mesh limit, average, send $n$ to infinity and then $\delta$ to zero. This proves (5). The conditional opposite-pair lower in MR282 is essential to this argument. Arbitrary nonlinear functions and unbounded susceptibility remain possible.

## 3. Two fixed endpoints can conceal the entire motion

Here is a control on the stationary line, with a positive physical edge $E>0$, strictly positive transition entries, positive definite reversible transfer and an exact maximizing rare indicator. Even the supremum over the MR282 redraw schedules has $D_K=0$ for each fixed $K\ge 2$ after the mesh limit. In contrast (1) sees the ordinary loss exactly in the limit. This is a one-dimensional Markov field, with no claim to the Wilson cones, geometry or infinite-volume identification.

### Construction and spectral bounds

Use integer $m$ large. Put $p=1/m$, $\pi=(p,1-p)$, $u=e^{-E/m}$ and $B=uI+(1-u){\bf1}\pi$. Replace each of the two states by a fiber of $s=2^{m^3}$ points with uniform conditional law. For each of $D=m^{40}$ independent labels take three independent uniform permutation matrices $P_1,P_2,Q$ of size $s$. A single labeled transition matrix $M$ has diagonal blocks $B_{ii}(P_i+P_i^*)/2$ and off-diagonal blocks $B_{12}Q,B_{21}Q^*$. These are stochastic and self-adjoint in the state measure $\nu(i,x)=\pi_i/s$ by detailed balance. On functions constant on each fiber they act by $B$. Write $H$ for the average of the $D$ transitions. We select a realization with both of the following properties.

* On the orthogonal complement of the two-dimensional fiber-constant space, $\|H\|\le m^{-12}$.
* In the undirected multigraph of permutation edges, the radius $m^2$ ball about a $\nu$-distributed point is a tree except with probability at most $m^{-12}$. Loops and parallel edges count as defects.

For the first claim restrict the matrices to the indicated invariant complement. Their means vanish there and their norms are at most one. With $k=m^3$ expand the trace of the $2k$-th power of the restricted average. A word containing a label only once has zero expectation, by conditioning on all remaining labels. The other words use at most $k$ labels and number at most $kD^k k^{2k}$. Each trace is bounded in modulus by $2s$. Thus
$$
 \Pr(\|H|_{\perp}\|>m^{-12})\le 2sk \left(k^2m^{24}/D\right)^k=o(1).
$$
For the second property expose each permutation or inverse only as needed in a breadth-first search from a given root. A queried image not previously determined is uniform over its unused fiber targets. Skip the already exposed reverse incidence of the parent edge. Until a collision, the only determined incidence at a newly found vertex is this parent. Even exposing edges at the last level takes at most $T=(3D+1)^{m^2+2}$ queries. At each fresh exposure the probability of hitting a previously seen vertex is at most $(T+1)/(s-T)$. Thus the expected $\nu$-mass of bad roots is at most $T(T+1)/(s-T)=\exp[-\Omega(m^3)]$. Markov's inequality gives both requirements simultaneously. This proof does not infer expansion from local girth.

Set $\eta=m^{-10}$, $\rho=m^{-12}$ and
$$
 R=(1-\eta-\rho)H+\eta I+\rho{\bf1}\nu .
$$
All transition entries are positive. The restriction to the complement has spectrum in $[\eta-m^{-12},\eta+m^{-12}]$. The two remaining eigenvalues are one and $v=(1-\eta-\rho)u+\eta$, with $-m\log v\to E$. In particular tiny holding is justified by the two-sided norm estimate. In the stationary Markov reconstruction a future reading projects onto the time-zero state by conditional expectation. Thus every centered physical-time transfer has the uniform norm upper $v^{\lfloor mt\rfloor}$ at the cutoff and the normalized first-fiber hit attains it. This gives a simple vacuum and bottom $E$ on the buffered all-family limit. The fast complement disappears after any fixed positive buffer. On bounded readings even the rare sector can disappear, since the $L^1$ norm of its unit vector tends to zero. A matched totality assertion cannot be read off from the gap.

For any two intervals at separation $j$, conditioning on their nearest endpoints shows that the centered reflected norm is $v^j$ and the diagonal indicator optimum is attained by that same hit. With the nearest endpoint used for $f$, the raw one-step-in-physical-units statistics of §1 on this line are $1-v^l$ and $1-v^{2l}$. The second identity follows by conditioning on the nearest retained point. Replacing $E$ by $1/m$ in the construction gives an extra invariant in the limit and both losses vanish. For a gapless simple-vacuum comparison in an ordinary reconstruction, independent stationary fair refresh chains at positive rates $2^{-j}$ have a total orthonormal basis of finite sign products. Only the constant has zero energy and the one-coordinate shift losses tend to zero as $j\to\infty$. The larger all-family cutoff completion can acquire extra invariants. This product control has no claim to (2).

### The redraws

Return to the notation of MR282, now with a line in place of the cubical field. Take $r=\lceil Km\rceil$, $n=2\lceil K^2m/2\rceil$, $N=\lfloor(n-1)/2\rfloor$. Shell $S_i$ consists of the points at $\pm(r+i)$. Let $A$ be the first-fiber hit at $r$, with copy at $r+n$. Thus $b=v^n$, and $a=({\bf1}_A-p)/\sqrt{p(1-p)}$ is raw unit. Use the same exterior-measurable weights, nearest-neighbor connected redraw components, span restriction on shells $0,\ldots,2N$, and $\sum h_j^2\le m^2$.

Call a path good if in $[-r-2N,r+2N]$ all its transitions use actual permutation edges, it never immediately reverses an edge and every visited vertex has a tree ball as above. At stationarity failure has probability $O_K(m^{-9})$. Indeed the interval length is $O_K(m)$, the hold or full refresh probability per step is $\eta+\rho$, and the bad-root mass is at most $m^{-12}$. Given the previous edge the probability of taking its reverse by the same label is at most $1/D$. Other parallel edges are excluded by the tree requirement. Goodness can be defined on the observed path alone by requiring the edge and no-reversal conditions geometrically. For fixed $K$ the interval length is eventually less than $m^2$. Each subpath of a good path is therefore the unique simple graph path of its length between its endpoints. In comparing two good paths with shared endpoints, the witnessing tree ball is the same.

Consequently $a$ can be reconstructed from each pair $S_i$, $0\le i<N$, with mean square error $O_K(m^{-8})$. Use the unique simple path of the prescribed length when it exists uniquely, zero otherwise, and bound the squared error on failures by $4/p$. The conditional predictor is at least as accurate. Upon centering and normalizing as in MR282 this gives $\|f_i-a\|_2^2=O_K(m^{-8})$ uniformly. Indeed $\|z/\|z\|-a\|\le2\|z-a\|$ for unit $a$ and nonzero $z$. Apply the same argument to $N^{-1}\sum f_i$ to obtain $\|W-a\|_2^2=O_K(m^{-8})$.

In each redraw the component containing $r$, if any, cannot reach either end of the interval. It would then meet both shell indices $0$ and $2N$. Its two adjacent untouched points thus lie in the interval. When both paths are good those two points fix the entire component and in particular $a$ does not change. All path marginals remain stationary by the MR282 weight condition, including for changing kernels. Union bounding over at most $m^2+1$ path marginals and using $\|a\|_\infty^2\le1/p$ bounds the expected maximum squared change of $a$ by $O_K(m^{-6})$. The expectation of the maximum squared discrepancy $|W-a|^2$ is at most the sum of its marginal expectations, also $O_K(m^{-6})$. This bound is uniform in the schedule. Hence $D_K=0$, even with a simple vacuum and a strictly positive edge. This defeats necessity of the proposed lower in MR282 (4), including its frozen-strip version. It leaves sufficiency untouched.

## 4. Sources and decision

Richard C. Bradley, [On Mixing Properties of Reversible Markov Chains, Theorem 1.1, (1.14)–(1.15), proof §3](https://arxiv.org/pdf/1403.4895#page=5), constructs a countable stationary reversible chain with exponential ordinary mixing and no decay of the maximal correlation between a point and two enclosing endpoints. His proof takes independent components and can vary the predicting coordinate with the distance. Our control requires the actual maximizing rare coordinate, positive transfer and persistence under all the stated path schedules. For the permutation exploration compare Charles Bordenave and Benoît Collins, [Eigenvalues of random lifts and polynomials of random permutation matrices, Lemma 23, proof through (37)](https://arxiv.org/pdf/1801.00876#page=27). Their fixed-degree asymptotic freeness theorem is not used at increasing degree. The trace and exploration bounds here are elementary. Default branch code searches for interlaced mixing, high girth and random lift returned no matches. Open PR searches for the first two returned none and random lift returned unrelated material. Compared SH229 (4)–(6), BC280 (4), AR281 (1)–(4), MT200 (1), (6a) and MR282 (2)–(6).

**Decision.** On the [UV235](outside235.md) trajectory test the raw shift in (1) on the very same near optimizers before estimating conditional variation through two frozen surfaces. A uniform lower on this mean needs no further inference from the interior dynamics. For simplicity alone target unbounded $n^3 A_n$. A lower under a fixed bound on the readings could lose a rare optimizer. No such Wilson lower, positive interacting signal, total continuum identification, vacuum simplicity or physical gap is established here.
