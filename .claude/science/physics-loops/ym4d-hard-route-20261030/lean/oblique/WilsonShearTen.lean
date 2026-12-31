import WilsonShearSixth
import WilsonShearEquivalence

/-! A numerical consequence of relative matching alone. Even
without a physical charge, some doubling in every late block
of ten has a drop by more than 32 at all sufficiently fine meshes. -/
noncomputable section
open MeasureTheory Real Finset StressCharge
namespace ObliqueWilson.Time.Shear.Smear
variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α}
open Filter Topology Wave.Band.Transverse
variable {A : Axis} {D : ℕ} (P : Rotation A D) (K : Momentum p) (L : Mesh)

theorem ten_steps (live : p.law.μ ≠ 0) (j : ℕ) :
    32^10 * M K (R (j+10)) < M K (R j) := by
  have a : R (j+10) = 1024 * R j := by unfold R; rw [pow_add]; ring
  have b := R_pos j
  have c := comparison K b (show 3*R j ≤ R (j+10) by rw [a]; linarith)
  have h := M_pos K live b
  rw [a] at c ⊢
  apply lt_of_mul_lt_mul_left _ (show 0 ≤ R j ^ 6 by positivity)
  linarith only [c,mul_pos (show 0 < R j ^ 6 by positivity) h]

theorem some_step (live : p.law.μ ≠ 0) (j : ℕ) :
    ∃ k < 10, 32 * M K (R (j+k+1)) < M K (R (j+k)) := by
  by_contra! bad
  have run (m : ℕ) (hm : m ≤ 10) : M K (R j) ≤ 32^m * M K (R (j+m)) := by
    induction m with
    | zero => simp
    | succ m ih =>
      refine (ih (by omega)).trans ?_
      rw [pow_succ,mul_assoc,← Nat.add_assoc]
      exact mul_le_mul_of_nonneg_left (bad m hm) (by positivity)
  exact (not_le.mpr (ten_steps K live j)) (run 10 le_rfl)

theorem conditional_block (live : p.law.μ ≠ 0) (adj : Adjacent K L) :
    ∀ᶠ j in atTop, ∃ k < 10, ∀ᶠ n in atTop, 32 * raw L n (j+k+1) < raw L n (j+k) := by
  obtain ⟨J,hJ⟩ := eventually_atTop.1 adj
  filter_upwards [eventually_ge_atTop J] with j hj
  obtain ⟨k,hk,e⟩ := some_step K live j
  obtain ⟨w,hw,h₀,h₁⟩ := hJ (j+k) (by omega)
  refine ⟨k,hk,?_⟩
  filter_upwards [(h₁.const_mul 32).eventually_lt h₀ e] with n hn
  apply lt_of_mul_lt_mul_left _ (hw n)
  linarith only [hn]

#print axioms ten_steps
#print axioms some_step
#print axioms conditional_block
end ObliqueWilson.Time.Shear.Smear
