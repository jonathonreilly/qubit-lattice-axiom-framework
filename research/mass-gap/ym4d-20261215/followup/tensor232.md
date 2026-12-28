# BT232. Balanced signs at two Wilson lags with a common list of pins

28 December 2026 UTC. Working argument on the supplied four-dimensional isotropic pure SU(2) Wilson law. At fixed physical box size the logarithms of both the copy count and the number of independent measurements **including selection of the sign rule** can be made $o(m^3)$ at inverse spacing $m$. This uses [AD164i (1)](adaptive164i.md) as an input. Measurements here assume exact draws and finite pinned integrals. No upper on the sought physical correlation, interacting construction, empirical input or independent verification.

## 1. Keeping one copy of the signed difference in every slot

For two symmetric pair laws with common one-end law $\pi$, write $A,B$ for the conditional expectation operators on real $L^2(\pi)$ and $\Pi$ for averaging. Assume
$$
              0\le B\le A\le I,\qquad D=A-B,\qquad d=\|D\|.
$$
The order is quadratic. Take the density of the first pair against $\pi^2$ to be at most $M\ge1$. For simplicity use finite alphabets initially.

For each of $N$ independent slots, draw a first-law pair with probability $1/2$ and two unrelated $\pi$ samples otherwise. Use the analogous experiment with the second law in place of the first. Never show the choice bits to either observer. Thus the two joint operators are $[(A+\Pi)/2]^{\otimes N}$ and $[(B+\Pi)/2]^{\otimes N}$. For their difference $\Delta$,
$$
                   0\le\Delta\le(d/2) I,\qquad \|\Delta\|=d/2 .       \tag{1}
$$
Decompose by the subset of coordinates carrying centered factors, putting constants elsewhere. On a subset of size $j>0$ the difference is $2^{-j}(A_0^{\otimes j}-B_0^{\otimes j})$, subscripts denoting centered restriction. Telescope by replacing one factor at a time. Each term before scaling is a tensor product of positive operators with one $D$ and other contractions, hence positive of norm at most $d$. Use $j2^{-j}\le1/2$, vanishing on constants and equality on the singleton spaces. No commuting or simultaneous diagonalization assumption enters.

Fix $0<\tau\le1$ and take the least **even** $N\ge M/\tau$. Use the same real list of scores $v$ at both ends and in both experiments. Split the slots into two equal lists. Only the unordered records within each list need be shown. Write
$$
  S_v=N^{-1/2}\left(\sum_{i\le N/2}v(Z_i)-\sum_{i>N/2}v(Z_i)\right),
  \qquad F_v=\operatorname{sgn}(S_v).
$$
Use independent fair coins at ties, so the conditional mean at zero is zero. Each end is exactly balanced by list exchange. Let $T$ be the supremum of the first bit product mean minus the second, over these tests. Then
$$
                      (d-\tau)/16\le T\le d/2 .                      \tag{2}
$$
The upper follows from (1) on the conditional means. For $d\ge\tau$ take a centered real unit eigenvector $f$ for $d$. Since $d|f\rangle\langle f|\le D\le A$, testing any indicator gives
$$
               d\left|\int_E f\,d\pi\right|^2\le M\pi(E)^2,
                  \qquad \|f\|_\infty^2\le M/d\le N .
$$
The second statement uses the two signed level sets. The normalized sum $S_f$ is a unit eigenvector of $\Delta$ with eigenvalue $d/2$. By independence at one end,
$$
            E S_f^4=3(1-1/N)+E f^4/N\le4,\qquad E|S_f|\ge1/2
$$
by interpolation between first and fourth norms. Whenever $\|v-f\|_2\le1/16$, the equal list sizes cancel the bias and give $E|S_v-S_f|\le1/16$. Consequently
$$
    E[F_v S_f]\ge E|S_f|-2 E|S_v-S_f|\ge3/8 .
$$
By positivity on the orthogonal complement of $S_f$ the difference of bit product means is at least $(d/2)(3/8)^2\ge d/16$. For $d<\tau$ use positivity. The same proof works for compact $D$ on a general probability space. The density bound applies to $A$ alone.

## 2. The actual collar and the price of a slot

