OpenAI gpt-6.3-astra, max (as launched), 71b7461228e3222559b949f4654560248b940f27, FINISH 2437, research text, not an audit.

## Repo search

CITED. Paths below are lane-relative unless specified. The target-specific prior file is absent. The lead's search record (Codex, gpt-6.1-sol, `library/prior/repo-search-2026-11-08.md` 13–53, 395, 476–530) covers main and PRs 10114, 10133, 10134 and 10141. It points to a one-step Wilson correlation on the soft route, separate Maxwell and clock calculations on main and a snapshot of the hard route. It predates the seed work. A local positive correlation would give no upper bound on the full excited trace. The open registry has older neutral purity and flow questions (1022–1032). I found no separate owner there for this probe.

Goal for this run (OPEN). At one fixed physical side on one construction, bound the untwisted fold or a term that actually contributes to it. Test the proposed mechanism first, keep all multiplicities and identify the first unpaid estimate. Credit for the outline and complete account at 31a47c543775 goes to Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text.

CITED, sources checked here. PR 10114 at f76f6c649c, soft-route `MASS_GAP_LOCAL_BLOCK_ASTRA.md` 1–10, 106–149, gives the contraction at small bare coupling and a rank-one *lower* bound for a plaquette. Main at 8b11ae2bb9, the finite-clock and massive-loop notes named at digest 482–483 (statement and 79–94, respectively 120–145), uses a finite Villain law and a noncompact Dirichlet law. Neither is the Wilson trace here. The October reading by the lane (`library/prior/october-readable-read-2026-12-11.md` 34–54, table (a)–(e)) points to motion of insertions and continuum spectral measures. I take no October theorem as an input. The SA index (chunks 01, 29 and obligations 24, 1498) leads to outline 588–599, 31871–31882 on polynomial decay. CA-I 2700–2713 puts a mass gap among the conclusions it does not assert.

CITED, closer hits. I will use the positive trace and per-site monotonicity of rows 2325 and 2319, the SA volume bound of row 2306, the shear relabelling of Fable in row 962 and the harmonic argument of rows 2319 and 2330/2334. `library/gap-constraints-max.md` 411–443 gives a signed trace on exchanging axes. `library/cmtem-spatial-trace.md` 56–111, 253–274, 305–310 moves to an odd nearby box and expressly leaves the aligned comparison open. `library/cmtep-check-crux-carbon.md` 118–152 leaves a low-order character with nearly constant harmonics possible. The Gaussian counterexample there has unbounded thermal trace. The twist deletion at `library/cmtev-crux-gpt-6.2-astra.md` 217–274 changes the measure. I keep every plaquette. Search terms included rational shear, residue classes of momentum, Nyquist, shifted traces, torsion and profinite. No claim of exhaustive novelty.

## Findings and reading order

**PROVED here given the cited SA inputs, pending checking.** The bounds hold on the actual Wilson boxes of one fixed SA run. I have no proof or counterexample for the seed. The following guide was added after the derivations.

* For the low neutral weight, **(16)** excludes every nonzero momentum below a positive, side-dependent box energy, on the aligned sides themselves. **(18)–(19)** charge moving states at ordinary time to neutral multiplicities. These use §§1–3 and §§6–7. The independent frequency argument in §9 gives **(22)** at every fixed finite energy ceiling, only for fixed-denominator measurements.
* For the twists, **(6)–(10)** in §§4–5 give a mixed time inequality, separation in 42 static magnetic sectors and propagation of a vanishing rank-two ratio to all 63 nonzero twists. See §10 for the cutoff alternative. No deletion or restoration is used.
* For a shorter path to a numerical criterion, read §1, the change of basis in §2, the phase harmonic in §3, **(20)–(21)** in §8, the fold in §10 and **(29)–(31)** in §11. The last criterion needs only one projected neutral sum and one twist ratio in a coordinate plane on one cube. It is equivalent **over sides** to the still open seed. Its proof does not require the diagonal transfer, the frequency argument or a continuum reconstruction.
* §12 gives the controls and the unpaid steps. Unless explicitly attributed, statements labelled PROVED are written proofs here, with no second check.

## Test to run before calculation

GUESSED mechanism. Compare the *unnormalized* trace of a translation by a fixed fraction of a spatial period across neighbouring lengths divisible by the denominator. Exchanging time and space makes the shift a fixed unitary and the varying length a transfer exponent. Control the crossed trace by a pressure estimate on a rectangle. Move to lengths with extra divisibility so that the same Fourier test sees only characters of high order. Use harmonic counting there, then return to the aligned box.

Falsifier fixed in advance, by hand. In two coordinates start with period six in space, time three and a half-period shift. Change space to eight, keeping the half-period shift. Reject the method if the crossed spatial circle or its shift changes, if the crossed transfer powers do not differ by one, or if a momentum seen by the odd projector on eight can still have order two. Also test denominator five with shift two fifths to detect use of the shift in place of its modular inverse. Reject a claim to cover *all* torsion if a nontrivial bounded-order character can evade every fixed-denominator test along a refining sequence. These tests concern the proposed proof only.

**PROVED, hand test.** The lattice generated by $(2h,0),(h,3)$ also has basis $(0,6),(h,3)$, by doubling the second generator and subtracting the first. Thus $h=3,4$ use the same six-circle, shift three and exponents three and four. Momentum three on six has order two and is odd. On eight every odd label is coprime to eight. For $(5h,0),(2h,t)$ use $(0,5t),(h,3t)$ since three times the second generator minus the first is $(h,3t)$ and the two bases have the same area. The inverse is needed. On $rL^k$, if $p\mid L$ is prime, the label $rL^k/p$ has order $p$ but is divisible eventually by every fixed divisor of the periods occurring infinitely often. Thus the last test **rejects** blanket coverage by fixed rational shifts. The other tests pass. No numerical or machine computation supplies a proof step.

## 1. A pressure normalization usable at any fixed aspect

**CITED.** I choose SA. Take any sufficiently large odd $L$ of the simultaneous choice in row 2306, then its $M,\delta$ with $8\le 2L^M$, and fix $0<g_0<\delta$. Write $a=L^{-k}$ and $\beta=\mathrm{betaAt}(L,M,k,g_0)$ on **all** auxiliary lattices, including ones with quite different periods. See `lean/gapchain/GapChain/Stage0.lean` 150–151 and `ym4d-cmteu-kernel-seed/GapChain/SeedStatement.lean` 24–37. Use the table with volume comparison and no escape, and the continuum choice of $H$ before taking the least roots. No arbitrary witnesses substituted. These are my only non-elementary SA estimates, used as inputs from the lane, without a release replay.

* `library/cmtek-checkuvanchor-astra62.md` 38–56, 63–96 (row 2306, Codex reading of the SA Lean release 3932084a9b82). On the common late tail the roots exist and are positive, the run satisfies the floor through $k$, and $1\le y\le x_k\le W'$ for the running inverse couplings. At *any* $t\le k$, for $L\mid n,n'$, $n'\ge n\ge\max(LT.n_0,n_S x_t^{1/100},1)$, the absolute log partition difference between cubes of fine sides $n'L^t,nL^t$, with the second multiplied by $(n'/n)^4$, is at most $C(1+\log x_t)(n')^4$. Here $C\ge0$, $n_S\ge1$ and the table are independent of $k,t,n,n'$. I use the two-side estimate.
* `library/cmteu-check-coarse-links.md` 30, 120, citing SA's ExpansionAlongTheFlow.lean 6–9, and row 2306 line 93. On that run $|x_{i+1}-x_i|\le 2B$ for $i<k$.

**PROVED from these inputs.** For any four integer periods $\mathbf n$ at least three, write $V=\prod n_i$ and $f(\mathbf n)=V^{-1}\log Z(\mathbf n)$. Set
$$
 p_k=\inf_{\mathbf n} f(\mathbf n),\qquad W(\mathbf n)=e^{-p_k V}Z(\mathbf n).
$$
All definitions here are at a single cutoff. The action uses one geometric Wilson face with coefficient $\beta$ and product probability Haar. Thus $-12\beta\le f\le0$. For a fixed spatial rectangle $B_*$ write $T$ for the physical transfer, $\lambda$ for its top, $b=|B_*|$ and
$$
 A=e^{-p_k b}T,\qquad \Lambda=e^{-p_k b}\lambda,\qquad
 W(B_*,u)=\operatorname{Tr} A^u .
$$

