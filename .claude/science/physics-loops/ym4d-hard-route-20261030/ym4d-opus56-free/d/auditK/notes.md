# auditK notes
## Reading log
- L1094 read (36185-36233). Inputs read so far: 8081-8430 (sec 62-67), 8725-8990 (sec 74-78).
### Key claims to check
- (498): log P <= b^2 (calendar period P). In L1094 the period in level-zero units s is polylog(B), level-zero coupling B -> infinity.
- Cond S (509) comes from Panels: "eventually" in m ... check uniformity (in N, period), and whether level index m = level-zero in 1094 is a high index of calendar (so B = b_m for some m high).
- L1083 (35848) gives initial levels.
### Structure of L1094 (my reading)
- dP/dbase = e^{-A_N}/Z * prod k_i^noise ; dQ/dbase = e^{-F*}/Z* prod q_i  => (2328)-(2330) algebra OK.
- Part 3 = (a) one-step reverse locality err e^{-L^{H0+3}} at small levels i<=m_B (from L1083 small-level proof), e^{-c b_i^3} at late levels (Thm 183/L205 w/ pins); (b) level-0 density exp(-F*+const+O(B^{-1/2+o(1)})) on no-flag set (from proof of (2276)).
- Everything rests on: release's representation of level densities (494),(495), schedule S/(509), uniform for B->inf, period polylog(B) (L1072, "PROVED from cited constructions", modifies the release's proofs!) ; L1075, L1086.
- to check: L1072 (35492ff), Lemma 410, 411,412, 323, 419; (243) covariance decay; Thm 72 coupling; (246); 2270-2273 (sec 610); (986) 16271; (958).
### Release facts verified by reading (N/YM = _releases/OpenAI-YM-20261104/lean/YM)
- No sorry/axiom in 37,657 .lean files except the two Comparators/*/Challenge.lean statement stubs (grep).
- RG/History.lean: Selected (L223-231) = fields: represents ∀ N p m≤N Conv; steps Transfer (exact push, noise beta = beta_{m+1}); reaches beta_{N,p,0}=bar. Conv.good = Lawful width paths loopCap allowance(b^{-11/10}) forced e^{-H^{1/5}}. NOT 'eventually': holds at every m ≤ N, also m=0.  Fits.sizeT: 100(coverSize+1) ≤ side => period ≥ ~100 (log B)^2.
- RG/Activities gas_one: no flags => gas=1 (L..). PathActions: baseTerm=clipped + ||ell||^2/2 if kept; metric_zero: c_d δ + S(0)^T S(0) = δ  => W(0)=I exactly (untruncated).
- Block.lean: likelihood = prod frameMass * prod predictorMass; noise prod; density sum over tags. gauge/symmetry in BlockControl.
- Price/Length Bar.exists_above: any large value ok (3 lower-bound conditions). Pane/Divisors Wait.engine: M=minLength+sup_{first plateau} bill; periods 4(M+k+1). Draft's change to (2280): need bill(j0,s_i) ≤ 4(M+k+1) e^{s_i}: OK plausible.
- Integration/WilsonThermometerWeakMatrixClock L171 bar chosen after rolls, protection, delays => any large B; H universal in a with Paid & AsDivisors (L178).
- RG12SharpGram/Weak/Panels Evident.wheel 'eventually' DoorRate ≤ loglog hatBeta => (509).
- minLength assignments in release: only 0, copies, max of two, and Progress/JOINT_CALENDAR/Period.lean:60 (max J.minLength r; not on this path) => (2280) polylog min period OK.
- Lemma 323 purchase via Prepared/AllPrices (WilsonFundedWindowMenu L27-66): betaEntry raise => t_{J(m+1)} ≤ b_m for every level, uniform in B. OK.
### L1094 internal algebra/probability: so far no failing step. metric_zero gives W(0)=I per channel => part C OK.
TODO: Theorem 203/L202/L1086 (shift of bare parameter) ; frame tag mass; Lemma 180 branch; `kept` etc; Move.forced

## Second pass (after context reset) - results
### Later mentions of Lemma 1094
- grep "1094|(2328)-(2330)": no retraction. L38231 (B^{-5/12} threshold), L38247 Lemma 1156 (subtracts cubic/quartic/loop terms, B^{-1}), L39965 Lemma 1209 (same reverse rules, TV on other boxes), L40030 Cor 1211: all consistent with it.
### Shifted couplings (Lemma 202 L8835, Thm 203 L8866, Lemma 1086 L35934): HOLD as read
- Shoot/Criteria.lean L102-106 `advances`: any interval l<=u (so a single point), needs only Lives + band at m+1; output Lives => full Lawful bounds; Relays.link = pointwise eval identity.
- FullVolume/Gain/Rate.lean L94-103 `ticket`: hypotheses only at the INPUT level (mild, norm<=1/8) => valid on partial histories. 8*glint=1/16.
- constant: a'=1/1024 fixed at Clock L71, used as v and d (L204), earn 2d<=1/128; chosen before bar => (532) uniform in B.
- L1086 uniformity of (525): MSbar/Alto/Suez.lean L32-38 `skyline` thresholds = J>=max(p,s)=6 and hat>=const only. Only needed for (2309).
### Release scan
- 37,657 .lean files: `sorry` only in Comparators/{Existence/Challenge.lean:8, Matching/Challenge.lean:11}; no axiom/native_decide/implemented_by/extern/csimp. UVExtension/Orchard/Barrel.lean defines command `vintage` using addDecl, theorem/def declarations only => kernel checked. (kernel_scan.txt). Lean NOT run.
### Numeric checks (scripts/check_flat.py, pure Python)
- signed average (384) of random symmetric 6x6 face matrix on Lambda^2 R^4: scalar to 6e-16 => W*(0) scalar also after truncation.
- flat coercivity behind (503)/(2304), block 3, straight-line predictor: min eig 0.02415 / 0.02111 / 0.02165 for 1/2/3 blocks per axis => no volume dependence.
### Wording points in Lemma 1094
- no "B >= B0(H0,P',M,data), uniformly in N" in the statement (L36200-36213).
- L36232 "(2276) before gauge fixing": essential. (2276) itself has error B s^K tau^{5/2} = B^{-1/4+o(1)}, NOT good enough for (2329).
- the small-level one-step bound with cells + pins (incl. tags) + error e^{-L^{H0+3}} is not stated anywhere as a lemma; assembled from proofs of 1083, 205, 319 (L36215).
### VERDICT: no failing step found.

## Third pass (re-read before reporting)
- Re-read 8081-8432, 8725-8992, 12193-12330, 3745-3800, 16255-16290, 35399-35580, 35770-35985, 36185-36233 and the cited release clauses. Verdict unchanged: no failing step.
- D1 corrected: sec 625 (35981-35987) DOES assert the pinned small-level bound (Lemmas 205/206 from the first step on), but only with error e^{-cL^3}. What is not stated anywhere is the version with cells up to 60w and error e^{-L^{H0+3}}.
- N-dependence: History.lean L226 path_shared equates periods only. So rows, F*, W may change with N; only bounds are uniform.
- Lemma 202 / Thm 203: text re-read; release citations opened only in part (Criteria, Rate, Motion, Arc, Shelf, Clock).