Use [SH229 §§2–3](shell229.md), [MD230 §2](middle230.md) and [RA231 §§1–4](rare231.md), including their same-law assumptions and the unselected volume-first limit. At each $m$ the starting finite-side measure uses probability Haar, cost $\beta(1-\operatorname{Tr}U_p/2)$, both spatial halves, integration over time links and the physical transfer divided by its own Perron root. Equivalently the stationary transition on an open $h$-step interval uses the factor $\psi(y)/(\lambda_0^h\psi(x))$ for its positive Perron vector and root. A product of genuine intervals pays the product of their own factors. The unrelated pairs are separately normalized marginal draws. No time length is attached to (1).

At each fixed integer $K\ge3$ set
$$
     r_0=\lceil Km\rceil,\qquad n=2\lceil K^2m/2\rceil,\qquad
     \beta=\beta_m\asymp\log m .
$$
Surround the two reflected radius-$r_0$ cubes, at near-face gap $n$ or $2n$, with the RA231 collars of fixed sufficiently large half-width $a$ and middle radius $r_0+b_0+a+2$. Reflect all choices. Take $Z$ to be the rounded successful adjoints or one failure symbol. The bit and rounding are computed on the actual fields. Keep **all** failures. The outer radius is $r=r_0+b_0+2a+2$. Choose the width and precision of RA231 so its relative error $\eta$ tends to zero, for instance $\eta=O_K(m^{-2})$.

Take $A$ from the lag-$n$ pair of $Z$ records. For the centered test take $B=\Pi$, for the positive-energy test take $B$ from the lag-$2n$ pair. The actual common marginal is $\pi$. The quadratic order follows by reflection positivity and positive time transfer on the enlarged cubes. The two actual gaps between their nearer faces are $n-2(r-r_0)$ and $2n-2(r-r_0)$. Local gauge averaging contracts the raw norm and preserves pairings with the remote record, even if rounding itself breaks gauge symmetry.

Let $U$ denote all tangential pin links at radius $R=2r$ about the first center. For large $m$ the second record lies outside. Write $p_u(z)$ for the probability of $Z=z$ in the **finite** Wilson filling inside those pins. Wilson separation gives $\pi(z)=E p_U(z)$ and the same conditional law independent of the second end given $U$. By AD164i (1), with the second inner event the whole space, then averaging the comparison pin,
$$
       h_u(z)=p_u(z)/\pi(z)\le M,\qquad
       M=\exp\{C_\epsilon\beta^\epsilon(r^3/\sqrt\beta+\beta)\}.    \tag{3}
$$
Omit null symbols, which have zero filling probability for every pin by positivity. Thus the density of either genuine pair is bounded by $M$. Without AD164i a crude $\exp(C\beta R^3)$ follows by changing the outer pins and counting affected faces before and after normalization. Only (3) gives the stated saving here. For fixed $0<\epsilon<1/2$, $\tau=1/m$ gives $\log N=o(m^3)$.

## 3. Testing a finite family without knowing the marginal

The unrestricted list of scores in (2) can be replaced by a finite family using the **same** outside pins for both lags. This matters because the rounded alphabet itself may have $\exp(O_K(m^3\log m))$ symbols. Let $W$ be the remote record and for the lower-bound proof only put
$$
   g(u)=E_A[f(W)\mid U=u]-E_B[f(W)\mid U=u].
$$
Here the subscripts use the genuine pairs before the half replacement, with an independent second end when $B=\Pi$. The law of $U$ is common, so $\|g\|_2\le2$ and $|g|\le2\sqrt N$. Separation and $Df=df$ give
$$
                    f(z)= E[(g(U)/d)h_U(z)] .
$$
Test scores of the form
$$
   v(z)=\operatorname{clip}_{[-\sqrt N,\sqrt N]}
        \frac{\sum_{i=1}^L c_i p_{u_i}(z)}{\sum_{i=1}^L p_{u_i}(z)} . \tag{4}
$$
Use zero on a zero denominator. One can take
$$
                 L=\lceil 2^{18} M(\tau^{-2}+\log(2N))\rceil .
$$
To see existence take iid $u_i$ from the true $U$ law and $c_i=g(u_i)/d$. Write $b(z)$ for the sample mean of $h_{u_i}(z)$ and $s(z)$ for that of $c_i h_{u_i}(z)$. Since $\int h_u^2\,d\pi\le M$ and $0\le h_u\le M$,
$$
  E\|s-f\|_2^2\le4M/(L\tau^2),\qquad
  E\|f(b-1)\|_2^2\le M/L .
