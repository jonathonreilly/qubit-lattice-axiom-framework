import GapChain.Purity
import GapChain.Assembly
import GapChain.CubicDefect

/-!
# A conditional gap from two untwisted cubic tori (row 1930, Lemma BR and Theorem CUB)

The consumer `Purity.massGap_of_purity` reads the neutral traces of two non-cubic tori.
Here the same chain is entered from the Wilson partition functions of the two periodic
cubic tori of sides `N` and `q N` at each calibrated cutoff. With `N = 2 L^m L^K` and
`q = L^i` these are the tori of the account of Ethan Sussman and Levent Alpoge, with
Claude and Codex as authors of their text, who also supply the transfer operator, the
Peter–Weyl trace and the continuum witnesses. The untwisted partition function is the
sum of the eight electric sector weights (`Stage4.untwistedElectric_sum`), so its thermal
sum bounds the neutral one. The cubic defect is Theorem D (b) of row 697 with a general
factor (`CubicDefect.lean`).
-/

set_option autoImplicit false
set_option Elab.async false
noncomputable section

open Filter YangMills YangMills.Construction
open TransferOperators SpinHarmonics SeparatedTuples LimitTheorem
open GapChain.Stage3
open GapChain.Wilson (Dir Sides)

namespace GapChain.CubicSeed

open Stage4 (sectorMoment)
open Wilson.Assembly (torusData)

local notation "μt" => TimeAxis.timeIdx

section Bridge

variable (Γ : CubicPeriodSublattice) {β : ℝ}

/-- The Wilson trace weight on the release cube is the sum of the eight electric moments. -/
theorem wilsonWeight_eq (hβ : 0 < β) (hs : 3 ≤ Γ.side) {t : ℕ} (ht : 3 ≤ t) :
    ((torusData β hβ).spectrum (cube Γ.side)).weight t =
      ‖Γ.transfer μt β‖ ^ t * ∑ q : Flux, sectorMoment Γ β q zeroFlux t := by
  have hc := Stage4.periodicTransfer_norm_pos Γ hβ
  have hne : ‖Γ.transfer μt β‖ ^ t ≠ 0 := pow_ne_zero t hc.ne'
  have hj : joinTwist zeroFlux zeroFlux = fun _ => false := funext join_zero
  have hsum := Stage4.untwistedElectric_sum Γ β t zeroFlux
  simp only [Stage4.rawMoment, hj, twistedPartition_untwisted, periodic_boxSides] at hsum
  rw [Wilson.Assembly.torusData_weight β hβ _ ⟨hs, hs, hs⟩ ht, ← hsum, mul_comm,
    div_mul_cancel₀ _ hne]

theorem sector_le_neutral (hβ : 0 < β) {t : ℕ} (ht : 2 ≤ t) (q : Flux) :
    sectorMoment Γ β q zeroFlux t ≤ sectorMoment Γ β zeroFlux zeroFlux t := by
  unfold Stage4.sectorMoment
  exact div_le_div_of_nonneg_right
    (Stage4.sectorWeight_le_periodicNeutral hβ.le (Stage4.cubeSides_ge_two Γ ht) q zeroFlux)
    (pow_nonneg (norm_nonneg _) t)

theorem sector_nonneg (hβ : 0 < β) {t : ℕ} (ht : 2 ≤ t) (q : Flux) :
    0 ≤ sectorMoment Γ β q zeroFlux t := by
  unfold Stage4.sectorMoment
  exact div_nonneg (sectorWeight_nonneg (Stage4.cubeSides_ge_two Γ ht μt) hβ.le q zeroFlux)
    (pow_nonneg (norm_nonneg _) t)

