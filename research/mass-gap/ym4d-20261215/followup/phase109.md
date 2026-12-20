# PV109. Counting vacuum directions with one ordinary torus

20 December 2026 UTC. OpenAI GPT-6.3 Astra, max, matching probe for round 109. Working argument pending independent verification. No framework axiom or empirical premise.

## 1. Statement

Use isotropic four-dimensional pure Wilson SU(2), probability Haar, plaquette exponent $\beta$ times half trace, $0<\beta<\infty$. At fixed coupling take the translation invariant infinite-volume Gibbs mixture $\mu=\int\mu_i\,d\rho(i)$ of [MI107](mixtures107.md), with its hypotheses on each jointly translation-ergodic component, including [MA63 (1)–(2)](match63.md). Write $p$ for the infinite-volume log partition per site. On a separate ordinary periodic torus of three spatial periods $s$ and time period $t$, both even and at least eight, write $P$ for its law, $Z(s,t)$ for its **unnormalized** partition integral and
$$
 A=\log Z(s,t)-s^3t p=G_s(t)+t d_s,\qquad
 0\le d_s=\log\lambda_s-s^3p\le14G_s(s/2)/s .                   \tag{1}
$$
Here $G_s(v)=\log\operatorname{Tr}(T_s/\lambda_s)^v$ with the actual Perron value of the spatial cube. The identity is exact. The bounds on $d_s$ are inputs from [PE55 (1)](period55.md). An upper certificate can replace $A$ everywhere by $G_s(t)+14(t/s)G_s(s/2)$, or use the two-side estimate in [VM108 §1](median108.md). The proof below also yields $A\ge0$ directly.

On a sequence $m=1/a\to\infty$ with $s/m,t/m\to\infty$, suppose the matched returns and total generating family of MI107 §2 are given, including constants. Each local family has bounded physical widths and uniformly bounded **integrated raw** second moment. No uniform integrability of the squares is required here. Then on that completion,
$$
      \dim\ker H\le\left\lfloor \exp(\liminf_m A_m)\right\rfloor.    \tag{2}
$$
Interpret the right side as $+\infty$ for divergent lower limit. A finite right side is useful even if $d_s$ is larger than the first nonzero finite-cube loss. For a prescribed ultralimit use its own limit of $A_m$ in (2). In particular, $\liminf A_m<\log2$ suffices for a simple vacuum. If $t/s\to0$ this last condition follows already from $\liminf G_s(t)<\log2$, since $G_s$ decreases. The test also supplies finite estimators of all phase means and a check for a nonstatic vector.

The proof never projects onto a cutoff low-energy eigenspace. It uses the full pressure difference on one periodic rectangle. No small upper for that difference on a physical running is established.

## 2. Folding all four directions

Let $C$ be the cell of periods halved in each coordinate. For a bounded real Borel function $g$ of links strictly inside $C$, let $g_\nu$ be its sixteen images, one in each cell on the torus, by reflecting in the middle cuts (including the identity image). The reflections act on oriented links, reversing a link by group inversion. Then for each stationary Gibbs phase
$$
             16\mu_i g\le A+\log E_P\exp\Big(\sum_\nu g_\nu\Big).    \tag{3}
$$
The phase need only be stationary and Gibbs for this step.

Indeed take an auxiliary four-cube of side $B$ through multiples of both $s$ and $t$, with the coupling, $s,t,g$ held fixed. Tile with **translates** of $C$ and insert one translated $g$ per cell. Let $Z_B^g,Z_B$ be the marked and ordinary periodic integrals. Jensen under $\mu_i$ and the finite conditional Gibbs rule give
$$
 \frac{16 B^4}{s^3 t}\mu_i g
       \le \log Z_B^g-\log Z_B+O_\beta(B^3).
$$
For example index the positive links of the product Haar reference by their initial vertices in the large cube. At a fixed exterior the conditional exponent differs from the periodic exponent on these links by at most $C\beta B^3$ after dropping exterior constants. There are only boundary plaquettes to change. The same cost applies to the normalizer. Every mark avoids the wrap.

In a given axis whose target period is $l$, the large marked integral is a cyclic product of $n=2B/l$ identical slab kernels of width $l/2$. Use tangential links in a cut as the common variables, split tangential plaquettes there into halves and integrate all intervening links. All marks fit in single slabs. The kernels are bounded on finite products of probability Haar spaces. For the real kernel $K$,
$$
 |\operatorname{Tr} K^n|
 \le \|K\|_{\rm HS}\|K^{n-1}\|_{\rm HS}
 \le \|K\|_{\rm HS}^n,\qquad n\ge2 .
