import RecoveryObstruction

/-! A fixed scalar comparison, separate from the Wilson measure.
On a circle the two directions use the same inverse eighth power
at every distance and at every cutoff. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear
namespace Circle
variable {N B : ℕ} [NeZero N]

def arm (m : ℕ) := 1 / (6*(m:ℝ)^8)
def wrap (z : ZMod N) := if z = 0 then 0 else arm z.val + arm (N-z.val)
def K (x y : ZMod N) := (if x = y then 1 else 0) - wrap (y-x)

theorem arm_nn (m : ℕ) : 0 ≤ arm m := by unfold arm; positivity

theorem arm_sum (m : ℕ) : ∑ i ∈ range m, arm i ≤ 1/3 := by
  have a (n : ℕ) : (∑ i ∈ range (n+1), arm i) + 1/(3*(n+1:ℝ)) ≤ 1/3 := by
    induction n with
    | zero => norm_num [arm]
    | succ n ih =>
      rw [sum_range_succ,Nat.cast_succ]
      have h : arm (n+1) + 1/(3*((n+1:ℝ)+1)) ≤ 1/(3*(n+1:ℝ)) := by
        have w := le_self_pow₀ (show 1 ≤ (n+1:ℝ) by simp) (show (7:ℕ) ≠ 0 by decide)
        rw [arm,Nat.cast_succ]
        field_simp
        linarith only [w,Nat.cast_nonneg (α:=ℝ) n]
      linarith
  cases m with
  | zero => norm_num
  | succ n => exact (le_add_of_nonneg_right (by positivity)).trans (a n)

theorem even (z : ZMod N) : wrap (-z) = wrap z := by
  by_cases e : z = 0
  · simp [e]
  have v := z.val_lt
  have p : 0 < z.val := Nat.pos_of_ne_zero (by simpa using e)
  rw [wrap,wrap,if_neg (neg_ne_zero.mpr e),if_neg e,Wall.val_neg p,
    show N-(N-z.val) = z.val by omega,add_comm]

omit [NeZero N] in
theorem nn (z : ZMod N) : 0 ≤ wrap z := by
  unfold wrap
  split
  · exact le_rfl
  exact add_nonneg (arm_nn _) (arm_nn _)

theorem mass : ∑ z : ZMod N, wrap z ≤ 1 := by
  have c (f : ZMod N → ℕ) (i : Function.Injective f) (k : ∀ z, f z ≤ N) :
      ∑ z, arm (f z) ≤ 1/3 := by
    rw [← sum_image (f:=arm) i.injOn]
    refine le_trans (sum_le_sum_of_subset_of_nonneg ?_ (fun n _ _ => arm_nn n)) (arm_sum (N+1))
    intro z hz
    obtain ⟨y,_,rfl⟩ := mem_image.mp hz
    exact mem_range.mpr (Nat.lt_succ_of_le (k y))
  have a := c ZMod.val (ZMod.val_injective N) (fun z => z.val_lt.le)
  have b := c (fun z => N-z.val) (by
    intro x y h
    apply ZMod.val_injective N
    have := x.val_lt
    have := y.val_lt
    dsimp only at h
    omega) (fun _ => Nat.sub_le _ _)
  have d (z : ZMod N) (_ : z ∈ univ) : wrap z ≤ arm z.val + arm (N-z.val) := by
    unfold wrap
    split
    · exact add_nonneg (arm_nn _) (arm_nn _)
    exact le_rfl
  refine (sum_le_sum d).trans ?_
  rw [sum_add_distrib]
  linarith

#print axioms arm_sum
#print axioms even
#print axioms mass
end Circle
end ObliqueWilson.Time.Shear.Probe.LocalTime
