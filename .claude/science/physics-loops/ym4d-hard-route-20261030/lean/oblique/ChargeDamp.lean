import ChargeMoments

/-! Eventual moment bounds can depend on each test vector. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E)

variable {a b t c : ℝ} {x y : H} {g : RealVec4 → ℂ}

include hE in
theorem amplify (ht : 0 < t) (j : ℕ) (hc : 0 ≤ c) (p : Quiet E t x y g c) :
    Quiet E t x y (fun p => test t j p * g p) (attenuation j * c) := by
  induction j generalizing c g with
  | zero =>
    refine ⟨multiplied (test_bound ht _) p.1,fun n => ?_⟩
    have e : moment t n (fun p => test t 0 p * g p) = moment t (n+1) g := by
      funext z
      simp only [moment,pow_succ,mul_assoc]
    rw [e]
    exact (p.2 _).trans_eq (by rw [pow_succ]; unfold attenuation; ring)
  | succ j ih =>
    have t1 := ih hc p
    have h : 0 ≤ attenuation j := by unfold attenuation; positivity
    have t2 := ih (mul_nonneg h hc) t1
    have t3 := ih (mul_nonneg h (mul_nonneg h hc)) t2
    exact quiet_step hE ht j p.1 t2 t3 (damp j hc)

def momentValue (E : FourBorelSet → BddOp H) (t : ℝ) (x y : H) (n : ℕ) :=
  ⟪x,pvmIntegral E (fun p => test t 0 p ^ n) y⟫_ℂ

def Rapid (E : FourBorelSet → BddOp H) (t : ℝ) (x y : H) : Prop :=
  ∃ K : ℝ, 0 ≤ K ∧ ∀ᶠ n : ℕ in atTop, ‖momentValue E t x y n‖ ≤ K * (1/16)^n

theorem all_moments (h : Rapid E t x y) :
    ∃ c : ℝ, 0 ≤ c ∧ Quiet E t x y (fun _ => 1) c := by
  obtain ⟨K,hK,r⟩ := h
  obtain ⟨N,hN⟩ := eventually_atTop.1 r
  let f (n : ℕ) := ‖momentValue E t x y n‖ / (1/16)^n
  obtain ⟨B,hB⟩ := ((Set.finite_Iio N).image f).bddAbove
  refine ⟨max K B,le_max_of_le_left hK,⟨measurable_const,1,fun _ => by simp⟩,fun n => ?_⟩
  rw [show moment t n (fun _ => 1) = fun p => test t 0 p ^ n by
    funext p; simp [moment]]
  change ‖momentValue E t x y n‖ ≤ _
  rcases lt_or_ge n N with p|p
  · rw [← div_le_iff₀ (by positivity)]
    exact le_max_of_le_right (hB (Set.mem_image_of_mem f p))
  · exact (hN n p).trans (mul_le_mul_of_nonneg_right (le_max_left _ _) (by positivity))

include hE in
theorem damp_limit (ht : 0 < t) (h : Rapid E t x y) :
    Tendsto (fun j => ⟪x,pvmIntegral E (test t j) y⟫_ℂ) atTop (𝓝 0) := by
  obtain ⟨c,hc,p⟩ := all_moments h
  have u : Tendsto (fun j => attenuation j * c) atTop (𝓝 0) := by
    simpa only [attenuation,zero_mul,mul_zero] using
      ((tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num : (0:ℝ) ≤ 1/2)
        (by norm_num)).const_mul (1/16)).mul_const c
  rw [tendsto_zero_iff_norm_tendsto_zero]
  refine squeeze_zero (fun _ => norm_nonneg _) (fun j => ?_) u
  have v := (amplify hE ht j hc p).2 0
  rw [show moment t 0 (fun p => test t j p * 1) = test t j by
    funext z; simp [moment],pow_zero,mul_one] at v
  exact v

#print axioms amplify
#print axioms all_moments
#print axioms damp_limit
end StressCharge.Wightman
