import WilsonShearFactor

/-! Resolve a time loss into a sum of squared changes of
predictions on a common pair of walls. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)
namespace Smear
variable {t B : ℕ}

theorem rectangle (g : ℕ → ℝ) (a h k : ℕ) :
    (∑ i ∈ range h, ∑ j ∈ range k,
      ((g (a+i+j)-g (a+i+j+1)) - (g (a+i+j+1)-g (a+i+j+2)))) =
      (g a - g (a+h)) - (g (a+k) - g (a+k+h)) := by
  have r (i : ℕ) : (∑ j ∈ range k,
      ((g (a+i+j)-g (a+i+j+1)) - (g (a+i+j+1)-g (a+i+j+2)))) =
      (g (a+i)-g (a+(i+1))) - (g (a+k+i)-g (a+k+(i+1))) := by
    have t := sum_range_sub' (fun j => g (a+i+j) - g (a+i+j+1)) k
    simpa only [Nat.add_zero,← Nat.add_assoc,show a+i+k = a+k+i by omega] using t
  simp only [r]
  rw [sum_sub_distrib,sum_range_sub' (fun i => g (a+i)),sum_range_sub' (fun i => g (a+k+i))]
  simp

variable {d a b : ℕ} (per : N = 2*B) (low : 4 ≤ d) (high : d+4 ≤ B)
  (f : Obs G N)

def delta (s : ℕ) :=
  predictAt β per low high f s - predictAt β per low high f (s+2)

theorem increment (hf : f ∈ oddSlab) {s : ℕ} (lo : 4 ≤ s) (hi : s+2 ≤ d) :
    Q β (delta β per low high f s) =
      (V β f (2*s) - V β f (2*(s+1))) -
      (V β f (2*(s+1)) - V β f (2*(s+2))) := by
  let x := predictAt β per low high f s
  let y := predictAt β per low high f (s+2)
  have e : Q β (x-y) = Q β x + Q β y - 2 * bil β x y := by
    rw [Q,map_sub,Columns.sym β (x-y) x,Columns.sym β (x-y) y,map_sub,map_sub,Columns.sym β y x]
    unfold Q
    ring
  unfold x y at e
  rw [delta,e,diagonal β per low high hf lo (by omega),diagonal β per low high hf
    (by omega) hi,Shear.gram β per low high hf lo (by omega) (by omega) hi,
    show s+(s+2) = 2*(s+1) by omega]
  ring

include per in
theorem mirror_even (n : ℕ) (hn : n ≤ B) :
    V β f (2*(B-n)) = V β f (2*n) := by
  have e := Columns.reverse β per f n hn
  simp only [V,Nat.cast_mul,Nat.cast_ofNat]
  exact congrArg Neg.neg e

#print axioms rectangle
#print axioms increment
#print axioms mirror_even
end Smear
end ObliqueWilson.Time.Shear
