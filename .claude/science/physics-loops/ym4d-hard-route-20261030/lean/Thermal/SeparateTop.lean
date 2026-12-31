import ShortSteps.Fixed

/-! A bound on the restriction to one hyperplane bounds every
positive eigenvalue slot except the chosen top, including multiplicities.
The normal to the hyperplane need not be an eigenvector. -/

namespace GapChain.Thermal
open Wilson Module.End
open scoped InnerProductSpace
noncomputable section

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]

theorem pair_norm {v w : H} (hv : ‖v‖ = 1) (hw : ‖w‖ = 1) (ho : ⟪v,w⟫_ℂ = 0)
    (a b : ℂ) : ‖a • v + b • w‖^2 = ‖a‖^2 + ‖b‖^2 := by
  have h : ⟪a • v,b • w⟫_ℂ = 0 := by rw [inner_smul_left,inner_smul_right,ho]; ring
  rw [sq,norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero _ _ h,
    norm_smul,norm_smul,hv,hw]
  ring

theorem pair_bound {T : H →L[ℂ] H} {v w Q : H} {θ r : ℝ}
    (hθ : 0 ≤ θ) (hu : θ < 1) (hr : 0 < r)
    (hc : ∀ f : H, ⟪Q,f⟫_ℂ = 0 → ‖T f‖ ≤ θ * ‖T‖ * ‖f‖)
    (hv : ‖v‖ = 1) (hw : ‖w‖ = 1) (ho : ⟪v,w⟫_ℂ = 0)
    (ht : T v = (‖T‖:ℂ) • v) (he : T w = (r:ℂ) • w) :
    r ≤ θ * ‖T‖ := by
  have hpos : 0 < ‖T‖ := by
    have hh := T.le_opNorm w
    rw [he,norm_smul,hw,Complex.norm_real,Real.norm_eq_abs,abs_of_pos hr] at hh
    linarith
  have hne : ⟪Q,v⟫_ℂ ≠ 0 := by
    intro hz
    have hh := hc v hz
    rw [ht,norm_smul,hv,Complex.norm_real,Real.norm_eq_abs,abs_of_pos hpos] at hh
    linarith [mul_lt_mul_of_pos_right hu hpos]
  let a := -⟪Q,w⟫_ℂ / ⟪Q,v⟫_ℂ
  have hf : ⟪Q,a • v + (1:ℂ) • w⟫_ℂ = 0 := by
    unfold a
    rw [inner_add_right,inner_smul_right,inner_smul_right,div_mul_cancel₀ _ hne]
    ring
  have hh := pow_le_pow_left₀ (norm_nonneg _) (hc _ hf) 2
  rw [map_add,map_smul,map_smul,ht,he,smul_smul,smul_smul,
    pair_norm hv hw ho,mul_pow,pair_norm hv hw ho,norm_mul,one_mul,
    Complex.norm_real,Complex.norm_real,Real.norm_eq_abs,Real.norm_eq_abs,
    abs_of_pos hpos,abs_of_pos hr,norm_one] at hh
  have hm := pow_le_pow_left₀ (by positivity : 0 ≤ θ * ‖T‖)
    (mul_le_of_le_one_left hpos.le hu.le) 2
  apply (sq_le_sq₀ hr.le (by positivity)).mp
  linarith only [hh,mul_le_mul_of_nonneg_left hm (sq_nonneg ‖a‖)]

variable [CompleteSpace H]

theorem slot_bound {T : H →L[ℂ] H} (hk : IsCompactOperator T) (hp : T.IsPositive)
    {Q : H} {θ : ℝ} (hθ : 0 ≤ θ) (hu : θ < 1)
    (hc : ∀ f : H, ⟪Q,f⟫_ℂ = 0 → ‖T f‖ ≤ θ * ‖T‖ * ‖f‖)
    {t i : PositiveSlot T} (ht : t.1.val = ‖T‖) (hi : i ≠ t) :
    i.1.val ≤ θ * ‖T‖ := by
  let z (r : {r : ℝ // 0 < r}) : ℂ := r.val
  have hz (r) : z r ≠ 0 := by
    change (r.val : ℂ) ≠ 0
    exact_mod_cast r.property.ne'
  let basis (r) := (nonzero_eigenblock_basis T hk (z r) (hz r)).choose
  let v (j : PositiveSlot T) : H := basis j.1 j.2
  have inj : Function.Injective z := fun _ _ h => Subtype.ext (Complex.ofReal_injective h)
  have on : Orthonormal ℂ v :=
    (hp.isSymmetric.orthogonalFamily_eigenspaces.comp inj).orthonormal_sigma_orthonormal
      (fun r => (basis r).orthonormal)
  have he (j : PositiveSlot T) : T (v j) = (j.1.val:ℂ) • v j :=
    mem_eigenspace_iff.mp (basis j.1 j.2).property
  exact pair_bound hθ hu i.1.property hc (on.1 t) (on.1 i) (on.2 hi.symm)
    (by rw [← ht]; exact he t) (he i)

theorem ratio_bound {T : H →L[ℂ] H} (hk : IsCompactOperator T) (hp : T.IsPositive)
    {Q : H} {θ : ℝ} (hθ : 0 ≤ θ) (hu : θ < 1)
    (hc : ∀ f : H, ⟪Q,f⟫_ℂ = 0 → ‖T f‖ ≤ θ * ‖T‖ * ‖f‖)
    {B : BoxSpectrum} (hB : B.top = ‖T‖)
    {t : PositiveSlot T} (ht : t.1.val = ‖T‖)
    (hen : EnumeratesRatios B (fun i => i.1.val) t) (j : ℕ) :
    B.ratio j ≤ θ := by
  obtain ⟨e,hz,he,hn⟩ := hen
  by_cases hj : j ∈ Set.range e
  · obtain ⟨i,rfl⟩ := hj
    by_cases hi : i = t
    · rwa [hi,hz]
    rw [he i hi,div_le_iff₀ B.top_pos,hB]
    exact slot_bound hk hp hθ hu hc ht hi
  · rwa [hn j hj]

#print axioms pair_norm
#print axioms pair_bound
#print axioms slot_bound
#print axioms ratio_bound
end
end GapChain.Thermal
