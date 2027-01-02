# Repo search

Research note for FINISH row 2075, at `c3e6958fc`. The target-specific prior file is absent at this pin. The search covers the five requested refs, the working lane and the Sussman–Alpoge index.

The refs were `origin/main` (`8b11ae2bb`), `pr/10114` (`f76f6c649`), `pr/10133` (`89faef229`), `pr/10134` (`1e70c7211`) and `pr/10141` (`c73ad7b17`). I searched Markdown and TeX for `UV-RATE`, the row name, `signed one-cell`, `adjoint comparison`, calibrated two-cutoff and irrelevant-cutoff rates. This pass returned only unrelated self-adjoint generator comparisons. A second pass added Mack–Petkova, first-passage windows, marginal matching, pressure excess, volume growth and Gaussian vacuum increments. It reached its 48-line cap. The relevant source hits were these.

- **CITED.** On main, `research/mass-gap/library/gap-crux-restate.md:288–295` disintegrates SU(2) Haar into SO(3) links and uniform central signs. At each adjoint field the signs have Wilson couplings $bJ_p(V)$. The twist acts on the signs. The average uses the sign partition function in the density of $V$. In the same directory, `gap-kappa-order.md:45–54` identifies the zero-mod-two-boundary surface sum at fixed $V$. These identities concern a single spacing.
- **CITED.** On main, `research/ym4d/library/tp1.md:224–246` gives $x_{K-s}\ge g^{-2}+(c_0/2)s-2c_2$ under its increment assumptions (2.1). It controls one scalar at distance $s$ from first passage. On PR 10114, `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/PROOF.md:2566–2580` records CMP 109, Theorem 3. With $\kappa\ge\kappa_0$, $M\ge M(\kappa)$ and $0<g_k\le\gamma$ through $K$, the small-field actions satisfy (1.1)–(1.22). The three-dimensional templates cover polymer bounds only. Other hits were snapshots and queue entries.
- **CITED.** The November 8 digest, §13, requires the *same signed vacuum entry* on both sides of a healing identity. The registry's CA-III §9.5 rows concern field-independent local remainders and the two factors kept on an aligned large-field region. Neither row owns the four independently integrated Wilson masses here. The B109, B119 and PI notes already port the single-family estimates below. [Prior search](prior/repo-search-2026-11-08.md) · [Registry](open-registry.md) · [B109, P6](b109.md#L524) · [B119, B4](b119.md#L310) · [Pointed irrelevance](port-pi.md#L100)
- **CITED.** Five-ref searches for joining-link Haar chains, different box widths, cotree Jacobians, averaging plaquettes along a comb line and mixed strip moments returned no hits. The Blaschke/zero-sum search also matched an unrelated onsite-control note and its snapshots. In this lane row 1153, (7), integrates a joining chain exactly. Its (22) permits a larger lower-bound box. Row 2070 keeps Wilson strip second moments in the upper bound. Row 1163, (22), estimates a thermal ratio by zeros in a disk. Row 1165, (25), gives a sufficient *count* condition in a tube around the positive ray. The new comparisons below use those results at their stated scopes. [Row 1153](gap-solve6-astra62.md#L122) · [Row 2070](gap-onecell-astra62.md#L121) · [Row 1163](gap-solve10-astra62.md#L285) · [Row 1165](gap-solve11-astra62.md#L380)

## What the published estimates compare

**CITED.** Tadeusz Bałaban's results here are read through the quotations and the ports in the checkout. The outline and complete account are by Ethan Sussman and Levent Alpoge, with Claude and Codex, at `31a47c543775`. Use $L>1$, $h=L^{K-k_T}$, $Q=q^4$, $n=mh$ and the two bare roots $b_i=\mathrm{betaAt}(L,M,i,g_0)$. All four tori use normalized product Haar. Fix the release witnesses, reference level, $k_T$ and dilation $q$ first. A fixed $m$ gives $m^4$ terminal sites at every cutoff. The upper bound $m<h^5v_K$ also admits *growing* $m$, with one constant required for all of them. Freeze correction C11 limits M2b to these pressure defects. [Rows 2048/2059, §0a](gap-crux-skeleton-combined.md#L76) · [Row 2065](gap-uvrate-astra62.md) · [Row 2070, (13)–(16)](gap-onecell-astra62.md#L627)

For a periodic cube of fine side $x$, the pressure log is
$F_b(x)=\log Z_x(b)=\log\int\exp[-b\sum_p(1-\tfrac12
\operatorname{tr}U_p)]\prod_e dU_e$. The index identifies the outline's
pointed extraction, matched-cutoff comparison and finite-reference
requirements. [Index](sa-index/README.md) · [B2 and E1–E4](sa-index/chunk-04.md#L22)
· [ET8–ET10](sa-index/chunk-24.md#L118) · [Finite-reference obligation](sa-index/obligations.md#L145)

1. **One run, all fields.** CMP 109, Theorem 3, propagates its small-field inductive family with the same constants for $0<g_i\le\gamma$. The account's arbitrary-family version requires its operator bounds, hereditary domains, Euclidean properties, nonwrapping locality and the assigned infinite-lattice coefficients. CMP 122b, Theorem 1, gives the CMP 119 §2 density at each level of a weak run. The sum in CMP 119 (2.18) includes the large-field operations of CMP 122a,b. Bałaban kept the coupling hypothesis. He described the proof of the result that would remove it (CMP 109, Theorem 2) as unpublished. The account modifies the boundary estimates next to live regions. [CA-I 4136–4208](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L4136-L4208) · [CA-I 4209–4260](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L4209-L4260) · [Literature record, §3](lit-balaban.md)
2. **The power for an old regular term.** Put $t=L^{j-k}\le1$. With Bałaban's normalization, an old unit-norm family at $j$, routed to domain $Y$ at $k$, has bound $\varepsilon_1^{I}c_\pi t^{\beta_H}\exp[-(1-2\delta)\kappa d_k(Y)]$ for its combined shares in CA-I §4.7. The Ward reduction removes the marginal monomials of CMP 109 (4.42),(4.44). In (4.22) an extra difference gives $t^5$. In (4.30) and the third-order terms of (5.43) the Hölder estimate gives $t^{4+\beta_H}$. The extension differences (4.5),(4.36) admit any power. The fifth Taylor remainder in CMP 116 (1.23)–(1.29) has $t^5$. Counting the finer cubes costs $t^{-4}$. The respective net gains are $t$, $t^{\beta_H}$ and, for extension differences, any prescribed power after the count. CMP 119 describes a $5-\beta$ local power. With the account's changing radii its old-level bound becomes $c_\pi''\vartheta_i(1+s)^{5/2}L^{-\beta_H s}e^{-(1-2\delta)\kappa d_{i-1}(Y)}$ at gap $s$. These are estimates on the contribution of old terms **inside one formation of the action**. The latest levels have small age at both cutoffs. [CA-I 30622–30755](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L30622-L30755) · [CA-I 31677–31724](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L31677-L31724)
3. **Which marginal is subtracted.** Write $x_0=g_{\rm bare}^{-2}$ and $x_{j+1}=x_j-\beta_{j+1}$. Here $\beta_{j+1}$ is the infinite-lattice quadratic coefficient of the effective family, from CMP 109 (0.18),(0.20),(1.22) and CMP 119 (3.61). The Gaussian coefficients obey $|\sum_{l=1}^k\beta_l^0-k\,11N^2\log L/(12\pi^2)|\le c_2$ in the account's normalization. The pointed estimate subtracts each family's own vacuum and $\beta[F]A(h_y,\mathfrak b)$. In the outline the per-point bound includes $\rho^2t^{4+\alpha_H}$, $\rho^3t^6$ and a remote-domain tail. Its $t^6$ term can give two net powers when its radius factor is bounded. Its first term gives only $\alpha_H\le1$. These formulas specify how a marginal is *extracted*. Matching its value on different runs requires a tuning condition. [CA-I 606–625, 3901–3930](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L606-L625) · [One-loop statement](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L3901-L3930) · [CA-II 4852–4872](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_II.tex#L4852-L4872) · [Outline B2, 3937–3984](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L3937-L3984)
4. **Two cutoffs.** Outline E2 needs an admitted interval, a slope bound and bracketing for the frozen terminal coordinate. E3 asks for summable differences for separated, marked correlations on each fixed torus. E4 asks for compatibility with self-calibration. CA-III §9.9 proves a local two-point calibration corollary given holomorphy, non-degeneracy and convergence on the strip. It gives convergence of the offset in a specified interval. The release instead chooses the least positive bare $g$ giving its prescribed covariance on one reference torus. Row 2061 puts its terminal inverse coupling in a compact weak interval. Equality of these extracted terminal coefficients across the two actual roots, or an $h^{-2}$ bound on the effect of their mismatch, remains an extra comparison. [Outline E1–E4](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L4195-L4248) · [CA-III 57594–57654](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_III.tex#L57594-L57654) · [Row 2061](gap-scalelock-astra62.md#L20)
5. **Vacuum and large fields.** CA-III §9.1 pairs common histories, adds both unpaired masses, and includes zero residual source with each run normalized at its own centre. Its conditional error is $C^*_{TC}(N_w;g)(\rho^{n-w}+\Pi_n)$ relative to its reference $A$. $\Pi_n$ is a power-law floor. Its constants may depend on the terminal side. The geometric version in §9.10 marks its re-filed load estimate $(*)$ incomplete. Section 9.5 leaves both the kept-factor comparison and the difference of field-independent remainders outstanding. Even a matched estimate for normalized marked functions needs a vacuum comparison to control the four masses. [CA-III 17912–17998](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_III.tex#L17912-L17998) · [Zero-source corollary](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_III.tex#L18136-L18155) · [Kept factors](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_III.tex#L37667-L37700) · [Vacuum differences](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_III.tex#L43702-L43732) · [Geometric variant](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_III.tex#L63225-L63304)

**CITED.** More explicitly, CMP 119 (2.45) bounds the regular sum by
$E_1^\sharp\sum_n|\Gamma_n|\sum_{j\le n}L^{-\beta_T(n-j)}$ on an
admitted nest. Its remainder in (2.46) uses
$R_1\sum_n|\Gamma_n|\sum_{j\le n}g_j^{\kappa_0}$, with a coupling
envelope for its further bound. The account puts an additional factor
$\max(1,(x_j/x_n)^2)$ into the latter sum in its corrected application.
CMP 122b, Theorem 1, (0.1), pp. 355–356, controls the effective density
after its vacuum normalization. It gives an exponential upper bound in
the coarse volume and a lower bound with the regular-field indicator
and coarse action. The account's integrated upper bound and its floor
on the never-large history are written separately in B119 (B8c,d).
Identifying the removed vacuum scalar between runs requires a separate comparison.
[CMP 119 port, (T3)–(T4)](b119.md#L42) · [B119, (B8b)–(B8d)](b119.md#L488)
· [Row 1153's record of CMP 122b (0.1)](gap-solve6-astra62.md#L23)

**CITED.** At a *fixed* cutoff, outline ET8–ET10 assumes the same
couplings and local vacuum numbers on compatible tori. It also assumes
an infinite companion with equal nonwrapping energies and an exponential
decay rate greater than the domain-count rate. Under those hypotheses it
bounds the difference of the vacuum log per physical volume from a
common number $A_K$ by $C_{\ell_0}e^{-c\ell/2}$ for $\ell\ge\ell_0$.
The exponent controls growth of the physical side $\ell$. At fixed
$\ell$ the right side is independent of $K$.
[Outline ET8–ET10, 26869–26932](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L26869-L26932)

**CITED.** Row 2065 gives the exact block law U1. Row 2070 gives U2 for
$m\ge h^5v_K$, where
$v_K=\max_{i=0,1} b_{K+i}^{-3/16}\log(2+b_{K+i})^{9/16}$.
On a good periodically repeated adjoint field it finds the centre contribution
$3(Q-1)\log2$ up to $72Qn^4 e^{-bn/6}$ in (9a). This constant cancels in the
cutoff difference. In its independently integrated rule (13),
the error in replacing the raw adjacent defect by
$\Delta\mathcal P^{[K]}(m)$ is at most
$\tfrac72Q(1+L^{-32})m^4h^{-32}$ on the remaining range.
There is also a sharp *ordered* limit already on file. At fixed lattice
side $n$ take the common inverse coupling to infinity first. Then as
$n\to\infty$ the 4D SU(2) adjacent cubic defect equals
$-3(q^4-q^{-2})(1-L^{-2})\kappa_4/n^2+O_{q,L}(n^{-4})$, with
$\kappa_4>0$. The saddle estimate in that statement has a
size-dependent onset. The actual roots in this row grow as $\log h$.
[Row 2065, U1 and U2](gap-uvrate-astra62.md) ·
[Row 2070, (9a)](gap-onecell-astra62.md#L499) · [Adjoint rule (13)–(14)](gap-onecell-astra62.md#L609) ·
[Row 2032, ordered weak limit](gap-step1-cub-astra62.md#L305)

## A further interval of sides on the actual trajectory

**PROVED (hand proof).** Write $\lambda(b)=\log(2+b)$ and set
\[
 e(b)=b^{-1/4},\qquad
 a_K=\max_{i=0,1}e(b_{K+i})^{3/4}.
\]
For all sufficiently late $K$ and every admissible integer
$m\ge h^5 a_K$,
\[
  |\Phi_{K+1}(m)-\Phi_K(m)|\le 2^{37} Q L^3 m^4 h^{-2}.                 \tag{A}
\]
Here $\Phi_i(m)=QF_{b_i}(m L^{i-k_T})-F_{b_i}(qm L^{i-k_T})$.
In particular (A) reaches inside the open interval of (16).
Haar integration in this result includes every Wilson link configuration.
The proof uses two different spatial box sizes. The upper bound retains
one open time chain of plaquettes on every joining spatial bond. Its
integral supplies the missing leading power of $b$ on the cut. Averaging
the plaquette error along each first-axis line of the gauge tree removes
the remaining logarithm in the upper estimate. The lower bound uses
wider boxes.

**PROVED. The cut with its normalization.** Take a Wilson torus with
three spatial side lengths $n_j$, spatial volume $N=\prod n_j$, and even
time $t$. Tile each spatial circle by intervals of $s$ or $s+1$ vertices.
This is possible when $n_j\ge 2(s+1)^2$ by division with remainder.
Let $D$ be the number of spatial bonds per slice that join boxes. Then
$D\le3N/s$. For a spatial box $B$ let $V_B$ count vertices and $E_B$
count internal spatial bonds. Thus $\sum_B E_B=3N-D$. Put
\[
 z_b=\int_{\mathrm{SU}(2)} e^{-b(1-\operatorname{tr}U/2)}dU,
 \qquad c_b=\log\big[(2\pi^2)^{-1}(2\pi/b)^{3/2}\big].
\]
At each joining bond keep its temporal plaquette on steps $0,\ldots,t-2$.
Conditional on all internal links, these plaquettes form an open chain in
the $t$ copies of the joining link. Integrate from its free end.
Translation and inversion preserve Haar, so each step gives $z_b$.
Different bonds use disjoint joining links. The log integral is exactly
$(t-1)D\log z_b$, for every internal field. This chain integral is due
to row 1153, (7). Here it enters the entropy *upper* bound.
[Row 1153, cut bonds](gap-solve6-astra62.md#L122)

In detail, disintegrate relative entropy of the full Wilson law against
product Haar into the entropy of the internal links and the conditional
entropy of the joining links. The latter, with minus sign, plus the
negative mean action on the chains is at most their log integral. This
follows by taking relative entropy against their normalized conditional
weight. Drop the other crossing plaquette actions, which are nonnegative.
The internal relative entropy is at least the sum over box marginals.
These are still the actual Wilson marginals. Thus we may add the chain
log to row 2070's upper comparison, with the same strip moments and
bad-box probabilities. Disintegration permits dependence among the boxes.

Write $e=e(b)$ and take $s=\lfloor e^{-1}\rfloor$. In the comparison
above let $t$ be the even integer nearest $e^{-1/4}$. For large $b$,
$e^{-1/4}/2\le t\le 2e^{-1/4}$ and $2t\le s$. Denote by $G_{B,t}$
the Gaussian integral of row 1153 in the tree coordinates, with all root
time links set to one. The resulting bound is
\[
 \log Z(t)\le (t-1)D\log z_b+\sum_B\log G_{B,t}+2^{30}N t e.       \tag{B}
\]
Cut at plaquette chord $\eta=\sqrt{128\lambda/b}$ and tree-link chord
$\xi=12(s+1)/\sqrt b$, where $\lambda=\lambda(b)$. The width-one
strip tail is $e^{-(s+1)}$ and the one-face tail is at most
$2^{3/4}e^{-16\lambda}$. At most $12(s+1)^4$ strips and $6(s+1)^4$
faces enter one box. Their union has probability at most $b^{-8}$
eventually. Write $Q_e$ for the tree-coordinate link chord of row 1153,
$u_p=|1-U_p|=\sqrt{2a_p}$, and $A_p^Q=\sum_{e\in p}Q_e^2$. Use the
nonnegative penalty
\[
 H_B=b\sum_{p\subset B}(8u_p+128\xi^2)A_p^Q.
\]
After removing the wrapping root in the upper bound, $|X_e|\le2Q_e$
on the good chart. Row 2070's four-exponential estimate gives
$\tfrac12|(dX)_p|^2\le a_p+(2u_p+32\xi^2)\sum_{e\in p}|X_e|^2$.
Thus the penalized action dominates the Gaussian action pointwise.
The penalty on a temporal plaquette is unchanged when the two slices
are exchanged and the temporal links inverted. The plaquette chord and
the chords relative to the root are preserved. The terms on each
spatial slice enter the kernel with half weight at each end. The cutoff
has the same symmetry. Therefore the real box kernel is self-adjoint,
and row 1153's even-time holonomy bound applies to this penalty.
[Row 2070, four-exponential estimate](gap-onecell-astra62.md#L179)
· [Row 1153, entropy, holonomy and chart](gap-solve6-astra62.md#L53)

**PROVED. A mixed moment on the first comb axis.** In a fixed spatial
box consider all translates along axis 1 of one internal incidence
$(p,e)$ with $e\in p$. Hold its other coordinates, orientation and
time fixed. The allowed first coordinates form an interval of length
$s_1$ or $s_1-1$. Axis-1 links are on the tree and have $Q_e=0$.
For any other direction, including time, the chord for two successive
links on this line satisfies
\[
 |Q_{e_{j+1}}-Q_{e_j}|\le u_{d_j}.
\]
Here $d_j$ is the plaquette joining the parallel links. Its two
axis-1 edges are fixed to one in the tree frame. For a temporal link
the same root time link is used at both positions, including at the
wrap. The inequality follows from the reverse triangle inequality
and invariance of chord distance under multiplication. It also holds
for a reversed edge since $Q_e$ is assigned to its forward link.

Partition the line into segments of lengths $k$ between
$r=\lceil32\lambda\rceil$ and $2r$, by division with remainder.
Eventually $s_1-1\ge r$ and $(2r)^2\le s$. In a segment both
$\{p_j\}$ and $\{d_j\}$ are prescribed sets of distinct plaquettes,
of sizes $k$ and $k-1$. They may overlap each other. For either set
$T$, row 1863, (6), gives
$\Pr(b\sum_T a_p>8k)\le2^{3|T|/4}e^{-2k}\le e^{-k}$.
On the event that both pass, Cauchy–Schwarz gives
$\sum_j u_{p_j}\le4k/\sqrt b$ and
$\max Q_{e_j}-\min Q_{e_j}\le4k/\sqrt b$. Thus the maximum
of $Q_{e_j}^2$ is at most twice its segment mean plus $32k^2/b$.
On the complementary event $u_p Q_e^2\le8$ pointwise. It follows that
\[
 b\sum_j\mathbb E(u_{p_j}Q_{e_j}^2)
 \le8\sqrt b\sum_j\mathbb E Q_{e_j}^2
           +128 k^3/\sqrt b+16kb e^{-k}.                              \tag{B1}
\]
The expectation is in the original periodic Wilson law. The joint tail
bound and the triangle inequality both apply at finite period.
[Row 1863, (6)](gap-weak-e2-astra62.md#L88) ·
[Row 1153, first-axis tree and strip mean](gap-solve6-astra62.md#L33)

Each site has at most 24 incidences and each link occurs at most
six times. Row 2070's second-moment bound gives
$\sum_e\mathbb E Q_e^2\le576 V_B t s/b$. Sum (B1), use $k^2\le s$,
and divide by $V_Bt$. The mixed part before its factor 8 is at most
$(8\cdot6\cdot576+128\cdot24)s/\sqrt b+384b e^{-r}
\le2^{16}s/\sqrt b$ eventually. The other part of $\mathbb E H_B$
per site is at most $128\cdot576\cdot6\cdot576\,s^3/b$ since
$\xi^2\le576s^2/b$. Both $s/\sqrt b$ and $s^3/b$ are at most $e$.
To see the slack in (B), $576<2^{10}$, $6\cdot576<2^{12}$ and
$128=2^7$, so that last coefficient is less than $2^{29}$.
The bad-box entropy and lost Gaussian log cost
$O(s^{-3}+b^{-8}\lambda)=o(e)$ per site using the polynomial Gaussian
eigenvalue bounds of row 1153. This proves (B), with the large-field
mass included. [Row 2070, Wilson second moment](gap-onecell-astra62.md#L176)

**PROVED. The scalar factor of the Gaussian.** Let
$\omega(u)=2\operatorname{arsinh}\sqrt{\sum_{j=1}^3
\sin^2(\pi u_j/2)}$. Put $I=\int_{[0,1]^3}\omega(u)\,du$ and
$P_b=3c_b-3I$. For box sides $s_j$ the mode indices are
$0\le k_j<s_j$. Write $u_k=(k_j/s_j)_j$ and
$d_k=\max(0,\#\{j:k_j>0\}-1)$. Then
\[
 \log G_{B,t}=t E_B c_b-\tfrac32t\sum_k d_k\omega(u_k)
              -3\sum_{d_k>0}d_k\log(1-e^{-t\omega(u_k)}).             \tag{C}
\]
Row 1151, §14, and row 1153, (6), give the modes and their time
determinants. To use different tilings we also need the per-step
Jacobian. For one colour let $H$ be the spatial gradient from vertex
potentials vanishing at the root, $J$ the insertion of the nontree
coordinates, and $P$ the orthogonal projection off $\operatorname{im}H$.
The square matrix $[J,H]$ has absolute determinant one. Expanding on
the nontree columns leaves the reduced incidence of a tree, with
determinant $\pm1$ by successive leaf deletion. In orthonormal bases of
$\operatorname{im}P$ and $\operatorname{im}H$, the same block
determinant is $|\det(PJ)|\sqrt{\det(H^*H)}$.
Integration of the rooted temporal vertex variables contributes
$\det(H^*H)^{-1/2}$ per step apart from the elementary Gaussian
factors. The change of spatial variables $x\mapsto PJx$ contributes
$|\det(PJ)|^{-1}$. Their product is one. There are $E_B-V_B+1$
free spatial links and $V_B-1$ free temporal links per step, each with
three real coordinates and one factor $(2\pi^2)^{-1}$ in the measure.
The remaining periodic mode determinant is
$e^{t\omega}(1-e^{-t\omega})^2$ for each transverse polarization.
This proves (C), including the scalar that cancels in the older
same-box calculation. [Row 1151, §14](gap-solve5-astra62.md#L430)
· [Row 1153, (6)](gap-solve6-astra62.md#L96)

The norm, sine and $\operatorname{arsinh}$ bounds show that $\omega$ is
$\pi$-Lipschitz in Euclidean distance and $0\le\omega<4$. A grid cell
has diameter at most $\sqrt3/s$. The missing multiplicities relative
to $2$ are supported on the three coordinate faces, each with at most
$V_B/s$ grid points. Consequently
$|V_B^{-1}\sum d_k\omega(u_k)-2I|\le64/s$. The last term of (C)
lies between zero and $2^{16}V_B/t^3$. Indeed
$-\log(1-e^{-x})\le\log[(1+e^{-x})/(1-e^{-x})]$, and the latter is
the shell sum bounded with that constant in row 2070. The same bounds
hold for any box width and even period with the period at most the width.
[Row 2070, shell bound](gap-onecell-astra62.md#L218)

For $b\ge1$, the Haar angle formula gives
$|\log z_b-c_b|\le8$. For the lower bound integrate
$2\pi^{-1}\sin^2u\,e^{-b(1-\cos u)}$ over $[0,b^{-1/2}]$, using
$\sin u\ge2u/\pi$ and $1-\cos u\le u^2/2$. For the upper bound use
$\sin u\le u$, $1-\cos u\ge2u^2/\pi^2$ on $[0,\pi]$, and extend the
Gaussian integral to infinity. These give, respectively,
$8e^{-1/2}b^{-3/2}/(3\pi^3)$ and
$\pi^{5/2}b^{-3/2}/2^{5/2}$. Also $|c_b|\le2\lambda$ eventually.
After insertion of (C) in (B) the excess from the cut scalars over
$3Nt c_b$ is at most $D(8t+2\lambda)$. Since $1/s\le2e$ and
$\lambda/t\to0$, the result is
\[
 \log Z(t)\le Nt(P_b+2^{31}e)+2^{16}N/t^3.                             \tag{D}
\]

**PROVED. The denominator at a different box size.** Use
$S=\lfloor b^{1/3}\rfloor$ at period $2t$, with
$\min_j n_j\ge2(S+1)^2$. Row 1153, (22), gives
$\log Z(2t)\ge\sum_B\log G_{B,2t}
-C(2Nt)(\lambda/S+S^2/b)$. Its proof uses independent open spatial
boxes, one wrapping root per box and the Gaussian conditioned on its
own fixed chart. It applies to rectangular transverse sides tiled as
above. We have $2t\le S\le b^{1/2}$. In (C) the thermal term is
nonnegative and $c_b<0$, so $\sum E_B c_b\ge 3Nc_b$ for this tiling.
The total error per site, including the Riemann error $96/S$, is
$O(b^{-1/3}\lambda)=o(e)$. Hence at all sufficiently large $b$,
\[
 \log Z(2t)\ge2Nt(P_b-e).                                                \tag{E}
\]
The constant in (22) affects the onset of (E). The coefficient in (E)
is one. The lower bound uses a subset of the positive integral. The
upper bound (B) controls the full integral. [Row 1153, (22)](gap-solve6-astra62.md#L359)

**PROVED. Return to the four cubes.** By (D),(E), for
$J_t=2\log Z(t)-\log Z(2t)$ we have
$0\le J_t/N\le2^{33}te+2^{17}/t^3\le2^{35}e^{3/4}$.
The positive transfer gives $J_T\le J_t$ for $T\ge t$. Indeed the top
eigenvalue cancels and the log sum of powers of its normalized
eigenvalues is convex. Its derivative is nondecreasing, so the
derivative of twice that log at $T$ minus the log at $2T$ is nonpositive.
The sum of squared nonnegative weights is at most the square of their
sum, which gives the lower bound. Doubling one side of length $T$
lowers the log pressure per site by $J_T/(2NT)$. Double all four
sides successively and sum over the dyadic cubes. Row 1154's
cofinality argument gives the same pressure infimum $f_b$ for the
two starting cubes. The pressure per site also decreases for general
integer side enlargements by monotonicity of the positive eigenvalue
$\ell^p$ norms. With $x\ge\max(t,2(S+1)^2)$ this gives
\[
 0\le F_b(x)-x^4 f_b\le2^{37}x^3 e(b)^{3/4},\qquad
 0\le QF_b(x)-F_b(qx)\le 2^{37}Qx^3e(b)^{3/4}.                        \tag{F}
\]
For the first constant, each of the four steps from a cube of side
$2^j x$ costs at most $2^{34}e^{3/4}/(2^j x)$ per site, and
$\sum_{j\ge0}2^{-j}=2$. On the actual late tail
$b_K/(K\log L)\to11/(3\pi^2)$, so $h$ exceeds both polynomial
size requirements at both roots. Taking the difference of two
nonnegative quantities in (F) bounds its absolute value by
$2^{37}Q L^3 m^3h^3 a_K$. This implies (A).
[Row 1154, pressure limit](gap-solve6-check-opus.md#L194) ·
[Row 2065, calibrated slope](gap-uvrate-astra62.md#L78)

In the new interval $h^5a_K\le m<h^5v_K$, row 2070's unrestricted
comparison following (14) therefore proves **(16) with**
\[
 C_{\rm ad}=2^{37}L^3+\tfrac72(1+L^{-32}).                              \tag{G}
\]
For the signed one-cell $S_K$, the bound is
$|S_K(m)|\le2^{37}L^3 h^{-2}+7(1+L^{-32})h^{-32}$ by row 2065's
bridge. Both large tori have their own measures and, in the finite
adjoint rule, their own six period bits. Since
$a_K/v_K\le\max_{i=0,1}\lambda(b_{K+i})^{-9/16}\to0$, the new
interval extends the old result by an unbounded factor in its
side threshold. [Row 2070, (13)–(16)](gap-onecell-astra62.md#L609)

### What would follow from one auxiliary volume table

**CITED.** The release's `free_energy_volume_growth` compares two
volumes at one bare $b$ and one depth $j$. On its admissible table the
error is at most $C_v(1+\log x_j) d'^4$ for allowed block sides
$d'\ge d\ge n_S x_j^{1/100}$. Row 1884 F7 lists the table,
cold-step, parameter, floor and expansion hypotheses. Row 2065, (9),
uses a pressure bound at the terminal scale of the calibrated table to
get a threshold of order $h^2$. There is a weaker sufficient condition
for a power improvement over (A). [Release reading, row 1454](prior/sa-ym4-lean-a1-opus.md#L56)
· [F7 scope check](gap-iaem-carbon-check-opus.md#L213) · [Row 2065, (9)](gap-uvrate-astra62.md#L630)

**PROVED, conditional.** Suppose one fixed auxiliary table, of blocking
factor $L'>1$, satisfies those volume hypotheses for the same bare Wilson
integrals at every sufficiently large $b$. Suppose $x_0=b$, and that
each next step is defined with $|x_{u+1}-x_u|\le2B'$ while all prior
couplings including $x_u$ are above its fixed floor, with $B'>0$.
This table may have a different blocking factor and different terminal
data from the calibration. Write $b_-=\min(b_K,b_{K+1})$,
$b_*=\max(b_K,b_{K+1})$ and
$j=\lfloor\min(b_-/(4B'),\log h/\log L')\rfloor$.
At both roots induction puts every $x_u$, $0\le u\le j$, in
$[b_-/2,2b_*]$. Take $d$ to be the least multiple of $L'$ above or equal
to $\max(2,L'n_0,n_S(2b_*)^{1/100})$ for that table.
Pass to cofinally large $d'$ in its volume bound. With
$p_b(y)=y^{-4}F_b(y)$ this gives
$p_b(d(L')^j)-f_b\le C_v(1+\log(2b_*))(L')^{-4j}$.
For any $y\ge d(L')^j$, row 2065, (9), bounds $p_b(y)-f_b$ by this
last bound times $4d(L')^j/y$. Use the two actual fine sides
$y=mh,Lmh$. The raw U2 constant $4Q C_v L^3$ then suffices whenever
\[
 m\ge\max\{d,\ h^5 d(1+\log(2b_*))(L')^{-3j}\}.
\]
Indeed $(L')^j\le h$, so both fine sides meet the lower size condition.
Set $c_0=11/(3\pi^2)$ and
$\alpha=\min(1,c_0\log L'/(8B'))>0$. Eventually
$b_-\ge(c_0/2)\log h$, giving $(L')^j\ge h^\alpha/L'$.
The displayed threshold is consequently
$O(h^{5-3\alpha}(\log h)^{1/100}(1+\log\log h))$.
The in-scope reading states F7 on its specified class. A single
auxiliary witness meeting both sets of hypotheses is unverified here.
The unconditional bound (G) uses only the Wilson estimates above.

## A bound at every side for the part analytic in a fixed strip

**PROVED (hand proof).** The remaining comparison can be localized to
a finite set of complex zeros of the full Wilson integrals. The set lies
in $0<\Re z<b_*+\log4$, $|\Im z|<\pi/2$, where
$b_*=\max(b_K,b_{K+1})$. Its height is independent of the cutoff.
At both real roots the four analytic remainders together cost at most
$Qm^4 h^{-32}$ for every sufficiently late $K$ and every $m\ge1$.
This is a bound on one part of the pressure at fixed physical side.
The signed zero sum below remains to be bounded there.

**CITED.** Row 1163, (22), subtracts the individual poles of the
thermal logarithmic derivative in a disk. Row 1165, (8)–(10), treats
paired zeros and their stability on even tori. Row 991 checks the
zero of order $4T$ at zero bare coupling of the excited transfer trace
at time $T$ on a slice of girth at least four. We use this last result
without a parity restriction. To see its relevance for any $q$, increase
each of the four sides from $x$ to $qx$ in turn. On each slice the top
factor cancels from $q\log Z(x)-\log Z(qx)$. The difference equals
$q\log(1+S(x))-\log(1+S(qx))$, with $S(T)$ the excited trace
normalized by the top eigenvalue. Each difference has a zero of order
at least $4x$. The four differences telescope with weights
$q^3,q^2,q,1$. Thus $Q\log Z_x(z)-\log Z_{qx}(z)=O_x(z^{4x})$.
Here $Z_x$ denotes the cube with all four sides $x$. The rectangle
strong-coupling bound gives $Z_x(z)\ne0$ on
$|z|\le r_0=1/12800$. [Row 991, Lemma ORD](gap-unit-check-opus.md#L62)
· [Rectangle bound (P)](gap-seed-sc.md#L90) ·
[Row 1163, (22)](gap-solve10-astra62.md#L285) ·
[Row 1165, paired factors](gap-solve11-astra62.md#L113)

Put $\epsilon=r_0^2/64$ and map the open unit disk by
\[
 z(w)=\log\!\left(1+\frac{\epsilon w}{1-w}\right),\qquad
 w(b)=\frac{e^b-1}{e^b-1+\epsilon}.
\]
Use the branch real at zero. If $v=e^{z(w)}$ then
$\Re v>1-\epsilon/2$, since $\Re[1/(1-w)]>1/2$.
Thus $|\Im z|<\pi/2$. Whenever $\Re z\le0$ we have
$|v-1|^2<\epsilon$ from $|v|\le1$. The log series then gives
$|z|\le2\sqrt\epsilon<r_0$. There are no partition zeros in this
part of the image. Put $\delta=1-w(b_*)$ and choose a common radius
$1-\delta/2<R<1-\delta/4$ missing the zeros for all four tori.
Such radii exist since each analytic function equals one at zero
and the closed annulus is compact in the unit disk. On $|w|\le R$,
$|v|\le1-\epsilon+\epsilon/(1-R)<4e^{b_*}$. The map is injective,
so roots in the $w$ disk correspond to distinct locations, with the same
multiplicities, in this fixed-height region of the $z$ plane.

For each side $x$ use all zeros $\alpha$ of $Z_x(z(w))$ in $|w|<R$,
with multiplicity. For $0\le w<R$ and $J=mh$, set
\[
 \begin{split}
 U(w,\alpha)&=\log|1-w/\alpha|-
       \log|1-\bar\alpha w/R^2|\\
 &\quad+\Re\sum_{k=1}^{J-1}
       \frac{(w/\alpha)^k-(\bar\alpha w/R^2)^k}{k},\\
 T_x(w)&=\sum_\alpha U(w,\alpha),\qquad
 D_x(w)=Q T_x(w)-T_{qx}(w).
 \end{split}                                                            \tag{H}
\]
All torus sums in (H) are separate. Each zero set is finite. In fact
it has at most $48x^4(b_*+4)$ members counted with multiplicity.
All its $z$ images have modulus less than $r=b_*+4$. On $|z|=2r$
one has $\log|Z_x(z)|\le24x^4r$, since $0\le A\le12x^4$.
Jensen's formula at zero therefore bounds the count in $|z|\le r$
by $24x^4r/\log 2$. A limit from larger radii handles boundary zeros.

For each $\alpha$ divide $Z_x(z(w))$ by the disk factor
\[
 B_\alpha(w)=\frac{|\alpha|}{\alpha}
       \frac{R(\alpha-w)}{R^2-\bar\alpha w}.
\]
Its modulus is one on the circle, and $B_\alpha(0)=|\alpha|/R$.
The quotient has an analytic logarithm $g_x$ on the disk, real at zero.
On its boundary $\Re g_x\le12x^4$ since
$\Re z\ge\log(1-\epsilon/2)>-1$. The same bound holds inside by
the maximum principle, and $\Re g_x(0)\ge0$.
For $k\ge1$ the $k$-th Taylor coefficient of $g_x$ has modulus
at most $24x^4/R^k$. Indeed its product with $r'^k/2$ is the
$k$-th Fourier coefficient of $\Re g_x$ on $|w|=r'<R$. Subtracting
the constant $12x^4$ and taking the mean absolute value gives the
bound, by the mean value identity and then $r'\uparrow R$.
For $w=w(b_i)$ we have $1-w/R\ge\delta/2$. The tail from degree $J$
of each analytic logarithm costs at most
$48x^4\delta^{-1}\exp(-J\delta/2)$.

On the real segment use $\log|B_\alpha(w)|$. Subtract its constant
and its Taylor polynomial of positive degrees below $J$. The result is
exactly $U(w,\alpha)$, by the series at zero for the two log factors.
There are no real zeros, since Wilson weights at real coupling are
positive. The corresponding polynomials of the full log cancel in
each cubic defect by the order $4x$ just cited and by $J\le x$.
For $n=mh$, this proves
\[
 \left|(\Phi_{K+1}-\Phi_K)(m)-
   \big[D_{Ln}(w(b_{K+1}))-D_n(w(b_K))\big]\right|
 \le96Q(1+L^4)m^4h^4\delta^{-1}e^{-mh\delta/2}.                     \tag{I}
\]
The full-tail slope gives $b_*\le\tfrac12\log h$ eventually, since
$11/(3\pi^2)<1/2$. Thus $\delta\ge\epsilon h^{-1/2}$. The explicit
onset test
$96(1+L^4)h^{73/2}\exp(-\epsilon\sqrt h/2)\le\epsilon$
then makes (I) at most $Qm^4h^{-32}$, simultaneously at every side.
Equation (I) estimates the analytic remainder even when the strip
contains zeros. The signed terms in (H) can be large.

**PROVED.** The half-height of the strip can be any fixed
$W>11/(6\pi)$. Set $\sigma=2W/\pi>c_0$,
$\epsilon_\sigma=r_0^2/[64(1+\sigma)^2]$, and use
$z=\sigma\log(1+\epsilon_\sigma w/(1-w))$. In the inverse map replace
$b$ by $b/\sigma$. The same estimates give $\Re z>-1$ and
$|z|\le2\sigma\sqrt{\epsilon_\sigma}<r_0$ whenever $\Re z\le0$.
All contributing zeros therefore lie in
$0<\Re z<b_*+\sigma\log4$, $|\Im z|<W$.
With $\gamma=(1+c_0/\sigma)/2<1$, the calibrated slope gives
$\delta\ge\epsilon_\sigma h^{-\gamma}$ eventually. Substitution in
(I) proves the same $Qm^4h^{-32}$ bound as soon as
$96(1+L^4)h^{36+\gamma}\exp[-\epsilon_\sigma h^{1-\gamma}/2]
\le\epsilon_\sigma$. This test holds eventually at each fixed $W$.

## Missing lemma and summary

**OPEN (required lemma).** Fix the release witnesses, reference calibration,
$k_T$ and integer $q\ge2$ of rows 2065 and 2070. The required assertion
is that there exist $0\le C_*<\infty$ and $K_*\ge k_T$, independent of $m$, such that for **every**
$K\ge K_*$ and every integer $1\le m<h^5a_K$ with
$\ell=mL^{-k_T}$ admissible,
\[
 |\mathcal P_{b_{K+1},Lh}^{[K]}(m)-
       \mathcal P_{b_K,h}^{[K]}(m)|\le Q C_* m^4h^{-2}.              \tag{J}
\]
Both $\mathcal P$'s use row 2070's common cubature for the pair
$K,K+1$. Within each $\mathcal P$ the large torus has its own
adjoint sum and period tests. Equivalently, with a finite change in
$C_*$, replace the left side by
$|D_{Lmh}(w(b_{K+1}))-D_{mh}(w(b_K))|$ for each permitted common
radius $R$. Formula (I) and row 2070's raw-to-adjoint bound give a
normalized difference at most
$[1+\tfrac72(1+L^{-32})]h^{-32}$ between these two tests.
Together (J), (G), and the earlier large-side estimates would give
M2b for this calibrated SU(2) pressure scalar. [Row 2070, (14)–(16)](gap-onecell-astra62.md#L627)

**Summary.** Bałaban's weak-run bounds give explicit scale powers for
old regular terms and include the large-field operations. The marginal
is extracted within each run. The estimates located here supply no
two-cutoff rate for the unnormalized vacuum defect at the two calibration
roots. Retaining the cut-chain integral and comparing two Gaussian tilings
proves the full-field rate on a new growing interval. At fixed physical
sides (I) bounds the analytic remainder. The zero sum in (H), or
equivalently the adjoint comparison in (J), remains open. These are hand
proofs in a research note. No sampled or machine-evaluated quantity is
used as evidence.

RESULT: PROVED by hand, pending review, row 2070 (16) for $h^5a_K\le m<h^5v_K$ with (G), and the fixed-strip remainder (I) for every side. OPEN for $1\le m<h^5a_K$, including fixed $m$. M2b and the Clay mass gap remain open.
