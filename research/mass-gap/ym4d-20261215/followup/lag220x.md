# VL220x. One-row selection and a necessary law for escape at volume time

27 December 2026 UTC. Working proofs, including obstructions. Take the stationary time limit, then a locally convergent subsequence of spatial sides $s\to\infty$, separately at each fixed $0<\beta<\infty$. Use isotropic four-dimensional SU(2) with probability Haar and action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$. Write $V=s^3$, $Y_j$ for a spatial row, $P$ for the transition conjugate by the positive Perron vector to the physical transfer divided by its Perron eigenvalue. All estimates on the unconditioned dynamics use this measure. No mass, running law or ergodicity is inferred from observations.

## 1. The path of a possible vacuum label

Use a real time-bond-even mark $H$ of [SA219p (5)](skew219p.md), bounded by one by rescaling. Put
$$
 Z_j=V^{-1}\sum_i U_i U_0^j H,\qquad X_j=f_s(Y_j)=E[Z_j\mid Y_j]
$$
with $i$ spatial and $U_0$ the time shift. This row function is gauge and spatial translation invariant. For some $C_H<\infty$, all real $t$ and integers $b\ge1$,
$$
 E e^{t(Z_j-X_j)}\le e^{C_Ht^2/V},\qquad
 E e^{t(X_b-X_0)}\le e^{C_H t^2 b/V}.                              \tag{1}
$$
Constants can change between bounds. In particular for $B\ge1$, $z\ge1$,
$$
 \Pr\{\max_{|j|\le B}|X_j-X_0|> C_H z\sqrt{B/V}\}\le C e^{-c z^2}.     \tag{2}
$$

Indeed, $Z_{j-1}$ and $Z_j$ are conditionally independent with equal conditional law given $Y_j$ by the transfer factorization, including normal links, and reflection. Conditional Jensen compares the first expectation with that for $Z_j-Z_{j-1}$. Apply SA219p (6) with coefficients $-t/V$. For $Z_b-Z_0$ telescope the same insertions at $b$ time positions. In detail, first close at a time period $T>2b+4$. Split the starting times by parity and each layer by a fixed coloring of spatial translates with disjoint enlarged supports within color. Two-step intervals in one color have disjoint step interiors or coincide. The proof of (6) applies unchanged to the whole color. The positive linear factors for small coefficients insert products of $I+a(R-R^*)$ between full transfers, of norm at most $\exp(C_H\sum a^2)$ by skew adjointness. Pay for larger coefficients by boundedness. Use Schatten Hölder on the physical trace with the **actual** $T$ transfers, then ordinary Hölder over colors. The exponent costs $C_H bV(t/V)^2$. Pass to stationary time at fixed $b,s$ and combine with both endpoint estimates by Hölder. There is no upper cutoff on $b$ after this limit.

For (2) enlarge $B$ to the next power $M$ of two. At dyadic level $k=0,\ldots,\log_2 M$ bound each increment of length $M2^{-k}$ on each half by $D z\sqrt{(k+1)M2^{-k}/V}$. The total probability of failures is at most $\sum_k 2^{k+2}\exp[-c_H D^2 z^2(k+1)]$, by (1), with $D$ sufficiently large. Every integer time is reached by concatenating at most one such interval at each level. Sum the bounds.

A check on the maximal second moment uses only reversibility and positivity. Set $g=(I+P)^{-1} f_s$ and subtract the backward difference $g(Y_{j-1})-Pg(Y_j)$ from the forward difference $g(Y_j)-Pg(Y_{j-1})$. The result is $X_j-X_{j-1}$. Each martingale in its own order on $[0,B]$ has terminal second moment
$$
 B\langle g,(I-P^2)g\rangle
 = B\langle f_s,(I-P)(I+P)^{-1}f_s\rangle
 \le \tfrac12 B E|X_1-X_0|^2 .
$$
A backward sum over a prefix is the total minus a backward partial sum. The maximal second moment bound now follows by the martingale maximal inequality in both directions. This argument alone does not give the one-step tails needed below.

### What these coordinates see

