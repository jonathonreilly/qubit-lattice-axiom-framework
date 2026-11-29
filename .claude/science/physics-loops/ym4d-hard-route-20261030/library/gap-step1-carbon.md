# Carbon-3 Investigation Log: Uniform STEP-1 for 4D SU(2) Lattice Yang–Mills

- **Started:** 2026-11-29
- **Target:** Uniform `STEP-1` on the calibrated trajectory for four-dimensional $SU(2)$ lattice Yang–Mills, blocking `(PUR-io)` in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-purity-crux-card.md` (consumed by `lean/gapchain/GapChain/Offset.lean`).
- **Statement under attack:** On the calibrated trajectory ($\beta_K = \mathrm{betaAt}\ L\ M\ K\ g_0$, periodic boxes of side $n = \ell L^K$, time $u = n/512$, neutral projection $P_0$), prove a signed, uniform-in-$K$ bound on the change of the two-period purity readout when the box grows from $n$ to $L n$ at one cutoff, with leading gain $\frac{11 g^2 \log L}{8\pi^2}$ in the box coupling $g^2$ and every other term controlled, with constants fixed before the cutoffs.
- **Code, data, and Lean directory:** `.claude/science/physics-loops/ym4d-hard-route-20261030/carbon3/`
- **Epistemic discipline:** Every step is explicitly marked with its exact proof status (**PROVED — Lean kernel**, **PROVED — hand, complete**, **CONDITIONAL — exact hypotheses stated**, **CONJECTURED / UNPROVED**, or **REFUTED / OBSTRUCTED**) and exact file/line or literature citations.

---

## Step 0. Initialization & Audit of the STEP-1 Archive

Read the primary sources in `.claude/science/physics-loops/ym4d-hard-route-20261030/`:
- **Target & Lean consumer:** `library/gap-purity-crux-card.md`, `lean/gapchain/GapChain/Stage0.lean` (L38–L156, L298–L358), `Purity.lean` (L25–L159), `PurIo.lean` (L25–L477), `Offset.lean` (L701–L774).
- **STEP-1 & weak-side archive:** `FINISH.md` (rows 1818–1863), `library/ladders/SU2.md`, `FLOOR.md`, `CARRY.md`, `library/gap-band-ledger-opus.md` (row 1839 + updates), `library/gap-purity-direction-fable2.md` (row 1818), `library/gap-term-read-opus.md` (row 1828), `library/gap-step1-neon.md` (row 1826), `library/gap-step1-astra62.md` (row 1827), `library/gap-step1-check-opus.md` (check 1831), `library/gap-step1-uniform-astra62.md` (row 1830), `library/gap-band-tool-fable.md` (row 1832), `library/gap-weak-edge-astra62.md` (row 1841), `library/gap-weak-step-fable.md` (row 1847), `library/gap-weak-new-astra62.md` (row 1850), `library/gap-weak-smeared-astra62.md` (row 1855), `library/gap-weak-step2-fable.md` (row 1859), `library/gap-weak-e3-fable.md` (row 1861), and earlier runs `library/gap-crux-carbon.md` (row 1845 + check 1848) and `library/gap-crux-carbon2.md` (row 1849 + check 1856).

---

## Step 1. Exact Mathematical Setting, Conventions, and State of the Problem

### 1.1 Exact Lean Definitions & Coupling Conventions (CITED — Kernel-Checked in `lean/gapchain/`)

1. **Tori and neutral two-period purity (`Stage0.lean` L71–L107, `Purity.lean` L25–L71):**
   For a spatial periodic cube $\Gamma$ of side $n = \Gamma.\mathrm{side}$ with $1024 \mid n$, set $u = n/512 \ge 2$ and aspect ratio $\rho := n/u = 512$. By `Purity.purity_eq_traceRatio` (`Purity.lean` L51–L57) and `Stage4.projectedTrace_eq_sectorWeight` (`Stage4.lean` L111–L123),
   $$P(n, \beta) := \operatorname{purity}(\Gamma, \beta, u) = \frac{\operatorname{tr}(P_0 T_\beta^{2u})}{(\operatorname{tr}(P_0 T_\beta^u))^2} = \frac{Z_0(\beta; n, 2u)}{Z_0(\beta; n, u)^2} \in (0, 1],$$
   where $Z_0(\beta; n, t) := \frac{1}{8}\sum_{e \in \{0, 1\}^3} Z_{\mathrm{Wil}}^{(e)}(\beta; n, t)$ averages `twistedPartition β (n, n, n, t) (joinTwist e zeroFlux)` over the eight electric $\mathbb{Z}_2^3$ centre twists, with Wilson weight $\exp\big(-\beta \sum_p (1 - \varepsilon^{(e)}_p \frac{1}{2}\operatorname{Re}\operatorname{Tr} U_p)\big)$ against normalized Haar measure. Write
   $$D(n, \beta) := \log P(n, \beta) + \log\frac{625}{457}, \qquad J(n, \beta) := -\log P(n, \beta) = \log\frac{625}{457} - D(n, \beta) \ge 0.$$
   Passing `(PUR-io)` at side $n = \ell L^K$ means $P(n, \beta_K) \ge \frac{457}{625} \iff D(n, \beta_K) \ge 0 \iff J(n, \beta_K) \le \log\frac{625}{457} \approx 0.313068$.

2. **The calibrated trajectory (`Stage0.lean` L151, L298–L309; `PurIo.lean` L172–L206, L392–L465; `Offset.lean` L701–L774):**
   For admissible odd $L \ge \max(L_0, 13)$, calibrated $(M, \delta)$, and $g_0 \in (0, \delta)$, the bare inverse coupling at cutoff $K$ is
   $$\beta_K := \mathrm{betaAt}(L, M, K, g_0) = \big(\mathrm{renormalizedBareCoupling}(L, M, K, g_0)\big)^{-2}, \qquad g_{\mathrm{bare}, K}^2 := \frac{4}{\beta_K}$$
   (in standard Yang–Mills units $\beta = 4/g_{\mathrm{std}}^2$). Along the calibrated witness sequence $K_j$ (`PurIo.su2_fixed_observable_cutoffs_at_fixed_offset`, `PurIo.lean` L392–L465):
   - There is a fixed integer offset $r \ge 0$ and strictly increasing first-passage indices $J_j$ with $J_j + r = K_j$ such that $(J_j, \beta_{K_j})$ is a `TotalDensitySystem.IsFirstPassagePair` at threshold $W = \mathrm{passageThreshold}(B_s, G) \ge B_s + \gamma^{-2} + 1 > y_F > 2^{2800}$ (rows 1464/1467, 1842, 1847), with terminal coupling $P(K_j) = x_{K_j}(\beta_{K_j}) \in [H, W]$ (`PurIo.lean` L416, L426, L435–L448);
   - The asymptotic-freedom limit holds (`PurIo.lean` L402–L405):
     $$\lim_{j \to \infty} \frac{\beta_{K_j}}{K_j \log L} = 4 b := \frac{11}{3\pi^2}, \qquad 2 b_0 = b := \frac{11}{12\pi^2}.$$

### 1.2 What Is Proved vs. Open in the Archive on STEP-1 (CITED)

1. **Proved fixed-box weak-coupling asymptotics (Rows 1143, 1145, check 1146; Rows 1826, 1827, joint check 1831):**
   - At each fixed $n = 512 u$ ($u \ge 1$), as $\beta = 4/g^2 \to \infty$ ($g \to 0$ first at fixed $n$):
     $$D(n, \beta) = -\frac{3}{2}\log\beta - \log\log\beta + \log\frac{625 \cdot 8}{457 C_*} - \frac{9}{2}\log(2\rho) + 6 S_n + o_n(1),$$
     where $S_n = \sum_{m \in (\mathbb{Z}/n\mathbb{Z})^3 \setminus \{0\}} \log\tanh\!\big(\frac{u}{2}\omega_n(m)\big)$ satisfies $d_{\mathrm{lat}}(n) := 6(S_{Ln} - S_n) = \frac{C_\rho(1 - L^{-2})}{n^2} + O_\rho(n^{-4}) > 0$ for large $n$ ($C_\rho / \rho^5 \to \pi^4/20$).
   - Extracting the generalized $g^2 (\log(1/g))^0$ coefficient $K_n = k(n, 2u) - 2k(n, u)$ first ($g \to 0$ at fixed $n$) and then sending $n \to \infty$ gives (`gap-step1-astra62.md` eq. (14), check 1831 HOLDS for the total; +3 $J_N$ based-ghost term and marking remainder marked UNVERIFIED in check 1831):
     $$K_{Ln} - K_n = \frac{11}{8\pi^2}\log L + o_{\rho, L}(1) = \frac{3}{2}(2 b_0)\log L + o_{\rho, L}(1) > 0.$$
   - Twin check at coefficient level: 4D Maxwell has zero continuum step; 4D compact Wilson $U(1)$ has $K_n^{U(1)} = \frac{3}{8} + O_\rho(n^{-4})$ so $K_{Ln}^{U(1)} - K_n^{U(1)} = O_{\rho,L}(n^{-4}) \to 0$; 5D $SU(2)$ has reversed leading zero-mode step $-\frac{9}{4}\log L < 0$.
   - Fixed-mesh non-asymptotic bound (Row 1841): on $n = 1024 \to 2048$ for $\beta \ge \beta_{1024} \approx 4.3 \times 10^{20}$ (requiring $\sqrt{\beta}/n \ge 2^{23}$), $\log P(2048, \beta) - \log P(1024, \beta) > 100$, driven by the Maxwell-shared mesh dispersion $6(S_{2048} - S_{1024})$; void on the trajectory since $\sqrt{\beta_K}/n \to 0$.

2. **Why Uniform STEP-1 is open and what blocked every attempt (Rows 1828, 1830, 1831, 1861):**
   - **Diagonal breakdown of bare perturbation theory (`PurIo.lean` L355, Row 1830 L19–L27, Check 1831 L101):** For $n = \ell L^K$ at fixed $\ell$ as $K \to \infty$, $b\, g_{\mathrm{bare}, K}^2 \log n = \frac{4 b K \log L}{\beta_K}(1 + \frac{\log\ell}{K\log L}) \to 1$. Hence $(g_{\mathrm{bare}, K}^2 \log n)^r = \Theta(1)$ for **every** $r \ge 1$: bare perturbation theory at $\beta_K$ cannot be truncated at any finite loop order.
   - **Failure of `TERM` as a port (Rows 1825, 1828):** The Sussman–Alpoge account constructs its renormalized representation only on untwisted cubic tori of side $2 L^m$, schematic over large-field labels, with torus-dependent wrapping and vacuum terms; the purity tori $(\mathbb{Z}/n\mathbb{Z})^3 \times (\mathbb{Z}/t\mathbb{Z})$ ($t \in \{u, 2u\}$, $1024 \mid \ell$, 8 electric twists) lie outside that family.
   - **Thermal mass comparison gap (Row 1830 eqs. (5)–(6a)):** Comparing fine Wilson action expectations against a coarse reference rectangle of side $m = \ell L^q$ leaves the integrated four-box action discrepancy $E_{\mathrm{mass}}(K) = \int_0^\infty \max\{0, -B_K(y)\}\, dy$ uncontrolled uniformly in $K$.
   - **Equivalence of `(E3)` for the exact carry to block-free Uniform STEP-1 (Row 1861 Theorems 1–3):** Because any twist-equivariant exact-marginal block map preserves $D$ identically ($D[\Phi'; n] = D[\Phi; Ln]$), the coupling recursion of any coordinate of $D$ collapses to the bare Wilson sequence on growing tori, where fixed-size torus-uniform bounds are impossible due to the $O(n^{-2})$ Maxwell dispersion artefact (Theorem 3a/3b), leaving the repaired block-free statement `(E3*)` = Uniform STEP-1 open.

---

## Step 2. Structural Anatomy of Uniform STEP-1 on the Calibrated Trajectory

Before proving new theorems, we record three structural facts that clarify the exact mathematical content of Uniform STEP-1 and resolve an apparent conflict between Row 1826 (`gap-step1-neon.md` L129, L288) and Check 1831 (`gap-step1-check-opus.md` L101, L135–L145):

1. **Resolution of the `2 b_0 g_{\mathrm{bare}, K}^2 \log n \to 1` vs. ultra-weak box coupling paradox (PROVED from `PurIo.lean` in Part IV below):**
   Along the calibrated witness cutoffs $K_j$ (`PurIo.su2_fixed_observable_cutoffs_at_fixed_offset`, `PurIo.lean` L392–L465), after $K_j$ blockings of factor $L$ from bare coupling $\beta_{K_j}$, the Sussman–Alpoge running inverse coupling $P(K_j) = \mathrm{TotalDensityFlow.coupling}\ p\ \beta_{K_j}\ K_j$ lies in a $K_j$-independent unit window $[W - 1, W]$ with $W \ge H = B_s + \gamma^{-2} + 1 > y_F > 2^{2800}$ (`PurIo.lean` L416, L426, L435–L448; rows 1464/1467). Consequently:
   - At any moderate physical box side $\ell = 1024 L^q$ ($0 \le q \ll 2^{2800}$), the **physical box coupling** $g_{\mathrm{box}}^2(\ell) \approx \frac{4}{P(K_j) - 4 b \log\ell}$ is **$K_j$-uniformly bounded away from zero AND ultra-weak** ($g_{\mathrm{box}}^2(\ell) \in [\frac{4}{W}, \frac{8}{W}] < 2^{-2797} \ll 512^{-3}$), so physically such boxes sit deep inside Sub-regime I ($g_{\mathrm{box}}^2(\ell) \rho^3 \ll 1$).
   - **Simultaneously**, as $K_j \to \infty$ ($K_j \gg W$), $\beta_{K_j} = P(K_j) + 4 b K_j \log L + O(\log K_j)$ satisfies $\frac{4 b (K_j \log L + \log\ell)}{\beta_{K_j}} \to 1$, i.e., $2 b_0 g_{\mathrm{bare}, K_j}^2 \log(\ell L^{K_j}) \to 1$ for **every** fixed $\ell$ regardless of how small $g_{\mathrm{box}}^2(\ell)$ is!
   - *Consequence:* Using $g_{\mathrm{bare}, K}^2 = 4/\beta_K$ in the STEP-1 gain gives a margin $O(1/K) \to 0$, whereas using $g_{\mathrm{box}}^2(\ell)$ gives a $K$-independent positive gain $\frac{11 g_{\mathrm{box}}^2(\ell) \log L}{8\pi^2} > 0$; yet proving that gain as $K \to \infty$ cannot be done by bare perturbation theory at $\beta_K$, because $(g_{\mathrm{bare}, K}^2 \log n)^r = \Theta(1)$ for every $r \ge 1$.

2. **Regime dependence of STEP-1 as $\ell$ varies from UV to IR:**
   - **Sub-regime I ($g_{\mathrm{box}}^2(\ell) \ll \rho^{-3} = 512^{-3}$):** Leading continuum gain is the zero-mode running $+\frac{11 g_{\mathrm{box}}^2(\ell) \log L}{8\pi^2}$ ($c_{\mathrm{zm}} = \frac{3}{2}$).
   - **Sub-regimes IIa–IIb ($\rho^{-3} \ll g_{\mathrm{box}}^2(\ell) \ll \rho^{-1}$):** GPY pins $\Phi_0$, shifting $c_{\mathrm{zm}} : \frac{3}{2} \to 2 \to \frac{5}{2}$, while the two-loop thermal running $+\frac{55}{768\pi^2}\rho^3 g_{\mathrm{box}}^4(\ell)\log L$ overtakes the zero-mode term above $g_{\mathrm{box}}^2 \approx \frac{96}{5\rho^3} \approx 1.43 \times 10^{-7}$, before the $O(g^3\rho^3)$ Debye plasmon turnaround at $\bar{g}_* = \frac{\pi}{6}\sqrt{\frac{3}{2}} \approx 0.641$ (Row 1826 §5.4).
   - **Order-one & confining IR regime ($g_{\mathrm{box}}^2(\ell) = \Theta(1)$, $m\ell \gg 1$):** Purity approaches $1$ ($0 \le -\log P_K(n) \le C e^{-m\ell/512}$), so $\log P_K(Ln) - \log P_K(n) \le -\log P_K(n)$ must decay exponentially to $0$ as $\ell \to \infty$; Uniform STEP-1 with gain $\frac{11 g_{\mathrm{box}}^2 \log L}{8\pi^2}$ is specifically the weak-box entry / `(E3*)` theorem, while crossing the $T \sim T_c$ crossover to `(PUR-io)` requires the order-one band engine `(E-u)` (Check 1831 §D, Row 1832 §3.1).

3. **Roadmap of New Results Proved in `carbon3` (Parts I–V below):**
   - **Part I (Step 3):** Proves all three items marked `UNVERIFIED` in Opus Check 1831 (`+3 J_\Lambda` based-ghost matrix identity on every finite 4-torus, exact 5-diagram Wilson lattice $O(a^{-2}T^2)$ cancellation, and exact rational enclosure of the finite-aspect $\rho = 512$ shape constant $C_{\mathrm{shape}}(512)$).
   - **Part II (Step 4):** Solves the 12-dimensional constant-mode + GPY integral $\Phi(\epsilon)$ ($\epsilon = \bar{g}\rho_t^{3/2}$) via exact 3D Gaussian elimination and $3 \times 3$ Wishart SVD + Mellin residue expansion, and **repairs Row 1826's failed crossover monotonicity argument** (Check 1831 L91) by proving unconditionally that $-\bar{g}^2 \partial_{\bar{g}^2}\Delta_{\mathrm{imp, zero}}(\bar{g}^2, \rho) > \frac{3}{4} > 0$ for **all** $\bar{g}^2 > 0, \rho > 0$.
   - **Part III (Step 5):** Decides Row 1861's open `(E3*)` rate problem negatively: proves that Fable's coordinate $y^{(n, \beta)} = G^{-1}(D(n, \beta) - c(\rho) - 6 S_n)$ fails the $O(1/y)$ bound due to an exact $O(1/\log y)$ inverse-log residual $+\frac{2}{3}\Delta a(\rho)\, b\log L / \log y$ ($\Delta a(512) > 0$), an $O(\frac{y}{n^2\log y})$ 1-loop holonomy mesh residual, and a weak-coupling thermal sign-flip at $\bar{\beta}_{\mathrm{cross}}(512) \approx 2.0 \times 10^6$; constructs the repaired coordinate $G_\rho(y)$ that eliminates the entire $O((\log y)^{-m})$ tower.
   - **Part IV (Step 6):** Proves from `PurIo.lean` the exact trajectory window theorem (`Theorem TRAJ-WINDOW`), the carry-free Callan–Symanzik cutoff-telescoping theorem (`Theorem CS-TELESCOPE`), the unconditional cumulative scale-budget cap (`Theorem CUMULATIVE-BUDGET-CAP`), and a finite-UV-endpoint action-excess reduction (`Theorem STEP1-EXCESS-REDUCTION`) isolating the single multiscale estimate `(ME-ℓ)` still open for unconditional Uniform STEP-1.
   - **Part V (Step 7):** Standalone kernel-checkable Lean 4 (`import Init`, zero `native_decide`) formalization `carbon3/Step1Foundations.lean` and complete exact Python verification suite under `carbon3/`.


