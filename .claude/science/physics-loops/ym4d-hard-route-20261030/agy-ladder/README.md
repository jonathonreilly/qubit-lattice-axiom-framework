# `agy-ladder/` — Companion Code, Exact Certificates & Standalone Lean 4.36 File

Companion artifact directory for `library/gap-crux-ladder-agy.md` (Laddered Post-Exercise Attack on the 4D $SU(2)$ Yang–Mills Intermediate-Coupling Crux).

## Contents

1. `verify_rung1_and_rung2.py` & `rung1_rung2_certificates.json` — Exact `fractions.Fraction` and pure-integer verification suite for Sections 1–2 (`Rung 1` & `Rung 2`):
   - **Rung 1A (`Theorem 1.1`):** Explicit 4D link-by-link compact-torus adjacency and single-plaquette exterior incidence verification at minimal $N = 4$ (`6 \times 6 \times 6 \times 6`) and $N = 8$ (`10 \times 10 \times 6 \times 6`), 3-type (`ni`, `ne`, `e`) directional strip supersolutions + perturbed `Row 1912` §4 `(17)` + dynamic-truncation `(EB-cub)` / `(PUR-io)` exit balls at $\beta_{\mathrm{IR}} = \frac{117}{250} = 0.468$ ($N = 32$) and $\frac{59}{125} = 0.472$ ($N = 128$), plus `Row 1912` `(21)` conditional wide-scope exit balls at $\frac{239}{500} = 0.478$ (`1L`), $\frac{12}{25} = 0.480$ (`2L`), and $\frac{2419}{5000} = 0.4838$ (`2L`).
   - **Rung 1B (`Theorem 1.2`):** Exact rational Bessel enclosures of the leading planar $2 \times 2$ character head $\beta_{\mathrm{head}}^{(0)}(y) = 4 t(y)^4$ for `Row 1924` Kill Test (4) of `K1` at $y = \frac{11}{25} = 0.44$ and $y = \frac{3}{5} = 0.60$, exact $L_c = 2$ cell-tree gauge (`15` tree + `4` coarse bridge + `14` $O(4)$-rotated Bessel star links) weighted single-link fiber contraction on all `31` surviving cell links to $\beta_0 = \frac{19}{50} = 0.380$ ($q_{\mathrm{fib}} = \frac{133097090}{135691641} < \frac{981}{1000} < 1$, $\delta_{\mathrm{fib}} \equiv 0$), and non-perturbative end-to-end $L_c = 2$ entry into `Proposition 8.1c(3)` / `Row 1912` `(2)` ($\beta_{\mathrm{IR}} = 0$, $\rho_s \le \frac{19431699}{23000000} < \frac{85}{100} < 1$) for all $0 \le \beta_0 \le \frac{1}{10}$.
   - **Rung 1C (`Theorem 1.3`):** Exact 64-mode Bessel–Jacobian Hessian spectrum per $2^4$ cell (`32` intra-path difference link modes at `0`, `28` inter-path zero-average link modes bounded by $\frac{3}{2 L_c^{d-2}} = \frac{3}{8} \ll \frac{36}{5}$ in fine-link Riemannian metric and $< \frac{3}{16}$ per path variable / $< \frac{21}{128}$ single-link diagonal, `4` cell-average modes at $\frac{a}{4}$), deciding `Work Item 3` (`Route B`).
   - **Rung 2A (`Theorem 2.1`):** Non-perturbative flat-vacuum $(\xi, V) = (I, I)$ boundary vertex-gauge Kantorovich–Rubinstein bound, 62-link independent peeling schedule on the 186 non-$j^{(3)}$ plaquettes of $B_0 = \{0, 1\}^4$, gapless 19-subinterval Machin + Gibbs product-vMF cover of $[38, 68]$ + closed-form $[68, \infty)$ proving $\sum_{i \in B_0} C_{i, j^{(3)}}(\beta) > 1$ across the entire contiguous half-line $[38, \infty)$, and quantifier-free $56 \times 56$ gauge-invariant right Collatz–Wielandt lower bounds $> 4 > 1$ on $B_0 \setminus \mathrm{star}(z_*)$ for all positive weights $v > 0$ and all $v$-dependent gauge shifts $c_{B,j}(v)$ across $a/\beta \in \{0, \frac{3}{20}, 1, 10\}$ (plus $> \frac{47}{10} = 4.7$ at $v \equiv 1$), deciding `Work Item 2` (`Route A`).
   - **Rung 2B (`Theorem 2.2`):** Exact fraction-free Bareiss + Collatz–Wielandt certificates on global spanning-tree gauge $(\mathbb{Z}/4\mathbb{Z})^4 \setminus T$ (`769` non-tree links: 1-link $> \frac{12}{5} = 2.4$ for $\beta \ge \frac{1}{2}$ and all $v > 0$; $2^4$-cell partition $> \frac{9}{2} = 4.5$ for all $v > 0$) and translation-invariant overlapping cube covers on $(\mathbb{Z}/6\mathbb{Z})^4$ ($2^4$ cells: $\alpha_0 > \frac{527}{100}$, $\alpha_0^{\mathrm{GI}} > \frac{24}{5} = 4.8$; closed $3^4$ vertex cubes $E(\{0,1,2\}^4)$: $\alpha_0 > \frac{11}{2} = 5.50$, $\alpha_0^{\mathrm{GI}} > \frac{528}{100} = 5.28$).
