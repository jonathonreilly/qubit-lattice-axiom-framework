# Referee 5: report on T1–T4 (build.md, §§609–659)

Date: 23 December 2026. Line numbers are those of `record/ym4d-fresh-attack-astra63/build.md`.
Lean paths are relative to `_releases/OpenAI-YM-20261104/lean/YM/`; `I/` means `Integration/`.
Nothing was compiled.

Notation of the note: d = dim G, 𝓛 = 2 + log B, B = level-zero inverse coupling of the starting value, N = number of later
refinement steps, s = side of the reference cube X in level-zero units, d_N = fine sites per level-zero unit, S = s d_N,
v = number of level-zero sites of a box D, m = its longest side, M = Tr (T/λ₁)^t the normalized heat count.

## 1. Verdict

**I found no step that fails.** Given the statements quoted from the Lean release, T1 (in the weak form you need and in the
strong form (2366)), T2, T3 and T4 follow. I went through the argument line by line twice, and two more times through the
sections that carry the weight (127, 128, 609–613, 618–646, 653–659). I re-derived the main estimates and tested the leading
coefficients numerically.

Three qualifications belong to the verdict.

1. **Eight lemmas use more of the Lean construction than the quoted statements say** (1072, 1075, 1083, 1086, 1087, 1094,
   1103, 1126; list in 3.2). By your rule that is a finding. In each case I followed the cited Lean files, or the note's own
   proof of the quoted statement, and the stronger use is justified. This is a check by reading. No Lean replay exists.
   T4 depends on this most, because Lemmas 1072 and 1103 reopen existence proofs inside the release.
2. **T2 and T3 need less than the note proves.** They need T1 only up to a factor B^C, and they need the heat counts only
   up to a power of B. Crude volume bounds would do in place of §609, and the zero-mode integral with the sharp constant of
   T1 (Lemmas 1106, 1107, 1109–1111 and the strong form of Theorem 1112) is not needed. From §§642, 643 T2 takes only
   (2351), the definition of b_* in (2355) and the covering argument of Lemma 1108, here without zero modes (3.4).
3. **Scope.** T3 is a gap for two compact circles of length 2S, that is 2s/d_h in the units of the base family. This length
   tends to zero along the starting levels h of T4. The result says nothing about large compact lengths, and the note says
   the same (end of §659).

First step that does not follow: none found.

## 2. Table of verdicts

HOLDS means that I went through the argument myself. "Lean reading" marks entries that also rest on my reading of Lean files.
"Not used" means not used for T1 (weak form), T2, T3 or T4.

### 2.1 Tools from earlier sections

| Statement | Line | Verdict | Remark |
|---|---|---|---|
| Lemma 70, (243) | 3750 | HOLDS | re-derived for products of balls |
| Lemmas 172, 173, (491), (492) | 8050 | HOLDS | |
| Lemmas 181, 182, Theorem 183, (504) | 8279, 8291, 8329 | HOLDS | proofs read because Lemma 1083 reuses them |
| Theorem 184, (506)–(508) | 8372 | HOLDS | |
| Lemmas 205–208, (535)–(539) | 8916–8970 | HOLDS | 205 allows any set of blocks and pins, as Lemma 1094 needs |
| (541), (542) | 9008, 9025 | HOLDS | the argument is reused for (2325) |
| Theorems 313, 316, Lemma 314, Cor. 317, (735)–(745) | 11999–12190 | HOLDS | re-derived; this is the main tool |
| Lemma 319 with pins and tags | 12219 | HOLDS | |
| Lemma 323, (509) | 12287 | HOLDS | Lean reading; valid at every level |
| Lemmas 410–413, Theorem 414, (901) | 14795–14882 | given | read; Lemma 1104 uses them as stated |
| Lemma 451, (967) | 15912 | HOLDS | re-derived |

### 2.2 §§609–639

