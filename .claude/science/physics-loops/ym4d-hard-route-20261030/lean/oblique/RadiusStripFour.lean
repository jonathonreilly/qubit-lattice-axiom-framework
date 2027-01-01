import RadiusStripBox

/-! Spread one exponential through all four directions of the finite even lattice. -/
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

variable {a b : Fin 4} (h : a < b)

def plaque (h : a < b) (x : Site N) : Face N := ⟨(x,a,b),h⟩
def patch (s : Finset (Fin 4)) (U : Field G N) :=
  ∑ x ∈ box N s, energy G U (plaque h x)

variable (per : N = 2*B) (c : ℝ) (cp : 0 ≤ c)
include per cp

theorem expand_box (s : Finset (Fin 4)) :
    (N:ℝ)^s.card * lm β (fun U : Field G N => c * energy G U (plaque h 0)) ≤
      lm β (fun U : Field G N => 2^s.card * c * patch h s U) := by
  induction s using Finset.induction_on with
  | empty => simp [patch,box_empty]
  | @insert j s hj ih =>
    have y := axis_bound β j (box N s) (plaque h) (2^s.card * c) per
      (fun _ hx => mem_box.mp hx j hj) (by positivity)
    have t (U : Field G N) :
        ∑ r : ZMod N, ∑ x ∈ box N s,
          energy G U (addSite (Pi.single j r) (plaque h x)) =
        patch h (insert j s) U := box_step hj (fun x => energy G U (plaque h x))
    simp_rw [t] at y
    rw [card_insert_of_notMem hj,pow_succ',mul_assoc,pow_succ',mul_assoc]
    exact (mul_le_mul_of_nonneg_left ih (Nat.cast_nonneg N)).trans y

theorem full_box :
    (N:ℝ)^4 * lm β (fun U : Field G N => c * energy G U (plaque h 0)) ≤
      lm β (fun U : Field G N => 16 * c * ∑ x : Site N, energy G U (plaque h x)) := by
  simpa [patch,box_full,show (2:ℝ)^4 = 16 by norm_num] using expand_box β h per c cp univ

#print axioms expand_box
#print axioms full_box
end Board
end ObliqueWilson.Time.Staple.Radius
