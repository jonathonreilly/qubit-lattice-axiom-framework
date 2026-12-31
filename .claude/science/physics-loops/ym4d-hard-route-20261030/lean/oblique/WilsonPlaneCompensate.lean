import WilsonPlaneSurface

/-! Compensated simultaneous changes preserve the full partition
function, including when their origins lie on different planes. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Patch
open Fold Wave Split Strip Junction

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)
variable (r : Fin 4 → G.Carrier) (δ : ℝ)

omit [SecondCountableTopology G.Carrier] in
theorem unchanged (D : Finset (Face N)) (x : Site N)
    (far : ∀ p ∈ D, x ∉ Local.nbr p.val.1) (U : Field G N) :
    (∏ p ∈ D, Junction.factor ct β r δ p.val.1) (changeLinks r x U) =
      (∏ p ∈ D, Junction.factor ct β r δ p.val.1) U := by
  rw [ContinuousMap.prod_apply,ContinuousMap.prod_apply]
  apply prod_congr rfl
  intro p hp
  simp only [Junction.factor,ContinuousMap.add_apply,ContinuousMap.smul_apply,
    ContinuousMap.sub_apply,ContinuousMap.one_apply,
    relative_far ct β r p.val.1 (far p hp) (Junction.fixed r x U)]

theorem no_cost (D : Finset (Face N)) (sep : Response.spaced D) :
    (∫ U, (wt (N:=N) ct β * ∏ p ∈ D, Junction.factor ct β r δ p.val.1) U ∂base G N) =
      Split.Z G N β := by
  induction D using Finset.induction_on with
  | empty => rw [prod_empty,mul_one]; rfl
  | @insert p D hp ih =>
    let x := p.val.1
    let f := ∏ y ∈ D, Junction.factor ct β r δ y.val.1
    let g := wt (N:=N) ct β * f
    have far : ∀ y ∈ D, x ∉ Local.nbr y.val.1 := fun y hy =>
      sep y (mem_insert_of_mem hy) p (mem_insert_self _ _) (fun e => hp (e ▸ hy))
    have eq (U : Field G N) :
        (g * Junction.factor ct β r δ x) U = g U + δ*(g U - g (changeLinks r x U)) := by
      have a : f (changeLinks r x U) = f U := unchanged ct β r δ D x far U
      have b : wt ct β U * relative ct β r x U = wt ct β (changeLinks r x U) :=
        mul_div_cancel₀ _ (Real.exp_pos _).ne'
      simp only [g,ContinuousMap.mul_apply,a,Junction.factor,ContinuousMap.add_apply,
        ContinuousMap.one_apply,ContinuousMap.smul_apply,ContinuousMap.sub_apply,
        smul_eq_mul,← b]
      ring
    have i := integrable (base G N) g.continuous
    have j : Integrable (fun U => g (changeLinks r x U)) (base G N) :=
      integrable (base G N) (g.continuous.comp (change_cont r x))
    rw [prod_insert hp,mul_comm (Junction.factor _ _ _ _ _),← mul_assoc]
    change (∫ U, (g * Junction.factor ct β r δ x) U ∂base G N) = _
    simp_rw [eq]
    rw [integral_add i ((i.sub' j).const_mul _),integral_const_mul,integral_sub i j,
      change_int,sub_self,mul_zero,add_zero]
    exact ih (fun i hi j hj => sep i (mem_insert_of_mem hi) j (mem_insert_of_mem hj))

#print axioms no_cost
end ObliqueWilson.Time.Information.Patch
