# DI222. All translation-invariant Wilson laws, skew arrays and information lost in one step

27 December 2026 UTC. Working arguments from the same model family. At a fixed $0<\beta<\infty$ use the ordinary pure isotropic four-dimensional SU(2) Wilson interaction, probability Haar and cost $\beta(1-\mathrm{Tr} U_p/2)$. A law in this note is a translation-invariant infinite-volume DLR probability, without any restriction to periodic phase supports. The finite row comparison uses the two half weights, integrated temporal links and the true Perron division as in [QL221](likelihood221.md). No physical scale is inferred from the cutoff.

## 1. Passing the whole skew bound to arbitrary laws

Take an exact local real one-bond mark $H$ and $J=H-U_aH^*$ of [SA219p (5)](skew219p.md) in any normal axis $a$. For a finite real array in **four** dimensions put $F=\sum_x b_x U_x J$. Every law $\nu$ satisfies
$$
 \log\nu e^F\le C_H\sum b_x^2,\qquad
 \nu F=0,\qquad \nu |F|^2\le 2 C_H\sum b_x^2 .                    \tag{1}
$$
The constant does not depend on the array or the phase. The bound includes arrays on spatial slices. For a fixed finite menu use Hölder. This is a bound for these linear combinations. It is not a Poincaré inequality for arbitrary functions of a row.

First apply the finite torus proof of SA219p (6) to the space-time array. Color the starting normal sites at cyclic distance one differently and color tangential conflicts on each common interval. Thus two-step intervals in one color have disjoint step interiors or coincide with disjoint enlarged supports. For small $b_x$ the positive linear factors $1+b_x U_xJ$ insert $I+b_x(R_x-R_x^*)$ between the two transfers. Their operator norm costs $\exp(C_H b_x^2)$ per site by skew adjointness. Larger coefficients are paid directly by boundedness. The common projection commutes, and trace Hölder with exactly the normal period many transfers cancels the physical partition. Ordinary Hölder over the bounded number of colors proves the finite assertion. Compare [VL220x §1, §3](lag220x.md).

Tile an $N^4$ box by $k\asymp_F N^4$ translates $F_j$ with disjoint coefficient lists and the words interior, fixing the array before sending $N$ to infinity. The DLR density in the box of links based there is at most $e^{C\beta N^3}$ times the periodic density, since only a boundary layer of bounded face terms changes, counting normalization. For $t>0$ Jensen and translation invariance give
$$
 k\nu\log(1+t e^F)
 \le \log\nu\prod_j(1+t e^{F_j})
 \le C\beta N^3+k\log(1+t e^{C_H\sum b_x^2}).
$$
In the last step expand in subsets and use the torus bound **on each subset**. Its squared coefficient norm is the cardinality times the single norm squared. No independence or statement about phase weights entered. Divide by $k$, let $N\to\infty$, divide by $t$ and let $t\downarrow0$. This proves the exponential bound. Differentiate along scalar multiples at zero. The same argument transfers [RG219 (1)](gradient219.md) with its coupling-uniform constant on the unscaled row differences.

## 2. Compactness of the ergodic laws and uniform exterior erasure

For a fixed continuous local gauge-invariant $W$ let $\mu_{\nu,W}$ be its centered raw spatial spectral measure. Then
$$
 \lim_{z\downarrow0}\sup_{\nu}\mu_{\nu,W}
             \{0<|p|_\infty\le z\}=0.                               \tag{2}
$$
Indeed for an exact spatial mark of reflection parity $\sigma$, (1) yields
$|1-\sigma e^{ip_a}|^2 d\mu_{\nu,H}\le 2 C_H dp$
by testing complex trigonometric polynomials via real and imaginary parts, then approximating square roots of nonnegative continuous functions. Use normalized Haar angles. Assign each punctured frequency to a maximal coordinate $a$. On its part the cost for either parity near zero is at most $C_H\int_{|p|_\infty\le z}|p|_\infty^{-2}dp=O_H(z)$ in three dimensions. The plane $p_a=0$ is a genuine obstruction to making this division on the whole cube for just one even mark.

