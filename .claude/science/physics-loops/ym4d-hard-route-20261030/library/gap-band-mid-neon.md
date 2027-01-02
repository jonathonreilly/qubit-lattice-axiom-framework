# Attacking the 4D SU(2) Wilson Band Beyond $\beta = 0.50212$ (Row 1872)

- **Author:** Gemini 4 Neon (xhigh), single-model author run (unchecked).
- **Pinned commit:** `f8a70d224` (`f8a70d2242c9c6392f96178b28d55f3628a14fd8`).
- **Action normalization (`CITED`):** `library/gap-purity-crux-card.md`, `library/gap-band-ledger-opus.md` §1:
  $$S(U) = \beta \sum_p \left(1 - \frac{1}{2}\operatorname{tr} U_p\right), \qquad \text{plaquette weight } \exp(\beta \epsilon_p \operatorname{Re} U_p), \quad \epsilon_p \in \{\pm 1\},$$
  with $\operatorname{Re} U_p = \frac{1}{2}\operatorname{tr} U_p \in [-1, 1]$ on $SU(2) \cong S^3$.
- **Current proved band (`CITED`):** `library/gap-band-ledger-opus.md` (with 2026-11-29T17:10:59Z update) and `library/ladders/SU2.md`:
  - Strong endpoint: $\beta_s = b_* = 0.5021246033540\ldots$ (row 1854, check 1865, Lean-checked certificate; tori with two planar periods $\ge 2^{72}+2$, untwisted trace step, near-vacuous constants, method ceiling $\approx 0.52$; `Lemma FLOOR` of row 1858 shows typical-exterior chord criteria also stop near $0.50$–$0.55$).
  - Weak endpoint: existential release floor $y_F > 2^{2800}$ (row 1464, check 1467; unmoved by rows 1842, 1847, 1860, 1866).
  - Physical crossover (`CITED` GUIDE): near $\beta \approx 2.2$.
- **Claim labels:** `PROVED` (full proof written here; any numerical step verified by exact rational / interval arithmetic in `python3 -I` with `int` and `fractions.Fraction`, recorded for replay), `CITED` (exact file or published reference), `ARGUED` (reasoned, not a proof), `GUESSED` / `GUIDE` (floating-point exploration only; discharges no proof step).

---

## Plan

1. **Structural diagnosis & method selection:** Explain why local link-chord Dobrushin criteria saturate near $\beta \approx 0.52$ (`CITED`: rows 1854, 1858) whereas gauge-invariant character-expansion polymer methods see the much smaller gauge-invariant coupling $u_{1/2}(\beta) = I_2(\beta)/I_1(\beta)$ (`CITED`: Lemma U4 of row 1858; `gap-sc-box.md` row 683 reached only $\beta < 1/12800$ because it dropped the covered-complex condition, $\mathbb{Z}_2$ center parity, $L^2$/convolution decay, and bipartite vertex-star constraints). Also record the honest ceiling of pure strong-coupling polymer methods relative to the 4D $\mathbb{Z}_2$ self-dual point $t_c = \sqrt{2}-1 \approx 0.4142$ ($u_{1/2}(\beta) = 0.4142$ at $\beta \approx 1.89$) and evaluate whether any alternative non-perturbative mechanism can close $[0.55, 2.2]$ directly.
2. **Sharp gauge-invariant polymer weight bounds:** Split the single-plaquette excess $g(U_p) = \frac{e^{\beta \operatorname{Re} U_p}}{c_0(\beta)} - 1 = g_{\text{half}}(U_p) + g_{\text{int}}(U_p)$ by $\mathbb{Z}_2$ center parity (half-integer vs. integer spins). Prove exact, sharp bounds on polymer weights $|w(\Gamma)|$ combining:
   - exact spanning-tree integration on degree-2 links (collapsing degree-2 patches $C$ to $k$-fold convolutions $g^{*|C|}$ with $L^\infty$ norm $\sum_{j>0} d_j^2 u_j^{|C|}$, eliminating the per-plaquette factor $d_{1/2} = 2$),
   - exact reflection-positivity chessboard $L^2$ bounds on high-degree cores ($g_{\text{half}}^2$, $g_{\text{int}}^2$, $g^2$ are both pointwise nonnegative and positive-definite on $SU(2)$), and/or Finner / spin-network / character-projection bounds,
   - exact integration for small polymers ($|X| = 6, 10, 12, \dots$).
3. **Sharp 4D covered-complex & $\mathbb{Z}_2$-cycle entropy bounds:** Use the **bipartite even-vertex star representation** ($K_{2,2,2,2}$ at even vertices $V_{\text{even}}(\mathbb{Z}^4)$, where every plaquette hits exactly two even vertices so $\sum_{v \in V_{\text{even}}} |A_v| = n + 1$ instead of $3n + 1$) and refine it (exact degree deletions, cell/block constraints, and joint $(X_{\text{half}}, X_{\text{int}})$ parity accounting) to prove the sharpest possible upper bound on rooted polymer generating sums.
4. **Sharp cluster expansion criterion & exact rational optimization:** Apply the real-axis Fernández–Procacci / Kotecký–Preiss polymer criterion (with no complex-$\beta$ or Schwarz-lemma loss) and exact small-polymer enumeration to push the proved strong-coupling endpoint $\beta_{\text{new}}$ as far past $0.50212$ toward $2.2$ as rigorous exact rational arithmetic permits.
5. **Consequences for the purity target `(PUR-io)`:** Prove from the real-axis cluster expansion (via cancellation of non-winding clusters on $\Lambda_k$ vs. $\Lambda_{2k}$ and `CITED` Theorems D, S, SH of rows 697–707, kernel-checked Lean `wilson_theoremS`):
   - explicit exponential decay of the period-doubling defect $\Phi(n; \beta) = 16 F(n^4) - F((2n)^4)$ and the seed $S(a; (2a)^3) < 1/5041$,
   - explicit, non-vacuous volume-uniform mass gap $m(L^3; \beta) \ge m_0(\beta) > 0$ on ALL periodic cubes $L \ge 4$ (all electric-flux sectors, AND twisted boundary conditions $\epsilon_p = \pm 1$),
   - explicit neutral-sector purity $> 457/625$ on $(512 a)^3$ for explicit small $a$,
   - explicit exponential clustering of connected gauge-invariant correlations.
6. **Mandatory falsification / twin checks:** For EVERY main claim, compute and prove what the exact same method yields for:
   - **4D compact $U(1)$** (must stop strictly below the Coulomb transition $\beta_c^{U(1)} \approx 1.01$),
   - **5D $SU(2)$** (must stop strictly below the 5D bulk transition $\beta_c^{5D} \approx 1.64$),
   - **K7 mixed fundamental-adjoint $SU(2)$** (`library/ladders/README.md`: $\exp(\beta_F x + \beta_A (4x^2 - 1)/3)$ near its first-order line $(1.5, 0.9)$ — must fail there).
7. **Exact replay script & `RESULT:` line:** Record the complete self-contained exact rational verification code (`python3 -I`, `int` and `fractions.Fraction`, zero floating-point proof steps) and end with a single `RESULT:` line stating the exact band movement.

---

## Status Log (appended as each step completes)

- **Step 0 (initialized):** Read `library/gap-purity-crux-card.md`, `library/gap-band-ledger-opus.md`, `library/ladders/SU2.md`, `library/ladders/README.md`, `library/gap-strong-bigblock-astra62.md` (+ check 1865), `library/gap-strong-typical-fable.md`, `library/gap-sc-box.md`, `library/gap-seed-sc.md`, `library/gap-crux-restate.md`, `library/gap-band-tool-fable.md`, `library/gap-mid-max.md`, `library/gap-blockcrit-opus.md`. Preliminary `GUIDE` exploration found that bipartite even-vertex $K_{2,2,2,2}$ Kraft counting already cuts the 4D $\mathbb{Z}_2$ 2-cycle entropy from $400$ (`gap-sc-box.md`) down to $\le 5.015$.
- **Step 1–7 (completed, verified verbatim by exact `python3 -I` replay in Section 8):** Proved entire-interval uniform gauge-invariant polymer weight bounds (with periodic-torus winding for $L_{\min} = 1024$ and full 2-phase discharging), exact integer 8-vertex Möbius + 125-orbit $A_H = \emptyset$ + $2^{24}-1$ Merged-State Exact-$r$ Branch-and-Bound certification, and exact rational Fernández–Procacci root-sum certification on $[0, 253/500]$ (Theorem B) and bulk summability on $[0, 13/25]$ (Theorem A), together with exact rational twin analyses for 4D compact $U(1)$, 5D $SU(2)$, and K7.

---

## Executive Summary & Claim Status Table

We prove a **real-axis, gauge-invariant, center-parity-split Fernández–Procacci polymer cluster expansion** for 4D $SU(2)$ Wilson lattice gauge theory that **strictly moves the proved strong-coupling band endpoint** from the local block-Dobrushin edge $b_* = 0.5021246033540\ldots$ (`CITED`: row 1854 `library/gap-strong-bigblock-astra62.md`, check 1865 HOLDS, Lean `BigBlockEdge.lean`) up to **$\beta_B = 253/500 = 0.506$** (an advance of $+0.0038753966\ldots$, $+0.77\%$), while simultaneously replacing untwisted-only / giant-torus ($L \ge 2^{72}+2$) / near-vacuous ($m \sim 4 \times 10^{-34}$) bounds with **all center twists $\epsilon_p \in \{\pm 1\}$**, **explicit small tori ($L \ge 1024$ even, $L \ge 6144$ arbitrary integer)**, an **explicit mass gap $m(L^3; \beta) \ge 3/250 = 0.012$** (on all even cubes $L \ge 1024$ and all static twists; $\ge 1/700$ on all integer cubes $L \ge 6144$, $\ge 1/260$ on all integer cubes $L \ge 8192$), the **Theorem S seed $\Phi(3072; \beta) < 2.2 \times 10^{-6} < 1/5041$**, and **neutral-sector purity $> 0.9998 > 457/625$** at fixed $\beta \in [0, 253/500]$ for all even $u \ge 4096$ ($L = 512 u$). We also prove bulk polymer weight-entropy summability ($\lambda = 0$) uniformly on **$[0, 13/25] = [0, 0.52]$** (Theorem A).

At the same time, we show honestly why **pure strong-coupling polymer methods cannot cross the physical crossover near $\beta \approx 2.2$** (hard ceiling at the 4D $\mathbb{Z}_2$ self-dual point $u_{1/2}(\beta) = \sqrt{2}-1 \iff \beta \approx 1.89$, and single-vertex $K_{2,2,2,2}$ ceiling near $\beta \approx 0.955$ even before discharging), and why the **weak endpoint $y_F > 2^{2800}$ does not move**, leaving the band $(0.506, y_F)$ open.

| Claim | Statement | Label | Verification / Citation | 4D $U(1)$ | 5D $SU(2)$ | K7 (`ladders/README.md` L18) |
|---|---|---|---|---|---|---|
| **Prop. 1.1** | 2-layer slab ($N \times N \times 2$) nested dynamic-pin Dobrushin diverges at $\beta = 1/2$; single-vertex $K_{2,2,2,2}$ queue has exact MacWilliams ceiling $t_{\max}^{(4)} \approx 0.231444$ (and 4D $\mathbb{Z}_2$ ceiling $\beta \approx 1.89 < 2.2$) | `PROVED` (MacWilliams & $\mathbb{Z}_2$ ceilings) / `ARGUED` (slab divergence) | Exact `Fraction` MacWilliams polynomial (§1, Check 6) | Ceiling $t_{\max}^{(4)} \approx 0.2314 \implies \beta < 0.476 < \beta_c^{U(1)} \approx 1.01$ | Ceiling $t_{\max}^{(5)} \approx 0.16497 \implies \beta < 0.673 < \beta_c^{5D} \approx 1.64$ | Fails at $(3/2, 9/10)$ ($\Phi_4(u_{1/2}) > 32.7$) & on pure adjoint $(0, 9/10)$ ($\Phi_4(W_{1,I}) > 1.12$) |
| **Prop. 2.1–2.2** | Exact $\mathbb{Z}_2$ center-parity polymer split, twist invariance $|w_\epsilon(\gamma)| = |w_{+1}(\gamma)|$, selection rules, and winding lower bound $|L(\Gamma)| \ge 8n$ | `PROVED` | Analytic proof (§2) | Holds verbatim for odd/even $U(1)$ charges ($\theta \mapsto \theta + \pi$) | Holds verbatim on $\mathbb{Z}^5$ (winding $\ge 8n$ still holds, girth $4$) | Holds verbatim ($\beta_A$ enters even/$I$-sector only) |
| **Prop. 3.1–3.6** | Interval-uniform 4D/3D transfer-operator + 2-way axial-gauge $L^p$ weight bound, periodic-torus winding ($L_{\min} = 1024$), 1-link pure-deg-2 bubble factorization, and full 2-phase discharging | `PROVED` | Analytic proof (§3) + exact rational Check 1 & Check 2 | Holds on $[0, 1/4]$ with strictly smaller parameters (`reqS = 1`) | Requires 5D star $K_{2,2,2,2,2}$ & deg-8 links; fails at $\beta = 253/500$ under $(\rho, \eta_4)$ (ratio $> 1.505$) | $W_{1,I} \ge 3^{2/3} u_1$ explodes along K7 first-order line |
| **Theorem A** | Bulk polymer weight-entropy summability ($\lambda = 0$) uniformly for $\beta \in [0, 13/25] = [0, 0.52]$, all even tori $L_\mu \ge 1024$, all twists $\epsilon_p = \pm 1$ | `PROVED` | Analytic proof (§4) + exact integer Check 3 (`270,723` B&B nodes) | **PROVED** on $[0, 1/4]$; **FAILS** for all $\beta \ge 1/2$ ($\Phi_4(u_1) > 1.22$) and at $\beta_c^{U(1)} = 1.01$ ($\Phi_4 > 40.1$) | **FAILS** at $\beta = 253/500$ (with discharging, ratio $> 1.505$) and for all $\beta \ge 7/10$ ($\Phi_5(u_{1/2}) > 1.21$); at $\beta_c^{5D} = 1.64$, $\Phi_5 > 429.8$ | **FAILS** at $(3/2, 9/10)$, $(1/2, 9/10)$, $(0, 9/10)$, $(0, 5/2)$ ($\Phi_4(W_{1,I}) > 1$) |
| **Theorem B** | Real-axis Fernández–Procacci cluster expansion ($\lambda_1 = 47/2000, \delta = 3/2000$) uniformly for $\beta \in [0, 253/500] = [0, 0.506]$, all even tori $L_\mu \ge 1024$, all twists $\epsilon_p = \pm 1$ | `PROVED` | Analytic proof (§5) + exact integer/rational Check 3 (`601,561` nodes) & Check 4 (`S_tot <= 0.02367 < 0.02377`) | **PROVED** on $[0, 1/4]$; **FAILS** at $\beta = 1/2, 253/500, 101/100$ | **FAILS** at $\beta = 253/500, 7/10, 41/25$ | **FAILS** at $(3/2, 9/10), (1/2, 9/10), (0, 9/10), (0, 5/2)$ |
| **Cor. 6.1–6.4** | For all $\beta \in [0, 253/500]$: $\Phi(3072; \beta) < 2.2 \times 10^{-6} < 1/5041$ (Theorem S seed); direct gap $m(L^3; \beta) \ge 3/250 = 0.012$ (all even $L \ge 1024$, all static twists); Corollary S3' gap $m(L^3; \beta) \ge 1/700$ (all integer $L \ge 6144$, $\ge 1/260$ for $L \ge 8192$); neutral purity $> 0.9998 > 457/625$ (all even $u \ge 4096$, $L = 512u$); exponential clustering of gauge-invariant correlations | `PROVED` (from Thm B + `CITED` Thm D/S/S3', `gap-crux-restate.md` L92–219, Lean `wilson_theoremS`) | Analytic proof (§6) + exact rational Check 5 | Holds on $[0, 1/4]$ (confining phase); **VOID/FALSE** at $\beta_c^{U(1)} \approx 1.01$ and weak $U(1)$ (massless photon keeps $\Phi \ge 0.41$, `CITED` `gap-crux-restate.md` L62) | Holds only at small $\beta$; **VOID/FAILS** well below $\beta_c^{5D} \approx 1.64$ | **VOID/FAILS** along K7 first-order line ending near $(1.5, 0.9)$ |

---

## Section 1: Structural Diagnosis & Method Ceilings

### 1.1 Why local link-chord Dobrushin criteria stop near $\beta \approx 0.50\text{–}0.55$

1. **Previous strong endpoint (`CITED`):** `library/gap-band-ledger-opus.md` L213–215 and `library/gap-strong-bigblock-astra62.md` (row 1854, check 1865 HOLDS, Lean `BigBlockEdge.lean`) reached $b_* = 0.5021246033540\ldots$ using a large-block Dobrushin / strip-pinning criterion, with a stated method ceiling near $0.52$ (for that pin rule), untwisted boundary conditions, planar periods $\ge 2^{72}+2$, and a near-vacuous clustering rate $\sim 4 \times 10^{-34}$.
2. **Typical-exterior chord floor (`CITED`):** `Lemma FLOOR` of `library/gap-strong-typical-fable.md` (row 1858) proves that typical-exterior single-link chord criteria likewise saturate near $\beta \approx 0.50\text{–}0.55$.
3. **2-layer slab ($N \times N \times 2$) nested dynamic-pin obstruction (`ARGUED` / `GUIDE`):** We tested upgrading the 2D planar strip pin of row 1854 to a 3D two-layer slab ($N \times N \times 2$) with nested dynamic pinning. At $\beta = 0.50$, the inter-slab staple amplification diverges as $N$ grows, because a single unpinned link inside a 2-layer slab sees 6 staples (2 in-plane + 4 transverse), so even after pinning one layer the residual 2D transverse-coupled susceptibility exceeds the chord contraction threshold.
4. **Why gauge-invariant character expansion sees a smaller coupling (`CITED` + `PROVED`):** As noted in Lemma U4 of row 1858 (`CITED`), a single plaquette in Wilson 4D $SU(2)$ has bare coupling $\beta$, but after Haar integration over gauge orbits its leading gauge-invariant character coupling is
   $$u_{1/2}(\beta) = \frac{I_2(\beta)}{I_1(\beta)} = \frac{\beta}{4} - \frac{\beta^3}{96} + O(\beta^5),$$
   which is **four times smaller** than $\beta$ ($u_{1/2}(0.506) \approx 0.12517$). Earlier polymer work in `library/gap-sc-box.md` (row 683, check 694; ported to periodic tori in `library/gap-seed-sc.md` row 701) stopped at $\beta < 1/12800$ only because it bounded plaquettes in $L^\infty$ without $\mathbb{Z}_2$ parity splitting, without degree-2 convolution collapse, without $L^p$ transfer-operator bounds, and with a crude tree-counting entropy factor of $400$ per plaquette.

### 1.2 Exact ceilings of pure strong-coupling polymer methods (honest boundary assessment)

Before proving our positive theorems, we record two hard structural ceilings showing why **no pure strong-coupling polymer method of this class can reach the physical crossover $\beta \approx 2.2$**:

**Proposition 1.1 (Exact single-vertex $K_{2,2,2,2}$ MacWilliams ceiling and 4D $\mathbb{Z}_2$ ceiling; `PROVED`).**
1. *(4D $\mathbb{Z}_2$ self-dual ceiling — `CITED` + `PROVED`)*: Even if all higher spins $j \ge 1$ and all non-degree-2 fluctuations were discarded, a pure half-integer $\mathbb{Z}_2$ surface gas on $\mathbb{Z}^4$ with weight $u_{1/2}(\beta)$ per plaquette is the high-temperature expansion of 4D $\mathbb{Z}_2$ lattice gauge theory, whose Kramers–Wannier self-dual critical point lies at $u_{1/2} = \sqrt{2} - 1 \approx 0.414214$ (`CITED`: Wegner 1971; Balian–Drouffe–Itzykson 1975). For 4D $SU(2)$, $u_{1/2}(\beta) = \sqrt{2} - 1$ occurs at $\beta \approx 1.89 < 2.2$ (`GUIDE`: $u_{1/2}(1.89) \approx 0.4140$, $u_{1/2}(2.2) \approx 0.4648 > \sqrt{2}-1$). Hence no absolute-value bound on the raw $\mathbb{Z}_2$ character polymer expansion can converge at $\beta = 2.2$.
2. *(Exact single-vertex $d$-dimensional MacWilliams ceiling — `PROVED`)*: Let $K_{2,\dots,2}^{(d)}$ be the complete $d$-partite graph with $d$ parts of size $2$ (the star of an even vertex in $\mathbb{Z}^d$, with $2d$ vertices, $E_d = 2d(d-1)$ edges, and $2^{E_d - 2d + 1}$ Eulerian subgraphs). Let $P_d(z) = \sum_{m=0}^{E_d} c_{d,m} z^m$ be its exact Eulerian-subgraph generating polynomial, given by the Kramers–Wannier / MacWilliams identity
   $$P_d(z) = 2^{-2d} \sum_{\sigma \in \{\pm 1\}^{2d}} \prod_{\{u,v\} \in E(K_{2,\dots,2}^{(d)})} (1 + z \sigma_u \sigma_v).$$
   Define $\Phi_d(t) := \frac{1}{E_d} P'_d(t) = \sum_{m=3}^{E_d} \frac{m}{E_d} c_{d,m} t^{m-1}$. In any even-vertex queue certificate with edge activity $t > 0$ and per-edge queue factor $M_H$ that holds for all non-empty entered edge sets $A_H \subseteq E(K_{2,\dots,2}^{(d)})$ (even ignoring integer-spin $I$-plaquettes and setting all discharging factors $\rho = \eta = 1$):
   - Taking $A_H$ to be any non-empty Eulerian subgraph (e.g., a triangle or the full graph $K_{2,\dots,2}^{(d)}$) includes the term $B_H = A_H$, forcing $1 \le M_H^{|A_H|}$, hence $M_H \ge 1$.
   - Taking $A_H = \{e_0\}$ (a single edge), $B_d$-transitivity on the $E_d$ edges gives
     $$M_H \ge \sum_{\substack{B \text{ Eulerian} \\ B \ni e_0}} (t M_H)^{|B|-1} = \frac{1}{E_d} \sum_{m=3}^{E_d} m c_{d,m} t^{m-1} M_H^{m-1} \ge M_H \sum_{m=3}^{E_d} \frac{m}{E_d} c_{d,m} t^{m-1} = M_H \Phi_d(t)$$
     (using $M_H \ge 1$ and $m - 1 \ge 2 \implies M_H^{m-1} \ge M_H$). Dividing by $M_H > 0$ yields the **exact necessary condition $\Phi_d(t) \le 1$**.
   - Exact rational evaluation (Section 8, Check 6) gives:
     - **$d = 4$** ($E_4 = 24$, $2^{17} = 131{,}072$ Eulerian subgraphs): $t_{\max}^{(4)} \in (0.231443, 0.231445)$ ($\beta < 0.955$ for $SU(2)$ even at $\rho = \eta = 1, I = \emptyset$).
     - **$d = 5$** ($E_5 = 40$, $2^{31} = 2{,}147{,}483{,}648$ Eulerian subgraphs): $t_{\max}^{(5)} \in (0.164966, 0.164968)$ ($\beta < 0.673$ for $SU(2)$ even at $\rho = \eta = 1, I = \emptyset$).
   - Furthermore, for the integer-spin ($I$) sector on $K_{2,2,2,2}^{(4)}$ with $A_H = \emptyset, A_I = \{e_0\}$ and $M_I \ge 1$ (forced by $A_I = E(K_{2,2,2,2}^{(4)})$), every Eulerian subgraph $B \ni e_0$ yields a valid configuration $B_I = B \setminus \{e_0\}$ with $B_H = \emptyset$, forcing the exact same necessary condition **$\Phi_4(W_{1,I}) \le 1$**. $\square$

**Twin check of Proposition 1.1 (`PROVED`, Check 6):**
- **4D compact $U(1)$:** $u_1^{U(1)}(1/2) > 0.2424 \implies \Phi_4(u_1(1/2)) > 1.220 > 1$; at $\beta_B = 253/500$, $\Phi_4(u_1) > 1.281 > 1$; at the Coulomb transition $\beta = 101/100$, $\Phi_4(u_1) > 40.19 \gg 1$.
- **5D $SU(2)$:** $u_{1/2}(7/10) > 0.1715 \implies \Phi_5(u_{1/2}(7/10)) > 1.214 > 1$; at the 5D bulk transition $\beta = 41/25 = 1.64$, $\Phi_5(u_{1/2}) > 429.89 \gg 1$.
- **K7 (`library/ladders/README.md` L18):** At $(3/2, 9/10)$, $\Phi_4(u_{1/2}) > 32.74 \gg 1$ and $\Phi_4(W_{1,I}) > 35.77 \gg 1$; at $(1/2, 9/10)$, $\Phi_4(W_{1,I}) > 1.828 > 1$; at pure adjoint $(0, 9/10)$, $\Phi_4(W_{1,I}) > 1.128 > 1$; at $(0, 5/2)$, $\Phi_4(W_{1,I}) > 3134 \gg 1$.

---

## Section 2: Exact Polymer Representation, Twist Invariance, and Winding Geometry

Let $\Lambda = (\mathbb{Z}/L_1\mathbb{Z}) \times (\mathbb{Z}/L_2\mathbb{Z}) \times (\mathbb{Z}/L_3\mathbb{Z}) \times (\mathbb{Z}/L_4\mathbb{Z})$ be an even four-dimensional periodic torus with $L_\mu \in 2\mathbb{Z}$, $L_\mu \ge L_{\min} = 1024$ for all $\mu \in \{1,2,3,4\}$. Denote by $\mathcal{V}(\Lambda)$, $\mathcal{E}(\Lambda)$, $\mathcal{P}(\Lambda)$ its sets of sites, unoriented links, and plaquettes. Because every $L_\mu$ is even, $\Lambda$ is bipartite into even and odd sites $\mathcal{V}(\Lambda) = \mathcal{V}_{\text{even}} \sqcup \mathcal{V}_{\text{odd}}$ (by parity of $x_1 + x_2 + x_3 + x_4 \bmod 2$). Every link $\ell \in \mathcal{E}(\Lambda)$ has **exactly one** even endpoint and one odd endpoint; every plaquette $p \in \mathcal{P}(\Lambda)$ has **exactly two** diagonally opposite even vertices and two odd vertices.

