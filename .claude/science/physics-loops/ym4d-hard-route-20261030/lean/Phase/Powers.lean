import Mathlib

/-! Test the minimum of a continuous function through its shifted moments.
The supporting probability can give the minimum set measure zero. -/

open Filter MeasureTheory
open scoped Topology
namespace Phase
noncomputable section

def Pass (M : ℝ → ℕ → ℝ) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∀ᶠ b in atTop, ∃ n : ℕ, (b-ε)^(n+1) < M b (n+1)

variable {X : Type*} [TopologicalSpace X] [CompactSpace X]
  [MeasurableSpace X] [BorelSpace X] {μ : Measure X} [IsProbabilityMeasure μ]

theorem bump {u : X → ℝ} (hu : Continuous u) (hn : 0 ≤ u)
    (support : ∀ x : X, ∀ s ∈ 𝓝 x, μ s ≠ 0) {x : X} (hx : 0 < u x) :
    0 < ∫ y, u y ∂μ := by
  refine lt_of_le_of_ne (integral_nonneg hn) (fun hz => ?_)
  have hi : Integrable u μ := hu.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have hzero : u =ᵐ[μ] 0 := (integral_eq_zero_iff_of_nonneg hn hi).mp hz.symm
  have ho : {y | 0 < u y} ∈ 𝓝 x := hu.continuousAt.preimage_mem_nhds (Ioi_mem_nhds hx)
  apply support x _ ho
  apply measure_mono_null _ (ae_iff.mp hzero)
  intro y hy hyy
  exact (show 0 < u y from hy).ne' hyy

theorem detect {f : X → ℝ} (hc : Continuous f)
    (support : ∀ x : X, ∀ s ∈ 𝓝 x, μ s ≠ 0) :
    Pass (fun b n => ∫ x, (b - f x)^n ∂μ) ↔ ∃ x, f x ≤ 0 := by
  have h : ∀ᵐ _ ∂μ, True := Eventually.of_forall fun _ => trivial
  have hne : (Set.univ : Set X).Nonempty := ⟨h.exists.choose,Set.mem_univ _⟩
  obtain ⟨v,_,hv⟩ := isCompact_univ.exists_isMaxOn hne hc.continuousOn
  have integ (b : ℝ) (n : ℕ) : Integrable (fun x => (b - f x)^n) μ :=
    ((continuous_const.sub hc).pow n).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  constructor
  · intro hp
    obtain ⟨u,_,hu⟩ := isCompact_univ.exists_isMinOn hne hc.continuousOn
    refine ⟨u,le_of_not_gt fun he => ?_⟩
    obtain ⟨b,⟨n,hn⟩,hb⟩ := ((hp (f u) he).and (eventually_ge_atTop (f v))).exists
    apply hn.not_ge
    have ht : (∫ x, (b-f x)^(n+1) ∂μ) ≤ ∫ _ : X, (b-f u)^(n+1) ∂μ :=
      integral_mono (integ _ _) (integrable_const _) fun x =>
        pow_le_pow_left₀ (sub_nonneg.mpr ((hv (Set.mem_univ x)).trans hb))
          (sub_le_sub_left (hu (Set.mem_univ x)) _) _
    simpa using ht
  · rintro ⟨x,hx⟩ ε he
    let u (y : X) := max (ε/2 - f y) 0
    have cu : Continuous u := (continuous_const.sub hc).max continuous_const
    have iu : Integrable u μ := cu.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
    have hpos : 0 < ∫ y, u y ∂μ := bump cu (fun _ => le_max_right _ _) support
      (x := x) (lt_of_lt_of_le (by linarith : 0 < ε/2 - f x) (le_max_left _ _))
    filter_upwards [eventually_ge_atTop (f v),eventually_gt_atTop ε] with b hb hbe
    have ha : 0 < b - ε := sub_pos.mpr hbe
    have hd : 0 < b - ε/2 := by linarith
    obtain ⟨n,hn⟩ := exists_pow_lt_of_lt_one (div_pos hpos ha)
      (show (b-ε)/(b-ε/2) < 1 from (div_lt_one hd).mpr (by linarith))
    rw [div_pow] at hn
    have hpow := (div_lt_div_iff₀ (pow_pos hd n) ha).mp hn
    refine ⟨n,?_⟩
    rw [pow_succ]
    have ht : (∫ y, u y * (b-ε/2)^n ∂μ) ≤ ∫ y, (b-f y)^(n+1) ∂μ := by
      apply integral_mono (iu.mul_const _) (integ _ _)
      intro y
      have hy : 0 ≤ b - f y := sub_nonneg.mpr ((hv (Set.mem_univ y)).trans hb)
      change u y * (b-ε/2)^n ≤ (b-f y)^(n+1)
      unfold u
      rcases le_total (ε/2) (f y) with hl | hl
      · rw [max_eq_right (sub_nonpos.mpr hl),zero_mul]
        exact pow_nonneg hy _
      rw [max_eq_left (sub_nonneg.mpr hl),pow_succ']
      exact mul_le_mul (by linarith) (pow_le_pow_left₀ hd.le (by linarith) n)
        (pow_nonneg hd.le _) hy
    rw [integral_mul_const] at ht
    exact hpow.trans_le ht

#print axioms bump
#print axioms detect
end
end Phase