| Statement | Line | Verdict | Remark |
|---|---|---|---|
| Lemma 1067, both parts | 35271 | HOLDS | for T2, T3 a crude bound would do |
| Lemma 1068, both estimates | 35304 | HOLDS | for T2, T3 a crude bound would do |
| Lemma 1069, (2272), (2273) | 35353 | HOLDS | re-derived |
| distance fact C√δ | 35401 | HOLDS | the induction on centralizers is complete |
| Theorem 1070, (2276), (2277) | 35410 | HOLDS | (2276), (2277) are used later, (2275) is not |
| Theorem 1071 | 35462 | HOLDS | not used |
| Lemma 1072 | 35490 | HOLDS | Lean reading, 3.2 |
| Lemma 1073, Theorem 1074 | 35522, 35531 | HOLDS | not used |
| Lemma 1075 | 35551 | HOLDS | Lean reading, 3.2 |
| Theorem 1076 | 35557 | HOLDS | not used |
| Lemma 1077 | 35595 | NOT CHECKED | read only; uniformity of Theorems 201, 210 not followed; not used |
| Theorem 1078 (conditional) | 35640 | HOLDS | given Lemma 1077 and Propositions 32, 452; not used |
| Lemmas 1079, 1080 | 35690, 35719 | HOLDS | re-derived |
| Lemmas 1081, 1082 | 35741, 35776 | HOLDS | re-derived |
| Lemma 1083 | 35848 | HOLDS | small-level version of (504) re-derived, 3.2 |
| Theorem 1084 | 35872 | HOLDS | |
| Lemma 1085 | 35897 | HOLDS | re-derived; needed only for the sharp (2323) |
| Lemma 1086 | 35934 | HOLDS | Lean reading, 3.2 |
| Lemma 1087 | 35962 | HOLDS | score identity (2313) re-derived |
| Lemmas 1088, 1089 | 36020, 36065 | HOLDS | re-derived |
| Lemmas 1090, 1091 | 36091, 36099 | HOLDS | |
| Theorems 1092, 1093 | 36128, 36154 | HOLDS | at most four lengthenings |
| (2325) | 36179 | HOLDS | needs only M ≤ B^C on sides in [A, 2A] |
| Lemma 1094 | 36200 | HOLDS | re-derived, 3.1 point 2 |
| Lemma 1095 | 36236 | HOLDS | re-derived |
| Lemmas 1096, 1097 | 36282, 36303 | HOLDS | re-derived |
| Lemma 1098 | 36313 | HOLDS | re-derived; key step |
| Corollary 1099 | 36335 | HOLDS | |
| Lemma 1100, Corollary 1101 | 36351, 36394 | HOLDS | (2339) is the weak form of T1 |
| Theorem 1102 | 36403 | HOLDS | constant π²d/45 recomputed; not used |
| Lemma 1103 | 36452 | HOLDS | Lean reading, 3.2 |
| Lemma 1104 | 36469 | HOLDS | re-derived from (901) and Theorem 414 |
| Theorem 1105, (2344) | 36495 | HOLDS | not used |

### 2.3 §§640–652

| Statement | Line | Verdict | Remark |
|---|---|---|---|
| Lemma 1106 | 36533 | HOLDS | log divergence for su(2) also seen numerically |
| Lemma 1107, (2349), (2350) | 36560 | HOLDS | numerical check |
| Lemma 1108 | 36610 | HOLDS | (2353) checked numerically; the covering argument is reused in Lemma 1125 |
| Lemmas 1109, 1110 | 36658, 36739 | HOLDS | constants recomputed, two independent routes |
| Lemma 1111, (2365) | 36790 | HOLDS | |
| **Theorem 1112, (2366) (T1)** | 36811 | **HOLDS** | strong form, d = 3 included |
| Lemma 1113, (2367) | 36825 | HOLDS | re-derived; used for the twists |
| Lemma 1114, Theorem 1115 | 36864, 36892 | HOLDS | (2369) checked numerically; not used |
| Lemmas 1116, 1117, Theorem 1118 | 36918–36949 | HOLDS | gone through once, less closely than the rest; not used |
| Lemma 1119 – Proposition 1122 | 36993–37084 | NOT CHECKED | rest on §§237, 253, 468–482; not used |

