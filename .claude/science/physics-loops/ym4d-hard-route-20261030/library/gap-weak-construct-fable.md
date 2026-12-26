# Row 2192: gap-weak-construct-fable (weak-side crux; small-Y construction)

Author: Claude Fable 5.2 (high), lead subagent, 2026-12-05. Author only; checked by no one.
Labels: PROVED (hand proof written here), KERNEL (Lean 4.36.0 kernel, statement given), CITED (row), ARGUED, GUESSED, GUIDE (float or Monte Carlo; never a proof step).
Files: `scratchpad/ym4d-weak-construct/` (scripts, logs, Lean source and receipt copy).

## 0. Plan and falsifier criteria (written before any run)

Plan.
1. State the consequence (C_Y) that a weak-coupling construction must deliver, and show the consumers read it.
2. Choose a construction that uses no block map and no class of actions. Candidate: the first-moment (Schwinger-Dyson) closure on the bare law. Row 1962 (Theorem SD) put its first test on file and nobody ran it.
3. First step, k = 0: a two-sided bound on the bare plaquette stiffness $a = E|v_p|^2$ from one exact Schwinger-Dyson identity, the exact cube Bianchi identity, and two reflection-positivity signs.
4. Decide whether this step reaches the precision the additive decrement needs at $Y \le 100$.

Falsifier (cheap, runs first). Monte Carlo of the Wilson SU(2) law on the $4^4$ torus at $\beta = 100$ and $\beta = 16$ (heat bath, one thread). It tests my algebra. It proves nothing.

Criteria fixed now:
- (F1) The identity (I1), $\sum_{p' \ni l} E[v_{p,l} \cdot v_{p',l}] = 3 E[c_p]/\beta$, holds within 4 standard errors. If not: my Schwinger-Dyson algebra is wrong (K2), stop and repair.
- (F2) The cube identity $\tilde U_{top} = L_a^{-1} L_b^{-1} L_c L_d U_p$ holds on every sampled configuration to $10^{-10}$. If not: K2.
- (F3) $r \ge 0$ and $c_2 \ge 0$ within 4 standard errors. If one is clearly negative: the reflection argument is wrong (K2).
- (F4) Kill test of the style at small Y, decided by arithmetic, not by the run: the step needs relative precision $b \log 2/y$ with $b \log 2 = 11 \log 2/(3\pi^2) \approx 0.2575$ (ledger section 1). If the proved two-sided interval for $y\,a$ has relative width above $1/100$ at $y = 100$, the first step does NOT deliver the additive decrement at $Y \le 100$: label K3 and name the failing quantity.
- (F5) Guide only: the measured size of the nonlinear remainder against my proved bound, to say whether a sharper remainder alone could repair (F4).

## 1. The consequence a weak-coupling construction must deliver

Notation. $y = \beta$ in card units; plaquette weight $\exp(-\beta q_p)$, $q_p = 1 - \tfrac12 \mathrm{tr}\, U_p$. $U_p = c_p + i\, v_p\cdot\sigma$, so $c_p = 1 - q_p$ and $|v_p|^2 = q_p(2 - q_p)$.

