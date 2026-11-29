# gap-bgsd-reconcile-opus (FINISH row 1851)

Checker: Claude Opus 5.5 (this file). Branch claude/ym4d-hard-route, pulled at 79c00697b.

## Plan

1. Read row 1834 (gap-band-tool-neon.md, Link 3, Theorem BG-FM-ID) to fix what BG-SD-FLOW needs.
2. Read row 1835 (gap-bgsd-sdp-astra62.md) in full. List its claims. Quote the KL-WALL bypass claim.
3. Read row 1845 Step 4 (gap-crux-carbon.md, Theorems 4.1, 4.2) and check 1848.
4. Task (a): decide contradiction or different quantities, with exact quotes.
5. Task (b): check row 1835 line by line. Re-run its scripts with python3 -I in a new directory under /private/tmp/claude-501/. Recompute stiff widths if feasible.
6. Task (c): read SMALL-ALPHA (gap-o1step-neon.md section 5) and decide if the s = beta/32 pass is useful.
7. Task (d): verdict on BG-SD-FLOW and the one deciding statement.

## Progress

- Read in full: row 1835 note (294 lines); row 1834 Link 3 (lines 125-140), Theorem 2 BG-FM-ID (250-276) and kill points (322-340); row 1845 Step 4 (154-198) and summary 8.1 item 2; check 1848 Step 4 section; row 1783 section 2 and section 5; check 1786 item 3.
- Row 1835 work directory found intact. I copied it to a new directory under /private/tmp/claude-501/ (bgsd-reconcile-1851/src). My own arithmetic script is in a separate directory (bgsd-reconcile-1851/mine/recompute.py). All runs use python3 -I -B. Nothing ran inside the clone.
- Done: short_certificate.py and the three soft duals (dual_check.py). My own recompute of every width in the 1835 tables from its endpoints.
- Done (one at a time): exact.py nested check, tiny_check.py, ten_check.py, superten_check.py at beta = 8, 4 (cached model) and beta = 2 (rebuilt from source words). All exit 0, no failed block. Results are in (b).

Labels: PROVED (complete proof here or re-derived by me), CITED (checked result on file, with row), ARGUED (inference or computation short of a proof or of a Lean check), GUESSED (no derivation), UNVERIFIED (I did not check it).

## (a) Do rows 1835 and 1845 contradict each other?

Decision: no. They speak about different quantities and different relaxation classes. On the quantity that the engine needs, they agree. ARGUED (reading of the quoted text), with the identity check below PROVED.

Exact statements.

- Row 1835, RESULT: "BG-FM-ID bypasses KL-WALL for fixed-angle torque. The calibrated bulk step remains open."
- Row 1835, line 130: "At fixed nonzero angle and fixed $R$, the integrand is one marked path mean in each background orbit." Same paragraph: "For the coupling at zero angle one must take $4\mathcal J'_R(0)$, or give a uniform error when replacing that derivative by a finite-angle difference." It adds that a pointwise torque interval of half-width $e$ gives an error up to $8e/|\theta_1|$ in the curvature.
- Row 1835, ladder (line 292): "The direct first moment removes the specific KL inverse-moment problem for a fixed angle and fixed period. The bulk S2k identification still requires small momentum and control of the zero mode."
- Row 1845, line 55: "proving that `BG-SD-FLOW` does **not** bypass `KL-WALL`: for any finite-range RP + sum-rule class with slack $\Delta S(R_0) > 0$, the relaxation width grows as $\ge \frac{8 s^2 \Delta S(R_0)}{\pi^4} R^2$".
- Row 1845, Theorem 4.1(3): the width is that of $\beta'_{\rm obs}(s;R)$, the zero-angle curvature, over the class $\mathcal M_{R_0}$ (finite-range RP plus sum rule; no loop equations).
- Row 1845, Theorem 4.2(2)-(3): the Schur complement is positive "for every matrix $L$ for all sufficiently small $|\theta| < \theta_*(L)$", on a bounded cluster $\Omega$ of diameter below $M'$. Item (3) also says that at finite $\theta$ "Cauchy–Schwarz against $N^{(0)}$ bounds" the odd moment (0.571 at $\beta = 2$).

What differs.

| | Row 1835 bypass claim | Row 1845 Thm 4.1(3) | Row 1845 Thm 4.2 |
|---|---|---|---|
| Quantity | torque $\mathcal J_R(\theta)$ at one fixed $\theta \ne 0$ | curvature $\beta'_{\rm obs}(s;R)$ at $\theta = 0$, and $R \to \infty$ | $O(\theta)$ odd moments as $\theta \to 0$ |
| Class | SD + Gram + RP, finite box | finite-range RP + sum rule, no SD | Gram + RP on a bounded cluster |
| Background, pin | triangle wave, straight two-link pin | same triangle wave, straight path | any observables |

