# PR127. A common redraw time for rare Wilson returns

Working argument. Independent review is open. The uniform escape estimate below remains open.

## 1. The experiment and its price

Use [MP112 §§1,4](match112.md)'s selected infinite-volume phase at each dyadic inverse spacing $m$, including its existence and symmetry inputs and [MA63](match63.md)'s positivity, ergodicity, Gram and continuity hypotheses. The law is pure isotropic four-dimensional Wilson SU(2) with probability Haar and plaquette cost $\beta_m(1-\operatorname{ReTr} U_p/2)$. The physical time transfer retains both spatial halves and all time transports with its actual Perron normalization. The following experiment adds no seams or auxiliary thermal circle. Use a common free ultralimit $\omega$ on all fixed-window families, as in MP112. Ordinary joint limits work on a system closed under the constructions below.

Take **either** of two choices of events.

* For each fixed physical box size use any gauge-invariant event of the tangential links on its cubical boundary.
* Under [CF124 (1),(3)](match124.md) and its hypotheses, use only events of the form $g=1$ and $A\in E$, with its single success flag $g$ and its rounded invariant adjoint collar $A$. Take $K$ sufficiently large and fixed, then the mesh $m^{-D}$ sufficiently fine, using MP112 (2). This version uses $O_R(m^3\log m)$ bits on a collar of constant lattice width. The original flag is included.

Allow any translations and boxes of widths at most $Rm$ for each fixed $R$. In the second option use CF124's padding and boxes large enough for it. Write $N$ for the number of underlying links in the record including any flag, $N=O_R(m^3)$. Let $A_0$ denote the event, $p=\mu(A_0)>0$.

Color links by positive direction and parity of the sum of base coordinates. Redraw all links of each of the eight colors from their Wilson conditionals, then in reverse order. Repeat this symmetric sweep $n$ times. Write $U_i$ for the field after $i$ sweeps from the stationary phase. The quantity to bound **below** is
$$
 d_n(A_0)=\Pr\{U_n\notin A_0\mid U_0\in A_0\}.
$$
The event is released immediately. For every $n\ge1$ there is already a uniform Wilson estimate
$$
 d_n(A_0)\ \ge\ 1-e^{12\beta_m N}[C(1+\beta_m)^{3/2}]^N p .       \tag{1}
$$
Indeed a link has conditional density proportional to $e^{H\cdot u}$ on the unit quaternion sphere with $|H|\le6\beta_m$. A cap of radius $(1+|H|)^{-1/2}$ at the maximum gives the bracket as a supremum bound. No face uses two links of one color. In chronological order of the last updates the conditional density on any subset of the final record being updated is thus bounded by this price per link, including after averaging over unrecorded variables. Their product dominates the final record density given any start. In the initial stationary law the density on the same links is at least $e^{-12\beta_m N}$ against product Haar by counting their incident faces, conditioning first on the rest. This proves (1), even for lifts and flags chosen by the observer.

## 2. How an escape gives a rate

Call a raw family rare if its second norms are bounded and its support probabilities tend to zero along $\omega$. Use fixed physical supports and positive physical time buffers. Write $\mathcal H_{\rm r}$ for the closed span of their reflected vectors. Write $\mathcal H_{\rm b}$ for the corresponding span of uniformly bounded families. Then the full raw completion splits orthogonally as
$$
               \mathcal H_{\rm b}\oplus \mathcal H_{\rm r}.           \tag{2}
$$
Both summands reduce physical time. In particular a large late return on the second summand cannot be inferred from a tiny overlap with the first.

Fix $a>0$, $n=\lceil a m^2\rceil$. Suppose for **one** of the event choices that
$$
 \inf_{R\ge1}\lim_{\epsilon\downarrow0}\lim_\omega
 \inf_{\substack{A_0\text{ in size }R\\0<p\le\epsilon}}d_n(A_0)
       \ \ge c>0 .                                                   \tag{3}
$$
Use value one on empty classes. For $c\le1/2$ omit the events for which (1) already gives $1/2$. Define $\lambda(c)=1-\frac23(1-\sqrt{1-c^2})$. The physical conclusion is
$$
 \boxed{\quad H|_{\mathcal H_{\rm r}}\ \ge\
            \frac{-\log\lambda(c)}{96\sqrt a}.\quad}                 \tag{4}
