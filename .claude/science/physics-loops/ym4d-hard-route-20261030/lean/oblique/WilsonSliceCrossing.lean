import WilsonSlicePosition

/-!
At the second endpoint of the reflected cut, the lower path is
the short piece and its insertion is the reflected prediction.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Transfer
open Fold Wave Split Information
variable {G : GaugeModel} {N : ℕ} [NeZero N]

theorem reverse_val (r : ZMod N) {k : ℕ} (e : r+r = (k:ZMod N)) (x : Site N)
    (l : (x 2).val ≤ k) (h : k-(x 2).val < N) :
    (rev r x 2).val = k-(x 2).val := by
  simp only [rev,↓reduceIte,e]
  rw [← ZMod.natCast_zmod_val (x 2),← Nat.cast_sub l,ZMod.val_natCast,Nat.mod_eq_of_lt h,ZMod.natCast_zmod_val]

omit [NeZero N] in
theorem rev_y (r : ZMod N) (x : Site N) (y : ℕ) : atY y (rev r x) = atY y x := by
  funext i
  by_cases e : i = 2 <;> simp [atY,e,rev]

variable (w : Shift N)

theorem opposite_val (x : Site N) :
    (rev w.b x 2).val = if (x 2).val ≤ 2*w.b then 2*w.b-(x 2).val
      else N+2*w.b-(x 2).val := by
  have := w.per
  have := w.room
  have := (x 2).val_lt
  split
  · next h => exact reverse_val _ (by simp [two_mul]) x h (by omega)
  · exact reverse_val _ (by simp [two_mul]) x (by omega) (by omega)

theorem crossing (x : Site N) (up : Bool) :
    side up (w.outer.depth.r x) ↔ side (!up) (w.inner.depth.r (rev w.b x)) := by
  have := w.per
  have := w.le
  have := w.room
  have := (x 2).val_lt
  cases up <;> simp only [Bool.not_true,Bool.not_false,Information.upper,Information.lower,Shift.inner,Shift.outer,opposite_val w] <;>
    split <;> omega

theorem at_ends (U : Field G N) (x : Site N) (hx : w.outer.depth.r x = 3)
    (i : Fin 4) (hi : i ≠ 2) :
    setEnd w.outer.b w.inner.b U x i = Time.reflect w.b U x i := by
  rw [Slab.wall] at hx
  simp only [Shift.outer] at hx
  simp only [setEnd,Time.reflect,invert,perm,hi,↓reduceIte]
  have := w.per
  have := w.le
  have := w.room
  rcases hx with a|a
  · have k : rev w.b x = x := by
      apply fixed
      rw [← ZMod.natCast_zmod_val (x 2),a]
    rw [if_neg (by simp only [Shift.outer]; omega),k]
  · have k : (rev w.b x 2).val = w.inner.b := by
      rw [opposite_val]
      simp only [Shift.inner]
      split <;> omega
    rw [if_pos (show (x 2).val = w.outer.b from a),← rev_y (w.b:ZMod N) x,here _ k]

variable [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G) (β : ℝ)
include s cy

theorem reflected (U : Field G N) :
    path w.outer.depth β ct false (setEnd w.outer.b w.inner.b U) = path w.inner.depth β ct true U := by
  rw [spatialPath ct cy β w.outer false (at_ends w U)]
  exact path_reverse w.outer w.inner w.b (fun x => crossing w x false)
    (fun x => crossing w x true) s cy β ct U

theorem outer_one :
    lowerPath ct β w.inner.b w.outer false = path w.inner.depth β ct true := by
  ext U
  simp only [lowerPath,ContinuousMap.coe_mk,insert_one,reflected w ct s cy]

theorem outer_mark :
    lowerPath ct β w.inner.b w.outer true = path w.inner.depth β ct true * w.twin ct β := by
  ext U
  simp only [lowerPath,ContinuousMap.coe_mk,insert_mark,ContinuousMap.mul_apply,reflected w ct s cy]
  exact congrArg (_ * ·) (spatial w.outer ct cy β (at_ends w U))

#print axioms crossing
#print axioms outer_one
#print axioms outer_mark
end ObliqueWilson.Time.Transfer
