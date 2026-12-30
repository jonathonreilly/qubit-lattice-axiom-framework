import WilsonScreenRange

/-!
A reversible jump and its first difference form. The probability
of accepting the forward proposal is w(TU)/(w(U)+w(TU)).
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response.Screen
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ)
attribute [local instance] countable prob
variable (p : Face N) (i : Move)

@[simp] theorem reverse_twice : reverse (reverse i) = i := by
  simp only [reverse,Bool.not_not]

def accept : Obs G N :=
  let r := rel β p (reverse i)
  ⟨fun U => r U / (1+r U),r.continuous.div (continuous_const.add r.continuous)
    fun U => (add_pos one_pos (rel_pos β p (reverse i) U)).ne'⟩

def jump (f : Obs G N) := f - moved β p i f
def flux (f : Obs G N) := accept β p i * jump β p i f
def force (f : Obs G N) := flux β p i f + flux β p (reverse i) f

theorem accept_nn (U : Field G N) : 0 ≤ accept β p i U :=
  (div_pos (rel_pos _ _ _ _) (add_pos one_pos (rel_pos _ _ _ _))).le

theorem balance (U : Field G N) :
    rel β p i U * accept β p i (rot β p (reverse i) U) = accept β p (reverse i) U := by
  have a : 0 < weight β U := Real.exp_pos _
  have b : 0 < weight β (rot β p (reverse i) U) := Real.exp_pos _
  have c : rot β p i (rot β p (reverse i) U) = U := by
    simpa only [reverse_twice] using unrot β p (reverse i) U
  simp only [accept,rel,ContinuousMap.coe_mk,reverse_twice,c]
  field_simp
  exact add_comm _ _

theorem reflect_flux (f : Obs G N) : push β p i (flux β p i f) = -flux β p (reverse i) f := by
  ext U
  have c : rot β p i (rot β p (reverse i) U) = U := by
    simpa only [reverse_twice] using unrot β p (reverse i) U
  simp only [push,moved,flux,jump,ContinuousMap.coe_mk,ContinuousMap.mul_apply,
    ContinuousMap.neg_apply,ContinuousMap.sub_apply,c]
  rw [← mul_assoc,balance]
  ring

theorem form (f g : Obs G N) :
    test (law G N β) (force β p i f) g =
      test (law G N β) (flux β p i f) (jump β p i g) := by
  have h := move_pair β p i (flux β p i f) g (g := 1) (fun _ _ _ => rfl)
  rw [reflect_flux,mul_one,mul_one,map_neg] at h
  rw [symmetry,force,map_add,jump,map_sub,symmetry _ (flux _ _ _ _) g,
    symmetry _ (flux _ _ _ _) (moved _ _ _ _),← h]
  ring

theorem invisible (f : Obs G N) {g : Obs G N} (h : outside p g) :
    test (law G N β) (force β p i f) g = 0 := by
  have e : moved β p i g = g := by
    ext U
    exact (h U _ (unchanged _ _ _ _ _ U)).symm
  rw [form,jump,e,sub_self,map_zero]

#print axioms balance
#print axioms reflect_flux
#print axioms form
#print axioms invisible
end ObliqueWilson.Response.Screen