/-- The top eigenvalue of the rectangular Wilson spectrum is at most the release norm. -/
theorem wilsonTop_le_norm (hβ : 0 < β) (hd : 4 ∣ Γ.side) (hs : 3 ≤ Γ.side) :
    ((torusData β hβ).spectrum (cube Γ.side)).top ≤ ‖Γ.transfer μt β‖ := by
  obtain ⟨F⟩ := Stage4.cubeFluxSpectrum Γ hβ hd
  let B := (torusData β hβ).spectrum (cube Γ.side)
  let c := ‖Γ.transfer μt β‖
  have hc : 0 < c := Stage4.periodicTransfer_norm_pos Γ hβ
  let C := sectorMoment Γ β zeroFlux zeroFlux 3
  have hbound : ∀ t : ℕ, 3 ≤ t → (B.top / c) ^ t ≤ 8 * C := by
    intro t ht
    have hmono : sectorMoment Γ β zeroFlux zeroFlux t ≤ C :=
      hasSum_le (fun i => pow_le_pow_of_le_one (F.nonneg zeroFlux zeroFlux i)
        (F.le_one zeroFlux zeroFlux i) ht)
        (F.moment zeroFlux zeroFlux t (by omega)) (F.moment zeroFlux zeroFlux 3 (by omega))
    have hsum : ∑ q : Flux, sectorMoment Γ β q zeroFlux t ≤ 8 * C := by
      have hcard : Fintype.card Flux = 8 := by decide
      calc ∑ q : Flux, sectorMoment Γ β q zeroFlux t
          ≤ ∑ _q : Flux, C := Finset.sum_le_sum fun q _ =>
            (sector_le_neutral Γ hβ (by omega) q).trans hmono
        _ = 8 * C := by
          rw [Finset.sum_const, Finset.card_univ, hcard, nsmul_eq_mul]
          norm_num
    have hwdef : B.weight t = B.top ^ t * (1 + B.thermal t) := rfl
    have hweq : B.weight t = c ^ t * ∑ q : Flux, sectorMoment Γ β q zeroFlux t :=
      wilsonWeight_eq Γ hβ hs ht
    have hw : B.top ^ t ≤ 8 * C * c ^ t := by
      calc B.top ^ t ≤ B.top ^ t * (1 + B.thermal t) :=
            le_mul_of_one_le_right (pow_nonneg B.top_pos.le t)
              (by linarith [B.thermal_nonneg t])
        _ = c ^ t * ∑ q : Flux, sectorMoment Γ β q zeroFlux t := by rw [← hwdef, hweq]
        _ ≤ c ^ t * (8 * C) := mul_le_mul_of_nonneg_left hsum (pow_nonneg hc.le t)
        _ = 8 * C * c ^ t := by ring
    rw [div_pow, div_le_iff₀ (pow_pos hc t)]
    exact hw
  by_contra hlt
  have hlt' : c < B.top := not_le.mp hlt
  have hx : 1 < B.top / c := (one_lt_div hc).2 hlt'
  obtain ⟨t, hgt, ht3⟩ := (((tendsto_pow_atTop_atTop_of_one_lt hx).eventually_gt_atTop
    (8 * C)).and (eventually_ge_atTop 3)).exists
  exact absurd (hbound t ht3) (not_le.mpr hgt)