The sewing facts used below are those of rows 2325 (A) and 2334 §1 (`library/cmteo-check-sources.md` 15–23, `library/cmtep-check-crux-carbon.md` 27–57). To recall their hypotheses, the one-link kernel is a constant times $\exp(\beta\,q\cdot q')$ on unit quaternions. Its Taylor terms are positive Gram kernels with summable diagonal integrals, hence the convolution is positive trace class. Tensor over the spatial links, Haar-average over vertex gauges (a commuting projection), and sandwich by the positive spatial half-weights. Multiplying the kernels and integrating the temporal link gauges gives precisely the Wilson trace. The continuous strictly positive kernel has a simple positive top by the variational principle (replacing any sign-changing real maximizing vector by its modulus strictly improves it). Inserting a translation identifies the last slice with the translated first one. All finite translation characters and the three commuting electric flips can be resolved on each nonzero eigenspace. We count every vector, including degeneracies. The top is invariant by simplicity and positivity.

By row 2319 Lemma 1, $f$ decreases weakly in each argument, since $\log\operatorname{Tr}(T/\lambda)^u$ is nonnegative and nonincreasing. Thus the limit on growing cubes is $p_k$ and $\Lambda\ge1$ by sending $u\to\infty$ in the trace. For **each** $\rho>0$ there is $C_\rho<\infty$ such that simultaneously for all rectangles with $\min_i an_i\ge\rho$, eventually in $k$,
$$
 1\le W(\mathbf n)\le\exp(C_\rho a^4 V). \tag{1}
$$
Indeed choose a fixed integer $h\ge0$ with
$$
 d_h=L\max\{T.n_0,1,\lceil n_S(W'+2Bh)^{1/100}/L\rceil\}
 \le \rho L^h.
$$
This exists by exponential growth. At $t=k-h$ the run satisfies $x_t\le W'+2Bh$. Apply the two-side estimate from $n=d_h$ and send the admissible $n'$ to infinity **at fixed cutoff**. It gives $f((d_h L^t)^4)-p_k\le C(1+\log(W'+2Bh)) L^{-4t}$. Monotonicity proves (1) with $C_\rho=C(1+\log(W'+2Bh))L^{4h}$. No flow below the floor has been invoked.

**PROVED, two continuity bounds.** Consider fixed compact intervals of strictly positive physical periods. Constants in big O can depend on the intervals and the construction data. For $u$ and $u+d$ in the time interval, $d\ge0$,
$$
 \|A^{u+d}-A^u\|_1=O(ad). \tag{2}
$$
For eigenvalues $0\le x\le1$, $x^u(1-x^d)\le (2d/u)x^{\lfloor u/2\rfloor}$ by $1-x^d\le d(1-x)$ and a geometric sum (with $d=0$ trivial). For $x>1$ use $x^{u+d}-x^u\le d\log\Lambda\,x^{u+d}$ and $\log\Lambda\le u^{-1}\log W(B_*,u)=O(a)$. Sum using (1), including at $\lfloor u/2\rfloor$. In particular any fixed unitary insertion costs at most this much in **absolute** trace difference. No relative bound on a signed trace is required.

If spatial boxes $B_*,B_*'$ differ in one side by $d$ sites within these intervals,
$$
 |\log\Lambda(B_*')-\log\Lambda(B_*)|=O(a^2 |d|). \tag{3}
$$
In fact, as a function of that integer side $n$, $g(n)=\log\Lambda$ is convex. It is the pointwise limit as $s\to\infty$ of $s^{-1}\log W(B_*,s)$, convex by positive transfer in the $n$ direction and Schwarz. On an enlarged compact interval $0\le g\le C'a$ by (1) at $s=\lceil1/a\rceil$. Bounding the two secant slopes by extending on each side by $\lfloor c/a\rfloor$ sites within the larger interval proves (3). In particular the change of $\Lambda^{-u}$ is $O(a|d|)$ at fixed physical time. Equations (2) and (3) handle the bulk and the vacuum separately.

## 2. Moving a momentum class between boxes

**PROVED.** Let the spatial periods be $n,b,c$, let $q\mid n$ be fixed, and fix any set $S$ of residues modulo $q$. Let
$$
 H_S(n,u)=\sum_{i:\,m_i\bmod q\in S}(\lambda_i/\lambda)^u,
 \qquad \tau_1 f_i=e^{2\pi i m_i/n} f_i
$$
in the first spatial direction. This definition includes the vacuum if $0\in S$. As long as $q\mid n'$ as well, on compact physical intervals,
$$
 |H_S(n',u)-H_S(n,u)|\le C_{q}\,a|n'-n| . \tag{4}
$$
The other lengths are the same on the two sides. There is also a version restricted to **any electric sector**.

First omit electric restrictions. Fourier inversion on the cyclic group reduces this to the traces with shifts by $jn/q$. For $j/q=l/Q$ in lowest terms set $n=Qd$, and choose $h$ with $hl=1\bmod Q$. For shift zero take $Q=1,h=0$. In the plane ordered as (space, time) use row 962 Lemma SHIFT with bases
$$
 (Qd,0),(ld,u)\quad\text{and}\quad (0,Qu),(d,hu).
$$
The second pair belongs to the first lattice and has the same absolute determinant. Hence the Wilson integral is exactly the trace in the crossed direction, with spatial periods $Qu,b,c$, exponent $d$, and shift $hu$ on the first circle (choose the trace convention realizing these generators). The volume subtraction is identical. Neither this operator nor its insertion changes with $d$. Both $ad$ and $aQu$ remain in positive compact intervals **for fixed $q$**, so (2) applies. Multiply by the original $\Lambda^{-u}$, using (1), (3) and the bound by the unshifted trace. This proves (4).

Here are details for the sector assertion. One can also skip it in the gap proof below, which bounds positive subtraces by the unrestricted trace. Inserting an electric flip $v$ with a translation puts the central signs on the closing temporal plaquettes through the corresponding spatial cuts. These signs form a closed mod-two plaquette cochain. Its periods in the original basis are $v_i$ on the time-space pairs and zero on spatial pairs. Indeed a spatial cut represents the mod-two intersection number with a winding in that circle. The closing translate can change the position of the cut but not that number. The periods determine the signs up to changing signs of links. To see this, a torus with its product of four one-edge circles has six coordinate two-cells with zero cellular boundary and coboundary over $\mathbb F_2$. Subdivision does not change cohomology, and the winding parallelograms are the images of the six basis cycles under the linear isomorphism of real tori given by the period basis. Integrating a closed cochain over such cycles thus identifies its class. Exact differences are removed by Haar-preserving link flips.

In the crossed basis the integer change matrix is independent of $d$ (its two columns in the plane are $(-l,Q)$ and $((1-hl)/Q,h)$). Thus the new spatial and temporal signs are fixed. Put spatial signs on fixed spatial stacks repeated in every layer, using the same spatial half-weight in the crossed transfer. Closing by the shift can require a link sign change to match the translated stacks. Explicitly, the translated cochain on the spatial torus differs by a coboundary since translation is homotopic to identity. Use a spatial one-cochain realizing this difference for the link signs at the join. This makes the full cochain closed, by the cube equations across the join. Adjust its remaining periods by electric cuts there. These choices are independent of $d$ since an extra ordinary layer simply subdivides the interval with the spatial cochain pulled back and no temporal signs. The resulting insertion is a unitary (signed link change and translation) preserving the spatial weight. The crossed transfer with spatial signs is still positive trace class by the same sandwich. For each exponent used in (2) its **unshifted** trace is bounded by the ordinary rectangular trace. In fact all its spatial signs are on pairs involving the $Qu$ circle, since the unchanged pair $b,c$ has zero sign. Reading the unshifted rectangle with $Qu$ as time gives only an electric insertion. Hence (1) bounds the trace after bulk subtraction. The proof of (2) needs only this upper bound, with $\log\Lambda$ replaced by its positive part. This proves the translation-plus-flip comparison. Average against any electric character to finish.

**PROVED, spectral consequence.** In (4), if $a|n'-n|\to0$, take $u=mD$ at any fixed integer $m\ge1$, $aD=r$ fixed. This compares every positive integer power sum of the selected time-$D$ eigenvalues with error tending to zero. In particular one gets the same counting spectra away from zero in any common subsequential limit. Indeed order each list decreasingly, padding by zeros, and extract coordinatewise limits. The bound on $\sum v_i^{1/2}$ from (1) at $\lfloor D/2\rfloor$ gives $v_i\le C^2/i^2$ for one-based indices. Thus power sums pass to the limits. For a nonempty positive list its largest value is recovered as the limit of the $m$-th roots of the power sums, by bounding the sum by $v_1^{m-1}\sum v_i$. Its multiplicity is recovered by dividing the sums by $v_1^m$ and passing to the limit. Subtract and repeat. A zero first moment leaves no positive values. This proves the assertion even at degeneracies. At $q=1$ it compares the ordinary or electric spectra of aligned and nearby unaligned rectangles, one side at a time. It does **not** identify their exact zero-momentum subspaces.

## 3. Low levels excluded on the unmodified SA lattice

**PROVED from §1's cited inputs.** One may take $r=4d_0$ with $d_0$ as in §1 for $h=0$. In fact take **any** fixed integer $r\ge1$. Put $D=rL^k$, $B_j=(2D)^jD^{3-j}$ and
$$
 v_i=(\lambda_i/\lambda)^D,\quad E_i=-\log v_i,\qquad
 m_{i,\alpha}\in\mathbb Z/n_\alpha,\quad n_\alpha\in\{D,2D\}.
$$
Ignore zero eigenvalues (infinite energy). Use a common bound $M_*$ for the full time-$D$ traces in vacuum units when the three spatial periods are in $[D,3D]$, for example $M_*=\exp(27 C_r r^4)$ by (1). Define
$$
 J=\lceil 2M_*\rceil,\quad \epsilon=(J+1-M_*)/\sum_{h=1}^J h^2,
 \qquad \eta=-\log(1-\epsilon/2)>0 .
$$
The **entire** band $0\le E_i<\eta$ on all four boxes, all electric sectors, on one common late tail, has translation characters of order at most $J$ with **every prime factor dividing $L$**. In particular it has no nontrivial even-order character. With $L$ prime only powers of that prime and the trivial character can occur. There is no approximation to the box in this conclusion.

Here is the proof. Use the harmonic estimate of row 2319, `library/cmtem-spatial-trace.md` 97–149, and its aligned version in row 2334, `library/cmtep-check-crux-carbon.md` 128–134. On all the boxes with trace bound $M_*$, a character of order $>J$ forces $v_i\le1-\epsilon$. Indeed, conjugation by the positive vacuum gives a reversible Markov operator. The first $J$ phase harmonics of an eigenfunction, retaining the modulus, are nontrivial distinct characters. Their Dirichlet forms are at most $h^2(1-v_i)$ by the $h$-Lipschitz bound on $z\mapsto |z|\exp(ih\arg z)$ and the two-point formula for the form. Their diagonal entries together with the vacuum cost at most $M_*$. This part alone would miss a character of order two.

For a fixed $q\ge2$ dividing one period $n$ take $S$ to be the nonzero residues modulo $q$. Replace just that period by
$$
 n'=qJ!\left\lceil n/(qJ!)\right\rceil .
$$
It differs by less than $qJ!$ sites and lies in $[D,3D]$ eventually. On $n'$ every character of order $e\le J$ has first-direction label divisible by $q$, because $e\mid J!$ and $n'\mid e m$. Thus at time $m_*D$ for any fixed positive integer $m_*$, (4) gives
$$
 H_S(n,m_*D)\le (M_*-1)(1-\epsilon)^{m_*-1}+o_k(1).
$$
Choose $m_*$ once so the first term is less than $\tfrac12(1-\epsilon/2)^{m_*}$, possible by strict inequality of bases. On a further tail no slot with $v_i\ge1-\epsilon/2$ can be in $S$. This argument avoids any choice of a basis through a level crossing.

Apply this to $q=\prod_{p\nmid L}p^{\nu_p(n)}$, the part of the period coprime to $L$ (skip $q=1$). It is fixed for each shape and direction, since $n=rL^k$ or $2rL^k$. The divisibility just proved leaves only primes dividing $L$ in the order. Intersect finitely many tails. In fact the same energy exclusion holds for *each* fixed denominator on its divisible subsequence, with the same $\eta$ but a denominator-dependent starting index. This does not allow $q=L^k$.

**PROVED, collective trace bound and loss.** Let $\mathcal D_j$ consist of all slots with translation order $>J$ or with a prime divisor of the order outside $L$. For either the neutral sector, any union of electric sectors, or all sectors,
$$
 \sum_{i\in\mathcal D_j,\ {\rm selected}} v_i^m
 \ \le\ (M_*-1)e^{-(m-1)\eta}\qquad (m\ge1). \tag{5}
$$
Thus at ordinary time $D$ their **low** trace below $\eta$ is zero. At physical time $mr$ the whole indicated trace is at most any specified $\delta_1>0$ once $(m-1)\eta\ge\log(M_*/\delta_1)$. For ordinary time one may also use
$$
 \sum_{i\in\mathcal D_j,\ {\rm selected}} v_i
 \le e^{-\eta/2}\big[\exp(8 C_{r/3}r^4)-1\big]
$$
by charging the trace at $\lfloor D/2\rfloor$ and using (1). This last ceiling can be enormous. Formula (5) at long time is on the original spatial boxes. There is no enlargement of the spatial sides in (5).

The extra exclusion over harmonic counting is real at the level of its test. For instance every doubled direction carries a spatial sign character, and the pure phase harmonics of a sign-valued mode alternate with the constant. That argument alone allows its eigenvalue to approach one. Formula (4) with the full two-primary divisor of that period rules it out even when the half-period shift by itself misses it. No estimate of the thermal weight at momentum zero follows so far.

## 4. A second test, directly on twist free energies

GUESSED before the test. For a positive transfer with nonnegative kernel and a commuting flip $C$, write $X(s)=\operatorname{Tr} CT^s$, $Z(s)=\operatorname{Tr}T^s$. Test the mixed inequality $X(s)^2\le X(s+d)(Z(s-d)+X(s-d))/2$. A failure for the kernel on two equiprobable points with eigenvalues $1,y$, $0<y<1$, and the exchange flip would kill it. Test also the scalar positive trace with a negative character at its sole level, to check whether operator positivity alone could be the explanation. This is separate from (4).

**PROVED, hand test.** In the two-point chain the proposed comparison is $(1-y^s)^2\le1-y^{s+d}$, true since $0<y<1$. For the sign on a single level $X=-Z$, the proposed right side is zero. Thus operator positivity alone cannot suffice.

### A mixed time inequality

**PROVED.** Take $T$ to be any of the Wilson transfers with an arbitrary static central twist, in original units, bulk units or its own vacuum units. In a given axis split the twist into its static part (all other pairs) and a temporal star producing $C$. The latter is a measure-preserving involution on the slice commuting with $T$. Include the identity. Write $Z_+(b)=\operatorname{Tr}[(1+C)T^b/2]$. For even integers $s>d>0$,
$$
             X(s)^2 \ \le\ Z_+(s-d)\,X(s+d).                 \tag{6}
$$
In particular this bounds the twist free energy at the longer time. With $F_C=-\log(X/Z)$,
$$
 F_C(s+d)\le 2F_C(s)+\log\frac{Z_+(s-d)Z(s+d)}{Z(s)^2}.
$$
The cost here is an even trace and a time curvature, with no deleted faces.

Fix $x$ in the slice. Write $b(y)=T^{s/2}(x,y)$, $b'(y)=T^{s/2}(Cx,y)$ for rows of the integral kernel, and $w=\sqrt{bb'}$ pointwise. The kernels are real, symmetric and nonnegative. Hence
$$
 X(s+d)=\int dx\,\langle b,T^d b'\rangle
        \ge\int dx\,\langle w,T^d w\rangle .
$$
Pair the integrand at $y,z$ with that at $z,y$ and use arithmetic-geometric mean. Write $b=T^{d/2}a_x$, $b'=T^{d/2}a_{Cx}$ with $a_x=T^{(s-d)/2}(x,\cdot)$. Then
$$
 X(s)=\int dx\,\|w\|^2
 \le\int dx\,\langle (a_x+a_{Cx})/2,T^{d/2}w\rangle .
$$
This uses $(b+b')/2\ge w$. Schwarz in the two variables proves (6) because the squared norm of the averaged rows integrates to $Z_+(s-d)$. All powers in the kernel steps are at positive integer times. This argument uses both kinds of positivity. The spatial half-weights in §1 give symmetry while preserving the nonnegative rows required in the argument. For the underlying transfer trace see also SA outline GL8, 2313–2336 (chunk 02, 98–103).

### Propagation of zeros at fixed physical lengths

**PROVED.** Write $W_B$ for the partition function with a fixed alternating four by four twist matrix $B$ over $\mathbb F_2$, multiplied by $e^{-p_k V}$. Then $0<W_B\le W$. Indeed the magnetic spatial weights are still positive, the temporal flips commute with the magnetic transfer, and dropping all the flips in one frame bounds the signed trace by the trace without them. Repeat until all bits are gone (row 2281, `library/cmtej-neutralprop.md` 149–159). In particular the argument of (2) gives $O(a|d|)$ for changing *any* length by $d$ sites in a compact physical interval, for all 64 functions $W_B$. The sign representatives in that transfer frame are the usual fixed stacks.

On any cutoff subsequence, if $W_B\to0$ along one sequence of rectangles with physical lengths in a compact subset of $(0,\infty)^4$, then
$$
 \sup_{\min_\mu an_\mu\ge\rho,\ \max_\mu an_\mu\le R} W_B(\mathbf n)
      \longrightarrow 0\qquad(0<\rho<R<\infty).                 \tag{7}
$$
There is no change of subsequence in (7). The same is true of the ratios $W_B/W$, by (1).

To prove it, extract a further subsequence on which the starting lengths converge to strictly positive lengths. For a chosen axis let its starting limit be $t_0$. Keep the other three periods as given. In that frame, in bulk units, set $f_k(z)=\sum_j c_{jk}\alpha_{jk}^{z/a}$ with $\alpha_{jk}>0$ the nonzero magnetic transfer eigenvalues and $c_{jk}=\pm1$ the signs of the temporal insertion. This interpolates $W_B$ at $z=au$ and is holomorphic on $\Re z>0$. Absolute sums on any compact set are uniformly bounded by adding the two **static** traces at integers bracketing its extreme real parts divided by $a$ (use (1)). By local uniform compactness of bounded holomorphic families every subsequence has a locally uniformly convergent further subsequence. Explicitly Cauchy's estimate on disks gives equicontinuity on each compact subrectangle, then use a diagonal subsequence on an exhaustion. The limit is holomorphic by the Cauchy integral formula.

The limiting function vanishes at $t_0$. For $t_0/2<t<t_0$ choose even lattice lengths tending in physical units to $t_0,t$ and set them equal to $s+d,s$. Then $a(s-d)\to2t-t_0>0$. The static trace bounds $Z_+(s-d)$ uniformly. Equation (6) forces the limit to vanish at $t$. The identity theorem makes it zero throughout the half-plane. This argument applies on every extracted subsequence. Thus the value still tends to zero if we replace that length by any other sequence in a positive compact interval. Replace the four lengths one at a time. A subsequence staying away from zero in the claimed supremum would give four such replacements leading to a contradiction. This proves (7) with no assumption about a continuum partition function.

**PROVED, opposite endpoint for a single star in its own time axis.** $W-W_B$ for a purely temporal twist is twice a positive odd-sector trace. If it tends to zero at one positive time it does so at every fixed positive time for the same sequence of spatial boxes. Use the same compactness and the log convexity of a positive sum of powers between a smaller fixed time and the given time, then the identity theorem. This statement alone does not change the transverse periods.

## 5. Which twists can disappear

**CITED.** This step uses the compensated translations of ’t Hooft, in the form `library/gap-channel-astra.md` 166–248, (6a), and the magnetic harmonic method of `library/gap-solve9-astra62.md` 44–63, 202–211, (16), checked by Opus in `library/gap-solve9-check-opus.md` 415–430. That result uses high divisibility for many harmonics. I transfer the resulting estimates off the highly divisible boxes. No short neutral bound below two, diverging neutral box gap, or thin-time bound on the number of states is assumed here.

In a chosen time frame write $B=(M,e)$ for the spatial three by three alternating matrix and the temporal star. Use $q$ now for an electric character in $\mathbb F_2^3$. Let $T_M$ have top $\lambda_M$, and set
$$
 Y_{M,q}(u)=\operatorname{Tr}_q (T_M/\lambda_0)^u,\qquad
 Y_M=\sum_qY_{M,q}, \qquad b_M=(\lambda_M/\lambda_0)^u,
$$
where $\lambda_0$ is the periodic top. The static trace comparison at arbitrarily large integer times gives $\lambda_M\le\lambda_0$. For $a u$ and the three physical periods in any fixed $[\rho,R]\subset(0,\infty)$, let $A_*\ge 2$ bound all periodic traces in vacuum units, including half times and spatial perturbations staying in $[\rho/3,3R]$, for instance $2+\exp(C_{\rho/3}(3R)^4)$. We have
$$
 b_M\le 1,\qquad Y_M(u)\le A_*,\qquad
 b_M\ge [Y_M(u)/A_*]^2 .                                    \tag{8}
$$
The last inequality uses $Y_M(\lfloor u/2\rfloor)$ and the largest remaining power.

**PROVED, 42 sectors without a divisibility hypothesis.** For any fixed $0<c\le1$ put
$$
 H=\lceil 2 A_*/c\rceil,\qquad \gamma_c=(H+1-A_*/c)/\sum_{h=1}^H h^2.
$$
At all sufficiently late cutoffs uniformly on the above intervals, if $b_M\ge 2c$ then every slot of $T_M$ in $Mq\ne0$ satisfies
$$
        (\lambda_i/\lambda_M)^u\le 1-\gamma_c/2 .                \tag{9}
$$
Unconditionally each such slot satisfies $(\lambda_i/\lambda_0)^u\le 1-\gamma_1/2$ (using $H$ for $c=1$). Thus for all integers $m\ge1$,
$$
 \sum_{q:Mq\ne0}Y_{M,q}(mu)\le A_*(1-\gamma_1/2)^{m-1}.        \tag{10}
$$
There are six such characters at each of seven nonzero $M$. These are statements on physical Wilson integrals with static twists.

**Proof.** Round the three spatial lengths up to multiples of a fixed power of two larger than $H$. If $(Mq)_i=1$, the lifted unit shift $S_i$ has $S_i^{n_i}=-1$ on that character. In the stack convention, accompany the $i$-translation by flipping $j$-links at $x_i=0,x_j=n_j-1$ for $M_{ij}=1$. This restores the displaced spatial signs. The product after a full period gives the flip planes of row $i$ of $M$. The shift preserves the magnetic vacuum by positivity. Thus on a joint eigenvector of the shift and the transfer the shift phase has order $>H$. Apply §3's first $H$ harmonics on the magnetic vacuum Markov space. They need only be orthogonal for this one shift. If $b_M\ge c$ on the rounded box its time-$u$ magnetic trace in its own units is at most $A_*/c$, giving the bound $1-\gamma_c$ there. For the unconditional statement work in periodic units. The $H$ harmonic Rayleigh lower bounds together with the vacuum now give, writing $v=(\lambda_i/\lambda_0)^u$,
$$
 A_* \ge (H+1)b_M-\sum_{h=1}^H h^2(b_M-v)
       \ge H+1-\sum_{h=1}^H h^2(1-v)
$$
when $\sum h^2\ge H+1$, true for $H\ge2$. This gives $v\le1-\gamma_1$ on the rounded box.

To return, all $Y_{M,q}(mu)$ for fixed $m$ change by $o(1)$ uniformly under the rounding, by Fourier inversion of the 64 bulk-subtracted traces in §4 and (3) for the periodic vacuum. The largest $u$-weight $b_M$ also changes by $o(1)$. Indeed $b_M^m\le Y_M(mu)\le A_* b_M^{m-1}$ for each $m$. Along any pair of convergent subsequences of the two tops this forces equality by taking $m$-th roots and then $m\to\infty$. Thus $b_M\ge2c$ implies $b_M'\ge c$ on the rounded box eventually. At times $mu$ the sector sums divided by $b_M^m$ and $(b_M')^m$ respectively differ by $o(1)$ for fixed $m$. As in §3 choose $m$ with $(A_*/c)(1-\gamma_c)^{m-1}<\tfrac12(1-\gamma_c/2)^m$. This transfers (9). The unconditional transfer is identical with no magnetic division and the bound $A_*$ at time $u$. Summation gives (10).

**PROVED, dichotomy on the actual electric twists.** Suppose along any infinite subsequence one rank-two ratio tends to zero on any sequence of rectangles in a positive compact range of physical lengths. Then along that very subsequence **all 63 nonidentity twists** tend to zero uniformly on every such compact range. In particular, either this occurs on a further subsequence, or **all rank-two ratios are bounded below by a positive constant** on each such range eventually. There is no uniformity asserted as $\rho\downarrow0$ or $R\uparrow\infty$.

To see this, take any frame with $M\ne0$. For rank two, $e$ belongs to the row space of $M$. Indeed otherwise the radical of the spatial form contains a vector coupling to time, making the rank four (equivalently, in a spatial basis with a single $12$ bit, the $03$ bit must vanish). Every sector odd under $e$ then has $Mq\ne0$. I claim the static ratio for $M$ tends to zero too. If it stays above some $c_0>0$ on a further subsequence, (8) gives $b_M\ge(c_0/A_*)^2$ since the periodic vacuum-normalized trace is at least one. Use (9) with $2c=(c_0/A_*)^2$. At time $mu$ the twisted trace in magnetic vacuum units is at least
$$
           1-2(A_*/(2c))(1-\gamma_c/2)^{m-1}.
$$
Keep the vacuum and subtract twice the entire odd trace. Fix $m$ making this at least $1/2$. The original ratio at this elongated time is at least $(2c)^m/(2 A_*)$ by (8) and periodic trace monotonicity. This contradicts (7). The claim follows.

Starting with a nonzero edge, erase the stars of the other two vertices in turn. Each retained matrix is nonzero and of rank two, so the claim applies twice. Thus the single-edge ratio tends to zero. Apply (7) and axis permutations to obtain the same statement for every edge. Every nonzero twist is bounded above by any one of its edges by dropping the other two stars. This proves the assertion, also for rank four in the conclusion. It gives no corresponding implication starting only from a rank-four zero.

## 6. Removing the remaining torsion by a diagonal transfer

**GUESSED test, before the calculation.** A mode of order $p\mid L$ that is invisible in §3 at $N=dL^k$ is detectable at every $N+i$ for fixed nonzero integer $i$. Try to move the *unit-shift deficit* from $N$ to such lengths. Fix a long time $s=mN+1$ and realize the trace with exactly the shift $s\bmod N$ by a diagonal slice. Its change as $N$ changes can have phases. The test is whether at bounded changes of $N$ those phases can be made to recur. Reject if the diagonal two-height product with its adjoint produces a longitudinal glide instead of a pure normal translation, or if the diagonal square is not bounded above by an ordinary trace at comparable lengths. As a geometry test use a circle of length five in the $(1,1)$ direction and check the displacement after ten heights. Also reject any recurrence argument requiring the original nearby volumes to have a common eigenbasis.

**PROVED, geometry test by hand.** Write $h=x-t$ and $j=t$. Raising $h$ by two and decreasing $j$ by one translates $(x,t)$ by $(1,-1)$. Five such steps give $(5,-5)$, and the tangential period is $(5,5)$. These generate $(10,0),(5,5)$, an ordinary length-ten spatial circle, time five with shift five. Its trace is bounded by the unshifted one. The next calculation checks the sign in the operator product. Only the diagonal operator, at a fixed tangential length, will have its eigenvalues used at different powers.

**CITED.** I use the crossing Gram construction of Sussman and Alpoge with Claude and Codex, outline 2773–2810, 2820–2833 (AM2, AM3, chunk 03), ported in `library/am1-port.md` 42–65. The diagonal geometry, including the square identity, is row 963, `library/gap-rotgeom-opus.md` 271–284, 313–345. `library/gap-rotgeom-check-astra.md` 103–114, 343–347 leaves its finite-torus trace construction conditional. I give that construction here. No diagonal positivity on a straight periodic box is assumed.

### Finite diagonal operator

**PROVED.** Keep two spectator periods $b,c$ and the period $(s,s)$ in the $(x,t)$ plane. All periods used in this argument tend to infinity. First work on the infinite cylinder in height $h=x-t$. Label the vertices in height $h$ by $(j,z)$, where $j=t\bmod s$, $z$ is a vertex in the spectator two-torus. The links from height $h$ to $h+1$ run from $j$ to $j$ by $+x$ and from $j$ to $j-1$ by $-t$. We can orient links upward by Haar inversion.

At each height take a state $y$ consisting of all spectator links in it and one auxiliary index for each $(j,z)$. The latter labels a Gram feature in
$$
 w(PQ^{-1})=\sum_\ell F_\ell(P) F_\ell(Q)
$$
of AM2, using the square root of the coefficient on each side. Here $P,Q$ are the two paths from $(j,z)$ to $(j+1,z)$ in that height, one through the next layer and one through the preceding layer. Each such diamond is a single $xt$ plaquette. The state measure is spectator product Haar times counting on the indices. Define the real kernel $K(y,y')$ by integrating all the upward links of one slab with Haar, with these factors:

* square roots of the all-spectator face weights in its two boundary layers,
* full weights of the plaquettes using one spectator direction and one of $x,t$ joining the layers,
* one feature at each lower index on its path through the upper layer, and one at each upper index on its path through the lower layer.

This assigns each integrand factor once after gluing. The kernel is Hilbert-Schmidt. For each layer the product of the feature suprema is bounded by a function of its indices with summable square, since the sum of coefficients per diamond is $e^{3\beta}$ and the layer is finite. The remaining factors are bounded by one. The same domination gives absolute integration for cyclic products with any tangential permutation of the indices. In particular for every $n\ge3$ the trace of $K^n$ is the actual partition on
$$
              (n,0),\ (s,s),\ b e_2,\ c e_3,                         \tag{11}
$$
without any projection factor. Indeed the kernel trace follows by splitting into two Hilbert-Schmidt factors, and summing each paired feature restores the face. Gluing with a displacement just relabels the last state. We identify both spectator axes here independently of the names $x,t$.

Let $R$ shift the state entries forward by one in $j$, so $(Ry)_{j+1}=y_j$, and let $U f(y)=f(Ry)$. We have $K(Ry,Ry')=K(y,y')$. Reflection exchanging $x,t$ takes $(h,j)$ to $(-h,j+h)$. It fixes height zero and sends the state $y'$ at height one to $Ry'$ at height minus one. Both diamond endpoints still occur in increasing $j$ order, so there is **no** inversion of the feature path. The mixed plaquette weights are reflection invariant and relabelling the slab links preserves Haar. Translating back in $x$ gives
$$
 K(y,y')=K(Ry',y),\qquad K^*=UK=KU .
$$
In particular $K$ is normal. Closing $K^n U^l$ evaluates the kernel of $K^n$ at $(y,R^{-l}y)$, hence identifies $j$ below with $j-l$ above. Its closing vector is $(n-l,-l)$. Thus
$$
 Z_{\rm diag}(l,s)=\operatorname{Tr}(K^*K)^l
       =\sum_i |\kappa_i|^{2l},\qquad (l,-l),(s,s)                     \tag{12}
$$
are the partition and plane periods, with $\kappa_i$ the eigenvalues of $K$. This proves the product sign used in the test. Compact normal spectral decomposition suffices. Individual $\kappa_i$ need not be real, and no simplicity of a diagonal top is required.

### A recurrence for one-step shears

**PROVED.** In (12) the volume is $2lsbc$. For fixed $l,b,c$, $V^{-1}\log Z_{\rm diag}(l,s)$ is nonincreasing in $s$ among the large periods under consideration. Reflect $t\mapsto-t$ to exchange $l,s$, then use that $\ell^s$ norms of a fixed nonnegative list are nonincreasing in the exponent. Take $l\le s$. At $s=l$ the plane periods are equivalently $(2l,0),(l,l)$, so the partition is at most $Z(2l,l,b,c)$ by the ordinary transfer in time $t$ and a half-shift. Consequently for $\xi_i=e^{-p_k sbc}\kappa_i$ we have
$$
 \sum_i|\xi_i|^{2l}
     \le W(2l,l,b,c)^{s/l}.                                      \tag{13}
$$
In particular this sum stays bounded on compact physical ranges for $l,s,b,c$ with $l\le s$. For $s<l$ use the same argument with the periods exchanged and the square at $s$. This estimate only prices magnitudes. The phases are essential below.

For any sequence of integers $N,s,b,c$ with physical lengths in positive compact intervals, let $F(n,s)$ denote the bulk-subtracted partition on (11). In the original axes it is the time-$s$ trace on spatial side $n$ with translation by $s$ along that side, in either sign convention by reflection. In the diagonal frame,
$$
                          F(n,s)=\sum_i \xi_i^n .                    \tag{14}
$$
Given any $\varepsilon_0>0$, there is a **fixed** integer $P<\infty$ such that for each sufficiently late cutoff some $1\le d\le P$ satisfies
$$
                      |F(N+d,s)-F(N,s)|<\varepsilon_0.             \tag{15}
$$
Here $P$ may depend terribly on the compact intervals and the accuracy. It is independent of the cutoff. To prove this, let $B_*\ge2$ now denote a common bound for $\sum |\xi_i|^{2\lfloor N/4\rfloor}$ from (13), and set $w_i=|\xi_i|^N$. Then $\sum\sqrt{w_i}\le 2 B_*^2$ for large $N$ (separate $|\xi_i|\le1$ and use the power-sum inequality on the rest). Also $\sum w_i\le 4B_*^4$. Choose $0<\sigma<1$ so $4B_*^2\sqrt\sigma<\varepsilon_0/3$. The slots $w_i<\sigma$ contribute less than $\varepsilon_0/3$ to the difference for **every** positive $d$. At most $J_0=\lceil 2 B_*^2/\sqrt{\sigma}\rceil$ remain. Choose integer $Q$ with $4B_*^4(2\pi/Q)<\varepsilon_0/3$. For their phases $\theta_i=\arg\xi_i$, place the $Q^{J_0}+1$ vectors $(h\theta_i\bmod 2\pi)_i$, $0\le h\le Q^{J_0}$, in the equal $Q$-part grid in each coordinate. Two lie in one cell, giving $1\le d\le P=Q^{J_0}$ with $|\exp(id\theta_i)-1|\le 2\pi/Q$. On the retained list $\sigma\le w_i\le4B_*^4$, so $|w_i^{d/N}-1|\to0$ uniformly for $d\le P$. Expanding $\xi_i^d-1$ into phase and magnitude changes proves (15). This is an existence argument on integer phases, with no numerical search.

### Every nonzero spatial momentum is separated, including the hidden prime powers

**PROVED from the cited SA inputs.** Use the same $r,D$ as in §3. In this paragraph increase the common bound if necessary. Put
$$
 A_0=2+\exp(27 C_r r^4),\quad J=\lceil 2A_0\rceil,\quad
 \epsilon=(J+1-A_0)/\sum_{h=1}^J h^2,\quad \eta=-\log(1-\epsilon/2).
$$
**On all four aligned shapes, eventually in $k$,**
$$
   \mathbf m_i\ne0\quad\Longrightarrow\quad E_i\ge\eta/2 .             \tag{16}
$$
Thus in (5) one may use **all nonzero momenta**, with $M_*$ replaced by $A_0$ and $\eta$ by $\eta/2$. This includes the electrically neutral sector. The lower bound is $\eta/(2r)$ in physical energy units on these boxes. No change of time is needed for (16).

Fix a direction with side $N\in\{D,2D\}$. We first seek increments $d>0$ such that on $N+d$ every character nontrivial in that direction has $v_i\le e^{-\eta}$ eventually. The harmonic estimate excludes orders greater than $J$ from the band. For each prime $p\le J$ dividing $L$, the valuation $\nu_p(N+d)$ eventually equals $\nu_p(d)$ at each fixed $d$. For $p\nmid L$ that reasoning fails. We therefore restrict the recurrence increments as follows.

In (15) one can require that $d$ be a multiple of any fixed integer $K$ by using the phases $K\theta_i$ in the pigeonhole argument and enlarging the bound on $d$ by the fixed factor $K$. Write $N=c_* L^k$ with $c_*=r$ or $2r$. Choose
$$
             K=\prod_{p\le J,\ p\nmid L}p^{1+\nu_p(c_*)}.
$$
For any fixed such multiple $d>0$ we have $\nu_p(N+d)=\nu_p(c_*)$ at every prime in this product. Together with the primes dividing $L$, these give a fixed divisor $q=\prod_{p\le J}p^{\nu_p(N+d)}$ eventually (use the eventual exponents). Every nonzero label of order $\le J$ is nonzero modulo $q$ because if $q$ divides the label then its order divides $(N+d)/q$, which has no prime factor $\le J$. The proof of (4)–(5) for this fixed $q$ at $N+d$, perturbing upward within $[D,3D]$, excludes all such labels below $\eta$. When $q=1$ none needs exclusion. For any finite list of allowed increments this works simultaneously.

Choose now $s=mN+1$ for a large **fixed** positive integer $m$. Use the original axis vacuum normalization to form
$$
 \mathcal L(n,s)=\frac{W(n,b,c,s)-F(n,s)}{\Lambda(n,b,c)^s}
 =\sum_i \big[1-\cos(2\pi m_{i,1}s/n)\big](\lambda_i/\lambda)^s.
$$
Every term is nonnegative. For every bounded list of fixed allowed increments, eventually
$$
               \mathcal L(N+d,s)\le2(A_0-1)e^{-(mN/D-1)\eta} .
$$
Indeed $s\ge mD$, and each slot with nonzero first label has the bound at time $D$ just proved. The trace comparison (2) on unshifted boxes, (3) and (15) now give
$$
      \limsup_k\mathcal L(N,s)\le 2(A_0-1)e^{-(mN/D-1)\eta}.          \tag{17}
$$
In detail, take any accuracy, then a finite recurrence list of multiples of $K$, then a tail on which all comparisons hold. Use $\Lambda^{-s}\le1$ and $|F|\le W=O_m(1)$ when taking the difference. Let the accuracy go to zero after the limsup. The ratio $N/D$ is constant here.

On $N$ the shift is **one**. If (16) fails infinitely often in this direction, the character has order $\le J$ by §3, so the cosine deficit is at least $1-\cos(2\pi/J)>0$. Its contribution to the limsup is at least
$$
 (1-\cos(2\pi/J))\,e^{-(mN/D)\eta/2}.
$$
This contradicts (17) for a sufficiently large fixed $m$. Take the finite intersection over directions and shapes. The same reasoning in fact gives any fixed lower threshold strictly below $\eta$. The recurrence constant was never required to be uniform in $m$.

## 7. The cost at time D of a moving state

**GUESSED, falsifier.** I want to charge a moving state to a whole sequence of neutral levels, with a factor of six on the cube. Two dangers are cancellation in a diagonal trace projected onto electric characters, and overcounting when different integer harmonics have the same orbit. Test a sign stack involving a spectator under the reflection exchanging $x,t$. It must be restorable without changing the lower boundary and with precisely the compensated unit shift upstairs. Test also the frequency $(1,0,0)$ on a cube of side three. If the first two harmonics give disjoint signed permutation orbits there, the danger would be spurious. Otherwise a large-order hypothesis must be manufactured **before** counting.

**PROVED, hand test.** On a cut in $j=t$ between $j_*-1,j_*$, the reflected stack tests crossing by $x$. On a slab from $h=0$ to $h=1$ an upward $x$-step from $j$ crosses the reflected cut exactly when $j=j_*-1$, and an upward $-t$-step from $j$ crosses the original one exactly when $j=j_*$. Both arrive at upper label $j_*-1$. Changing the affected spectator link there at its spectator cut restores both factors and leaves the lower boundary alone. On the three-cube $2=-1$ modulo three, so the two orbits coincide. I use large orders below.

### Sector recurrence

**PROVED.** The recurrence (15) holds for the electric-character projection of $F$, with the same freedom to require a fixed multiple for $d$. Here are the details to cover the possible lack of positivity of a projected diagonal representation.

Use on (11) the temporal stars in the original frame. For a twisted pair of original time $t$ with a spectator $z_\alpha$, use the stack where $t$ and $z_\alpha$ both wrap. Thus all layers in the diagonal cylinder carry the same modified slab kernel $K_M$ (before bulk scaling), where $M$ denotes this subset of spectators. The signs are only on mixed $t,z_\alpha$ faces. For the $t,x$ pair put a minus sign on the $xt$ diamonds at height zero from $j=s-1$ to $0$, for each spectator position. This represents the one bit, since the signs are independent of the spectators and there is one affected diamond on the plane torus. Equivalently the plane basis $(n,0),(s,s)$ has one intersection. It replaces the Gram feature pairing there by the same pairing times $(-1)^{\deg F_\ell}$ for each affected index. The resulting closing insertion $G$ is unitary and independent of $n$. All these representatives have the specified periods relative to $(n,0),(s,s)$ and the spectator generators. In particular the pullback of the $t,z_\alpha$ signs has zero period on $(n,0),e_\alpha b_\alpha$.

For clarity about the reflected sign, after reflection of the $0,1$ slab the upper label $s-1$ goes to lower label zero in the reflected slab. The test just performed shows
$$
 K_M(y,y')=K_M(\widetilde R y',y),\qquad
 \widetilde R y'=R y'\ \text{with spectator links flipped at } j=0,\ z_\alpha=b_\alpha-1
 \text{ for }\alpha\in M .
$$
Indeed only the mixed faces through such a spectator cut distinguish an $x$ wrap from a $t$ wrap. In a spectator plaquette a given changed cut occurs zero or twice. The diameters of the diamonds and their path factors are unchanged. Applying this identity twice gives simultaneous invariance under $\widetilde R$ and hence normality exactly as before. In the test with general $j_*$ this description uses the lower layer of the reflected slab before translation back in $x$.

The trace of $(K_M^* K_M)^l$ is bounded by the untwisted diagonal partition (12). In the cyclic integral with closing displacement $-l$, the extra spectator flips identify the upper signed links with the shifted lower ones. One can place each extra link sign on the last slab's occurrence of that link. It affects only mixed faces through the corresponding spectator cut, since the spectator face pairs cancel. All signs, original and added, thus involve a spectator direction, and in each such direction are on its wrapping layer, independent of that spectator coordinate apart from the wrap. In the transfer in this spectator direction they give a cut sign change of spatial links at closure. More explicitly the sign pattern on its wrapping faces is a closed spatial link cochain. Away from the last slab it is the pullback of the $t$ cut, and at closure its change by translation is compensated by the coboundary of the accumulated spectator signs in $\widetilde R^l$. For one shift the translated cut changes by the coboundary of the indicator of $j=0$, and iteration telescopes. The sign change therefore preserves spatial plaquettes and the other spectator's static signs. Dropping each of these unitary insertions in turn gives the bound. The usual positive transfer in a spectator direction applies also here because the plane torus is just a fixed spatial lattice in that direction.

Consequently the absolute moment bound (13) holds for the eigenvalues of every bulk-scaled $K_M$. The trace $\operatorname{Tr} G K_M^n$ is a sum of the $n$-th powers with coefficients of modulus at most one, the diagonal entries of $G$ in that fixed normal eigenbasis. No commutation with $G$ is needed. Apply the same pigeonhole argument simultaneously on the finitely many retained lists and take the character average. This proves the assertion. Unshifted projected traces needed for the deficit are continuous by §4.

**PROVED, other side changes.** Any of the traces in (4) can also be compared while changing either spectator length by $O(1)$ sites. For each specified shift fraction and each flip, cut in the spectator direction. The spatial lattice includes the original shear and the static signs. Fixing these, the transfer and any remaining temporal cut are independent of the spectator length. Its static trace is bounded by the unshifted untwisted rectangular partition at each length. In fact the remaining spatial signs come from original time stars, so read it in the original time with its translation and those flips and bound the unitary insertion by the ordinary trace. One may use the pullback of the time cut for a time-spectator sign, which is closed on the sheared lattice. Apply (2) as in §2 and (3) for the periodic top. In particular (4) can move a residue test between nearby *cubes*, changing one side and then the spectators.

### A tower in the counting spectrum

**PROVED.** Fix a shape $j$ and an electric character $\chi$. Let $v_k$ be the largest time-$D$ weight of a state in $\chi$ with **nonzero** spatial momentum (zero for an empty set). Pass to any subsequence with $v_k\to v>0$. For any fixed $t>0$, let $S_0(t)$ here denote the liminf on this subsequence of the neutral **excited** trace at time $\lceil tD\rceil$ on this same shape. Write $g_j=6$ for $j=0,3$ and $g_j=2$ otherwise. Then
$$
 \begin{aligned}
 S_0(t)&\ge g_j\sum_{h\ge1}v^{h^2 t} &&(\chi=0),\\
 S_0(t)&\ge g_j\sum_{h\ge1}v^{4h^2 t} &&(\chi\ne0).
 \end{aligned} \tag{18}
$$
In the latter case the charged trace summed over the orbit of $\chi$ has liminf at least $g_j\sum_{h\ge1}v^{(2h-1)^2t}$. More precisely, for each finite truncation one can require that many slots simultaneously above the corresponding thresholds minus any fixed positive tolerance, eventually. The harmonic method is that of rows 1157, 1161 and `library/gap-solve10-astra62.md` 158–203. The issue here is to force unbounded order even for an initial mode of **bounded** order and to count on the aligned shape at ordinary time.

**Step 1, escape from bounded orders.** For every fixed integer $H\ge2$ and $0<w<v$ we can find a state in $\chi$ of weight at least $w$ and order $>H$ on the same shape with base period changed from $D$ by a bounded number of sites. The bound can depend on $H,w,r$. Work along the subsequence in the claim. If the maximizing state has order $>H$, there is nothing to change. Otherwise take a nonzero direction of its character, of side $N$, and constants $w<w_1<w_2<v$. Use $s=mN+1$ again and use the sector recurrence. The projected deficit at $N$ is at least
$$
        [1-\cos(2\pi/H)]\, w_2^{mN/D+1/D}
$$
eventually. Were all states in this character with nonzero first label on a nearby period $N+d$ of weight $\le w_1$, the projected deficit there would be at most $2A_0 w_1^{mN/D-1}$. Choose $m$ so this latter bound is strictly smaller with fixed slack, then choose the recurrence accuracy inside that slack. The vacuum factors and ordinary projected traces still obey (2)–(3) and §4. Thus some $N+d$ in a finite allowed list carries a nonzero first label of weight $>w_1$. Here take the multiple $K$ of §6 with $H$ in place of $J$, multiplied further by $2$. We can restore the shape by changing the two spectator periods so its base is $D'=D+d/(N/D)$. The projected shifted and ordinary traces differ by $o(1)$ in this operation because the spectator argument above also applies to the shift $s\bmod(N+d)$, since the static bound is independent of the shift (the shear is fixed during each spectator comparison). Use the original time $D$ to measure weights throughout. The same strict slack therefore gives the conclusion on the restored shape.

For a bounded order there, take the fixed divisor $q$ comprising all prime factors $\le H$ of $N+d$, with multiplicity, as in §6. A nonzero first label of order $\le H$ is nonzero modulo $q$. Round the base $D'$ upward to a multiple of $qH!$. All characters seen by that residue projector now have order $>H$. Compare its power sums in $\chi$ by (4) including the spectator changes. If the largest selected weight on the new box were $<w$, its $l$-th sum would be at most $A_0 w^{l-1}$, whereas the old sum is at least $w_1^l$. Take $l$ fixed sufficiently large and then the cutoff late. The same proof works for the finitely many possible $d$ and directions. This proves Step 1.

**Step 2, count the harmonics.** Fix a maximum harmonic index $H_1$. On the nearby box in Step 1 take $H$ larger than $2H_1$ and $(2H_1)^{48}$. Let $\omega$ be its spatial translation character and $f$ a unit joint eigenfunction after vacuum conjugation. The phase harmonic of degree $h$, $1\le h\le H_1$, has characters $h\omega,h\chi$ in additive notation. Its **one-step** Rayleigh quotient is at least $1-h^2(1-w^{1/D})$, by the Lipschitz argument. Testing the top of this block gives a time-$D$ weight at least
$$
                [1-h^2(1-w^{1/D})]^D\longrightarrow w^{h^2}.
$$
The bracket is positive eventually. Apply every signed permutation preserving the shape. Each orbit of $h\omega$ has at least two members by the order choice. On a cube there is a coordinate not fixed by sign change. If there are $d_*$ such coordinates, their locations and independent signs give at least $\binom3{d_*}2^{d_*}\ge6$ distinct labels. The orbits for distinct positive $h,h'$ are disjoint since $h\omega=P h'\omega$ with $P$ of order $l\le48$ implies $(h^l-h'^l)\omega=0$, contradicting the order choice. Rotations can change $\chi$ but preserve its orbit and preserve the neutral character. The slots counted by these orbits are orthogonal. No overlap with the vacuum occurs for a neutral harmonic.

**Step 3, return.** For fixed choices we used only bounded changes of periods. The $q=1$ spectral comparison of §2, with the desired electric projections, takes the sorted positive weights back to the original box, removing exactly one vacuum in the neutral count. Indeed failure with a fixed tolerance gives a subsequence with convergent sorted lists contradicting equality of the limits. With fixed $t>0$ raise the weights to $\lceil tD\rceil/D$, then let $w\uparrow v$ and the truncation increase. This proves (18). It does not label the momenta of the returned slots. They need not be the literal multiples of the original label.

**PROVED, consequences at the requested time.** Write $I_g(x)=g\sum_{h\ge1}x^{h^2}$, continuous strictly increasing from $[0,1)$ onto $[0,\infty)$, and $s_k(t)=\theta^{\rm neu}_j(\lceil tD\rceil)$. For $0<t<1$ fixed, $z_k=I_{g_j}^{-1}(s_k(t))$, let $R_\chi$ be the time-$D$ trace restricted to **all** moving states in character $\chi$. Then
$$
 \begin{aligned}
 R_0&\le s_k(t)\, z_k^{(1-t)/t}+o(1),\\
 R_\chi&\le (1+s_k(t))\, z_k^{(1-t)/(4t)}+o(1)
                  &&(\chi\ne0).
 \end{aligned} \tag{19}
$$
Indeed $s_k(t)$ is bounded by (1), and every charged trace at this earlier time is at most $1+s_k(t)$ by Fourier inversion of positive twisted integrals. Along any subsequence with limits for $s_k(t)$ and the maximum moving weight, (18) bounds that maximum by the limit of $z_k^{1/t}$ or $z_k^{1/(4t)}$ respectively. Retain the earlier power in the trace and bound the remaining power by the maximum. Subsequence compactness proves (19), also at limit zero. One may substitute for $s_k(t)$ the unconditional ceiling $\exp(8 C_{tr/2}r^4)-1$ in both places. This is a genuine suppression relative to the corresponding earlier trace, with no assurance that the result is small. For example at half time the factor for the neutral trace is $z_k$.

If a moving time-$D$ weight stays above a fixed positive number, the neutral excited trace at **every** positive integer time $u_k=o(D)$ diverges on that subsequence. Indeed take any finite number of the forced neutral slots in (18) at $t=1$, each bounded away from zero, and raise to the power $u_k/D$. Conversely if those short traces stay bounded, *all* moving weight at time $D$ goes to zero by (1) at half time. A single energy bounded in box units is compatible with an arbitrarily large number of thermally visible states as the time fraction goes to zero.

## 8. Charging all but the first slot in a sector to the neutral trace

**CITED.** The single-second-level comparison and phase-harmonic approach occur in `library/gap-solve8-astra62.md` 21–79 and row 1161. See also the short-time test in `library/gap-neutral-pair-check-astra.md` 139. I want a bound on the sum with multiplicity, without a separate count for each energy window. My search for a comparison by a projective map or Ky Fan sums in this setting found the earlier second-level method. I make no priority claim.

**GUESSED test before calculating.** Put a whole orthonormal list in one charged sector into a vector $f(x)$. Pass to the neutral matrix $f f^*/|f|$. Test on the two first real modes of a circle with half-turn charge. Reject this argument if the sum of the squared norms drops below two or if the output covariance has an eigenvalue above one. Test the angular energy cost and whether a factor smaller than four would work in a comparison of second levels.


**PROVED, hand test.** With uniform angular measure take $f=\sqrt{2}(\cos x,\sin x)$. In orthonormal Hilbert-Schmidt coordinates along the identity, diagonal difference and off-diagonal symmetric matrix, the output is $(1,\cos 2x,\sin 2x)$. Its uncentred covariance has eigenvalues $1,1/2,1/2$. The squared derivative integrates to four, twice the input's two. For the circle energy $\int|u'|^2$ the first two odd levels have energy one and the first nonconstant even level has energy four, by the Fourier basis. Thus the second-level factor four is necessary in this class. This is a test of the comparison, with no implication for saturation by gauge fields.

### A sum of energies

**PROVED.** Use the periodic vacuum Markov transfer $P$ of one step. In any electric character $\chi$, list its eigenvalues $x_{\chi,i}$ decreasingly, with multiplicities, starting at one as an **index**. Thus $x_{0,1}=1$. For every $d$ with $d$ nonzero slots in $\chi$,
$$
        \sum_{i=1}^d(1-x_{0,i})
             \le 2\sum_{i=1}^d(1-x_{\chi,i}).                     \tag{20}
$$
It holds as well with **both lists restricted to spatial momentum zero**. More generally the list on the right may be restricted to any one joint translation and electric character, with the left restricted to the trivial joint character.

Use any corresponding orthonormal eigenfunctions $f_1,\ldots,f_d$ and put $f=(f_i)$, $W_f=ff^*/|f|$ at nonzero values and zero elsewhere. The latter is invariant under all the characters imposed on the right. Let $\pi$ be the vacuum probability on slices. The matrix coordinates of $W_f$ as vectors of $L^2(\pi)$ satisfy
$$
 \int\|W_f\|_{\rm HS}^2\,d\pi=d,\qquad
 \int|\operatorname{tr}(A^*W_f)|^2\,d\pi
 \le\int |A^* f|^2\,d\pi=\|A\|_{\rm HS}^2 .
$$
The pointwise inequality is Schwarz. Thus the operator on $L^2$ obtained by summing the rank-one outer products of the coordinate functions is a positive contraction of trace $d$ in the invariant space. Indeed its nonzero spectrum is that of the Gram matrix bounded above here, up to complex conjugation of coordinates. Its energy against $1-P$ is at least the left side of (20). In the eigenbasis the diagonal entries lie in $[0,1]$, sum to $d$, and the minimum is attained by occupying the first $d$ slots. Null slots of $P$ can be added if needed.

For two vectors of lengths $r_1,r_2$ and normalized inner product $z$, the squared Hilbert-Schmidt distance of the outputs is $r_1^2+r_2^2-2r_1r_2|z|^2$. Twice the squared input distance minus this equals $(r_1-r_2)^2+2r_1r_2|1-z|^2\ge0$. The same distance bound holds at zero. Integrate against $\pi(dx)P(x,dy)/2$ to bound the sum of coordinate energies by twice the input energy. This proves (20), including the restricted case. The argument uses no estimate of a maximum value of an eigenfunction.

### A sum of weights

**PROVED on SA, for every fixed $t>0$ and integer $h\ge1$.** For the lists of (20) put $V_{\chi,i}=x_{\chi,i}^{D}$. On each of the four shapes,
$$
 \sum_{i>h} V_{\chi,i}^{\,t}
 \le \sum_{i>1} V_{0,i}^{\,t h/(2(h+1))}+o_k(1).                  \tag{21}
$$
One may take integer times by rounding each exponent of $x$ to the nearest integer. In particular after removing **one** slot per charged sector its entire remaining time-$D$ weight costs at most $\theta^{\rm neu}_j(\lceil D/4\rceil)+o(1)$ per sector. For a charge restricted to zero momentum one needs only the **zero-momentum** part of that earlier neutral trace. The slots on the right exclude the vacuum in both assertions.

Take a convergent subsequence of the sorted $V$ lists, writing the limits as $e^{-E_i^\chi},e^{-E_i^0}$ with $E=+\infty$ allowed. All positive power sums pass to the limit by (1) at a smaller fixed fraction of $D$, as in §2. The same domination permits rounding. For each fixed $d$ with $E_d^\chi<\infty$, multiply (20) by $D$ and pass to the limit. Indeed $D(1-x)\to E$ if $x^D\to e^{-E}>0$, and a bounded $D(1-x)$ precludes a zero limit of $x^D$. This gives
$$
           2\sum_{i=1}^d E_i^\chi\ \ge\ \sum_{i=2}^d E_i^0 .
$$
For $d=m+h$, $m\ge1$, retain the largest $m$ energies from the left list and the smallest $m$ from the right list. Comparing averages yields
$$
   \sum_{i=h+1}^{m+h} E_i^\chi
   \ge\frac{m+h-1}{2(m+h)}\sum_{i=2}^{m+1} E_i^0
   \ge\frac{h}{2(h+1)}\sum_{i=2}^{m+1} E_i^0 .
$$
With infinite left sum the final comparison is automatic. For increasing nonnegative lists $a,b$ with all initial sums of $a$ at least those of $b$, $\sum_i(L-a_i)_+\le\sum_i(L-b_i)_+$ by maximizing over initial segment lengths including zero. Integrate against $t^2e^{-tL}dL$ on the positive half-line. A single integral gives $e^{-ta_i}$. This proves the limiting comparison, hence (21) by subsequence extraction. There is no exchange of a cutoff limit with an uncontrolled density of high levels.

## 9. What the finite residue measurements actually resolve

**GUESSED, independent test before the derivation.** A label seen at each fixed denominator is in principle a compatible system of residues, an element of $\widehat{\mathbb Z}=\varprojlim_q\mathbb Z/q$. Try to show it is an ordinary signed integer at every finite box energy. The proposed obstruction to exotic labels is a trace with a phase linear in the aspect ratio which must also be a trace with a phase linear in the reciprocal aspect ratio. Two falsifiers matter. Reject an inference from compatibility alone if the labels can be zero at every fixed resolution and unbounded as ordinary integers. Reject a direct frequency-separation estimate if the phases $Kx$ and $H/x$ can have equal slopes somewhere in $1<x<2$. Also test whether a finite list of labels really can be kept fixed on an interval of changing shapes despite degeneracies.

**PROVED, hand tests.** On period $(k!)^2$, label $k!$ is eventually zero modulo every fixed denominator but goes to infinity in both distances from the ends of the label interval. On the actual aligned periods one can also use $r L^{\lfloor k/2\rfloor}$ on $rL^k$ for invisibility at every fixed divisor occurring infinitely often. And $H=-9K/4$ matches the slopes at $3/2$. Both tests reject shortcuts. Below I prove the interval assertion using **whole spectral clusters** and use an oscillatory integral uniform even at slope matching. The result will classify the residue measurements. It will not identify the exact label of every microscopic state.


### Two orientations of the same trace

**PROVED from the inputs of §1.** Fix positive compact ranges for the four physical side lengths. Fix a positive lower threshold $w$ for the time-$D$ weights, with $aD=r$ as before. There is an integer $P_0<\infty$, allowed to depend on these data, such that for **every fixed** denominator $q$ and all sufficiently late $k$ (the tail depends on $q$), every state with $v_i\ge w$ has, in any direction of length $n$ divisible by $q$,
$$
              m_i\bmod q\ \in\ [-P_0,P_0]\bmod q .                 \tag{22}
$$
Here the three spatial periods can vary in the compact ranges. Thus the support in (22) is bounded **independently** of the resolution of the residue measurement. The conclusion with time $D$ replaced by any time in a fixed compact physical range follows by adjusting $w$. At $w>1$ the assertion is vacuous. I prove it for the full spectrum, which covers every electric sector. The argument also identifies an ordinary integer momentum expansion of the limits of the rational shear traces.

Write $\mathbf e(z)=\exp(2\pi i z)$. Fix any sequences of the spectator periods $b,c$. On axis side $n$ let $u_i$ be the positive eigenvalues of $A$ of §1 raised to power $1/a$. On the diagonal circle $(s,s)$ let $d_i=|\xi_i|^{2/a}$ from §6. These are bulk units in both frames. The labels on the latter list are $\nu_i\bmod s$, where $U^{-1}$ has eigenvalue $\mathbf e(\nu_i/s)$ on this slot. This is well defined on nonzero slots by $K^*=UK$ and simultaneous diagonalization. In particular $\xi_i^2=|\xi_i|^2\mathbf e(\nu_i/s)$. For **even** $n$, (14) says exactly
$$
 \sum_i u_i^{as}\,\mathbf e(m_i s/n)
       =\sum_j d_j^{an/2}\,\mathbf e(\nu_j n/(2s)).               \tag{23}
$$
Choose the convention for the axis character accordingly. Reflection permits reversing its sign.

Here and below:
* On compact ranges of $an,as$ the two lists have uniformly bounded sums of **each fixed positive power**. For $d_i$ use (13) including its exchanged version with $l$ bracketing the desired exponent in units of $a$. For $u_i$ use (1). Bracketing suffices even if some bases exceed one.
* For fixed $q$, the sorted spectra in each residue class have continuous limiting lists as the corresponding physical length varies along its $q$-divisible meshes, after common subsequence extraction. For the axis this follows from §2 before vacuum division. Here is the diagonal justification. For the positive operator with eigenvalues $|\xi_i|^2$ and insertion $(U^{-1})^{j s/q}$, the trace of its $l$-th power with that insertion is the bulk-subtracted partition with periods $(s,s),(l,-l)+(j s/q)(1,1)$, by the closing displacement in §6. To change $s$ with $q\mid s$, change basis exactly as in §2 now in the two directions $(1,1),(1,-1)$. In lowest terms $j/q=p/Q$ the crossed periods are $Q l(1,-1)$ and $(s/Q)(1,1)+h l(1,-1)$, $hp=1\bmod Q$, with the unshifted convention for $Q=1$. Reflect $t$ to exchange the two directions. This is again the positive diagonal operator at length $Ql$, power $s/Q$, with a unitary translation. The change in the trace for $s\to s'$ is $O_q(a|s'-s|)$ by the proof of (2) and (13), using only an upper bound for the positive traces. Thus there is an exact diagonal analogue of (4) in bulk units. This proof works directly on the original lattice. No independent Wilson degrees of freedom on a rotated lattice have been introduced.

For precision about extraction, take all integer power sums of $u_i,d_i$ in each residue, using transfer powers nearest $m/a$ for the $m$-th sum. Rounding costs $O(a)$ by the proof of (2) or the mean value bound on real powers using bracketing moments. At rational physical lengths take a diagonal subsequence of these bounded numbers, using nearby multiples of each fixed denominator. The comparisons just proved extend them continuously to all positive lengths, locally uniformly on the relevant grids. Domination of tails by smaller positive moments and uniqueness of the sorted lists from their power sums as in §2 give continuous sorted lists, also when limits are zero. This holds at every fixed resolution including $q=1$. At a common multiple the list at a coarser resolution is the sorted union of the finer lists. This relation passes to limits.

At any fixed physical length and any spectral cluster separated by gaps from the rest and bounded away from zero, the multiplicities in the cluster in each residue class are locally constant as long as the boundary gaps stay open. Indeed each sorted residue list is continuous and the full list has no point at the boundaries. On **one** connected interval where the full gaps stay open, this holds for **every** $q$, since the gaps are in the full list. Thus the cluster has a constant finite multiset of compatible labels on the interval. To construct it at one point, match the slots at consecutive factorial denominators by reduction, using the sorted-union identity. Every fixed denominator divides a factorial. This produces exactly the required multiset, with no need to transport individual eigenvectors.

At fixed axis length $X>0$ and diagonal length $Y>0$ with $z=Y/X$ rational, take even $n$ with $an\to X$ and $s=zn$ exactly, both divisible by the finitely many denominators required in (23). Such approximations exist by taking $n$ in a fixed arithmetic progression through zero. Passing to the limit gives
$$
  \sum_i u_i(X)^{Xz}\,\alpha_i(z)
       =\sum_j d_j(Xz)^{X/2}\,\gamma_j(1/(2z)),                 \tag{24}
$$
where $\alpha_i,\gamma_j$ are the additive characters of $\mathbb Q$ of the compatible labels at the indicated lengths. For a label $m$ this means $\alpha(p/q)=\mathbf e(m_qp/q)$ with $m_q=m\bmod q$. At an exact degeneracy only the sum of the characters at that weight matters. The assignment at any one length can be made separately at each distinct positive weight. A continuous character of this form is $\mathbf e(mz)$ with $m$ an ordinary integer, since it has period one.

### A lemma on two finite lists of phases

**PROVED.** An additive character in this proof takes addition to multiplication on the unit circle. Suppose a finite list of period-one characters $\alpha_i$ of $\mathbb Q$ contains one discontinuous character $\alpha_*$. For any $K>0$ one can take a sequence of positive rationals $v\to1$ so that, pointwise on $\mathbb Q$,
$$
            \alpha_i(vz)\ \longrightarrow\
                   \mathbf e((K l_i+c_i)z),                       \tag{25}
$$
where $l_i,c_i$ are real numbers independent of $K$, $l_*\ne0$, and $l_i=l_*$ implies $c_i-c_*\in\mathbb Z$. For a list without a designated character one can always arrange continuous real frequencies, without the last two requirements. In the latter case the same argument works for characters of period two, using half-integers for continuous frequencies.

Here is a proof of the simultaneous approximation involved. Identify the list with an additive map $A:\mathbb Q\to(\mathbb R/\mathbb Z)^N$ in angle units. Let $H$ be the set of limit points of $A(x)$ as rational $x\to0$. It is a closed subgroup by addition and diagonal selection. Its annihilator is exactly
$$
     R=\{b\in\mathbb Z^N:\ b\cdot A(x)\text{ is continuous in }x\}.
$$
Indeed continuity at zero is equivalent to all cluster values there being zero. Such combinations have a unique slope $t_b$ with $b\cdot A(x)=t_b x\bmod1$. A continuous character extends to the reals by uniform continuity, and on an interval about zero its small real argument is additive for sufficiently small summands. Subdivision gives the linear formula. Period one forces $t_b\in\mathbb Z$. To see that $R$ is saturated, suppose a nonzero integer multiple of a combination has slope $t$. Subtract the corresponding divided real slope from the combination. The difference maps $\mathbb Q$ into a finite cyclic group and is zero by divisibility. Thus $\operatorname{span}_{\mathbb R}(R)\cap\mathbb Z^N=R$, since a consistent linear system with rational entries has a rational solution.

For use here, $H$ contains every $y$ annihilated by $R$. Otherwise the trigonometric polynomial
$$
   \prod_{j=1}^N\left(\frac{1+\cos(2\pi(x_j-y_j))}{2}\right)^m
$$
on $x\in H$ is bounded above by $\tau^m$ for some $\tau<1$, by compactness. Average it over sums of multiples of elements of $H$, choosing one element on which each of its finitely many frequencies outside $R$ is nontrivial and ranging the multipliers independently from zero to $L'-1$. As $L'\to\infty$ the finite geometric sums remove those frequencies. Every surviving Fourier coefficient contributes nonnegatively, since translation by $y$ does not change its phase. The constant coefficient is at least $(2m+1)^{-N}$ by the largest binomial coefficient in each factor. This contradicts the exponential bound for large $m$.

Choose $c$ with $b\cdot c=t_b$ on $R$ by linear extension (all rational linear relations among the $b$ are respected). Choose $l$ orthogonal to $R$ and outside the finitely many hyperplanes there given by $l_*=0$ and $l_i=l_*$ whenever the corresponding coordinate vector or difference is outside the span of $R$. These are proper hyperplanes, and $\alpha_*$ discontinuous puts its vector outside the span. When $l_i=l_*$, saturation now gives $c_i-c_*\in\mathbb Z$. Without the designated character just take $l=0$.

For each positive integer $N'$ the point $(Kl+c)/N'-A(1/N')$ in the torus is annihilated by $R$, hence belongs to $H$. Approximate it by $A(x)$ with $x$ arbitrarily small, and set $v=1+N'x$. Take $N'$ through factorials, $|v-1|\to0$, and the approximation error less than $(N')^{-3}$. Multiplying the approximation at $1/N'$ by the appropriate integers gives (25) at every fixed rational argument. This proves the lemma.

**PROVED, use with reciprocal arguments.** In a finite sum comparison holding with a uniform error on a rational open interval, replace $z$ by $vz$ and take the limit (25) on the first list. On the reciprocal side take a common further subsequence for the characters at all rational arguments divided by $v$. Their limits are additive characters, possibly without any period. Apply the lemma's unprescribed approximation to this latter list, now with $1/v'$ in place of $v$, $v'\to1$. The proof works unchanged without any period here since the real slopes on $R$ need not be integral and we only use $l=0$. This second operation fixes the already continuous first list. Both operations preserve the error at every interior rational point, with **constant coefficients**. Continuous extension then gives the comparison throughout the interval. In particular matching both lists by real frequencies does not assume that the two near-identity changes can be chosen independently in a single step.


### Separation of the two lists and uniformity

**PROVED.** Fix $X$ in (24) and suppose a discontinuous axis label occurs with positive coefficient $c_*=u_*(X)^X$ at $z=1$ (here $c_*$ denotes a trace coefficient). Cut both spectra at positive thresholds in gaps so the omitted absolute sums are less than $c_*/16$ each on a small interval about $z=1$, by the smaller moments. On the diagonal list take disjoint clusters about each of the finitely many retained distinct weights at $X$. By continuity and the cluster statement above, on a possibly smaller interval we may replace the terms by the **constant** weights at $X$ times the fixed multiset of characters evaluated at $1/(2z)$, with total error less than $c_*/16$. Indeed all weights within each cluster stay close to their common value at the centre, regardless of their matching with labels. Do the same for the axis coefficients. We now have two finite sums with positive constant coefficients differing by at most $c_*/4$ throughout the rational part of the interval.

Use (25) and the reciprocal approximation to make all frequencies real, with the chosen axis frequency $A=K l_*+c_*'$ of arbitrarily large absolute value, where $c_*'$ is the intercept in (25). Average the comparison against $\mathbf e(-Az)$ times a nonnegative triangular density of integral one centred at $1$ and supported in the interval. The real part of the axis average is at least $c_*-o(1)$ as $K\to\infty$. In fact the triangle is the translate of the convolution of two identical symmetric uniform densities. At integer frequency differences its Fourier integral is nonnegative. All differences with nonzero coefficient of $K$ go to infinity and their integrals tend to zero by the same formula.

The reciprocal averages go to zero **uniformly** in their frequencies $B$, since their phase in angle units is $B/z-Az$ (absorb $1/2$ into $B$). On the compact positive interval its derivative $-B/z^2-A$ is monotone. The subinterval on which its absolute value is at most $\sqrt{|A|}$ is empty or has length $O(1/\sqrt{|A|})$ because on it $|B|$ must be comparable to $|A|$ and the second derivative has size at least a fixed multiple of $|A|$. On either remaining interval integrate by parts once, using the bounded variation of the density and the monotonicity of the reciprocal derivative on each piece. The bound there is also $O(1/\sqrt{|A|})$. This contradicts the allowed error. Thus all positive axis slots have ordinary integer labels. The same argument with $Y$ fixed, $z'=X/(2Y)$ near one and the two lists exchanged gives the assertion for diagonal slots. In that argument the diagonal character is evaluated at $z'$ and the axis character at $1/(2z')$, so no sign from a half-integer shift enters the triangle test.

The ordinary labels on positive slots above any fixed threshold are bounded uniformly over the indicated compact ranges and **all extracted limits**. To check this last quantifier, suppose otherwise and choose limiting lists with $X$ in a compact range, one such slot and an ordinary label tending to infinity in absolute value. The bulk time-$D$ threshold for the axis can be taken to be $u_i\ge w^{1/r}$ since $\Lambda\ge1$. Pass to a subsequence with $X$ converging and the full unlabelled spectra converging locally uniformly, using the uniform moment and continuity estimates used to extract the original limits. More explicitly the limiting moment functions obey the same uniform Lipschitz bounds for each integer power, so diagonal selection and the sorted-list argument apply again. At the limiting central spectra choose truncations and cluster gaps as above, using a fixed lower bound on the selected coefficient. They work on a common interval about one with arbitrarily small fixed error for all sufficiently late members. In each member the labels in each cluster are constant as a multiset on that interval. Use the triangle argument directly, without (25), with $A$ the diverging **integer** label of the selected slot in that member. All axis frequency differences are integers, and the truncated reciprocal sums have bounded total coefficients. The same contradiction proves uniform boundedness.

Finally if (22) failed at a fixed $q$ for this bound, take a countersequence and pass to a fixed offending residue and limiting lengths. The sorted residue lists at denominator $q$ retain a slot of positive weight above the threshold. Their construction by approximation on common multiples identifies that residue also in the compatible limit. This contradicts uniform boundedness. The proof uses (1), the two transfer constructions, and exact geometry. There is no regularity hypothesis on a limiting dispersion relation.

**PROVED, application and limitation.** At any fixed energy ceiling, choose $q>2P_0$. On its divisible subsequence the **entire** spectrum under this ceiling in the other $q-(2P_0+1)$ residues is absent, for sufficiently late cutoffs. If $q$ exceeds $2P_0+1$ this excludes some residues even for a ceiling well above the small gap (16). For instance use arbitrarily high fixed powers of $L$ on the aligned sides. In (24) one now has ordinary periodic Fourier sums on the axis side at each fixed $X$, with absolute convergence on compact positive times. No claim of convergence at a growing denominator is used. The factorial example at the start of this section is why I do not translate (22) alone into an ordinary lattice momentum bound.

## 10. How much of the seed these bounds buy

**PROVED, a cutoff choice alternative for electric free energies.** Fix the same SA data throughout. Take the single $01$-twist on $L^k$ in all four directions as a reference. Exactly one of the following holds.

1. Its ratio tends to zero along the whole tail. Then **all** nonzero ratios tend to zero on every compact positive range. In the periodic problem each of the eight character traces in vacuum units at each fixed physical time differs from the neutral one by $o(1)$, by Fourier inversion and (1). This includes all multiplicities. The positive counting spectra also agree in every subsequential limit, by using all fixed positive integer multiples of the time as in §2. In particular the four full traces at time $D$ are at least $8-o(1)$ and $\liminf_k\Phi_2(D)\ge15\log8$ for **every** fixed integer $r$. This alternative would refute the SA seed for these data.
2. On one infinite subsequence there is a **uniform positive floor** for every rank-two ratio on each compact positive range. Indeed take a subsequence with the reference bounded below. If some such floor failed, a further subsequence with a rank-two zero would contradict §5. The subsequence works for all ranges, including the four boxes at any fixed $r$. The floor $c=c(\rho,R)>0$ and the starting index can depend on the range. On a range containing these boxes put $\overline z_j=\frac18\sum_v z_{j,v}$. Then
$$
   -\log\overline z_j\le\log\frac{8}{1+7c},\qquad
   \sum_{\chi\ne0}\operatorname{Tr}_\chi(T_j/\lambda)^D
       \le \frac{7(1-c)}{1+7c}\,[1+\theta^{\rm neu}_j(D)].           \tag{26}
$$
Every nonidentity temporal star has rank two. The neutral trace including the vacuum is $\overline z_j$ times the full trace, which proves both bounds. No estimate making $c$ close to one has been obtained. Failure of the first alternative on the full tail still allows bad subsequences.

The dichotomy leaves the choice of branch open. It has a further consequence in either case. On the four boxes a sequence of arbitrarily large single-star costs cannot coexist with any single nonidentity twist ratio bounded away from zero at another fixed physical rectangle on that sequence (pass to the diverging subsequence). Both (6) and the separation in the static magnetic transfers enter this conclusion.

**PROVED, a bound with no charged multiplicity input.** On each shape let
$$
 s_j=\theta^{\rm neu}_j(\lceil D/4\rceil),\qquad
 b_{j,\chi}=\max\{v_i:\ \mathbf m_i=0,\ i\text{ in }\chi\}\quad(\chi\ne0)
$$
with maximum zero for an empty set. Put
$$
 C_j= \sum_{\chi\ne0}
       \big[s_j+\max\{b_{j,\chi}, I_{g_j}^{-1}(s_j)\}\big].
$$
On the original aligned shapes on the common SA tail,
$$
 \begin{aligned}
 \sum_{\chi\ne0}\operatorname{Tr}_\chi(T_j/\lambda)^D &\le C_j+o(1),\\
 -\log\overline z_j &\le\log(1+C_j)+o(1),\\
 \theta_j(D)&\le s_j^4+C_j+o(1).
 \end{aligned} \tag{27}
$$
For each of the seven first slots, either it is stationary in space, or (18) at $t=1/4$ bounds its weight by $I_{g_j}^{-1}(s_j)+o(1)$. Uniformity follows by taking convergent subsequences. Use (21) for all remaining charged slots. The electric log cost equals the log of one plus the charged sum divided by the neutral trace including the vacuum. For the neutral excited sum, taking fourth powers of the eigenvalues at quarter time costs at most $s_j^4$ in total, with $o(1)$ rounding error by the shorter-time bound in (1). This proves (27).

**PROVED, sufficient numerical criterion and consumer.** With $w_j=2^{3-j}$, it would suffice on a fixed integer $r\ge1$ that
$$
      \liminf_{k\to\infty}2\sum_{j=0}^3 w_j\log(1+s_j^4+C_j)
                       <1/100 .                                     \tag{28}
$$
To see this, double one period at a time from $D^4$. The telescoping log partition difference has the indicated weights multiplying
$$
  \ell_j=\log\frac{(1+\theta_j(D))^2}{1+\theta_j(2D)} .
$$
The top powers cancel. Nonnegative eigenvalues in vacuum units give $\log(1+\theta_j(D))\le\ell_j\le2\log(1+\theta_j(D))$, as in row 2325 (A). In particular (27) and strict slack in (28) give the seed on an infinite set of $k$ with exactly these sides and couplings, and the lower bound used in alternative 1 follows from the other inequality. I have **not** established (28), or that it is a weaker hypothesis than the seed. The proved inputs here are the comparisons and exclusions preceding it.

**CITED, conditional scope only.** The consumer of this last implication is exactly `GapChain.KernelSeed.su2_fixed_observable_gap_of_seed` in `ym4d-cmteu-kernel-seed/GapChain/SeedConsumer.lean` 132–155, with the fixed choices and side conditions of §1. See also `library/cmteu-kernel-seed-check.md` 15–41 and `lean/gapchain/GapChain/Stage0.lean` 243 for the rate. The former records row 2348's check of the kernel result. It would give selected witnesses, a unique vacuum and a gap $(2/(2^{15}r))\log(2^{18}/5041)$ for the volume-first hierarchy of the centred smeared plaquette-energy scalar. None of the bounds above selects a phase, constructs other continuum fields, compares with October or proves an infinite-volume gap. The scope proved here is at finite spatial volume on the actual cutoff family, with no state dropped unless the displayed sum expressly restricts the sector.

## 11. A bound using just one neutral momentum residue class

**GUESSED, falsifier.** Project onto momenta zero modulo an odd divisor $q$ in all three directions. Try to send one leading state of every other residue to this projected space by taking a phase harmonic of degree $2q$. Check whether the images can coincide or equal the vacuum for $q=3$ on sides three and nine. Also test a nonzero momentum of order two inside the retained class before using the square harmonic.

**PROVED, hand test.** On three, multiplication by six sends both nonzero labels to zero. On nine the two nonzero residues modulo three give six and three respectively, independently of the lift. On six, label three is already zero modulo three and squaring its character gives the constant. I require $q^2$ divisibility and will move the last exception to a nearby shape with extra two-divisibility.

**PROVED.** Let $q\ge3$ be any **fixed odd** divisor of some $L^h$, for instance a prime factor of $L$. Every spatial side is eventually divisible by $q^2$. Let
$$
 S_j(t;q)=\sum_{i\ne {\rm vac},\,\chi_i=0,\,\mathbf m_i\equiv0\bmod q}
                     v_i^{\,t},\qquad
 s=S_j(1/(4q^2);q),\quad x=S_j(1/4;q),\quad y=S_j(1/q^2;q).
$$
This projection averages translations by multiples of $n_\alpha/q$ in each direction. These times may again be rounded to integer transfer steps with $o(1)$ error. In this paragraph only, suppress $j$ on the right sides. The following bounds hold on the original boxes at time $D$:
$$
 \begin{aligned}
 \theta_j^{\rm neu}(D)&\le S_j(1;q)+y+(q^3-1)x+o(1),\\
 \operatorname{Tr}_\chi(T_j/\lambda)^D
       &\le \max\{b_{j,\chi},x\}+s+q^3 x+o(1)\qquad(\chi\ne0).
 \end{aligned} \tag{29}
$$
In particular (29) uses **no leading charged state of nonzero spatial momentum** as an input. All seven $b_{j,\chi}$ are the exact zero-momentum quantities from (27). There is no assertion that the projected short trace $s$ is small. At comparable times the factor $q^3$ can be unattractive. With the time loss shown, whenever $s\le1/16$ one gets
$$
       \theta_j(D)\le\sum_{\chi\ne0} b_{j,\chi}+8s+o(1).           \tag{30}
$$

**Joint comparison needed in the proof.** Equation (4) holds for simultaneous fixed residue tests in all three directions with an electric character. To see this, let the translation be by $(ln/Q,\alpha b,\alpha' c)$ at time $u$, with the first fraction reduced as in §2 and all shifts integral. Changing $n=Qd$ leaves two spectator periods and the crossed spatial generator $(0,Q\alpha b,Q\alpha' c,Qu)$ unchanged in coordinates $(x,z_2,z_3,t)$. The remaining generator is $(d,h\alpha b,h\alpha' c,hu)$, by precisely the same basis change. The spatial slice for the crossed transfer is now a sheared three-torus. The temporal shift and the static and closing signs are independent of $d$, by the period and cochain argument in §2. For its static trace, with temporal shift and temporal signs removed, read the torus in direction $t$. Only an electric insertion and translations on the $b,c$ circles remain, since the $b,c$ sign is zero. The bound is the ordinary rectangular trace at lengths $d,b,c,Qu$. Thus (2) applies at every required exponent and Fourier inversion proves the joint comparison. In particular nearby changes preserving the indicated divisibilities compare positive sorted weights and all fixed positive power sums, as in §2. This also works when the three denominators differ.

**Proof of (29).** Split each electric character by the $q^3$ residues $\rho$ of momentum. In each nonempty block keep the first slot separately. Applying (20) to the subgroup of translations generated by the three shifts of lengths $n_\alpha/q$ together with the electric flips, (21) bounds the rest of **each** block at time $D$ by $x+o(1)$. The proof of (20) needs only a common character for the functions being projected. In the neutral block at residue zero use its actual excited trace $S_j(1;q)$ instead.

For all nonzero residues together in one fixed electric character, take the $q$-th phase harmonic of each retained slot if neutral, the $2q$-th if charged. All images are electrically neutral and have residue zero. Their actual momenta are **distinct and nonzero**. Reduction modulo $q^2$ gives $q\rho$ or $2q\rho$, injective in $\rho$ because $q$ is odd. As in §7, a slot of limiting weight $v>0$ forces a time-$D$ weight at least $v^{q^2}$ or $v^{4q^2}$ in its image block in the limit. At times $D/q^2$ and $D/(4q^2)$ respectively this pays at least $v$. Since there are only finitely many residues for fixed $q$, subsequence extraction including zero limits shows that **the sum of the first weights** over all the nonzero residues is at most $y+o(1)$ or $s+o(1)$, respectively.

For the first charged slot with $\rho=0$, only a moving slot needs attention. If twice its momentum is nonzero, the second harmonic bounds its weight by $x+o(1)$. Otherwise choose a component with $m=n/2$ and put $d_2=\nu_2(n)\ge1$. This exponent is fixed for the chosen shape and axis because $L$ is odd. Impose, in addition to $\rho=0$, the test $m\bmod 2^{d_2}=2^{d_2-1}$. Round $n$ up to a multiple of $2^{d_2+1}q^2$, leaving all other lengths unchanged. By the joint comparison a positive limiting weight occurs there too in the same tests and charge. But now any such label has order divisible by four in that direction. Squaring gives a nonzero neutral momentum of residue zero. Its contribution to the quarter-time trace on the nearby box bounds the original limiting weight, and that trace returns to $x$ by the joint comparison. A subsequence on which the moving weight exceeds $x$ by fixed slack is therefore impossible. This proves (29).

For (30) use $x\le s^{q^2}$, $y\le s^4$, $S_j(1;q)\le s^{4q^2}$ by summing powers of nonnegative weights. The excess over the seven stationary maxima in (29) is at most
$$
       7s+s^4+(8q^3+6)s^{q^2}+s^{4q^2}+o(1).
$$
For $s\le1/16$ the three terms after $7s$ sum to at most $s$. For example $8q^3+6\le 2^{3q+1}$ since $q\le 2^{q-1}$, and $2^{3q+1}16^{1-q^2}\le1/4$ for $q\ge3$. Each of the other two terms is at most $s/4$. This proves (30). Thus strict slack in the fold test of §10 with $\sum_{\chi\ne0} b_{j,\chi}+8S_j(1/(4q^2);q)$ in place of $s_j^4+C_j$ would also suffice, on an infinite set with these short traces at most $1/16$.

**PROVED, optional improvement at fixed energy.** In the first two lines of (29) replace $q^3$ by $\min(q^3,(2P_0+1)^3)$ if one also adds $(A_{1/2}-1)\sqrt{w}$ to each line, where $A_{1/2}$ bounds the full trace at $\lfloor D/2\rfloor$ by (1) and $P_0$ is from (22) at threshold $w\in(0,1)$. Indeed there are at most that many joint residues containing any slot of weight at least $w$, including residue zero for the unrestricted list. All lower weights together, outside the vacuum, cost at most the added term. This gives a choice of losses independent of how fine a **fixed** residue measurement is taken. The $q^2$ time loss in the leading-slot terms remains.


### One projected trace and a single twist suffice

**PROVED with cited lane inputs.** Fix $q$ as in §11. Over the allowed integer sides, existence of the SA seed for the same fixed $L,M,g_0$ is **equivalent** to the following two inequalities together on infinitely many $k$ at some one fixed $r\in512\mathbb N_{>0}$, $D=r L^k$:
$$
 \boxed{\quad
 S_0\big(1/(512q^2);q\big)\le 1/8,\qquad
        Z_{12}(D^4)/Z(D^4)\ \ge\ 2^{-45} .\quad}                  \tag{31}
$$
Here the subscript zero denotes $j=0$, the spatial $D$-cube. $Z_{12}$ carries just the single $12$ bit. The first sum is one neutral spatial residue class with **all** its multiplicities except the vacuum. Its time $D/(512q^2)$ is an integer eventually. The electric or magnetic choice of time in the second test is immaterial on this cube. In the forward use of the test one gets the explicit conclusion $\Phi_2(D)<240\cdot 2^{-19}$ at the **same** side on the passing subsequence eventually. I give both directions to show exactly which part is an upper comparison and which part rephrases the open condition.

1. **PROVED.** Apply the neutral line of (29) at time $D/512$ on this same box. This just raises all weights in the argument to the $1/512$ power, with uniform domination from (1). If $s_*=S_0(1/(512q^2);q)$, the full neutral excited sum at $D/512$ is at most
$$
      s_*^{q^2}+s_*+(q^3-1)s_*^{q^2/4}+o(1)<1/2.
$$
Indeed $q^3 2^{-3q^2/4}$ decreases for integers $q\ge3$ by successive ratios and at three it is at most $27/96$ since $2^{3/4}\ge3/2$. This leaves fixed slack.

2. **CITED,** row 1161, `library/gap-solve9-astra62.md` 46–64, 67–75, 215–226. For $4\mid D$, $D\ge2^{70}$, and the full periodic neutral bound at $u=D/512$, the explicit one-cube argument gives either full periodic excited sum $<2^{-19}$ at $D/2$, or every nonzero purely magnetic integral at time $D$ in periodic vacuum units is $<2^{-45}$. These are the small and large charged-top cases there. The magnetic estimate is before normalization by $Z$, so it also holds as a ratio since the periodic vacuum-normalized trace is at least one. The second part of (31) excludes the latter case. The proof uses the vanishingly small misaligned sectors of that short-time argument and a derivative comparison at the symmetric point. I use this existing result, without attributing its numerical gap between branches to (7).

3. **CITED and applied.** Write $g(t;B)=\log\operatorname{Tr}(T_B/\lambda)^t$. By Lemma E2 in `library/gap-seed-shape.md` 58–70 with $t'=t$, enlarging one side $b$ to $h\ge b$ at $3\le t<b$ multiplies the upper bound on $g$ by $h/(b-t)$. This uses precisely the symmetric unnormalized rectangle integrals and the positive transfers of §1. With $t=D/2$ each change $D\to 2D$ costs a factor four. Monotonicity in time gives $g(D;B_j)<4^j2^{-19}$. The fold formula of §10 proves the stated constant since $2\sum_j2^{3-j}4^j=240$.

4. **PROVED, converse with a side loss.** Start with the original seed on an infinite set of cutoffs, writing $D_0$ for its lattice side. At $b=2^hD_0$ the defect is at most $\delta_h=(7/10)^{2^h}/70$ by the cited propagation, `ym4d-cmteu-kernel-seed/GapChain/SeedContraction.lean` 375–394 and `library/cmteu-kernel-seed-check.md` 32. The last fold alone bounds $g(b;(2b)^3)\le\delta_h$. Set $D=512q^2 b$. Three applications of the same enlargement inequality at time $b$ bound $g(b;D^3)$ by $(512q^2)^3\delta_h$. Choose **one** fixed $h$ so large that this is less than $\log(1+1/8)$. Then even the full excited sum at $b=D/(512q^2)$ is below $1/8$. At time $D$ it is also below $1/8$. The single-twist ratio there is at least $(1-1/8)/(1+1/8)$ by keeping the vacuum and subtracting the whole excited sum. This proves (31) with $r$ multiplied from the original seed side by $512q^2 2^h$, along the same infinite set.

**PROVED, separation of the two inputs.** With the projected bound of (31) alone, either the estimate $\Phi_2(D)<240\cdot2^{-19}$ holds or every single-plane ratio on $D^4$ is below $2^{-45}$ by steps 1–3 and permutation of axes. In the latter case all nonzero twist ratios there are below $2^{-45}$ by dropping stars to retain one edge. This is a finite threshold, so the zero-limit argument (7) cannot be invoked from it alone.

Thus the time and projection trade in (29) can be used even in the one-cube formulation. The test (31) itself is not evidence for a successful side. In particular I do not infer it from a bound on the normalized field correlations of a fixed finite set of probes.

## 12. Controls on the inference

**GUESSED falsifier for sufficiency of the structural inputs.** Use a four-dimensional $\mathbb Z_2$ gauge system with logarithmically growing coupling. Test whether it can have (1), including a finite uniform pressure subtraction, while every nontrivial twist disappears and the full fold remains large. Failure of the pressure test would invalidate this example. For the opposite branch test a neutral two-state factor. Reject a proposed exclusion by the twist bounds if those bounds are identical before and after adjoining this factor.

**CITED precedents.** Frozen groups and the flat count are on file, for instance `library/gap-oddgap-max.md` 255–272 and the frozen $\mathbb Z_2$ factor in `library/gap-l3-direction-fable.md` 125–127. The following deliberately elementary version checks the growing-volume normalization directly. For the spectator obstruction see rows 2319 and 2334, in particular `library/cmtep-check-crux-carbon.md` 93–118.

**PROVED, first test.** On the sign group use probability Haar and $w(\sigma)=\exp[-\beta(1-\sigma)]$, $\beta=3\log(1/a)$. For a torus of $V$ sites the mass of flat connections is $2^{-3V+3}$. In additive notation the kernel of link coboundary has dimension $(V-1)+4$, from vertex gradients modulo the constant and the four circle holonomies. There are $4V$ independent link bits. Each realizable face pattern has the same mass. For a twist the frustrated face patterns form a coset of the image, excluding the empty set for a nonzero cohomology class. With $q=e^{-2\beta}=a^6$ this gives
$$
  1\le 2^{3V-3} Z\le (1+q)^{6V},\qquad
          2^{3V-3} Z_B\le (1+q)^{6V}-1\quad(B\ne0).
$$
In particular $p_k\ge-3\log2$ and $1\le W\le 8(1+q)^{6V}$, which implies (1) for every $\rho>0$ since $a^4V\ge\rho^4$ there. On compact positive ranges $Vq\to0$. Thus all nonzero twist ratios go to zero, and $\Phi_2\to15\log8$ by cancellation of the volume term. The transfer and diamond Gram properties hold by the two nonnegative Fourier coefficients of the sign weight. This is **K3** for the use of these properties plus a pressure ceiling alone. The group here is different. I remove the difference in the numerical coupling below. In particular a rank-two twisted flat connection, impossible for commuting signs, is possible for $SU(2)$ by taking two anticommuting quaternion holonomies. Concretely use the constant quaternion $i$ on the first wrapping cut, $j$ on the second and the identity on all other links. Their commutator is $-1$ on the intersection and all other faces are flat. Its existence supplies no quantitative lower bound for its thermodynamic weight.

**PROVED, same numerical coupling sequence.** The sign-group test works unchanged in conclusion at every $\beta_k$ with $\liminf\beta_k/\log(1/a)>1/3$, thus at the numerical couplings of the brief, where $11/(3\pi^2)>1/3$. For the latter limit see also the whole-sequence argument in `ym4d-cmteu-campaign/GapChain/CampaignArch.lean` 40–63. Using these numbers for signs does not make this the SA gauge theory.

Here the crude all-subsets bound would not prove the assertion. On the dual four-torus the negative faces of each frustrated pattern form a mod-two cycle, since the original plaquette cochain is closed. Each component for adjacency by a shared edge is a cycle separately. With periods at least seven, each component has at least **six** faces. Indeed a chosen face needs distinct neighbours across its four edges, since two different squares share at most one edge. If the component had just five, every face would have to share an edge with every other one. But neighbours on opposite edges of the chosen face are disjoint. In the coordinate separating those two edges, one lies on or outside the low side and the other on or outside the high side, with no periodic overlap at these lengths.

Write $z=e^{-2\beta_k}$. Each face has at most $4(6-1)=20$ neighbours. There are at most $6V\,20^{2(m-1)}$ connected sets of $m$ faces, by a depth-first walk of a spanning tree with the starting face marked. Allow all subsets of the possible connected components, dropping compatibility and global flux restrictions for this upper bound. The total weight is bounded by
$$
    \exp\left(6V\sum_{m\ge6}20^{2(m-1)} z^m\right)
                  \le \exp(C V e^{-12\beta_k})
$$
eventually, using a geometric series at $400z\le1/2$. For nonempty patterns subtract one. These replace $(1+q)^{6V}$ and $(1+q)^{6V}-1$ in the test above. Since $e^{-12\beta_k}=o(a^4)$ they prove (1) and the same compact-range limits. Moreover the periodic neutral trace **including** its vacuum tends to one at every fixed positive time on these boxes. It is at least one, and at most $(8+o(1))(1+o(1))/8$ by the bulk ceiling, $\Lambda\ge1$ and the eight-term Fourier average. Thus even the full short neutral sum passes the first test of (31), whereas the second fails and $\Phi_2\to15\log 8$. This is a convergent low-temperature upper bound only for this comparison system.

**PROVED, opposite test.** A factor $1+\exp(-a^5 V)$ multiplying all partition functions is the trace of a neutral two-level transfer with eigenvalues $1,\exp(-a^5 b)$ on spatial volume $b$. It respects the pressure bound with an increase in $C_\rho$ by at most $\rho^{-4}\log 2$. Indeed it leaves $p_k$ unchanged by the increasing-cube limit. All twists are unchanged as ratios, and the fold increases by $15\log2+o(1)$ at fixed physical sizes. Its extra level sits at zero spatial momentum. For a model with all ratios one, one may start with the independent Haar theory at $\beta=0$. This test concerns the trace estimates and factorization, without asserting the tensor product is a one-plaquette Wilson model. A constant $c$ per connected torus similarly adds $15\log c$ algebraically. Such a normalization is not free in (1)–(31), whose traces fix the normalization. This is **K3** for sufficiency of even perfect electric estimates together with the moving-state bound.

**PROVED or CITED as indicated, other controls.**

* **PROVED about the method.** The quaternion Gram formula and the positive one-link convolution use the Wilson action. Their uses admit any replacement with the same bounded real Gram expansion, reflection symmetry and positive transfer. The SA run and its four-dimensional bound on the volume remainder are the family-specific inputs. The argument does not use a nonabelian running gain after reaching the unit scale. There is no step iterating a Wilson effective coupling into the strong-coupling regime. The power four in (1), the three spatial directions and the count of 42 in §5 are four-dimensional. The count uses an order-two centre, as do the magnetic shifts, the electric averages and the sign representatives. The theory-specific inputs here give no conclusion for five-dimensional $SU(2)$ or for any other compact simple group. For a trivial centre the entire electric reduction would be absent.
* **CITED,** row 2334, `library/cmtep-check-crux-carbon.md` 137–164. The Maxwell transverse mode of smallest momentum on the doubled cube has box energy $2D\,\operatorname{arsinh}(\sin(\pi/(2D)))<\pi$, tending to $\pi$. Such a mode is consistent with a small positive **box** gap away from zero momentum. The Abelian compact circle also admits the sign flips and the transfer arguments. None of the structural comparisons excludes its massless regime. I do not assume the SA pressure estimate for that theory. The estimates at fixed $r$ also allow positive massive dispersion and make no demand that a massive gas have vanishing trace at fixed $mr$. The constants can deteriorate without bound with $r$.
* **CITED,** the coexistence example in `library/gap-wpar-astra62.md` 23–43, 201 has a two-exponential head, with positive Gram expansions and nonzero log curvature. The single Wilson head is log-affine. The energy comparisons here do not use that distinction, and I have no pressure comparison of that family to the SA run. No suppression of coexisting neutral vacua has been proved. Likewise the argument makes no assertion about a fixed intermediate bare coupling in larger $SU(N)$.

### Costs, remaining step and status

**PROVED, provenance of the upper bounds.** There is no expansion in a purportedly small physical coupling here. For the $SU(2)$ bounds the only series in the face action is the exact absolutely convergent Gram representation at each finite $\beta$, with no uniform truncation. The pressure input comes from the cited SA weak run stopped at or before its end. Equations (4), (9), (16), (18), (19) and (22) use exact changes of period basis or true unitary twists, and the harmonic variational bound prices a mode by its one-step Markov energy. Equation (13) bounds the diagonal cut globally. Formula (6) uses the even trace and the earlier time shown there. Equation (26) is conditional on the stated branch and its floor. Equation (21) uses a positive contraction of trace $d$ in the variational principle. Its time loss in (27) is a factor four, without an additional count of charged levels. No unnormalized boundary partition function was treated as one.

**OPEN.** In the one-cube formulation the first unproved input is $S_0(1/(512q^2);q)\le1/8$ on an infinite set of cutoffs at a fixed side. The simultaneous $2^{-45}$ twist floor is also unproved. By the equivalence in §11 their conjunction over sides is the seed itself. At one $r$ there is still no small upper bound for the **neutral low-energy weight**, including zero momentum and the moving levels above (16) at time $D$. On the electric side I cannot select branch 2 or make its floor close to one. Even if the quarter-time neutral trace in (27) is small, the first charged zero-momentum levels still need upper bounds. This is the unresolved physical twist cost in a spectral form. At ordinary time the unconditional estimates are exclusion below the small threshold on the moving part, the residue exclusions, and trace comparisons with explicit losses. They do not pay $1/100$. No contrary inequality on an admissible $SU(2)$ family is proved. The rejected shortcuts give no K1 conclusion for the target.

**Status of this note.** PROVED means a written argument here, conditional on the cited inputs where stated. No independent check of these arguments, no Lean replay, no numerical proof steps and no new scientific status. Only the hand tests above were used. There is no computation requiring a kernel trust base in this note.

RESULT: PROVED by hand given the cited SA inputs, pending independent check, a positive box-energy threshold for every nonzero momentum on all four aligned shapes (16), the neutral counting and charged-tail bounds (18)–(21), the fixed-residue exclusion (22), propagation of rank-two twist zeros to all twists, and the projected comparisons (29)–(30). With the cited one-cube and propagation results, (31) is equivalent over sides to SeedSA. The seed and the SU(2) gap were neither proved nor refuted. The structural tests alone fail (K3). First unproved are the projected neutral sum at most 1/8 at time D/(512 q²) and the simultaneous single-plane twist ratio at least 2^-45 on one fixed physical cube on infinitely many SA cutoffs.
