import PrepareCayley

/-! Compress an orthogonal projection on finitely many copies of the
Hilbert space. -/
noncomputable section
open Filter Topology
open scoped InnerProductSpace
namespace StressCharge.Preparation

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
open ContinuousLinearMap
variable {J : Type} [Fintype J] [DecidableEq J]

abbrev Copies (J H : Type) := PiLp 2 (fun _ : J => H)

omit [CompleteSpace H] in
def slot (j : J) : H →L[ℂ] Copies J H :=
  LinearMap.mkContinuous
    (⟨⟨fun x => (PiLp.single 2 j x : Copies J H), fun _ _ => PiLp.single_add _ _⟩,by
      intro c x
      ext i
      simp only [PiLp.single_apply,PiLp.smul_apply,RingHom.id_apply]
      split <;> simp⟩ : H →ₗ[ℂ] Copies J H)
    1 fun x => by
      rw [one_mul]
      change ‖(PiLp.single 2 j x : Copies J H)‖ ≤ ‖x‖
      rw [PiLp.norm_single]

omit [CompleteSpace H] in
theorem slot_at (j : J) (x : H) (k : J) : (slot j x) k = if k = j then x else 0 :=
  PiLp.single_apply 2 H j x k

omit [CompleteSpace H] in
theorem slot_norm (j : J) (x : H) : ‖slot j x‖ = ‖x‖ := PiLp.norm_single 2 (fun _ : J => H) j x

omit [CompleteSpace H] in
theorem slot_pair (j : J) (x : H) (y : Copies J H) : ⟪slot j x,y⟫_ℂ = ⟪x,y j⟫_ℂ := by
  rw [PiLp.inner_apply,Finset.sum_eq_single j]
  · simp [slot_at]
  · intro k _ h
    simp [slot_at,h]
  · simp

omit [CompleteSpace H] in
theorem slot_right (j : J) (x : H) (y : Copies J H) : ⟪y,slot j x⟫_ℂ = ⟪y j,x⟫_ℂ := by
  rw [← inner_conj_symm,slot_pair,inner_conj_symm]

variable (P : Submodule ℂ (Copies J H)) [P.HasOrthogonalProjection] (j : J)

def corner : Op H := (PiLp.proj 2 (fun _ : J => H) j).comp (P.starProjection.comp (slot j))

omit [CompleteSpace H] in
theorem corner_apply (x : H) : corner P j x = P.starProjection (slot j x) j := rfl

omit [CompleteSpace H] in
theorem corner_herm : Herm (corner P j) := by
  intro x y
  rw [corner_apply,corner_apply,← slot_right,← slot_pair,P.inner_starProjection_left_eq_right]

omit [CompleteSpace H] in
theorem corner_norm : ‖corner P j‖ ≤ 1 := by
  apply ContinuousLinearMap.opNorm_le_bound _ zero_le_one
  intro x
  rw [one_mul,corner_apply]
  exact (PiLp.norm_apply_le _ _).trans
    ((P.norm_starProjection_apply_le _).trans_eq (slot_norm _ _))

omit [CompleteSpace H] in
theorem corner_compl : 1 - corner P j = corner Pᗮ j := by
  ext x
  rw [_root_.sub_apply,one_apply_eq_self,corner_apply,corner_apply,
    Submodule.starProjection_orthogonal_val]
  simp [slot_at]

omit [CompleteSpace H] in
theorem corner_cost (x : H) {y : Copies J H} (h : slot j x - y ∈ Pᗮ) :
    ‖corner P j x‖ ≤ ‖y‖ := by
  have z : P.starProjection (slot j x - y) = 0 :=
    Submodule.eq_starProjection_of_mem_orthogonal (P.zero_mem) (by rwa [sub_zero])
  rw [map_sub,sub_eq_zero] at z
  rw [corner_apply,z]
  exact (PiLp.norm_apply_le _ _).trans (P.norm_starProjection_apply_le _)

#print axioms corner_herm
#print axioms corner_norm
#print axioms corner_compl
#print axioms corner_cost
end StressCharge.Preparation
