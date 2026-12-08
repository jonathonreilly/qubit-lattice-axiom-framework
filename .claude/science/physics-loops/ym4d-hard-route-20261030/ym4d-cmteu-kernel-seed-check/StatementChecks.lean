import GapChain.SeedConsumer

open Filter Set YangMills YangMills.Construction
open TransferOperators SeparatedTuples LimitTheorem
open GapChain GapChain.KernelSeed

namespace Row2348

/-- Read the actual seed using only the release coupling, the Wilson integral,
and ordinary quantifiers over original cutoffs. -/
theorem seed_iff_unbounded (L M : ℕ) (g₀ : ℝ) (r : ℕ) :
    SeedSA L M g₀ r ↔ ∀ N : ℕ, ∃ k ≥ N,
      let β := (renormalizedBareCoupling L M k g₀ ^ 2)⁻¹
      let D := r * L ^ k
      16 * Real.log (Wilson.partition β (fun _ => D)) -
        Real.log (Wilson.partition β (fun _ => 2 * D)) ≤ (1 : ℝ) / 100 := by
  change (entranceSet L M g₀ r).Infinite ↔ ∀ N : ℕ, ∃ k ≥ N, k ∈ entranceSet L M g₀ r
  exact Nat.frequently_atTop_iff_infinite.symm.trans frequently_atTop

#print axioms Row2348.seed_iff_unbounded

/-- Freeze the construction data before r. Test every original cutoff index
in the seed and substitute the requested numerical physical side in the rate. -/
theorem explicit_consumer :
    ∃ L₀ : ℕ, ∀ L : ℕ, Odd L → L₀ ≤ L → ∃ (M : ℕ+) (δ : ℝ),
      8 ≤ PeriodicLattice.torusSide L M ∧ 0 < δ ∧
      (∀ᶠ k : ℕ in atTop, ∀ g₀ ∈ Ioo (0 : ℝ) δ,
        IsLeast {t : ℝ | 0 < t ∧ referenceResponse L M k (t^2)⁻¹ = fixedPhysicalLevel g₀}
          (renormalizedBareCoupling L M k g₀)) ∧
      ∀ g₀ ∈ Ioo (0 : ℝ) δ, ∀ r : ℕ, 1 ≤ r →
        (∀ N : ℕ, ∃ k ≥ N, Phi2 (betaAt L M k g₀) (r * L^k) ≤ 1 / 100) →
        ∃ (K v : ℕ → ℕ+), ∃ ν S X₂ X₄,
          (∀ j, Phi2 (betaAt L M (K j : ℕ) g₀) (r * L^(K j : ℕ)) ≤ 1 / 100) ∧
          FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧
          HasMassGap (centredOf S) (gapRate (32768 * r)) ∧ HasUniqueVacuum (centredOf S) := by
  obtain ⟨L₀, hL₀⟩ := su2_fixed_observable_gap_of_seed
  refine ⟨L₀, fun L hodd hL => ?_⟩
  obtain ⟨M, δ, hM, hδ, hroots, h⟩ := hL₀ L hodd hL
  exact ⟨M, δ, hM, hδ, hroots, fun g₀ hg r hr hfreq =>
    h g₀ hg r hr ((seed_iff_unbounded L M g₀ r).2 hfreq)⟩

#print axioms Row2348.explicit_consumer

/-- The corrected inclusion follows from the release calibration without
assuming that the entrance set itself is infinite. -/
theorem passing_on_tail {L M r : ℕ} {g₀ : ℝ} (hL3 : 3 ≤ L) (hr : 1 ≤ r)
    (hroot : ∀ᶠ k : ℕ in atTop, 0 < renormalizedBareCoupling L M k g₀) :
    ∀ᶠ k : ℕ in atTop, k ∈ entranceSet L M g₀ r →
      k ∈ PurIo.passingCutoffs L M g₀ (2 ^ 15 * r) := by
  filter_upwards [hroot, eventually_ge_atTop (1 : ℕ)] with k hgpos hk
  have hpow : L ≤ L ^ k := by
    simpa using Nat.pow_le_pow_right (by omega : 0 < L) hk
  exact passing_of_entrance (inv_pos.mpr (sq_pos_of_pos hgpos))
    (hL3.trans (hpow.trans (Nat.le_mul_of_pos_left _ hr)))

#print axioms Row2348.passing_on_tail

/-- Every cube tested in the one-cutoff purity step has a release presentation. -/
theorem exists_purity_cube (n : ℕ) (hn : 3 ≤ n) :
    ∃ Γ : CubicPeriodSublattice, Γ.side = 512 * n := by
  obtain ⟨P, hp⟩ := (GibbsHaarKernels.cubicPeriodSublatticeIffThreeLe_holds
    (512 * n) (by omega)).mpr (by omega)
  exact ⟨⟨512 * n, by omega, P, hp⟩, rfl⟩

#print axioms Row2348.exists_purity_cube

/-- A genuine positive-coupling finite Wilson example for every fixed side.
This chooses β after D and makes no assertion about the release calibration. -/
theorem finite_entrance (D : ℕ) (hD : 3 ≤ D) : ∃ β : ℝ, 0 < β ∧ Phi2 β D ≤ 1 / 100 := by
  let sides : Wilson.Sides := fun _ => 2 * D
  let C : ℝ := 6 * (Fintype.card (Wilson.Site sides) : ℝ)
  have hC : 0 ≤ C := by dsimp [C]; positivity
  let β : ℝ := (100 * (C + 1))⁻¹
  have hd : 0 < 100 * (C + 1) := by linarith
  have hβ : 0 < β := inv_pos.mpr hd
  have hpay : β * (100 * (C + 1)) = 1 := inv_mul_cancel₀ hd.ne'
  have hsmall : β * C ≤ 1 / 100 := by nlinarith
  have hup := Real.log_le_log (Wilson.partition_pos β (fun _ => D))
    (Wilson.partition_le_one hβ.le (fun _ => D))
  rw [Real.log_one] at hup
  have hlo := Real.log_le_log (Real.exp_pos _) (Wilson.jensen β sides)
  have hside : ∀ i, 2 ≤ sides i := by intro i; dsimp [sides]; omega
  rw [Real.log_exp, Wilson.mean_action hside] at hlo
  change -β * C ≤ Real.log (Wilson.partition β sides) at hlo
  refine ⟨β, hβ, ?_⟩
  change 16 * Real.log (Wilson.partition β (fun _ => D)) -
    Real.log (Wilson.partition β sides) ≤ 1 / 100
  linarith

#print axioms Row2348.finite_entrance

end Row2348

-- The author's print commands cover the main steps. Include the auxiliary
-- declarations omitted by that selection to check every new theorem as well.
#print axioms GapChain.purity_add
#print axioms GapChain.BoxSpectrum.drop_eq
#print axioms GapChain.drop_real
#print axioms GapChain.FourAxis.nonneg
#print axioms GapChain.TorusData.G_swap_x
#print axioms GapChain.TorusData.G_swap_y
#print axioms GapChain.TorusData.G_swap_z
#print axioms GapChain.TorusData.phi_eq_G
#print axioms GapChain.TorusData.phiQ_double
