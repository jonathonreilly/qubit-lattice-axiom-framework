import Application

/-! Stage3.cutoff_bound_of_finiteTori with a physical rate supplied
by the caller. We only need an inequality on the integer time N. -/

namespace GapChain.ShortSteps
open Filter MeasureTheory Stage3
open YangMills YangMills.Construction TransferOperators SeparatedTuples
open LimitTheorem InfiniteLattice ReflectionPositivity.TupleForm
noncomputable section

def gain : ℝ := Real.log ((2 : ℝ) ^ 18 / 5041)

theorem gain_pos : 0 < gain := Real.log_pos (by norm_num)

theorem slab {L : ℕ} (hL : Conventions.IsAdmissibleBlockingFactor L) (k : ℕ+)
    {β : ℝ} (hβ : 0 < β) {ν : Measure (GaugeField (PeriodicLattice.meshSize L ((k:ℕ) : ℤ)))}
    (hν : IsInfiniteVolumeLimit L k β ν) {N : ℕ} (hN : 3 ≤ N)
    (hs : (rectangularTorusData hβ).choose.seed N < 1/(2 : ℝ)^18)
    {m : ℝ} (hm : 0 < m) (hr : m * PeriodicLattice.meshSize L ((k:ℕ) : ℤ) ≤ gain / N)
    (Z : PositiveSpan) :
    ∃ C : ℝ, ∀ n : ℕ, let t := (2 * (n : ℝ) + 1) * PeriodicLattice.meshSize L ((k:ℕ) : ℤ)
      latticeU ν Z t ≤ C * Real.exp (-m * t) := by
  have hL' : 1 < L := by have := hL.2; omega
  let T := (rectangularTorusData hβ).choose
  let a := PeriodicLattice.meshSize L ((k:ℕ) : ℤ)
  let r := m * a
  have ha : 0 < a := zpow_pos (by exact_mod_cast (show 0 < L by omega)) _
  have hslab : SlabEstimate L k β ν T r :=
    slabEstimate_of_pairWindows hL k hβ hν T r
      (Stage3b.pairWindowEstimate k ν hL hβ hν r (mul_pos hm ha))
  have hV := volumeSide_tendsto hL' k
  have hg : ∀ᶠ v in atTop, (r : EReal) ≤ (T.spectrum (cube (volumeSide L k v))).gap := by
    filter_upwards [hV (eventually_ge_atTop (2 * N))] with v hv
    apply le_trans (EReal.coe_le_coe_iff.mpr hr)
    exact (seedRate_lower T hs).trans (T.corollaryS3' hN (hs.trans (by norm_num)) hv)
  have hinv := (tendsto_const_div_atTop_nhds_zero_nat (1 : ℝ)).comp hV
  have hhalf := (halfSide_thermal_tendsto T hN hs).comp hV
  obtain ⟨φ, hφ, hlim⟩ := volumeU_tendsto hL hβ hν
  obtain ⟨C, hC⟩ := hslab Z
  refine ⟨C, fun n => ?_⟩
  let d := 2 * (n : ℝ) + 1
  obtain ⟨D, hD⟩ := hC n
  have herr := ((Real.continuous_sqrt.tendsto _).comp (hinv.add hhalf)).const_mul D
  have hbound := (hD.and hg).mono fun v h => h.1 h.2
  have he := le_of_tendsto_of_tendsto (hlim Z (d * a))
    ((herr.const_add (C * Real.exp (-r * d))).comp hφ.tendsto_atTop)
    (hφ.tendsto_atTop hbound)
  simpa only [zero_add, Real.sqrt_zero, mul_zero, add_zero, r, neg_mul, mul_right_comm,
    mul_assoc, mul_comm a d] using he

/-- Either two-volume test controls the signed torus at a common,
possibly nonintegral physical length. -/
theorem both_seeds {β : ℝ} (hβ : 0 < β) {n b : ℕ} (hn : 800 ≤ n) (hb : n ≤ b)
    (hbig : 2^52 ≤ b) (hp : ordinary β n ∨ signedTest β n) :
    (rectangularTorusData hβ).choose.seed (131072*b) < 1/(2:ℝ)^18 := by
  let N := 131072*b
  have hN : 3 ≤ N := by unfold N; omega
  have hl : 2^70 ≤ 2*N := by unfold N; omega
  obtain ⟨Λ,hΛ⟩ :=
    (GibbsHaarKernels.cubicPeriodSublatticeIffThreeLe_holds (2*N) (by omega)).mpr (by omega)
  let Γ : CubicPeriodSublattice := ⟨2*N,by omega,Λ,hΛ⟩
  have he : 2*N = Γ.side := rfl
  have hs : KappaSeedOnCube Γ β := by
    rcases hp with ho | hw
    · have hd : 4 ∣ Γ.side := by rw [← he]; unfold N; omega
      apply Stage4.kappaSeed_of_neutralPhysicalSeed Γ hβ hd hl
      exact neutral_of_wide Γ hβ (show 3 ≤ 512*b by omega)
        (by rw [← he]; unfold N; omega) (ordinary_wide hβ hn ho (by omega))
    · exact signed_cube Γ hβ hn hw (by unfold N; omega) he
  change (rectangularTorusData hβ).choose.seed N < _
  rw [seed_eq_thermal β _ (rectangularTorusData hβ).choose_spec.1 Γ hN he]
  have ht := hs.2
  rw [show Γ.side / 2 = N by omega] at ht
  exact ht

theorem scale_room {L k N D : ℕ} (hL : 0 < L) (hN : 0 < N)
    (h : D*N ≤ L^k) :
    (D:ℝ)*gain*PeriodicLattice.meshSize L (k:ℤ) ≤ gain / (N:ℝ) := by
  simp only [PeriodicLattice.meshSize,zpow_neg,zpow_natCast]
  have hn : (0:ℝ) < N := by exact_mod_cast hN
  have hpow : (0:ℝ) < (L:ℝ)^k := by positivity
  have h' : (D:ℝ)*N ≤ (L:ℝ)^k := by exact_mod_cast h
  rw [← div_eq_mul_inv, div_le_div_iff₀ hpow hn]
  linarith only [mul_le_mul_of_nonneg_left h' gain_pos.le]

#print axioms gain_pos
#print axioms slab
#print axioms both_seeds
#print axioms scale_room
end
end GapChain.ShortSteps
