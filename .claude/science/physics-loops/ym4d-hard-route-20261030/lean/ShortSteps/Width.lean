import Iterate
import GapChain.Assembly
import GapChain.Stage4

namespace GapChain.ShortSteps
open Filter Stage3 Wilson.Assembly
open YangMills YangMills.Construction TransferOperators
noncomputable section

/-- The physical neutral test needs short time on a very wide cube.
Use E′ directly without a loss for rounding to a dyadic aspect. -/
theorem wide_side (T : TorusData) (R : Box) (hv : R.Valid) (i : Axis)
    {u : ℕ} (hu : 3 ≤ u) :
    Real.log (1+(T.spectrum (R.replace i (512*u))).thermal u) ≤
      512 * Real.log (1+(T.spectrum (R.replace i (2*u))).thermal u) := by
  let P := T.pair R hv i
  have eq {b : ℕ} (hb : 3 ≤ b) :
      Real.log (1+(T.spectrum (R.replace i b)).thermal u) = P.g u b := by
    rw [← T.pair_thermal R hv i hb]
    change Real.log (1+(Real.exp (P.g u b)-1)) = _
    rw [add_comm, sub_add_cancel, Real.log_exp]
  rw [eq (by omega), eq (by omega)]
  have h := P.interpolate_log hu (by omega : u < 2*u) (by omega : 2*u ≤ 512*u)
  have hp : (0:ℝ) < u := by exact_mod_cast (by omega : 0 < u)
  have rate : (↑(512*u : ℕ) : ℝ) / (↑(2*u : ℕ) - (u:ℝ)) = 512 := by
    push_cast
    apply (div_eq_iff (by linarith)).mpr
    ring
  rwa [rate] at h

