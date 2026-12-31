import WilsonSliceSusceptibility

/-!
Use only even displacements. This keeps the sign of the
alternating mode arbitrary and costs a factor of two.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Columns
open Fold Wave Response
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

variable {B : ℕ} (per : N = 2*B)
def block (B : ℕ) (f : ZMod N → Obs G N) (u : ZMod N) :=
  ∑ d ∈ range B, f (u+2*d)

include per

theorem sweep (f : ZMod N → ℝ) :
    (∑ t, f t) = ∑ d ∈ range B, (f (2*d) + f (2*d+1)) := by
  have a : (∑ k ∈ range N, f k) = ∑ t, f t := by
    apply sum_bij (fun (k : ℕ) _ => (k : ZMod N)) (fun _ _ => mem_univ _)
    · intro i hi j hj e
      rw [mem_range] at hi hj
      simpa only [ZMod.val_natCast,Nat.mod_eq_of_lt hi,Nat.mod_eq_of_lt hj] using congrArg ZMod.val e
    · intro t _
      exact ⟨t.val,mem_range.mpr t.val_lt,ZMod.natCast_zmod_val t⟩
    · intro _ _; rfl
  have h (m : ℕ) :
      (∑ k ∈ range (2*m), f k) = ∑ d ∈ range m, (f (2*d) + f (2*d+1)) := by
    induction m with
    | zero => simp
    | succ m ih =>
      rw [Nat.mul_succ,sum_range_succ,sum_range_succ,sum_range_succ,ih]
      push_cast
      abel
  rw [← a,show range N = range (2*B) by rw [per],h]

omit [NeZero N] in
theorem periodic (f : ZMod N → Obs G N) (u : ZMod N) (k : ℕ) :
    block B f (u+2*k) = block B f u := by
  have top : (2:ZMod N) * B = 0 := by
    rw [← Nat.cast_ofNat (n:=2),← Nat.cast_mul,← per,ZMod.natCast_self]
  have step (z : ZMod N) : block B f (z+2) = block B f z := by
    let g := fun d : ℕ => f (z+2*d)
    have e : block B f (z+2) = ∑ d ∈ range B, g (d+1) := by
      apply sum_congr rfl
      intro i _
      unfold g
      push_cast
      ring_nf
    have a := sum_range_succ' g B
    rw [sum_range_succ,show g B = f z by simp [g,top]] at a
    have c : g 0 = f z := by simp [g]
    rw [c] at a
    rw [e]
    exact (add_right_cancel a).symm
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Nat.cast_succ,mul_add,mul_one,← add_assoc,step,ih]

theorem diagonal_sum (f : ZMod N → Obs G N) :
    ∑ d ∈ range B, ∑ t, bil β (f t) (f (t+2*d)) =
      Q β (block B f 0) + Q β (block B f 1) := by
  rw [sum_comm]
  simp_rw [← map_sum]
  change ∑ t, bil β (f t) (block B f t) = _
  rw [sweep per, sum_add_distrib]
  unfold Q
  conv_rhs =>
    lhs
    rw [block,bil_sum]
  conv_rhs =>
    rhs
    rw [block,bil_sum]
  apply congrArg₂ (· + ·)
  · apply sum_congr rfl
    intro d _
    simpa only [block,zero_add] using congrArg (bil β (f (0+2*d))) (periodic per f 0 d)
  · apply sum_congr rfl
    intro d _
    rw [add_comm _ (1:ZMod N)]
    exact congrArg (bil β _) (periodic per f 1 d)

theorem retain (f : ZMod N → Obs G N) :
    Q β (∑ t, f t) ≤ 2 * ∑ d ∈ range B, ∑ t, bil β (f t) (f (t+2*d)) := by
  let a := block B f 0
  let b := block B f 1
  have e : (∑ t, f t) = a+b := by
    ext U
    simp only [a,b,block,ContinuousMap.sum_apply,ContinuousMap.add_apply]
    rw [sweep per (fun t => f t U),sum_add_distrib]
    simp only [zero_add,add_comm (1:ZMod N)]
  rw [e,diagonal_sum β per]
  change Q β (a+b) ≤ 2 * (Q β a + Q β b)
  have p := two β a b
  unfold Q at *
  rw [map_add,sym β (a+b) a,sym β (a+b) b,map_add,map_add,sym β b a]
  linarith

#print axioms sweep
#print axioms periodic
#print axioms retain

end ObliqueWilson.Time.Columns