In the limiting raw local law $\mathbb P$, let $\mathcal I$ denote the joint translation-invariant sigma field on gauge-invariant observations. For every fixed finite list of marks the vector $X_0$ converges in law **jointly with local observations** to the vector of $E_{\mathbb P}[H\mid\mathcal I]$. Indeed replace each $X_0$ by $Z_0$ by (1). For a spatial cube average $Z_{0,N}$ over $N^3$ sites, spatial stationarity gives
$$
 E|Z_{0,N}-Z_0|^2=E|Z_{0,N}|^2-E|Z_0|^2.
$$
The second term converges by [VC220x (1)](critic220x.md). For the first take the spatial limit at fixed $N$, then $N\to\infty$ by the mean ergodic theorem and common invariance [NZ218 §2](neutral218.md). This proves the assertion by bounded approximation. Using just weak convergence on each fixed window without VC220x would miss the counterexample at the first spatial frequency there.

A countable collection of these coordinates generates $\mathcal I$ modulo null sets. For a countable dense set of real local continuous gauge-invariant words $W$, take the time analogues of the last-bond approximants in SA219p (12) with errors tending to zero. Averaging in time gives squared residual at most $\eta^2+C_{W,H}/N$, so the conditional means are approximated by contraction. The bond-odd part $H^-$ has zero time-invariant projection. Indeed at integer $j\ge1$ its raw correlation is
$-\langle f^-,P^{j-1} f^-\rangle\le0$ at finite side, where $f^-=E[H^-\mid Y_0]$. This follows by reflecting the first insertion at its ending row. Pass to the local limit and average to obtain zero. The remaining even parts provide the claimed list. All products of local words are included by density. Thus distinct ergodic components of this law can be separated up to null sets by these row tests.

## 2. Can every threshold escape in $O(V)$ steps?

Write $\nu$ for the limiting law of one $X_0$ and take $[a,d]$ strictly inside the convex hull of its support, $a<d$. Suppose that along some subsequence, for integers $1\le b_s\le K V$ and $\epsilon>0$ independent of $s$,
$$
 \inf_{a\le t\le d} \Pr\{X_0\le t<X_{b_s}\}\ge\epsilon .                \tag{3}
$$
A fixed-positive-mass escape lower for all invariant row events suffices, since the probabilities on both sides are bounded below uniformly by weak convergence, and one can take the smaller side using stationarity.

Then there exists a measure $\eta=h\,\nu$ such that
$$
 \int e^{c_H h}d\nu\le C,\qquad
 dx\ll\eta\ \text{on }(a,d),\qquad
 \int_a^d \frac{dx}{d\eta_{\rm ac}/dx}\le \frac{K}{4\epsilon^2}.         \tag{4}
$$
Here $dx$ is Lebesgue measure and a vanishing denominator is assigned infinity. In particular a purely singular limiting label, even with dense support, cannot satisfy (3).

**Proof.** Put $h_s(X_0)=V E[(X_1-X_0)^2\mid X_0]$. Chernoff in (1), integration and conditional Jensen give the first bound in (4) uniformly for $h_s$. Pass to a joint weak cluster of $(X_0,h_s(X_0))$ and let $h$ be the conditional mean of its second coordinate. Fatou for truncated continuous exponentials and Jensen preserve the bound. For smooth $g$ on $[-1,1]$,
$$
     V E|g(X_1)-g(X_0)|^2\ \longrightarrow\ \int |g'|^2 d\eta .         \tag{5}
$$
Indeed $V E|X_1-X_0|^3=O_H(V^{-1/2})$ by (1), and the first moments of $h_s$ are uniformly integrable.

For a smooth nonnegative $\phi$ supported in $(a,d)$ take $g'=\phi$. Integrating (3) in both directions and using the spectral inequality $1-x^b\le b(1-x)$ gives
$$
  2\epsilon\int \phi\,dx
  \le E|g(X_{b_s})-g(X_0)|
  \le (b_s E|g(X_1)-g(X_0)|^2)^{1/2}.
