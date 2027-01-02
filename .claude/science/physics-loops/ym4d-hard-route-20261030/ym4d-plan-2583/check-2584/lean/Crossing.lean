import Std

namespace Crossing

-- Number of usable sizes strictly before j.
def credits (usable : Nat → Bool) : Nat → Nat
  | 0 => 0
  | j+1 => credits usable j + if usable j then 1 else 0

-- A finite prefix of entries. 'reached j k' means the j-th entry has
-- reached at least the k-th clock mark. The analytic premise rules out
-- leaving a usable box inside its own assigned coupling strip.
theorem entry_marks (usable : Nat → Bool) (reached : Nat → Nat → Prop) (last : Nat)
    (start : reached 0 0)
    (later : ∀ j k, j < last → reached j k → reached (j+1) k)
    (strip : ∀ j, j < last → usable j = true → reached j (credits usable j) →
      reached (j+1) (credits usable j + 1)) :
    ∀ j, j ≤ last → reached j (credits usable j) := by
  intro j
  induction j with
  | zero =>
    intro _
    exact start
  | succ j ih =>
    intro hj
    have h := ih (by omega)
    cases hu : usable j with
    | false => simpa only [credits, hu, Bool.false_eq_true, ite_false, Nat.add_zero]
                 using later j (credits usable j) (by omega) h
    | true => simpa only [credits, hu, ite_true] using strip j (by omega) hu h
#print axioms entry_marks

-- If both component tests use the same clock, count only their intersection.
theorem joint_count (a b : Nat → Bool) (j : Nat) :
    credits a j + credits b j ≤ j + credits (fun i => a i && b i) j := by
  induction j with
  | zero => simp [credits]
  | succ j ih =>
    cases ha : a j <;> cases hb : b j <;>
      simp only [credits, ha, hb, Bool.and_true, Bool.and_false, ite_true,
        Bool.false_eq_true, ite_false] <;> omega
#print axioms joint_count

-- Integer clearance of the density calculation on an arbitrary finite prefix.
theorem cost (a b : Nat → Bool) (last budget num den excess : Nat)
    (available : credits (fun i => a i && b i) last ≤ budget)
    (density : num * last ≤ den * credits (fun i => a i && b i) last + excess) :
    num * last ≤ den * budget + excess := by
  exact Nat.le_trans density (Nat.add_le_add_right (Nat.mul_le_mul_left den available) excess)
#print axioms cost

end Crossing