As in [VL220x (9)](lag220x.md) use a separate [NZ218 (2)](neutral218.md) last-bond approximation $H_a$ of $W$ in each normal, to relative kernel error $\eta$, using uniform polynomial approximation first if needed. The error applies to a slab in any law by the DLR argument in [QL221 §1](likelihood221.md). Condition outside its interior spatial rows including the rails, both ends and a fixed side margin around every enlarged support. In temporal gauge the interior crossings are the same product convolutions. The extra side factors belong to row weights away from the active supports and cancel from every local conjugation. The absolute kernel error is at most $\eta$ times the unmarked kernel for every allowed boundary. For disjoint slab interiors the errors multiply conditional on the separating rows, so the raw squared norm of the average of $W-H_a$ over $M$ successive $a$-translates is at most $\eta^2+C_{W,H_a}/M$ by counting nearby pairs. Centering only decreases it. Its averaging multiplier is at least $1/2$ in modulus when $Mz\le1$. Split the approximant into both parities. Take $M$ large after choosing the marks, then $z\downarrow0$, then $\eta\downarrow0$. This proves (2).

The exact centered atom at zero is consequently continuous in the law, by approximation with continuous cutoffs and convergence of all fixed Fourier coefficients. By [CU52 §§1–3](continuum52.md) spatial invariants equal joint and time invariants. Ergodic laws are exactly those with vanishing atoms for a countable dense set of such words. A raw invariant can be approximated away from any finite region by translating approximants, hence is invariant under finite vertex rotations by DLR, and the words suffice. Thus the entire set of translation-ergodic laws is closed and compact. Every member has simple time vacuum on its reflected completion by convergence of raw time means and contraction.

There is also uniform erasure on this set. Write $\mathcal B_L$ for the exterior of a growing box and $A$ for a fixed real continuous local word. The squared norm $\nu|E_\nu[A\mid\mathcal B_L]-\nu A|^2$ is continuous in the law for each sufficiently large fixed $L$, because the specification produces a continuous local boundary function. It decreases to zero by [ET54 (1)](tail54.md) and reverse martingale convergence on each ergodic law. Compactness and monotonicity give uniform convergence. For a time difference $A-U_0A$ the same argument works on **all** laws. This uniformity is at fixed coupling and for a fixed word. It does not extend to a sequence of growing supports by itself.

## 3. A two-slab proof of the one-step loss test

For integer $u\ge1$ test just the change in information on advancing by **one** step, even at isolated lags. To track errors restrict all observations to the links by bases in a spatial cube of side $R$, volume $V=R^3$. On any path of length $l$ the KL divergence to the periodic Perron evolution with the **actual** initial law is at most $C_\beta lR^2$ by QL221 §2 or [PL172i §2](plane172i.md). For an ordered triple of instants, the conditional information of the two outside records given the intermediate row is bounded by this same cost. Indeed apply the KL chain rule to the projection, whose reference transitions depend only on the intermediate row. Conditional divergence to any such trial dominates the conditional mutual information. All temporal links of observed steps may be retained.

### An adjacent difference with no heat error

Write $X_j$ for one such restricted spatial row, $i_{R,u}=I_\nu(X_0;X_u)$ in nats and $K_R$ for the normalized transfer. Put
$$
 L_{R,u}=V^{-1}\log\frac{K_R^u(X_1,X_{u+1})}{K_R^{u+1}(X_0,X_{u+1})}.
$$
There is a continuous affine function $\delta_u$ on Gibbs laws such that uniformly in the law
$$
 \left|E_\nu L_{R,u}-\delta_u\right|
 +\left|V^{-1}(i_{R,u}-i_{R,u+1})-\delta_u\right|
 +\left|V^{-1}I_\nu(X_1;X_{u+1}\mid X_0)-\delta_u\right|
       \le C_\beta(u+1)/R .                                      \tag{2a}
$$
Indeed QL221 (5) writes $i_{R,v}$ as $H(X_0)+E\log K_R^v(X_0,X_v)$ plus a nonnegative error at most $C_\beta vR^2$. The mean Perron logarithms cancel by stationarity. Subtract at $u,u+1$. The row entropy cancels exactly. The conditional information in (2a) differs from this subtraction by $I(X_0;X_{u+1}\mid X_1)$, within the path error. By the chain rule its analogue at $u+1$ is at most the one at $u$ plus $I(X_1;X_{u+2}\mid X_0,X_{u+1})$, again covered by that error. Hence $\delta_u\ge\delta_{u+1}\ge0$ once the limit is obtained.

