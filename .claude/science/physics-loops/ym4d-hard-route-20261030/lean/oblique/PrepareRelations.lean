import PrepareSlots

/-! Simultaneous weak tests as a closed linear relation. A diagonal
action preserving it together with its adjoint commutes with the
compressed projection. -/
noncomputable section
open Filter Topology
open scoped InnerProductSpace
namespace StressCharge.Preparation

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
open ContinuousLinearMap
variable {J : Type} [Fintype J] [DecidableEq J]

variable (G : Op H → Prop) (W X : J → H)

def rows : Set (Copies (Option J) H) :=
  {v | ∃ (j : J) (C : Op H), G C ∧ v = slot none (C (W j)) - slot (some j) (C (X j))}

def relation := (Submodule.span ℂ (rows G W X))ᗮ

instance relation_projection : (relation G W X).HasOrthogonalProjection := by
  have : CompleteSpace (relation G W X) :=
    (Submodule.span ℂ (rows G W X)).isClosed_orthogonal.completeSpace_coe
  exact Submodule.HasOrthogonalProjection.ofCompleteSpace _

omit [CompleteSpace H] in
theorem relation_iff (y : Copies (Option J) H) :
    y ∈ relation G W X ↔ ∀ (j : J) (C : Op H), G C →
      ⟪C (W j),y none⟫_ℂ = ⟪C (X j),y (some j)⟫_ℂ := by
  rw [relation,Submodule.mem_orthogonal]
  constructor
  · intro h j C g
    have p := h _ (Submodule.subset_span (show slot none (C (W j)) -
      slot (some j) (C (X j)) ∈ rows G W X from ⟨j,C,g,rfl⟩))
    rwa [inner_sub_left,slot_pair,slot_pair,sub_eq_zero] at p
  intro h u hu
  induction hu using Submodule.span_induction with
  | mem v hv =>
    obtain ⟨j,C,g,rfl⟩ := hv
    rw [inner_sub_left,slot_pair,slot_pair,sub_eq_zero]
    exact h j C g
  | zero => exact inner_zero_left _
  | add _ _ _ _ i k => rw [inner_add_left,i,k,add_zero]
  | smul r _ _ i => rw [inner_smul_left,i,mul_zero]

def diagOp (A : Op H) (y : Copies J H) : Copies J H := WithLp.toLp 2 fun j => A (y j)

omit [CompleteSpace H] [Fintype J] [DecidableEq J] in
theorem diag_apply (A : Op H) (y : Copies J H) (j : J) : diagOp A y j = A (y j) := rfl

omit [CompleteSpace H] in
theorem diag_slot (A : Op H) (j : J) (x : H) : diagOp A (slot j x) = slot j (A x) := by
  ext k
  rw [diag_apply,slot_at,slot_at]
  split <;> simp

omit [DecidableEq J] in
theorem diag_pair (A : Op H) (y z : Copies J H) :
    ⟪diagOp A y,z⟫_ℂ = ⟪y,diagOp (adjoint A) z⟫_ℂ := by
  simp only [PiLp.inner_apply,diag_apply,adjoint_inner_right]

variable {G} (prod : ∀ A B : Op H, G A → G B → G (A*B))
  (closed : ∀ A : Op H, G A → G (adjoint A))

include prod closed in
theorem relation_preserved {A : Op H} (h : G A)
    (v : Copies (Option J) H) (hv : v ∈ relation G W X) :
    diagOp A v ∈ relation G W X := by
  rw [relation_iff] at hv ⊢
  intro j C p
  have e := hv j _ (prod _ _ (closed A h) p)
  simp only [mul_apply_eq_comp,adjoint_inner_left] at e
  exact e

include prod closed in
theorem relation_commutes {A : Op H} (h : G A) :
    Commute (corner (relation G W X) none) A := by
  let P := relation G W X
  have e (v : Copies (Option J) H) :
      P.starProjection (diagOp A v) = diagOp A (P.starProjection v) := by
    apply Submodule.eq_starProjection_of_mem_of_inner_eq_zero
    · exact relation_preserved W X prod closed h _ (P.starProjection_apply_mem _)
    intro y hy
    rw [inner_sub_left,diag_pair,diag_pair,← inner_sub_left]
    exact Submodule.starProjection_inner_eq_zero _ _
      (relation_preserved W X prod closed (closed _ h) y hy)
  rw [Commute,SemiconjBy]
  ext x
  simp only [mul_apply_eq_comp,corner_apply,← diag_slot]
  exact congrArg (fun z : Copies (Option J) H => z none) (e (slot none x))

#print axioms relation_iff
#print axioms relation_preserved
#print axioms relation_commutes
end StressCharge.Preparation