### 2.4 §§653–659

| Statement | Line | Verdict | Remark |
|---|---|---|---|
| Lemma 1123 | 37125 | HOLDS | |
| Lemma 1124 | 37142 | HOLDS | (2387) checked numerically |
| Lemma 1125, (2389) | 37188 | HOLDS | checked by a second derivation and by an actual integral |
| Lemma 1126 | 37234 | HOLDS | Lean reading, 3.2 |
| Lemma 1127, (2391), (2392) | 37252 | HOLDS | re-derived |
| **Lemma 1128, (2393) (T2)** | 37281 | **HOLDS** | |
| **Lemma 1129, (2396) (T3)** | 37324 | **HOLDS** | |
| **Theorem 1130 (T3)** | 37344 | **HOLDS** | (2399) and the induction re-derived |

T4 is the group Lemma 1072, Lemma 1103, Lemma 1104: HOLDS, with qualification 1 above.

## 3. Details

### 3.1 The seven points of the brief

**1. Uniformity and order of choices.** The order is consistent.

- Group, kernel, first stage j₀ and all stage data (delays, block lengths, clips, widths) come first.
- Then the aspect exponent M, then the exponent C_M of the doubling argument (depends on M only), then H₀, then the locality
  exponents K₁, K (depend on H₀), then P, P′, and last B large.
- C_M does not depend on the local rule. This matters, because the rule is built after H₀. It is true: the constants in (742)
  are absolute, and the only input is log M ≤ C𝓛^{1+3M} from (2325).
- For T3: μ, then R₀, then K = 2R₀, then B.
- For T4: the data of stage j₀+v and P_v, then U_v, then the waits at the finitely many levels h of the stretch (2343).
- N never enters a constant. It enters through sums over levels with errors exp(−c b_i³) and b_i ≥ B + c i.
- The allowed shift |u| ≤ c₀B of the bare coupling covers what Lemma 1104 needs, namely o(B).

**2. The log likelihood of the whole refinement (§§631, 632).**

- (2330) is an exact identity. The forward law has density e^{−𝒜}/Z · ∏ k_i relative to Haar measures and tag probabilities;
  the proposed reverse law has density e^{−F*}/Z* · ∏ q_i relative to the same base. Both are positive almost everywhere.
- Number of cells times error per cell. For i ≤ m_B the number is polynomial in B and the error is exp(−𝓛^{H₀+3}).
  For i > m_B the number is at most C(s d_i)⁴ = exp(O(b_i)) and the error is exp(−c b_i³). The sum is below exp(−𝓛^{H₀+2}).
- From total variation τ to the log likelihood: P(|log dP/dQ| > h) ≤ 4τ/h for 0 < h < 1. I checked both signs.
- Atypical readings cost nothing extra. The estimate is a mean over readings, and no term of S_D needs a bound on its size,
  because Theorem 316 transfers probabilities, not moments.
- From the cube to other boxes, forward direction: Theorem 316, one side at a time. The new failure probability is at most
  C M^C (old^θ + e^{−θt}). After O(log 𝓛) doublings the exponents are still at least c𝓛^{−C_M}, which H₀ and P absorb.
- From the cube to other boxes, trial direction: Lemma 1098 changes one input at a time. The difference of the *whole* sum is
  then a function on one patch that embeds in the cube. So a failure is paid once, not once per level.
- For Jensen's inequality each of the 16 s⁴ shifted and reflected schemes has its own normalized reverse law and the same value
  E e^{−S} = Z*/Z. Only the average needs to concentrate.

**3. Twisted boxes (§§656–658).**

- The deck rule (2384) is a central site gauge on any lift. The tags of a frame and of a predictor, the predicted bonds and the
  noise densities are covariant under it with the seeds kept fixed. I checked this in `RG/Patch.lean` and `RG/Block.lean`,
  including the fallback branches.