Tile a much larger periodic side $s$ by $R$-cubes as in QL221 (7). In either log kernel the raw path weight changes by at most $C\beta(u+1)s^3(1/R+R/s)$ in logarithm, including all pins. Perron division obeys the same comparison by one-step order on nonnegative tests. Discarding remainder links uses constant kernel one. The bound $|L_{s,u}|\le C\beta$ follows by integrating the first step of the denominator and comparing $K_s^u(y,z)$ across $y$ by its first factor. The row integral of $K_s$ lies between $e^{\pm C\beta s^3}$ by the action bounds. Thus the spatial mean of small-cube readings approximates the large one with error $C\beta(u+1)(1/R+R/s)$, averaging offsets on the torus or using interior origins under $\nu$. Send $s\to\infty$, then $R\to\infty$. This proves (2a), continuity and affinity by uniform approximation. It also proves convergence of expectations of $L_{s,u}$ on spatially invariant torus laws converging locally to $\nu$ at the specified times.

Write $D(u)=\min_\nu\delta_u(\nu)$. With the information limits of [QL221 §3](likelihood221.md) and [NP221 (3)](pressure221.md), $\delta_u=q_u-q_{u+1}$ and
$$
 D(u)\le B(u)-B(u+1)\le B(u),\qquad B(u)=\min_\nu q_u(\nu).
$$
Use a minimizer **at $u$**. Different minimizing phases at consecutive lags would not justify equality. None of (2a) or the edge argument needs the qualitative heat input for that identification.

Sum (2a) from $\lfloor u/2\rfloor$ through $u$ at fixed $u$, send $R\to\infty$, and use monotonicity and QL221 (4). This gives
$$
 0\le D(u)\le\delta_u(\nu)\le \frac{2}{u}a_\beta(\lfloor u/2\rfloor)
       \le C\log(1+\beta)\,u^{-1-p}\qquad (u\ge8).                  \tag{2b}
$$
Here $a_\beta(l)=\limsup_R V^{-1}\log\operatorname{Tr}K_R^l$. Only the last inequality uses the working power $p>0.2151298712$ of [SH170i (2)](heat170i.md). Without it $C\beta/u$ follows from the elementary diagonal bound. The saving by one time power still permits a massless field.

### Reading a small decrease

Take the left slab $L=[0,r]$ with rows $A,B$ at its ends, and right slab $D=[r+u,2r+u]$ with starting row $C$. All are finite spatial restrictions. For $n\sim V/d^3$ translates at fixed pitch $d$ of a real continuous gauge-invariant $|F|\le1$ ending at $r$, take signs $S_i$ of conditional means $F_i$ independent given the field. Let $p_i=E[S_i\mid A,S_{<i}]$, $U_i=S_i-p_i$, and $D_i=E[U_i\mid\text{field}]$ as in [IP191](offset191.md). On the reflected right arm take **fresh independent coins**, same ordering, reflection of all tests and predictors. Denote the corresponding sign residual by $U_i'$. Local gauge averaging gives invariant versions of the predictors. Bounded measurable finite-support words follow by second-norm approximation on the finite marginal.

Writing $B_G(u)$ for the ordinary return across the extra gap $u$ of a word ending at its last face, one has
$$
 0\le\sum_i B_{D_i}(u)=\sum_i E U_i U_i'
 \le \sqrt{2n I(S;D\mid A)}.                                      \tag{3}
