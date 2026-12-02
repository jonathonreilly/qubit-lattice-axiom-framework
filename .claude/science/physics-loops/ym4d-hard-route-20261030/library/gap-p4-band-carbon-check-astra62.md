## Repo search

Row 2082. Codex, assigned gpt-6.2-astra xhigh. Checked the six named claims of Carbon's row 2078 line by line at `e40299eff`. Research text. This check grants no status. Library and Lean paths below are relative to the lane.

- **CITED.** I searched Markdown and TeX on `origin/main`, `pr/10114`, `pr/10133`, `pr/10134` and `pr/10141` for one-wall stiffness, H_1w, P4-1W-BAND, cross-wall decoupling, multi-slab Weyl, rough-pin inflation or blowup, and zero-wall-loss Frullani. The only narrow hits were `UIR2_55.md` line 144 under `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/` on PRs 10114 and 10133. There $h_1w$ is a linear response applied to $w$. It has no wall Hessian. The search outside the lane in the pinned checkout found no matching research text.
- **CITED.** Broader terms included Schrödinger functional, wall Casimir, spectral purity telescope or defect, Frullani and CubicSeedAlong. On main, `research/mass-gap/library/prior/gap-fullread-1.md` §8 (row 714) records Lüscher, Narayanan, Weisz and Wolff's lattice minimum theorem for SU($N$), fundamental-domain angles and $TL/a^2>(N-1)\pi^2\max(1,N/16)$. Row 720, `research/mass-gap/library/gap-phys-seed.md`, Q6, identifies the slab response as a boundary matrix element of the transfer. Its relation to the full periodic thermal trace needs an estimate. The same file's Lemma Z3, step 1, already gives the four-term thermal telescope for dilation two. The search for “doubling defect as four thermal terms” recovered that proof.
- **CITED.** The November 8 inventory, `library/prior/repo-search-2026-11-08.md` §2, identifies the free hypothesis $|R_j(p,q)|\le C(a/a_j)^4$ in `research/ym4d/library/tp1.md` on PR 10141. In `library/sa-index/` the narrow wall and Frullani terms had no hit. Chunk 02 leads to GL8, the positive periodic trace $Z_s=\operatorname{Tr} T^s$. Chunk 19 and `obligations.md` lead to RF10, the weak lattice running coefficient and its bounded partial-sum error. CA-I quotes Bałaban's CMP 109 (1.22), Theorem 3, and CMP 116 (2.41) for the latter estimate. These sources supply the trace and the weak benchmark in their own regimes. Credit to Ethan Sussman and Levent Alpoge, with Claude and Codex, for the account, and to Tadeusz Bałaban for the cited papers. [Outline GL8](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2315-L2335) · [Outline RF10](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L20348-L20363) · [CA-I](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L3882-L3930) · [Bałaban source record](lit-balaban.md)
- **CITED.** The row-specific prior note is absent. The registry search found no competing check. Rows 2048/2059 fix the seed tolerance and side in §0a. Section 0b imports the wall and neutral-sector checks of rows 2074 and 2076. Row 2083 owns the attack on the open band estimate. The six checks below concern the statements in [row 2078](gap-p4-band-carbon.md).

## 1. Theorem 3.1 — HOLDS for the finite-box statements

**PROVED.** Take normalized Haar measure on every free link of the unanchored slab. The periods $N_t,n,p_1,p_2$ can each be one. Use the normalized real trace of the given faithful unitary representation and its unit Lie algebra generator $H$. A constant change of frame at either wall fixes the other wall. Thus the free energy $W(X,Y)$ is separately invariant under conjugation in its two arguments. Its first derivative in either argument and its mixed bilinear derivative at $(0,0)$ vanish by averaging that argument. Indeed $\int\mathrm{Ad}_gH\,dg=0$ for every compact connected group with simple Lie algebra. This step allows any plaquette profile. Time reflection of the profile makes the two diagonal Hessians equal to a common $u$. A full-speed move costs $(aT)^2u/V$. Opposite half-speed moves cost $(aT)^2u/(2V)$. This is the exact $H_{\rm 1w}=2H_{\rm 2w}$ of row 2074, item 1. It requires equal diagonal Hessians for the two walls. [Check of row 2068](gap-p4-slab-carbon-check-astra62.md)