$$
Where $b\ge1/2$ the squared error after clipping is at most $8(|s-f|^2+|f(b-1)|^2)$. At each $z$, $P(b<1/2)\le e^{-L/(8M)}$ by applying exponential Markov to $\exp(-Lb/M)$ and the chord $e^{-x}\le1-(1-e^{-1})x$ for $0\le x\le1$. On this set the squared loss costs at most $4N$. The expected squared error is therefore at most
$$
                   40M/(L\tau^2)+4N e^{-L/(8M)}<1/64^2 .
$$
Fix a resulting list. Round the coefficients in $[-2\sqrt N/\tau,2\sqrt N/\tau]$ to error at most $1/64$. Round every pin link to chord precision $c_0\tau/(\sqrt N\beta R^3)$ for sufficiently small absolute $c_0$. A change by $\delta$ in each pin changes every positive $p_u(z)$ by factors $\exp(\pm C\beta R^3\delta)$ by the chord triangle inequality on the incident faces, including its normalizer. Normalized weights in (4) pay this twice. Thus the rounded weighted average moves by at most $1/64$ from each rounding step, using the coefficient bound for the pin step. Clipping is contractive. This proves $\|v-f\|_2\le3/64$, as required in (2).

Use **every** such discretized list, including repetitions, as the common dictionary $\mathcal D$, without sampling $U$ or knowing $f$ in the test. Grids on unit quaternions by Euclidean rounding followed by normalization give
$$
       \log|\mathcal D|\le C L R^3\log(2+\beta R^3\sqrt N/\tau).       \tag{5}
$$
To estimate the maximum with additive error $e$ and failure probability at most $\zeta$, it suffices to draw
$$
              \lceil 8e^{-2}\log(4|\mathcal D|/\zeta)\rceil
$$
independent blocks per experiment. Indeed a bit product is in $[-1,1]$, so its centered log moment generating function is at most $t^2/2$ by bounding the variance under every tilt by one. Apply exponential Markov in both directions at tolerance $e/2$ and take a union bound. Reuse the blocks across all lists. Each block needs $N$ independent slots, each costing at most two independent fields. At $e=\zeta=\tau=1/m$ even this total number of draws has logarithm $o(m^3)$ at each fixed $K$. The constants in (3) are existence bounds. No bound of this order is claimed for runtime, numerical integration, exact generation of the infinite laws, or relative error on a vanishing statistic.

## 4. What the maximum detects

Denote the two dictionary maxima after the common SH229 free ultralimit at fixed $K$ by $T_K,T_K^+$. On that all-family buffered Gram completion write $g$ for the lower edge off the constant and $g_+$ for the lower edge off the entire kernel, with $+\infty$ for an empty complement. Then
$$
     g=\lim_{K\to\infty}-K^{-2}\log T_K,\qquad
     g_+=\lim_{K\to\infty}-K^{-2}\log T_K^+ .                       \tag{6}
$$
Here $\log 0=-\infty$. Simplicity of the vacuum implies $T_K=O(K^{-2})$. An extra invariant forces $\liminf_K T_K\ge1/16$. A nonstatic vector exists exactly when some $T_K^+>0$.

For detail, let $d_{\rm in}$ be the corresponding norm on the original SH229 full inner cube. Apply RA231 (4a), which follows also for the rounded record by its relative joint comparison and Jensen, to a raw unit $F$ and its decoded $TF=G\Gamma_A(F)$ at each end in succession. The change in a quadratic pairing costs at most $\eta(1+\sqrt{1+\eta})$ at each lag, and the same holds for a product of means by taking the other end independent. Thus
$$
           d_{\rm in}\le(1+\eta)d+2\eta(1+\sqrt{1+\eta}).
$$
Only the single-copy norm is compared. Multiplying an approximation of the whole law through $N$ slots could instead cost order $N\eta$. For the reverse bound, all $Z$ tests are actual raw readings in the enlarged cubes. In the proof of SH229 §3, adding a fixed small positive physical buffer $b$ to near maximizers gives upper bounds $\exp[-g(K^2-2b)]$ and $\exp[-g_+(K^2-2b)]$ after the ultralimit. Indeed the shifts of the two enlarged gaps are the same $O(1)$ number of lattice steps, and the second multiplier retains the factor $1-e^{-K^2H}$ annihilating the entire kernel. Let $b$ decrease to zero. The SH229 lower uses any centered generator with positive weight below $E>g$, resp. in $[\varepsilon,E]$ for $E>g_+$, after scaling to raw norm at most one. Its support fits the inner cube for all sufficiently large $K$. The factor in the latter case is at least $1-e^{-K^2\varepsilon}$ on the indicated weight. Apply (2) before taking the limits to get (6). The single-box estimate and the invariant projection identity [MT200 (6a)](match200.md) used in SH229 §3 apply unchanged to the enlarged cubes of width $O(Km)$. In the simple case they give the $O(K^{-2})$ bound. Otherwise the same spatial averaging inside the original cubes gives inner norm $1-O(K^{-2})$, proving the claimed lower.