/-- Lemma BR: the full untwisted thermal sum bounds the neutral tail of the consumer. -/
theorem neutralTail_of_wilsonThermal (hβ : 0 < β) (hd : 4 ∣ Γ.side) (hs : 3 ≤ Γ.side)
    {u : ℕ} (hu : 3 ≤ u) {b : ℝ}
    (h : ((torusData β hβ).spectrum (cube Γ.side)).thermal u ≤ b) : NeutralTailLE Γ β u b := by
  let B := (torusData β hβ).spectrum (cube Γ.side)
  let c := ‖Γ.transfer μt β‖
  have hc : 0 < c := Stage4.periodicTransfer_norm_pos Γ hβ
  have htop : B.top ≤ c := wilsonTop_le_norm Γ hβ hd hs
  apply (Stage4.neutralTail_iff_sectorWeight Γ hβ u (by omega) b).2
  change sectorMoment Γ β zeroFlux zeroFlux u - 1 ≤ b
  have h1 : sectorMoment Γ β zeroFlux zeroFlux u ≤ ∑ q : Flux, sectorMoment Γ β q zeroFlux u :=
    Finset.single_le_sum (f := fun q => sectorMoment Γ β q zeroFlux u)
      (fun q _ => sector_nonneg Γ hβ (by omega) q) (Finset.mem_univ zeroFlux)
  have hwdef : B.weight u = B.top ^ u * (1 + B.thermal u) := rfl
  have hweq : B.weight u = c ^ u * ∑ q : Flux, sectorMoment Γ β q zeroFlux u :=
    wilsonWeight_eq Γ hβ hs hu
  have hpow : B.top ^ u ≤ c ^ u := pow_le_pow_left₀ B.top_pos.le htop u
  have hθ : 0 ≤ B.thermal u := B.thermal_nonneg u
  have h2 : ∑ q : Flux, sectorMoment Γ β q zeroFlux u ≤ 1 + B.thermal u := by
    have hmul : c ^ u * ∑ q : Flux, sectorMoment Γ β q zeroFlux u ≤ c ^ u * (1 + B.thermal u) := by
      rw [← hweq, hwdef]
      exact mul_le_mul_of_nonneg_right hpow (by linarith only [hθ])
    exact le_of_mul_le_mul_left hmul (pow_pos hc u)
  have h' : B.thermal u ≤ b := h
  linarith only [h1, h2, h']

end Bridge

/-- The trace weight of the cube n³ at time n is the partition function of the torus n⁴. -/
theorem cubicWeight_eq {β : ℝ} (hβ : 0 < β) {n : ℕ} (hn : 3 ≤ n) :
    ((torusData β hβ).spectrum (cube n)).weight n = Wilson.partition β (fun _ => n) := by
  rw [Wilson.Assembly.torusData_weight β hβ _ ⟨hn, hn, hn⟩ hn]
  have he : Wilson.sides n (cube n) = fun _ => n := by
    funext i
    fin_cases i <;> rfl
  change Wilson.partition β (Wilson.sides n (cube n)) = _
  rw [he]

/-- The defect of the Wilson partition functions of the periodic tori N⁴ and (qN)⁴. -/
def cubicDefect (β : ℝ) (q N : ℕ) : ℝ :=
  (q : ℝ) ^ 4 * Real.log (Wilson.partition β (fun _ => N)) -
    Real.log (Wilson.partition β (fun _ => q * N))

theorem phiQ_eq {β : ℝ} (hβ : 0 < β) {q n : ℕ} (hq : 1 ≤ q) (hn : 3 ≤ n) :
    (torusData β hβ).phiQ q n = cubicDefect β q n := by
  unfold TorusData.phiQ cubicDefect
  rw [cubicWeight_eq hβ hn, cubicWeight_eq hβ (hn.trans (Nat.le_mul_of_pos_left n hq))]

/-- At one coupling: a small cubic defect gives the consumer's seed on the cube of side 2qn. -/
theorem neutralPhysicalSeed_of_cubic (Γ : CubicPeriodSublattice) {β : ℝ} (hβ : 0 < β)
    {q n : ℕ} (hq : 256 ≤ q) (hn : 3 ≤ n) (hn2 : 2 ∣ n) (hside : Γ.side = 2 * (q * n))
    (h : cubicDefect β q n ≤ ((q : ℝ) - 1) / 81) : NeutralPhysicalSeed Γ β := by
  have hd : 4 ∣ Γ.side := by
    obtain ⟨c, rfl⟩ := hn2
    exact ⟨q * c, by rw [hside]; ring⟩
  have hqn : 256 * 3 ≤ q * n := Nat.mul_le_mul hq hn
  have hs : 3 ≤ Γ.side := by omega
  have hθ := (torusData β hβ).seed_of_phiQ (by omega : 3 ≤ q) hn
    (by rw [phiQ_eq hβ (by omega) hn]; exact h)
  rw [← hside] at hθ
  refine ⟨n, hn, ?_, neutralTail_of_wilsonThermal Γ hβ hd hs hn hθ⟩
  have hmul : 256 * n ≤ q * n := Nat.mul_le_mul_right n hq
  omega

/-- For infinitely many cutoffs the two cubic tori of sides n₀ Lᴷ and q n₀ Lᴷ pass the test. -/
def CubicSeedAlong (L M : ℕ) (g₀ : ℝ) (n₀ q : ℕ) (K : ℕ → ℕ+) : Prop :=
  0 < n₀ ∧ 2 ∣ n₀ ∧ 256 ≤ q ∧ ∃ᶠ j in atTop,
    cubicDefect (betaAt L M (K j) g₀) q (n₀ * L ^ (K j : ℕ)) ≤ ((q : ℝ) - 1) / 81

variable {L M : ℕ} {g₀ : ℝ} {K : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

theorem kappaSeedAlong_of_cubic (hL : Conventions.IsAdmissibleBlockingFactor L)
    (hK : StrictMono K) (hβ : ∀ j, 0 < betaAt L M (K j) g₀) {n₀ q : ℕ}
    (hs : CubicSeedAlong L M g₀ n₀ q K) : KappaSeedAlong L M g₀ (2 * q * n₀) K := by
  obtain ⟨hpos, heven, hq, hfreq⟩ := hs
  have hℓ : 0 < 2 * q * n₀ := Nat.mul_pos (Nat.mul_pos (by decide) (by omega)) hpos
  have hfour : 4 ∣ 2 * q * n₀ := by
    obtain ⟨c, rfl⟩ := heven
    exact ⟨q * c, by ring⟩
  have hmono : StrictMono fun j => (K j : ℕ) := fun _ _ hij => hK hij
  have hlate := hmono.tendsto_atTop (eventually_ge_atTop 70)
  refine ⟨hℓ, hfour, (hfreq.and_eventually hlate).mono ?_⟩
  rintro j ⟨htest, hj⟩ Γ hΓ
  have hpow : 2 ^ 70 ≤ L ^ (K j : ℕ) := calc
    (2 : ℕ) ^ 70 ≤ 2 ^ (K j : ℕ) := Nat.pow_le_pow_right (by decide) hj
    _ ≤ L ^ (K j : ℕ) := Nat.pow_le_pow_left (by have := hL.2; omega) _
  have hlarge : 2 ^ 70 ≤ Γ.side := by
    rw [hΓ]
    exact hpow.trans (Nat.le_mul_of_pos_left _ hℓ)
  have hd : 4 ∣ Γ.side := hΓ ▸ dvd_mul_of_dvd_left hfour _
  have hn : 3 ≤ n₀ * L ^ (K j : ℕ) :=
    le_trans (by decide : 3 ≤ 2 ^ 70) (hpow.trans (Nat.le_mul_of_pos_left _ hpos))
  have hn2 : 2 ∣ n₀ * L ^ (K j : ℕ) := dvd_mul_of_dvd_left heven _
  have hside : Γ.side = 2 * (q * (n₀ * L ^ (K j : ℕ))) := by
    rw [hΓ]
    ring
  exact Stage4.kappaSeed_of_neutralPhysicalSeed Γ (hβ j) hd hlarge
    (neutralPhysicalSeed_of_cubic Γ (hβ j) hq hn hn2 hside htest)

/-- Theorem CUB: the mass gap from the two cubic tori. -/
theorem massGap_of_cubic (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {n₀ q : ℕ} (hs : CubicSeedAlong L M g₀ n₀ q K) :
    HasMassGap (centredOf S) (gapRate (2 * q * n₀)) ∧ HasUniqueVacuum (centredOf S) := by
  have hκ := kappaSeedAlong_of_cubic hL h.strictMono h.beta_pos hs
  have hm := gapRate_pos hκ.1
  have hgap := Stage2.massGap_of_expClusters hL h hm (Stage3b.expClusters_of_kappaSeed hL h hκ)
  exact ⟨hgap, hgap.uniqueVacuum hm⟩

/-- Choose all six release witnesses before testing any pair of cubic tori on their cutoffs. -/
theorem su2_fixed_observable_gap_of_cubic :
    FixedObservableLimit (fun L M g₀ =>
      ∃ K v ν S X₂ X₄, FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧
        ∀ n₀ q, CubicSeedAlong L M g₀ n₀ q K →
          HasMassGap (centredOf S) (gapRate (2 * q * n₀)) ∧ HasUniqueVacuum (centredOf S)) := by
  obtain ⟨L₀, h⟩ := YangMills.su2_fixed_observable_continuum_limit
  refine ⟨max L₀ 13, fun L hodd hL => ?_⟩
  obtain ⟨M, δ, hside, hδ, hall, hlim⟩ := h L hodd ((le_max_left ..).trans hL)
  have hadm : Conventions.IsAdmissibleBlockingFactor L := ⟨hodd, (le_max_right ..).trans hL⟩
  refine ⟨M, δ, hside, hδ, hall, fun g₀ hg₀ => ?_⟩
  obtain ⟨K, v, ν, S, X₂, X₄, hw⟩ :=
    (fixedObservableContinuum_iff L M g₀).mp (hlim g₀ hg₀)
  exact ⟨K, v, ν, S, X₂, X₄, hw, fun _ _ hs => massGap_of_cubic hadm hw.inputs hs⟩

end GapChain.CubicSeed

#print axioms GapChain.CubicSeed.wilsonWeight_eq
#print axioms GapChain.CubicSeed.wilsonTop_le_norm
#print axioms GapChain.CubicSeed.neutralTail_of_wilsonThermal
#print axioms GapChain.CubicSeed.phiQ_eq
#print axioms GapChain.CubicSeed.neutralPhysicalSeed_of_cubic
#print axioms GapChain.CubicSeed.kappaSeedAlong_of_cubic
#print axioms GapChain.CubicSeed.massGap_of_cubic
#print axioms GapChain.CubicSeed.su2_fixed_observable_gap_of_cubic