$$
Pass to (5). Uniform approximation of absolute values gives a bounded integral functional on the dense compactly supported smooth tests of $L^2((a,d),\eta)$. Riesz representation gives $dx=w\,d\eta$ there, with $\int w^2 d\eta\le K/(4\epsilon^2)$. On the singular part $w$ is zero and on the absolutely continuous part it is the reciprocal density, proving (4).

Consequently for any interval $J\subset(a,d)$,
$$
 |J|^2\le K\eta(J)/(4\epsilon^2)
       \le C_{H,K,\epsilon}\nu(J)\log(e/\nu(J)).                      \tag{6}
$$
The last bound follows by Jensen on $J$, with zero interpreted by continuity. This excludes even a purely continuous passage through an interior point with density bounded above by $C|x-x_*|^\alpha$, $\alpha>1$, and no singular part near it. No exclusion is claimed for arbitrary mixtures of singular and continuous laws.

If any one coordinate fails these necessary conditions on some interior interval for **all** finite constants, then along the given local limit
$$
              V(1-\lambda_{0,2}(P))\longrightarrow0 .                  \tag{7}
$$
Here $\lambda_{0,2}$ is the centered norm on spatially invariant rows. Otherwise some subsequence has $1-\lambda_{0,2}\ge c/V$, and at $b_s=V$ the crossing of every threshold is at least $(1-e^{-c})$ times the product of its two masses by spectral calculus. This contradicts (4) or (6). When the law has a gap in its support, one can also take a single smooth step supported in derivative inside the gap. Its variance stays positive and (5) gives loss $o(1/V)$ on this explicit row direction, by the same argument on every subsequence. These implications do **not** establish that a nonconstant label exists for Wilson.

## 3. Every measure in the support of the decomposition is selectable

Let $\rho$ be the law of the joint ergodic component $\xi$ of $\mathbb P$, as a probability measure on the compact metrizable space of probability laws with its local weak topology. Equivalently use the compact quotient by gauge rotations, with continuous gauge-invariant cylinder tests. Set $S=\operatorname{supp}\rho$. The following statements concern this particular limiting ensemble. They do not assert that all Wilson Gibbs states belong to $S$.

**Claim.** Every $\xi\in S$ has site and bond reflection positivity on every axis, is ergodic along each axis on the gauge-invariant space and has a simple time vacuum. For any chosen $\xi\in S$, integers $B_s=o(V)$ and any prescribed $R_s\to\infty$, there are gauge- and spatially translation-invariant single-row events $A_s$ with $p_s=\Pr(Y_0\in A_s)\ge 1/R_s$ eventually and
$$
 \Pr\{\exists\, |j|\le B_s:\mathbf1_{A_s}(Y_j)\ne\mathbf1_{A_s}(Y_0)\}
      =o(p_s),\qquad
 \mathcal L(\,\cdot\mid Y_j\in A_s)\longrightarrow\xi
 \quad\text{uniformly for } |j|\le B_s.                              \tag{8}
$$
Convergence holds in total variation on each fixed finite window, hence on some slowly increasing windows. There is no prespecified rate for the window growth or convergence to $\xi$.

Three details are needed. Ergodicity by itself need not be closed under weak limits. Reflection positivity of a mixture by itself does not establish positivity of its components. Conditioning on an arbitrary translation-invariant row event may be very expensive.

### Bounds on all of $S$