2. `verify_rung3_and_rung4.py` & `rung3_rung4_certificates.json` — Exact `fractions.Fraction` and pure-integer verification suite for Sections 3–4 (`Rung 3` & `Rung 4`):
   - **Rung 3A (`Theorem 3.1`):** Exact Clebsch–Gordan character positivity of $\phi_q$, norm-`(1)` identity $r(J_0(q)\Phi_q) = \frac{7}{30}$ at $J_0(q) = \frac{7}{2880(2q+1)}$, zero-truncation strict seed $S(2^{17}; (2 m \cdot 2^{17})^3; J_0(q)) < \frac{1}{5041}$ ($1 \le m \le 2^{20}$) and unbounded Bernoulli induction for all even $b = 2a \ge 2^{18}$ ($t_0(b) = 12800\lceil\log_2 b\rceil$), upgrading `Row 1924`'s `K2` kill test to `PROVED`.
   - **Rung 3B (`Proposition 3.2`):** Exact `Fraction` rank check on $(\mathbb{Z}/3\mathbb{Z})^4$ ($\operatorname{rank} d_0 = 80$, $\operatorname{rank} d_1 = 240$, $\dim H^1 = 4$) and octave `(CUB-SEED)` spin-wave divergence check.
   - **Rung 4 (`Theorem 4.1` & `Theorem 4.2`):** 4-integer SOS certificate $w = (23, 29, 32, 34)$ proving $G_{\mathrm{int}}|_{\mathfrak{g}_{\mathrm{int}}} \succeq \frac{12}{29} I > \frac{2}{5} I$ on every even 4D torus, exact $\mathbb{Z}_2^4$ Hadamard–Bloch $16 \times 64$ rational $LDL^T$ SPD certificates & Green's decay on $(\mathbb{Z}/4\mathbb{Z})^4$, exact `BLOCH-GAP` Combes–Thomas coarse decay rates ($\theta_{\mathrm{coarse}}(3/20) > \frac{1}{1375}$, $\theta_{\mathrm{coarse}}(1/2) > \frac{1}{401}$, all $\beta \in (0, \infty)$), exact cell-forest Cartesian cap coercivity $\frac{1}{3856}$ (`max path length = 4, max edge load = 15`, explicit cap radius $r_0(\alpha_0) = \min(\alpha_0, \frac{1}{2})/771200$), and Witten–Laplacian `TWIN` spinodal failure at $\theta_*(q) = 2\arcsin\sqrt{\frac{2}{2q+1}} \in (0, \frac{\pi}{2})$ for $q J \ge 19$.
3. `emit_and_verify_lean.py` & `CruxLadderAgy.lean` — Deterministic emitter, bit-exact Python dual verifier, and standalone Lean 4.36.0 file (`1294` lines, `import Init` only, `decide +kernel`, zero `sorry`/`axiom`/`native_decide`/`Int`/`Float`, max structural recursion depth `29`, SHA-256 prefix `67a824ad012162ec`).

## Deterministic Rerun Commands

From `.claude/science/physics-loops/ym4d-hard-route-20261030/`:

```sh
python3 -I -B agy-ladder/verify_rung1_and_rung2.py
python3 -I -B agy-ladder/verify_rung3_and_rung4.py
python3 -I -B agy-ladder/emit_and_verify_lean.py
```

On the Mac mini Lean 4.36.0 host (`GOAL.md` L17):

```sh
lean -j1 -M 4000 agy-ladder/CruxLadderAgy.lean
```