This tests the entire specified completion, including its normalized long-wait vectors by spectral calculus. It does not bound the cutoff vectors obtained by dividing a fixed raw family by a norm tending to zero. For a **separate finite-side** test, take as record the full stationary row, $A=P^h$ the genuine stationary transition and $B=\Pi$. The same (1)–(2) with unrestricted scores hold with $M=e^{36\beta s^3}$ for side $s$, by the one-step positive kernel bound of [the two-boundary estimate §3](tensor220x.md). Here $d=\|P|_{1^\perp}\|^h$, and for every centered $Y$ and any previous wait $w$,
$$
           \|P^{w+h}Y\|\le d\,\|P^wY\|\le (16T+\tau)\|P^wY\| .
$$
The density bound survives composition, and compactness supplies the top centered eigenvector if $d>0$. No subarea copy count for this separate full-row claim. The denominator for $N$ actual $(w+h)$-intervals is $\lambda_0^{N(w+h)}$, with the corresponding endpoint ratios. This gives no positive uniform lower bound for the Wilson physical rate.

## 5. Costs, adverse tests and decision

* For a rare bit of mass $p\le1/2$ and persistence $x\in(0,1]$, $A=\Pi+x(I-\Pi)$, $B=\Pi$, $M=1-x+x/p$. The one-slot thinned joint first-norm distance from product is $2xp(1-p)$. By telescoping probability products, **every** bounded bit pair has difference at most $2Nxp$. Detecting a fixed fraction of $x$ requires $N\gtrsim 1/p$, of order $M/x$ for $M\ge2$. This is a general kernel obstruction, without a claim of sharpness for Wilson. A static rare bit survives (2) regardless of how large its required list becomes.
* With $B$ instead the transition at twice the lag the bit has $d=x(1-x)$. Unthinned independent copies admit a parity on fair bits with difference $x^N-x^{2N}$. At $x=e^{-1/N}$ it stays positive while the one-slot difference tends to zero. Even balanced bits can give this false inference. Thinning prevents it by (1). Duplicating a single pair across the slots makes $S_f=0$ always. Sharing tie coins between ends is also invalid.
* A stationary two-state process with $x=e^{-\mu n/m}$, $\mu>0$, has both rates $\mu$ at $n/m\to K^2$. With a static independent bit, the centered rate vanishes but the positive difference is still $x(1-x)$ in norm. For a gapless positive spectrum take the single-reading Gaussian control of SH229 §4, or its **sign** to have finite alphabet. With $\rho(t)=(1+t)^{-2}$ the sign correlation is $x(t)=2\arcsin(\rho(t))/\pi$ by rotational symmetry of a standard Gaussian pair in the plane. Its covariance has positive spectral support down to zero by the positive Taylor coefficients of arcsine and $\rho(t)=\int_0^\infty E e^{-E} e^{-Et}\,dE$. The test norms $x(K^2)$ and $x(K^2)-x(2K^2)$ are of order $K^{-4}$ and have zero exponential rate. These are controls of (1)–(2) and the rates, not realizations of all Wilson hypotheses.