$$
Under the analogous test at $1\le n=n_m=o(m^2)$, a positive bound depending on each fixed $R$ suffices to give $\mathcal H_{\rm r}=0$. No estimate for the bounded sector is needed for either assertion. If instead the rare spectrum reaches zero, then at every fixed $a$ there are arbitrarily near-absorbing rare events in (3) as the allowed fixed box grows. By (1) they must have $-\log p=O_R((1+\beta_m)m^3)$.

**Splitting.** Work with real marks first. The pairing of a rare family with any uniformly bounded family tends to zero by raw Cauchy. Each class is invariant under fixed forward translation, hence its closed span reduces the self-adjoint time operators. For a raw unit $h_m$ use clipping at integer levels $j$. Let $b_j=\lim_\omega E\min(|h_m|,j)^2$, $b=\lim_j b_j$. Choose $j_m\to_\omega\infty$ slowly enough that $E\min(|h_m|,j_m)^2\to_\omega b$. For instance maximize $j\le m$ with this quantity within $1/j$ of $b_j$, defaulting to one. The variable clipped at $j_m$ is approximated in limiting raw norm by the fixed clippings, squared error at most $b-b_j$, since the squared difference of nested clips is bounded by their difference of squares. The remaining soft threshold is supported with probability at most $1/j_m^2$. This proves (2). In particular if a raw representative has reflected vector in $\mathcal H_{\rm r}$, soft thresholding it this way preserves **that vector** in the limit and never increases its raw norm. Scale first if necessary.

**Shell representatives.** A rare mark can always be moved to the first record with arbitrarily small fixed additional clearance in the future. Enclose the support in a slightly larger box and take its conditional mean given the closed exterior. The finite Gibbs rule puts this mean on the tangential boundary. Every past test is exterior, so the reflected vector agrees exactly. For the second choice use the rounded projection of CF124, on a slightly enlarged box. Its reflected error vanishes by that note, and it vanishes on failure. Both operations contract the raw second norm. Apply the soft threshold of (2) to the output, retaining its support restriction on success. Thus iteration costs only an additive enlargement of the box per application. This is important for (4).

## 3. A polynomial with a relative loss at every frequency

Let $T$ be the raw symmetric sweep operator in the actual phase. Each color step is a conditional projection by the Gibbs rule, also for an infinite color since every finite subset has the stated independent law given its complement. The palindrome is a positive self-adjoint Markov contraction. Its powers enlarge support by at most 16 lattice layers per sweep, measured in the maximum coordinate norm on link endpoints. While that enlargement stays strictly future, every power preserves the reflected vector. Indeed when one layer acts on a cylinder we need integrate only the updated links in its support, an orthogonal projection fixing any past test. This also proves locality and preservation on raw second-norm cylinders by approximation.