- Background and pin are the same in both rows. Row 1835 uses $V_{z,2} = \exp(\theta h_z T)$ with $h_z = \tilde\psi_R/2$ and $T = i\sigma_3$. This is the $V^{(R)}(\theta)$ of row 1834 Theorem 2. I computed $h = (-1/4, 1/4)$ at $R = 1$ and $h = (-1/2, 0, 1/2, 0)$ at $R = 2$, with mean squares $1/16$ and $1/8$. PROVED. So the "straight pin versus triangle wave" reading is not the difference.
- The curvature is the same object in both rows. Carbon 4.1(2) at $R = 1$ gives $\beta'_{\rm obs} = D(0)/4 + (D(\pi) - D(0))/4 = D(\pi)/4$. At $R = 2$ it gives $D(\pi/2)/2$. Row 1835 has $b_R = D(q)/w(q)$ with $w = 4, 2$. These agree. PROVED (my substitution).
- The fixed-angle torque is a bounded path mean, and both rows say so. Carbon 4.2(3) gives a finite-$\theta$ bound itself. So the 1835 RESULT phrase is true, but only for the torque at one angle, one period and finite volume. It is not a bypass for the coupling $y'$ that Link 3 outputs.
- On the coupling, the rows agree. Row 1835 measured the zero-angle curvature directly (flat system) and at $t = \tan(\theta/8) = 2^{-24}$ (joint flat and tilted system). The width floors stay above 0.064 at $s = \beta$ (part (b)). Its frozen-slice test shows where the freedom lives: with all 7,972 connected coordinates fixed, the 484 free coordinates are disconnected path moments. Since $r = D(\pi)/s = u - s\widehat C(\pi)$, the slack is in the staggered two-pin structure function $\widehat C(\pi)$. ARGUED. This is a finite slack at $R = 1$, not the unbounded inverse moment of KL-WALL. At $R = 2$ the literal $4/s$ subtraction makes the positive-branch range unbounded (row 1835, line 240). That is the impedance pole of Carbon 4.1(3).

Small corrections to each row (not contradictions).