theorem wide (T : TorusData) {u : ℕ} (hu : 3 ≤ u)
    (h : T.seed u < 1/(3*512^3)) :
    (T.spectrum (cube (512*u))).thermal u ≤ 1/2 := by
  have hb : 3 ≤ 2*u := by omega
  have hw : 3 ≤ 512*u := by omega
  let R₁ : Box := ⟨512*u,2*u,2*u⟩
  let R₂ : Box := ⟨512*u,512*u,2*u⟩
  let t := fun R => (T.spectrum R).thermal u
  let g := fun R => Real.log (1+t R)
  have hx : g R₁ ≤ 512 * g (cube (2*u)) :=
    wide_side T (cube (2*u)) ⟨hb,hb,hb⟩ .x hu
  have hy : g R₂ ≤ 512 * g R₁ := wide_side T R₁ ⟨hw,hb,hb⟩ .y hu
  have hz : g (cube (512*u)) ≤ 512 * g R₂ := wide_side T R₂ ⟨hw,hw,hb⟩ .z hu
  have init : g (cube (2*u)) ≤ T.seed u := by
    exact (Real.log_le_sub_one_of_pos (by positivity [seed_nonneg T u] :
      0 < 1+T.seed u)).trans (by linarith)
  have hg : g (cube (512*u)) < 1/3 := by linarith only [hx,hy,hz,h,init]
  have hp : 0 < 1 + t (cube (512*u)) := by
    exact add_pos_of_pos_of_nonneg one_pos ((T.spectrum _).thermal_nonneg _)
  have hl : 1 - (1+t (cube (512*u)))⁻¹ < 1/3 :=
    (Real.one_sub_inv_le_log_of_pos hp).trans_lt hg
  have hmul := mul_lt_mul_of_pos_right hl hp
  rw [sub_mul, inv_mul_cancel₀ hp.ne'] at hmul
  change t (cube (512*u)) ≤ 1/2
  linarith

/-- A constant factor on every time trace disappears for the top
eigenvalue. No equality of the two transfer operators is required. -/
theorem compare_top (A B : BoxSpectrum) (h : ∀ a ≥ 3, A.weight a / 8 ≤ B.weight a) :
    A.top ≤ B.top := by
  apply (Real.log_le_log_iff A.top_pos B.top_pos).mp
  have hl := A.log_weight_limit.sub (tendsto_const_div_atTop_nhds_zero_nat (Real.log 8))
  rw [sub_zero] at hl
  apply le_of_tendsto_of_tendsto hl B.log_weight_limit
  filter_upwards [eventually_ge_atTop 3] with a ha
  change Real.log (A.weight a) / a - Real.log 8 / a ≤ Real.log (B.weight a) / a
  rw [← sub_div, ← Real.log_div (A.weight_pos _).ne' (by norm_num)]
  exact div_le_div_of_nonneg_right
    (Real.log_le_log (div_pos (A.weight_pos _) (by norm_num)) (h a ha)) (Nat.cast_nonneg _)

theorem periodic_top (Γ : CubicPeriodSublattice) {β : ℝ} (hβ : 0 < β)
    (hΓ : 3 ≤ Γ.side) :
    ((torusData β hβ).spectrum (cube Γ.side)).top ≤ ‖Γ.transfer TimeAxis.timeIdx β‖ := by
  obtain ⟨T,hT,_⟩ := rectangularTorusData hβ
  rw [← hT.top Γ]
  have hv : (cube Γ.side).Valid := ⟨hΓ,hΓ,hΓ⟩
  apply compare_top
  intro a ha
  rw [torusData_weight β hβ _ hv ha, hT.weight _ hv _ ha, ← periodic_boxSides]
  exact partition_div_eight_le_kappa _ _ fun m =>
    sectorWeight_nonneg (show 2 ≤ a by omega) hβ.le m m

theorem neutral_le {β : ℝ} (hβ : 0 < β) (R : Box) {u : ℕ} (hu : 3 ≤ u) :
    sectorWeight β (boxSides R u) zeroFlux zeroFlux ≤ Wilson.Z β u R := by
  rw [← periodic_boxSides, ← twistedPartition_untwisted β (boxSides R u),
    ← show joinTwist zeroFlux zeroFlux = fun _ => false from funext join_zero,
    twistedPartition_eq_sectorSum]
  simp only [character_symm zeroFlux _, character_zero, Int.cast_one, one_mul]
  exact Finset.single_le_sum (fun q _ =>
    sectorWeight_nonneg (show 2 ≤ u by omega) hβ.le q zeroFlux) (Finset.mem_univ zeroFlux)

theorem neutral_of_wide (Γ : CubicPeriodSublattice) {β : ℝ} (hβ : 0 < β)
    {u : ℕ} (hu : 3 ≤ u) (hs : 512*u = Γ.side)
    (h : ((torusData β hβ).spectrum (cube (512*u))).thermal u ≤ 1/2) :
    NeutralPhysicalSeed Γ β := by
  have hΓ : 3 ≤ Γ.side := by omega
  have hv : (cube Γ.side).Valid := ⟨hΓ,hΓ,hΓ⟩
  let B := (torusData β hβ).spectrum (cube Γ.side)
  rw [hs] at h
  change B.thermal u ≤ _ at h
  have htop : B.top ≤ ‖Γ.transfer TimeAxis.timeIdx β‖ := periodic_top Γ hβ hΓ
  have hp := pow_pos (B.top_pos.trans_le htop) u
  refine ⟨u,hu,hs.le,(Stage4.neutralTail_iff_sectorWeight Γ hβ _ (by omega) _).mpr ?_⟩
  apply sub_le_iff_le_add.mpr
  apply (div_le_iff₀ hp).mpr
  refine (neutral_le hβ _ hu).trans ?_
  rw [← torusData_weight β hβ _ hv hu]
  change B.top^u * (1+B.thermal u) ≤ _
  rw [mul_comm]
  exact mul_le_mul (by linarith) (pow_le_pow_left₀ B.top_pos.le htop _)
    (pow_nonneg B.top_pos.le _) (by norm_num)

#print axioms wide_side
#print axioms wide
#print axioms compare_top
#print axioms periodic_top
#print axioms neutral_le
#print axioms neutral_of_wide
end
end GapChain.ShortSteps