For $n\ge1$ put $k=\lceil3\sqrt n\rceil$, and let $D$ be half the sum of $2n$ fair independent signs. Put $D'=D$ for $|D|\le k$, zero otherwise. With $C_j(\cos\theta)=\cos(j\theta)$ set
$$
 P(x)=E C_{|D'|}(2x-1),\qquad
 x^n\le P(x)\le1,\qquad
        1-P(x)^2\ge\tfrac23(1-x^n),\quad 0\le x\le1 .           \tag{5}
$$
Before replacing the tail the expectation is $x^n$ by the sign characteristic function. Each replaced term loses at most $\min(2,2D^2(1-x))$ in the deficit from one, by the geometric sum for unit phases. If $n(1-x)\le1$ the loss is at most $2(1-x)ED^4/k^2\le n(1-x)/6$ since $ED^4\le3n^2/4$. Otherwise it is at most $2ED^2/k^2\le1/9$. Use $1-x^n\ge\frac12\min(1,n(1-x))$ and $P\ge0$. This proves (5). Compared with [HB120 §1](tensor120.md), the error here is absorbed by each frequency's own deficit, with no precision chosen after seeing $c$.

For a rare shell representative $f$ and $K=T^n$, every nonempty positive-mass level set of $f^2$ belongs to the tested class. Given any $c'<c$, on an $\omega$-large set all such levels have escape at least $c'$ by (3). Integrate this inequality over the level to obtain, for $X=|f(U_0)|$, $Y=|f(U_n)|$,
$$
 2c' E X^2\le E|X^2-Y^2|
 \le\sqrt{E(X-Y)^2 E(X+Y)^2}
 =2\sqrt{(E X^2)^2-(E XY)^2}.
$$
Hence $\langle f,K f\rangle\le\sqrt{1-(c')^2}\|f\|_2^2$. Equation (5) gives
$$
           \|P(T)f\|_2^2\le\lambda(c')\|f\|_2^2 .                  \tag{6}
$$
There is no independent sampling of the level sets and no assumption that a signed polynomial preserves small support.

Take any fixed $\tau>48\sqrt a$. Translate a rare mark forward by $\tau$ in physical time. Take a shell as above using less than half the excess for its enlargement. Since $16k/m\to48\sqrt a$, applying $P(T)$ preserves the translated vector, using $P(1)=1$. Its raw norm contracts by (6). Soft threshold again to obtain a rare representative of the resulting vector. The original buffer can be retained. Repeat any fixed $j$ times. Each intermediate box is still of fixed physical size, though this size may grow with $j$. Thus for the initial raw unit,
$$
               \|e^{-j\tau H}[h]\|^2\le\lambda(c)^j
$$
after refinement and $c'\uparrow c$. Positive spectral weight strictly below $-\log\lambda(c)/(2\tau)$ would contradict this bound as $j$ tends to infinity. Take $\tau$ down and use density, proving (4). For $k=o(m)$ take no translation. For each fixed number of repetitions the total lattice enlargement is $o(m)$, choosing fixed lattice padding at each shell step. One fixed larger physical box therefore suffices for every such limit, so iteration gives zero. Complex marks follow by real and imaginary parts.

## 4. Consequences, cost and controls

On [WT126](cycle126.md)'s and [TL125](lifts125.md)'s additional inputs, $M_2\ge e^{-o(s)}$ at the even period $\sim Cm\log S$ on their neutral comparison circle, $s=m^{12}$, $S=s/m$, would give the bounded edge $21/(11C)$ on this same phase and subsequence. Under (3) the full centered edge would then be at least the smaller of that number and (4), with simplicity and nonzero motion as in MP112. Each nonzero survivor of any limiting wait would have relative norm at most $e^{-t\,\mathrm{edge}}$ over any further fixed $t>0$. First select the infinite-volume laws, refine common fixed windows, then take late waits. No division by a vector disappearing along a moving cutoff wait is used. Neither required lower, nor identification with an interacting continuum theory, is established here.

**Finite upper cutoff for the escape test.** On those same inputs let $w_m=1-\log M_2=o(s)$, and choose any $J_m\ge1$ with $J_m\to\infty$, $J_m^2w_m=o(s)$. In (3) one can now test just $p\le J_m^{-2}$, with no outer $\epsilon$ limit, for the same full edge. For example take $J_m=(s/w_m)^{1/4}$. To verify this, split (2) instead between raw families of height $O(J_m)$ and those supported with probability $o(J_m^{-2})$. Orthogonality still holds, and the same diagonal clipping proof uses levels $j J_m$ throughout. All steps for the second summand are unchanged, including projection back to that summand after every enlargement.

For the first summand use [TL125 §§2–3](lifts125.md) with sign denominator a sufficiently large fixed multiple of $J_m$. Its last plane prediction estimate still holds. In [TT62 §§3–4](tensor62.md) the mesh log cost is $O(1+H_P^2+\log J_m)$, still within the same allowance since $\log J_m=O(\log S)$, and the two chronological bounds use only the raw unit norm and [MA63 (2)](match63.md). With the original $D=\lceil\log^2 S\rceil$ the final horizontal error still vanishes. By WT126 (1), monotonicity of the trace and TL125 §1, the parenthesis in TL125 (3) and the early $B_d$ are both $O(w_m)$. Thus the prediction error still vanishes and $J_m^2 B_d\le S^{12/11+o(1)}$ in TL125 (4). This proves the same $21/(11C)$ exclusion on that enlarged first summand. This cutoff uses the common heat price, without choosing separate denominators for each event.

For one fixed event, given independent exact phase draws on the needed window, ordinary rejection costs $1/p$ such draws on average per start. Given the start, evaluating the last event needs only the dependence region of radius $16n$, at most $O(n(Rm+16n+O(1))^4)$ single-link draws. Exact Haar rejection for one conditional link against its maximum costs $O((1+\beta_m)^{3/2})$ proposals on average by the same cap. Hoeffding gives $\lceil\log(2/\eta)/(2u^2)\rceil$ independent trials for additive error $u$ at failure probability $\eta$. The polynomial is used only in the proof. These counts give no exact phase sampler or uniform certification over events. The common number of sweeps differs from the physical elapsed time.

For a refreshed bit of stationary mass $p_m\to0$ with per-sweep retention $e^{-b_m/m^2}$, the escape from the rare letter is $(1-p_m)(1-e^{-n b_m/m^2})$. It tends to zero for $b_m\to0$ at every fixed $a$. Completely hiding the bit from the recorded shell could make the test vacuous, but then the shell-representation step fails for a surviving bit. A retained rare letter with fixed positive $b_m$ has positive escape. These are checks on the redraw statistic alone. A gapless bounded sector could pass a rare-only test. For example a zero-deleted massless gas fails the separate heat price by [GA30](activation30.md), regardless of any rare criterion. No artificial bit or gas is assigned a Wilson dynamics.

**One stronger alternative without a heat premise.** If the escape lower (3) holds through $p\le1/2$ in every fixed box, with no $\epsilon$ limit, (4) holds on the entire centered raw completion. Take any real centered raw unit and translate as in §3. Project onto its shell and subtract the new mean to obtain $f$. This changes its reflected vector by $o(1)$ since its original mean is zero. For a median $z$ of $f$, $|z|\le\sqrt2$. Take the positive and negative parts of $f-z$. Each has support of probability at most $1/2$. For the second record choice delete both parts on failure before applying coarea. This changes the parts by $o(1)$ in raw norm since the projection before centering is zero there, the mean and median are bounded and failure has probability $o(1)$.

The Dirichlet form of $1-T^n$ on $f$ dominates the sum on its two parts before deletion, by squaring differences at the two endpoints. Deletion changes this sum by $o(1)$ by contraction. The two squared norms sum to $\|f-z\|_2^2\ge\|f\|_2^2$ before deletion. Thus coarea and (5) again give (6) up to $o(1)$. Centering is preserved by $P(T)$. Iterate on the new centered input, omitting the soft threshold. This version asks only for the same single-event experiment at ordinary masses too. The required uniform lower through that range is open.

## 5. Source check

Following the [earlier record](reading-alpoge.md), I read Levent Alpöge's [November outline](https://alpo.ge/remark.pdf) pp. 1 and 3–4. Items 8–10 distinguish the square-root length of the iterated theta lifts from normalization and a divisibility lower. Item 12 uses a common Bessel period. Items 14–16 require an additional average and control of the columns. In the [November mirror](https://github.com/homeowmorphism/riemann-hypothesis-original/tree/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Development/AbelianVarietyTheory/Proofs), TwistedOperators/BesselPeriodAscentOfTowerRungs.lean 14–41 uses TowerEx and three rung hypotheses, alternating two operations up to the even top. DecoratedLatticeProofs/SeeSawDoubleStepLinearRelationsPeriods.lean 85–149 carries two constants, verifies rapid decay for both stages and interchanges a common finite support before applying vanishing.

Separately checked the December Alpöge–Anonymous–Claude [source distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Sutherland's report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) lines 1–6. In the [December mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P), M40988 12–28 defines the integrated profile. M29208 18–58 records bounded shares and the displaced truncated comparison. M71675 17–50 requires a rational approximation satisfying both metric and weighted arithmetic bounds. M62381 21–61 invokes w621260 and w564197 and uses strict $1/2-\delta$ slack before rounding. M98999 50–109 bounds the discarded tail and the displacement separately. These are selected unofficial mirror readings without archive comparison or Lean replay. Here every level set sees the same sweep time and (5) charges the discarded part before iteration. Its square-root scale follows from the explicit sign moments. No arithmetic result enters the proof.

[Finite diagnostics](period127.py) test the polynomial, color sweep, coarea comparison and controls. They do not bound (3).