**Decision.** Instead of conditioning on a rare event or identifying its underlying invariant, seek an upper strictly below $1/16$ in the limit along unbounded $K$ on the balanced difference with $B=\Pi$. For a positive edge seek $T_K\le e^{-cK^2}$ there and test $T_K^+>0$ separately at one fixed $K$. The use of the same score on the two lags removes an artificial growth of the signed difference. The common first-degree subspace remains an obstruction to any improvement from repetition alone. In particular [GA30](activation30.md#limits-and-discrimination) uses positions on one field and needs a logarithmic heat estimate. No independent gain for those placements follows here. Even a successful bound requires identification of a total interacting construction and the physical scale.

[Finite diagnostics](tensor232.py) test the tensor inequalities, finite filling dictionary and adverse controls. Same-lineage working evidence only.

## 6. Sources and comparison

Default-branch code and open PR searches for Wilson maximal correlation, Wilson replica majority and Witsenhausen, plus the live part and research index, did not supply a matching two-lag bound in the displayed material. One open result concerned consolidation of earlier research. No novelty inference. Compare H. S. Witsenhausen on maximal correlation, as reproduced by Venkat Anantharam, Amin Gohari, Sudeep Kamath and Chandra Nair, [Theorem 2 and following discussion](https://arxiv.org/pdf/1304.6133#page=4). The ordinary single-channel tensorization uses the second singular value. Here it is essential to compare two product laws whose operators need not commute. The proof of (1) is direct.

Targeted continuation of the separate [OpenAI](reading-openai.md) and [Alpöge](reading-alpoge.md) records. Read these passages in the [OpenAI original TeX tree d8a83e95](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints), respective build directories.

* Euclidean geometry in the asymptotic spectrum of tensors, intro.tex 12–118, distinguishes a single shared triangle label from separate edge indices. Averaging logarithms of ranks fails the square direct-sum check. In (1) the same per-slot contrast lives in $N$ orthogonal singleton spaces. Taking a unit sum retains its eigenvalue, without an extra factor of $N$.
* Arithmetic tensor geometry, main.tex 432–520, uses common crossing labels to select identity blocks and then a minor under separate norm and divisibility errors. The simultaneous survival argument here instead bounds the projection of a balanced bit on **one** prescribed eigenvector. Average error over the full spectrum could miss this direction entirely.
* Adelic comparison for tensors and Hodge filtrations, main.tex 368–459, charges expected local deficits against one height. Simultaneous adelic comparison and arithmetic tensor geometry, main.tex 683–780, takes geometric and local limits along a common family. Here a common marginal and one conditioning surface supply (4). Neither divisibility nor an arithmetic height comparison is available for the Wilson integrals.
* The extended Riemann hypothesis for Dedekind zeta functions, main.tex 444–512, keeps the varying digit free after disclosing a masked residue but loses the variation upon revealing the other digit. In (1) only endpoint records are disclosed. Conditioning on all the replacement bits could select the unthinned experiment whose parity defeats the desired comparison.

Read [Levent Alpöge's original outline](https://alpo.ge/remark.pdf), pp. 1, 3 with note 4 and 4 items 8–10, 12 and 14–16. The proposed chain of theta lifts at square-root depth gains multiplicity with additional norm, level and divisibility obligations. The seesaw gives a common Bessel period and the argument proposes averaging across integral structures. On the [November preservation mirror](https://github.com/homeowmorphism/riemann-hypothesis-original/tree/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src) read Formalism/ThetaLiftIndependence/ThetaOrbitSums/ChainScalar.lean in full and Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SeeSawDoubleStepLinearRelationsPeriods.lean 64–125. The former inducts with preservation through adjoints. The latter retains both lift scalars and uses spanning, continuity and rapid decay before and after the first lift. In (1) the preserved subspaces, scaling and orthogonality are verified explicitly on the same normalized experiment.

Separately read the [December Alpöge–Anonymous–Claude distribution listing](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html), including the ExtendedRiemannHypothesisProvedB statement and checks. In the [unofficial December mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P) read M40988 and M94366 in full, M62381 lines 43–112, M98999 lines 34–108 and M71675 lines 40–81. The two profile tests distinguish finite prime sets from a cutoff. M94366 w614371 pays $24(2\log Z+2)/\sqrt{x}$ upon rounding to a square under shares in $[0,1]$. M62381 maintains the allowed prime range under ceiling and M98999 pays the cutoff tail and displacement separately. M71675 includes metric and arithmetic approximation conditions. In (4) coefficient rounding and the change of the normalized pin weights both precede the common sign comparison. No argument from either arithmetic program implies the required Wilson upper. Neither mirror was compared with an official archive, and there was no Lean replay.

## 7. Addendum. A radial upper allowing growth in the vacuum test

Take $K\ge10$. Move the pin surfaces of §2 out to radius $R=\lfloor n/4\rfloor$ and keep the inner record $Z$ of radius $r$. For large $m$ the two pin balls at either lag are disjoint and $R\ge2r$. Keep $p_u$ for the finite filling at this new radius. In the following expectations $U,V,W$ are **independent** true one-end pins. For $0\le\rho\le K^{-2}$ put
$$
 q_v=(1-\rho)p_v+\rho\pi,\qquad
 J_\rho(v)=\sum_z\frac{\operatorname{Var}_U p_U(z)}{q_v(z)},\qquad
 J_\rho=E_V J_\rho(V).
$$
Then for either test of §2,
$$
      d\le\left((1-\rho)^2+E_V[1/J_\rho(V)]\right)^{-1}
          \le\frac{J_\rho}{1+(1-\rho)^2 J_\rho}.                        \tag{7}
$$
Indeed, for a centered raw unit $f$ set $a(u)=p_u f$ and $t=E_U a(U)^2$. In the genuine lag-$n$ experiment the two fillings are independent given the two **correlated** pin surfaces by Wilson separation. Hence $\langle f,Df\rangle\le\langle f,Af\rangle\le t$ by Cauchy. At fixed $v$ write $a(U)=(p_U-\pi)(f-q_v f)$. Cauchy against $q_v$ and averaging over $U$ give $t\le J_\rho(v)\operatorname{Var}_{q_v}(f)$. Divide and integrate, using $E_V\operatorname{Var}_{q_V}(f)=1-(1-\rho)^2 t$. Apply Jensen for the second bound. A vanishing $J_\rho(v)$ forces $t=0$.

An extra invariant implies $\lim_\omega d\ge1-O(K^{-2})$ for the centered test by §4. Specifically, [SH229 §3 after (6)](shell229.md) averages a raw family of invariant weight $\alpha>0$ over a spatial grid, using the [MT200](match200.md) bound $O((1+l)^{-2})$ at grid distance $l$ and $O(l^2)$ sites per shell. This gives inner norm at least $\alpha/(\alpha+C K^{-2})$ before the vanishing decoder error. Consequently (7) forces $\lim_\omega J_\rho\ge cK^2$ and even the lower median of $J_\rho(V)$ has this lower bound, since $E[1/J_\rho(V)]$ is at least half its reciprocal. Thus an $o(K^2)$ upper for either along unbounded $K$ suffices for vacuum simplicity. The theoretical bound available at $\rho=K^{-2}$ is only
$$
 J_\rho(v)\le K^2\sum_z\frac{\operatorname{Var}_U p_U(z)}{\pi(z)}
              \le K^2\left(\exp(C\beta r^{48/17})-1\right).          \tag{8}
$$
The sum is the squared Hilbert–Schmidt norm of pin prediction minus the constant. Apply [SH229 (3a)](shell229.md) to the two radii and contract the inner record to $Z$. This improves the logarithmic cost from (3) but still diverges through refinement.

Here is the cost of testing the **mean**. Draw $Z$ from one of $U,W$ chosen fairly, using its own field. Then
$$
       J_\rho=E\,\frac{(p_U(Z)-p_W(Z))^2}{(p_U(Z)+p_W(Z))q_V(Z)} .
$$
For $\rho=0$ these three fields suffice. For the floor one can avoid knowing $\pi$. By AD164i the pin ratios are at most $M_R=\exp[C_\epsilon\beta^\epsilon(R^3/\sqrt\beta+\beta)]$. Replace $q_V(Z)$ in this denominator by $M_R p_V(Z)$ and multiply the resulting score in $[0,1]$ by the number of trials through first acceptance. Each trial uses fresh independent true pins $Y$ and acceptance probability $[(1-\rho)p_V(Z)+\rho p_Y(Z)]/[M_R p_V(Z)]$. Conditional on $U,W,V,Z$ the mean of this geometric count is $M_R p_V(Z)/q_V(Z)\le M_R/(1-\rho)$, so the score is unbiased with second moment at most $2 M_R^2/(1-\rho)^2$. Thus $\lceil2M_R^2/((1-\rho)^2 e^2\zeta)\rceil$ independent scores suffice by Chebyshev for additive tolerance $e$ and failure probability $\zeta$, with at most $3+M_R/(1-\rho)$ fields per score in expectation. No quantile accuracy or evaluation cost is included.

For independent copies of a fair bit with $p_u=(1-x)\pi+x\delta_u$, $0<x<1$, couple the two endpoints via a common pin per coordinate. On $j$ coordinates the centered norm stays $x^2$, whereas $J_0(v)=[(1+x^2)^j-1]/(1-x^2)^j$ by factoring the product sums. At $x=j^{-1/4}$ the norm vanishes while (7) permits it to approach one. Multiplicity remains an obstacle. **Next** bound the averaged ratio before taking any supremum over pins, or keep only directions acting coherently at the two ends.