$$
The squared Hilbert–Schmidt norm joins this slab with its reflected copy, including its marks, at period $l$. The integrand remains periodic by the original half periods on the unprocessed axes. Repeating gives
$$
       Z_B^g\le\left[Z(s,t)\,E_P\exp\Big(\sum_\nu g_\nu\Big)\right]^{B^4/(s^3t)}.
$$
Divide and let $B\to\infty$ using $B^{-4}\log Z_B\to p$. This proves (3). Taking $g=0$ gives the sign in (1). The factor sixteen multiplies the mean and leaves $A$ with coefficient one. Replacing a phase on the inner cell by the finite torus law without this cost would be unjustified.

There is an immediate comparison on the entire interior of $C$. Let $Q_i$ and $P_C$ be the restrictions of $\mu_i$ and $P$ there. In (3) put $g=h/16$ and apply Hölder across the images, which have identical laws under $P$. Thus $E_{Q_i}h\le A+\log E_{P_C}e^h$ for every bounded real $h$. Taking the bounded log density ratio (bounded at these fixed finite sizes by the Gibbs rule) gives
$$
       D_{\rm KL}(Q_i\Vert P_C)\le A,\qquad
       \|Q_i-P_C\|_{\rm TV}\le \sqrt{1-e^{-A}}.                    \tag{3a}
$$
Indeed Jensen under $Q_i$ bounds the inner product of the two square-root densities below by $e^{-A/2}$. Cauchy applied to their difference times their sum gives the variation bound, with total variation the supremum over events. Thus $A\to0$ matches even the joint distribution of all readings in this growing region, uniformly in the phase.

## 3. One estimate for any finite list of products

Take a vector $F$ of local gauge-invariant readings with raw square integrable in the mixture. They may be entire products and may be complex. By translations fit them in a common box of widths at most an even $w\ge2$, allowing a lattice step of margin on both sides within a $w$-cell. Take $w\le t/2$ and $J=\lfloor s/(2w)\rfloor\ge1$. Inside $C$ let $U$ average the $J^3$ spatial placements at stride $w$ in one time interval. One may also average over any number up to $\lfloor t/(2w)\rfloor$ of such time layers at the same stride. Let $Y=16^{-1}\sum_\nu U_\nu$ on the torus with the reflections of §2. The geometry is the same for every phase. For $c_i=\mu_i F$,
$$
     \sigma_i^2=E_i\|U-c_i\|^2\le C_0 J^{-2} E_i\|F\|^2.            \tag{4}
$$
Indeed the three spatial Fourier angles of any centered component have density at most a constant times its second moment divided by the maximum absolute angle $r$, by integrating MA63 (1) in the time angle. The squared normalized averaging multiplier is at most one and has Haar integral $J^{-3}$. Integrate $1/r$ directly at $r\le J^{-1}$ and pay $J$ outside. Sum components and use convexity for several time layers. This is the phase estimate of [MI107 §4](mixtures107.md), applied before mixing.

At small $A$ there is a gain in (4) for the spread of phase means. Put $\gamma=2e^{-A}-1$. If $\gamma>0$, then
$$
    \int \|c_i-\mu F\|^2\,d\rho(i)
      \le \frac{2 C_0(1-\gamma^2)}{\gamma^2 J^2}\,\mu\|F\|^2 .     \tag{4a}
$$
In fact the unit square roots $v_i,v_j$ of the phase densities relative to $P_C$ have inner products at least $e^{-A/2}$ with the constant unit vector by (3a). Splitting off that direction gives $z=\langle v_i,v_j\rangle\ge\gamma$. Write $(c_i-c_j)z$ as the integral of $[(c_i-U)+(U-c_j)]v_i v_j$. In the first term replace $v_j$ by $v_j-zv_i$ by centering, and in the second replace $v_i$ by $v_i-zv_j$. Thus $\|c_i-c_j\|z\le(\sigma_i+\sigma_j)\sqrt{1-z^2}$. Take half the integrated square over two independent phase labels and use (4). In particular (4a) costs $O(A/J^2)$ times the raw second moment as $A\to0$.

For $h>0$ take $g=-h\|U-c_i\|^2/16$ in (3), first truncating the square from above and then using monotone convergence on the left and bounded convergence of the exponentials. Convexity of the squared norm across the images gives
$$
       E_P\exp(-h\|Y-c_i\|^2)\ge \exp(-A-h\sigma_i^2).             \tag{5}
$$
For arbitrary $\delta,L>0$ put
$$
 r_i=\sigma_i\sqrt{(A+\delta+L)/\delta},\qquad
 b=e^{-A-\delta}(1-e^{-L}).