**CITED, fixed-box limit.** For homogeneous $\beta$, row 2074, item 1, also supplies the missing fluctuation estimate behind the classical interpolation. After removal of the temporal gauge variables there is one Haar relative frame. At zero source the remaining minimum has positive normal Hessian. Translation by the harmonic lift gives $s_E=O(|z|^2)$ in the normal variables for $s=S/\beta$, so $\beta\,\mathrm{Var}(s_E)=O(\beta^{-1})$. The averaged direct term gives $H_{\rm 2w}/\beta\to1/2$. The exact factor of two gives $H_{\rm 1w}/\beta\to1$. Differentiate at zero field at finite coupling first. The constants can depend on the box. These leading limits alone give no coefficient for a difference of stiffnesses at two heights. The finite identity halves any common expansion coefficient for the two-wall move. Identifying the full one-wall one-loop slope requires the hypotheses in item 3.

**PROVED, anchor-free start.** At $N_t=1$ the one-wall move differentiates just $nA$ temporal-electric squares, $A=p_1p_2$. Write $B=d\rho(H)$, so $\operatorname{Tr}(B^*B)/d_\rho=1$. For unitary $U$, $|\operatorname{Tr}(B^*BU)|\le\operatorname{Tr}(B^*B)$ by diagonalization of $B^*B$. Each square thus costs at most $a^4\beta_p$ in the direct second derivative. The second derivative of minus log mass subtracts the score variance. Division by $V=nAa^4$ gives $H_{\rm 1w}(a,S;\beta)\le b$ for $0\le\beta_p\le b$ on every spatial box. The argument needs no translation symmetry and no pin. For a single site in each direction with homogeneous SU(2) weight the moving plaquette has trace $\cos(a^2 E)$, so the bound is sharp.

## 2. Theorem 3.2 — HOLDS

**PROVED.** Keep the spatial box fixed, use a profile invariant under unit time shifts and split each spatial weight into its two half weights. The positive symmetric kernel $T$ gives $k_d(\theta,z)=T^d(U_\theta,z)$. A rotation of the source wall alone fixes every specified far slice $z$. The same adjoint average as in item 1 gives $k'_d(0,z)=0$ pointwise. Thus $u_d(z)=-k''_d(0,z)/k_d(0,z)=-(\log k_d)''(0,z)$. The unit-height direct bound also gives $u_1(z)\le bnA$ at each $z$.

For integers $d\ge1$ and $L\ge2$, sew at time $d$. Symmetry gives the return kernel $k_{(L-1)d}(0,z)$. The two half weights restore the full spatial weight of the cut. In particular the probability at zero source is
$$
 P(dz)=\frac{k_d(0,z)k_{(L-1)d}(0,z)}{T^{Ld}(\mathbf1,\mathbf1)}\,dz.
$$
Only the first kernel depends on the wall angle. Compactness and smoothness allow two derivatives under the integral. At height $D$ the field-to-angle factor divided into the volume is $(Da^2)^2/(DnAa^4)=D/(nA)$. Applying this at $d$ and $Ld$ proves (3.6),
$$
 H_{\rm 1w}(da,S)-H_{\rm 1w}(Lda,S)
 =\frac d{nA}\{u_d(\mathbf1)-L\,\mathbb E_P u_d\}.
$$
For the retained coordinate $w=\pi_d(z)$, the outer average of $(Ld/nA)\mathbb E_P[u_d\mid w]$ uses the pushforward $\pi_{d*}P$. It equals $H_{\rm 1w}(Lda,S)$. Row 2067's SU(2) coordinates preserve the reference Haar volume. Conditional expectation itself only needs a measurable observation. Neither equality supplies a sign for the difference. [Row 2067, face coordinates](gap-p4-slab-astra62.md) · [Row 2071, transfer and running ceilings](gap-p4-iter-astra62.md)

## 3. Theorem 4.1 — HOLDS WITH CORRECTION in the Gaussian density limit

**PROVED.** Equation (4.1) holds for the coefficient defined by row 2064's charged slab determinant in four dimensions. Take the Gaussian term with the common transverse constant sector removed in the finite regulator, then use the continuum spatial density. The electric momentum $k$ ranges over the line, and the same transverse cutoff $|p|\le\Lambda$ applies at both heights. Moving the time origin from the middle of the slab to its end translates $k$ in each charge sector. The translation preserves this integral. A finite periodic momentum sum need not be invariant under that translation. [Row 2064, (1), (4) and (7a)](gap-net-screen-astra62.md)

