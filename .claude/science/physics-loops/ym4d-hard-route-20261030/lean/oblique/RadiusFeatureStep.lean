import RadiusReflectionForm

/-! One factor of the seam coupling is a sum of positive contributions, for any retained reflection-positive density. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Seam
open LinkMirror Overlap.Two

variable {B : ℕ} {D F : Fn N} {ι : Type} [Fintype ι] (X : ι → Fn N)
  (u : ∀ i, Upper B (X i))

def layer (D : Fn N) (n : ℕ) : Fn N := fun U => coupling X U ^ n * D U

omit [NeZero N] in
theorem reflect_coupling (U : Field G N) : coupling X (J U) = coupling X U := by
  unfold coupling
  simp only [twice]
  exact sum_congr rfl fun _ _ => mul_comm _ _

omit [NeZero N] in
theorem layer_zero (D : Fn N) : layer X D 0 = D := by
  ext
  simp [layer]

include u

theorem layer_step (d : Continuous D) (a : Upper B F) (k : ℕ) :
    energy (layer X D (k+1)) F =
      ∑ i, energy (layer X D k) (fun U => X i U * F U) := by
  have c : Continuous (layer X D k) :=
    ((coupling_cont X (fun i => (u i).c)).pow k).mul d
  let A := fun i U => layer X D k U * (X i U * F U * (X i (J U) * F (J U)))
  have e (U) : layer X D (k+1) U * (F U * F (J U)) = ∑ i, A i U := by
    rw [layer,pow_succ,show coupling X U = ∑ i, X i U * X i (J U) from rfl,
      mul_sum,sum_mul,sum_mul]
    apply sum_congr rfl
    intro i _
    unfold A layer coupling
    ring
  have ca (i) : Continuous (A i) :=
    c.mul (((u i).mul a).c.mul (((u i).mul a).c.comp J_cont))
  unfold energy
  simp_rw [e]
  exact integral_finsetSum _ (fun i _ =>
    (ca i).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))

theorem layer_rp (z : RP B D) (k : ℕ) : RP B (layer X D k) := by
  induction k with
  | zero => rwa [layer_zero]
  | succ k h =>
    refine ⟨((coupling_cont X (fun i => (u i).c)).pow _).mul z.c,?_,?_⟩
    · intro U
      rw [layer,layer,reflect_coupling,z.eq]
    intro F a
    rw [layer_step X u z.c a]
    exact sum_nonneg fun i _ => h.pos _ ((u i).mul a)

#print axioms reflect_coupling
#print axioms layer_zero
#print axioms layer_step
#print axioms layer_rp
end Seam
end ObliqueWilson.Time.Staple.Radius