- The reverse densities q_i can be averaged over the finite group of central gauges without changing the law on the cube.
  So the local density ratio is the same function on every lift.
- The lower bound (2391) uses no information about the twisted law. It uses only the trial law of Lemma 1125, its lift to the
  ordinary cover of degree (2n)⁴, the replacement argument there, and Z/Z* ≥ E_Q[e^S; good event].
- The seeds of a repeated reverse draw are not independent across lifts. Lemma 1126 claims independence only on patches that
  contain at most one lift of each cell, and only this is used.
- There is no circle in the logic. (2391) gives (2392) with the untwisted upper bound. (2392) is used only for the second twist.
  The first twist uses (2325) on the untwisted section.

**4. Leading coefficient (§655).** Correct. See 3.3 (a) and 3.5.

- n² flat orbits (n values each of a₀ and a₃; the pair (a₁,a₂) is unique up to conjugation), stabilizer of order n, so a factor n.
- No zero mode: every character in (2387) is nontrivial, so D_A has no kernel and there is no harmonic field.
- The dimension of the normal space is 3dv, so the power of the coupling is (2π/β)^{3dv/2}. No extra power of B or v appears.
- The remainder does not involve N, because Z* is an integral over level-zero fields only.

**5. Large fields.** No region is left out.

- In Z* the direct term makes fields outside the healthy set cost at least cBτ².
- In the actual law of the cube, flags, clipped terms and the signed gas have probability below exp(−𝓛^k) for every k.
- On other boxes large fields are not discarded. They sit inside the exact identity (2328) and are controlled by the
  transferred probabilities.
- For d = 3 the noncentral axial region is treated separately (Lemma 1109). It is smaller by (1 + log m)/log B only, which is
  enough for o(1).

**6. Second twist.** The bound is uniform in N.

- Suppose Z(z,w′) ≥ κ Z(z,1) along a sequence. Then the two-arc argument, with short circle 32s and k₀/32 ≥ 2, transfers the
  concentration of T_D to the doubly twisted law at the cost of a factor κ^{−C}B^C.
- (2394) then gives log Z(z,w′) ≤ c_X v − cB/m⁴ + o(1). This contradicts the first line of (2393), because B/m⁴ is larger than
  v(1 + log B). N enters only through c_X v, which cancels.
- The absence of flat fields is used only at level zero (η ≥ c/m²).

**7. Section 659.**

- The factor n of (2393) cancels exactly against the 1/n of the projector, so the error in log Z^inv is o(1).
- The sum in (2396) has true size √R e^{−πR/n} at fixed K/R. This lies between the stated bounds c e^{−πR/n} and C R e^{−πR/n}.
- (2396) is used at one value only: R = R₀ (a multiple of 32, at least 64) and K = 2R₀. The o(1) is made small after R₀ is fixed.
- All other lengths and times, with no divisibility, come from (2399) and from raising eigenvalue ratios to higher powers.
  Theorem 1130 follows; see 3.3 (g).

### 3.2 Where the note uses more than the quoted Lean statements