Write $D=H^{\rm Gauss}_{\rm 1w}(h;\Lambda)-H^{\rm Gauss}_{\rm 1w}(Lh;\Lambda)$. Set $f(x)=x^2g^{\rm slab}_1(x)/(2\pi)$, $g_1=11c_H/(24\pi^2)$, and $X=h\Lambda$. The kernel is radial. At unit height and $K=(k^2+|p|^2)^{1/2}\le5$, the Dirichlet Green kernel is bounded and the Neumann kernel is $O(K^{-2})$. The extra $k^2$ on its square gives an integrand $O(K^{-2})$ in (1). At $K\ge5$ both kernels are bounded by $C e^{-K|t-v|}/K$. Integrating the product and the term with $k^2(t-v)^2$ gives $O(K^{-3}+k^2 K^{-5})$. Thus the $k$ integral is $O(1/|p|)$ near $p=0$, and $f(x)=O(x)$ there. At $x\ge4$, (7a) gives $0<g_1-f(x)\le9\pi g_1/(22x)$.

With an infrared cutoff $\varepsilon>0$, radial scaling gives the difference as
$$
 \int_X^{LX}f(x)\frac{dx}{x}
 -\int_{h\varepsilon}^{Lh\varepsilon}f(x)\frac{dx}{x}.
$$
The lower integral vanishes as $h\varepsilon\to0$. For fixed integer $L\ge2$ and $X\ge4$, the remaining gain $D$ satisfies
$$
 0< g_1\log L-D\ \le\ \frac{9\pi g_1}{22X}\frac{L-1}{L}.
$$
Zero loss means the limit $X\to\infty$ with the lower endpoint removed. At fixed $h$, taking the ultraviolet and infrared limits of this **difference** in either order gives $g_1\log L$. If instead $h\to\infty$ with $0<\varepsilon<\Lambda$ fixed, both integrals tend to $g_1\log L$ and their difference tends to zero. If $h\Lambda$ stays finite, the loss stays positive. If each height instead uses its own cutoff with the same product $h\Lambda$, radial scaling gives exactly zero difference. Equation (4.1) concerns a common regulator and gives no estimate at the first lattice step on a finite Wilson cube.

**PROVED, correction to the displayed arithmetic.** For $h=L^m h_{\rm ref}$ and $\Lambda=2\pi/h_{\rm ref}$ the loss is at most $9g_1(L-1)/(44L^{m+1})$. For $L=2$, divide $9/88$ and $9/176$ by $\log 2>56/81$. The retained fractions exceed $4199/4928$ and $9127/9856>37/40$, respectively. In the last line of Carbon's proof the divisor with $9/176$ must be $56/81$ when bounding $1/\log 2$. The theorem's two fractions stand. These estimates alone assign no weak-step error to the interacting observable on the boxes in (5.5).

## 4. Theorem 5.1 — HOLDS for the bounds. The proposed all-sector exit is R2

**PROVED.** On the homogeneous untwisted slab with $n\ge3$ sites on each side, the two wall groups act separately in the electric-direction transfer. Row 2072 gives $4H_{\rm 2w}=\sum p_{\pi,\sigma}(c_\pi+c_\sigma)$, with dimensions and multiplicities in the trace fractions. Its (10) gives $c_\pi\ge c_*=c_{\rm ad}/(4\dim\mathfrak g)>0$ for a nontrivial irrep. Item 1 thus gives $1-p_{\mathbf1,\mathbf1}\le 2H_{\rm 1w}/c_*$. For SU(2) in the quaternion metric the allowed nonzero pairs have even $l+m$ and cost at least two, so $1-p_{00}\le H_{\rm 1w}$. These constants use the cube normalization in row 2072 and the same representation metric as item 1. The small-mixed-coupling application uses row 2076's intervals. For $n\ge4$, $H^{(\gamma)}_{\rm 1w}\le1/4$ and $0\le\gamma\le v_{\rm paid}(\beta,n)$ give $\Phi_\gamma(4n;256)\le1/8+2^{-22}$. The late isotropic endpoint needs the rest of the interpolation. [Row 2072, (1), (9), (10), (13)–(15)](gap-exit-astra62.md) · [Check 2076, items 1–3](gap-exit-check-astra62.md)

