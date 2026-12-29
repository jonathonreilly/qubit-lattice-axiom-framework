import Four

/-! The common constant exists unconditionally on each fixed finite
test subspace. All coefficients must be fixed before taking the cutoff
limit. There is no bound here on deterioration as the subspace grows. -/

open Filter
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open HilbertSpaceBasics LimitTheorem
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed

namespace Excitation
noncomputable section

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    {Ω : E} {T : ℝ≥0 → E →L[ℂ] E}

theorem strict_on_range (d : Dynamics T Ω) {x : E}
    (hx : x ∈ LinearMap.range (move T).toLinearMap) (hne : x ≠ 0) : ‖T 1 x‖ < ‖x‖ := by
  by_contra! h
  have hfix := fixed_of_equal d (le_antisymm (d.contraction _ _) h) (1+1)
  obtain ⟨y,hy⟩ := hx
  apply hne
  apply (inner_self_eq_zero (𝕜 := ℂ)).mp
  calc
    ⟪x,x⟫_ℂ = ⟪y - T (1+1) y,x⟫_ℂ := congrArg (fun z => ⟪z,x⟫_ℂ) hy.symm
    _ = 0 := by rw [inner_sub_left,d.symm,hfix,sub_self]

theorem finite_rate (d : Dynamics T Ω) (V : Submodule ℂ E) [FiniteDimensional ℂ V]
    (hv : V ≤ LinearMap.range (move T).toLinearMap) :
    ∃ m : ℝ, 0 < m ∧ ∀ x ∈ V, ‖T 1 x‖ ≤ Real.exp (-m) * ‖x‖ := by
  let f : V → ℝ := fun u => ‖T 1 u.val‖
  have hc : Continuous f := by unfold f; fun_prop
  let S := Metric.sphere (0:V) 1
  have hs (u : V) : u ∈ S ↔ ‖u.val‖ = 1 := by
    rw [Metric.mem_sphere, dist_zero_right]
    rfl
  have hu : ∃ m : ℝ, 0 < m ∧ ∀ u ∈ S, f u ≤ Real.exp (-m) := by
    by_cases h : S.Nonempty
    · have : ProperSpace V := FiniteDimensional.proper ℂ V
      obtain ⟨u,hu,hm⟩ := (isCompact_sphere (0:V) 1).exists_isMaxOn h hc.continuousOn
      have he := (hs u).mp hu
      have hp : f u < 1 := (strict_on_range d (hv u.property)
        (norm_pos_iff.mp (by rw [he];norm_num))).trans_eq he
      let q := (1 + f u)/2
      have hq : 0 < q := by dsimp [q,f]; positivity
      have hq' : q < 1 := by unfold q; linarith
      refine ⟨-Real.log q, neg_pos.mpr (Real.log_neg hq hq'),fun v hvs => ?_⟩
      rw [neg_neg,Real.exp_log hq]
      exact (show f v ≤ f u from hm hvs).trans (by unfold q; linarith)
    · exact ⟨1,one_pos,fun u hu => (h ⟨u,hu⟩).elim⟩
  obtain ⟨m,hm,hbound⟩ := hu
  refine ⟨m,hm,fun x hx => ?_⟩
  by_cases hz : x = 0
  · simp [hz]
  have hp := norm_pos_iff.mpr hz
  let u : V := ⟨(↑‖x‖ : ℂ)⁻¹ • x,V.smul_mem _ hx⟩
  have hmem : u ∈ S := by
    rw [hs]
    change ‖(↑‖x‖ : ℂ)⁻¹ • x‖ = 1
    rw [norm_smul,norm_inv,Complex.norm_real,Real.norm_eq_abs,abs_of_pos hp,inv_mul_cancel₀ hp.ne']
  have he := hbound u hmem
  change ‖T 1 ((↑‖x‖ : ℂ)⁻¹ • x)‖ ≤ _ at he
  rw [map_smul,norm_smul,norm_inv,Complex.norm_real,Real.norm_eq_abs,abs_of_pos hp,
    inv_mul_le_iff₀ hp,mul_comm] at he
  exact he

def Restricted (C : ℕ → PositiveSpan → ℕ → ℝ) (V : Submodule ℂ PositiveSpan) : Prop :=
  ∃ m : ℝ, 0 < m ∧ ∀ Z ∈ V, ∀ ε : ℝ, 0 < ε → ∀ᶠ j in atTop,
    diff (C j Z) 1 ≤ Real.exp (-m)^2 * diff (C j Z) 0 + ε

theorem restricted {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K}
    {S : CumulantFamily} {X₂ : TestSpaces.SepTupleOfCard 2} {X₄ : TestSpaces.SepTupleOfCard 4}
    (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    {hp : IsPosSemidef (reflectionForm (centredOf S))} (hr : HasReconstruction (centredOf S) hp)
    (V : Submodule ℂ PositiveSpan) [Module.Finite ℂ V] :
    Restricted (values L M g₀ K v) V := by
  let σ := centredOf S
  let T := timeShift σ hp
  let P := (move T).toLinearMap.comp (posClass σ hp)
  have d : Dynamics T (vacuum σ hp) := dynamics hr
  have hle : V.map P ≤ LinearMap.range (move T).toLinearMap := by
    rintro _ ⟨y,_,rfl⟩
    exact ⟨posClass σ hp y,rfl⟩
  have := Module.Finite.map V P
  obtain ⟨m,hm,hstep⟩ := finite_rate d _ hle
  refine ⟨m,hm,fun Z hz ε hε => ?_⟩
  have h₀ : obs σ Z 1 ≤ Real.exp (-m)^2 * obs σ Z 0 := by
    rw [readout hr,readout hr,orbit,orbit,Nat.cast_zero,Nat.cast_one,d.zero,← mul_pow]
    exact pow_le_pow_left₀ (norm_nonneg _) (hstep (P Z) ⟨Z,hz,rfl⟩) 2
  have lim := (readout_limit hw Z 1).sub ((readout_limit hw Z 0).const_mul (Real.exp (-m)^2))
  exact (lim.eventually_lt_const ((sub_nonpos.mpr h₀).trans_lt hε)).mono
    fun _ h => (sub_lt_iff_lt_add'.mp h).le

#print axioms strict_on_range
#print axioms finite_rate
#print axioms restricted
end
end Excitation