- Row 1835 RESULT: HOLDS AFTER CORRECTION of scope. Add "at fixed angle, fixed $R$ and finite volume; the zero-angle coupling is not covered." The body already says this.
- Row 1845 line 55 ("proving that BG-SD-FLOW does not bypass KL-WALL"): the proof covers the class $\mathcal M_{R_0}$ without loop equations. For BG-SD-FLOW it is ARGUED. Check 1848 says the same. Note: Carbon finds the pole already at $R = 1$ in its Gaussian $\mathcal M_0$ benchmark at $L_c = 4$. Row 1835's SD system at $L_c = 2$, $s = \beta$ keeps $r \le 0.652, 0.701, 0.725$ at $\beta = 2, 4, 8$, all below 1, at $R = 1$ (rational duals, line 238). So the loop equations do add a real constraint at $R = 1$. Different class and $L_c$; no conflict.
- Row 1845 Theorem 4.2(3), "zero positivity or norm bounds": true for Gram and RP blocks on a bounded cluster. Other bounds on $O(\theta)$ odd moments exist. (i) Finite-volume continuity: $|\tfrac{d}{d\theta}E_\theta X| = |{\rm Cov}(X, H')| \le N M_1$ for $|X| \le 1$ (row 1835 line 151; I checked ${\rm Cov} \le \sqrt{{\rm Var}X\,{\rm Var}H'}$). (ii) The global angular bound $|\mathcal J_R| \le M|\theta|\sqrt{a/(s+a)}$ (row 1835 line 134; checked in (b)). (iii) The response $\tfrac{d}{d\theta}E_\theta B|_0 = {\rm Cov}_0(B, H'(0))$, with $H'(0) = s\sum_z h_z v_z$, is a flat moment of the $\tau_1$-even product $BH'(0)$. A global flat system that contains $H'(0)$ constrains it. PROVED (one line). So 4.2(3) holds as stated only for local-cluster systems. Row 1835's flat system is global (two-pin covariances at every displacement, Fourier positivity), so 4.2 does not apply to it directly. Row 1835's computation is the evidence for that class.

## (b) Row 1835, claim by claim

Replays use row 1835's own checkers and data, copied to a new directory. A replay is the same data path as the original. It is not an independent check. Where I re-derived a step by hand or with my own script, I say so.

1. First moment and curvature, $\mathcal J_R = (s/N_c)\sum_z h_z E_\theta[u_z\sin(h_z\theta) - v_z\cos(h_z\theta)]$ and $b_R = 4[s\overline{h^2}Eu_0 - (s^2/N_c)E_0(\sum_z h_z v_z)^2]$. HOLDS. PROVED: I re-derived both from $c(e^{-\theta hT}W) = \cos(\theta h)u + \sin(\theta h)v$.
2. Single modes $q = \pi, \pi/2$; $b_R = D(q)/w(q)$, $w = 4, 2$. HOLDS. PROVED (my computation of $h_z$ and of the Fourier sums).
3. Subtracted couplings $y' = sr/[16(1-r)]$ at $R = 1$ and $y' = sr/[8(1-2r)]$ at $R = 2$, from $4y' = b/(1 - 4b/s)$ and $r = D/s$. HOLDS. PROVED.
4. Hand cap $D(\pi) \le s(d-1)\beta/[s + (d-1)\beta]$, hence $\Delta y \ge \beta/16$ for every $s > 0$ in 4D. HOLDS. PROVED: I re-derived the finite-angle Jensen route (line 114). Rotate the first and last link of each active path by $\lambda h_z\theta/2$; the pin feels $(1-\lambda)h_z\theta$; each of the $4(d-1)$ moved plaquettes feels $\lambda h_z\theta/2$ and contains one moved link; sine terms vanish at $\theta = 0$ by colour symmetry. Minimizing over $\lambda$ gives the cap. The algebra $\beta/4 - y'(a/(s+a)) = \beta/16$, $a = 3\beta$, checks exactly at $s = \beta, \beta/32, 1$. The argument uses no group-specific fact beyond colour symmetry, so it also holds for 4D U(1). I did not re-derive the Gram-block route (line 108); it gives the same cap. Consequence: the straight-pin $R = 1$ observable certifies a decrement of at least $\beta/16 \ge 0.125$ for 4D U(1) at $\beta \ge 2$. Row 1834's Link 3 test 2 ("4D compact U(1) twin: PASSES") therefore FAILS for the straight pin.
5. Tree ratio $\beta'_{\rm eff,tree}/\beta = 15/28$ at $R = 1$, independent of $s$. The arithmetic $G(4) = 7/15$ and $1/\beta'_{\rm eff} = 28/(15\beta)$ HOLDS. The formula for $G$ is CITED (row 1754), not rechecked. So row 1834 Theorem 2(4) (tree ratio 1) does not hold for the straight pin at $q = \pi$. Row 1835 line 126 gives the cause (transverse aliases). ARGUED. Remark: the tree value of $\Delta y$ at $\beta = 2$ is $13/56 = 0.232$. The SDP lower end 0.2667 lies above it. This is not a contradiction; the tree is a weak-coupling value.
6. Stiff widths, first table ($s = \beta$, cutoffs 8, 12, 16). The outer widths 0.2333, 0.5837, 1.3163 and the enclosure lower ends 0.2667, 0.4163, 0.6837 follow from the three cutoff-16 dual bounds on $D(\pi)$. HOLDS (my script). Replay of `exact.py 16 2 --full8 --all-sd --r 0 0.617 --check`: both points pass 1,295 equalities and 200/200 PSD blocks, 2,186 pivots, no bad block. Witness digest b55c71b8... matches line 284. HOLDS (replay).
7. Strongest-system widths 515/3762, 455/1602, 1750/3069 (= 0.1369, 0.2840, 0.5702). HOLDS: my script recomputes each exactly from the endpoints $r$ in the table at line 226. Replay of `superten_check.py`: at $\beta = 8$ ($r = 1/100, 107/200$) and $\beta = 4$ ($r = 1/10, 111/200$), every point passes 50,740 equalities and 394 PSD blocks in 328,493 coordinates, and the embedded perimeter-ten check. The $\beta = 8$, $107/200$ digest 31b39d9c... matches line 285. HOLDS (replay). $\beta = 2$ with the source rebuild: see item 15.
8. Other widths: 49/396, 49/198, 49/99; 2425/19998; 125/1188; 5/36; 1/6; 40/99; $s = 1$ separation 4325/63936 = 0.0676. All HOLD (my script). `ten_check.py` at $\beta = 2$ ($r = 1/100, 99/200$): 1,475 equalities, 206 base and 132 extra blocks pass. HOLDS (replay). `tiny_check.py` ($t = 2^{-24}$, $R = 1$, $\beta = 2$, $r = 1/2$): 92 equalities, 17 blocks pass, 177 even and 259 odd moments. HOLDS (replay). The joint, slice, trace and control runs were not replayed. UNVERIFIED.
9. Soft star bound $nu = s\sum_j V(W, P_j)$, $V \le 1 - u^2$, so $nu \le 2ds(1-u^2)$ and $r \le u$. HOLDS. PROVED: I re-derived the coarse-site Ward identity (Laplacian $-3c(W)$; gradient terms give the vector dot products), $V_j \le E|w|^2 = 1 - E c(W)^2 \le 1 - u^2$, and $r = u - s\widehat C(\pi) \le u$ from $\widehat C \ge 0$.
10. Short certificate $r \le U = 8s/3$. HOLDS. PROVED: the identity $U - r = (s/3)\sum_j(1 - V_j) + s\widehat C + (s\sum_j V_j - 3u)/3$ checks by hand, and `short_certificate.py` prints widths 1/1280, 1/256, 1/32. Note: items 9 and 10 use only coarse-site gauge invariance, translation invariance and the box. They hold for every such fine action at every $\beta$.
11. Soft rational duals at $R = 1$. `dual_check.py` gives $D(\pi) \le 317370215572411/167772160000000000$, $588439224819413/41943040000000000$, $14165416128888981/167772160000000000$ with 16, 16, 19 cuts. The last digest 146cec77... matches line 283. My script turns these into the exact width bounds of line 62. HOLDS (replay plus my arithmetic).
12. Soft $R = 2$ widths and the three control tables. UNVERIFIED (not replayed).
13. Angular bound $|\mathcal J_R| \le M|\theta|\sqrt{a/(s+a)}$. HOLDS. PROVED: $f'' \le M = s\overline{h^2}$ (variance subtracted, $|c| \le 1$), $f \ge 0$ (row 1834 Theorem 2(2), CITED), so $|f'|^2 \le 2Mf$; with the cap of item 4 this gives the bound.
14. Finite-box derivative error $|4\mathcal J_R/\theta - b_R| \le \tfrac23 B_4\theta^2$. The structure is standard. ARGUED; the cumulant constant 7 and the quoted numbers were not rechecked (UNVERIFIED).
15. Source rebuild at $\beta = 2$ (`BG1835_REBUILD=1 superten_check.py`, $r = 1/100, 21/40$): both points pass 50,740 equalities and 394 PSD blocks in 328,493 coordinates after regenerating the system from its source words (7.5 minutes, peak memory about 870 MB). HOLDS (replay).
16. "BG-FM-ID bypasses KL-WALL for fixed-angle torque." HOLDS AFTER CORRECTION of scope, as in (a).
17. Trusted base. No Lean kernel check. Row 1835 says so and labels its computations ARGUED. I agree with that label. I did not build an independent SDP: a second implementation of a 50,740-equation system is outside this row. The only independent inputs here are my own arithmetic (all widths from endpoints and duals) and the hand bounds in items 4, 9, 10, 13. These bound the width from above at soft $s$ and locate $\Delta y \in [\beta/16, \beta/4]$ at every $s$. They do not decide the stiff SDP width.

## (c) Is the soft pass at $s = \beta/32$ useful?

No. ARGUED, from PROVED parts.

- Same parameter. Row 1835's pin weight is $\exp(s\,c(V^{-1}W))$ with $c = {\rm tr}/2 = {\rm Re}$. SMALL-ALPHA's kernel is $\exp(\kappa_H{\rm Re}(V^*W))$ with $\kappa_H = 4\alpha_0 y = \alpha_0\beta$. So $s = \kappa_H$, and $s = \beta/32$ is $\alpha_0 = 1/32 < 3/20$, with $\kappa_H = 1/16, 1/8, 1/4$ at $\beta = 2, 4, 8$. All are below 1/2. PROVED (identification).
- SMALL-ALPHA (row 1783 section 5, check 1786 item 3 HOLDS AFTER CORRECTION of a citation) is stated for $L_c = 4$. Its proof uses the coarse lattice (degree 8), coarse gauge covariance of straight paths, and formula (5.3) for any compact fine action. None of these depends on $L_c$. So it applies at $L_c = 2$ and $q = \pi$ (the coarse side is 4). ARGUED (I read the proof; no step uses $L_c$). It gives $|Y_{\Phi'}(q)| \le 1/37632, 1/3456, 1/192$ for every gauge-invariant fine action.
- Row 1835's own soft bounds use the same mechanism, coarse-site gauge rotation. Items 9 and 10 of (b) give $r \le 8s/3$ and width at most $s/16$ for every gauge- and translation-invariant fine action in 4D SU(2), and $s/4$ in the controls. PROVED. They use no Wilson data at all. So the pass holds equally at $\beta = 0$, for U(1), in 5D and for K7. Row 1835 says so too (line 52: "It does not locate a Wilson decrement of magnitude 0.064").
- What the pass locates is a collapse. The soft enclosures are $[0.499878, 1/2]$, $[0.999012, 1]$, $[1.992031, 2]$: $y' \approx 0$, the step removes almost the whole coupling. This is the one-step loss that SMALL-ALPHA uses to refute O1-STEP ($|Y| < y - 1/2$). A band engine needs $y' \approx y - \delta_{\min}$ with $y'$ still in the band, and it must read the group. The soft pass gives neither. PROVED for the group-blindness; ARGUED for "not useful".
- The soft $R = 2$ misses in U(1) ($\beta = 4, 8$) and 5D ($\beta = 8$) are not a group-reading signal. They come from duals that loosen near the $R = 2$ pole $D = s/2$, and the hand bounds still force $y' \approx 0$ in every model. ARGUED; the numbers are UNVERIFIED (not replayed).
- Between soft and stiff, the tested fixed $s = 1$ point already misses: witnesses at $r = 1/1000, 13/25$ give width $4325/63936 = 0.0676 > 0.064$ at all three couplings (line 54; arithmetic HOLDS, feasibility UNVERIFIED). So no tested $s$ gives a narrow, non-collapsed interval.

## (d) Verdict on BG-SD-FLOW as a band engine

Dead for the straight pin, at every $s$ and both profiles. Undecided for a calibrated averaged block, which is not yet defined. ARGUED, resting on these parts:

1. Group-blind decrement (PROVED, (b) item 4): with the straight pin at $R = 1$, $\Delta y \ge \beta/16$ for every $s > 0$ in 4D, for SU(2) and for U(1). Any SDP for this observable certifies a decrement for the U(1) twin in its Coulomb phase. This fails row 1834's own twin filter, whatever the SDP width.
2. Miscalibrated subtraction: tree ratio 15/28, not 1, at $R = 1$ (CITED row 1754, arithmetic checked). At $R = 2$ the literal $4/s$ subtraction has a pole inside the SDP range at $s = \beta$ (row 1835, ARGUED computation), and it is wrong in the bulk even for the identity block (row 1835 line 161, CITED, not re-derived).
3. Stiff width (ARGUED computation; endpoints replayed at $\beta = 2, 4, 8$): at $s = \beta$ the strongest tested system has width at least 0.1369, 0.2840, 0.5702. The freedom is in disconnected two-pin moments, $\widehat C(\pi)$. Finite truncations need not exhaust the hierarchy, so this is a statement about the tested systems only.
4. Soft regime (PROVED action-blind, (c)): narrow width, but a collapse that holds for every action.
5. KL-WALL: the fixed-angle bypass is real but does not reach the coupling ((a)). Row 1845 Theorem 4.2 (PROVED, local systems) and row 1835's small-angle solves (ARGUED) agree that the $O(\theta)$ response is not pinned by the tested positivity data.

The one statement that would decide it: for a specified group-valued averaged dyadic block whose impedance-subtracted tree coupling at the tested mode equals $\beta$, some finite SD + RP truncation encloses $\Delta y$ in an interval of width below 0.064 inside $[0.032, y/2]$ at $\beta = 2, 4, 8$, while the same truncation's interval for 4D U(1) at $\beta = 4, 8$ contains 0. (The bracket $[0.032, y/2]$ is my choice to exclude collapse; GUESSED as a threshold.) If such a block cannot be defined with $z(s)$ normalization (row 1835 line 163), the engine is dead.

RESULT: No contradiction: row 1835's KL-WALL bypass is for the fixed-angle torque only, while row 1845 treats the zero-angle curvature and O(theta) response, where both rows agree the relaxation is wide; row 1835 HOLDS (stiff widths 515/3762, 455/1602, 1750/3069 recomputed exactly, endpoints replayed at beta = 2, 4, 8; RESULT phrase holds after a scope correction); the soft pass at s = beta/32 is useless (PROVED action-blind: r <= 8s/3 for every gauge-invariant action, same mechanism as SMALL-ALPHA, it locates a collapse y' ~ 0); BG-SD-FLOW is dead for the straight pin at every s (PROVED: Delta y >= beta/16 also for 4D U(1), so it fails the twin filter) and undecided only for a calibrated averaged block, decided by a finite SD + RP enclosure of Delta y of width < 0.064 inside [0.032, y/2] at beta = 2, 4, 8 whose 4D U(1) interval at beta = 4, 8 contains 0.