| Where | What is used beyond the quoted statement | What I checked |
|---|---|---|
| Lemma 1072 | arbitrary first stage; every large B; minimum length zero; shortest period 4(M_B+1) with M_B polylogarithmic | The first stage enters only through `Draft.cut : 4 ≤ first` (`I/WilsonThermometerWeakMatrixClock` L64–68). `Bar` (`Price/Intent` L123–127) asks for lower bounds and a tail condition only. `minLength` stays 0 through all witnesses named in the note. In `Wait.engine` (`…/Pane/Divisors` L41, L61–70) the minimum period enters only as the maximum of the bills of the first plateau; `bill(j₀,x) ≤ M_B e^x` replaces it. |
| Lemma 1075 | uniform constants in (506) and (524) for every program, at all steps | `MSbar/Alto/Suez`, `MSbar/Ballet/Wild`, `I/WilsonReportingAbsoluteInletForecastCanonical`: stage and order conditions (6 and 10) are met by j₀ ≥ 12, the other thresholds concern only log b. On the first plateau only θ ≤ 1/4 is uniform. The proof says so and treats it. |
| Lemma 1083 | a version of (504) for the first O(log B) levels, width 𝓛^{12}, error e^{−c𝓛³} | Re-derived: on the all-success event the Hessian lies between cB and CB with range 𝓛^8, so (243) gives B^C exp(−c𝓛⁴). |
| Lemma 1086 | (525), (528), (531)–(533) down to level zero, uniform in B | `I/WilsonUniformUnmarkedCourse`, `I/WilsonUniformUnmarkedFiniteStrip`, `FullVolume/Stage/Crests`, `FullVolume/Gain/Motion` (field `earn`). Margins: 0.7225 and 1.3225 against the band [3/4, 5/4]. |
| Lemma 1087 | Lemmas 205–208 from the first step, with the widths (2312) | Follows from Lemma 1083 with pins; the ratios r_{i+1}/r_i ≤ 2/3 hold through the junction. |
| Lemma 1094 | accuracy e^{−𝓛^{H₀+3}} instead of the quoted error, pins that include tags | Same proof as Lemma 1083 with range 𝓛^{2H₀+21} and width 𝓛^{4H₀+40}; the exponent is 𝓛^{2H₀+19}. |
| Lemma 1103 | auxiliary auctions with a trivial claim; block lengths prescribed by the base | `Supply` (`I/WilsonMatrixTicketLengthsClock` L13–16) is quantified over all kernels, drafts and budgets. The fields `allowed … deliver` of `Auction` (`…Lender` L30–44) can be made trivial. `blockFloor` (clock file L90–91) is fixed before `seller.select` (L120). Every odd length above a threshold is `Large`. |
| Lemma 1126 | covariance of the block kernels under central site gauges with seeds fixed | `RG/Patch`, `RG/Block`: axial paths, minimizer, fallback, frame mass, bond costs, noise. |

What would settle these points formally: a Lean replay of Lemmas 1072 and 1103. They are changes of existing existence proofs,
not new mathematics.

### 3.3 Independent derivations

**(a) Coefficient of (2389), second route.** Fix a maximal tree with no wrapping edge. This leaves 3v+1 free links. Around one of
the n² flat fields, the flat directions are the constant conjugations, a manifold G/Z_n of dimension d. With
M: ω ↦ ((1 − Ad A_e)ω)_e and H the Hessian on the free links,

    Z* ≈ n² · c_G^{3v+1} · (1/(n c_G)) · (det MᵀM)^{1/2} · (2π/β)^{3dv/2} · (pdet H)^{−1/2}.

The identity pdet H / det MᵀM = U_*² turns this into n c_G^{3v} (2π/β)^{3dv/2} U_*^{−1}, which is (2389) for W = 1. I verified the
identity to 1e−11 on seven lattices for SU(2) and SU(3). The covariant route of the note gives the same result, and
det Q_A = U_*⁴ was verified too.

**(b) Coefficient of (2359), second route.** The same tree gauge at the trivial field gives, per colour,
det(M₀ᵀM₀)/pdet H₀ = v³/(det′Δ₀)². This reproduces c_G^{3v+1} v^{d/2} (2π/β)^{3d(v−1)/2} β^{−d} (det′Δ₀)^{−d} J. Verified numerically,
as was (2353).

**(c) Weak form of T1.** (2331) and (2337) give log Z_D = c_X v + log 𝒩_D + O(log B). By (2338), (2351) and the definition of 𝒩_D,
log 𝒩_D = v b_* + O(log B) for bounded shapes. Since |Φ^mag| ≤ C(1 + log m), this is
Z_D ≤ B^C n exp((c_X + b_*)v + Φ^mag), uniformly in N. This is the bound you asked for on (64S, 2S, 2S, 64S).

