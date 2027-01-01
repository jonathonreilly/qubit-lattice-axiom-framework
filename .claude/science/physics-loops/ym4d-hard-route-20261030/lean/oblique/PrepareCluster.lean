import PrepareMean
import PrepareRange
import PrepareWalk

/-! A qualitative hypothesis about local vacuum vectors suffices at
infinity. Approximate the nonvacuum column by a single difference. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Preparation
open StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) {v : H} {u K : ℝ} {D : Op H}

/-- The vacuum images of operators commuting with distant translates
are dense. No statement about a rate or a spectral gap. -/
def Cyclic (T : HermitianScalarTheory H) (u : ℝ) (D : Op H) : Prop :=
  ∀ x : H, ∀ ε : ℝ, 0 < ε → ∃ A : Op H, ‖x - A T.vacuum‖ ≤ ε ∧
    ∀ᶠ n in atTop, ∀ i : Site, n ≤ i.1 →
      move T (spot u i) D (A T.vacuum) = A (move T (spot u i) D T.vacuum)

omit [CompleteSpace H] in
theorem re_unit (hv : ‖v‖ = 1) (z : H) : |(⟪v,z⟫_ℂ).re| ≤ ‖z‖ := by
  apply (Complex.abs_re_le_norm _).trans
  simpa only [hv,one_mul] using norm_inner_le_norm (𝕜 := ℂ) v z

theorem translated_reading (hv : ‖v‖ = 1) (b : ‖D‖ ≤ 1)
    {A : Op H} (ap : ‖v - A T.vacuum‖ ≤ 1/32)
    {c : ℂ} (hc : ‖c‖ ≤ 1) (small : c.re ≤ 1/4)
    {z : H} (hz : ‖A‖ * ‖D T.vacuum - c • T.vacuum - z‖ ≤ 1/16)
    {a : RealVec4} (comm : move T a D (A T.vacuum) = A (move T a D T.vacuum)) :
    reading (move T a D) v ≤ 3/8 + (⟪v,A (act T a z)⟫_ℂ).re := by
  let e := v - A T.vacuum
  let r := D T.vacuum - c • T.vacuum - z
  have p : ‖move T a D e‖ ≤ 1/32 := by
    refine ((move T a D).le_opNorm e).trans ?_
    simpa only [one_mul] using
      mul_le_mul ((move_norm T D a).trans b) ap (norm_nonneg _) zero_le_one
  have q : ‖c • e‖ ≤ 1/32 := by
    rw [norm_smul]
    simpa only [one_mul] using mul_le_mul hc ap (norm_nonneg _) zero_le_one
  have s : ‖A (act T a r)‖ ≤ 1/16 :=
    (A.le_opNorm _).trans (by rw [act_iso]; exact hz)
  have m : move T a D v - c • v - A (act T a z) =
      move T a D e - c • e + A (act T a r) := by
    unfold r e
    rw [map_sub,comm,move_apply T a D T.vacuum,act_vac]
    simp only [map_sub,map_smul,smul_sub,act_vac]
    abel
  have w := (abs_le.mp ((re_unit hv _).trans
    ((norm_add_le (move T a D e - c • e) (A (act T a r))).trans
      (add_le_add ((norm_sub_le _ _).trans (add_le_add p q)) s)))).2
  rw [← m] at w
  simp only [inner_sub_right,inner_smul_right,inner_self_eq_one_of_norm_eq_one hv,
    mul_one,Complex.sub_re] at w
  unfold reading
  linarith

include hE in
theorem cluster (unique : T.UniqueVacuum) (hv : ‖v‖ = 1) (hu : 0 < u)
    (b : ‖D‖ ≤ 1) (cy : Cyclic T u D) (small : reading D T.vacuum ≤ 1/4) :
    ∀ᶠ n in atTop, total (sample T u D v 0) n ≤ (n:ℝ)^3 * (1/2) := by
  obtain ⟨A,ap,w⟩ := cy v (1/32) (by norm_num)
  let c := ⟪T.vacuum,D T.vacuum⟫_ℂ
  have hc : ‖c‖ ≤ 1 := by
    refine (norm_inner_le_norm (𝕜 := ℂ) _ _).trans ?_
    rw [T.norm_vacuum,one_mul]
    exact (D.le_opNorm _).trans (by rwa [T.norm_vacuum,mul_one])
  let a := Wightman.space (8/u)
  obtain ⟨y,h⟩ := spatial_difference hE unique (r := 8/u) (by positivity) (D T.vacuum)
    (δ := (1/16) / (‖A‖+1)) (by positivity)
  let z := act T a y - y
  have hz : ‖A‖ * ‖D T.vacuum - c • T.vacuum - z‖ ≤ 1/16 := by
    have g := (lt_div_iff₀ (show 0 < ‖A‖+1 by positivity)).mp h
    change ‖D T.vacuum - c • T.vacuum - z‖ * (‖A‖+1) < 1/16 at g
    linarith [norm_nonneg (D T.vacuum - c • T.vacuum - z)]
  let f := fun i => (⟪v,A (act T (spot u i) y)⟫_ℂ).re
  apply boundary_mean (f := f) (C := ‖A‖ * ‖y‖)
  · intro i
    exact (re_unit hv _).trans ((A.le_opNorm _).trans (by rw [act_iso]))
  filter_upwards [w] with n hn
  intro i hi
  have e : spot u (1,0,0) = a := by
    ext k
    cases k using Fin.cases with
    | zero => rfl
    | succ k =>
      simp only [spot,Fin.cons_succ]
      fin_cases k <;> simp [space,a,Wightman.space,Fin.succ]
  have m := translated_reading hv b ap hc small hz (hn i hi)
  simpa only [f,sample,zero_add,z,map_sub,inner_sub_right,Complex.sub_re,
    ← act_add,spot_add,e] using m

include hE in
theorem escapes (unique : T.UniqueVacuum) (hv : ‖v‖ = 1) (hu : 0 < u)
    (h : Pulse.SlowAt T v (K*u)) (loc : Local T u D) (cy : Cyclic T u D)
    (small : reading D T.vacuum ≤ 1/4) {n : ℕ} (hn : 0 < n)
    (hn' : 2097152*(1 + K^2) ≤ n) :
    ∃ a ∈ cube n, reading (move T (spot u (patch n a)) D) v < 3/4 := by
  by_contra! close
  obtain ⟨R,hR⟩ := eventually_atTop.mp (cluster hE unique hv hu loc.norm cy small)
  obtain ⟨k,hk,l⟩ := large_reading hE hv hu h loc hn hn' close R
  exact l.not_ge (hR k hk)

#print axioms translated_reading
#print axioms cluster
#print axioms escapes
end StressCharge.Preparation