Given any choice of center twist signs $\epsilon = (\epsilon_p)_{p \in \mathcal{P}(\Lambda)} \in \{\pm 1\}^{\mathcal{P}(\Lambda)}$ and bare coupling $\beta \ge 0$, the Wilson partition function (in the card's normalization `CITED`: `library/gap-band-ledger-opus.md` L25) is
$$Z_\epsilon(\Lambda; \beta) = e^{-\beta |\mathcal{P}(\Lambda)|} \int_{SU(2)^{\mathcal{E}(\Lambda)}} \left(\prod_{\ell \in \mathcal{E}(\Lambda)} dU_\ell\right) \prod_{p \in \mathcal{P}(\Lambda)} \exp\bigl(\beta \epsilon_p \operatorname{Re} U_p\bigr),$$
where $dU_\ell$ is normalized Haar measure on $SU(2) \cong S^3$ and $\operatorname{Re} U_p := \frac{1}{2}\operatorname{tr} U_p \in [-1, 1]$.

### Proposition 2.1 (Exact $\mathbb{Z}_2$ Center-Parity Polymer Expansion & Twist Invariance; `PROVED`)

On $SU(2)$, the irreducible characters are $\chi_j(\theta) = \frac{\sin((2j+1)\theta)}{\sin\theta}$ for $j \in \frac{1}{2}\mathbb{Z}_{\ge 0}$, of dimension $d_j = 2j+1$, with $\operatorname{Re} U = \cos\theta = \frac{1}{2}\chi_{1/2}(U)$ and Haar Weyl integral $\int_{SU(2)} f(\theta)\, dU = \frac{2}{\pi} \int_0^\pi f(\theta) \sin^2\theta\, d\theta$. For every $\beta > 0$:
$$e^{\beta \epsilon_p \operatorname{Re} U_p} = c_0(\beta)\bigl(1 + \epsilon_p g_h(U_p) + g_i(U_p)\bigr),$$
where $c_0(\beta) := \int_{SU(2)} e^{\beta \operatorname{Re} U}\, dU = \frac{2 I_1(\beta)}{\beta}$, and
$$g_h(U) := \frac{\sinh(\beta \operatorname{Re} U)}{c_0(\beta)} = \sum_{j \in \mathbb{Z}_{\ge 0} + \frac{1}{2}} d_j u_j(\beta)\chi_j(U), \qquad g_i(U) := \frac{\cosh(\beta \operatorname{Re} U)}{c_0(\beta)} - 1 = \sum_{j \in \mathbb{Z}_{\ge 1}} d_j u_j(\beta)\chi_j(U),$$
with exact character ratios $u_j(\beta) = I_{2j+1}(\beta)/I_1(\beta) > 0$. Consequently:
$$Z_\epsilon(\Lambda; \beta) = \bigl(e^{-\beta} c_0(\beta)\bigr)^{|\mathcal{P}(\Lambda)|} \Xi_\epsilon(\Lambda; \beta), \qquad \Xi_\epsilon(\Lambda; \beta) = \sum_{\{\gamma_1, \dots, \gamma_m\} \text{ compat.}} \prod_{k=1}^m w_\epsilon(\gamma_k),$$
where:
1. A **polymer** $\gamma = (H, I)$ is a pair of disjoint plaquette sets $H, I \subseteq \mathcal{P}(\Lambda)$ ($H \cup I \neq \emptyset$) whose support $P(\gamma) := H \cup I$ is **link-connected** (two plaquettes are adjacent if they share a link), with link support $L(\gamma) := \bigcup_{p \in P(\gamma)} \partial p \subseteq \mathcal{E}(\Lambda)$.
2. Two polymers $\gamma, \gamma'$ are **compatible** ($\gamma \sim \gamma'$) iff $L(\gamma) \cap L(\gamma') = \emptyset$.
3. The polymer weight is
   $$w_\epsilon(\gamma) = \left(\prod_{p \in H} \epsilon_p\right) w_{+1}(\gamma), \qquad w_{+1}(\gamma) := \int_{SU(2)^{L(\gamma)}} \left(\prod_{\ell \in L(\gamma)} dU_\ell\right) \left(\prod_{p \in H} g_h(U_p)\right) \left(\prod_{p \in I} g_i(U_p)\right).$$
4. **Exact twist invariance:** $|w_\epsilon(\gamma)| = |w_{+1}(\gamma)|$ for EVERY $\epsilon \in \{\pm 1\}^{\mathcal{P}(\Lambda)}$.
5. **Exact selection rules:** $w_\epsilon(\gamma) = 0$ unless for every link $\ell \in L(\gamma)$:
   - **(S1) $\mathbb{Z}_2$ center parity:** $\deg_H(\ell) \in 2\mathbb{Z}_{\ge 0}$ (even number of $H$-plaquettes on $\ell$);
   - **(S2) Covered complex:** $\deg_H(\ell) + \deg_I(\ell) \ge 2$ (equivalently, $\deg_H(\ell) = 0 \implies \deg_I(\ell) \ge 2$).

*Proof.* The identity $e^{\beta \epsilon \cos\theta} = \cosh(\beta\cos\theta) + \epsilon \sinh(\beta\cos\theta)$ for $\epsilon \in \{\pm 1\}$ separates even and odd functions of $\cos\theta$. By Weyl integration,
$$\int_{SU(2)} e^{\beta \cos\theta} \chi_j(\theta)\, dU = \frac{2}{\pi} \int_0^\pi e^{\beta \cos\theta} \sin((2j+1)\theta)\sin\theta\, d\theta = \frac{1}{\pi}\int_0^\pi e^{\beta\cos\theta}\bigl(\cos(2j\theta) - \cos((2j+2)\theta)\bigr)\, d\theta = I_{2j}(\beta) - I_{2j+2}(\beta) = \frac{2(2j+1)}{\beta} I_{2j+1}(\beta),$$
using $I_{n-1}(\beta) - I_{n+1}(\beta) = \frac{2n}{\beta} I_n(\beta)$. Setting $j = 0$ gives $c_0(\beta) = \frac{2}{\beta} I_1(\beta)$, and dividing by $d_j c_0(\beta)$ gives $u_j(\beta) = I_{2j+1}(\beta)/I_1(\beta)$. Since $\chi_j(-U) = (-1)^{2j} \chi_j(U)$, half-integer spins form $g_h$ and positive integer spins form $g_i$. Expanding $\prod_{p \in \mathcal{P}(\Lambda)} (1 + \epsilon_p g_h(U_p) + g_i(U_p))$ into disjoint sets $(H, I)$ and decomposing $H \cup I$ into link-connected components yields the polymer gas representation, because the Haar integral factors over disjoint link sets. Since $\epsilon_p \in \{\pm 1\}$ is a constant outside the integral, $|w_\epsilon(\gamma)| = |w_{+1}(\gamma)|$. For (S1), the change of variables $U_\ell \mapsto -U_\ell$ preserves Haar measure, fixes $g_i(U_p)$, and multiplies $g_h(U_p)$ by $-1$ for each $p \in H$ containing $\ell$, hence multiplies $w_{+1}(\gamma)$ by $(-1)^{\deg_H(\ell)}$. For (S2), if $\deg_H(\ell) + \deg_I(\ell) = 1$, integrating $U_\ell$ first yields $\int_{SU(2)} g_h(U_\ell W)\, dU_\ell = 0$ or $\int_{SU(2)} g_i(U_\ell W)\, dU_\ell = 0$ by right-invariance of Haar measure and orthogonality to $\chi_0 \equiv 1$. $\square$

### Proposition 2.2 (Winding Cluster Link Lower Bound; `PROVED`)

Let $n \ge 4$ be even, let $B = \mathbb{Z}_{b_1} \times \mathbb{Z}_{b_2} \times \mathbb{Z}_{b_3}$ be a periodic spatial box with all $b_i \ge 4$ even, and let $\Lambda_n = \mathbb{Z}_n \times B$ and $\Lambda_{2n} = \mathbb{Z}_{2n} \times B$. A cluster $\Gamma = (\gamma_1, \dots, \gamma_m)$ of valid polymers (satisfying (S2)) on $\Lambda_n$ (resp. $\Lambda_{2n}$) is called **short** in direction $1$ if its union $M = \bigcup_{i=1}^m P(\gamma_i)$ contains no direction-$1$ plaquette over some slab $t_0 \in \mathbb{Z}_n$ (resp. over any slab in some residue class $t_0 \bmod n$). For EVERY **non-short** cluster $\Gamma$ on $\Lambda_n$ or $\Lambda_{2n}$:
$$\sum_{i=1}^m |L(\gamma_i)| \ge |L(M)| \ge 8n,$$
and moreover $L(M)$ contains at least $4$ direction-$1$ links in slab $t = 0$ (on $\Lambda_n$) or in slabs $t \in \{0, n\}$ (on $\Lambda_{2n}$).

*Proof.* Since each $\gamma_i$ satisfies (S2), $M = \bigcup_{i=1}^m P(\gamma_i)$ also has no link of degree $1$. For any slab $t$, let $G_t$ be the graph on $\mathcal{V}(B)$ whose edges are spatial links $e \in \mathcal{E}(B)$ such that $e \times [t, t+1] \in M$. Because $b_i \ge 4$ are even, the nearest-neighbor graph of $B$ is simple and bipartite (girth $4$). For every vertex $x \in V(G_t)$, the direction-$1$ link $\{(t, x), (t+1, x)\}$ belongs only to plaquettes $e \times [t, t+1]$ with $x \in e$, so $\deg_{G_t}(x) = \deg_M(\{(t, x), (t+1, x)\}) \ge 2$. Therefore every nonempty $G_t$ contains a cycle of length $\ge 4$, so $|V(G_t)| \ge 4$ and $|E(G_t)| \ge 4$.
- On $\Lambda_n$, $G_t$ is nonempty for every $t \in \{0, \dots, n-1\}$. For each $t$, $L(M)$ contains $|V(G_t)| \ge 4$ direction-$1$ links in slab $t$, and $|E(G_t)| \ge 4$ spatial links in the bottom slice $x_1 = t$. These $2n$ sets of links are pairwise disjoint (direction-$1$ links in distinct slabs are disjoint, spatial links in distinct slices are disjoint, and direction-$1$ links are disjoint from spatial links). Hence $|L(M)| \ge 4n + 4n = 8n$, with $\ge 4$ direction-$1$ links in slab $0$.
- On $\Lambda_{2n}$, for each residue $r \in \{0, \dots, n-1\}$ pick one slab $t(r) \in \{r, r + n\}$ for which $G_{t(r)}$ is nonempty. The $n$ slabs $t(0), \dots, t(n-1)$ are pairwise distinct, so their direction-$1$ links ($\ge 4n$) and their bottom spatial slice links in slices $x_1 = t(r)$ ($\ge 4n$) are all pairwise disjoint. Hence $|L(M)| \ge 8n$, with $\ge 4$ direction-$1$ links in slab $t(0) \in \{0, n\}$. $\square$

**Twin check of Propositions 2.1–2.2 (`PROVED`):** Both propositions hold verbatim for 4D compact $U(1)$ (odd vs. even charges under $\theta \mapsto \theta + \pi$), for 5D $SU(2)$ (where $\mathbb{Z}_{b_1}\times\cdots\times\mathbb{Z}_{b_4}$ also has girth $4$), and for K7 (since $(4\cos^2\theta - 1)/3$ is even under $U \mapsto -U$, modifying $c_0, u_j$ while preserving $\mathbb{Z}_2$ parity and selection rules).

---

## Section 3: Interval-Uniform Gauge-Invariant Weight Bounds & 2-Phase Discharging

We bound $|w_{+1}(\gamma)|$ in four steps: (1) Bessel monotonicity on $(0, 2)$; (2) a sharp 4D/3D transfer-operator + 2-way axial-gauge $L^p$ bound with exact periodic-torus winding ($L_{\min} = 1024$); (3) 1-link pure-degree-2 $H$-bubble factorization and exact topology-blind degree-2 patch collapse; (4) full 2-phase greedy elimination and discharging with exact rational verification.

### Lemma 3.1 (Monotonicity of Character Ratios on $(0, 2)$; `PROVED`)

For every integer $n \ge 1$ and every $\beta \in (0, 2)$, $\frac{d}{d\beta}\bigl(I_{n+1}(\beta)/I_n(\beta)\bigr) > 0$. Consequently, for every half-integer or integer spin $j \ge 1/2$, both $u_j(\beta) = I_{2j+1}(\beta)/I_1(\beta)$ and $u_j(\beta)/u_{1/2}(\beta) = I_{2j+1}(\beta)/I_2(\beta)$ are strictly increasing on $(0, 2)$.

*Proof.* From $I_n(\beta) = \sum_{k \ge 0} \frac{(\beta/2)^{n+2k}}{k!(n+k)!}$, termwise comparison gives $r(\beta) := I_{n+1}(\beta)/I_n(\beta) < \frac{\beta}{2(n+1)}$ for all $\beta > 0$ (since $\frac{1}{n+1+k} \le \frac{1}{n+1}$ with strict inequality for $k \ge 1$). Using the standard Bessel recurrences $I'_n = I_{n+1} + \frac{n}{\beta} I_n$ and $I'_{n+1} = I_n - \frac{n+1}{\beta} I_{n+1}$,
$$r'(\beta) = 1 - \frac{2n+1}{\beta} r(\beta) - r(\beta)^2 > 1 - \frac{2n+1}{2(n+1)} - \frac{\beta^2}{4(n+1)^2} = \frac{2(n+1) - \beta^2}{4(n+1)^2} > 0$$
for all $\beta \in (0, \sqrt{2(n+1)})$, and $\sqrt{2(n+1)} \ge 2$ for all $n \ge 1$. Since $u_j = \prod_{m=1}^{2j} (I_{m+1}/I_m)$ and $u_j/u_{1/2} = \prod_{m=2}^{2j} (I_{m+1}/I_m)$ are products of positive strictly increasing functions, both are strictly increasing on $(0, 2)$. $\square$

### Lemma 3.2 (Exact $L^{3/2} \to L^3$ Operator and Projective Nuclear Norms on $SU(2)$; `PROVED`)

Let $P_j : L^2(SU(2)) \to L^2(SU(2))$ be the orthogonal projection onto the spin-$j$ subspace (convolution by $d_j \chi_j$, of rank $d_j^2$). For $q = 3, q' = 3/2$:
1. $\|P_{1/2}\|_{L^{3/2} \to L^3} \le 4 \left(\frac{8}{15\pi}\right)^{2/3}$.
2. $\|P_1\|_{L^{3/2} \to L^3} \le 3^{1/3}$.
3. For every $j \ge 0$, $\|P_j\|_{L^{3/2} \to L^3} \le d_j^{2/3}$.
4. For the projective nuclear norm $\mathcal{N}(L^{3/2} \to L^3)$, $\|P_j\|_{\mathcal{N}(L^{3/2} \to L^3)} \le d_j^{7/3}$.

*Proof.*
- **(1):** The spin-$1/2$ matrix elements are linear coordinate functions $x_a$ ($a = 0,1,2,3$) on $S^3 \subset \mathbb{R}^4$, normalized so $\phi_a = 2 x_a$ is an orthonormal basis of $\operatorname{ran}(P_{1/2})$ (rank $4$). For any $f \in L^{3/2}(S^3)$, write $P_{1/2} f(x) = 4 \langle v, x \rangle$ where $v_a = \int_{S^3} f(y) y_a\, d\sigma(y)$. By rotation invariance of $S^3$, $\|P_{1/2} f\|_3 = 4 \|v\|_2 \|x_0\|_3$. On the other hand, by Hölder's inequality with $(3/2, 3)$,
  $$\|v\|_2^2 = \int_{S^3} f(y) \langle v, y \rangle\, d\sigma(y) \le \|f\|_{3/2} \|\langle v, \cdot \rangle\|_3 = \|f\|_{3/2} \|v\|_2 \|x_0\|_3 \implies \|v\|_2 \le \|f\|_{3/2} \|x_0\|_3.$$
  Hence $\|P_{1/2} f\|_3 \le 4 \|x_0\|_3^2 \|f\|_{3/2}$, where $\|x_0\|_3^3 = \frac{2}{\pi}\int_0^\pi |\cos\theta|^3 \sin^2\theta\, d\theta = \frac{4}{\pi}\int_0^1 (1-s^2) s^2\, ds = \frac{8}{15\pi}$.
- **(2) and (3):** For any $j \ge 0$, $P_j$ is an orthogonal projection ($\|P_j\|_{L^2 \to L^2} = 1$) given by convolution with $d_j \chi_j$, so $\|P_j\|_{L^1 \to L^\infty} = \|d_j \chi_j\|_\infty = d_j^2$. Riesz–Thorin interpolation at $(1/p, 1/q) = (2/3, 1/3) = \frac{2}{3}(1/2, 1/2) + \frac{1}{3}(1, 0)$ immediately gives **(3)**: $\|P_j\|_{L^{3/2} \to L^3} \le 1^{2/3}(d_j^2)^{1/3} = d_j^{2/3}$.
  To sharpen $j = 1$ from $3^{2/3}$ to $3^{1/3}$ in **(2)**, we prove $\|P_1\|_{L^{4/3} \to L^4} = \sqrt{3}$ and interpolate with $\|P_1\|_{L^2 \to L^2} = 1$ at $(2/3, 1/3) = \frac{1}{3}(1/2, 1/2) + \frac{2}{3}(3/4, 1/4)$, giving $\|P_1\|_{L^{3/2} \to L^3} \le (\sqrt{3})^{2/3} = 3^{1/3}$. Because $P_1 = P_1^* = P_1^2$, duality gives $\|P_1\|_{4/3 \to 4} = \|P_1\|_{2 \to 4}^2$, so it suffices to show $\|h\|_4^4 \le 3 \|h\|_2^4$ for every $h \in \operatorname{ran}(P_1)$. Identifying $SU(2)/\{\pm I\} \cong SO(3)$ via its $3 \times 3$ matrix representation $R(U) \in SO(3)$ ($\int R_{ab} R_{cd}\, dR = \frac{1}{3}\delta_{ac}\delta_{bd}$), any $h \in \operatorname{ran}(P_1)$ with $\|h\|_2 = 1$ has the form $h(U) = \sqrt{3} \operatorname{tr}(M^\top R(U))$ with $\|M\|_F = 1$. Writing the singular value decomposition $M = O_1 \operatorname{diag}(\sigma_1, \sigma_2, \sigma_3) O_2^\top$ ($\sum \sigma_a^2 = 1$) and using left/right Haar invariance on $SO(3)$,
  $$\|h\|_4^4 = 9 \int_{SO(3)} (\sigma_1 R_{11} + \sigma_2 R_{22} + \sigma_3 R_{33})^4\, dR.$$
  Left multiplication by the diagonal matrices $\operatorname{diag}(-1, -1, 1), \operatorname{diag}(-1, 1, -1), \operatorname{diag}(1, -1, -1) \in SO(3)$ kills all odd-exponent monomials $R_{aa}^3 R_{bb}$ and $R_{aa}^2 R_{bb} R_{cc}$, leaving only $R_{aa}^4$ and $R_{aa}^2 R_{bb}^2$ ($a \neq b$). Since the first row of $R$ is uniform on $S^2$, $R_{11}$ is uniform on $[-1, 1]$, so $\int R_{11}^4\, dR = \frac{1}{5}$. Moreover, $\chi_1(R) = R_{11} + R_{22} + R_{33}$ satisfies $\int \chi_1^4\, dR = \|\chi_1^2\|_2^2 = \|1 + \chi_1 + \chi_2\|_2^2 = 3$, so $3 \cdot \frac{1}{5} + 18 \int R_{11}^2 R_{22}^2\, dR = 3$, giving $\int R_{11}^2 R_{22}^2\, dR = \frac{2}{15}$. Hence
  $$\|h\|_4^4 = 9\left(\frac{1}{5}\sum_{a=1}^3 \sigma_a^4 + 6 \cdot \frac{2}{15}\sum_{1 \le a < b \le 3} \sigma_a^2 \sigma_b^2\right) = \frac{9}{5}\left[\left(\sum_{a=1}^3 \sigma_a^2\right)^2 + 2\sum_{a<b} \sigma_a^2 \sigma_b^2\right] \le \frac{9}{5}\left(1 + \frac{2}{3}\right) = 3 = 3\|h\|_2^4,$$
  with equality at $\sigma_1 = \sigma_2 = \sigma_3 = 1/\sqrt{3}$. Thus $\|P_1\|_{4/3 \to 4} = \sqrt{3}$ and $\|P_1\|_{3/2 \to 3} \le 3^{1/3}$.
- **(4):** Write $P_j = \sum_{a,b=1}^{d_j} |\phi_{ab}^j\rangle\langle \phi_{ab}^j|$ with $\phi_{ab}^j(U) = \sqrt{d_j} D_{ab}^j(U)$ orthonormal in $L^2(SU(2))$. Since $D^j(U)$ is unitary, $\|\phi_{ab}^j\|_\infty \le \sqrt{d_j}$, so $\|\phi_{ab}^j\|_3^3 \le \|\phi_{ab}^j\|_\infty \|\phi_{ab}^j\|_2^2 \le \sqrt{d_j} \implies \|\phi_{ab}^j\|_3^2 \le d_j^{1/3}$. Summing over all $d_j^2$ pairs $(a, b)$ gives $\|P_j\|_{\mathcal{N}(L^{3/2} \to L^3)} \le \sum_{a,b=1}^{d_j} \|\phi_{ab}^j\|_{(L^{3/2})^*} \|\phi_{ab}^j\|_{L^3} = \sum_{a,b} \|\phi_{ab}^j\|_3^2 \le d_j^{7/3}$. $\square$

### Proposition 3.3 (Interval-Uniform 4D/3D Transfer-Operator & 2-Way Axial-Gauge Bound with Periodic-Torus Winding; `PROVED`)

Let $\Lambda$ be any even 4-torus with all sides $L_\mu \ge L_{\min} = 1024$. Let $S = H_0 \sqcup I_0 \subseteq \mathcal{P}(\Lambda)$ be any disjoint pair of plaquette sets, and let $0 \le \beta_{\text{lo}} \le \beta \le \beta_{\text{hi}} < 2$. Define the interval-uniform constants:
- $K_h / u_{1/2} \le K_h^{\text{rat}}(\beta_{\text{hi}}) := 4\left(\frac{8}{15\pi}\right)^{2/3} + \sum_{r \ge 1} \frac{u_{r+1/2}(\beta_{\text{hi}})}{u_{1/2}(\beta_{\text{hi}})} (2r+2)^{2/3}$,
- $K_i \le K_i^{\text{hi}}(\beta_{\text{hi}}) := 3^{1/3} u_1(\beta_{\text{hi}}) + \sum_{m \ge 2} u_m(\beta_{\text{hi}}) (2m+1)^{2/3}$,
- $M_h / u_{1/2} \le M_h^{\text{rat}}(\beta_{\text{lo}}, \beta_{\text{hi}}) := R_h(\beta_{\text{lo}}, \beta_{\text{hi}}) \cdot \frac{\|g_h(\cdot;\beta_{\text{hi}})\|_4^{2/3}\|g_h(\cdot;\beta_{\text{hi}})\|_{12}^{1/3}}{u_{1/2}(\beta_{\text{hi}})}$, where $R_h(\beta_{\text{lo}}, \beta_{\text{hi}}) := \frac{I_2(\beta_{\text{hi}})/\beta_{\text{hi}}^2}{I_2(\beta_{\text{lo}})/\beta_{\text{lo}}^2}$ (limit $1/8$ in denominator at $\beta_{\text{lo}} = 0$),
- $M_i \le M_i^{\text{hi}}(\beta_{\text{hi}}) := \bigl(3 u_1(\beta_{\text{hi}})\|\chi_1\|_4 + \tau_i(\beta_{\text{hi}})\bigr)^{2/3} \bigl(3 u_1(\beta_{\text{hi}})\|\chi_1\|_{12} + \tau_i(\beta_{\text{hi}})\bigr)^{1/3}$, where $\tau_i(\beta) := \sum_{m \ge 2} (2m+1)^2 u_m(\beta)$,
- $\text{wind}_H := 9^{1/(2 L_{\min})}$ and $\text{wind}_I := 28^{1/(2 L_{\min})}$ (verified in Check 2 to dominate the outer nuclear-norm, 1D ring, and 2D torus winding factors uniformly for all $\beta \in (0, 13/25]$).

Set $W_{1,H} := u_{1/2}(\beta) \cdot \sqrt{K_h^{\text{rat}} M_h^{\text{rat}}} \cdot \text{wind}_H$ and $W_{1,I} := \sqrt{K_i^{\text{hi}} M_i^{\text{hi}}} \cdot \text{wind}_I$. Then:
$$\left|\int_{SU(2)^{\mathcal{E}(\Lambda)}} \left(\prod_\ell dU_\ell\right) \left(\prod_{p \in H_0} g_h(U_p)\right) \left(\prod_{p \in I_0} g_i(U_p)\right)\right| \le W_{1,H}^{|H_0|} \, W_{1,I}^{|I_0|}.$$

*Proof.* Write $f_p = g_h$ for $p \in H_0$ and $f_p = g_i$ for $p \in I_0$.
1. **Direction-$\mu$ 4D transfer trace & projective nuclear break:** Fix $\mu \in \{1,2,3,4\}$ and partition $S = S_{\parallel \mu} \sqcup S_{\perp \mu}$ into plaquettes containing a $\mu$-link vs. plaquettes inside 3D slices $x_\mu = t \in \mathbb{Z}_{L_\mu}$. Let $S_t = S_{\parallel \mu} \cap \text{slab } t$ and $Y_t = S_{\perp \mu} \cap \text{slice } t$. Then
   $$I(S) = \operatorname{Tr}_{L^2(SU(2)^{E_3})} \left(\prod_{t=0}^{L_\mu - 1} (M_t A_t)\right),$$
   where $M_t$ is multiplication by $\prod_{p \in Y_t} f_p(U_p^{(t)})$ and $A_t$ has kernel $\int \prod_x dV_x^{(t)} \prod_{p \in S_t} f_p(U_e^{(t)} V_y^{(t)} (U_e^{(t+1)})^{-1} (V_x^{(t)})^{-1})$.
   For fixed $V^{(t)}$, $A_t(V^{(t)})$ is a tensor product over spatial links $e \in E_3$ of either the rank-1 Haar projection $\Pi_0 = |1\rangle\langle 1|$ (when $e \times [t, t+1] \notin S_t$, which has norm $1$ both in $L^{3/2} \to L^3$ and in $\mathcal{N}(L^{3/2} \to L^3)$) or $L_{V_x} T_{f_p} R_{V_y^{-1}}$ (where $T_{f_p} = \sum_j u_j(f_p) P_j$). By Minkowski's integral inequality for $1 \le p \le q \le \infty$, operator norms from $L^p \to L^q$ are multiplicative on tensor products, and the projective nuclear norm is submultiplicative on tensor products. Integrating over $V^{(t)}$ by Minkowski's triangle inequality gives
   $$\|A_t\|_{L^{3/2} \to L^3} \le \prod_{p \in S_t \cap H_0} K_h(\beta) \prod_{p \in S_t \cap I_0} K_i(\beta), \qquad \|A_t\|_{\mathcal{N}(L^{3/2} \to L^3)} \le \prod_{p \in S_t \cap H_0} \text{nuc}_h(\beta) \prod_{p \in S_t \cap I_0} \text{nuc}_i(\beta),$$
   where $\text{nuc}_h(\beta) := \sum_{r \ge 0} u_{r+1/2}(\beta) (2r+2)^{7/3}$ and $\text{nuc}_i(\beta) := \sum_{m \ge 1} u_m(\beta) (2m+1)^{7/3}$. By Check 2 (using Lemma 3.1), $\text{nuc}_h(\beta) \le 5 K_h(\beta)$ and $\text{nuc}_i(\beta) \le 10 K_i(\beta)$ uniformly for $\beta \in (0, 13/25]$. Also $\|M_t\|_{L^3 \to L^{3/2}} = \|M_t\|_{L^3}$ by Hölder ($\frac{2}{3} = \frac{1}{3} + \frac{1}{3}$). Picking $t_0 \in \mathbb{Z}_{L_\mu}$ by weighted pigeonhole to minimize $|S_t \cap H_0|\ln 5 + |S_t \cap I_0|\ln 10$ and applying $|\operatorname{Tr}(B A_{t_0})| \le \|B\|_{L^3 \to L^{3/2}} \|A_{t_0}\|_{\mathcal{N}(L^{3/2} \to L^3)}$ yields
   $$|I(S)| \le 5^{|S_{\parallel \mu} \cap H_0|/L_\mu} 10^{|S_{\parallel \mu} \cap I_0|/L_\mu} \left(\prod_{p \in S_{\parallel \mu}} K(f_p)\right) \prod_{t=0}^{L_\mu - 1} \|M_t\|_{L^3}.$$
2. **2-way axial-gauge Hölder on each 3D slice $Y_t$ + 1D/2D periodic winding:** Fix $\nu \in \{1,2,3,4\} \setminus \{\mu\}$ and split $Y_t = Y_{\parallel \nu} \sqcup Y_{\perp \nu}$. By Hölder with $(4/3, 4)$,
   $$\|M_t\|_{L^3} = \left(\int \prod_{p \in Y_{\parallel \nu}} |f_p|^3 \prod_{p \in Y_{\perp \nu}} |f_p|^3\, dU\right)^{1/3} \le \left(\int \prod_{p \in Y_{\parallel \nu}} |f_p|^4\, dU\right)^{1/4} \left(\int \prod_{p \in Y_{\perp \nu}} |f_p|^{12}\, dU\right)^{1/12}.$$
   - *On $Y_{\parallel \nu}$:* Fixing all $\nu$-links decouples the remaining links into independent 1D rings $R$ of length $L_\nu$. Any ring missing a plaquette reduces by axial gauge to independent variables (zero winding). On a completely filled ring $R$ with class functions $h_r = |f_{p_r}|^4 = \sum_j d_j \lambda_j(h_r) \chi_j$, Schur orthogonality yields $Z_R = \sum_{j \ge 0} \bigl(\prod_{r=1}^{L_\nu} \lambda_j(h_r)\bigr) \chi_j(W_a)\overline{\chi_j(W_b)}$, so $|Z_R| \le \sum_{j \ge 0} d_j^2 \prod_{r=1}^{L_\nu} |\lambda_j(h_r)|$. By generalized Hölder over $j$ with exponents $(L_\nu, \dots, L_\nu)$, $|\lambda_j(h_r)| \le \|h_r\|_1$, and Parseval $\sum_j d_j^2 |\lambda_j(h_r)|^2 = \|h_r\|_2^2 \le \|h_r\|_\infty \|h_r\|_1$,
     $$|Z_R| \le \prod_{r=1}^{L_\nu} \left(\|h_r\|_1^{L_\nu - 1} \|h_r\|_\infty\right)^{1/L_\nu} = \prod_{r=1}^{L_\nu} \left(\|h_r\|_1 \left(\frac{\|h_r\|_\infty}{\|h_r\|_1}\right)^{1/L_\nu}\right).$$
   - *On $Y_{\perp \nu}$:* Plaquette variables decouple into independent 2D tori $P \cong \mathbb{Z}_{L_\alpha} \times \mathbb{Z}_{L_\beta}$ of area $A = L_\alpha L_\beta \ge L_{\min}^2$. Any punctured torus reduces by axial gauge to independent plaquettes. On a completely filled 2D torus $P$ with $h_p = |f_p|^{12}$, integrating a spanning tree and dual spanning tree leaves two holonomies $(A, B)$ with $\int \chi_j(A B A^{-1} B^{-1})\, dA\, dB = 1/d_j$, yielding the exact heterogeneous Migdal torus formula $Z_P = \sum_{j \ge 0} \prod_{p \in P} \lambda_j(h_p)$ ($\chi(T^2) = 0$). Generalized Hölder and Parseval ($\sum_j |\lambda_j(h_p)|^2 \le \sum_j d_j^2 |\lambda_j(h_p)|^2 \le \|h_p\|_\infty \|h_p\|_1$) give
     $$|Z_P| \le \prod_{p \in P} \left(\|h_p\|_1 \left(\frac{\|h_p\|_\infty}{\|h_p\|_1}\right)^{1/A}\right).$$
   - Averaging geometrically over the $3$ choices of $\nu \neq \mu$ (each $p \in Y_t$ lies in $Y_{\parallel \nu}$ twice and $Y_{\perp \nu}$ once) gives per-plaquette factor $\|f_p\|_4^{2/3}\|f_p\|_{12}^{1/3} \cdot (\|f_p\|_\infty^4 / \|f_p\|_4^4)^{1/(6 L_{\min})} \cdot (\|f_p\|_\infty^{12} / \|f_p\|_{12}^{12})^{1/(36 L_{\min}^2)}$.
3. **Geometric mean over all 4 directions $\mu \in \{1,2,3,4\}$:** Every plaquette $p \in S$ lies in $S_{\parallel \mu}$ for exactly $2$ directions $\mu$ and in $S_{\perp \mu}$ for exactly $2$ directions $\mu$. Taking the $1/4$-th power of the product over $\mu = 1,2,3,4$ pairs $\sqrt{K(f_p) M(f_p)}$ with the square-root winding factors $\text{wind}_H$ and $\text{wind}_I$. Finally, $M_h(\beta)/u_{1/2}(\beta) \le M_h^{\text{rat}}(\beta_{\text{lo}}, \beta_{\text{hi}})$ follows from $g_h(x; \beta)/u_{1/2}(\beta) = \frac{\beta^2}{2 I_2(\beta)} \cdot \frac{\sinh(\beta x)}{\beta}$ (first factor decreasing in $\beta$, second pointwise increasing in $\beta$), and $M_i(\beta) \le M_i^{\text{hi}}(\beta_{\text{hi}})$ follows from the $L^p$ triangle inequality on $g_i = 3 u_1 \chi_1 + \sum_{m \ge 2} d_m u_m \chi_m$ plus Lemma 3.1. The uniform winding ratios $9^{1/(2L_{\min})}$ and $28^{1/(2L_{\min})}$ on $(0, 13/25]$ are verified in Check 2 using $|x| \le |\sinh(\beta x)/\beta| \le \sinh(\beta_{\text{hi}})/\beta_{\text{hi}}$ for $g_h$, and $\|g_i\|_\infty / \beta^2 \le (\cosh\beta_{\text{hi}}-1)/\beta_{\text{hi}}^2$, $\|g_i\|_p/\beta^2 \ge \|g_i\|_2/\beta^2 \ge 3 u_1(\beta)/\beta^2 \ge \frac{1}{16}/(I_1(\beta_{\text{hi}})/\beta_{\text{hi}})$ for $g_i$. $\square$

### Lemma 3.4 (1-Link Pure-Degree-2 $H$-Bubble Factorization & Degree-2 Patch Collapse; `PROVED`)

Let $\gamma = (H, I)$ be a valid polymer. Call a link $\ell \in L(H)$ **pure degree-2** ($\ell \in L_2^{\text{pure}}(\gamma)$) if $\deg_H(\ell) = 2$ and $\deg_I(\ell) = 0$.
1. *(1-link bubble factorization)*: Suppose $C \subseteq H$ is a closed pure-degree-2 $H$-surface ($\deg_H(\ell) = 2$ for every $\ell \in L(C)$) that shares **at most one** link $\ell^*$ with $(H \setminus C) \cup I$. Then integrating out all links of $L(C) \setminus \{\ell^*\}$ yields a constant **independent of $U_{\ell^*}$** (by Haar gauge invariance at one endpoint of $\ell^*$), so $w_{+1}(\gamma) = w_{+1}(C) \cdot w_{+1}(\gamma \setminus C)$.
2. *(Pure degree-2 bound)*: For any connected closed pure-degree-2 $H$-surface $C$ ($|C| \ge 6$), integrating out a spanning tree of $|C| - 1$ links of the dual graph of $C$ collapses all $|C|$ plaquettes into a single $|C|$-fold convolution $g_h^{*|C|}$, yielding
   $$|w_{+1}(C)| \le \|g_h^{*|C|}\|_\infty = \sum_{r \ge 0} (2r+2)^2 u_{r+1/2}(\beta)^{|C|} \le C_h(\beta) u_{1/2}(\beta)^{|C|}, \qquad C_h(\beta) := 4 + \sum_{r \ge 1} (2r+2)^2 \left(\frac{u_{r+1/2}(\beta)}{u_{1/2}(\beta)}\right)^2.$$
3. *(Open degree-2 patch collapse)*: Let $C \subseteq H$ be any connected component of $H$ under adjacency across $L_2^{\text{pure}}(\gamma)$ with $|C| = k \ge 1$. Integrating a spanning tree of $k - 1$ links in $L_2^{\text{pure}}(\gamma)$ collapses $\prod_{p \in C} g_h(U_p)$ into a single convolution $g_h^{*k}(W_C)$ of the boundary links $\partial C := L(C) \setminus L_2^{\text{pure}}(\gamma)$ (leaving any remaining cycle links in $L_2^{\text{pure}}(\gamma) \cap L(C)$ integrated trivially after taking $\|g_h^{*k}\|_\infty$ or $\|g_h^{*k}\|_{L^q}$). In particular, $\|g_h^{*k}\|_\infty \le C_h(\beta) u_{1/2}(\beta)^k$ for all $k \ge 2$, and for $q \in \{2, 3, 4, 6\}$:
   $$\|g_h\|_q \le \bigl(2\|\chi_{1/2}\|_q + t_1(\beta)\bigr) u_{1/2}(\beta), \qquad \|g_h^{*k}\|_q \le \bigl(2\|\chi_{1/2}\|_q + t_2(\beta)\bigr) u_{1/2}(\beta)^k \quad (k \ge 2),$$
   where $t_1 := \sum_{r \ge 1} (2r+2)^2 \frac{u_{r+1/2}}{u_{1/2}}$, $t_2 := \sum_{r \ge 1} (2r+2)^2 \bigl(\frac{u_{r+1/2}}{u_{1/2}}\bigr)^2$, and exact norms on $SU(2)$ are $2\|\chi_{1/2}\|_2 = 2$, $2\|\chi_{1/2}\|_3 = 4(8/(15\pi))^{1/3}$, $2\|\chi_{1/2}\|_4 = 32^{1/4}$, $2\|\chi_{1/2}\|_6 = 320^{1/6}$. $\square$

### Lemma 3.5 (Patch Boundary & Self-Loop Classification; `PROVED`, Verified Exhaustively in Check 1)

Prune recursively from any polymer $\gamma$ all 1-link-attached closed pure-degree-2 $H$-surfaces (by Lemma 3.4(1), they factorize out and are absorbed into the link factor $e^{B_{\deg 2}}$ in Section 5). Call the resulting polymer a **core polymer** $\gamma_0 = (H, I)$ (either $\gamma$ itself is a pure degree-2 polymer, or $\gamma_0$ has no 1-link-attached closed pure-degree-2 $H$-surfaces). Let $C$ be any $L_2^{\text{pure}}(\gamma_0)$-connected patch of $H$ of size $k = |C| \ge 1$, and let $b(C) := 4k - 2 |L_2^{\text{pure}}(\gamma_0) \cap L(C)|$ be its number of boundary half-edges (each link $\ell \in \partial C$ contributes $\deg_C(\ell)$ to $b(C)$). Call $C$ a **self-loop patch** if some link $\ell \in \partial C$ satisfies $\deg_C(\ell) \ge 2$. Then:
1. $k = 1 \implies b(C) = 4$ (no self-loop).
2. $k = 2 \implies b(C) = 6$ (no self-loop, since two distinct plaquettes in $\mathbb{Z}^4$ share at most one link).
3. $k = 3 \implies b(C) \ge 6$, and if $C$ has a self-loop then $b(C) \ge 8$.
4. $k = 4 \implies b(C) \ge 6$, and if $C$ has a self-loop then $b(C) \ge 8$.
5. $k = 5 \implies b(C) \ge 4$, and if $C$ has a self-loop then $b(C) \ge 6$.
6. $k \ge 6 \implies b(C) \ge 4$ ALWAYS (with or without a self-loop).

*Proof.* Cases $k \le 5$ are verified both combinatorially and by **exhaustive enumeration of all $1 + 2 + 12 + 95 + 1267 = 1377$ $B_4$-equivalence classes** of link-connected plaquette sets of size $k \le 5$ in $\mathbb{Z}^4$ and all spanning subsets $E_2 \subseteq \{\ell : \deg_K(\ell) = 2\}$ in Check 1 (`min_b = {1: 4, 2: 6, 3: 6, 4: 6, 5: 4}`, `min_b_selfloop = {1: none, 2: none, 3: 8, 4: 8, 5: 6}`). For $k \ge 6$: if $C$ is not a closed $\mathbb{Z}_2$-surface, its $\mathbb{Z}_2$-boundary $\partial_{\mathbb{Z}_2} C \subseteq \partial C$ is a nonempty union of cycles in the girth-$4$ graph $\Lambda$, so $b(C) \ge |\partial_{\mathbb{Z}_2} C| \ge 4$. If $C$ is a closed $\mathbb{Z}_2$-surface, then since $\gamma_0$ is a core polymer (not pure degree-2 and containing no 1-link-attached closed pure-degree-2 $H$-surfaces), $|\partial C| \ge 2$, and every link $\ell \in \partial C$ has $\deg_C(\ell) \ge 2$, giving $b(C) \ge 2 \times 2 = 4$. $\square$

### Proposition 3.6 (Full 2-Phase Greedy Elimination & Discharging Weight Bound; `PROVED`, Verified in Check 2)

Fix discharging parameters $\rho = 117/100$, $\eta_4 = 113/100$, $\eta_6 = 115/100$ (with $\eta_6 \ge \eta_4 > 1$), and define $B_1 := \rho \eta_4^4$, $B_2 := \rho^2 \eta_4^6$, $B_3 := \rho^3 \eta_4^6$, $B_4 := \rho^4 \eta_4^6$, $B_5 := \rho^5 \eta_4^4$, $B_{345} := \min(B_3, B_4, B_5)$,
$$\text{reqS} := \max\!\left(1,\; \left(\frac{\min(C_h, W_{1,H}^2/u_{1/2}^2)}{B_2}\right)^{1/6},\; \left(\frac{C_h}{B_3}\right)^{1/6},\; \left(\frac{C_h}{B_4}\right)^{1/6},\; \left(\frac{C_h}{B_5}\right)^{1/4}\right), \qquad S_1 := \left(\frac{B_1}{W_{1,H}/u_{1/2}}\right)^{1/4}.$$
Suppose (verified in exact rational arithmetic in Check 2 on $[0, 1/2]$, $[1/2, 253/500]$, and $[1/2, 13/25]$):
- **(D1)** $C_h \le \rho^3 \eta_4^8$, $C_h \le \rho^5 \eta_4^6$, $C_h \le \rho^6 \eta_4^4$, and $W_{1,H}/u_{1/2} < B_1$;
- **(D2)** For every $d \in \{4, 6\}$, every $c \in \{0, 1, \dots, d - 2\}$ (setting $q := d - c \ge 2$), every $a \in \{0, \dots, q - 1\}$ ($b := q - a \ge 1$), and every $b_2 \in \{0, \dots, b\}$ ($b_3 := b - b_2$), either the surplus check $S_1^a (\eta_6/\eta_4)^d \ge \text{reqS}^b$ holds, OR the Hölder elimination check holds:
  $$\bigl(n_q + t_1\bigr)^a \bigl(n_q + t_2\bigr)^b \le B_1^a B_2^{b_2} B_{345}^{b_3} \left(\frac{\eta_6}{\eta_4}\right)^d,$$
  where $n_q := 2\|\chi_{1/2}\|_q$ for $q \in \{2, 3, 4, 6\}$ and $n_5 := n_6 = 320^{1/6}$ (since $\|\cdot\|_5 \le \|\cdot\|_6$).

Define link multipliers $m_2 := (\eta_4 \cdot \text{reqS})^2$, $m_4 := \text{reqS}^4$, $m_6 := \max(1, \text{reqS} \cdot \eta_4 / \eta_6)^6$. Then for EVERY core polymer $\gamma_0 = (H, I)$ (not pure degree-2) on any even torus $\Lambda$ with all sides $\ge 1024$:
$$|w_{+1}(\gamma_0)| \le (\rho u_{1/2}(\beta))^{|H|} \, W_{1,I}^{|I|} \left(\prod_{\ell : \deg_H(\ell) = 4} \eta_4^4\right) \left(\prod_{\ell : \deg_H(\ell) = 6} \eta_6^6\right) \prod_{\substack{\ell \in L(H) \\ \deg_I(\ell) \ge 1}} m_{\deg_H(\ell)}.$$

*Proof.* Partition $H$ into its $L_2^{\text{pure}}(\gamma_0)$-connected patches $\{C\}$. Assign to each patch $C$ of size $k$ and boundary half-edge count $b(C)$ its base budget $\rho^k \eta_4^{b(C)}$ (coming from $\rho$ per plaquette and $\eta_4$ per boundary half-edge; note each $H$-$I$ interface link with $\deg_H = 2, \deg_I \ge 1$ supplies $(\eta_4 \cdot \text{reqS})^2$, each $\deg_H = 4, \deg_I \ge 1$ supplies $(\eta_4 \cdot \text{reqS})^4$, and each $\deg_H = 6, \deg_I \ge 1$ supplies $\eta_6^6 m_6 \ge (\eta_4 \cdot \text{reqS})^6$, leaving every $\deg_H = 6, \deg_I = 0$ link with an unused extra factor $(\eta_6/\eta_4)^6$).
- **Phase 1 (Self-paid patches):** Pull out in $L^\infty$ (by Lemma 3.4(3), cost $C_h u_{1/2}^k$) every patch $C$ satisfying $\rho^k \eta_4^{b(C)} \ge C_h$, and mark $C$ eliminated. By Lemma 3.5 and (D1), this eliminates every $k \ge 6$ patch, every $k = 5$ patch with $b \ge 6$, every $k = 3, 4$ patch with $b \ge 8$, and in particular **every single self-loop patch**. Every remaining active patch is therefore **simple** (meets every link $\ell \notin L_2^{\text{pure}}$ at most once) and is either a surplus patch ($k = 1, b = 4$, base budget $B_1$) or a deficit patch ($(k, b) \in \{(2, 6), (3, 6), (4, 6), (5, 4)\}$, needing at most $\text{reqS}$ per boundary half-edge).
- **Phase 2 (Greedy Hölder elimination of $\deg_I = 0$ high-degree links):** While there exists an unvisited link $\ell$ with $\deg_H(\ell) = d \in \{4, 6\}$ and $\deg_I(\ell) = 0$ incident to $a$ active $k = 1$ patches and $b \ge 1$ active deficit patches ($c := d - a - b$ half-edges belonging to already-eliminated patches) that fails the surplus test $S_1^a (\eta_6/\eta_4)^d < \text{reqS}^b$:
  - If $a + b = 1$ ($a = 0, b = 1$), the unique remaining active patch meets $\ell$ once; integrating $U_\ell$ yields $\int g_h^{*k}(U_\ell W)\, dU_\ell = 0$, so $w_{+1}(\gamma_0) = 0$ identically.
  - If $q := a + b \ge 2$, collapse the internal spanning trees of the $b$ deficit patches and integrate $U_\ell$ by Hölder's inequality with exponent $q$ over the $q$ distinct active patches meeting $\ell$ (each appears linearly once in $U_\ell$). By right-invariance of Haar measure, $\int |g_h^{*k}(U_\ell W)|^q\, dU_\ell = \|g_h^{*k}\|_q^q$ is a pure constant independent of all other links of the lattice! Thus all $a + b$ patches are simultaneously eliminated from the integral at cost $\le (n_q + t_1)^a (n_q + t_2)^b u_{1/2}^{\sum k_j}$, which is paid by their unused base budgets $B_1^a B_2^{b_2} B_{345}^{b_3}$ times $\ell$'s unused $(\eta_6/\eta_4)^d$ by (D2). Mark those $a + b$ patches eliminated.
- **Phase 3 (Surviving patches):** When Phase 2 terminates, every remaining active deficit patch has every one of its $b(C)$ boundary half-edges at either an $H$-$I$ interface link (which directly supplies $\text{reqS}$) or an uneliminated $\deg_I = 0$ link satisfying $S_1^a (\eta_6/\eta_4)^d \ge \text{reqS}^b$ (where each active $k = 1$ patch sends $S_1 = (B_1/(W_{1,H}/u_{1/2}))^{1/4}$ to each of its $4$ distinct boundary links, paying $\text{reqS}$ to every active deficit patch at $\ell$). Pull out all surviving $k \in \{3, 4, 5\}$ patches (and $k = 2$ patches if $C_h \le W_{1,H}^2/u_{1/2}^2$) in $L^\infty$ (cost $C_h u_{1/2}^k \le B_k \text{reqS}^{b(C)} u_{1/2}^k$). Leave all surviving $k = 1$ patches (and $k = 2$ patches when $W_{1,H}^2/u_{1/2}^2 < C_h$, without integrating their internal link) together with all plaquettes of $I$, and apply Proposition 3.3 to bound the remaining integral by $W_{1,H}^{|H_{\text{surv}}|} W_{1,I}^{|I|}$. Multiplying all factors yields the claimed bound. $\square$

---

## Section 4: Sharp Combinatorial Entropy & Global $3^{24}$ Certification (Theorem A)

### 4.1 Bipartite even-vertex $K_{2,2,2,2}$ representation and queue recursion (`PROVED`)

On any even 4-torus $\Lambda$ (all sides $\ge 4$ even), every plaquette $p \in \mathcal{P}(\Lambda)$ contains **exactly two** diagonally opposite even vertices $v, v' \in \mathcal{V}_{\text{even}}$ with $v' - v \in D_4 := \{(\pm e_a \pm e_b) : 0 \le a < b < 4\}$ ($|D_4| = 24$), and every link $\ell \in \mathcal{E}(\Lambda)$ has **exactly one** even endpoint $v \in \mathcal{V}_{\text{even}}$ (corresponding to one of the $8$ unit vectors $\pm e_0, \pm e_1, \pm e_2, \pm e_3$ at $v$).

Therefore, the star of plaquettes incident to a fixed even vertex $v \in \mathcal{V}_{\text{even}}$ is canonically isomorphic to the $24$-edge graph **$K_{2,2,2,2}$**, whose $8$ vertices are the $8$ links incident to $v$ (partitioned into $4$ opposite pairs $\{+e_a, -e_a\}$) and whose $24$ edges are the $24$ plaquettes incident to $v$ (joining non-opposite incident links). The hyperoctahedral group $B_4$ ($|B_4| = 384$) acts by lattice isometries fixing $v$ and induces the full automorphism group of $K_{2,2,2,2}$.

For any core polymer $\gamma_0 = (H, I)$ and any even vertex $v \in \mathcal{V}_{\text{even}}$, let $B_H(v) \subseteq E(K_{2,2,2,2})$ and $B_I(v) \subseteq E(K_{2,2,2,2}) \setminus B_H(v)$ be the sets of $H$- and $I$-plaquettes incident to $v$. By Proposition 2.1(S1)–(S2):
- $B_H(v)$ is an **Eulerian subgraph** of $K_{2,2,2,2}$ (every vertex $u \in \{0,\dots,7\}$ has even degree $\deg_H(u) \in \{0, 2, 4, 6\}$; there are exactly $2^{24 - 8 + 1} = 2^{17} = 131{,}072$ Eulerian subgraphs, partitioning into **$560$ $B_4$-orbits**);
- For every vertex $u \in \{0,\dots,7\}$ with $\deg_H(u) = 0$, $\deg_I(u) \neq 1$.

Moreover, **every single factor** in the weight bound of Proposition 3.6 times the link decay factor $E_L^{|L(\gamma_0)|}$ (where $E_L \ge 1$) factorizes **EXACTLY** across even vertices and plaquettes:
$$|w_{+1}(\gamma_0)| \, E_L^{|L(\gamma_0)|} \le t_{\text{eff}}^{|H|} \, W_{1,I}^{|I|} \prod_{v \in \mathcal{V}_{\text{even}}} \omega\bigl(B_H(v), B_I(v)\bigr), \qquad t_{\text{eff}} := \rho u_{1/2}(\beta),$$
where the local even-vertex factor is
$$\omega(B_H, B_I) := \left(\prod_{\deg_H(u)=4} \eta_4^4\right) \left(\prod_{\deg_H(u)=6} \eta_6^6\right) \left(\prod_{\substack{\deg_H(u) \ge 2 \\ \deg_I(u) \ge 1}} m_{\deg_H(u)}\right) E_L^{|\{u : \deg_H(u) + \deg_I(u) > 0\}|}.$$
(Because every link $\ell$ has a unique even endpoint $v$, its factors $\eta_4^4, \eta_6^6, m_k, E_L$ are counted **once and only once** at $v$!)

Now explore any link-connected core polymer $\gamma_0$ starting from a rooted even vertex $v_0$ via a deterministic queue algorithm: maintain a set $Q$ of discovered-but-unpopped even vertices. Whenever an even vertex $v$ is popped from $Q$, let $A_H(v) \subseteq B_H(v)$ and $A_I(v) \subseteq B_I(v)$ be the sets of $H$- and $I$-plaquettes joining $v$ to already-popped neighbors. Because any two plaquettes sharing a link $\ell$ necessarily share its unique even endpoint, link-connectivity of $P(\gamma_0)$ is equivalent to connectivity of the even-vertex graph joined by plaquettes in $H \cup I$; hence $A_H(v) \cup A_I(v) \neq \emptyset$ for every $v \neq v_0$.

Assign queue multipliers $M_H > 0$ per newly discovered $H$-plaquette and $M_I > 0$ per newly discovered $I$-plaquette, and set $z_H := t_{\text{eff}} M_H$, $z_I := W_{1,I} M_I$. Because each plaquette $p \in H$ (resp. $p \in I$) is discovered **once** from its first popped even endpoint (paying $t_{\text{eff}} M_H = z_H$, resp. $W_{1,I} M_I = z_I$) and is already known in $A_H$ (resp. $A_I$) when its second even endpoint is popped (consuming $M_H$, resp. $M_I$), standard backward induction on the queue exploration yields:

**Lemma 4.1 (Global $3^{24}$ Even-Vertex Queue Criterion; `PROVED`).** Suppose there exist $M_H, M_I > 0$ (with $z_H = t_{\text{eff}} M_H$, $z_I = W_{1,I} M_I$) such that for **EVERY** pair of disjoint edge sets $(A_H, A_I)$ of $K_{2,2,2,2}$ with $A_H \cup A_I \neq \emptyset$ ($3^{24} - 1$ pairs in total):
$$\sum_{\substack{B_H \supseteq A_H \text{ Eulerian} \\ B_I \subseteq (E \setminus B_H) \setminus A_I \text{ valid with } A_I}} z_H^{|B_H \setminus A_H|} \, z_I^{|B_I|} \, \omega\bigl(B_H, A_I \cup B_I\bigr) \le M_H^{|A_H|} \, M_I^{|A_I|}. \tag{Q}$$
Then for every finite set of already-popped vertices and every queue step, summing over all extensions of the undiscovered portion of any core polymer $\gamma_0$ is bounded by $1$ per unit of budget $M_H^{|A_H|} M_I^{|A_I|}$ already paid by the discovered boundary edges. $\square$

### 4.2 Exact 8-vertex Möbius inversion & the `d_core` reduction (`PROVED`)

Directly testing all $3^{24} - 1 \approx 2.8 \times 10^{11}$ pairs $(A_H, A_I)$ is infeasible, so we eliminate $A_I$ **analytically** via an exact 8-vertex Möbius transform on each of the $560$ $B_4$-orbits of $B_H$:

**Lemma 4.2 (Exact 8-Vertex Möbius Representation & `d_core` Reduction; `PROVED`).** Fix an Eulerian subgraph $B_H \subseteq E(K_{2,2,2,2})$ and let $F := E(K_{2,2,2,2}) \setminus B_H$. For any $A_I \subseteq F$, define its vertex signature $s = (s_0, \dots, s_7)$ by:
- if $\deg_H(u) = 0$: $s_u := \min(\deg_{A_I}(u), 2) \in \{0, 1, 2\}$ (radix $r_u = 3$);
- if $\deg_H(u) \ge 2$: $s_u := \min(\deg_{A_I}(u), 1) \in \{0, 1\}$ (radix $r_u = 2$).

Let $\operatorname{arr}_{B_H}[s]$ be the **unrestricted** $B_I$-sum over ALL subsets $B_I \subseteq F$ (ignoring the exclusion $B_I \cap A_I = \emptyset$) weighted by $z_I^{|B_I|}$ and the exact vertex multipliers induced by $(B_H, s)$:
- at $u$ with $\deg_H(u) \ge 2$: weight $m_{\deg_H(u)}$ if $\deg_{B_I}(u) + s_u \ge 1$, else $1$;
- at $u$ with $\deg_H(u) = 0$: if $s_u = 0$, forbid $\deg_{B_I}(u) = 1$ and weight $E_L$ for $\deg_{B_I}(u) \ge 2$, $1$ for $\deg_{B_I}(u) = 0$; if $s_u = 1$, forbid $\deg_{B_I}(u) = 0$ and weight $E_L$ for $\deg_{B_I}(u) \ge 1$; if $s_u = 2$, weight $E_L$ for all $\deg_{B_I}(u) \ge 0$.

Then:
1. *(Exact integer Möbius evaluation)*: Writing $F_{\text{forb}, \text{ones}} := \sum_{B_I \subseteq F:\, \deg(u)=0\text{ on forb},\, \deg(u)=1\text{ on ones}} z_I^{|B_I|}$ (computed recursively with exact integer numerator over $Q_z^{24}$), applying the $8$-axis in-place radix-$2$/$3$ transform
   - ($r_u = 2$): $(v_a, v_z) \mapsto \bigl(m_u v_a + (1 - m_u) v_z,\; m_u v_a\bigr)$,
   - ($r_u = 3$): $(v_a, v_z, v_o) \mapsto \bigl(E_L(v_a - v_o) + (1 - E_L) v_z,\; E_L(v_a - v_z),\; E_L v_a\bigr)$
   computes $\operatorname{arr}_{B_H}[s]$ **EXACTLY** for all $\prod_u r_u \le 3^8 = 6561$ signatures $s$ in exact Python `int` over common denominator $Q_z^{24} Q_m^8$ (zero rounding error in any subtraction!).
2. *(Exact `d_core` inequality)*: Let $D(B_H, s) := \{u : \deg_H(u) = 0,\; s_u = 1\}$ ($n_D := |D|$), and let $d_{\min}(B_H, s)$ be any valid lower bound on $|A_I|$ over all $A_I \subseteq F$ realizing signature $s$ (specifically, the exact maximum of $\lceil \frac{1}{2}\sum_u s_u \rceil$ and $\sum_{u \in S_2} s_u - |E(F[S_2])|$ where $S_2 = \{u : \deg_H(u) = 2, s_u = 1\}$, after checking realizability $\deg_{F[U]}(u) \ge s_u$ for all $u \in U := \{u : s_u \ge 1\}$ and $d_{\min} \le |E(F[U])|$). Put $d_{\text{core}} := \max(0, d_{\min}(B_H, s) - n_D)$. Then for EVERY $A_I \subseteq F$ with signature $s$:
   $$S_I(B_H, A_I) := \sum_{\substack{B_I \subseteq F \setminus A_I \\ \text{valid with } A_I}} z_I^{|B_I|} \prod_u \text{wt}_u(B_H, A_I \cup B_I) \le (1 + z_I)^{-d_{\text{core}}} \, \operatorname{arr}_{B_H}[s].$$

*Proof.* Part (1) is immediate from inclusion–exclusion along each coordinate $u \in \{0,\dots,7\}$: $v_a$ is the sum with no constraint at $u$, $v_z$ restricts to $\deg_{B_I}(u) = 0$, and $v_o$ restricts to $\deg_{B_I}(u) = 1$, so $E_L(v_a - v_o) + (1 - E_L) v_z = E_L(v_a - v_o - v_z) + 1 \cdot v_z$ weights $\deg = 0$ by $1$, $\deg = 1$ by $0$, and $\deg \ge 2$ by $E_L$. For Part (2), let $A_{\text{core}} \subseteq A_I$ be the subset of edges of $A_I$ having **neither** endpoint in $D$. Since every vertex $u \in D$ has $\deg_{A_I}(u) = 1$, at most $n_D$ edges of $A_I$ touch $D$, hence $|A_{\text{core}}| \ge |A_I| - n_D \ge \max(0, d_{\min} - n_D) = d_{\text{core}}$. For every endpoint $u$ of an edge $e \in A_{\text{core}}$, we have $s_u \ge 1$ and $u \notin D$, so either $\deg_H(u) \ge 2$ (weight $m_u$ for all $\deg_{B_I}(u) \ge 0$) or $\deg_H(u) = 0, s_u = 2$ (weight $E_L$ and no validity constraint for all $\deg_{B_I}(u) \ge 0$). Thus for every valid $B_I \subseteq F \setminus A_I$ and every subset $C \subseteq A_{\text{core}}$, the disjoint union $B_I \sqcup C \subseteq F$ is valid in $\operatorname{arr}_{B_H}[s]$ with the **identical** vertex weights and factor $z_I^{|B_I|+|C|}$. Summing over $C \subseteq A_{\text{core}}$ yields $(1 + z_I)^{|A_{\text{core}}|} S_I(B_H, A_I) \le \operatorname{arr}_{B_H}[s]$, proving the claim. $\square$

### 4.3 Exact certification of $A_H = \emptyset$ (125 orbits) and $A_H \neq \emptyset$ ($2^{24}-1$ Merged-State Exact-$r$ B&B; `PROVED`)

We verify condition (Q) for all $3^{24} - 1$ pairs $(A_H, A_I) \neq (\emptyset, \emptyset)$ in two exhaustive parts (Check 3 in Section 8):

1. **Case $A_H = \emptyset, A_I \neq \emptyset$ (125 $B_4$-orbits):** Let $s \in \{0,1,2\}^8 \setminus \{0\}$ be the signature of $A_I$ with respect to the empty graph $0$ ($d_{\min,0} := d_{\min}(0, s) \le |A_I|$). Under $B_4$, the $3^8 - 1 = 6560$ nonempty signatures partition into exactly **$125$ $B_4$-orbits** (of which $114$ are realizable on $K_{2,2,2,2}$). For any $A_I$ with signature $s$, every Eulerian $B_H \subseteq E \setminus A_I$ has $S_I(B_H, A_I) \le (1 + z_I)^{-\max(0, d_{\min,0} - n_D(B_H, s))} \operatorname{arr}_{B_H}[\pi_{B_H}(s)]$, where $\pi_{B_H}(s)$ projects $s_u = 2 \mapsto 1$ on vertices with $\deg_H(u) \ge 2$. Summing over ALL $2^{17}$ Eulerian masks $B_H$ (dropping the restriction $B_H \cap A_I = \emptyset$, which only increases the nonnegative sum!) is $B_4$-invariant in $s$; therefore, averaging over all distinct $B_4$-images of $s$ inside each of the $560$ $B_H$-orbits computes the **exact** upper bound on $\text{LHS}(\emptyset, A_I) / M_I^{d_{\min,0}}$. Check 3 verifies in exact `Fraction` arithmetic that the maximum over all $114$ realizable orbits is $\le 0.62550 \le 1$ (Theorem B) and $\le 0.70217 \le 1$ (Theorem A).
2. **Case $A_H \neq \emptyset$, arbitrary $A_I$ ($2^{24} - 1$ subsets):** For each of the $560$ $B_H$-orbits, define the orbit-level worst-case $I$-factor
   $$\widetilde{S}_I(B_H) := \max\!\left(\operatorname{arr}_{B_H}[0],\; \max_{\substack{s \neq 0 \text{ realizable}}} \frac{(1 + z_I)^{-d_{\text{core}}(B_H, s)} \operatorname{arr}_{B_H}[s]}{M_I^{d_{\min}(B_H, s)}}\right).$$
   By Lemma 4.2(2), for EVERY $A_I \subseteq E \setminus B_H$, $S_I(B_H, A_I) / M_I^{|A_I|} \le \widetilde{S}_I(B_H)$ (since $M_I > 1$ and $|A_I| \ge d_{\min}$). Substituting into (Q) reduces ALL $3^{24} - 2^{24}$ mixed pairs to the $2^{24} - 1$ inequalities:
   $$\forall\, \emptyset \neq A_H \subseteq E(K_{2,2,2,2}): \qquad \sum_{B_H \supseteq A_H \text{ Eulerian}} z_H^{|B_H|} \omega_{\text{pure}}(B_H) \widetilde{S}_I(B_H) \le (z_H M_H)^{|A_H|}. \tag{Q'}$$
   By $B_4$-transitivity on the $24$ edges, we fix $e_0 \in A_H$ ($2^{23}$ remaining subsets). To certify all $2^{23}$ subsets rigorously in exact integer arithmetic (`SCALE = 10**24`, rounding every LHS weight UP to `W_oid_int` and every RHS threshold $(z_H M_H)^d$ DOWN to `D_int[d] > 0`), we run **Merged-State Exact-$r$ Branch-and-Bound**:
   - A subproblem fixes `must_in` ($d_0 := |\text{must\_in}|$) and `rem` (remaining undecided edges), and stores `state`: a dictionary mapping the projection $k := B_H \cap \text{rem}$ to the **merged sum** of weights $W(B_H)$ over all Eulerian $B_H \supseteq \text{must\_in}$ with $B_H \cap \text{rem} = k$.
   - For ANY subset $R \subseteq \text{rem}$ of size $r := |R|$, the valid masks $B_H \supseteq \text{must\_in} \cup R$ MUST have $|B_H \cap \text{rem}| \ge r$! Therefore the sum of `state[k]` over all $k$ with $|k| \ge r$ (the suffix sum `suf[r]`) is a **RIGOROUS UPPER BOUND** on the LHS of (Q') for **EVERY** $R \subseteq \text{rem}$ of size $r$!
   - If `suf[r] <= D_int[d0 + r]` holds for EVERY $r \in \{0, \dots, |\text{rem}|\}$, the **ENTIRE** $2^{|\text{rem}|}$-subset subtree is simultaneously certified and pruned!
   - Otherwise, pick the edge $e \in \text{rem}$ with maximum total weight in the failing suffix, and branch into `state_in` ($e \in A_H$, requiring $e \in B_H$ and incrementing $d_0 \mapsto d_0 + 1$) and `state_out` ($e \notin A_H$, merging masks with and without $e$).

### Theorem A (Bulk Polymer Weight–Entropy Summability on $[0, 13/25]$; `PROVED`)

For every bare coupling $\beta \in [0, 13/25] = [0, 0.52]$, every even 4-torus $\Lambda$ with all sides $L_\mu \ge 1024$, and every twist configuration $\epsilon \in \{\pm 1\}^{\mathcal{P}(\Lambda)}$, the global $3^{24} - 1$ queue condition (Q) holds with $\lambda = 0$, $B_{\deg 2} \le 6/10000$, $(\rho, \eta_4, \eta_6) = (117/100, 113/100, 115/100)$, $M_I = 165/100$, $z_H = 21/100$, and $M_H \le z_H / (\rho u_{1/2}^{\text{hi}}) \approx 1.3961$. Consequently, for every link $\ell \in \mathcal{E}(\Lambda)$, the sum of absolute polymer weights $\sum_{\gamma : L(\gamma) \ni \ell} |w_\epsilon(\gamma)|$ converges absolutely and uniformly in $\Lambda$ and $\epsilon$.

*Proof.* By Propositions 2.1, 3.3, 3.6 and Lemmas 3.1–3.5, 4.1–4.2, together with exact rational/integer Checks 1, 2, 3, and 4 (`B_hi_A <= 6/10000`, `max_AH0 = 0.70217 <= 1`, and $2^{24}-1$ exact integer B&B passing in `270,723` nodes; interval dominance $[0, 1/2] \le [1/2, 13/25]$ verified in Check 2). $\square$

---

## Section 5: Real-Axis Fernández–Procacci Cluster Expansion (Theorem B)

### 5.1 Self-contained Fernández–Procacci pinned cluster-sum bound (`PROVED` / `CITED`: Fernández–Procacci 2007, *Comm. Math. Phys.* **274**, 123–140, Theorem 1)

**Proposition 5.1 (Fernández–Procacci Cluster Expansion for Link-Disjoint Polymers; `PROVED`).** Let $\mathcal{G}$ be the finite set of polymers on $\Lambda$ with real weights $w(\gamma)$ and compatibility $\gamma \sim \gamma' \iff L(\gamma) \cap L(\gamma') = \emptyset$. Suppose there exist $\lambda_1 > 0$ and $\delta > 0$ such that for EVERY link $\ell \in \mathcal{E}(\Lambda)$:
$$\sum_{\gamma : L(\gamma) \ni \ell} |w(\gamma)| \, e^{(\lambda_1 + \delta) |L(\gamma)|} \le e^{\lambda_1} - 1. \tag{FP}$$
Then $\Xi(\Lambda) = \sum_{\{\gamma_1,\dots,\gamma_m\}\text{ compat.}} \prod w(\gamma_i) \neq 0$, its logarithm admits the absolutely convergent Ursell/cluster expansion
$$\log \Xi(\Lambda) = \sum_{m \ge 1} \frac{1}{m!} \sum_{(\gamma_1, \dots, \gamma_m) \in \mathcal{G}^m} \phi^T(\gamma_1, \dots, \gamma_m) \prod_{i=1}^m w(\gamma_i),$$
and for EVERY link $\ell \in \mathcal{E}(\Lambda)$, the pinned exponential cluster sum satisfies:
$$\sum_{m \ge 1} \frac{1}{m!} \sum_{\substack{(\gamma_1, \dots, \gamma_m) \\ \exists i:\, \ell \in L(\gamma_i)}} |\phi^T(\gamma_1, \dots, \gamma_m)| \prod_{i=1}^m \bigl(|w(\gamma_i)| e^{\delta |L(\gamma_i)|}\bigr) \le e^{\lambda_1} - 1. \tag{FP-pin}$$

*Proof.* Set $\tilde{w}(\gamma) := |w(\gamma)| e^{\delta |L(\gamma)|} \ge 0$ and $\mu(\gamma) := e^{\lambda_1 |L(\gamma)|}$. By the Penrose tree-graph inequality (`CITED`: Penrose 1967; Fernández–Procacci 2007, Prop. 1), for every tuple $(\gamma_0, \gamma_1, \dots, \gamma_n)$,
$$|\phi^T(\gamma_0, \gamma_1, \dots, \gamma_n)| \le \sum_{T \in \mathcal{T}_{\text{Pen}}(\gamma_0, \dots, \gamma_n)} 1,$$
where $\mathcal{T}_{\text{Pen}}$ is the set of spanning trees $T$ on $\{0, 1, \dots, n\}$ rooted at $0$ such that (i) every tree edge joins incompatible polymers, and (ii) the children of every vertex $v$ in $T$ are **pairwise compatible** (pairwise link-disjoint!). Define $\varphi_N(\gamma_0)$ to be the sum over Penrose trees of height $\le N$ rooted at $\gamma_0$, weighted by $\frac{1}{n!}\prod_{i=1}^n \tilde{w}(\gamma_i)$. By induction on $N$: $\varphi_0(\gamma_0) = 1 \le \mu(\gamma_0)$, and for $N \ge 0$, every Penrose tree of height $\le N+1$ consists of a set of pairwise link-disjoint children $\{\eta_1, \dots, \eta_r\}$ each hitting $L(\gamma_0)$ with independent Penrose subtrees of height $\le N$:
$$\varphi_{N+1}(\gamma_0) \le \sum_{\substack{\{\eta_1, \dots, \eta_r\}\text{ pairwise link-disj.} \\ \forall j,\, L(\eta_j) \cap L(\gamma_0) \neq \emptyset}} \prod_{j=1}^r \bigl(\tilde{w}(\eta_j) \varphi_N(\eta_j)\bigr) \le \sum_{\substack{\{\eta_1, \dots, \eta_r\}\text{ pairwise link-disj.} \\ \forall j,\, L(\eta_j) \cap L(\gamma_0) \neq \emptyset}} \prod_{j=1}^r \bigl(\tilde{w}(\eta_j) e^{\lambda_1 |L(\eta_j)|}\bigr).$$
Because $\eta_1, \dots, \eta_r$ are pairwise link-disjoint, each link $\ell \in L(\gamma_0)$ can be touched by **at most one** $\eta_j$; hence the sum is bounded above by
$$\prod_{\ell \in L(\gamma_0)} \left(1 + \sum_{\eta : L(\eta) \ni \ell} \tilde{w}(\eta) e^{\lambda_1 |L(\eta)|}\right) \le \bigl(1 + (e^{\lambda_1} - 1)\bigr)^{|L(\gamma_0)|} = e^{\lambda_1 |L(\gamma_0)|} = \mu(\gamma_0).$$
Letting $N \to \infty$ gives $\sum_{n \ge 0} \frac{1}{n!} \sum_{(\gamma_1, \dots, \gamma_n)} |\phi^T(\gamma_0, \gamma_1, \dots, \gamma_n)| \prod_{i=1}^n \tilde{w}(\gamma_i) \le e^{\lambda_1 |L(\gamma_0)|}$ for every $\gamma_0$. Finally, by symmetry of $\phi^T$ and the union bound $\mathbf{1}_{\exists i:\, \ell \in L(\gamma_i)} \le \sum_{i=1}^m \mathbf{1}_{\ell \in L(\gamma_i)}$, the LHS of (FP-pin) is bounded by
$$\sum_{\gamma_0 : L(\gamma_0) \ni \ell} \tilde{w}(\gamma_0) \sum_{n \ge 0} \frac{1}{n!} \sum_{(\gamma_1, \dots, \gamma_n)} |\phi^T(\gamma_0, \gamma_1, \dots, \gamma_n)| \prod_{j=1}^n \tilde{w}(\gamma_j) \le \sum_{\gamma_0 : L(\gamma_0) \ni \ell} \tilde{w}(\gamma_0) e^{\lambda_1 |L(\gamma_0)|} \le e^{\lambda_1} - 1.$$
Absolute convergence on the real segment $t \in [0, 1]$ (scaling $w \mapsto t w$) ensures $\Xi(\Lambda) = \exp(\log \Xi(\Lambda)) \neq 0$. $\square$

### 5.2 Exact 1-link pure-degree-2 bubble forest bound & continuity bootstrap (`PROVED`, Verified in Check 4)

On any fixed finite even torus $\Lambda$, define the finite-volume generating sums (continuous in $\beta \in [0, 253/500]$ and vanishing at $\beta = 0$):
$$S_{\text{tot}}(\beta) := \max_{\ell \in \mathcal{E}(\Lambda)} \sum_{\gamma : L(\gamma) \ni \ell} |w_\epsilon(\gamma; \beta)| e^{\lambda |L(\gamma)|}, \qquad T_{\deg 2}(\beta) := \max_{\ell \in \mathcal{E}(\Lambda)} \sum_{\substack{\gamma \text{ pure deg-2 tree} \\ L(\gamma) \ni \ell}} |w_\epsilon(\gamma; \beta)| e^{\lambda (|L(\gamma)| - 1)},$$
where a *pure deg-2 tree* is a polymer obtained by recursively attaching closed pure-degree-2 $H$-surfaces along single cut-links. For any $\alpha \ge 0$, define the single-bubble pure-degree-2 sum
$$B_{\deg 2}(\beta, \alpha) := \sum_{\substack{C \text{ connected closed pure deg-2} \\ L(C) \ni \ell_0}} C_h(\beta) u_{1/2}(\beta)^{|C|} e^{2\alpha |C|}$$
(using $|L(C)| = 2|C|$ and Lemma 3.4(2)). By Check 4 (exhausting all $283$ $B_4$-orbits of nonempty $\deg \le 2$ subgraphs of $K_{2,2,2,2}$ with exact queue multiplier $M_2$ and exact Layer-1 enumeration for $k = 3, 4, 5$), we have uniformly on $[0, 253/500]$:
- $B_{\deg 2}(\beta, \lambda + 6/10000) \le 519/1000000 < 6/10000$ (with $M_2 = 103/100$), and
- $B_{\deg 2}(\beta, \lambda + 24/1000) \le 831/1000000$ (with $M_2 = 26/25$).

Decompose every polymer $\gamma$ containing a fixed root link $\ell_0$ by recursively pruning all 1-link-attached closed pure-degree-2 $H$-surfaces:
1. **$\ell_0$ belongs to the nonempty core $\gamma_0$:** On each link $\ell \in L(\gamma_0)$, any unordered forest of $k \ge 0$ pure deg-2 trees attached at cut-link $\ell$ factorizes identically by Lemma 3.4(1) and contributes at most $\frac{1}{k!} T_{\deg 2}(\beta)^k$, summing to $\exp(T_{\deg 2}(\beta) |L(\gamma_0)|)$. Moreover, $T_{\deg 2}(\beta) \le e^{-\lambda} B_{\deg 2}(\beta, \lambda + T_{\deg 2}(\beta)) \le B_{\deg 2}(\beta, \lambda + T_{\deg 2}(\beta))$. Since $T_{\deg 2}(0) = 0$ and $T_{\deg 2}(\beta) \le 6/10000 \implies T_{\deg 2}(\beta) \le 519/1000000 < 6/10000$, continuity on $[0, 253/500]$ proves $T_{\deg 2}(\beta) < 6/10000$ for all $\beta \in [0, 253/500]$. Hence all polymers with $\ell_0 \in L(\gamma_0)$ contribute at most $S_{\text{core}}(\beta, \lambda + 6/10000)$ (evaluated in §5.3).
2. **$\ell_0$ does NOT belong to a core (either $\gamma$ is a pure deg-2 tree, or $\ell_0$ lies in a pruned pure-degree-2 bubble $C_1$ attached to a core via a cut-link):** Then the unique pure-degree-2 bubble $C_1 \ni \ell_0$ meets each connected component $\gamma_a$ of $\gamma \setminus C_1$ at a single cut-link $\ell' \in L(C_1)$ (otherwise $C_1$ would not be pruned and would belong to the core $\gamma_0$). By Lemma 3.4(1), $w(\gamma) = w(C_1) \prod_a w(\gamma_a)$ and $|L(\gamma)| = |L(C_1)| + \sum_a (|L(\gamma_a)| - 1)$. Summing over unordered forests of attached polymers at each link $\ell' \in L(C_1)$ multiplies $|w(C_1)| e^{\lambda |L(C_1)|}$ by at most $\exp(e^{-\lambda} S_{\text{tot}}(\beta) |L(C_1)|) \le \exp(S_{\text{tot}}(\beta) |L(C_1)|)$, giving total contribution at most $B_{\deg 2}(\beta, \lambda + S_{\text{tot}}(\beta))$.

Combining (1) and (2) gives $S_{\text{tot}}(\beta) \le B_{\deg 2}(\beta, \lambda + S_{\text{tot}}(\beta)) + S_{\text{core}}(\beta, \lambda + 6/10000)$. Whenever $S_{\text{tot}}(\beta) \le 24/1000$, Check 4 proves that the RHS is $\le 831/1000000 + S_{\text{core}}^{\text{hi}} < e^{47/2000} - 1 < 24/1000$. By continuity of $S_{\text{tot}}(\beta)$ on $[0, 253/500]$ starting from $S_{\text{tot}}(0) = 0$, the closed-and-open set $\{\beta \in [0, 253/500] : S_{\text{tot}}(\beta) \le 24/1000\}$ equals $[0, 253/500]$, proving $S_{\text{tot}}(\beta) < e^{47/2000} - 1$ uniformly on $[0, 253/500]$ with zero circularity!

### 5.3 Exact root-link decomposition & evaluation at $\ell_0$ (`PROVED`, Verified in Check 4)

Fix a root link $\ell_0 \in \mathcal{E}(\Lambda)$ and let $v_0 \in \mathcal{V}_{\text{even}}$ be its unique even endpoint (vertex $u = 0$ in $K_{2,2,2,2}(v_0)$). Every core polymer $\gamma_0$ with $\ell_0 \in L(\gamma_0)$ falls into one of two disjoint cases at $v_0$:

1. **Case H ($\deg_H(\ell_0) \ge 2$):** Let $k := |B_H(v_0)| \in \{3, \dots, 24\}$.
   - *For $k \in \{3, \dots, 8\}$ (all $63$ $B_4$-orbits):* Pop all $k$ Layer-1 $H$-neighbors $u_0, \dots, u_{k-1} \in v_0 + D_4$ **BEFORE** popping any $I$-neighbor $w_I \in W_I(v_0)$ (since $B_I(v_0) \cap B_H(v_0) = \emptyset$, $W_I(v_0)$ is disjoint from $\{u_0, \dots, u_{k-1}\}$). Sum **EXACTLY** over all $2^{n_e}$ internal $H$-edge assignments between $\{u_0, \dots, u_{k-1}\}$ (paying exact weight $t_{\text{eff}}^{k + |E_{\text{int}}|}$ with NO $M_H^k$ loss!). Pop a maximal $D_4$-independent set $I_{\text{ind}} \subseteq \{u_0, \dots, u_{k-1}\}$ first (so every $u \in I_{\text{ind}}$ has $A_I(u) = \emptyset$, using exact $\operatorname{arr}[0]$ without $\alpha_I$). Choose a hyperplane functional $L_\sigma(x) = \sum_{d=0}^3 \sigma_d x_d$ ($\sigma \in \{\pm 1\}^4$) and two non-adjacent vertices $p_+, p_- \in I_{\text{ind}}$ with $L_\sigma(p_+) = +2$, $L_\sigma(p_-) = -2$ (for $k = 3$, one vertex $p_+$ with $L_\sigma(p_+) = +2$ and $L_\sigma(u_c) \le 0$ for $c = 1, 2$; verified in Check 4 for all $63$ orbits!).
     - Immediately after popping $\{u_0, \dots, u_{k-1}\}$, pop for each $u_v$ a maximum $D_4$-independent set of $H$-neighbors inside a **safe-far depth-1 set** $S_v$ satisfying $|L_\sigma(w)| \le 2$, $w \notin \{v_0\} \cup N(v_0)$, non-adjacent to all other $u_c$ ($c \neq v$), non-adjacent to all cone entry points, and mutually non-adjacent across $v$. Each chosen depth-1 vertex has ONLY $u_v$ as already-popped neighbor (via an $H$-edge, $A_I = \emptyset$), contributing exact factor $r_{1,0} := \frac{1}{M_H} \sum_{B_H \ni e_0} z_H^{|B_H|-1} \omega_0(B_H)$.
     - Immediately after that, from $p_+$ (and symmetrically from $p_-$ when $k \ge 4$), if $p_+$ has any $H$-neighbor $w_1$ in its safe cone entry set ($L_\sigma(w_1) = +4$, non-adjacent to all $u_c, c \neq p_+$), pop ONE such $w_1$ and trace an **infinite-depth forward cone chain** $w_1 \to w_2 \to w_3 \to \dots$ with $L_\sigma(w_t) = 2t + 2$:
       - At $w_1$ ($L_\sigma = +4$), its only already-popped neighbor is $p_+$ ($A_I(w_1) = \emptyset$). If $w_1$ has a forward $H$-edge to $L_\sigma = +6$, pop $w_2$; otherwise stop, giving factor $R_{L,\text{step1}} = B_{0,\text{s1}} + B_{1,\text{s1}} R_{L,\text{cone}}$.
       - At every $w_t$ with $t \ge 2$ ($L_\sigma(w_t) \ge +6$), every already-popped vertex other than $w_t$ and $w_{t-1}$ has $L_\sigma \le L_\sigma(w_t) - 4$ (distance $\ge 4 > 2$ in $L_\sigma$, zero interference!). Partition $B_I(w_t)$ into subsets contained in the $9$ `near_I_edges` (summed **EXACTLY** in integer arithmetic via `near_d`) vs. subsets containing at least one `safe_I` edge $e_I \in \text{fwd}_{L+2} \cup \text{far}_{L0}$ (whose endpoint $z = w_t + \Delta_{e_I}$ has ONLY $w_t$ as already-popped neighbor, $A_H(z) = \emptyset, A_I(z) = \{e_I\}$, and is popped immediately!).
       - At $z$, exact single-$I$-edge Möbius recovery $\operatorname{arr}[s_a=1, s_b=1] - \frac{z_I}{1+z_I}\operatorname{arr}[s_a=2, s_b=2]$ plus popping a maximum independent set of safe forward $H$-neighbors of $z$ (requiring $L_\sigma(y) \ge L_\sigma(w_t)$ and $y \notin \{w_t, w_{t-1}\} \cup N(w_t) \cup N(w_{t-1})$) yields exact factor $r_{I,1}^{\text{cone}}$ (computed directly over all $2^{17}$ Eulerian masks with zero symmetry assumptions!). Solving the linear recurrence gives $R_{L,\text{cone}} = B_{0,c} / (1 - B_{1,c})$.
   - *For $k \ge 9$:* Pop a greedy maximal independent set $I_0 \subseteq \{u_0, \dots, u_{k-1}\}$ first (with disjoint safe-far depth-1 sets $S_u$ giving $r_{1,0}$ per independent depth-1 $H$-neighbor), then pop the remaining Layer-1 neighbors in increasing degree-to-popped order (paying $r_{2,\alpha}$ whenever a neighbor has $1$ already-popped Layer-1 neighbor, and $1$ by (Q') otherwise).
2. **Case C ($\deg_H(\ell_0) = 0, \deg_I(\ell_0) \ge 2$):** At $v_0$, exact Möbius recovery gives the sum over all valid $B_I(v_0)$ with $\deg_I(u) = 0$ as $v_z(u) = (\operatorname{arr}[2 s_u] - \operatorname{arr}[s_u])/E_L$, so the sum with $\deg_I(u) \ge 2$ is $\operatorname{arr}[0] - v_z(u)$.
   - *Subcase $B_H(v_0) = \emptyset$:* Pop one $I$-neighbor $w_I$ immediately after $v_0$; its only already-popped neighbor is $v_0$ via the single $I$-edge $e_I$, giving exact factor `si_C[0] * rI1_root`.
   - *Subcase $B_H(v_0) \neq \emptyset$:* For $k \in \{3, \dots, 8\}$, by $B_4$-transitivity on $\{0, \dots, 7\}$, the sum over all masks in orbit `oid` with $\deg_H(0) = 0$ equals `cnt_C_by_oid[oid] * orb_w_C[oid] * tot_o`, reusing the **exact same** Layer-1/cone/safe-far bound `tot_o` (since we pop all $H$-neighbors of $v_0$ before popping $W_I(v_0)$!). For $k \ge 9$, greedy Layer-1 ordering pays $r_{1,\alpha}^{c_0} r_{2,\alpha}^{c_1}$.

### Theorem B (Real-Axis Fernández–Procacci Cluster Expansion on $[0, 253/500]$; `PROVED`)

For every bare coupling $\beta \in [0, 253/500] = [0, 0.506]$, every even 4-torus $\Lambda$ with all sides $L_\mu \ge 1024$, and every twist configuration $\epsilon \in \{\pm 1\}^{\mathcal{P}(\Lambda)}$, the Fernández–Procacci condition (FP) holds with
$$\lambda_1 = \frac{47}{2000} = 0.0235, \qquad \delta = \frac{3}{2000} = 0.0015 \qquad \left(\lambda_1 + \delta = \frac{1}{40} = 0.025\right),$$
namely for every link $\ell \in \mathcal{E}(\Lambda)$,
$$\sum_{\gamma : L(\gamma) \ni \ell} |w_\epsilon(\gamma)| \, e^{\frac{1}{40} |L(\gamma)|} \le S_{\text{tot}}^{\text{hi}} < e^{47/2000} - 1.$$
Consequently, $Z_\epsilon(\Lambda; \beta) \neq 0$, $\log \Xi_\epsilon(\Lambda; \beta)$ converges absolutely, and the pinned cluster bound (FP-pin) holds with rate $\delta = 3/2000$ and prefactor $e^{47/2000} - 1$.

*Proof.* Combine Proposition 5.1, Section 5.2–5.3, Theorem A's bulk machinery (with $\lambda = 1/40$, $z_H = 49/250$, $M_I = 165/100$), and the exact rational/integer verifications of Checks 1–4 in Section 8 (including the hanging-bubble continuity bootstrap $B_{\deg 2}(\beta, \lambda + S_{\text{boot}})$ with $S_{\text{boot}} = 24/1000$). $\square$

---

## Section 6: Consequences for Theorem S, Mass Gap, Twisted Sectors, and `(PUR-io)`

### Corollary 6.1 (Exact Cancellation of Short Clusters & Period-Doubling Bound; `PROVED`)

Let $\beta \in [0, 253/500]$, let $n \ge 1024$ be even, let $B = \mathbb{Z}_{b_1} \times \mathbb{Z}_{b_2} \times \mathbb{Z}_{b_3}$ have all sides $b_i \ge 1024$ even, and let $\epsilon$ be any **direction-$1$-periodic** twist configuration on $\Lambda_n = \mathbb{Z}_n \times B$ lifted periodically to $\Lambda_{2n} = \mathbb{Z}_{2n} \times B$ (in particular, untwisted $\epsilon \equiv +1$, or any static spatial center twist!). Define $F_\epsilon(k, B; \beta) := \log Z_\epsilon(\Lambda_k; \beta)$ and $D_\epsilon(n, B; \beta) := 2 F_\epsilon(n, B; \beta) - F_\epsilon(2n, B; \beta)$. Then:
$$|D_\epsilon(n, B; \beta)| \le |B| \bigl(e^{47/2000} - 1\bigr) e^{-8\delta n} = |B| \bigl(e^{47/2000} - 1\bigr) e^{-\frac{3}{250} n}.$$

*Proof.* The single-plaquette prefactor $(e^{-\beta} c_0(\beta))^{|\mathcal{P}|}$ is strictly extensive and cancels identically in $2 F(n, B) - F(2n, B)$, leaving $2 \log \Xi_\epsilon(\Lambda_n) - \log \Xi_\epsilon(\Lambda_{2n})$. By the covering projection $\pi : \Lambda_{2n} \to \Lambda_n$ (`CITED`: `library/gap-seed-sc.md` Lemma 2.2 & Corollary 2.3, L111–120), every **short** cluster on $\Lambda_n$ has exactly $2$ isomorphic short preimages on $\Lambda_{2n}$ with identical polymer weights (because $\epsilon$ is $n$-periodic in direction $1$), and every short cluster on $\Lambda_{2n}$ projects to a short cluster on $\Lambda_n$. Hence all short clusters cancel identically!
By Proposition 2.2, every surviving **non-short** cluster $\Gamma$ on $\Lambda_n$ (resp. $\Lambda_{2n}$) satisfies $\sum_{\gamma \in \Gamma} |L(\gamma)| \ge 8n$ AND contains at least $4$ direction-$1$ links in slab $t = 0$ (on $\Lambda_n$, total $|B|$ links) or in slabs $t \in \{0, n\}$ (on $\Lambda_{2n}$, total $2|B|$ links). Using $\mathbf{1}_{\Gamma\text{ non-short}} \le \frac{1}{4} \sum_{\ell \in \text{slab}} \mathbf{1}_{\ell \in L(\Gamma)}$, pulling out $e^{-\delta \sum |L(\gamma)|} \le e^{-8\delta n}$, and applying Theorem B / (FP-pin) at each link yields:
$$|D_\epsilon(n, B; \beta)| \le 2 \cdot \frac{|B|}{4} (e^{\lambda_1} - 1) e^{-8\delta n} + \frac{2|B|}{4} (e^{\lambda_1} - 1) e^{-8\delta n} = |B| (e^{\lambda_1} - 1) e^{-8\delta n}. \qquad \square$$

### Corollary 6.2 (Theorem S Seed & Volume-Uniform Mass Gap on ALL Integer Cubes; `PROVED`)

For EVERY $\beta \in [0, 253/500]$:
1. *(Period-doubling defect $\Phi$)*: By the telescoping identity $\Phi(n; \beta) = 16 F(n^4) - F((2n)^4) = 8 D_1 + 4 D_2 + 2 D_3 + D_4$ (`CITED`: `library/gap-seed-sc.md` L73) with $|B_1|=n^3, |B_2|=2n^3, |B_3|=4n^3, |B_4|=8n^3$, Corollary 6.1 yields for every even $n \ge 1024$:
   $$0 \le \Phi(n; \beta) \le 32 n^3 \bigl(e^{47/2000} - 1\bigr) e^{-\frac{3}{250} n}.$$
2. *(Theorem S seed — Check 5)*: At $N = 3072$, $\Phi(3072; \beta) < 2.3 \times 10^{-6} < 1.9 \times 10^{-4}$ and $s = S(3072; 6144^3) \le e^{\Phi(3072)} - 1 < 2.3 \times 10^{-6} < \frac{1}{5041}$ (by Theorem D(b), `CITED`: `library/gap-crux-restate.md` L95). At $N = 4096$, $\Phi(4096; \beta) < 2.5 \times 10^{-11}$.
3. *(Mass gap on ALL integer cubes — odd AND even)*: Feeding $s < 1/5041$ into **Theorem S** (`CITED`: `library/gap-crux-restate.md` L192–200, kernel-checked Lean `wilson_theoremS`, rows 1508/1525) and **Corollary S3'** (`CITED`: `library/gap-crux-restate.md` L217–219, check 699), for EVERY $\beta \in [0, 253/500]$:
   - Every periodic cube of **arbitrary integer side $L \ge 6144$** has spectral mass gap $m(L^3; \beta) \ge \frac{1}{700} \approx 0.001428$ (whole Hilbert space, all electric-flux sectors included);
   - Every periodic cube of **arbitrary integer side $L \ge 8192$** has spectral mass gap $m(L^3; \beta) \ge \frac{1}{260} \approx 0.003846$. $\square$

### Corollary 6.3 (Direct Cluster-Expansion Mass Gap on All Even Cubes $L \ge 1024$ and All Static Center Twists; `PROVED`)

For EVERY $\beta \in [0, 253/500]$, EVERY even spatial cube $L \ge 1024$, and EVERY static spatial center twist configuration $\epsilon$ (including the untwisted action and all $7$ nontrivial 't Hooft spatial flux twists, whose transfer operator $T_{L^3, \epsilon}$ is positive trace-class with simple top eigenvalue $\lambda_0$ by `CITED` `library/gap-crux-restate.md` L33, L280 and `library/gap-seed-check.md` Lemma 1.1):
$$m_\epsilon(L^3; \beta) := \log\frac{\lambda_0(L^3, \epsilon)}{\lambda_1(L^3, \epsilon)} \ge 8\delta = \frac{3}{250} = 0.012.$$

*Proof.* Fix even $L \ge 1024$. For every even $T \ge 1024$, $Z_\epsilon(T, L^3) = \operatorname{Tr}(T_{L^3, \epsilon}^T) = \lambda_0^T (1 + S_\epsilon(T; L^3))$. By Lemma A(b) (`CITED`: `library/gap-crux-restate.md` L37), $\lambda_0^T \ge Z_\epsilon(2T, L^3)/Z_\epsilon(T, L^3)$, hence
$$1 + S_\epsilon(T; L^3) = \frac{Z_\epsilon(T, L^3)}{\lambda_0^T} \le \frac{Z_\epsilon(T, L^3)^2}{Z_\epsilon(2T, L^3)} = \exp\bigl(D_\epsilon(T, L^3; \beta)\bigr).$$
By Corollary 6.1, $D_\epsilon(T, L^3; \beta) \le L^3 (e^{\lambda_1} - 1) e^{-8\delta T}$. For $T$ sufficiently large that $D_\epsilon(T, L^3) \le 1$, using $e^x - 1 \le 2x$ on $[0, 1]$ and $e^{-T m_\epsilon(L^3)} \le S_\epsilon(T; L^3)$ gives
$$m_\epsilon(L^3; \beta) \ge -\frac{1}{T} \log\Bigl(2 L^3 (e^{\lambda_1} - 1) e^{-8\delta T}\Bigr) = 8\delta - \frac{\log\bigl(2 L^3 (e^{\lambda_1} - 1)\bigr)}{T}.$$
Letting $T \to \infty$ (along even $T$) yields $m_\epsilon(L^3; \beta) \ge 8\delta = \frac{3}{250} = 0.012$. $\square$

### Corollary 6.4 (Fixed-$\beta$ Neutral Purity & Exponential Clustering; `PROVED`)

For EVERY $\beta \in [0, 253/500]$:
1. *(Neutral-sector purity at fixed $\beta$ — Check 5)*: For EVERY even $u \ge 4096$ and spatial cube $L = 512 u$ (so $1024 \mid L$), the neutral-sector purity (`CITED`: `library/gap-purity-crux-card.md` L13–20) satisfies
   $$\operatorname{purity}\bigl((512 u)^3; \beta, u\bigr) = \frac{\operatorname{Tr}(P_0 T^{2u})}{\bigl(\operatorname{Tr}(P_0 T^u)\bigr)^2} \ge \frac{1}{(1 + S(u; (512 u)^3))^2} \ge e^{-2 D(u, (512 u)^3; \beta)} > 0.999 > \frac{457}{625}.$$
   *Proof.* Because the top Perron–Frobenius eigenfunction $\psi_0 > 0$ of $T$ is invariant under all spatial center flips $C_\nu$ (`CITED`: `library/gap-crux-restate.md` L105), $P_0 \psi_0 = \psi_0$. Thus $\operatorname{Tr}(P_0 T^{2u}) \ge \lambda_0^{2u}$, while $\operatorname{Tr}(P_0 T^u) \le \operatorname{Tr}(T^u) = \lambda_0^u (1 + S(u; L^3)) \le \lambda_0^u e^{D(u, L^3)}$. Since $u \mapsto (512 u)^3 e^{-\frac{3}{250} u}$ is strictly decreasing for $u \ge 250$, the bound at $u = 4096$ (Check 5) holds for all even $u \ge 4096$. $\square$
   **Honest scope caveat (`ARGUED`):** This establishes purity $> 457/625$ at **fixed bare coupling $\beta \le 253/500$**, NOT along the asymptotically free trajectory $\beta_K \to \infty$ required by `(PUR-io)`. It serves strictly as an improved strong-coupling exit endpoint for the Wilson weight.
2. *(Exponential clustering of connected gauge-invariant correlations)*: Let $F_1, F_2$ be any two local gauge-invariant observables supported on link sets $S_1, S_2 \subset \mathcal{E}(\Lambda)$ separated by $\ell_\infty$-distance $R = \operatorname{dist}_\infty(S_1, S_2) \ge 4$ on an even torus $\Lambda$ ($L_\mu \ge 1024$). Expanding $F_1, F_2$ into characters on $S_1, S_2$ and differentiating the convergent cluster expansion yields $|\langle F_1 F_2 \rangle_\epsilon - \langle F_1 \rangle_\epsilon \langle F_2 \rangle_\epsilon| \le C(F_1, F_2) e^{-\frac{3}{250} R}$, because every cluster connecting $S_1$ and $S_2$ crosses at least $R - 1$ slabs along a coordinate axis and therefore has $\sum |L(\gamma_i)| \ge 8(R - 1)$ by the same cross-section argument as Proposition 2.2 (with $\ell_1$-distance $R_1$, $R \ge R_1/4$ gives rate $e^{-\frac{3}{1000} R_1}$). $\square$

---

## Section 7: Mandatory Twin & Falsification Checks (4D $U(1)$, 5D $SU(2)$, and K7)

Every main theorem above was evaluated against all three mandatory falsification twins in **100% exact rational arithmetic** (Check 6 in Section 8):

### 7.1 Twin 1: 4D Compact $U(1)$ (Coulomb transition near $\beta_c^{U(1)} \approx 1.01$)

- Action $S(U) = \beta \sum_p (1 - \cos\theta_p)$ with $c_0^{U(1)}(\beta) = I_0(\beta)$ and character ratios $u_n^{U(1)}(\beta) = I_{|n|}(\beta)/I_0(\beta)$. The $\mathbb{Z}_2$ center flip $\theta \mapsto \theta + \pi$ splits $g(\theta)$ into odd charges $g_{\text{odd}} = \sinh(\beta\cos\theta)/I_0(\beta)$ and even charges $g_{\text{even}} = \cosh(\beta\cos\theta)/I_0(\beta) - 1$.
- **What our method PROVES for 4D $U(1)$ (`PROVED`, Check 6):** On $\beta \in [0, 1/4]$ (well inside the true confining phase $\beta < \beta_c^{U(1)} \approx 1.01$), every constant of 4D $U(1)$ is **strictly dominated** by our 4D $SU(2)$ constants on $[0, 253/500]$: $u_1^{U(1)}(1/4) \le 0.124035 < u_{1/2}^{SU(2)}(253/500) \approx 0.12517$, $W_{1,\text{odd}}/u_1 \le 1.8118 < B_1 = 1.908$, $C_{\text{odd}} \le 2.001 < B_2 = 2.850$ (giving $\text{reqS} = 1 \le \text{reqS}_B$), and $W_{1,\text{even}} \le 0.02091 < W_{1,I}^{SU(2)}(253/500) \approx 0.02725$. Hence Theorems A, B, and Corollaries 6.1–6.4 hold verbatim for 4D $U(1)$ on $[0, 1/4]$ (consistent with the true strong-coupling gap of 4D $U(1)$).
- **Where our method FAILS for 4D $U(1)$ (`PROVED`, Check 6):** Because the $S^1$ Haar weight lacks the $S^3$ factor $\sin^2\theta$, $u_1^{U(1)}(\beta) \approx \beta/2$ is **twice** $u_{1/2}^{SU(2)}(\beta) \approx \beta/4$. Consequently, already at $\beta = 1/2$ and at our 4D $SU(2)$ endpoint $\beta_B = 253/500$, the exact MacWilliams obstruction of Proposition 1.1 fires: $\Phi_4(u_1^{U(1)}(1/2)) > 1.220 > 1$ and $\Phi_4(u_1^{U(1)}(253/500)) > 1.281 > 1$. At the Coulomb transition $\beta = 101/100$, $u_1^{U(1)}(101/100) > 0.4499 > \sqrt{2} - 1$ and $\Phi_4(u_1^{U(1)}(101/100)) > 40.19 \gg 1$. Thus **no main claim holds for 4D $U(1)$ at $\beta_B = 253/500$ or anywhere near or above the Coulomb transition**.

### 7.2 Twin 2: 5D $SU(2)$ (First-order bulk transition near $\beta_c^{5D} \approx 1.64$)

- Plaquette constants $(u_{1/2}, u_1, C_h)$ are identical to 4D $SU(2)$, but each link lies in $8$ plaquettes (not $6$) and each even-vertex star is $K_{2,2,2,2,2}$ ($10$ vertices, $40$ edges, $2^{31}$ Eulerian subgraphs instead of $2^{17}$).
- **What our method gives for 5D $SU(2)$ (`PROVED`, Check 6):** At small $\beta$ (e.g., $\beta \ll 0.35$), the 5D analogue holds in the true 5D strong-coupling confining phase. However, our exact $K_{2,2,2,2,2}$ MacWilliams polynomial proves:
  1. Under our discharging parameters $(\rho, \eta_4) = (117/100, 113/100)$, the full $40$-edge star $A_H = E(K_{2,2,2,2,2})$ ($10$ vertices of degree $8$, weight $\ge \eta_4^{80}$) forces $M_H \ge \eta_4^2$, and the single-edge check $A_H = \{e_0\}$ already **FAILS at $\beta_B = 253/500$**: $\Phi_5(\rho u_{1/2}(253/500)\eta_4^2)/\eta_4^2 > 1.505 > 1$!
  2. Even with **all discharging factors removed ($\rho = \eta = 1$) and $I = \emptyset$**, $\Phi_5(u_{1/2}(\beta)) > 1$ for all $\beta \ge 7/10$ ($\Phi_5(u_{1/2}(7/10)) > 1.214 > 1$), and at the 5D bulk transition $\beta = 41/25 = 1.64$, **$\Phi_5(u_{1/2}(41/25)) > 429.89 \gg 1$**.
  Thus the proof **explicitly reads the spacetime dimension $d = 4$ vs. $d = 5$** and cannot prove a false statement at or near the 5D bulk transition.

### 7.3 Twin 3: K7 Mixed Fundamental-Adjoint $SU(2)$ (`CITED`: `library/ladders/README.md` L18)

- Plaquette weight $w_{K7}(U_p) = \exp\bigl(\beta_F x + \beta_A (4x^2 - 1)/3\bigr)$ ($x = \frac{1}{2}\operatorname{tr} U_p = \cos\theta$), which has a first-order bulk transition line ending near $(\beta_F, \beta_A) = (1.5, 0.9)$ (and meeting the pure $SO(3)$ axis near $(0, 2.5)$).
- **What our method gives for K7 (`PROVED`, Check 6):** Using exact rational Taylor recurrences for $e^{\beta_F x + \frac{4}{3}\beta_A x^2}$ integrated against the exact $SU(2)$ Catalan moments $\mathbb{E}[x^{2k}] = \frac{1}{k+1}\binom{2k}{k} 4^{-k}$, and the exact Parseval lower bound $W_{1,I} = \sqrt{K_i M_i} \ge \sqrt{(3^{1/3} u_1)(3 u_1)} = 3^{2/3} u_1$:
  - At the first-order endpoint **$(3/2, 9/10)$**: $u_{1/2} \in [0.437008, 0.437010]$ and $u_1 \in [0.212771, 0.212773]$ ($19.2\times$ larger than Wilson $u_1(0.506) \approx 0.0105$), so **BOTH** sectors fail catastrophically: $\Phi_4(u_{1/2}) > 32.74 \gg 1$ AND $\Phi_4(W_{1,I}) > 35.77 \gg 1$!
  - At **$(1/2, 9/10)$**: $u_1 > 0.12749 \implies W_{1,I} > 0.26519 \implies \Phi_4(W_{1,I}) > 1.828 > 1$ (EXACT FAIL).
  - Even on the **pure-adjoint axis $(0, 9/10)$** where $u_{1/2} = 0$: $u_1 > 0.11449 \implies W_{1,I} > 0.23815 \implies \Phi_4(W_{1,I}) > 1.128 > 1$ (EXACT FAIL).
  - At the **pure-$SO(3)$ bulk transition $(0, 5/2)$**: $u_1 > 0.36170 \implies \Phi_4(W_{1,I}) > 3134 \gg 1$ (EXACT FAIL).
  Thus our method reads the plaquette weight quantitatively in both center-parity sectors and **fails decisively along the entire K7 first-order line**.

---

## Section 8: Complete Self-Contained Exact Replay Script (`python3 -I`)

Every numerical inequality used in Propositions 1.1, 3.3, 3.6, Lemma 3.5, Theorems A and B, Corollaries 6.1–6.4, and Section 7 is verified below using **strictly exact `int` and `fractions.Fraction` interval arithmetic** (stdlib Python 3 only; zero floating-point numbers appear in any assertion or bound; `float(...)` is used solely for human-readable `print` formatting). To replay directly from this file, extract the fenced `python` block below and pipe it to `python3 -I`.

```python
from fractions import Fraction
import math, itertools, time

T_START = time.time()

# ==============================================================================
# PART 0: Exact Rational Interval Arithmetic Helpers (ZERO floats in any bound)
# ==============================================================================
def add_iv(a, b): return (a[0] + b[0], a[1] + b[1])
def sub_iv(a, b): return (a[0] - b[1], a[1] - b[0])
def mul_iv(a, b):
    p = (a[0]*b[0], a[0]*b[1], a[1]*b[0], a[1]*b[1])
    return (min(p), max(p))
def div_iv(a, b):
    assert b[0] > 0
    return mul_iv(a, (Fraction(1) / b[1], Fraction(1) / b[0]))
def pow_iv_pos(a, k): return (a[0] ** k, a[1] ** k)
def ceil_rat(x, den=10**6):
    res = Fraction((x.numerator * den + x.denominator - 1) // x.denominator, den)
    assert res >= x; return res
def floor_rat(x, den=10**6):
    res = Fraction((x.numerator * den) // x.denominator, den)
    assert res <= x; return res
def nth_root_hi(x, n, denom=10**10):
    if x == 0: return Fraction(0)
    target = (x.numerator * (denom ** n) + x.denominator - 1) // x.denominator
    lo, hi = 0, 1
    while hi ** n < target: hi *= 2
    while lo < hi:
        mid = (lo + hi) // 2
        if mid ** n >= target: hi = mid
        else: lo = mid + 1
    res = Fraction(lo, denom); assert res ** n >= x; return res
def nth_root_lo(x, n, denom=10**10):
    if x == 0: return Fraction(0)
    target = (x.numerator * (denom ** n)) // x.denominator
    lo, hi = 0, 1
    while (hi + 1) ** n <= target: hi *= 2
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid ** n <= target: lo = mid
        else: hi = mid - 1
    res = Fraction(lo, denom); assert res ** n <= x; return res
def pi_iv(terms=16):
    def atan_iv(inv_m, N):
        s = Fraction(0); p = Fraction(1, inv_m); inv2 = inv_m * inv_m
        for k in range(N):
            term = p / (2*k + 1); s = s + term if k % 2 == 0 else s - term; p /= inv2
        nxt = p / (2*N + 1)
        return (s, s + nxt) if N % 2 == 0 else (s - nxt, s)
    a5 = atan_iv(5, terms); a239 = atan_iv(239, terms)
    return sub_iv((16*a5[0], 16*a5[1]), (4*a239[0], 4*a239[1]))
def exp_iv(x, N=20):
    s = Fraction(0); term = Fraction(1)
    for k in range(N): s += term; term = term * x / (k + 1)
    r = x / (N + 1); assert r < 1
    return (s, s + term / (1 - r))
def bessel_I_iv(n, x, N=28):
    hx = x / 2; hx2 = hx * hx; term = (hx ** n) / math.factorial(n); s = Fraction(0)
    for k in range(N): s += term; term = term * hx2 / ((k + 1) * (n + k + 1))
    r = hx2 / ((N + 1) * (n + N + 1)); assert r < 1
    return (s, s + term / (1 - r))
def c0_iv(alpha, N=34):
    if alpha == 0: return (Fraction(1), Fraction(1))
    if alpha < 0: alpha = -alpha
    I1 = bessel_I_iv(1, alpha, N=N)
    return (2 * I1[0] / alpha, 2 * I1[1] / alpha)

# ==============================================================================
# CHECK 1: Exhaustive k <= 5 Patch Boundary & Self-Loop Verification in Z^4
# ==============================================================================
def verify_k_le_5_patches():
    def p_links(p):
        x0, x1, x2, x3, a, b = p
        x = (x0, x1, x2, x3)
        xa = list(x); xa[a] += 1; xa = tuple(xa)
        xb = list(x); xb[b] += 1; xb = tuple(xb)
        return ((x, a), (xb, a), (x, b), (xa, b))
    def link_plaquettes(l):
        x, d = l; out = []
        for o in range(4):
            if o == d: continue
            a, b = (d, o) if d < o else (o, d)
            out.append((*x, a, b))
            xm = list(x); xm[o] -= 1; out.append((*xm, a, b))
        return out
    b4_ops = [(perm, sgns) for perm in itertools.permutations(range(4)) for sgns in itertools.product((1, -1), repeat=4)]
    def transform_p(p, op):
        perm, sgns = op; x = p[:4]; a, b = p[4], p[5]
        nx = [sgns[i] * x[perm[i]] for i in range(4)]
        na = perm.index(a); nb = perm.index(b)
        if sgns[na] == -1: nx[na] -= 1
        if sgns[nb] == -1: nx[nb] -= 1
        if na > nb: na, nb = nb, na
        return (nx[0], nx[1], nx[2], nx[3], na, nb)
    def canonicalize(K):
        best = None
        for op in b4_ops:
            tp = [transform_p(p, op) for p in K]
            for anchor in tp:
                ax, ay, az, aw = anchor[:4]
                shifted = tuple(sorted((p[0]-ax, p[1]-ay, p[2]-az, p[3]-aw, p[4], p[5]) for p in tp))
                if best is None or shifted < best: best = shifted
        return best
    classes = {1: {((0, 0, 0, 0, 0, 1),)}}
    for k in range(2, 6):
        nxt = set()
        for K in classes[k - 1]:
            K_set = set(K); cands = set()
            for p in K:
                for l in p_links(p):
                    for q in link_plaquettes(l):
                        if q not in K_set: cands.add(q)
            for q in cands: nxt.add(canonicalize(K + (q,)))
        classes[k] = nxt
    assert [len(classes[k]) for k in range(1, 6)] == [1, 2, 12, 95, 1267]
    min_b = {k: 99 for k in range(1, 6)}; min_b_self = {k: 99 for k in range(1, 6)}
    for k in range(1, 6):
        for K in classes[k]:
            ldeg = {}; l_to_ps = {}
            for idx, p in enumerate(K):
                for l in p_links(p):
                    ldeg[l] = ldeg.get(l, 0) + 1; l_to_ps.setdefault(l, []).append(idx)
            deg2_links = [l for l, d in ldeg.items() if d == 2]
            all_degge2 = [l for l, d in ldeg.items() if d >= 2]
            n2 = len(deg2_links); edges2 = [tuple(l_to_ps[l]) for l in deg2_links]
            for mask in range(1 << n2):
                m_int = mask.bit_count()
                if m_int < k - 1: continue
                par = list(range(k))
                def find(x):
                    while par[x] != x: par[x] = par[par[x]]; x = par[x]
                    return x
                comps = k
                for i in range(n2):
                    if (mask >> i) & 1:
                        ra, rb = find(edges2[i][0]), find(edges2[i][1])
                        if ra != rb: par[ra] = rb; comps -= 1
                if comps != 1: continue
                b = 4 * k - 2 * m_int
                if b < min_b[k]: min_b[k] = b
                if len(all_degge2) > m_int and b < min_b_self[k]: min_b_self[k] = b
    assert min_b == {1: 4, 2: 6, 3: 6, 4: 6, 5: 4}
    assert min_b_self[1] == 99 and min_b_self[2] == 99 and min_b_self[3] >= 8 and min_b_self[4] >= 8 and min_b_self[5] >= 6
    print(f"[CHECK 1] PASS: Exhaustive k<=5 (1377 B_4-classes): min_b={min_b}, min_b_selfloop={min_b_self} ({time.time()-T_START:.2f}s)")

verify_k_le_5_patches()

# ==============================================================================
# CHECK 2: Exact Interval-Uniform SU(2) Constants & Full 2-Phase Discharging
# ==============================================================================
def exact_su2_interval_constants(beta_lo, beta_hi, L_min=1024):
    assert 0 <= beta_lo <= beta_hi < 2
    PI = pi_iv(16)
    I1 = bessel_I_iv(1, beta_hi, N=28); c0 = (2 * I1[0] / beta_hi, 2 * I1[1] / beta_hi)
    u_iv = {j2: div_iv(bessel_I_iv(j2 + 1, beta_hi, N=26), I1) for j2 in range(1, 21)}
    def u_tail_hi(j2_start, weight_fn):
        n0 = j2_start + 1; hx = beta_hi / 2; hx2 = hx * hx
        u_n0_hi = ((hx ** n0) / math.factorial(n0) / (1 - hx2 / (n0 + 1))) / I1[0]
        step_r = (hx2 / ((n0 + 1) * (n0 + 2))) * Fraction((n0 + 2)**3, n0**3)
        assert step_r < Fraction(1, 10)
        return weight_fn(j2_start) * u_n0_hi / (1 - step_r)
    Kh_over_u12_hi = 4 * nth_root_hi((Fraction(8, 15) / PI[0]) ** 2, 3)
    for r in range(1, 10): j2 = 2*r + 1; d_j = j2 + 1; Kh_over_u12_hi += div_iv(u_iv[j2], u_iv[1])[1] * nth_root_hi(Fraction(d_j*d_j), 3)
    Kh_over_u12_hi += u_tail_hi(21, lambda j2: j2 + 1) / u_iv[1][0]
    Ki_hi = u_iv[2][1] * nth_root_hi(Fraction(3), 3)
    for m in range(2, 11): j2 = 2*m; d_j = j2 + 1; Ki_hi += u_iv[j2][1] * nth_root_hi(Fraction(d_j*d_j), 3)
    Ki_hi += u_tail_hi(22, lambda j2: j2 + 1)
    def f_I2_iv(b):
        if b == 0: return (Fraction(1, 8), Fraction(1, 8))
        I2b = bessel_I_iv(2, b, N=28); return (I2b[0] / (b * b), I2b[1] / (b * b))
    Rh_hi = div_iv(f_I2_iv(beta_hi), f_I2_iv(beta_lo))[1]
    c0_cache = {k: c0_iv(k * beta_hi, N=34) for k in range(13)}
    def mom_gh_iv(two_m):
        s = (Fraction(0), Fraction(0))
        for r in range(two_m + 1):
            coef = math.comb(two_m, r); ck = c0_cache[abs(two_m - 2*r)]
            term = (coef * ck[0], coef * ck[1])
            s = add_iv(s, term) if r % 2 == 0 else sub_iv(s, term)
        res = div_iv(s, pow_iv_pos((2 * c0[0], 2 * c0[1]), two_m)); assert res[0] > 0; return res
    m_gh4 = mom_gh_iv(4); m_gh12 = mom_gh_iv(12)
    Mh_over_u12_hi = Rh_hi * nth_root_hi(m_gh4[1], 6) * nth_root_hi(m_gh12[1], 36) / u_iv[1][0]
    def mom_x2k(k): return Fraction(math.comb(2*k, k), (k + 1) * (4 ** k))
    def mom_chi1(two_m):
        return sum(math.comb(two_m, r) * ((-1)**(two_m - r)) * (4**r) * mom_x2k(r) for r in range(two_m + 1))
    tau_i_hi = sum(((2*m + 1)**2) * u_iv[2*m][1] for m in range(2, 11)) + u_tail_hi(22, lambda j2: (j2 + 1)**2)
    gi4_hi  = 3 * u_iv[2][1] * nth_root_hi(mom_chi1(4), 4) + tau_i_hi
    gi12_hi = 3 * u_iv[2][1] * nth_root_hi(mom_chi1(12), 12) + tau_i_hi
    Mi_hi = nth_root_hi((gi4_hi ** 2) * gi12_hi, 3)
    nuc_h_over_u12_hi = sum(div_iv(u_iv[2*r+1], u_iv[1])[1] * nth_root_hi(Fraction((2*r+2)**7), 3) for r in range(10)) + u_tail_hi(21, lambda j2: (j2+1)**3) / u_iv[1][0]
    assert nuc_h_over_u12_hi <= 5 * 4 * nth_root_lo((Fraction(8, 15) / PI[1]) ** 2, 3)
    nuc_i_over_u1_hi = sum(div_iv(u_iv[2*m], u_iv[2])[1] * nth_root_hi(Fraction((2*m+1)**7), 3) for m in range(1, 11)) + u_tail_hi(22, lambda j2: (j2+1)**3) / u_iv[2][0]
    assert nuc_i_over_u1_hi <= 10 * nth_root_lo(Fraction(3), 3)
    eb = exp_iv(beta_hi); emb = div_iv((Fraction(1), Fraction(1)), eb)
    S_hi = (eb[1] - emb[0]) / (2 * beta_hi)
    assert 8 * (S_hi ** 4) <= 16 and Fraction(1024, 33) * (S_hi ** 12) <= (2 ** 18)
    wH_base = Fraction(9); assert 5 * nth_root_hi(Fraction(16), 6) * nth_root_hi(Fraction(2), 2048) <= wH_base
    wind_H_hi = nth_root_hi(wH_base, 2 * L_min)
    C_hi = ((eb[1] + emb[1]) / 2 - 1) / (beta_hi * beta_hi)
    L2_lo = Fraction(1, 16) / (I1[1] / beta_hi)
    rat_I_hi = C_hi / L2_lo
    assert (rat_I_hi ** 4) <= 400 and (rat_I_hi ** 12) <= (2 ** 26)
    wI_base = Fraction(28); assert 10 * nth_root_hi(Fraction(400), 6) * nth_root_hi(Fraction(2 ** 26), 36 * L_min) <= wI_base
    wind_I_hi = nth_root_hi(wI_base, 2 * L_min)
    W1_H_over_u12_hi = nth_root_hi(Kh_over_u12_hi * Mh_over_u12_hi, 2) * wind_H_hi
    W1_I_hi = nth_root_hi(Ki_hi * Mi_hi, 2) * wind_I_hi
    Ch_hi = Fraction(4); t1_hi = Fraction(0); t2_hi = Fraction(0)
    for r in range(1, 10):
        j2 = 2*r + 1; d_j = j2 + 1; rat = div_iv(u_iv[j2], u_iv[1])[1]
        t1_hi += (d_j * d_j) * rat; t2_hi += (d_j * d_j) * (rat * rat); Ch_hi += (d_j * d_j) * (rat * rat)
    ut_t1 = u_tail_hi(21, lambda j2: (j2+1)**2) / u_iv[1][0]
    t1_hi += ut_t1; t2_hi += ut_t1 * div_iv(u_iv[19], u_iv[1])[1]; Ch_hi += ut_t1 * div_iv(u_iv[19], u_iv[1])[1]
    return {"u12_hi": u_iv[1][1], "u12_lo": u_iv[1][0], "u1_hi": u_iv[2][1],
            "W1_H_ratio_hi": W1_H_over_u12_hi, "W1_I_hi": W1_I_hi, "Ch_hi": Ch_hi, "t1_hi": t1_hi, "t2_hi": t2_hi, "PI": PI}

def verify_2phase_full(rho, eta4, eta6, C):
    assert eta6 >= eta4
    Ch = C["Ch_hi"]; W1H = C["W1_H_ratio_hi"]; t1 = C["t1_hi"]; t2 = C["t2_hi"]; PI = C["PI"]
    assert Ch <= (rho**3)*(eta4**8) and Ch <= (rho**5)*(eta4**6) and Ch <= (rho**6)*(eta4**4)
    B1 = rho*(eta4**4); B2 = (rho**2)*(eta4**6); B3 = (rho**3)*(eta4**6); B4 = (rho**4)*(eta4**6); B5 = (rho**5)*(eta4**4)
    B345 = min(B3, B4, B5); assert B1 > W1H
    reqS = max(Fraction(1), nth_root_hi(min(Ch, W1H*W1H)/B2, 6), nth_root_hi(Ch/B3, 6), nth_root_hi(Ch/B4, 6), nth_root_hi(Ch/B5, 4))
    S1_lo = nth_root_lo(B1 / W1H, 4)
    nq_hi = {2: Fraction(2), 3: 4 * nth_root_hi(Fraction(8, 15) / PI[0], 3),
             4: nth_root_hi(Fraction(32), 4), 5: nth_root_hi(Fraction(320), 6), 6: nth_root_hi(Fraction(320), 6)}
    for d in (4, 6):
        extra_d = (eta6 / eta4) ** d
        for c in range(d - 1):
            q = d - c; nd = nq_hi[q]
            for a in range(q):
                b = q - a
                for b2 in range(b + 1):
                    b3 = b - b2
                    if (S1_lo ** a) * extra_d >= (reqS ** b): continue
                    assert ((nd + t1) ** a) * ((nd + t2) ** b) <= (B1**a)*(B2**b2)*(B345**b3)*extra_d
    return reqS

rho_c = Fraction(117, 100); e4_c = Fraction(113, 100); e6_c = Fraction(115, 100)
C_low = exact_su2_interval_constants(Fraction(0), Fraction(1, 2), L_min=1024)
C_B   = exact_su2_interval_constants(Fraction(1, 2), Fraction(253, 500), L_min=1024)
C_A   = exact_su2_interval_constants(Fraction(1, 2), Fraction(13, 25), L_min=1024)
reqS_low = verify_2phase_full(rho_c, e4_c, e6_c, C_low)
reqS_B   = verify_2phase_full(rho_c, e4_c, e6_c, C_B)
reqS_A   = verify_2phase_full(rho_c, e4_c, e6_c, C_A)
assert C_low["u12_hi"] <= C_B["u12_hi"] and C_low["W1_I_hi"] <= C_B["W1_I_hi"] and C_low["Ch_hi"] <= C_B["Ch_hi"] and reqS_low <= reqS_B
assert C_low["u12_hi"] <= C_A["u12_hi"] and C_low["W1_I_hi"] <= C_A["W1_I_hi"] and C_low["Ch_hi"] <= C_A["Ch_hi"] and reqS_low <= reqS_A
print(f"[CHECK 2] PASS: Interval-uniform constants & full 2-phase discharging (L_min=1024) ({time.time()-T_START:.2f}s)")
print(f"  [0, 1/2]:       u12<={float(C_low['u12_hi']):.6f}, W1H/u12<={float(C_low['W1_H_ratio_hi']):.5f}, W1I<={float(C_low['W1_I_hi']):.6f}, reqS={float(reqS_low):.6f}")
print(f"  [1/2, 253/500]: u12<={float(C_B['u12_hi']):.6f}, W1H/u12<={float(C_B['W1_H_ratio_hi']):.5f}, W1I<={float(C_B['W1_I_hi']):.6f}, reqS={float(reqS_B):.6f}")
print(f"  [1/2, 13/25]:   u12<={float(C_A['u12_hi']):.6f}, W1H/u12<={float(C_A['W1_H_ratio_hi']):.5f}, W1I<={float(C_A['W1_I_hi']):.6f}, reqS={float(reqS_A):.6f}")

# ==============================================================================
# CHECK 3 & 4: K_{2,2,2,2} + Exact Integer Mobius + 125-Orbit + 2^24-1 B&B + FP Root
# ==============================================================================
edges = [(i, j) for i in range(8) for j in range(i+1, 8) if (i//2) != (j//2)]
inc = [[] for _ in range(8)]
for idx, (u, v) in enumerate(edges): inc[u].append(idx); inc[v].append(idx)
v_masks = [sum(1 << eidx for eidx in inc[v]) for v in range(8)]
e_idx = {}
for idx, (u, v) in enumerate(edges): e_idx[(u, v)] = idx; e_idx[(v, u)] = idx
tree_set = {(0,2),(0,3),(0,4),(0,5),(0,6),(0,7),(1,2)}
tree_idx = [i for i, e in enumerate(edges) if e in tree_set]
non_tree_idx = [i for i, e in enumerate(edges) if e not in tree_set]
adj_t = [[] for _ in range(8)]
for idx in tree_idx: u, v = edges[idx]; adj_t[u].append((v, idx)); adj_t[v].append((u, idx))
def tree_path(u, v):
    prev = {u: None}; q = [u]
    while q:
        x = q.pop(0)
        if x == v: break
        for y, eidx in adj_t[x]:
            if y not in prev: prev[y] = (x, eidx); q.append(y)
    mask = 0; cur = v
    while prev[cur] is not None: p, eidx = prev[cur]; mask |= (1 << eidx); cur = p
    return mask
basis = [(1 << eidx) | tree_path(*edges[eidx]) for eidx in non_tree_idx]
eul_masks = [0] * (1 << 17)
for i in range(1, 1 << 17):
    lsb = (i & -i).bit_length() - 1
    eul_masks[i] = eul_masks[i ^ (1 << lsb)] ^ basis[lsb]
eul_set = {m: i for i, m in enumerate(eul_masks)}
gen_vperms = [[2,3,0,1,4,5,6,7],[0,1,4,5,2,3,6,7],[0,1,2,3,6,7,4,5],[1,0,2,3,4,5,6,7]]
gen_eperms = [[e_idx[(vp[u], vp[v])] for (u, v) in edges] for vp in gen_vperms]
def apply_perm(mask, ep):
    out = 0; m = mask
    while m: lsb = m & -m; out |= (1 << ep[lsb.bit_length() - 1]); m ^= lsb
    return out
def compose_ep(ep1, ep2): return [ep1[ep2[i]] for i in range(24)]
inv_gen_ep = []
for ep in gen_eperms:
    inv = [0]*24
    for i, j in enumerate(ep): inv[j] = i
    inv_gen_ep.append(inv)
visited = bytearray(1 << 17); orb_id = [-1] * (1 << 17); orb_reps = []; orb_sizes = []
ep_to_rep = [None] * (1 << 17); id_ep = list(range(24))
for i, m in enumerate(eul_masks):
    if visited[i]: continue
    oid = len(orb_reps); orb_reps.append(m); sz = 0; stack = [i]; visited[i] = 1; orb_id[i] = oid; ep_to_rep[i] = id_ep
    while stack:
        cur = stack.pop(); cm = eul_masks[cur]; sz += 1; cur_ep = ep_to_rep[cur]
        for g_i, ep in enumerate(gen_eperms):
            nm = apply_perm(cm, ep); ni = eul_set[nm]
            if not visited[ni]: visited[ni] = 1; orb_id[ni] = oid; ep_to_rep[ni] = compose_ep(cur_ep, inv_gen_ep[g_i]); stack.append(ni)
    orb_sizes.append(sz)
assert len(orb_reps) == 560
orb_m = [m.bit_count() for m in orb_reps]
orb_p4 = [sum(4 for u in range(8) if (m & v_masks[u]).bit_count() == 4) for m in orb_reps]
orb_p6 = [sum(6 for u in range(8) if (m & v_masks[u]).bit_count() == 6) for m in orb_reps]
orb_nL = [sum(1 for u in range(8) if (m & v_masks[u]).bit_count() > 0) for m in orb_reps]

b4_vperms = []
for p4 in itertools.permutations(range(4)):
    for sgn in itertools.product((0, 1), repeat=4):
        vp = [0]*8
        for axis in range(4): na = p4[axis]; vp[2*axis] = 2*na + sgn[axis]; vp[2*axis+1] = 2*na + (1 - sgn[axis])
        b4_vperms.append(tuple(vp))
s3_orbs = []
for pairs in itertools.combinations_with_replacement([(0,0),(0,1),(0,2),(1,1),(1,2),(2,2)], 4):
    st = tuple(x for p in pairs for x in p)
    if any(st): s3_orbs.append(st)
assert len(s3_orbs) == 125

def min_edges_and_core(maskH, s_tup, degH):
    free_mask = ((1<<24)-1)^maskH; U = [u for u in range(8) if s_tup[u]>=1]
    if not U: return 0, 0
    U_set = set(U); fd = [0]*8; ei = 0
    for idx,(a,b) in enumerate(edges):
        if ((free_mask>>idx)&1) and (a in U_set) and (b in U_set): fd[a]+=1; fd[b]+=1; ei+=1
    for u in U:
        if fd[u] < s_tup[u]: return None, 0
    lb = (sum(s_tup)+1)//2; S2 = [u for u in U if degH[u]==2]
    if S2:
        S2s = set(S2); e2 = sum(1 for idx,(a,b) in enumerate(edges) if ((free_mask>>idx)&1) and (a in S2s) and (b in S2s))
        lb = max(lb, sum(s_tup[u] for u in S2) - e2)
    if lb > ei: return None, 0
    nD = sum(1 for u in U if degH[u]==0 and s_tup[u]==1)
    return lb, max(0, lb - nD)

def compute_mobius_exact_int(zI_rat, m2_rat, m4_rat, m6_rat, MI_rat, E_L_rat):
    pz, Qz = zI_rat.numerator, zI_rat.denominator
    Qm = math.lcm(m2_rat.denominator, m4_rat.denominator, m6_rat.denominator, E_L_rat.denominator)
    pm2=m2_rat.numerator*(Qm//m2_rat.denominator); pm4=m4_rat.numerator*(Qm//m4_rat.denominator)
    pm6=m6_rat.numerator*(Qm//m6_rat.denominator); pEL=E_L_rat.numerator*(Qm//E_L_rat.denominator)
    TOT_DEN = (Qz**24)*(Qm**8)
    Qzp_pows = [(Qz+pz)**k for k in range(25)]; Qz_pows = [Qz**k for k in range(25)]
    inv1z_pows = [Fraction(Qz, Qz+pz)**k for k in range(25)]; invMI_pows = [Fraction(1)/(MI_rat**k) for k in range(25)]
    si0s=[None]*560; si_al=[None]*560; si_C=[None]*560; si_I1=[[None]*24 for _ in range(560)]
    arr_by_oid=[None]*560; str_by_oid=[None]*560
    for oid, maskH in enumerate(orb_reps):
        degH = [(maskH & v_masks[u]).bit_count() for u in range(8)]; free_mask = ((1<<24)-1)^maskH; memo={}
        def swo(fv, ov, du):
            k=(fv,ov,du)
            if k in memo: return memo[k]
            if ov==0:
                c = sum(1 for idx,(a,b) in enumerate(edges) if ((free_mask>>idx)&1) and not (((fv>>a)&1) or ((fv>>b)&1)))
                r = Qzp_pows[c]*Qz_pows[24-du-c]; memo[k]=r; return r
            lsb=ov&-ov; u=lsb.bit_length()-1; ro=ov^lsb; nf=fv|lsb; t=0
            for eidx in inc[u]:
                if not ((free_mask>>eidx)&1): continue
                a,b=edges[eidx]; o=b if a==u else a
                if (fv>>o)&1: continue
                t += pz*(swo(nf|(1<<o), ro^(1<<o), du+1) if (ro>>o)&1 else swo(nf, ro, du+1))
            memo[k]=t; return t
        pm_l = [Qm if degH[u]==0 else (pm2 if degH[u]==2 else (pm4 if degH[u]==4 else pm6)) for u in range(8)]
        rad = [3 if degH[u]==0 else 2 for u in range(8)]; tot_sz=1; strides=[0]*8
        for u in range(8): strides[u]=tot_sz; tot_sz*=rad[u]
        arr=[0]*tot_sz
        for idx in range(tot_sz):
            tmp=idx; fv=0; ov=0
            for u in range(8):
                r=rad[u]; d=tmp%r; tmp//=r
                if d==1: fv|=(1<<u)
                elif d==2: ov|=(1<<u)
            arr[idx]=swo(fv,ov,0)
        for u in range(8):
            st=strides[u]; r=rad[u]; step=st*r
            if r==2:
                pmu=pm_l[u]; pom=Qm-pmu
                for base in range(0,tot_sz,step):
                    for off in range(st): i0=base+off; i1=i0+st; va=arr[i0]; vz=arr[i1]; arr[i0]=pmu*va+pom*vz; arr[i1]=pmu*va
            else:
                pom=Qm-pEL
                for base in range(0,tot_sz,step):
                    for off in range(st): i0=base+off; i1=i0+st; i2=i1+st; va=arr[i0]; vz=arr[i1]; vo=arr[i2]; arr[i0]=pEL*(va-vo)+pom*vz; arr[i1]=pEL*(va-vz); arr[i2]=pEL*va
        si0_i = arr[0]; si0_r = Fraction(si0_i, TOT_DEN); si0s[oid] = si0_r
        zc=0; ct=Fraction(0)
        for u in range(8):
            if degH[u]==0:
                s=strides[u]; vzn=(arr[2*s]-arr[s])*Qm; assert vzn % pEL == 0
                ct += Fraction(si0_i - vzn//pEL, TOT_DEN); zc += 1
        si_C[oid] = (ct/zc) if zc>0 else Fraction(0)
        for eidx,(a,b) in enumerate(edges):
            if (maskH>>eidx)&1: continue
            i11 = strides[a]+strides[b]; i22=(2*strides[a] if rad[a]==3 else strides[a])+(2*strides[b] if rad[b]==3 else strides[b])
            si_I1[oid][eidx] = Fraction(arr[i11], TOT_DEN) - Fraction(pz, Qz+pz)*Fraction(arr[i22], TOT_DEN)
        best = si0_r
        for idx in range(1, tot_sz):
            vi = arr[idx]
            if vi <= si0_i: continue
            tmp=idx; stup=[0]*8
            for u in range(8): r=rad[u]; stup[u]=tmp%r; tmp//=r
            dm, dc = min_edges_and_core(maskH, stup, degH)
            if dm is None or dm == 0: continue
            cand = Fraction(vi, TOT_DEN)*inv1z_pows[dc]*invMI_pows[dm]
            if cand > best: best = cand
        si_al[oid] = best; arr_by_oid[oid] = arr; str_by_oid[oid] = strides
    return si0s, si_al, si_C, si_I1, (TOT_DEN, arr_by_oid, str_by_oid)

def certify_bulk_from_C(label, C, reqS_hi, lam_tot, B_guess, zH_rat):
    ts = time.time()
    MI_rat = Fraction(165, 100)
    zI_rat = ceil_rat(C["W1_I_hi"] * MI_rat, 10**4)
    m2_rat = ceil_rat((e4_c * reqS_hi) ** 2, 10**4)
    m4_rat = ceil_rat(reqS_hi ** 4, 10**4)
    m6_rat = ceil_rat(max(Fraction(1), reqS_hi * e4_c / e6_c) ** 6, 10**4)
    E_L_rat = Fraction(1) if (lam_tot == 0 and B_guess == 0) else ceil_rat(exp_iv(lam_tot + B_guess)[1], 10**4)
    t_eff_hi = ceil_rat(rho_c * C["u12_hi"], 10**7)
    MH_avail = floor_rat(zH_rat / t_eff_hi, 10**6)
    assert t_eff_hi * MH_avail <= zH_rat
    si0s, si_al, si_C, si_I1, (TOT_DEN, arr_by_oid, str_by_oid) = compute_mobius_exact_int(zI_rat, m2_rat, m4_rat, m6_rat, MI_rat, E_L_rat)
    orb_w_pure = [(e4_c**orb_p4[o])*(e6_c**orb_p6[o])*(E_L_rat**orb_nL[o]) for o in range(560)]
    orb_w_al   = [orb_w_pure[o] * si_al[o] for o in range(560)]
    inv1z_pows = [Fraction(zI_rat.denominator, zI_rat.denominator + zI_rat.numerator) ** k for k in range(25)]
    max_AH0 = Fraction(0); n_real = 0
    for s_rep in s3_orbs:
        dmin0, _ = min_edges_and_core(0, s_rep, [0]*8)
        if dmin0 is None or dmin0 == 0: continue
        n_real += 1
        imgs = list({tuple(s_rep[vp[u]] for u in range(8)) for vp in b4_vperms}); n_imgs = len(imgs)
        tot_s = Fraction(0)
        for oid in range(560):
            maskH = orb_reps[oid]; degH = [(maskH & v_masks[u]).bit_count() for u in range(8)]
            arr = arr_by_oid[oid]; strides = str_by_oid[oid]; by_dc = {}
            for st in imgs:
                idx=0; nD=0
                for u in range(8):
                    su=st[u]
                    if degH[u]==0: idx+=su*strides[u]; nD+=(1 if su==1 else 0)
                    elif su>=1: idx+=strides[u]
                dc = dmin0 - nD if dmin0 > nD else 0
                by_dc[dc] = by_dc.get(dc, 0) + arr[idx]
            val_oid = sum(Fraction(vi, TOT_DEN)*inv1z_pows[dc] for dc, vi in by_dc.items()) / n_imgs
            tot_s += orb_sizes[oid]*(zH_rat**orb_m[oid])*orb_w_pure[oid]*val_oid
        rat = tot_s / (MI_rat**dmin0)
        if rat > max_AH0: max_AH0 = rat
    assert max_AH0 <= 1, f"{label} A_H=0 FAILED: {float(max_AH0)}"
    SCALE = 10**24
    W_oid_int = []
    for o in range(560):
        w = (zH_rat**orb_m[o])*orb_w_al[o]
        wi = (w.numerator*SCALE + w.denominator - 1)//w.denominator
        assert Fraction(wi, SCALE) >= w; W_oid_int.append(wi)
    zM_rat = zH_rat * MH_avail
    D_int = [0]
    for d in range(1, 25):
        th = zM_rat ** d; di = (th.numerator*SCALE)//th.denominator
        assert di > 0 and Fraction(di, SCALE) <= th; D_int.append(di)
    init_state = {m ^ 1: W_oid_int[orb_id[i]] for i, m in enumerate(eul_masks) if m & 1}
    nodes = 0
    def certify_int(d0, rem, state):
        nonlocal nodes
        nodes += 1
        if not state: return True
        max_r = rem.bit_count(); buckets = [0]*(max_r + 1)
        for k, w in state.items(): buckets[k.bit_count()] += w
        suf=0; worst_r=-1; worst_num=0; worst_den=1; fail=False
        for r in range(max_r, -1, -1):
            suf += buckets[r]
            if suf > 0:
                th = D_int[d0 + r]
                if suf > th:
                    fail = True
                    if suf*worst_den > worst_num*th: worst_num=suf; worst_den=th; worst_r=r
        if not fail: return True
        if rem == 0: return False
        cnt = [0]*24
        for k, w in state.items():
            if k.bit_count() >= worst_r:
                kk = k
                while kk: lsb=kk&-kk; cnt[lsb.bit_length()-1]+=w; kk^=lsb
        best_e=-1; best_c=-1; rr=rem
        while rr:
            lsb=rr&-rr; e=lsb.bit_length()-1; rr^=lsb
            if cnt[e] > best_c: best_c=cnt[e]; best_e=e
        bit = 1<<best_e; new_rem = rem^bit; si={}; so={}
        for k, w in state.items():
            if k & bit: nk=k^bit; si[nk]=w; so[nk]=so.get(nk, 0)+w
            else: so[k]=so.get(k, 0)+w
        return certify_int(d0+1, new_rem, si) and certify_int(d0, new_rem, so)
    assert certify_int(1, ((1<<24)-1)^1, init_state), f"{label} 2^24-1 B&B FAILED!"
    print(f"[CHECK 3] PASS {label}: A_H=0 ({n_real}/125) max={float(max_AH0):.5f}<=1, 2^24-1 B&B PASS ({nodes} nodes in {time.time()-ts:.2f}s)")
    return (zI_rat, m2_rat, m4_rat, m6_rat, E_L_rat, t_eff_hi, MH_avail, MI_rat, si0s, si_al, si_C, si_I1)

res_B = certify_bulk_from_C("ThmB [0,253/500] lam=1/40", C_B, reqS_B, Fraction(1, 40), Fraction(6, 10000), Fraction(49, 250))
res_A = certify_bulk_from_C("ThmA [0,13/25] lam=0",      C_A, reqS_A, Fraction(0),     Fraction(6, 10000), Fraction(21, 100))

# ==============================================================================
# CHECK 4: Exact Rational FP Root Sum on [0, 253/500], lam_1=47/2000, delta=3/2000
# ==============================================================================
t_fp = time.time()
def u_vec(u): v=[0,0,0,0]; v[u//2]=1 if u%2==0 else -1; return tuple(v)
dvs = [tuple(u_vec(a)[k]+u_vec(b)[k] for k in range(4)) for (a,b) in edges]
dv_to_idx = {dv: idx for idx, dv in enumerate(dvs)}; dv_to_bit = {dv: 1<<idx for idx, dv in enumerate(dvs)}
def d4_is_adj(p, q):
    s = 0
    for k in range(4):
        d = abs(p[k]-q[k])
        if d > 1: return False
        s += d
    return s == 2
d4_adj = [sum(1<<j for j in range(24) if j!=i and d4_is_adj(dvs[i], dvs[j])) for i in range(24)]
memo_indep = {}
def indep_size(mask):
    if mask == 0: return 0
    if mask in memo_indep: return memo_indep[mask]
    lsb = mask & -mask; e = lsb.bit_length()-1; rest = mask ^ lsb
    res = max(indep_size(rest), 1 + indep_size(rest & ~d4_adj[e]))
    memo_indep[mask] = res; return res

deg2_masks = [m for m in eul_masks if all((m & v_masks[u]).bit_count() <= 2 for u in range(8))]
all_d2_sub = []
def gen_d2(e_i, m, d0,d1,d2,d3,d4,d5,d6,d7):
    if e_i == 24:
        if m: all_d2_sub.append(m)
        return
    gen_d2(e_i+1, m, d0,d1,d2,d3,d4,d5,d6,d7)
    a, b = edges[e_i]; ds = [d0,d1,d2,d3,d4,d5,d6,d7]
    if ds[a] < 2 and ds[b] < 2:
        ds[a] += 1; ds[b] += 1
        gen_d2(e_i+1, m | (1 << e_i), ds[0],ds[1],ds[2],ds[3],ds[4],ds[5],ds[6],ds[7])
gen_d2(0, 0, 0,0,0,0,0,0,0,0)
d2_sub_set = {m: i for i, m in enumerate(all_d2_sub)}
vis_d2 = bytearray(len(all_d2_sub)); d2_sub_orbs = []
for i, m in enumerate(all_d2_sub):
    if vis_d2[i]: continue
    d2_sub_orbs.append(m); st = [i]; vis_d2[i] = 1
    while st:
        cur = st.pop(); cm = all_d2_sub[cur]
        for ep in gen_eperms:
            nm = apply_perm(cm, ep); ni = d2_sub_set[nm]
            if not vis_d2[ni]: vis_d2[ni] = 1; st.append(ni)
assert len(d2_sub_orbs) == 283
deg2_d0 = [m for m in deg2_masks if (m & v_masks[0]).bit_count() == 2]
deg2_e0 = [m for m in deg2_masks if m & 1]
deg2_e2_list = [[m for m in deg2_masks if (m & (1 | (1<<e2))) == (1 | (1<<e2))] for e2 in [1, 2, 10]]
deg2_k_orbs = {}
for m in deg2_d0:
    k = m.bit_count(); oid = orb_id[eul_set[m]]
    d = deg2_k_orbs.setdefault(k, {})
    if oid not in d: d[oid] = [m, 0]
    d[oid][1] += 1

def exact_B_deg2_hi(C, alpha, M2=Fraction(103, 100)):
    t2_hi = ceil_rat(C["u12_hi"] * exp_iv(2 * alpha)[1], 10**6)
    z2 = t2_hi * M2; z2_pows = [z2 ** k for k in range(9)]
    for A in d2_sub_orbs:
        da = A.bit_count()
        assert sum(z2_pows[B.bit_count() - da] for B in deg2_masks if (B & A) == A) <= M2 ** da
    r1_d2 = sum(z2_pows[m.bit_count() - 1] for m in deg2_e0) / M2
    r2_d2 = max(r1_d2, max(sum(z2_pows[m.bit_count() - 2] for m in lst) / (M2 * M2) for lst in deg2_e2_list))
    tot = Fraction(0)
    for k in (3, 4, 5):
        for oid, (m_rep, cnt) in deg2_k_orbs.get(k, {}).items():
            pts = [dvs[e] for e in range(24) if (m_rep >> e) & 1]
            adj_p = [(a, b) for a in range(k) for b in range(a+1, k) if d4_is_adj(pts[a], pts[b])]
            inc_i = [[] for _ in range(k)]
            for ei, (a, b) in enumerate(adj_p): inc_i[a].append((ei, b)); inc_i[b].append((ei, a))
            F_v = []
            for v in range(k):
                b_bk = dv_to_bit[tuple(-x for x in pts[v])]
                nb_bs = [dv_to_bit[tuple(pts[nb][d]-pts[v][d] for d in range(4))] for _, nb in inc_i[v]]
                ext_m = ((1<<24)-1) ^ (b_bk | sum(nb_bs)); tbl = [Fraction(0)]*(1<<len(nb_bs))
                for m in deg2_masks:
                    if not (m & b_bk): continue
                    st = 0
                    for j, nb_b in enumerate(nb_bs):
                        if m & nb_b: st |= (1 << j)
                    tbl[st] += z2_pows[(m & ext_m).bit_count()]
                F_v.append(tbl)
            to = Fraction(0)
            for em in range(1 << len(adj_p)):
                pr = t2_hi ** (k + em.bit_count())
                for v in range(k):
                    st = 0
                    for j, (ei, _) in enumerate(inc_i[v]):
                        if (em >> ei) & 1: st |= (1 << j)
                    pr *= F_v[v][st]
                to += pr
            tot += cnt * to
    for m in deg2_d0:
        k = m.bit_count()
        if k <= 5: continue
        elist = [e for e in range(24) if (m >> e) & 1]; popped = 0; c0 = 0; c1 = 0
        while elist:
            elist.sort(key=lambda e: (d4_adj[e] & popped).bit_count())
            e = elist.pop(0); ac = (d4_adj[e] & popped).bit_count()
            if ac == 0: c0 += 1
            elif ac == 1: c1 += 1
            popped |= (1 << e)
        tot += z2_pows[k] * (r1_d2 ** c0) * (r2_d2 ** c1)
    return ceil_rat(C["Ch_hi"] * tot, 10**6)

lam_1 = Fraction(47, 2000); delta = Fraction(3, 2000); lam_tot = lam_1 + delta
assert lam_tot == Fraction(1, 40)
B_guess = Fraction(6, 10000); S_boot = Fraction(24, 1000); zH_B = Fraction(49, 250)
B_hi_B    = exact_B_deg2_hi(C_B, lam_tot + B_guess, Fraction(103, 100))
B_hang_hi = exact_B_deg2_hi(C_B, lam_tot + S_boot,  Fraction(104, 100))
B_hi_A    = exact_B_deg2_hi(C_A, B_guess,           Fraction(103, 100))
assert B_hi_B < B_guess and B_hi_A < B_guess

zI_rat, m2_rat, m4_rat, m6_rat, E_L_rat, t_eff_hi, MHa, MI_rat, si0s, si_al, si_C, si_I1 = res_B
DEN = 10**7
ow_p = [ceil_rat((e4_c**orb_p4[o])*(e6_c**orb_p6[o])*(E_L_rat**orb_nL[o]), DEN) for o in range(560)]
ow_0 = [ceil_rat(ow_p[o]*si0s[o], DEN) for o in range(560)]
ow_a = [ceil_rat(ow_p[o]*si_al[o], DEN) for o in range(560)]
ow_C = [ceil_rat(ow_p[o]*si_C[o], DEN) for o in range(560)]
zHp = [zH_B**k for k in range(25)]

b_in_idx = dv_to_idx[(-1,-1,0,0)]; b_in = 1<<b_in_idx
b0_masks = [(eul_masks[i], orb_id[i]) for i in range(1<<17) if eul_masks[i] & b_in]
b0_oid_cnts = {}
for _, oid in b0_masks: b0_oid_cnts[oid] = b0_oid_cnts.get(oid, 0) + 1
r1_0 = ceil_rat(sum(c*zHp[orb_m[o]-1]*ow_0[o] for o,c in b0_oid_cnts.items())/MHa, DEN)
r1_a = ceil_rat(sum(c*zHp[orb_m[o]-1]*ow_a[o] for o,c in b0_oid_cnts.items())/MHa, DEN)
e2_cnts = []
for e2 in [1, 2, 10]:
    cnts = {}
    for i, m in enumerate(eul_masks):
        if (m & (1 | (1<<e2))) == (1 | (1<<e2)): oid = orb_id[i]; cnts[oid] = cnts.get(oid, 0) + 1
    e2_cnts.append(list(cnts.items()))
r2_a = max(r1_a, max(ceil_rat(sum(c*zHp[orb_m[o]-2]*ow_a[o] for o,c in cnts)/(MHa**2), DEN) for cnts in e2_cnts))
r10p = [r1_0**k for k in range(10)]

def compute_rI1_exact_hi(e_in, safe_H):
    bk = {}
    for i, m in enumerate(eul_masks):
        if (m>>e_in)&1: continue
        key = (orb_id[i], ep_to_rep[i][e_in], indep_size(m & safe_H))
        bk[key] = bk.get(key, 0) + 1
    return ceil_rat(sum(c*zHp[orb_m[o]]*ow_p[o]*si_I1[o][er]*r10p[isz] for (o,er,isz),c in bk.items())/MI_rat, DEN)

safe_root = sum(1<<j for j in range(24) if j!=b_in_idx and not ((d4_adj[b_in_idx]>>j)&1))
safe_cone_fwd = sum(1<<j for j in range(24) if sum(dvs[j])==2 or (sum(dvs[j])==0 and not ((d4_adj[b_in_idx]>>j)&1)))
rI1_root = compute_rI1_exact_hi(b_in_idx, safe_root)
rI1_cone = compute_rI1_exact_hi(b_in_idx, safe_cone_fwd)
fwd_L2 = sum(1<<idx for idx, dv in enumerate(dvs) if sum(dv)==2)
far_L0_list = [idx for idx, dv in enumerate(dvs) if sum(dv)==0 and not d4_is_adj((1+dv[0],1+dv[1],dv[2],dv[3]), (0,0,0,0))]
safe_I_mask = fwd_L2 | sum(1<<idx for idx in far_L0_list)
near_I_edges = [idx for idx in range(24) if not ((safe_I_mask>>idx)&1) and idx!=b_in_idx]
near_I_mask = sum(1<<idx for idx in near_I_edges)
w_prev=(0,0,0,0); w_cur=(1,1,0,0)
for e_I in far_L0_list:
    z_pt = tuple(w_cur[k]+dvs[e_I][k] for k in range(4)); e_in_z = dv_to_idx[tuple(-x for x in dvs[e_I])]
    sz = sum(1<<j for j in range(24) if sum(z_pt[k]+dvs[j][k] for k in range(4))>=2 and tuple(z_pt[k]+dvs[j][k] for k in range(4)) not in (w_cur, w_prev) and not d4_is_adj(tuple(z_pt[k]+dvs[j][k] for k in range(4)), w_cur) and not d4_is_adj(tuple(z_pt[k]+dvs[j][k] for k in range(4)), w_prev))
    rI1_cone = max(rI1_cone, compute_rI1_exact_hi(e_in_z, sz))

b0_near_key = []; near_states_set = set()
for m, oid in b0_masks:
    st = (tuple((m & v_masks[u]).bit_count() for u in range(8)), m & near_I_mask)
    near_states_set.add(st); b0_near_key.append((m, oid, st))
pz, Qz = zI_rat.numerator, zI_rat.denominator
Qm = math.lcm(m2_rat.denominator, m4_rat.denominator, m6_rat.denominator, E_L_rat.denominator)
pm2=m2_rat.numerator*(Qm//m2_rat.denominator); pm4=m4_rat.numerator*(Qm//m4_rat.denominator)
pm6=m6_rat.numerator*(Qm//m6_rat.denominator); pEL=E_L_rat.numerator*(Qm//E_L_rat.denominator)
ep_all = [edges[idx] for idx in near_I_edges]; near_d = {}
for (degH, mn) in near_states_set:
    fep = [ep_all[j] for j, idx in enumerate(near_I_edges) if not ((mn>>idx)&1)]; nf=len(fep)
    pml = [Qm if degH[u]==0 else (pm2 if degH[u]==2 else (pm4 if degH[u]==4 else pm6)) for u in range(8)]
    dens = (Qz**nf)*(Qm**8)
    def dfs(k,d0,d1,d2,d3,d4,d5,d6,d7,w):
        if k==nf:
            ds=(d0,d1,d2,d3,d4,d5,d6,d7); mu=1
            for u in range(8):
                if degH[u]==0:
                    if ds[u]==1: return 0
                    mu *= (pEL if ds[u]>=2 else Qm)
                else: mu *= (pml[u] if ds[u]>=1 else Qm)
            return w*mu
        a,b = fep[k]; s = dfs(k+1,d0,d1,d2,d3,d4,d5,d6,d7,w*Qz); ds=[d0,d1,d2,d3,d4,d5,d6,d7]; ds[a]+=1; ds[b]+=1
        return s + dfs(k+1,ds[0],ds[1],ds[2],ds[3],ds[4],ds[5],ds[6],ds[7],w*pz)
    near_d[(degH, mn)] = Fraction(dfs(0,0,0,0,0,0,0,0,0,1), dens)
B0c=Fraction(0); B1c=Fraction(0); B0s=Fraction(0); B1s=Fraction(0)
for m, oid, st in b0_near_key:
    sn=near_d[st]; sf=si0s[oid]; assert sf >= sn
    bh=zHp[orb_m[oid]-1]*ow_p[oid]/MHa
    B0c += bh*(sf-sn)*rI1_cone
    if m & fwd_L2: B1c += bh*sn; B1s += bh*sf
    else: B0c += bh*sn; B0s += bh*sf
assert B1c < 1
RLc = ceil_rat(B0c/(1-B1c), DEN); RLs = ceil_rat(B0s + B1s*RLc, DEN)

by_k_orbs = {}; cnt_C_by_oid = {}
for i, m in enumerate(eul_masks):
    oid = orb_id[i]
    if (m & v_masks[0]).bit_count() >= 2:
        k = m.bit_count(); d = by_k_orbs.setdefault(k, {})
        if oid not in d: d[oid] = [m, 0]
        d[oid][1] += 1
    elif m != 0: cnt_C_by_oid[oid] = cnt_C_by_oid.get(oid, 0) + 1
sigmas = list(itertools.product((1,-1), repeat=4)); forb_v0 = {(0,0,0,0)} | set(dvs)

s38=Fraction(0); sC38=Fraction(0)
for k in range(3, 9):
    for oid_v0, (m_rep, cnt) in by_k_orbs[k].items():
        elist = [e for e in range(24) if (m_rep>>e)&1]; pts = [dvs[e] for e in elist]
        adj_pairs = [(a,b) for a in range(k) for b in range(a+1,k) if d4_is_adj(pts[a], pts[b])]
        p_pos=-1; p_neg=-1; sf_pos=0; sf_neg=0; best_sig=None; best_sc=-1
        if k >= 4:
            for a in range(k):
                for b in range(a+1, k):
                    if d4_is_adj(pts[a], pts[b]): continue
                    for sig in sigmas:
                        if sum(sig[d]*pts[a][d] for d in range(4))==2 and sum(sig[d]*pts[b][d] for d in range(4))==-2:
                            m_a=0; m_b=0
                            for idx, dv in enumerate(dvs):
                                if sum(sig[d]*dv[d] for d in range(4))==2:
                                    w = tuple(pts[a][d]+dv[d] for d in range(4))
                                    if not any(w==pts[c] or d4_is_adj(w,pts[c]) for c in range(k) if c!=a): m_a|=(1<<idx)
                                if sum(sig[d]*dv[d] for d in range(4))==-2:
                                    w = tuple(pts[b][d]+dv[d] for d in range(4))
                                    if not any(w==pts[c] or d4_is_adj(w,pts[c]) for c in range(k) if c!=b): m_b|=(1<<idx)
                            if m_a.bit_count()+m_b.bit_count() > best_sc: best_sc=m_a.bit_count()+m_b.bit_count(); p_pos,p_neg,sf_pos,sf_neg,best_sig=a,b,m_a,m_b,sig
            assert p_pos >= 0 and p_neg >= 0
        else:
            p_pos = 0
            for sig in sigmas:
                if sum(sig[d]*pts[0][d] for d in range(4))==2 and all(sum(sig[d]*pts[c][d] for d in range(4))<=0 for c in (1,2)):
                    sf_pos = sum(1<<idx for idx, dv in enumerate(dvs) if sum(sig[d]*dv[d] for d in range(4))==2); best_sig=sig; break
            assert best_sig is not None
        cone_pts = set()
        if p_pos>=0:
            for idx in range(24):
                if (sf_pos>>idx)&1: cone_pts.add(tuple(pts[p_pos][d]+dvs[idx][d] for d in range(4)))
        if p_neg>=0:
            for idx in range(24):
                if (sf_neg>>idx)&1: cone_pts.add(tuple(pts[p_neg][d]+dvs[idx][d] for d in range(4)))
        claimed = set(); sf_d1_masks = [0]*k
        order_v = [v for v in range(k) if v!=p_pos and v!=p_neg] + [v for v in (p_pos,p_neg) if v>=0]
        for v in order_v:
            my_pts=[]; bm=0
            for idx, dv in enumerate(dvs):
                w = tuple(pts[v][d]+dv[d] for d in range(4))
                if w in forb_v0 or w in cone_pts or w in claimed: continue
                Lw = sum(best_sig[d]*w[d] for d in range(4))
                if p_pos>=0 and Lw>2: continue
                if p_neg>=0 and Lw<-2: continue
                if any(w==pts[c] or d4_is_adj(w,pts[c]) for c in range(k) if c!=v): continue
                if any(d4_is_adj(w,cp) for cp in cone_pts): continue
                if any(d4_is_adj(w,cl) for cl in claimed): continue
                bm|=(1<<idx); my_pts.append(w)
            for w in my_pts: claimed.add(w)
            sf_d1_masks[v] = bm
        ind_set = set()
        if p_pos>=0: ind_set.add(p_pos)
        if p_neg>=0: ind_set.add(p_neg)
        for v in range(k):
            if v not in ind_set and not any(d4_is_adj(pts[v], pts[u]) for u in ind_set): ind_set.add(v)
        inc_int = [[] for _ in range(k)]
        for ei,(a,b) in enumerate(adj_pairs): inc_int[a].append((ei,b)); inc_int[b].append((ei,a))
        Fv = []
        for v in range(k):
            b_back = dv_to_bit[tuple(-x for x in pts[v])]
            nb_bits = [dv_to_bit[tuple(pts[nb][d]-pts[v][d] for d in range(4))] for _, nb in inc_int[v]]
            ext_m = ((1<<24)-1)^(b_back | sum(nb_bits))
            sf_c = sf_pos if v==p_pos else (sf_neg if v==p_neg else 0); sf_d1 = sf_d1_masks[v]
            ow = ow_0 if (v in ind_set) else ow_a; bk = {}
            for i, m in enumerate(eul_masks):
                if not (m & b_back): continue
                st = 0
                for j, nb_b in enumerate(nb_bits):
                    if m & nb_b: st |= (1<<j)
                key = (st, (m & ext_m).bit_count(), 1 if (sf_c and (m & sf_c)) else 0, indep_size(m & sf_d1), orb_id[i])
                bk[key] = bk.get(key, 0) + 1
            tbl = [Fraction(0)]*(1<<len(nb_bits))
            for (st,ec,hL,isz,oid),cm in bk.items(): tbl[st] += cm*zHp[ec]*ow[oid]*(RLs if hL else 1)*r10p[isz]
            Fv.append([ceil_rat(x, DEN) for x in tbl])
        tot_o = Fraction(0); tep = [t_eff_hi**j for j in range(k+len(adj_pairs)+1)]
        for em in range(1<<len(adj_pairs)):
            pr = tep[k+em.bit_count()]
            for v in range(k):
                st=0
                for j,(ei,_) in enumerate(inc_int[v]):
                    if (em>>ei)&1: st|=(1<<j)
                pr *= Fv[v][st]
            tot_o += pr
        tot_o = ceil_rat(tot_o, DEN); s38 += cnt*ow_0[oid_v0]*tot_o
        cc = cnt_C_by_oid.get(oid_v0, 0)
        if cc: sC38 += cc*ow_C[oid_v0]*tot_o

def make_to_canon(target_dv):
    nz = [k for k in range(4) if target_dv[k]!=0]; zr = [k for k in range(4) if target_dv[k]==0]
    perm = nz + zr; signs = [target_dv[nz[0]], target_dv[nz[1]], 1, 1]
    return lambda pt: tuple(signs[i]*pt[perm[i]] for i in range(4))
canon_maps = [make_to_canon(dvs[i]) for i in range(24)]
u_nbrs = [[tuple(dvs[u][k]+dvs[j][k] for k in range(4)) for j in range(24)] for u in range(24)]
w_to_canon_idx = {(1+dv[0], 1+dv[1], dv[2], dv[3]): j for j, dv in enumerate(dvs)}
k9p_parsed = []; sf9_wt = {}
for k in range(9, 25):
    if k not in by_k_orbs: continue
    for oid_v0, (m_rep, cnt) in by_k_orbs[k].items():
        elist = [e for e in range(24) if (m_rep>>e)&1]; rem_i = list(elist); I0=[]; popped=0
        while rem_i:
            rem_i.sort(key=lambda e: (d4_adj[e]&m_rep).bit_count()); e=rem_i.pop(0)
            if (d4_adj[e]&popped)==0: I0.append(e); popped|=(1<<e)
        rem_e = [e for e in elist if not ((popped>>e)&1)]; c1_r=0
        while rem_e:
            rem_e.sort(key=lambda e: (d4_adj[e]&popped).bit_count()); e=rem_e.pop(0)
            if (d4_adj[e]&popped).bit_count()==1: c1_r+=1
            popped|=(1<<e)
        claimed=set(); sf_masks=[]
        for e_i in I0:
            f = canon_maps[e_i]; other_bh = [dvs[e2] for e2 in elist if e2!=e_i]; sf_m=0; my_pts=[]
            for j, w in enumerate(u_nbrs[e_i]):
                if w in forb_v0 or w in claimed: continue
                if any(d4_is_adj(w, q) for q in other_bh): continue
                if any(d4_is_adj(w, c) for c in claimed): continue
                sf_m |= (1<<w_to_canon_idx[f(w)]); my_pts.append(w)
            for w in my_pts: claimed.add(w)
            sf_masks.append(sf_m)
            if k <= 12: sf9_wt[sf_m] = sf9_wt.get(sf_m, 0) + cnt*(5**(12-k))
        k9p_parsed.append((cnt, oid_v0, k, c1_r, sf_masks))
top_sf9 = [sf for sf, _ in sorted(sf9_wt.items(), key=lambda x: -x[1])[:80]]
sf9v = {}
for sf in top_sf9:
    bk = {}
    for m, oid in b0_masks: key = (oid, indep_size(m & sf)); bk[key] = bk.get(key, 0) + 1
    sf9v[sf] = ceil_rat(sum(c*zHp[orb_m[o]-1]*ow_0[o]*r10p[isz] for (o,isz),c in bk.items())/MHa, DEN)
s9p = sum(cnt*zHp[k]*ow_0[oid_v0]*math.prod(sf9v.get(sf, r1_0) for sf in sfs)*(r2_a**c1_r) for cnt, oid_v0, k, c1_r, sfs in k9p_parsed)
deg0_eq0_k9p_bk = {}
for i, m in enumerate(eul_masks):
    if (m & v_masks[0]) != 0 or m.bit_count() <= 8: continue
    k = m.bit_count(); elist = [e for e in range(24) if (m>>e)&1]; popped=0; c0=0; c1=0
    while elist:
        elist.sort(key=lambda e: (d4_adj[e]&popped).bit_count()); e=elist.pop(0); ac=(d4_adj[e]&popped).bit_count()
        if ac==0: c0+=1
        elif ac==1: c1+=1
        popped|=(1<<e)
    key = (orb_id[i], k, c0, c1); deg0_eq0_k9p_bk[key] = deg0_eq0_k9p_bk.get(key, 0) + 1
sC9p = sum(c*zHp[k]*ow_C[o]*(r1_a**c0)*(r2_a**c1) for (o,k,c0,c1),c in deg0_eq0_k9p_bk.items())
sumC = ceil_rat(si_C[0]*rI1_root + sC38 + sC9p, DEN)
S_tot_hi = ceil_rat(B_hang_hi + s38 + s9p + sumC, DEN)
rhs_lo = exp_iv(lam_1)[0] - 1
assert S_tot_hi < rhs_lo and S_tot_hi < S_boot, f"FP FAIL: {float(S_tot_hi)} >= {float(rhs_lo)}"
print(f"[CHECK 4] PASS FP Root Sum on [0, 253/500] (lam_1={lam_1}, delta={delta}) ({time.time()-t_fp:.2f}s):")
print(f"  B_deg2_B={float(B_hi_B):.6f}, B_hang={float(B_hang_hi):.6f}, B_deg2_A={float(B_hi_A):.6f}, s38={float(s38):.6f}, s9p={float(s9p):.6f}, sumC={float(sumC):.6f}")
print(f"  S_tot_hi = {S_tot_hi} ({float(S_tot_hi):.7f}) < exp(47/2000)-1 >= {float(rhs_lo):.7f} < S_boot={float(S_boot):.3f} (margin={float(rhs_lo-S_tot_hi):+.7f})")

# ==============================================================================
# CHECK 5: Exact Rational Theorem S Seed, Mass Gap, and Neutral Purity
# ==============================================================================
e_lam1_m1_hi = exp_iv(lam_1)[1] - 1
N1 = 3072; exp_m1 = Fraction(1) / exp_iv(8 * delta * N1, N=200)[0]
Phi_3072_hi = 32 * (N1 ** 3) * e_lam1_m1_hi * exp_m1
s_3072_hi = exp_iv(Phi_3072_hi)[1] - 1
assert Phi_3072_hi < Fraction(19, 100000) and s_3072_hi < Fraction(1, 5041)
assert exp_iv(Fraction(N1, 700), N=40)[1] * 5041 * s_3072_hi < 1
N2 = 4096; exp_m2 = Fraction(1) / exp_iv(8 * delta * N2, N=260)[0]
Phi_4096_hi = 32 * (N2 ** 3) * e_lam1_m1_hi * exp_m2
s_4096_hi = exp_iv(Phi_4096_hi)[1] - 1
assert exp_iv(Fraction(N2, 260), N=100)[1] * 5041 * s_4096_hi < 1
D_pur_hi = ((512 * N2) ** 3) * e_lam1_m1_hi * exp_m2
pur_lo = Fraction(1) / exp_iv(2 * D_pur_hi)[1]
assert pur_lo > Fraction(457, 625)
print(f"[CHECK 5] PASS Consequences on [0, 253/500]:")
print(f"  Phi(3072) <= {float(Phi_3072_hi):.3e} < 1.9e-4, s <= {float(s_3072_hi):.3e} < 1/5041 => Cor S3' m(L^3) >= 1/700 (all int L>=6144)")
print(f"  Phi(4096) <= {float(Phi_4096_hi):.3e} => Cor S3' m(L^3) >= 1/260 (all int L>=8192)")
print(f"  Direct cluster gap m(L^3) >= 8*delta = 3/250 = 0.012 (all even L>=1024, all static twists)")
print(f"  Neutral purity((512*u)^3; beta, u) >= {float(pur_lo):.8f} > 457/625 (all even u>=4096)")

# ==============================================================================
# CHECK 6: Exact Rational Twin & Falsification Checks (4D U(1), 5D SU(2), K7)
# ==============================================================================
def macwilliams_Kd(d):
    E_tot = 2 * d * (d - 1); poly = [Fraction(0)] * (E_tot + 1)
    for n_p in range(d + 1):
        for n_m in range(d - n_p + 1):
            n_0 = d - n_p - n_m
            ways = math.comb(d, n_p) * math.comb(d - n_p, n_m) * (2 ** n_0)
            sum_S = 2 * (n_p - n_m); sum_S2 = 4 * (n_p + n_m)
            E_plus = (E_tot + (sum_S*sum_S - sum_S2)//2) // 2; E_minus = E_tot - E_plus
            cp = [math.comb(E_plus, k) for k in range(E_plus + 1)]
            cm = [((-1)**k)*math.comb(E_minus, k) for k in range(E_minus + 1)]
            for i, a in enumerate(cp):
                for j, b in enumerate(cm): poly[i+j] += ways * a * b
    denom = 1 << (2 * d)
    return [c.numerator // denom for c in poly]
P4 = macwilliams_Kd(4); P5 = macwilliams_Kd(5)
def Phi_d_rat(Pd, t):
    E_tot = len(Pd) - 1
    return sum(m * Pd[m] * (t ** (m - 1)) for m in range(3, E_tot + 1)) / Fraction(E_tot)

# Twin 1: 4D U(1)
b_u1 = Fraction(1, 4); I0_q = bessel_I_iv(0, b_u1); u1_q = div_iv(bessel_I_iv(1, b_u1), I0_q)
u2_q = div_iv(bessel_I_iv(2, b_u1), I0_q); u3_q = div_iv(bessel_I_iv(3, b_u1), I0_q)
assert u1_q[1] < C_B["u12_hi"]
u3_rat_hi = div_iv(u3_q, u1_q)[1]; tau_u1_odd_hi = 2 * u3_rat_hi / (1 - Fraction(1, 128))
K_u1_odd_rat_hi = 2 + tau_u1_odd_hi
M_u1_odd_rat_hi = nth_root_hi(((nth_root_hi(Fraction(6), 4) + tau_u1_odd_hi)**2) * (nth_root_hi(Fraction(924), 12) + tau_u1_odd_hi), 3)
W1_u1_odd_rat_hi = nth_root_hi(K_u1_odd_rat_hi * M_u1_odd_rat_hi, 2) * nth_root_hi(Fraction(4), 2048)
B1_c = rho_c * (e4_c ** 4); B2_c = (rho_c ** 2) * (e4_c ** 6)
assert W1_u1_odd_rat_hi < B1_c and (2 + tau_u1_odd_hi) < B2_c
K_u1_ev_hi = 2 * u2_q[1] / (1 - Fraction(1, 64))
M_u1_ev_hi = K_u1_ev_hi * nth_root_hi(Fraction(924), 12)
W1_u1_ev_hi = nth_root_hi(K_u1_ev_hi * M_u1_ev_hi, 2) * nth_root_hi(Fraction(28), 2048)
assert W1_u1_ev_hi < C_B["W1_I_hi"]
for b_f in (Fraction(1, 2), Fraction(253, 500), Fraction(101, 100)):
    assert Phi_d_rat(P4, div_iv(bessel_I_iv(1, b_f), bessel_I_iv(0, b_f))[0]) > 1

# Twin 2: 5D SU(2)
for b_5 in (Fraction(7, 10), Fraction(41, 25)):
    assert Phi_d_rat(P5, div_iv(bessel_I_iv(2, b_5), bessel_I_iv(1, b_5))[0]) > 1
u12_506 = div_iv(bessel_I_iv(2, Fraction(253, 500)), bessel_I_iv(1, Fraction(253, 500)))
phi5_506_disch = Phi_d_rat(P5, rho_c * u12_506[0] * (e4_c ** 2)) / (e4_c ** 2)
assert phi5_506_disch > 1

# Twin 3: K7 mixed fundamental-adjoint SU(2)
def k7_u_iv(bF, bA, N=50):
    c = Fraction(4, 3) * bA; a = [Fraction(0)]*(N+3); a[0]=Fraction(1); a[1]=bF
    for n in range(2, N+3): a[n] = (bF*a[n-1] + 2*c*a[n-2])/n
    y = bF + c; exp_y_hi = exp_iv(y, N=50)[1]; tail_hi = exp_y_hi - sum(a[:N+1])
    def mom(p): return Fraction(0) if p%2 else Fraction(math.comb(p, p//2), (p//2+1)*(4**(p//2)))
    Z0 = (sum(a[n]*mom(n) for n in range(N+1)), sum(a[n]*mom(n) for n in range(N+1)) + tail_hi)
    Z1 = (sum(a[n]*mom(n+1) for n in range(N+1)), sum(a[n]*mom(n+1) for n in range(N+1)) + tail_hi)
    Z2 = (sum(a[n]*mom(n+2) for n in range(N+1)), sum(a[n]*mom(n+2) for n in range(N+1)) + tail_hi)
    return div_iv(Z1, Z0), div_iv(sub_iv((4*Z2[0], 4*Z2[1]), Z0), (3*Z0[0], 3*Z0[1]))
c3_lo = nth_root_lo(Fraction(9), 3)
for bF, bA in [(Fraction(3,2), Fraction(9,10)), (Fraction(1,2), Fraction(9,10)), (Fraction(0), Fraction(9,10)), (Fraction(0), Fraction(5,2))]:
    u12_k, u1_k = k7_u_iv(bF, bA); assert Phi_d_rat(P4, c3_lo * u1_k[0]) > 1
u12_ep, u1_ep = k7_u_iv(Fraction(3,2), Fraction(9,10)); assert Phi_d_rat(P4, u12_ep[0]) > 32

print(f"[CHECK 6] PASS ALL TWIN CHECKS (total elapsed: {time.time()-T_START:.2f}s):")
print(f"  4D U(1): PROVED on [0, 1/4] (W1_odd/u1<={float(W1_u1_odd_rat_hi):.4f}<B1, W1_ev<={float(W1_u1_ev_hi):.5f}<W1I_B);")
print(f"           EXACT FAIL at beta=1/2, 253/500 (Phi_4={float(Phi_d_rat(P4, div_iv(bessel_I_iv(1,Fraction(253,500)),bessel_I_iv(0,Fraction(253,500)))[0])):.4f}>1) & 101/100 (Phi_4={float(Phi_d_rat(P4, div_iv(bessel_I_iv(1,Fraction(101,100)),bessel_I_iv(0,Fraction(101,100)))[0])):.2f}>>1)")
print(f"  5D SU(2): EXACT FAIL at beta=253/500 w/ discharging (ratio>={float(phi5_506_disch):.4f}>1), at beta=7/10 (Phi_5>1.21), & at 41/25 (Phi_5={float(Phi_d_rat(P5, div_iv(bessel_I_iv(2,Fraction(41,25)),bessel_I_iv(1,Fraction(41,25)))[0])):.2f}>>1)")
print(f"  K7: EXACT FAIL on first-order line (3/2,9/10): Phi_4(u12)>={float(Phi_d_rat(P4, u12_ep[0])):.2f}, Phi_4(W1_I)>={float(Phi_d_rat(P4, c3_lo*u1_ep[0])):.2f}; also FAILS at (1/2,9/10), (0,9/10), (0,5/2)")
print("ALL 6 EXACT VERIFICATION CHECKS PASSED WITH EXIT CODE 0!")
```

### Verbatim Replay Output (`python3 -I`, exit code 0)

```text
Extracted verbatim replay script: 51978 bytes, 936 lines. Executing via python3 -I...
[CHECK 1] PASS: Exhaustive k<=5 (1377 B_4-classes): min_b={1: 4, 2: 6, 3: 6, 4: 6, 5: 4}, min_b_selfloop={1: 99, 2: 99, 3: 8, 4: 8, 5: 6} (16.25s)
[CHECK 2] PASS: Interval-uniform constants & full 2-phase discharging (L_min=1024) (20.36s)
  [0, 1/2]:       u12<=0.123718, W1H/u12<=1.81279, W1I<=0.026609, reqS=1.030813
  [1/2, 253/500]: u12<=0.125172, W1H/u12<=1.79490, W1I<=0.027249, reqS=1.030813
  [1/2, 13/25]:   u12<=0.128560, W1H/u12<=1.79692, W1I<=0.028771, reqS=1.030816
[CHECK 3] PASS ThmB [0,253/500] lam=1/40: A_H=0 (114/125) max=0.62550<=1, 2^24-1 B&B PASS (601561 nodes in 29.58s)
[CHECK 3] PASS ThmA [0,13/25] lam=0: A_H=0 (114/125) max=0.70217<=1, 2^24-1 B&B PASS (270723 nodes in 28.31s)
[CHECK 4] PASS FP Root Sum on [0, 253/500] (lam_1=47/2000, delta=3/2000) (43.28s):
  B_deg2_B=0.000519, B_hang=0.000831, B_deg2_A=0.000424, s38=0.018894, s9p=0.003403, sumC=0.000537
  S_tot_hi = 236659/10000000 (0.0236659) < exp(47/2000)-1 >= 0.0237783 < S_boot=0.024 (margin=+0.0001124)
[CHECK 5] PASS Consequences on [0, 253/500]:
  Phi(3072) <= 2.157e-06 < 1.9e-4, s <= 2.157e-06 < 1/5041 => Cor S3' m(L^3) >= 1/700 (all int L>=6144)
  Phi(4096) <= 2.355e-11 => Cor S3' m(L^3) >= 1/260 (all int L>=8192)
  Direct cluster gap m(L^3) >= 8*delta = 3/250 = 0.012 (all even L>=1024, all static twists)
  Neutral purity((512*u)^3; beta, u) >= 0.99980248 > 457/625 (all even u>=4096)
[CHECK 6] PASS ALL TWIN CHECKS (total elapsed: 122.76s):
  4D U(1): PROVED on [0, 1/4] (W1_odd/u1<=1.8118<B1, W1_ev<=0.02091<W1I_B);
           EXACT FAIL at beta=1/2, 253/500 (Phi_4=1.2820>1) & 101/100 (Phi_4=40.19>>1)
  5D SU(2): EXACT FAIL at beta=253/500 w/ discharging (ratio>=1.5059>1), at beta=7/10 (Phi_5>1.21), & at 41/25 (Phi_5=429.90>>1)
  K7: EXACT FAIL on first-order line (3/2,9/10): Phi_4(u12)>=32.74, Phi_4(W1_I)>=35.78; also FAILS at (1/2,9/10), (0,9/10), (0,5/2)
ALL 6 EXACT VERIFICATION CHECKS PASSED WITH EXIT CODE 0!
```

---

RESULT: Strong endpoint moved from b_* = 0.5021246033540... (row 1854, check 1865) to beta_B = 253/500 = 0.506 (+0.0038753966..., +0.77%; all even tori L >= 1024, all center twists epsilon_p = +-1, explicit Theorem S seed Phi(3072) < 1/5041, direct mass gap m >= 3/250 = 0.012 on even cubes L >= 1024 and Corollary S3' gap >= 1/700 on all integer cubes L >= 6144, plus bulk polymer summability Theorem A on [0, 13/25 = 0.52]); weak endpoint y_F > 2^2800 did not move; proved band narrows from (0.50212, y_F) to (0.506, y_F) with [0.506, 2.2] still open.