**(d) Lemma 1098.** Under the reference law, a fresh copy of one Gaussian coordinate has conditional variance in [c, C] given all
others. After whitening the patch covariance, the covariance of (patch, new value) has spectrum in [c′, C′]. It differs in
Hilbert–Schmidt norm by O(1) from the covariance of (hybrid patch, independent normal value). For p > 1 near 1 the likelihood
ratio has p-th moment ∏ v_j^{−p/2}(1 − p + p/v_j)^{−1/2}, whose logarithm is O(Σ(v_j − 1)²). So probabilities transfer as
C p₀^{c}, with a constant independent of the size of the patch. The number of changes is a power of 𝓛.

**(e) Theorem 316.** I checked the identity
2[C(p,q) − b(p;u,v) − b(q;u′,v′)] = D(p,v′;q,u) + D(p,u′;q,v) + D(u,u′;v,v′), the positivity of the cross term at unequal lengths,
the interpolation in Lemma 314, and the tolerance: (4·3δ/2 + 4·6δ)/2 = 15δ.

**(f) Lemma 1113 with a twisted closing.** On two arcs of total length 2t the density relative to the 4t-circle is
(Z_{4t}/Z^{tw}_{2kt}) K_{(2k−2)t}(z,Cx)/K_{2t}(z,x), with C the unitary cut. Its second moment is
Z_{4t} Z_{(4k−4)t}/(Z^{tw}_{2kt})² ≤ M²/(normalized twisted total)², because C is unitary and commutes with the transfer.
This needs k ≥ 2, which holds (k₁ ≥ 2, and k₀/32 ≥ 2).

**(g) (2399) and Theorem 1130.** With r = (L′−t)/(L−t) and rL − L′ = t(r−1),

    r g(t;L) − g(t;L′) = t[(r−1)d₀(t) − r d₀(L) + d₀(L′)] + [r g(L;t) − g(L′;t)] ≥ 0.

The first bracket is nonnegative by convexity of d₀. The second is nonnegative because heat sums decrease in time and r ≥ 1.
From (t,2t) to (t,2t+2) this costs a factor 1 + 2/t in g, hence at most 4/t in H. Raising to time t+1 gives
H_{t+1}/(t+1) ≥ H_t/t − 4/t². The total loss is at most 8/t₀, so H_t/t ≥ (μ+μ′)/(2S) for all t ≥ R₀S. The odd length 2t+1 and
later times follow as in the note. No upper limit on L is needed.

**(h) Lemma 1104.** Along the common suffix the hatted couplings b_i and the formal coefficients agree. The difference δ_i of
the two bare trajectories satisfies |δ_{i+1} − δ_i| ≤ C(log b_i)^C b_i^{−2}|δ_i| + C b_i^{−17/8} and starts at o(B) by (901).
Both sums over the suffix are o(1), so the final difference is o(B), inside the allowed shift c₀B.

**(i) Other estimates recomputed:** (2273), (2296)–(2297), (2300)–(2301), (2316)–(2317), (2322), (2338), (2342), (2347)–(2351),
(2357)–(2361), (2370), (2388), (2392). All agree with the note.

### 3.4 What T2 and T3 really depend on

    (504) with its small-level version  →  Lemma 1083  →  M ≤ B^C on the reference cube (1080–1084)
      →  M ≤ B^C on boxes (1086–1092)  →  (2325)
    Lemma 1094  +  (2325)  +  Theorem 316 / Lemma 1113   →  (2331)
    Lemma 1094  +  Lemmas 1096–1098                      →  (2337)
    Lemma 1100                                           →  weak form of T1, (2339)
    Lemmas 1124–1127  +  (2339)                          →  (2391), (2392)  →  (2393)  →  (2396)  →  Theorem 1130

- Every use of T1 in this chain has room for a factor B^C.
- For a polynomial bound on M, crude volume bounds suffice in place of (2270) and of the count in Lemma 1090. The distance fact
  of §611 is needed, but it has its own proof.
- So the sharp forms of Lemmas 1067, 1068 and 1085, Lemmas 1106, 1107, 1109–1111, the strong form of Theorem 1112 and the
  sharp constant d/2 in (2305) and (2323) are not needed for T2 and T3. From §§642, 643 Lemma 1125 takes (2351), the
  definition of b_* in (2355) and the covering argument of Lemma 1108, in the case without zero modes.

