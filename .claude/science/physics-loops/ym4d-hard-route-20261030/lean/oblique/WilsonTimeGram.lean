import WilsonTimeTest

/-!
All predicted marks can be put on the same two boundary planes.
Their mixed products give the whole Hankel matrix on the interval
where the supports fit, for either sign of the coupling.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time
open Fold Wave

def Ready (H a : ℕ) := 3 ≤ a ∧ a+3 ≤ H

variable {N H a b : ℕ} (per : N = 2*H) (x : Ready H a) (y : Ready H b)

def cut : Slab N :=
  ⟨a,H+a,x.1,by unfold Ready at x; omega,by unfold Ready at x; omega⟩

theorem opposite : (cut per x).opposed := by simp only [Slab.opposed,cut]; omega

variable [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)

def aligned : Obs G N :=
  ⟨fun U => pred ct β (cut per x) (move (-point a) U),
    (pred ct β (cut per x)).continuous.comp (move_cont (-point a))⟩

theorem align_keep : Kept (cut per x).depth (tailMask 3)
    (fun U => aligned per y ct β (move (point a) U)) := by
  intro U V
  apply predict_layer (cut per y).depth ct β (by decide)
  intro z hz
  have i : 3 ≤ (cut per x).depth.r (point a + (-point b + z)) := by
    rw [Slab.exterior]
    rw [Slab.wall] at hz
    simp only [cut] at hz ⊢
    unfold Ready at x y
    have e : (point a + (-point b + z) : Site N) 2 = (a : ZMod N) + (-(b : ZMod N) + z 2) := by
      simp [point]
    rw [e,← ZMod.natCast_zmod_val (z 2)]
    rcases hz with h|h
    · rw [h,neg_add_cancel,add_zero,ZMod.val_natCast,Nat.mod_eq_of_lt (by omega)]
      omega
    · rw [h,Nat.cast_add,show (a : ZMod N) + (- (b : ZMod N) + (H+b)) = ↑(H+a) by
        push_cast; abel,ZMod.val_natCast,Nat.mod_eq_of_lt (by omega)]
      omega
  simp [Fold.move,sew,tailMask,i]

variable (s : SymmTrace G) (cy : Cyclic G)
include s cy in
theorem gram [IsProbabilityMeasure (law G N β)] :
    test (law G N β) (aligned per x ct β) (aligned per y ct β) =
      pair G β (point (N := N) (a+b)) := by
  let μ := law G N β
  let f := aligned per x ct β
  let g := aligned per y ct β
  have clean (t : ℕ) (r : Ready H t) (U : Field G N) :
      aligned per r ct β (move (point t) U) = predict (cut per r).depth β 3 U := by
    have z : move (-point t) (move (point t) U) = U := by simpa using undo (-point t) U
    simp only [aligned,ContinuousMap.coe_mk,z]
    rfl
  have val : (point (N := N) (a+b) 2).val = a+b := by
    unfold Ready at x y
    rw [point,Pi.single_eq_same,ZMod.val_natCast,Nat.mod_eq_of_lt (by omega)]
  have lo : (cut per y).a+2 ≤ (point (N := N) (a+b) 2).val := by
    simp only [cut,val]; unfold Ready at x; omega
  have hi : (point (N := N) (a+b) 2).val+2 ≤ (cut per y).b := by
    simp only [cut,val]; unfold Ready at x; omega
  have revpt : rev (b : ZMod N) (point b - point a) = point (a+b) := by
    funext j
    by_cases e : j = 2
    · simp [rev,point,e]; abel
    · simp [rev,point,e]
  change (∫ U, g U * f U ∂μ) = _
  rw [← translate_int (point a) ct β (fun U => g U * f U)]
  have q := test_prediction (cut per x).depth ct β 3
    (g.continuous.comp (move_cont (point a))) (align_keep per x y ct β)
  simp only [Function.comp_apply] at q
  unfold f
  simp only [clean,mul_comm (g _)]
  rw [← q,← translate_int (-point a) ct β (fun U => mark G 0 U * g (move (point a) U))]
  simp only [undo,translate_mark,add_zero]
  rw [← translate_int (point b) ct β (fun U => mark G (-point a) U * g U)]
  unfold g
  simp only [clean,translate_mark,← sub_eq_add_neg]
  rw [← integral_rev (b : ZMod N) ct s cy β
    (fun U => mark G (point b-point a) U * predict (cut per y).depth β 3 U),
    read_far _ ct β lo hi]
  have rr (U : Field G N) : predict (cut per y).depth β 3 (Time.reflect (b : ZMod N) U) =
      predict (cut per y).depth β 3 U := prediction_rev _ ct cy β (opposite per y) U
  simp only [mark_rev _ s cy,revpt,rr,mul_comm]

#print axioms opposite
#print axioms align_keep
#print axioms gram
end ObliqueWilson.Time
