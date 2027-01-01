import RadiusPatchCover

/-! A common bound for the four coefficients needed for the Taylor argument. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Seam
open LinkMirror Overlap.Two

open Local Tube
variable {B : ℕ} (per : N = 2*B) (size : 4 ≤ B)

def sheet (U : Field G N) := ∑ p ∈ patch N, traceFace p U
def test (k : ℕ) (U : Field G N) := loopTrace U * sheet U ^ k

def budget : ℝ := cost4 * (4^240 * cost4)^3

theorem budget_pos : 0 < budget := by
  have h := lt_of_lt_of_le zero_lt_one cost4_pos
  unfold budget
  positivity

theorem sheet_bound (U : Field G N) : |sheet U| ≤ 240 := by
  refine (abs_sum_le_sum_abs _ _).trans ?_
  refine (sum_le_sum (s:=patch N) (fun p _ => trace_bound p U)).trans ?_
  rw [sum_const,nsmul_eq_mul,mul_one]
  exact_mod_cast count_patch N

theorem sheet_cont : Continuous (sheet (N:=N)) :=
  continuous_finsetSum _ (fun p _ => continuous_const.sub (face_cont G ct p))

def ground (N : ℕ) : Face N := ⟨(0,0,1),show (0:Fin 4) < 1 by decide⟩

omit [NeZero N] in
theorem ground_trace (U : Field G N) : traceFace (ground N) U = loopTrace U := by
  rw [traceFace,YangMills.Wilson.energy,sub_sub_cancel]
  simp only [ground,loopTrace,plaquette,Shear.edge,offset,↓reduceIte,zero_add]

theorem ground_mem : ground N ∈ patch N := by
  classical
  exact mem_filter.mpr ⟨mem_univ _,self_stem (by simp [ground,origins]),rfl,by
    simp [ground,LinkMirror.temporal]⟩

include per size
theorem test_price {k : ℕ} (h : k ≤ 3) :
    Price B (selected B (marks N)) (4+4*k) budget (test k) := by
  have u := selected_upper per (marks N)
  have w (p : Face N) (m : p ∈ patch N) :=
    trace_price _ u p (covers_patch per size p m)
  have l := w _ ground_mem
  rw [show traceFace (ground N) = loopTrace from funext ground_trace] at l
  have c := zero_le_one.trans cost4_pos
  have p : Price B (selected B (marks N)) 4 (4^240*cost4) sheet :=
    (prices u (patch N) traceFace c w).relax u
      (mul_le_mul_of_nonneg_right (pow_le_pow_right₀ (by norm_num) (count_patch N)) c)
  exact (Price.mul u l (Price.power u p k)).relax u (mul_le_mul_of_nonneg_left
    (pow_le_pow_right₀ (one_le_mul_of_one_le_of_one_le (one_le_pow₀ (by norm_num)) cost4_pos) h) c)


#print axioms budget_pos
#print axioms sheet_bound
#print axioms sheet_cont
#print axioms ground_trace
#print axioms test_price
end Seam
end ObliqueWilson.Time.Staple.Radius
