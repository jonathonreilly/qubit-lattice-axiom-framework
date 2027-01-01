import Thermal.ConditionalSquare
import Thermal.OrderedSum

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section

variable {R : Box} {k p : PairFn (Slice R)}

def pairSquare (k : PairFn (Slice R)) (hk : StrictAmp k) (f e : Edge R) :=
  amplitudeError k (recoupled f e k hk)

def innerSquares (s : List (Edge R)) (e : Edge R) (k : PairFn (Slice R)) (hk : StrictAmp k) :=
  along s fun u f => pairSquare (omitFirst u k) (omitFirst_pos u hk) f e

def squareSum (s l : List (Edge R)) (k : PairFn (Slice R)) (hk : StrictAmp k) :=
  along l fun v e => innerSquares s e (hideAll v k) (hide_positive v hk)

theorem square_inner (s : List (Edge R)) (e : Edge R) (hk : StrictAmp k)
    (hf : finalOnly (omitFirst s k)) :
    triangleCost k (reweight e k (omitFirst s k) (omitFirst_pos s hk)) ≤
      4 * innerSquares s e k hk := by
  induction s generalizing k with
  | nil =>
    change triangleCost k (reweight e k k hk) ≤ 4*0
    rw [reweight_same e hk,triangle_self,mul_zero]
  | cons f s ih =>
    refine (square_front f e hk (omitFirst_pos (f::s) hk) hf).trans ?_
    rw [innerSquares,along,mul_add,add_comm]
    exact add_le_add le_rfl (ih (front_pos f hk) hf)

theorem omit_hidden (s : List (Edge R)) (e : Edge R) (hk : StrictAmp k) :
    omitFirst s (hidden e k) = hidden e (omitFirst s k) := by
  induction s generalizing k with
  | nil => rfl
  | cons f s ih =>
    change omitFirst s (front f (hidden e k)) = hidden e (omitFirst s (front f k))
    rw [front_hidden f e hk]
    exact ih (front_pos f hk)

theorem square_outer (s l : List (Edge R)) (hk : StrictAmp k)
    (hf : finalOnly (omitFirst s k)) {u : C(Slice R,ℝ)} (hu : StrictAmp (firstWeight u)) :
    triangleCost k (firstWeight u * omitFirst s k) ≤
      triangleCost (hideAll l k) (firstWeight u * hideAll l (omitFirst s k)) +
        16 * squareSum s l k hk := by
  induction l generalizing k with
  | nil =>
    simp [squareSum,along,hideAll]
  | cons e l ih =>
    have hp := omitFirst_pos s hk
    have ht : StrictAmp (firstWeight u * omitFirst s k) := fun z => mul_pos (hu z) (hp z)
    have he := pull_fixed e hp hu (fun _ _ => rfl)
    have hw (z) : reweight e k (omitFirst s k) hp z =
        hidden e k z * (firstWeight u * omitFirst s k) z /
          hidden e (firstWeight u * omitFirst s k) z := by
      rw [he]
      simp only [reweight,ContinuousMap.coe_mk,ContinuousMap.mul_apply]
      have ha := hu z
      have hb := hidden_pos e hp z
      field_simp
    have ha := (amplitude_floor hk (reweight_pos e hk hp)).trans (square_inner s e hk hf)
    have hh : finalOnly (omitFirst s (hidden e k)) := by
      rw [omit_hidden s e hk]
      exact hide_final [e] hf
    have hj := ih (hidden_pos e hk) hh
    rw [omit_hidden s e hk] at hj
    refine (triangle_step e hk ht hw).trans ?_
    rw [he,hideAll,hideAll,squareSum,along,mul_add]
    change _ ≤ _ + (16 * innerSquares s e k hk + 16 * squareSum s l (hidden e k) (hidden_pos e hk))
    rw [add_comm (16 * innerSquares s e k hk),← add_assoc]
    exact add_le_add hj (by linarith only [ha])

#print axioms square_inner
#print axioms omit_hidden
#print axioms square_outer
end
end GapChain.Thermal