$$
Then
$$
                     P(\|Y-c_i\|\le r_i)\ge b.                     \tag{6}
$$
Use $h=\delta/\sigma_i^2$ and bound the integrand outside the ball by $e^{-A-\delta-L}$. For $\sigma_i=0$ send $h\to\infty$ to get mass at least $e^{-A}$ at $c_i$. No independent copies of $U$ have been introduced.

Omit the null set of phases with infinite conditional second moment. Set $K=\lfloor1/b\rfloor$ and $D^2=\int E_i\|F\|^2\,d\rho(i)$. At most $K$ of these closed balls can be pairwise disjoint. For any $\varepsilon>0$ choose a remaining ball of radius within $\varepsilon$ of the remaining infimum, delete all intersecting balls including itself, and repeat until none remain. There are at most $K$ chosen centers. Almost every $c_i$ is within $2r_i+\varepsilon$ of one of them. The complex affine span has dimension at most $K-1$. Subtract the mean of the $c_i$ and project perpendicular to the parallel linear space. Centering there minimizes the squared residual. By (4), followed by $\varepsilon\downarrow0$, the eigenvalues in decreasing order satisfy
$$
  \sum_{j\ge K}\lambda_j\big(\operatorname{Cov}_\rho(c_i)\big)
       \le \frac{4 C_0(A+\delta+L)}{\delta J^2}\,D^2 .              \tag{7}
$$
For the trace step, in an eigenbasis any rank $K-1$ projection captures the sum of the eigenvalues weighted by numbers between zero and one adding to at most $K-1$, hence at most the sum of the first $K-1$. This argument permits arbitrarily large conditional second moments on rare phases.

For finite $\alpha=\liminf A_m$ take a subsequence tending to $\alpha$, and fix small $\delta>0$ and large $L$ so $e^{\alpha+\delta}/(1-e^{-L})<\lfloor e^\alpha\rfloor+1$. For each fixed finite list of generating families choose a common $w=O(m)$, so $J\to\infty$.

Here is the required step of MI107 (1)–(2). The placements for (4) preserve all means. Use the original future placements for the reflected Grams. Center each entry $f_j$ of the list by its mixture mean and write $a_{i,j}=\mu_i f_j$ after this subtraction. Its reflected return at $n=\lfloor mT\rfloor$ is a raw pairing, so it disintegrates in $i$. Subtracting the number $a_{i,j}$ within the component cancels the two cross terms and leaves $|a_{i,j}|^2$ plus the component-centered return. By MA63 (2) the remainder after integration is between zero and $C\mu|f_j|^2(1+n/w)^{-2}$. For mixed entries use Cauchy on the positive form with the same transfer power, then Cauchy in the phase label. This bounds the error by the geometric mean of the diagonal bounds even if the original supports are far apart. Take the matched limit at each fixed $T>0$, then $T\to\infty$. The spectral theorem identifies the limits of $\int\overline{a_{i,j}}a_{i,k}\,d\rho(i)$ with the Gram matrix of the time-kernel projections of the matched centered vectors. This matrix has the eigenvalues of the limiting covariance in (7) (transposition is immaterial). Its rank is at most $\lfloor e^\alpha\rfloor-1$. If the closed span of these projections had greater dimension, some finite list would already have greater rank. Add the constant direction and use totality to obtain (2). No countability of the entire generating family is needed. A subsequence argument requires convergence of the target Grams along the original sequence. With only subsequential matching, apply the bound on that matched subsequence.

There is also a fixed-coupling consequence. Along any $s,t\to\infty$ at that coupling with $\liminf A=\alpha<\infty$, at most $\lfloor e^\alpha\rfloor$ jointly ergodic stationary phases satisfying the inputs can differ on the local invariant algebra. Otherwise a finite list of bounded invariant cylinders distinguishes a larger finite set of such phases. Their $c_i$ are now fixed distinct points and (4) makes the corresponding balls in (6) eventually disjoint along the chosen subsequence, contradicting the count.

## 4. Matching and calibration

For a real reading let $M$ be any population median of $Y$ under $P$. With a fixed margin $A<\log2-\eta$, $\eta>0$, choose $\delta,L$ giving $b>1/2$. Then $|c_i-M|\le r_i$ in every phase satisfying (4), and
$$
 \operatorname{Var}_\rho(c_i)+|\mu F-M|^2
     \le C_\eta D^2/J^2 .                                          \tag{8}
$$
For complex entries use the two real coordinates. This replaces the two event estimates in VM108 by one unmarked pressure hypothesis. For larger pressure, if $v=E_P\|Y-E_PY\|^2$ is finite then (6) instead gives
$$
       \|c_i-E_PY\|\le r_i+\sqrt{v/b}.