$$
The equality uses independent coins conditional on the field. The first sign follows from the reflected positive contraction of CU52. For the upper condition on $A,S_{<i},D$ and the fresh right coins. The latter do not change the left conditional mean. Conditional Pinsker for the binary law gives $\sum_i E|E(U_i\mid A,S_{<i},D)|^2\le2I(S;D\mid A)$ by the chain rule. Cauchy and $\sum_i E(U_i')^2\le n$ finish (3).

Now
$$
 I(S;D\mid A)\le I(L;D)-I(A;C)
 \le I(B;C)-I(A;C)+C_\beta(2r+u)R^2 .
$$
The first inequality uses the private-channel construction and inclusion of $C$ in $D$. In the second the two excess terms are $I(L;C\mid B)$ and $I(L;D\mid C)$, each bounded by the finite path comparison. Consequently
$$
 \limsup_{R\to\infty}\frac1n\sum_i B_{D_i}(u)
       \le \sqrt{2d^3\sum_{k=u}^{u+r-1}\delta_k}\le\sqrt{2d^3r\delta_u}.         \tag{4}
$$
This uses the lag $u$ itself. The first inequality follows by telescoping (2a) at the same law. There is no infinite-row Markov premise.

Suppose $g>0$ and $\min_\nu\delta_{u_j}\le e^{-2gu_j+o(u_j)}$ at unbounded lags. Choose ergodic minimizers by affine disintegration. Take a common local cluster, ergodic by §2. At fixed $E<g$, the average squared projection of the residuals at ratios in $[e^{-E},1]$ is at most $e^{u_j E}$ times (4) in upper limit, hence vanishes for fixed $r,d$. For $F$ use any fixed nonzero continuous local gauge-invariant word, centered in its law and divided by twice its uniform bound. Place it at the end of the left slab. Take $r,d$ large enough that $A$ and every earlier mark lie outside a prescribed box around the test. The reflected norm error of replacing $F_i$ by $D_i$ is bounded in square by $E p_i^2$, in turn bounded by its exterior prediction cost by conditional projection with independent coins. By §2 this is uniformly small over all the ergodic minimizers. For each exterior box first pass $R\to\infty$, then $j\to\infty$, using the triangle inequality in direct sum and convergence of fixed reflected moments of the **original** centered word. Use the open interval $(e^{-E},1]$ relative to $[0,1]$. Increase the exterior box last. Density and $E\uparrow g$ give centered norm at most $e^{-g}$ on the entire selected completion, including every earlier wait.

Equivalently for a fixed word with exterior prediction norm $e_*$ at that box, the direct-sum triangle inequality gives
$$
 \|\mathbf1_{[e^{-E},1]}(P_\nu)[F]\|\le
       e_*+e^{uE/2}(2d^3 r\,\delta_u(\nu))^{1/4}.                    \tag{4a}
$$
The prediction error has no exponential multiplier. There is a shorter route to a component if one does not need closedness in §2. Take arbitrary minimizing laws and apply (4a) to normalized time differences. Their exterior prediction tends uniformly to zero by ET54. Passing to a cluster excludes the open interval $(e^{-g},1)$ by the multiplier $1-P_\nu$. Disintegrate as in QL221 §1 and use ergodicity for simplicity.

At inverse spacing $m$ on the proposed $\beta_m\asymp\log m$ take $g=M/m$ for a common $M>0$ at every sufficiently large $m$. The spatial limit precedes unbounded lags, both at fixed cutoff. Under the stated exponential hypothesis the selected components have centered norm at most $e^{-Mt}$ over $\lceil mt\rceil$ steps for every $t>0$, including after arbitrary earlier waits. The bound passes with convergence of vacuum, centered norms and fixed positive-time pairings on a total matched system with strongly continuous time. This requires the match on the actual selected components.

## 4. An absolute lower on this loss for Wilson

Use [PS221c](matching221_gibbs.md), including its stated dependencies. At large $\beta$ set $l=\lfloor\beta^{1/8}\rfloor$, $b=\lfloor c_0 l\rfloor$ as there. For the magnetic row action take $F=(h_B-U_0^b h_B)/(C\beta)$ with the constant chosen so $|F|\le1$. In reflected orientation its spectral multiplier on the row is $1-P^b$. Its squared spectral mass at energies $(0,C_1/l]$ is at least $a=c\beta^{-2}l^{-8}$ uniformly over the laws. Indeed $S(b),S(2b)\asymp l^{-8}$ there, and the contribution at $2b$ above $C_1/l$ is at most $e^{-bC_1/l}S(b)$. Choose $C_1$ large. The zero component cancels.

For $L\ge 8b+O(1)$ one has
$$
          \nu|E(F\mid\mathcal B_L)|^2\le C\beta b^2/L .            \tag{5}
$$
Condition on the exterior of a side-$L$ box first and let $v_i$ be the conditional means of $F_i$ at $\asymp L^4$ interior space-time translates. Use Jensen, the same boundary comparison as §1 and [RG219 (1)](gradient219.md) on the torus, with coefficients $v_i$ fixed after conditioning. Telescoping the difference of length $b$ has coefficient second norm at most $b\|v\|_2$. Thus
$t\sum v_i^2\le C\beta L^3+C t^2 b^2\sum v_i^2$.
Take $t=1/(2Cb^2)$ with the latter constant. Each translated radius-$L$ box contains the conditioned box, so observing its exterior can only decrease the expected squared prediction. Average over placements by translation invariance. This proves (5).

Choose $L\asymp\beta^3 l^{10}$ with large fixed multiplier, taking the pitch and slab length both comparable to $L$ as in §3. The prediction cost is at most $a/4$, so the direct-sum squared projected mass of the residuals is at least $a/4$ in normalized counting. Equation (4) now gives, for every integer $u\ge1$,
$$
 \boxed{\quad B(u)-B(u+1)\ge\min_\nu\delta_u
          \ge c\beta^{-16}l^{-56}\exp(-C u/l).\quad}             \tag{6}
$$
Here $a^2/L^4\asymp\beta^{-16}l^{-56}$. The comparison with $B$ uses the identification stated after (2a). The lower on $D$ itself needs no heat input. The proof works with any larger $l$ for which the two comparable magnetic difference returns hold uniformly, with the same two endpoint marks. Only the exponent in $u$ is being tested. This rules out a common physical exponential upper in the test for $m=o(l)$ with $g=M/m$, but permits it at $\beta\asymp\log m$.

## 5. Controls and scope

For independent fair signs per site with one-step ratio $e^{-M/m}$, set $r=e^{-u M/m}$. Their information per site is $[(1+r)\log(1+r)+(1-r)\log(1-r)]/2$. Thus $\delta_u\sim(1-e^{-2M/m})r^2/2$ at each fixed cutoff and the centered contraction really is $e^{-M/m}$. A hidden global bit can change the unselected vacuum at zero information density. Gradients of a static bit vanish, while a spatially uniform time-dependent random sign violates (1) on spatial sums whenever its difference has positive variance. A nonconstant random field invariant under translations only in axis $a$ shows why division on $p_a=0$ fails.

For Gaussian oscillators with dispersion $2\pi|k|/s$ and the zero mode omitted, the shell $s/(20u)\le |k|\le s/(10u)$ contributes at least $c/u$ per oscillator to the first information difference. Indeed the negative derivative of $-\frac12\log(1-e^{-2t\omega})$ is $\omega/(e^{2t\omega}-1)$, uniformly at least $c/u$ on $[u,u+1]$ there. At fixed $u$ the shell count is at least $cs^3/u^3$ for large $s$. Thus the test fails by a power $c/u^4$. For a genuinely gapless product with arbitrarily rare local slow modes, use independent Bernoulli coordinates per spatial site indexed by $k\ge1$, stationary mass $2^{-k}$ and refresh ratio $e^{-1/(km)}$. Their total single-site entropy is finite. Each fixed coordinate has information $e^{-2u/(km)}/2+o(e^{-2u/(km)})$ as $u\to\infty$ by expansion around its strictly positive product law. Every coordinate's first difference is nonnegative and eventually bounds the full first difference from below at this rate with a positive prefactor. No positive common rate passes, although the product vacuum is simple by cylinder density. Equivalently the normalized centered coordinate itself has return ratio $e^{-t/(km)}$ over any $t$ further steps after every wait. None of these controls is a counterexample to the Wilson hypotheses.

The comparison with J.-R. Chazottes and F. Redig, [Relative Entropy, Gaussian Concentration and Uniqueness of Equilibrium States, §3 Theorem 1 (8), its proof after Lemma 2 and §4 Proposition 2](https://doi.org/10.3390/e24111513), uses entropy per volume against exponential moments of translates. Their separating concentration hypothesis is much stronger than (1), whose means vanish in every phase. The subset expansion above keeps the whole exponential moment on that restricted family. It does not distinguish the means of all local words. No unselected uniqueness, logarithmic-running exponential upper, matched interacting construction or independent verification is claimed.

**Decision.** Seek an exponential upper on $D(u)$ along a subsequence at each cutoff. The lower (6) survives optimizing over phases, yet allows the desired rate on logarithmic running. Test a single normalized tensor and a bounded one-link observation for this decrease. Keep [AT221](anchored221.md) for rare raw levels. [Finite controls](decrease222.py) and the [prior comparisons](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round222.md) are exploratory.