**PROVED.** For the periodic, axis-symmetric Wilson law, let $\Sigma_r=(qN)^r N^{3-r}$ denote the three rectangular periods, $0\le r\le3$. Set $G_r(t)=\log(1+\Theta(t;\Sigma_r))$. Positivity and the trace formula give $G_r(t)\ge G_r(qt)\ge0$. Increasing one period multiplies the top-eigenvalue contribution by $q$ in the log and cancels it in the difference. The exact telescope is
$$
 \Phi(N;q)=\sum_{r=0}^3 q^{3-r}\,[qG_r(N)-G_r(qN)].
$$
Thus for integers $N\ge1$, $q\ge2$, the sum lies between $(q-1)\sum_r q^{3-r}G_r(N)$ and $q\sum_r q^{3-r}G_r(N)$. Use $G_r\le\Theta$ for (5.4). Row 720 already gives this four-direction decomposition at $q=2$. For each fixed spatial transfer, nonnegative eigenvalue ratios give $\Theta(4n;\Sigma)\le\Theta(n;\Sigma)^4$ by two squarings, and the same argument works for any number of doublings. In the test at $N=4n$, **form all four $\Sigma_r$ with $4n$** and hold them fixed while changing the time. A test on spatial sides $n,qn$ pays a different defect. [Row 720, Lemma Z3, step 1](gap-phys-seed.md#L287)

If all four tests at time $n$ are at most $1/q$, (5.4) gives $\Phi(4n;q)\le1+q^{-1}+q^{-2}+q^{-3}$. For $q=256$ this equals $16843009/16777216<85/54$. For $q=L^3$, $L\ge13$, it is less than $2<122/9\le(q-1)/162$.

**PROVED, R2 at the consumer's freely chosen side.** The two-sided bound above already identifies the weighted log thermal sums at time $N$ with the seed up to a factor $q/(q-1)$. The four tests at the shorter time are sufficient, with a different threshold. For SU(2) there is also a converse after a fixed enlargement of side. On a good even side $D\ge4$ with $\Phi(D;q)\le\tau=(q-1)/81$, $q\ge256$, row 2079's single-cutoff estimate (4), from CP and row 720's Z3, gives
$$
 n^4[p(n^4)-f_\beta]\le \tau/(2q^8),\qquad n=qD .
$$
Here $p$ is log mass per site and $f_\beta$ the bulk pressure. For any of the test boxes with periods $4n$ or $4qn$, positive transfer in each direction makes $p(n\times\Sigma)\le p(n^4)$ and $\log\lambda_0(\Sigma)/|\Sigma|=\lim_{t\to\infty}p(t\times\Sigma)\ge f_\beta$. Consequently
$$
 \log(1+\Theta(n;\Sigma))\le n|\Sigma|[p(n^4)-f_\beta]
 \le (4q)^3\,\tau/(2q^8)<1/(q+1)\le\log(1+1/q).
$$
This uses each cutoff separately and multiplies the original seed side by the fixed factor $4q$. It proves equivalence for existence of a positive even physical side on the CUB witnesses. It gives no converse at the identical side or inside a prescribed narrow rounding window. [Row 2079, (3)–(4)](gap-uvfix-astra62.md)

**CITED, missing physical step.** The numerator in $\Theta$ includes every periodic excitation. A small wall nonsinglet fraction supplies no upper bound on it. Row 2076, item 2, exhibits excited wall singlets at every $\beta>0$ and a neutral spectator which preserves the wall response at zero while adding at least $(q^4-q^2)D^2\log(3/2)$ to the periodic defect. This rules out a universal wall-only exit in classes closed under that product. Pure isotropic Wilson could still supply a relation from its action. Row 2072's local mixing input (11) is one such open R1 estimate. Assuming endpoint thermal purity directly gives R2. [Frozen tree, §0b S2](gap-crux-skeleton-combined.md)

## 5. Theorem 5.2 and §6.1 — HOLDS WITH CORRECTION as a conditional bridge

**PROVED, order of choices.** Fix admissible odd $L\ge13$, the release parameters and the SU(2) witnesses. Use the same strictly increasing $K_j$, the positive $\beta_j=\mathrm{betaAt}(L,M,K_j,g_0)$, the matching cutoff states $\nu$ and the centered moments of $S$ throughout. Require $\beta_j/(K_j\log L)\to g_1=11/(3\pi^2)$ on these witnesses. The full release witnesses contain this slope. The four fields of Inputs are strict increase, positive couplings, the volume-limit states and convergence of centered moments. The slope must accompany those four fields for the bridge. Fix $q=L^3$ and $\tau=(q-1)/81$, with both budget shares $\tau/2$, before inspecting candidate exits. [Release witnesses](../lean/gapchain/GapChain/Stage0.lean#L298) · [CUB definition and consumer, rows 1930/1932](../ym4d-term/GapChain/CubicSeed.lean#L170)

**GUESSED, exact open lemma P4-1W-BAND.** For these calibrated data there exist integers $r_0,J_0\ge1$, $j_0\ge0$, a threshold $h_e>0$ and $0<\eta_0\le1/3$. Put $s=L^{r_0}$, $\kappa=(2/3+\eta_0)g_1$ and $\Delta=\kappa\log s$. For **every** $j\ge j_0$, **every** $J\ge J_0$ and **every** $1\le m\le J$, put $B=s^J$, $d=s^{m-1}$ and $H_d=H_{\rm 1w}(d a_{K_j},B a_{K_j};\beta_j)$. The same spatial $B^3$ is used from height $1$ to $B$. The two required estimates are

1. If $H_d>h_e+\Delta$, then
   $$
   \frac d{B^3}\left[u_d(\mathbf1)-s\,\mathbb E_{P_{d,(s-1)d}}u_d\right]\ge\Delta.
   $$
2. If $H_d\le h_e+\Delta$, including equality and all later visits below the threshold, then $H_{sd}\le h_e$.

By (3.6) these two clauses are exactly $H_{sd}\le\max(h_e,H_d-\Delta)$. This equivalence leaves the estimate itself open. The box stays fixed during sewing. A version with a change of spatial period at each step would need a separate comparison.

**PROVED, original carry.** Bind the free box variable in H-M4-1W. With the same $h_e$, there must be a fixed integer $C_{\rm exit}\ge1$ and a common $j_1\ge j_0$ such that the exit implication holds at each late $j$ for the boxes used below (the uniform formulation is for every $J\ge J_0$). At $H_B\le h_e$ its output is the full untwisted periodic defect at the same $\beta_j$, bounded by $\tau/2$ on **every even** side in $[C_{\rm exit}B,C_{\rm exit}B+2L^{K_j}]$. The proof uses only its actual rounded side. Item 4 tests multiples of four. An even multiple of $L^{K_j}$ in this interval need not be a multiple of four. An exit supplier using that test must also provide a compatible rounding and window. Row 2072's local exit uses $q=256$ and output side $4n$. Applying it at $q=L^3$ on the rounded side requires another estimate.

Set $J_j=\max(J_0,\lceil\beta_j/\Delta\rceil)$ and $B_j=s^{J_j}$. The start in item 1 and induction over real stiffnesses give $H_{B_j}\le\max(h_e,\beta_j-J_j\Delta)=h_e$. Choose
$$
 n_{*,j}=2\left\lceil C_{\rm exit}B_j/(2L^{K_j})\right\rceil,\qquad N_j=n_{*,j}L^{K_j}.
$$
This is an admissible even side in the stated window. With $r=g_1/\kappa=3/(2+3\eta_0)$, for each $\epsilon>0$ one has $n_{*,j}\le 2+C_\epsilon L^{(r-1+\epsilon)K_j}$ eventually. This follows from $B_j\le\max(s^{J_0},s\exp(\beta_j/\kappa))$. Write $\phi_K(n)=\Phi_{\beta_K}(nL^K;q)$. Assume H-M2b in the form $|\phi_{K+1}(n)-\phi_K(n)|\le C_U(nL^{k_T})^4L^{-2(K-k_T)}$ with common $C_U,k_T$ for all integer depths $K\ge k_T$ and all admissible sides used in the sum. The **whole** tail at $n_{*,j}$ costs at most
$$
 \frac{C_U L^{6k_T}}{1-L^{-2}}n_{*,j}^4 L^{-2K_j}
 \ \le\ C'\big[L^{-2K_j}+L^{(4r-6+4\epsilon)K_j}\big].
$$
Here $4r-6=-18\eta_0/(2+3\eta_0)<0$. Choose $4\epsilon<6-4r$. At one sufficiently late $j_*$ the tail fits $\tau/2$. Freeze $n_0=n_{*,j_*}$ before any finer test. Then $\phi_{K_j}(n_0)\le\tau$ for every $j\ge j_*$. CUB requires this only frequently. With its Inputs it yields a mass gap at rate $\mathrm{gapRate}(2q n_0)$ and a unique vacuum for $\mathrm{centredOf}\,S$. This is the fixed observable on the chosen witnesses. [Row 2074, item 4](gap-p4-slab-carbon-check-astra62.md) · [Lean conclusion](../ym4d-term/GapChain/CubicSeed.lean#L205)

**PROVED, replacement of H-M2b.** Yes, through row 2079's implication (3),(10) $\Rightarrow$ (11). It has a different output side. Fix $k_T$ and $r-1<\gamma<1/2$, possible by the strict gain margin. Fix the admitted even-side family closed under multiplication by $q$ and the common onset $K_B$ **before** the exit. The family of all positive even physical sides admits the rounding above. In row 2079's notation put $h_K=L^{K-k_T}$, $Q=q^4$ and $\eta=\tau/(8Q)$. Input (10) requires **for each** admitted radius $u$, one choice which holds at **all** eligible $K=K_j\ge K_B$ with $u\le h_K^\gamma$:
$$
 P_u^{Qd_K}\ge (1+5\eta)^{d_K}P_R
 \quad\text{or}\quad
 P_{qu}^{d_K}\le (1+15\eta/2)^{d_K}P_R .
$$
Here the three finite Wilson polynomials of row 2079 are evaluated at the same actual root $\beta_K$, $R=q^{2+t_K}u$, $t_K=\min\{t:q^t\ge h_K^5\}$ and $d_K=(R/(qu))^4$. The choice may depend on $u$. Choosing again at each cutoff loses the carry.

Take $\epsilon<\gamma-(r-1)$ in the side bound. Eventually $m_j=n_{*,j}L^{k_T}$ obeys $qm_j\le h_{K_j}^\gamma$. Choose one such exit with $K_{j_*}\ge K_B$, $N_{j_*}\ge3$, and $m=m_{j_*}$ admitted. Its defect is at most $\tau/2$, inside the budget $\tau$ in row 2079 (3). At $u=qm$, (4) and the truncation error give $\widehat X_{K_{j_*}}\le33\eta/8<\log(1+5\eta)$. This excludes the first alternative at this radius. The second therefore holds also at all later witnesses. Equation (11) gives $\phi_{K_j}(q^2 n_{*,j_*})\le(61/64)\tau$ for every $j\ge j_*$. Freeze **$n_0=q^2n_{*,j_*}$**. This route requires one eligible exit and the still-open uniform choice (10). It does not furnish H-M2b's adjacent-cutoff rate. [Row 2079](gap-uvfix-astra62.md)

## 6. Proposition 2.1 and Theorem 2.2 — HOLDS for the three stated estimates

**PROVED, multi-slab limit.** There is a finite-coupling shortcut. Keep all $M+1$ full affine traces fixed, use homogeneous coupling and let each of the $M$ unanchored intervals have height $d$. The log mass adds over intervals. At zero field the Hessian of each interval in its two link angles is $u I_2$ by item 1, with the same $u$ on every interval. The pin angles on interval $r$ have speeds $a^2d(r-M/2)$ and $a^2d(r+1-M/2)$. Divide by $Md\,nAa^4$ to get the exact identity
$$
 h_d^{\rm unanch}(w_{\rm cl};\beta)
 =H_{\rm 1w}(da,S;\beta)\,\frac1M\sum_{r=0}^{M-1}
    \big[(r-M/2)^2+(r+1-M/2)^2\big]
 =H_{\rm 1w}(da,S;\beta)\frac{M^2+2}{6}.
$$
The last equality uses the mean square $(M^2-1)/12$ of $r-(M-1)/2$. Apply the fixed-box limit in item 1 once. This proves (2.1) for every $M,d\ge1$ and compact connected simple $G$, with no need for a Weyl element reversing $H$. Fix the box and differentiate first. Minimizing the action at nonzero field can select a relative frame and give a different answer, as row 2074 showed for opposite SU(2) walls.

**PROVED, rough full-face pin.** Use homogeneous SU(2), $H=i$, $b>0$, $N_t\ge3$, $n\ge1$, $p_1,p_2\ge2$, and the same transverse frame construction in every electric column. Row 2077 already proved the magnetic lower bound by the spatial transfer method. Its (7) gives at least $b(N_t-1)(N_t-2)/12$ for its cubes with $N_t\ge8$. Carbon's coefficient $1/36$ has the larger rectangular domain. To check it, set the vertical raw links to one and the horizontal ones to the quaternion $j$ on odd transverse rows and to one elsewhere. Tree transport, the scalar Poisson solve and the Cayley correction preserve the circle in $\operatorname{span}(1,j)$. Thus the corrected plaquette products on $2\lfloor p_2/2\rfloor p_1\ge2A/3$ squares remain $\pm j$.

On each such square project its four oriented edge factors onto $\operatorname{span}(1,i)$. Their product lies in this plane at distance at least one from $\pm j$. Telescoping products of contractions gives $\sum_{\partial p}|Q_e^\perp|\ge1$, hence $\sum_{\partial p}|Q_e^\perp|^2\ge1/4$. Each edge occurs twice in the sum over all transverse squares. Therefore $\sum_e |Q_e^\perp|^2\ge A/12$. Repeat the pin in each electric column and on each internal time slice, with corrected electric links one. At speed $v_k=a^2(k-N_t/2)$, the magnetic curvature is $4bn\sum_e|Q_e^\perp|^2\sum_k v_k^2$. The temporal integral cannot lower it. In each layer its factor is $\operatorname{Tr}[(P U_E)^n]$ with $P\ge0$ trace class, $U_E$ unitary, $U_0=1$. This follows by splitting the central electric convolution around the positive transverse weight. Trace Hölder bounds its modulus by $\|P U_E\|_n^n=\operatorname{Tr}P^n$, including $n=1$. The positive factor attains a maximum at zero. Since $\sum_{k=1}^{N_t-1}v_k^2=a^4N_t(N_t-1)(N_t-2)/12$, division by $V=N_t nAa^4$ gives $\sup_{w_0} h_0^F(w_0)\ge b(N_t-1)(N_t-2)/36$. This lower bound concerns the supremum with every internal face pinned and moved. It does not charge the integrated interior of the one-wall start. [Row 2067, frame construction](gap-p4-slab-astra62.md) · [Row 2077, (1) and (7)](gap-p4-band-astra62.md)

**PROVED, section ceiling.** At any child spacing $d\ge1$, rotate one electric section of a full plane completely released by the parent. The flow $D$ preserves Haar volume along that fiber and fixes the parent pin $y$. Integrating $D(Z_{\rm child}D\log Z_{\rm child})$ gives $\mathbb E[J^2\mid y]=-\mathbb E[D^2\log Z_{\rm child}\mid y]$. Lift the rotation with the transverse frames and the other raw links fixed. It touches $2A$ magnetic squares with two rotated factors, hence second derivative at most $4b$ in magnitude per square. The $2A$ temporal squares have one such factor each, hence cost at most $b$ each. The conditional score variance enters the negative log Hessian with a minus sign. This proves the upper bound $10bA$ for every parent pin in this full-face tower, independent of $d$. It is an upper bound for one section score. It gives no decrement for the stationary cut. [Row 2071, section rotation and (B)](gap-p4-iter-astra62.md)

**Verification.** PROVED denotes the hand implications above in their stated domains. CITED identifies inputs. ARGUED denotes a proposed use. GUESSED marks an open estimate. The lead replayed the nine statements in [BandP4.lean](../ym4d-p4-band-carbon/BandP4.lean) under Lean 4.36.0 after a comment fix. The file imports Init, uses kernel proofs including explicit finite arithmetic, and uses no native evaluator. The reported axioms are at most propext, Classical.choice and Quot.sound. Its integer recurrence, sample sums and rational comparisons have that scope. The group integrals, limiting estimates and physical exit are outside those statements. I used the lead's replay record without a local replay. Each inference in this check has a written proof or a cited input.

**ARGUED.** The fixed-box $H_{\rm 1w}$ has an anchor-free bare start and an exact sewing formula. It is a candidate for the engine. Using it to produce a seed still needs the two band clauses, a Wilson-specific neutral-sector exit at the rounded side, and a carry on the same witnesses.

RESULT: (1) HOLDS for the wall derivatives, fixed-box limits and bare start. (2) HOLDS for fixed-box sewing and conditioning. (3) HOLDS WITH CORRECTION for the Gaussian density coefficient and the stated order of limits. (4) HOLDS for the nonsinglet and telescope bounds, R2 as an all-sector exit. (5) HOLDS WITH CORRECTION for the conditional bridge with matched witnesses, rounded exit and either carry. (6) HOLDS for the multi-slab limit, rough-pin lower bound and one-section ceiling.