First take any site or bond reflection $\theta$ on a coordinate axis. For a real cylinder $W$ the odd difference $D=W-\theta W$ has nonpositive correlation with a sufficiently remote forward axial translate. Indeed reflection in the midplane turns one into the negative of the other, and the supports are separated by the plane. Reflection positivity holds in $\mathbb P$ by taking even torus periods in time and using the ordinary positive transfer on each axis. For odd spatial periods the opposite closure gives either a common row or an extra positive transfer in the reflected trace, so the inequality still holds on fixed half-space tests. More explicitly in axial gauge cut the two reflected slabs at the reflection plane and the opposite plane. The numerator is a trace of $B^* T^{e} B T^{e'}$ on the gauge-invariant rows, with $e,e'\in\{0,1\}$ for site or bond cuts (or include additional empty powers). Gauge-invariant half-space marks lie off any bisected bond. This trace is a squared Hilbert–Schmidt norm. Taking limits preserves the inequality.

Averaging the odd correlation shows the joint invariant projection of $D$ vanishes. Since the reflection preserves the invariant subspace, it fixes its elements pointwise by density and commutation with projection. Approximate an invariant event $E$ in first norm by $[0,1]$-valued continuous cylinders $L$ translated into the positive half. Then $L\theta L\to\mathbf1_E$ in first norm. Reflection positivity on $LF$ gives nonnegative reflected quadratic forms for $F$ after multiplication by $\mathbf1_E$. Reflection symmetry follows as well. Disintegrate over arbitrary $E$, then use continuity of each fixed local inequality to extend to $S$. Translation invariance extends in the same way.

Second, the skew estimate SA219p (6) holds in **every** $\xi\in S$ with the original constant, even for any finite spacetime array. In the unselected law this extension follows by exactly the coloring and trace proof of (1), using the chosen normal and coloring tangential conflicts in all three other coordinates. For $F=\sum_i a_i J_i$ with distinct spacetime locations, take $N$ widely separated spatial translates of $F$. The log moment of their sum costs at most $C_H N\sum_i a_i^2$. Average their locations independently over a large cube. Coincident coefficient supports affect a vanishing fraction at fixed $N$ and cost a bounded amount there. The spatial mean ergodic theorem in $\mathbb P$, with spatial invariants joint by NZ218 §2, now gives
$$
     \int [\xi(e^F)]^N\,d\rho(\xi)\le e^{C_H N\sum_i a_i^2}.
$$
Send $N\to\infty$ and use continuity. The powers here are powers of a conditional integral, obtained by averaging locations, with no independence assertion on field values.

Third, the relative kernel replacement bounds of NZ218 (2) apply to expectations in every $\xi\in S$. For any fixed one-slab replacement, its simultaneous two-word version at sufficiently distant tangential translates, or a product of two disjoint normal slab replacements, test in $\mathbb P$ against a nonnegative continuous cylinder translated outside all the slabs along the normal. The pointwise kernel errors bound the resulting absolute error by the stated bound times the mean of the test. Indeed the exterior kernel is nonnegative, first on ordinary finite tori and then in the limit. The same proof for a product of residuals on disjoint slabs gives the product of their relative errors. Approximate $\mathbf1_E$ as above by such translated cylinders, disintegrate and pass by continuity to $S$. The constants are uniform over $S$, including for the directional-average bound SA219p (12). No conditional finite-row Markov hypothesis has been imposed.

### Closure of ergodicity

For a fixed continuous gauge-invariant word $W$ let $\mu_{\xi,W}$ be its centered **spatial** spectral measure in $\xi$. Uniformly over $S$,
$$
 \lim_{z\downarrow0}\ \sup_{\xi\in S}
 \mu_{\xi,W}\{0<|p|_\infty\le z\}=0 .                                \tag{9}
$$
For each exact bond mark $H$ in a spatial normal $a$, of parity $\sigma$, differentiation of the inherited skew bound at zero and testing trigonometric polynomials give
$|1-\sigma e^{ip_a}|^2 d\mu_{\xi,H}\le C_H\,dp$
with normalized Haar measure $dp$. To see the measure domination use arbitrary finite spatial coefficient lists, separate real and imaginary parts, then approximate the square root of any nonnegative continuous weight. On the portion where $|p_a|=|p|_\infty$ and $0<|p|_\infty\le z\le1$, division and integration cost $O_H(z)$ in three spatial dimensions. For $W$ use a different last-bond approximation in each normal to error $\eta$, split each mark into its two parities and apply the directional-average estimate as in VC220x §1. The averaging multiplier has modulus at least $1/2$ on the small cube when $Nz\le1$. Choose $N$ after the approximants to bound the residual squared norm by $2\eta^2$ before division, then let $z\downarrow0$ and $\eta\downarrow0$. This proves (9).

For $\rho$-almost every component the centered atom at zero vanishes. Indeed the squared spatial averages of $W-\xi(W)$ tend to zero in the joint integral by mean ergodicity in $\mathbb P$ and common invariance. Their squared norms in each component converge by the same theorem there. Use a countable dense collection. By (9) the atom is continuous on $S$, as it is uniformly approximated by integrating continuous cutoffs near zero and spatial spectral measures depend weakly continuously on $\xi$. Thus **every** member of $S$ is spatially ergodic.

To check each single axis $i$, let $Q_i$ project onto invariants of $U_i$ in $\xi$. For any other axial normal $a$, average $J=H-U_a H^*$ along $i$. Its mean is zero and the second moment is $O_H(1/N)$ by the inherited skew bound. Using both $H$ and $H^*$ shows
$U_a^2 Q_i H=Q_i H$.
For a polynomial word $W$ take a last-bond approximation $H$ on $l+1$ normal steps as in NZ218 (2). Fix an **even** $k>l+1$, independent of the accuracy. The simultaneous replacement for two distant $i$-translates, followed by averaging, gives
$$
 \big|\|Q_i W\|^2-\|Q_i H\|^2\big|\le\eta .
$$
Indeed the simultaneous kernel on the last bond is the product of the two local kernel ratios on disjoint enlarged supports, and the nearby fraction vanishes at each fixed accuracy. For the same pairing shifted by $k$ steps in $a$, the two slabs have disjoint bond interiors. Replacing each with its own relative error gives
$$
 |\langle Q_i W,U_a^k Q_i W\rangle-\langle Q_i H,U_a^k Q_i H\rangle|
 \le 2\eta\|W\|_\infty+\eta^2 .
$$
Thus $U_a^k Q_i W=Q_i W$ after sending $\eta\to0$, and the same holds for $k+2$. There is no eigenvalue $-1$ for $U_a$. For any local word the autocorrelation at large axial lag is a matrix element of powers of the axial reflected transfer, a positive contraction by site and bond positivity. In detail, choose a site reflection and place the reflected first word and the second word in its future by fixed shifts, leaving the variable empty lag between. Translation in the reflected norm is contractive by Cauchy–Schwarz iterated on doubled lags and bounded raw norms, and nonnegative by the bond form. These matrix elements converge by the spectral theorem, so alternating Cesàro averages vanish. Density excludes the $-1$ projection. Consequently $Q_i W$ is invariant under every $U_a$. Spatial ergodicity makes it constant. This applies in particular to time. Raw time averages tending to constants imply simplicity on the whole reflected completion by contraction of raw to reflected norm and density.

### Constructing the event

Each $\xi\in S$ is determined by its list $\xi(H)$ in §1. In fact the uniform single-word replacement estimates approximate $\xi(W)$ by expectations of last-bond marks with the same accuracy throughout $S$, and reflection kills the odd parts. Thus the coordinate map is a continuous injection of a compact set into the countable cube, with continuous inverse on its image.

Choose successively smaller open boxes around the target values in the first $k$ coordinates, with maximal radius tending to zero and all endpoints having zero mass for the marginal coordinate laws. Each box has positive probability because the target law lies in the support. For fixed $k$ test this box on the $k$ row coordinates in finite volume. By joint convergence in §1 the event probability converges to the box probability and the conditional local law at row zero tends weakly to the corresponding mixture. Replace $B_s$ by $\max(B_s,\lceil\sqrt V\rceil)$ if necessary. At fixed $k$ the probability that membership ever changes over this entire horizon tends to zero by (2) and the continuity boundaries. For each $k$ choose all sufficiently large sides so this error is at most $p_s/k$, $p_s\ge1/R_s$ and the first $k$ bounded local tests in a dense sequence approximate the conditional mixture to $1/k$. Increase $k$ sufficiently slowly. These mixtures tend weakly to $\xi$ by the continuous inverse, and the membership error permits moving the event anywhere in the stated range at cost $o(1)$ in conditional first norm.

For total variation move the event to the far end of the enlarged horizon. On any fixed finite set of links and all large sides, conditioning there changes only the mixture of exterior boundary data for the ordinary Wilson specification in that set. This specification follows by canceling all factors not meeting the set, first in finite periods and then in stationary time by testing fixed cylinders. At fixed $\beta$ the densities on this set relative to product Haar form a uniformly bounded equicontinuous family, since the boundary variables lie in a compact space and the conditional normalizer is strictly positive continuous. Mixtures retain these bounds. The conditional laws are gauge invariant, so weak convergence on all continuous tests follows by local gauge averaging. Compactness in the uniform norm gives convergence of the finite marginal densities, hence total variation. The earlier membership comparison transfers this back to all rows in (8). A final diagonal argument gives slowly growing windows.

### Beyond volume time for separated parts

Any nonempty proper relatively open and closed part $C$ of $S$ gives (7) even if the support of every individual coordinate is an interval. Indeed the two compact sets of coordinate lists can be separated by projections onto a common finite initial segment. Otherwise a limiting pair agrees in every coordinate. Take a smooth $g$ of those coordinates equal to one on a neighborhood of the first compact image and zero near the second, with $0\le g\le1$, and put $D_j=g((X_j(H))_H)$. Then
$$
 \operatorname{Var}D_0\longrightarrow \rho(C)(1-\rho(C))>0,\qquad
                 V E|D_1-D_0|^2\longrightarrow0 .                     \tag{10}
$$
For the second limit the gradient at the initial point tends to zero in probability. The scaled squared norm of the coordinate increment is uniformly integrable by (1), and the Taylor remainder costs $O(1/V)$ in scaled second moment. Hence (10) and the variational principle give (7). In particular $\liminf_s \operatorname{Tr}\Pi K^{\lceil K_0V\rceil}\ge2$ for each fixed $K_0>0$, where $\Pi$ averages space translations and $K$ is the Perron-normalized transfer.

For $A_s=\{D_0>1/2\}$ the maximal second moment argument of §1 now shows that membership is unchanged with probability tending to one over some horizons $B_s/V\to\infty$. Choose this ratio sufficiently slowly given (10) and use that $D_0$ converges in law to a bit. If $S$ has a base of relatively open and closed sets (in particular if $S$ is finite), take successively smaller such neighborhoods of the target. The construction of (8) works for a **suitably slow supervolume horizon** by diagonalizing those estimates with $k$ and using the cut $g>1/2$ for each neighborhood. Neither (10) nor this construction gives a specified rate above $V$.

## 4. What this changes for the gap

Suppose at the same cutoff the row information satisfies
$$
       1+I(Y_0;Y_u)\le s^{\delta+o(1)},\qquad
       2u\sim C\log s,\quad C>0,\quad 0\le\delta<3.                  \tag{11}
$$
As in SA219p (7), $1+\log[V\operatorname{Tr}(\Pi K^{2u})]$ suffices as an upper. **Every** selected $\xi\in S$ has
$$
       \|P_\xi|_{\Omega_\xi^\perp}\|\le e^{-(3-\delta)/C} .            \tag{12}
$$
Here $P_\xi$ denotes positive time translation on the full reflected local completion in $\xi$. There is no assumed row Markov property of the limiting phase.

Indeed SA219p §3, up through its time-normal argument, excludes the open spectral interval $(e^{-(3-\delta)/C},1)$ for the unselected reflected law. In brief, the skew array log moment against a fixed second array costs $O(t^2V)$ and the joint law pays at most the information in (11). Optimizing bounds the return at $u$ of each skew mark by $O(\sqrt{(1+I)/V})$. Multiplication by $e^{uE}$ still gives a vanishing bound for $E<(3-\delta)/C$. The multipliers $1\pm P$ and last-bond approximation remove the skew restriction away from 1, before taking closure. For each continuous local future word, its **uncentered** spectral measure integrates from the measures in the components. All moments agree by the reflected pairings, and the measures are positive on $[0,1]$ with uniformly bounded mass. Integrals against continuous weights are continuous on $S$ by polynomial approximation. For each nonnegative weight supported in this open interval the integral therefore vanishes at every point of $S$. Use §3 for the remaining eigenvalue at 1 and density to obtain (12). No conditioning loss is incurred in (11), which is tested in the original stationary law.

In the volume-first order at inverse spacing $m$, choose any such support phase at each cutoff. At $\beta_m\asymp\log m$, assume (11) with $2u\sim C_*m\log(s/m)$ and common $\delta<3,C_*>0$. On a **total nontrivial match** of these phases with convergence of centered norms, vacuum and positive-time pairings and strongly continuous time, the physical lower edge is at least $(3-\delta)/C_*$. Indeed (12) iterated through $\lceil mt\rceil$ bounds the norm on the entire centered space by the factor $e^{-t(3-\delta)/C_*}$, also on vectors after arbitrary earlier waits. Pass fixed pairings to the limit and take closure. The strictly positive bound excludes an additional invariant vector on that match. Choosing phases may change rotation properties and matching. Those inputs must be proved for the actual choice.

This removes late escape for **selected** phases supported by the given sequence. It does not prove an unselected unique phase, identify an interacting continuum theory or prove (11). Compare the different admitted thermal phases in [TP202](phase202.md) and the unselected result in VC220x. Fixed-cutoff simplicity alone can be lost on refinement.

## 5. Controls and decision

* The extra power of (1) matters. The fair two-state example of VC220x with ratio $1-1/V$ has jump probability $1/(2V)$, so its volume-scaled squared jump has no uniform positive exponential moment. With flip probability $e^{-V}/2$, the unit bit instead satisfies (1) for increments, since a nonzero displacement at lag $b$ costs at most $b e^{-V}/2$, giving a tail $C\exp(-c V x^2/b)$ for $0<x\le1$ (use $b\le e^{V/2}$ or the trivial bound). Symmetry and the even moment series give the corresponding log moment. Its volume-time flux tends to zero.
* On a uniform circle let the angle increment be a real centered normal of variance $1/V$, reduced modulo $2\pi$. The cosine increment over $b$ steps is dominated in modulus by a normal absolute value of variance parameter $b/V$ and is symmetric by reversibility, giving (1) by the even series. The nonconstant eigenvalues are $e^{-j^2/(2V)}$ for integers $j\ne0$. Thus at time $V$ every threshold of mass in $[r,1/2]$ has conditional exit at least $(1-e^{-1/2})/2$, although the limiting angle is static. Its cosine law has the arcsine density. One cannot conclude simplicity from volume-time escape and (1) alone.
* For independent site resets with one-step ratio $e^{-M/m}$, $M>0$, the centered norm over $\lceil mt\rceil$ is at most $e^{-Mt}$ and log heat at $2u$ is $V\log(1+e^{-2uM/m})$. For the massless Bose control in SA219p §5, the log neutral heat is at least $c(L/\log L)^3$ with $L=s/m$ even after removing the zero oscillator, using the independent opposite-momentum occupation pairs. In the independent real oscillator row law the information itself fails (11) too. Each real Gaussian coordinate with ratio $\lambda=e^{-u\omega/m}$ contributes $-\tfrac12\log(1-\lambda^2)$ by the bivariate density, bounded below by a constant on the same low-frequency cube. No conclusion is drawn from a finite set of probes.
* Conditioning one independent history on (8) costs an expected $1/p_s$ ordinary independent trials, at most $R_s$ eventually. For $n$ independent selected histories the expected total is $n/p_s$ if rejections are separate. Replacing all endpoint events at once costs at most $n$ times the relative mismatch in (8). Fixed $n$ or sufficiently slow diagonal growth is allowed. Neither arbitrary polynomial growth nor common sampling of one phase label across independent copies is justified by this estimate. See also the independent open-interval tests in [two positive boundaries](tensor220x.md).

**Decision.** Continue the early-information or signed-return upper in the unselected cylinder. It now suffices for the edge in all supported phases, with a construction of the selection itself. A separated phase label would force much slower finite-volume dynamics by (10), so test the actual invariant transfer at $V$ as an independent way to exclude separated parts. A continuum of labels like the circle still requires the subvolume tests or additional structure. Preserve both possibilities. [Finite checks](lag220x.py) test the maximal decomposition, integrated flux and controls. No independent or formal verification is claimed.