What the consumers read (CITED, not re-proved here).
- Crux card: (PUR-io), purity $\ge 457/625$ of the neutral thermal state at infinitely many cutoffs, Wilson law at $\beta_K$ on the cube of side $\ell L^K$. Row 1930 (Theorem CUB, kernel-checked by its author): the same gap follows from the cubic defect $q^4 \log Z(N^4) - \log Z((qN)^4) \le (q-1)/81$ on untwisted cubic tori.
- Ledger W5 (row 1751, check 1752): the carry $X$ is exact under exact-marginal blocking. So every weak step must be exact, and the whole budget is spent at the strong exit.
- Ledger 5.2: the statement that moves the weak endpoint is (W-par): a class $B(y)$ with $T(B(y)) \subset B(y')$, $y - \delta_2 \le y' \le y - \delta_1$, for every $y \ge y_a$.
- Row 1949 (Lemma ORBIT, check 1954): on the orbit of the bare law the content of (W-par) is clause (ii), ultraviolet stability. Row 1962 (Lemma MAX, check 1965): its integrated half is equivalent to a statement on the bare law alone.

**(C_Y), the consequence.** For every $\beta \ge Y$, every 4-torus with even periods, and every $j \ge 0$ with $\beta - (j-1)\delta_2 \ge Y$: the $j$-fold exact-marginal block image of the Wilson law at $\beta$ has stiffness label $\beta - j\delta_2$ (clause (c) of row 1962 with constants free of $j$), and the label falls by at least $\delta_1$ per step.

What (C_Y) asks of the bare law (ARGUED). The number of steps is about $(\beta - Y)/\delta_2$. So the stiffness at each scale must be known to an absolute error of order 1 in $y$, a relative error of order $1/y$. Row 1962 Remark MULT shows the same statement with a multiplicative loss is already proved at $y_a = 0$. So the whole content of a small-Y construction is sharp constants: at $y = 100$ with $b \log 2 \approx 0.2575$ the relative precision is $2.6 \times 10^{-3}$ per dyadic step.

What this does not show: (C_Y) is necessary for (W-par) (row 1949: "necessary, not sufficient"). It is not the seed and not (W).

## 2. The construction tried: first-moment closure on the bare law

Design (ARGUED). Carry no effective action. For each scale define the stiffness by a first moment of the bare law, and compute that moment with exact Schwinger-Dyson identities. The identity $\beta E[X\cdot\nabla S] = E[\mathrm{div}\, X]$ has a pure count on the right. Large fields enter only through expectations, which Gaussian domination (row 1949, GD1) bounds at every coupling. No small-field chart, no background minimiser, no class of actions.

Why it avoids the listed obstructions (ARGUED; scope as in the cited rows).
- FL2, FL3, FL3b, FL3c, row 1860's window, CURV-L: each needs a block map with a coefficient, a readout or a fit on an effective action. This design has none at $k = 0$.
- (E3), rows 1861/1866: the readout here is a moment of the bare law, as (E3) (i) says it must be.
- Rows 1953/1958, 1959/1960: no class with a plaquette head. Release form: not used.

Prior art on file. Row 1962 Theorem SD states this route and names its first test (section 7.4 item 3): one step from the bare law with $\eta_1$ of order $1/y$ at an explicit $y$. I found no row that ran it (FINISH.md names Theorem SD only in rows 1962 and 1965; `library/gap-crux-brainstorm-attack-agy.md` also names it and I did not read that file). Section 3 runs the $k = 0$ form of that test. So the design is not new; the run is.

Other designs considered and dropped (ARGUED, short). (a) Migdal-Kadanoff bounds between tori: rows 797, 799, 1025 already stop at (TB)_n, and a bulk factor per site cannot give a defect of order one. (b) Exact one-link Bessel decimation: the second step is not a one-link law; a decimated lattice has sharp loops (row 1949, Theorem FS reach). (c) Block dilation virial: the surface terms are of relative order (surface/volume) and have no sign.

## 3. The first step: level-one closure for the plaquette stiffness

Setting. Torus with all periods even and at least 4. $E$ is the Wilson expectation at $y$. For a link $l$ and a plaquette $p \ni l$, $v_{p,l}$ is the vector part of the holonomy of $p$, oriented to run along $l$ in the positive direction, based at the end of $l$. $J_l = \sum_{p' \ni l} v_{p',l}$ (six plaquettes). $a = E|v_p|^2$, $w = E[c_p]$, $\sigma_p = |U_p - 1| = \sqrt{2 q_p}$.

**Lemma I1 (PROVED; exact, every $y > 0$).** $E[v_{p,l}\cdot J_l] = 3 w / y$.
Proof. Let $e_{l,a}$ be the left-invariant field $U_l \mapsto U_l \exp(\epsilon\, i\sigma_a/2)$. Haar invariance gives $E[e_{l,a} f] = y\, E[f\, e_{l,a} S]$ with $S = \sum q_p$. For a plaquette $p' \ni l$ oriented along $l$, the end-based holonomy is $H = c + i v\cdot\sigma \mapsto H(1 + \epsilon\, i\sigma_a/2)$. So $e_{l,a} c = -v_a/2$, hence $e_{l,a} S = \tfrac12 J_{l,a}$, and $e_{l,a} v_a = c/2$, hence $\sum_a e_{l,a} v_{p,l,a} = \tfrac32 c_p$. Take $f = v_{p,l,a}$ and sum over $a$. QED

**Lemma BI (PROVED; exact identity on every configuration).** Let $p = a b c^{-1} d^{-1}$ be based at $x$ in the plane $(1,2)$, let $e_0, \dots, e_3$ be the links in a third direction at its corners, $s_a, s_b, s_c, s_d$ the side faces of the cube (each oriented along its bottom link), and $\tilde U_{top} = e_0 U_{top} e_0^{-1}$. Put $L_a = s_a$, $L_b = a s_b a^{-1}$, $L_c = (abc^{-1}) s_c (abc^{-1})^{-1}$, $L_d = U_p s_d U_p^{-1}$. Then
$$\tilde U_{top} = L_a^{-1} L_b^{-1} L_c L_d\, U_p ,\qquad \sum_{l \in p} v_{p,l}\cdot v_{s_l,l} = v_p\cdot(\mathrm{vec} L_a + \mathrm{vec} L_b - \mathrm{vec} L_c - \mathrm{vec} L_d).$$
Proof. $e_0 a' = s_a^{-1} a e_1$, $e_1 b' = s_b^{-1} b e_2$, $e_2 c'^{-1} = c^{-1} s_c e_3$, $e_3 d'^{-1} = d^{-1} s_d e_0$; multiply. The second identity is invariance of the dot product under the adjoint action; the signs come from the orientation of $c$ and $d$ in $p$. QED

**Lemma NL (PROVED).** $\sum_{l\in p} v_{p,l}\cdot v_{s_l,l} = |v_p|^2 - v_p\cdot\tilde v_{top} + R$ with $|R| \le 3\sum_{i<j}\sigma_p\sigma_i\sigma_j + \sigma_p^2\sigma_{top}$ ($i, j$ over the four side faces).
Proof. For unit quaternions $g_i = 1 + \delta_i$: $\prod g_i - 1 - \sum\delta_i$ has norm at most $e_2 + e_3 + e_4$ of the $|\delta_i| = \sigma_i \le 2$, and $e_3 \le \tfrac43 e_2$, $e_4 \le \tfrac23 e_2$. Apply it to $L_a^{-1}L_b^{-1}L_cL_d$ and to $\tilde U_{top}U_p^{-1}$, use Lemma BI, $\mathrm{vec}(g^{-1}) = -\mathrm{vec}\, g$ and $|v_p| \le \sigma_p$. QED

**Lemma RP (PROVED from reflection positivity of the Wilson law; Osterwalder and Seiler).** (i) For the coplanar neighbour of $p$ across $l$: $r_l = E[v_{p,l}\cdot v_{cop,l}] \in [0, a]$. (ii) For each of the four cubes on $p$: $c_2 = E[v_p\cdot\tilde v_{top}] \in [0, a]$.
Proof. (i) The reflection in the lattice hyperplane that contains $l$ and is normal to the second direction of $p$ maps $v_{p,l,a}$ to $v_{cop,l,a}$; site-plane positivity gives $E[F\theta F] \ge 0$. (ii) Set the links that cross the two mid-planes to 1 (possible for period at least 4); then $\tilde v_{top} = \theta v_p$ for the mid-plane reflection, and the crossing plaquettes are $\exp(y\langle V, \theta V\rangle)$, a positive combination of $F\theta F$. Upper bounds: Cauchy-Schwarz and translation invariance. QED

**Identity CL (PROVED; exact).** Summing Lemma I1 over the four links of $p$:
$$8a + \sum_{4} r_l - \sum_{4\ \mathrm{cubes}} c_2 + \sum_{4\ \mathrm{cubes}} E[R] = 12\, w / y .$$
In the free field $r = c_2$ and $R = 0$, and CL is equipartition, $y a = 3/2$. So $\tfrac12(c_2 - r) - \tfrac18\sum E[R]$ is exactly the correction to the leading weak-coupling law.

**Lemma L1 (PROVED given GD1 of row 1949, which row 1954 checked; author only).** On every torus with all periods even and at least 4, for every $y \ge 2^{20}$ and every plaquette:
$$\frac{8786}{10000\, y} \le E|v_p|^2 \le \frac{3364}{1000\, y}, \qquad \frac{4393}{10000\, y} \le E[q_p] \le \frac{1683}{1000\, y}.$$
For general $y$: $w/y - \tfrac{1862}{15} y^{-3/2} \le a \le 3/y + \tfrac{1862}{5} y^{-3/2}$.
Proof. GD1 with one $t_p = 1/2$ and $e^u \ge 1 + u^2/2$: $E[(y q)^2] \le 24$ (KERNEL A1); GD2: $E[y q] \le 2$, $w \ge 1 - 2/y$. By $\sqrt{AB} \le (A+B)/2$ with $\lambda = 5$: $E[(2yq)^{3/2}] \le 2\lambda + 48/\lambda = 98/5$ (A2), so $E\sigma_p^3 \le \tfrac{98}{5} y^{-3/2}$ for every plaquette. By $xyz \le (x^3+y^3+z^3)/3$ and Lemma NL, $E|R| \le 19 \cdot \tfrac{98}{5} y^{-3/2}$ per cube (A3). Identity CL with Lemma RP: $4a \le 12/y + 76\, E\sigma^3$ and $12 a \ge 12 w/y - 76\, E\sigma^3$. For $y \ge 2^{20}$, $y^{-3/2} \le y^{-1}/1024$ (A4, A5). Last, $a = 2E[q] - E[q^2]$ and $E[q^2] \le 24/y^2$ (A6, A7). QED

What Lemma L1 shows. Two-sided stiffness within a factor 2 of the free value 3/2, uniform in the torus, at an explicit coupling. The upper bound beats GD2 ($y E[q] \le 2$) from $y = 2^{18}$ on (A8).
What it does not show. It is not sharp: the interval for $y a$ is $[0.88, 3.37]$, the free value is $1.5$. It reads no group: the U(1) twin satisfies every line with 3 replaced by 1 (twin test: FAIL as a group-reading step). It is a supporting lemma. It moves no endpoint.

## 4. Falsifier results (GUIDE; `ym4d-weak-construct/mc_falsifier.py`, logs `mc_beta100.log`, `mc_beta16.log`)

$4^4$ torus, heat bath, 4000 sweeps after 300, 2000 measurements, blocked errors.

| quantity (times $\beta$) | $\beta = 100$ | $\beta = 16$ | free value |
|---|---|---|---|
| $a$ | 1.4933(14) | 1.4592(7) | 3/2 |
| $r$ | 0.2111(5) | 0.1948(5) | $r = c_2$ |
| $c_2$ | 0.2074(6) | 0.1934(5) | |
| $E[R]$ per cube | -0.00948(8) | -0.0602(2) | 0 |
| $E\lvert R\rvert$ per cube | 0.0955(1) | 0.2455(2) | |
| $E\sigma^3$ (times $\beta^{3/2}$) | 2.262(3) | 2.295(2) | proved bound 19.6 |
| $\beta E[q]$ | 0.7513 | 0.7595 | 3/4 |

- (F1) PASS: $\beta\, I1/(3w) = 1.0011(9)$ and $1.0007(5)$.
- (F2) PASS: the cube identity holds to $6.3\times10^{-15}$ on every configuration.
- (F3) PASS: $r > 0$ and $c_2 > 0$ by hundreds of standard errors.
- Identity CL: $8a + 4r - 4c_2 + 4E[R] = 11.923$ against $12 w = 11.910$ (error 0.011) at $\beta = 100$; $11.439$ against $11.430$ at $\beta = 16$.
- (F5): at $\beta = 100$ the true remainder is $|4E[R]| = 0.038/\beta$, a relative $0.3$ percent of the main term. My proved bound is $4\cdot 19\cdot 19.6/\sqrt{100} = 149/\beta$. The proof loses a factor of about 4000, because it prices a cubic moment of a nearly Gaussian field by absolute values.

## 5. Kill test (F4) and its label

- (F4-a), KERNEL: at $y = 100$ the proved remainder term $(1862/5)/\sqrt{100} = 37.2$ exceeds the leading term 3. Lemma L1 says nothing at $Y \le 100$.
- (F4-b), KERNEL: with the remainder set to zero and $w = 1$, level-one closure gives $y a \in [1, 3]$, relative width $4/3$. The criterion was $1/100$; the step needs $0.2575/y$ (F4-c).
- The failing quantity. Identity CL is exact, so $y a - \tfrac32 w = \tfrac{y}{2}(c_2 - r) - \tfrac{y}{8}\sum E[R]$. Reflection positivity and Cauchy-Schwarz leave $c_2 - r$ free in $[-a, a]$. In the free field $r = c_2$ is itself equivalent to equipartition (it is the same identity), so level one cannot fix it. Each further Schwinger-Dyson identity adds correlators at a larger distance; the system closes only with decay of correlations in a common frame, which is the open all-scale input of rows 1955 and 1962.

**Kill: K3.** The target ((C_Y) at $Y \le 100$) stays open. One proof style fails: exact first-moment identities closed by reflection signs, with remainders priced by Gaussian-domination moments. Failing step: the two-point difference $c_2 - r$ (value: free in $[-a, a]$, needed to $O(y^{-2})$) and the cubic remainder (proved bound $149/\beta$ at $\beta = 100$; it must be known to within $0.03/\beta$; its measured value is $-0.038/\beta$). No lemma is proved at a coupling $\le 100$. The lemma that is proved holds from $2^{20}$ and is not sharp.

What the kill does not show. It is no obstruction to (C_Y), to Theorem SD of row 1962 at higher levels, or to a small-Y construction. The measured remainder at $\beta = 100$ is small, so the loss is in the proof, not in the law.

## 6. First unproved step, and what a repair would need (ARGUED)

**(S0), sharp stiffness at scale 0.** There are explicit $Y$ and $\kappa$ with $|\,y\,E|v_p|^2 - \tfrac32\,| \le \kappa/y$ for every $y \ge Y$ and every even torus. By Identity CL this is the pair: (EQ-1) $|c_2 - r| \le \kappa_1 y^{-2}$ and (NL-2) $|\sum E[R]| \le \kappa_2 y^{-2}$. Guide: $\beta^2 \sum E[R] \approx -3.8$ at both couplings; $\beta^2 (r - c_2) \approx 0.4$ at $\beta = 100$ and $0.02(1)$ at $\beta = 16$ on $4^4$ (not a clean power; the small torus has zero modes).

(S0) is not equivalent to the seed or to (W): it is one necessary instance ($j = 0$) of the sharp bookkeeping of (C_Y), and it holds for the U(1) twin with other constants. It is the first place where a proof must use the Bianchi constraint at all distances with a sharp constant.

Repair (one round, another model, rule 13 (g)). Keep Identity CL. Replace the absolute-value remainder by a second integration by parts on the cubic term (it is odd in a nearly Gaussian field, so its mean is $O(y^{-2})$), and replace level-one closure by the lattice Green function with smeared transports, truncated at radius $R$ with the remainder priced in $\ell^2$ (row 1955's common-frame bound TG is the tool on file). At $Y \le 100$ the constants must come from kernel-checked lattice sums, as on the strong side. I did not run this.

## 7. What the Lean kernel checked

`ym4d-weak-construct/R2192.lean` (sha256 prefix `af94ccbba23bdea4`), Lean 4.36.0, `lean -j1 -M 4000`, rc 0, 0.42 s, peak RSS 401 MB, free memory 68 percent before the run; receipt `ym4d-weak-construct/RECEIPT-R2192.md`. Eleven theorems, all by `decide` on closed natural-number inequalities, `#print axioms` after each: "does not depend on any axioms" for all eleven. No `native_decide`.

The kernel checked only integer arithmetic: A1-A3 (moment constants 24, 98/5, 1862/5), A4-A7 (the four constants of Lemma L1 at $2^{20}$), A8 (better than GD2 from $2^{18}$), F4a-F4c (the kill-test arithmetic). It did not check Lemma I1, Lemma BI, Lemma NL, Lemma RP, Identity CL, GD1, or the step $y^{-3/2} \le y^{-1}/1024$ for $y \ge 2^{20}$. Those are hand arguments (the first two also passed the Monte Carlo falsifier, which is a guide).

Credits. Gaussian domination: Frohlich, Simon and Spencer; row 1949 for the plaquette form. Reflection positivity for lattice gauge fields: Osterwalder and Seiler. Theorem SD and the first-moment route: row 1962. The consumer and the release: Ethan Sussman and Levent Alpoge (with Claude and Codex as authors of their text), on Balaban's method. Nothing from Dimock's papers is used here.

RESULT: KILL, kind K3, for the target at $Y \le 100$: no lemma proved at any coupling $\le 100$. Style that fails: first-moment (Schwinger-Dyson) closure with reflection signs and Gaussian-domination remainders; failing step: the neighbour difference $c_2 - r$ is free in $[-a, a]$ and the cubic remainder is bounded only by $149/\beta$ where $0.03/\beta$ accuracy is needed at $\beta = 100$ (arithmetic KERNEL F4a-F4c). PROVED on the way (author only, hand proofs, arithmetic KERNEL): exact Identity CL, and Lemma L1, $0.4393 \le \beta E[q_p] \le 1.683$ and $0.8786 \le \beta E|v_p|^2 \le 3.364$ for every $\beta \ge 2^{20}$ on every even torus with periods at least 4; not sharp, group-blind, moves no endpoint. First unproved step: (S0), $|\beta E|v_p|^2 - 3/2| \le \kappa/\beta$ at an explicit $Y$, equivalently (EQ-1) $|c_2 - r| \le \kappa_1\beta^{-2}$ with (NL-2). Yardstick: no change.
