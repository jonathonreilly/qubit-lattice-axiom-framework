import WilsonShearResolvent

/-! Compare two different lengths on one spatial coordinate.
Eliminating the common source gives one translated linear combination. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)
namespace Smear
variable {t B : ℕ}

theorem move_sum (v : Site N) (c : Site N → ℝ) (f : Obs G N) :
    tr v (expand c f) = expand (fun x => c (x-v)) f := by
  rw [Columns.expand,map_sum,Columns.expand,← Equiv.sum_comp (Equiv.subRight v)]
  apply sum_congr rfl
  intro x _
  change tr v (c (x-v) • tr (x-v) f) = _
  rw [map_smul,← tr_add,add_sub_cancel]

theorem op (v : Site N) (s : ℝ) (c : Site N → ℝ) (f : Obs G N) :
    (s+1) • expand c f - s • tr v (expand c f) =
    expand (fun x => (s+1)*c x - s*c (x-v)) f := by
  rw [move_sum]
  simp only [Columns.expand,smul_sum,← sum_sub_distrib,sub_smul,mul_smul]

theorem same_source (N : ℕ) [NeZero N] {i : Fin 4} (hi : i ≠ 2)
    {S T : Fin 4 → ℕ} (eq : ∀ j, j ≠ i → S j = T j) :
    tr (Pi.single i 1) ((T i:ℝ) • field N T - (S i:ℝ) • field N S) =
      ((T i:ℝ)+1) • field N T - ((S i:ℝ)+1) • field N S := by
  have swap (a b c d : Obs G N) (h : c-a=d-b) : a-b=c-d := by
    rw [← sub_eq_zero] at h ⊢
    rw [show a-b-(c-d) = -(c-a-(d-b)) by abel,h,neg_zero]
  rw [map_sub,map_smul,map_smul]
  apply swap
  rw [field,field,op,op]
  congr 1
  funext x
  rw [remove hi,remove hi]
  congr 1
  exact prod_congr rfl fun j h => by rw [eq j (mem_erase.mp h).1]

theorem shifted (v : Site N) (f : Obs G N) (d : ℕ) :
    V β (tr v f) d = V β f d := by
  unfold V Columns.cross Columns.slide
  rw [← tr_add,add_comm,tr_add,Columns.invariant]

theorem quadratic (x y : Obs G N) (a b : ℝ) (d : ℕ) :
    V β (a • x - b • y) d =
      a^2 * V β x d + b^2 * V β y d +
        a*b*(V β (x-y) d - V β x d - V β y d) := by
  have q (u : Obs G N) : bil β (a • x - b • y) u =
      a * bil β x u - b * bil β y u := by
    rw [Columns.sym,map_sub,map_smul,map_smul,Columns.sym β u x,Columns.sym β u y]
    rfl
  have r (u : Obs G N) : bil β (x-y) u = bil β x u - bil β y u := by
    rw [Columns.sym,map_sub,Columns.sym β u x,Columns.sym β u y]
  simp only [V,Columns.cross,q,r,map_sub,map_smul,smul_eq_mul]
  ring

#print axioms move_sum
#print axioms same_source
#print axioms shifted
#print axioms quadratic
end Smear
end ObliqueWilson.Time.Shear