### 3.5 Numerical checks

Scripts are in `work/ref5/scripts/`. One process, `OPENBLAS_NUM_THREADS=1`.

- `check_a_determinants.py`: characters (2387), spectrum of D_A*D_A, det Q_A = U_*⁴, tree-gauge identity of 3.3 (a) for SU(2) and SU(3);
  Jacobian (2353) and the constant of (2359). All differences are below 2e−11.
- `check_b_scalar.py`:
  - (2349): the ratio detΔ_θ/(λ_θ det′Δ₀) was never below 0.456 over up to 4000 random twists and shapes.
  - (2396): the lattice combination tends to the stated sum (n = 2, R = 2, K = 4: 1.5153 at s = 32, limit 1.5128).
  - Size of the sum: sum/(√R e^{−πR/n}) at K = 2R tends to a constant (16.03, 13.10, 11.36, 10.17 for n = 2, 3, 4, 5 at R = 128).
  - (2399) and the recursion of Theorem 1130 hold on free lattice fields.
- `check_c_shape.py`: Φ_D tends to 𝒫(t,y) of (2368) for four shapes; Φ^mag stays bounded; the su(2) integral J(R) has a constant
  slope in log R from R = 20 to 320.
- `check_d_onesite_twist.py`: an actual group integral, SU(2) on a one-site lattice with twist z = −1. The estimator covers the whole
  group, so a wrong count of orbits or stabilizers would show up as a factor 2.

| β | Z(z,1) / prediction of (2389) | Z(z,−1) / Z(z,1) |
|---|---|---|
| 10 | 1.151 ± 0.002 | 2e−9 |
| 20 | 1.067 ± 0.002 | 4e−18 |
| 40 | 1.034 ± 0.002 | 2e−35 |
| 80 | 1.016 ± 0.002 | 3e−70 |

The deviation is about 1.3/β, as expected. These checks concern the bare formula (W = 1). They do not test the refinement.

### 3.6 Remarks that are not objections

- The constant c_X may be enormous and depends on N. This is harmless, because it is the same number on all boxes and cancels in
  B₀ and in every ratio used.
- Theorem 1130 concerns the sector invariant under the central cut. Without the projection there are n nearly degenerate ground
  states (the n values of a₃), and the statement would be false in that form. The note is careful about this.
- "For all sufficiently large B" in Theorem 1130 depends on μ, n and the stage data. In T4 this threshold must be imposed at each
  stage v before U_v is chosen. Lemma 1104 allows exactly this.
- The threshold is enormous. The o(1) in (2396) must be smaller than e^{−πR₀/n} with R₀ ≥ 64. The proof bounds part of that
  o(1) only by C(log s)/s (the sum rule (2351)), and s is a power of log B. So the proof needs log B above a fixed positive
  power of e^{64π/n}. The statement claims no explicit value of B, so it is not affected.

## 4. What I did not check

- **No Lean replay.** Files were read, not compiled. The Lean theorems themselves are taken as given, including Lemma 198,
  (524), (525), (532) and the Selected histories.
- Lemmas 174–180 (§§62–64) were read only in part. They stand behind (504) and (506) and are taken as given.
- Lemma 1077, and Lemma 1119 – Proposition 1122 (§§650–652) with the sections they cite (237, 253, 468–482). None is used by T1–T4.
- Propositions 32 and 452 beyond the propagation step (only Theorem 1078 uses them).
- Everything after §659.
- External facts: π₂(G) = 0 (used in Lemma 174 behind §§62–65) and the literature on two compact circles quoted in `plan.md`.
- No simulation of a refined lattice was done. The step from level zero to N levels is checked by argument only.
- I did not read `attack.md` or other folders in `work/`. In `record/` I also looked at
  `library/check-witness-reselection-carbon.md`, which does not cover Lemmas 1072 and 1103.