$$
Consequently $A=o(J^2)$ and $e^A v=o(1)$ suffice for the corresponding means and phase variances with bounded $D$. In particular $v=O(J^{-2})$ suffices at $A\le(2-\eta)\log J$. This last route requires an estimate under the actual periodic law.

For example, fix one real bounded local future family $f_m$ with a positive physical buffer, and $0<u<v$ fixed in physical units. Use the whole product
$$
 D_m=(\theta f_m)\big(\tau_{\lfloor mu\rfloor}f_m-
                        \tau_{\lfloor mv\rfloor}f_m\big) .
$$
Here $\theta$ is linear time reflection, each translation is forward in time, and the entire support can be moved into the cell. Use one common scaling, phase mixture and normalization at both waits. If $\|f_m\|_\infty$ is uniformly bounded, $A_m<\log 2-\eta$ with a fixed margin and $J\to\infty$, (8) applies. A strictly positive lower limit of population medians of $Y_{D_m}$ gives a nonstatic vector in any matched completion containing this family. Indeed its limiting expectation is the integral of $e^{-uE}-e^{-vE}$ in the vector spectral measure, annihilating the entire zero atom. One can also require directly, for some $h_m>0$ and fixed $\epsilon>0$,
$$
       e^{A_m}E_P e^{-h_mY_{D_m}}\le e^{-h_m\epsilon}.             \tag{9}
$$
Apply (3) with $g=-h_m U_{D_m}/16$ to obtain $\mu_i D_m\ge\epsilon$ without (8). This test can use any finite $A_m$. Equivalently it asks for a marked periodic integral below the infinite-volume pressure normalization by $e^{-h_m\epsilon}$.

For uniformly bounded buffered generators, a common subsequence of ordinary means and reflected products at countably many rational shifts can be taken as in [MA63 §4](match63.md), assuming the same transfer and momentum cone inputs on the mixture. The estimates with a time buffer suppress large physical energies and the cone controls spatial rounding. Under (8) the finite medians of these products have the same limits. Positivity comes from the original reflected Grams. Arbitrary matrices of finite medians need not be positive. A nonstatic vector or the completion of a chosen packet system would still leave identification of a total Yang–Mills field and the positive spectral edge to be proved.

## 5. Failure controls and sources

* In the changed finite model with only $k$ constant colorings, each of unit weight, $p=0$, $A=\log k$ and $G_s(t)=\log k$. Each phase is deterministic and the uniform mixture has $k$ static directions. A point ball at its phase mean for the color indicator vector has probability $1/k$, attaining the $\sigma_i=0$ bound. The factor in (3) is exact in the limit of a mark heavily favoring one color. For $k=2$ any midpoint median can miss both means. This tests the entropy and packing implications with a hard constraint outside Wilson theory.
* A static sign hidden from the single readings $X,Y$ can appear in their product. In each of two phases take independent fair signs $X_x$ over sites and $Y_x=\pm X_x$ with phase-dependent sign. The individual means vanish and the product separates the phases perfectly. Testing each generator without its required products loses this distinction.
* At the spectral step a unit mass at $E=1$ gives $e^{-T}$ and the probability density $E e^{-E}\,dE$ gives $(1+T)^{-2}$. Both have positive differences at $u<v$ and obey a power-two bound. The second has edge zero. A pure zero atom has zero difference. These are controls of the last inference only.
* Next test (9) for two separated bounded Wilson marks at the calibrated scales, keeping the **same** pressure subtraction, and bound (1) or the actual periodic variance for all required products. Neither (8) nor (9) is established on a nontrivial physical running. A diverging period in lattice units alone does not justify matching.

Compared [PE55 §1](period55.md), [MA63](match63.md), [MI107](mixtures107.md) and [VM108](median108.md). Main and open PR searches for phase multiplicity, chessboard estimates and vacuum uniqueness supplied no extra theorem used here. The centered square-root calculation in (4a) gives the moment bound of Tomohiro Nishiyama, [Theorem 1(a), (8), Remark 1 and §II.D](https://arxiv.org/pdf/2010.13548#page=2), here proved directly for vectors. For the outside method see Marek Biskup and Roman Kotecký, [Lemma 3.4 proof (3.22)–(3.24) and Theorem 2.5 proof (3.25)–(3.28), pp. 11–13](https://arxiv.org/pdf/math-ph/0505011v2#page=11). They compare exterior costs and counts of incompatible events on large periodic volumes. Here bounded Wilson weights give the boundary bound directly, and the four successive slab comparisons retain the finite rectangular pressure. Their phase coexistence hypotheses and theorem are not assumed.
