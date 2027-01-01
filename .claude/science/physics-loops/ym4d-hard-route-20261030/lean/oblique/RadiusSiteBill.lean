import RadiusLabelMaximum

/-! Group all six positive plaquettes by their common origin and charge a fixed penalty once for each selected site. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Board
open Columns
variable {B : ℕ}

abbrev Direction := {d : Fin 4 × Fin 4 // d.1 < d.2}

def located (x : Site N) (i : Direction) : Face N := ⟨(x,i.val),i.property⟩
def localAction (x : Site N) (U : Field G N) :=
  ∑ i : Direction, energy G U (located x i)
def bill (m : Site N → Bool) (c : ℝ) (U : Field G N) :=
  ∑ x, if m x then c * localAction x U - 3500 else 0
def score (m : Site N → Bool) (c : ℝ) :=
  ∫ U, Real.exp (bill m c U) ∂law G N β

theorem action_sum (U : Field G N) :
    ∑ x, localAction x U = action G U := by
  let e : Site N × Direction ≃ Face N :=
    ⟨fun p => located p.1 p.2,fun f => (f.val.1,⟨f.val.2,f.property⟩),fun _ => rfl,fun _ => rfl⟩
  have h := Equiv.sum_comp e (energy G U)
  rw [Fintype.sum_prod_type] at h
  exact h

theorem bill_cont (m : Site N → Bool) (c : ℝ) : Continuous (bill m c) := by
  apply continuous_finsetSum
  intro x _
  by_cases e : m x
  · simp only [if_pos e]
    exact (continuous_const.mul
      (continuous_finsetSum _ fun _ _ => face_cont G ct _)).sub continuous_const
  simp only [if_neg e]
  exact continuous_const

theorem all_cost (bp : 0 ≤ β) (side : β/2 ≤ 2^N) (b : Bool) :
    score (N:=N) β (fun _ => b) (β/2) ≤ 1 := by
  cases b
  · simp [score,bill]
  have k (U : Field G N) : bill (fun _ => true) (β/2) U =
      β/2 * action G U - 3500 * (N:ℝ)^4 := by
    simp only [bill,↓reduceIte,sum_sub_distrib,← mul_sum,action_sum,
      sum_const,Line.card_sites,nsmul_eq_mul,Nat.cast_pow,mul_comm (3500:ℝ)]
  unfold score
  simp_rw [k,Real.exp_sub]
  rw [integral_div,div_le_one (Real.exp_pos _)]
  have h := action_lm β bp side
  unfold lm at h
  rcases le_or_gt (∫ U, Real.exp (β/2 * action G U) ∂law G N β) 0 with v|v
  · exact v.trans (Real.exp_pos _).le
  exact (Real.log_le_iff_le_exp v).mp h

#print axioms action_sum
#print axioms bill_cont
#print axioms all_cost
end Board
end ObliqueWilson.Time.Staple.Radius
