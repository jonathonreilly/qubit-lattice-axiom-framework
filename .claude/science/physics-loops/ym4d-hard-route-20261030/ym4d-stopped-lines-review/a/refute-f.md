Status: FINISHED

# Refutation attempt F: S (258'), "one low thermal pressure implies a gap"

## Verdict
1. NOT BROKEN. I found no counterexample and no error in the proof of (258') (S 4113-4245).
2. Given its inputs from D and R, the implication holds. "One t", the factor (1+log t)^3 and "no condition on the past" are all genuine.
3. The past condition goes away because pressure is paid only in occupied time bins of width 1/h. The known bound W(h) <= C h^2 then costs O(1) per field.
4. It is conditional. The D results it rests on (Theorems 943-953, 961, 982, 1010-1021) are author-proved only, and the November construction is cited, not replayed. I found no hidden gap, unique vacuum, infrared bound, or pressure bound at other times.
5. c, c', t_* depend on the theory and are not given. For one fixed theory (258') says only: "no gap => liminf Pi(t)(1+log t)^3 > 0". Traced through, the printed proof gives c below exp(-10^17), so it is no finite check.
6. Every gapless theory I tested agrees with it. One free massless scalar has Pi = pi^2/90 = 0.1097 at every t, and decoupled sectors add.
7. (301') holds on the same terms. So does the log-free version, but its extra condition is a condition on all earlier scales.
8. NOT NEW in the record. The same implication with the same three logs is (1757) in `record/ym4d-method-transfer-astra63/transfer.md` (30430-30486), found separately by another route. That notebook also claims a one-temperature version without logs, (2410), 42862-42927. I found no check of either on file.
9. It proves no mass gap. The low pressure itself is open, and the best bound on file is Pi(t) <= C t^2.

**Abbreviations.** S = `record/ym4d-link-cov-astra63/solution.md`; D = `record/ym4d-fresh-attack-astra63/build.md`; R = `record/ym4d-cube-test-astra63/solution.md`; T = `record/ym4d-method-transfer-astra63/transfer.md`. Numbers after S, D, R, T are line numbers. Pi(t) = t^4 p_1(t); W(h) = h^4 p_3(h,h,h) (D 32422-32427).

**Marks.** VERIFIED = I read it at the cited line, computed it, or (where I say "re-derived") worked the argument out by hand. INFERRED = my conclusion from that. UNSURE = not settled. "Holds" always means: given the inputs named in section 1.

**State of the sources.** VERIFIED.
- S is an unfinished draft: its run "STOPPED 2026-12-16 ... not DONE" (`record/FINISH.md` 2581, row 2474).
- S cites a frozen D of 45,140 lines with SHA 2ce0ef60. The first 45,140 lines of the D in this folder hash to 63d8717e, so they are not byte-identical. Every D passage I opened matches what S says about it.

---

## 1. What (258') assumes

**Theory and selection.** VERIFIED.
- It concerns "one ordinary thermal representative as in D §575, with its common field limits" (S 4115). The order of limits is: mesh to 0 at a fixed tuning period, then growing tuning periods (R 61), then time to infinity on a fixed section, then growing sections (D 33575).
- p_1 and the fields come from the same representative and the same bare couplings (D 33779; R 61).
- The conclusion is first about the limit S^0, then about almost every vacuum phase (D 31549-31564, 33691). (301') extends it to every expanding limit and every supported phase (S 4781-4797).
- D says it does not establish "uniqueness among continuum limits" (D 30942). R 63-65 keeps the identification with textbook Yang-Mills open.
- S calls the conclusion "the full spectral gap conclusion of D Theorem 953" (S 4124-4126). D Theorem 953 itself makes no gap claim (D 31549); the gap comes from D Theorem 1019 (33672-33691). This is only a loose cross-reference.

**Inputs: who proved them, and do they hide something?** The last column asks about a hidden infrared bound, gap, unique vacuum, or pressure at other times.

| Input | Where | Standing | Hidden assumption? |
|---|---|---|---|
| November Lean construction: matched Wilson family, root bounds (1944), reference stress laws, trace asymptotics | D 30322-30330, 30591-30598, 30654; R 59-60 | cited; "has not been replayed" (D 7) | UNSURE. I did not check it; the statements used look purely short-distance |
| Array bound (1941), placement rule (1945), local charges (1960), nonzero anomaly (1965) | D 30275-30292, 30332-30343, 30589-30600, 30647-30654 | author, from the construction | None found. Main line of (1941) re-derived. VERIFIED |
| Finite heat counts (542) on the same couplings | D 8990-9047, R 61 | read once by another AI provider (FINISH 2576-2577); never compiled (FINISH 2578) | No. Fixed box size Q; D 9021 says it controls nothing at large scale. VERIFIED |
| Crossing (1689); W(h) <= C h^2 from (1691) | D 26662-26700, R 101-122 | author; second proof in R by the same model family | No. It is a growing bound, and D 26700 says the limit of R^2 p_1(R) is not known to be 0. Main line re-derived. VERIFIED |
| Fields on whole finite sections: (1972), (1975)-(1976), locality (1984) | D 31741-31747 (Theorem 961) | author only | No. Uniform in the section; several ground states allowed; "No claim of cyclicity". Read only. VERIFIED |
| Reflections, complex times, array bounds: (2069), Lemmas 980-981, (2079), (2081), Lemmas 1010-1011 | D 32251-32330, 32471-32528, 33370-33394 | author only | No. Main line re-derived, plus a toy test (section 2). VERIFIED |
| Rotation and Lorentz covariance with speed one | D 31283-31542 (Theorems 946-952) | author only | No. "no first-gap or stress-spectrum hypothesis" (D 31538), and I found none. VERIFIED |
| Splitting into phases with one vacuum each | D 31185-31216, 31549-31564 | author only | No. A unique vacuum is derived for almost every phase, not assumed. VERIFIED |
| Stress tensor charges (1978), (1985), (2158) | D 30886-30919, 31018-31040, 33655-33670 | author, from the reference stress laws | None found. VERIFIED |
| Counting and one-scale theorems 1015, 1016, 1019, 1021 | D 33514-33737 | author only; no check on file mentions them | No. "The vacuum need not be simple" (D 33642). Re-derived. VERIFIED |
| Threshold theorem m <= M <= 2m (D Theorem 1) | D 107-293 | author | Needs one vacuum, which is supplied phase by phase. Main line re-derived. VERIFIED |

**The covariance step deserves its own remark.** VERIFIED (main line re-derived, D 31327-31540).
- A hidden infrared assumption was most likely here. D 31104-31137 excludes broken boosts only under a condition on low-energy stress weight, (1990).
- D then removes that condition using only positivity in four directions. A sum rule with both signs gives stress weight O(h^6), (2008). A word with two odd and two even reflections gives o(h^2), (2012).
- The boost charge costs R^4. The product is R^4 · O(R^-3) · o(R^-1), which tends to 0 (2018). It is exactly borderline: only the little-o closes it. I found no gap in it.

---

## 2. The proof, step by step

| Step | S lines | Result |
|---|---|---|
| (257') lower bound on the closed box count | 4138-4148 | Holds, re-derived. Also checked numerically for a free massive scalar: LHS/RHS >= 1.048 in 48 cases (`free_scalar.py`). VERIFIED |
| (262') one bin of width d_1 | 4164-4172 | Holds, re-derived. Pressure cost per occupied cell is C(d_1/h)W(h); an empty slot costs exactly one (D 30253). VERIFIED |
| (261'), (260') many sites, complex times | 4154-4176 | Holds, re-derived. A random common bin origin gives mean log(1/δ) = log(2/d_1)+1; d_1 = 1/h then gives C(1+log h) per field. VERIFIED |
| (263') lowering filters moved cell by cell | 4181-4200 | Holds, re-derived, including the side faces of the contour. (260') is used once, after multiplying the cell costs. VERIFIED |
| (264') counting | 4204-4232 | Holds, re-derived with D 33434-33569 and B_J = C_J(1+log h). VERIFIED |
| (265') to (2152) to (2154) | 4234-4239, 4245 | Holds. Inversion and block sum re-derived; the passage from sections to S^0 (D 33603) was only read, and I see no problem. VERIFIED |
| Final choice A = χ/t, h = L_0 t(1+log t) | 4241-4245 | Holds, re-derived. VERIFIED |
| D Theorems 1021 and 1019 | D 33672-33737 | Hold, re-derived, including the induction and the two boosts. VERIFIED |

**Toy test of the new step.** VERIFIED (computed).
- I tested the bin bound on a 2D Ising transfer matrix, with one random complex field per occupied cell, each at its own time.
- All 2,544 random cases pass, and the cost is proportional to d_1 (`thin_bin_2544_trials.py`).
- My first version failed by 0.19%. The mistake was mine: I had not complex-conjugated the mirror image, which D (2069) and S 4152 do. With conjugation the same cases pass. I kept the wrong version as a control, since it shows the test can fail.
- The test covers one space direction and real times only. The bookkeeping over three directions rests on my hand check of D 30247-30292. The complex-time part rests on exact locality (1984) and D Lemmas 980-981.

**Which constants depend on what.** VERIFIED.
- C_J depends on J, K, the fields and the constant in W(h) <= C h^2, not on N, a, h or t (S 4152, 4176, 4217).
- c in (263') does not depend on J (S 4192). This matters, because J is chosen afterwards.
- The order of choice is not circular: fields; δ, K_*, m from D Theorem 1021; K; J; α; η, β_*, C_*; χ; L_0; and last c and t_*. t enters only through A and h.

**Is W(h) <= C h^2 available, and is it what removes the past condition?**
- It is available: D 26695-26700 and R 122. VERIFIED.
- It is not enough alone. With bins of width h the cost is W(h), up to h^2, against a gain of only a h ~ log t. That is why D Theorem 1022 needs h/t >= C(1+log t+W(h)) (D 33743-33747). VERIFIED.
- With bins of width 1/h the cost is O(1). Any fixed power bound W <= C h^k would do as well, with d_1 = h^(1-k). INFERRED.
- So the new idea is the thin bins. D states its version only for d >= 1 (D 32509). S's extension to d_1 < 1, with each field paying for its own distance to the cut, is legitimate. VERIFIED (re-derived).

**Order of limits.** a and h are fixed while the sections grow (D 33591-33595). The time repetition goes to infinity first, at fixed mesh (D 32487-32493, S 4171). No limit is exchanged silently. VERIFIED.

**Does (1+log t)^3 really come out?** Yes. h^3 · t p_1(t) = L_0^3 (1+log t)^3 Pi(t). The log in h is needed twice: to make e^{-η'δAh} smaller than A^m, and because (260') costs log h per field (S 4245). VERIFIED.

**Is one t enough, or is a range of a used silently?** One t is enough. The range δA <= a <= K_*A is used openly. For every such a, β_*/a >= t because χK_* < β_*, and s p_1(s) decreases in s. So every pressure needed is bounded by the one at t (S 4241-4245; same point at D 33630). VERIFIED.

**Size of the constants.** INFERRED (`constants_trace.py`, using the most favourable values the text allows).
- b_1 = ζ/8 with ζ < 1/16 (S 4196, D 32306) gives c <= 3·10^-5 in (263').
- δ = ε_0/4, ε_0 < 1/8 and K_* = 5 (D 33712-33717) give K > 160 and K' > 1300 (S 4221). Then S 4228-4232 needs J of about 3·10^16.
- The energy cut costs a factor 4^J (S 4219, 4232; D 33565-33569). So β_*, χ and c' are below exp(-4·10^16), L_0 is above exp(4·10^16), and c = c_2/L_0^3 is below exp(-10^17).
- Better constants may exist, but not from this text.

---

## 3. Tests against theories without a gap

| Theory | Pi(t) | Consistent? |
|---|---|---|
| One free massless scalar | pi^2/90 = 0.10966 for all t. VERIFIED (computed) | Yes. Pi(1+log t)^3 grows |
| Free photon; compact U(1) at weak coupling (a photon at low energy) | pi^2/45 = 0.2193. VERIFIED (computed) for the free photon | Yes |
| Banks-Zaks or any conformal limit | a positive constant; about 20 for SU(3), N_f = 16 (`record/library/check-november-pressure-carbon.md` 359) | Yes. INFERRED |
| Free scalar of mass m | falls like (mt/2π)^{3/2} e^{-mt}. VERIFIED (computed) | Yes. Small Pi forces mt of order 1 or more |
| Decoupled massless sector that enters the fields with a tiny coefficient | at least pi^2/90 | Yes. Pressure counts states, not field strength. INFERRED |
| Two vacuum phases, one of them gapless | at least that of the gapless phase | Yes, also with (301'). INFERRED |

**What stops a theory with few massless particles?**
1. c is not a universal number. The counting alone gives c <= (ln 2)/64 = 0.011 (at most one cell per (4h)^3, D 32649), ten times below one free scalar. So free massless particles never meet the hypothesis for t >= 1. INFERRED.
2. A light sector cannot hide from the stress tensor. The tensor's size is fixed by the rotation charge identity (2158). In every gapless theory its norm between states of energy up to A is at least c A^4/(1+|log A|)^4 (D 33672-33678; S 4684-4687). A tiny coefficient in some other field does not change this. VERIFIED.
3. All light modes move at speed one (D Theorem 952). A lone free mode of speed v would have Pi = pi^2/(90 v^3), as small as one likes. VERIFIED (computed).

**Is the speed-v mode a counterexample?** No.
- It breaks D Theorem 952. It also breaks the exact symmetry between time and space axes that (1689) uses.
- The symmetric set of four such modes has Pi >= 4·pi^2/90 for every v (`four_axis_modes.py`). VERIFIED (computed).
- So I have no example with tiny Pi that keeps the lattice symmetry and reflection positivity. INFERRED.

**A gapless theory with a dip at one intermediate temperature.**
- Crossing gives only Pi(t_2) <= (t_2/t_1)^2 Pi(t_1) for t_2 > t_1. So monotonicity alone does not exclude a dip. VERIFIED.
- (258') forbids a dip below c/(1+log t)^3 only for t >= t_*. A dip at smaller t is no contradiction.
- I know of no Lorentz-covariant gapless theory with a deep dip. INFERRED.

**One near miss.** For a noncompact free scalar φ, (260') fails for products of φ itself when the number of cells grows. But its partition function on a torus is infinite, so the inputs fail too. Not a counterexample. INFERRED.

**Is the logical content as strong as it sounds?** Not quite. INFERRED.
- S lets the constants depend on the representative (S 4152). For a theory with a gap m, (258') is then trivially true: take t_* >= c'/m. For a theory without a gap it says liminf Pi(t)(1+log t)^3 > 0, and nothing more.
- The proof gives a little more. Its constants come only from bounds at the starting scale, so they would be common to all theories sharing those bounds (compare S 4792).

---

## 4. Was it already known in the record?

**Yes, in substance, in a notebook that S does not cite.** VERIFIED (text). The label "(258')" itself occurs only in S and S's `CHECKPOINT.md`.

| Statement | Where | Compared with (258') |
|---|---|---|
| (1757): no common gap => p_F(T) >= c/(T log T)^3 for all large T | T 30430-30437 | The same implication. p_F is the log heat sum per spatial volume (T 210, 18539-18543), so T^3 p_F(T) = Pi(T). One large T is enough (T 30483) |
| (2406), (2410): T^3 p_F(T) < c at one T => a common gap of at least c_1 ρ/(2T) | T 42862-42927 | Stronger: no logs and no condition on the past |
| (1730) with four logs; (1744) and (1822) with averages over scales | T 30043-30053, 30250-30261, 31509-31520 | Earlier or differently averaged forms |

(D has unrelated equations with some of the same numbers.)

- **Different basis.** SU(2) only, on the October release plus the Sussman-Alpöge inputs (T 29841). (2410) also needs a chain of null-plane arguments. S uses the November construction.
- **Separate work.** Row 2456 was told not to read D's folder (FINISH 2564). S's run was told not to read other runs' folders (`record/briefs/items/link-cov-65-astra63-persistent.txt`). Both are the same AI model.
- **Same source of the logs.** There, boxes of side T log T make room for the energy cut (T 30485). Here h = L_0 t(1+log t). Two separate derivations agreeing is some support for (258'). INFERRED.
- **Status.** "conditional and unreviewed" in its own words (T 30432, 42864). The ledger row does not mention the result, and I found no note that checks or cites it. I re-derived only the last step of (2410) (T 42882-42927) from its stated inputs (1698), (1881), (2212), (2397), (2400). I did not check those inputs.
- **Which came first** I cannot tell. Row 2456 ran from 12 to 16 December. S had (258') by 04:16 UTC on 16 December.

**Inside D it is new**, as a strengthening of Theorem 1022. VERIFIED.

| Earlier statement in D or R | Where | Difference |
|---|---|---|
| D Theorem 1022, (2163) | D 33743-33747 | Also one t and one h, but needs h/t >= C(1+log t+W(h)). (258') is this with W(h) removed |
| (2164) | D 33750-33755 | Also contains p_2(t,t) and p_3(t,t,t) |
| (2165) | D 33757-33762 | Needs Pi = O(1) |
| (2153) | D 33605-33609 | Needs the sum of Pi over the past |
| Theorem 1031 | D 34078-34091 | Only loglog losses, but needs Pi = O(1) and works on sets of times |
| Theorem 1045 | D 34502-34520 | No logs, but needs Pi to 0 on a set of positive log density |
| Theorem 1644 | D 52735-52741 | Needs limsup Pi < infinity |
| Theorem 1731 | D 55128-55153 | No logs, but needs a condition on the past |
| One-size tests on a closed box | R 9-14 | Need the count on a closed torus, which is stronger data than p_1 |

- D 55159 says the past test cannot be dropped "by this proof". That proof aims at a test without logs. (258') drops the past and pays three logs, so there is no contradiction. VERIFIED.
- `record/library/opus56-free-b.md` 484-485 says of the log-free test "I found no proof". Line 530 says a small pressure at one temperature "does not exclude light states that occur only in larger boxes". Neither cites S or T. (258') answers this with logs, since h = L_0 t(1+log t) is the larger box. (2410) claims an answer without logs. INFERRED.
- The phrases you named lead to nothing closer in `record/library/`. "one low pressure" and "Theorem 1022" do not occur. "(2165)" is only a row number there. "Theorem 953" is cited for other purposes, and "single time" is never about pressure. Some notes put a finite test on a closed box into pressure words (`gap-crux-skeleton-max.md` 82, `gap-next3-max.md` 327, `gap-purity-strategy-mine-fable.md` 28). Those are box counts, not (258'). VERIFIED by text search.

---

## 5. What remains to get the mass gap from (258')

1. **The low pressure itself.** Prove Pi(t)(1+log t)^3 < c at one t >= t_* for one representative. Without explicit constants this means liminf (log t)^3 Pi(t) = 0. The best bound on file is Pi(t) <= C t^2 (D 26695-26700), so a factor t^2 (log t)^3 is missing. D says of its own test: "I do not have (2165), or even the first O(1) there" (D 33781). VERIFIED.
2. **The inputs.** Independent verification of the D results in section 1, and a replay of the November construction with the re-selected witnesses (FINISH 2577-2578).
3. **Identification** of the limit with textbook Yang-Mills (R 63-65).
4. **Other groups.** The low pressure is needed for every compact simple group (D 33779, R 63).

Two consequences for planning. INFERRED.
- `record/library/next-plan-astra63.md` 44-74 aims at Theorem 1731, so it must supply a low point and a controlled past. With (258') one point below c/(log t)^3 would replace both.
- If (2410) survives a check, liminf Pi(t) = 0 is enough. That makes (2400), (1698) and (1881) in T worth an independent reading.

---

## 6. (301') and the log-free version

**(301'), S 4722-4797.** Holds on the same terms.
- (298') and (300') re-derived: the ratio of heat sums is e^{o(N)}, the cost of the two probes does not depend on the number of repetitions, and roots are taken before that number grows. VERIFIED.
- The convergence (299') was read, not re-derived.
- The second line of (301') has only a one-paragraph proof (S 4797): restart (264') from the array bound. I checked that this restart works. VERIFIED.

**"Removing the logs", S 4251-4458.** Holds on the same terms.
- Clipping lemma (269')-(272'), average (273'), bootstrap (275') and reduction (276') re-derived, together with D Lemma 1371 (D 45074-45102). VERIFIED.
- S does not rely on the unfinished D Lemma 1372 and says so (S 4277). VERIFIED.
- **The title undersells the price.** The "one more measurement" L_χ(t) is a weighted integral of the stress two-point function over all scales from 1 to t (S 4259-4262). It is a condition on the past, though not on the pressure. S admits "a genuine restriction" (S 4458). VERIFIED.
- (2405) in T claims to bound such past readings by the present one, which is the kind of control S has to assume. INFERRED, not checked.
- The version for a single phase, (279')-(289'), S 4462-4649: main line re-derived. VERIFIED.

---

## 7. Weak points, in order

None of these is an error I found. They are where an error would do most damage.
1. **The cited construction and D Theorem 961.** Everything uses its section-uniform bounds and exact locality.
2. **D Theorem 952.** D Theorem 1021 uses boosts, so the proof fails without covariance, and the power count has no room to spare. Whether the implication itself would then fail I do not know.
3. **The conjugated spatial reflection (2069).** The toy test shows the bin bound is false without the conjugation.
4. **The constants.** They are existential in the text and absurd in size when traced.

If covariance failed, two things would survive. (257') needs only crossing and finite counts. The thin-bin bound (260') needs reflection positivity, block bounds and finite-speed locality.

---

## 8. Coverage

**Checked fully (re-derived):** (257'); (260')-(265') and the final choice; D (1689) from the level-motion bound; D Lemmas 1011, 1013, 1014, 1017, 1018, 1020; D Theorems 1015, 1016 (on the sections), 1019, 1021; S (211')-(212'), (269')-(276'), (298'), (300').

**Checked partly (main line followed, details not):** D Theorem 1; D Theorems 913-914, (1939)-(1941); D Theorems 948-952; D Lemmas 980, 981, 988; the level-motion bound R 101-120; S (277')-(289'), (301'); T 42882-42927.

**Read only:** D Theorems 943, 946, 953, 961, 982; the passage from sections to S^0 (D 33603); D Theorems 1022, 1031, 1045, 1644, 1731; S (290')-(297'), (299'), (440'); T 30430-30486.

**Not checked:** the November and October constructions; (1944), (1945), (1960), (1965) and D Lemma 502; the details of D Theorems 929-937; the inputs of T (1757) and (2410); the rest of S, D and T.

I am an AI model and did this alone. It is one careful reading, not a referee report.

**Scripts** (in `work/refute-f/`, plain Python, under a minute each): `free_scalar.py`, `velocity_and_powers.py`, `four_axis_modes.py`, `constants_trace.py`, `thin_bin_2544_trials.py`, `thin_bin_same_cases_right_reflection.py`, `thin_bin_control_wrong_reflection.py`; and `check_quotes.py`, which finds 36 quoted phrases and equation labels at the cited lines (0 misses). I also wrote some script outputs to `/tmp` for a rerun and removed them afterwards.
