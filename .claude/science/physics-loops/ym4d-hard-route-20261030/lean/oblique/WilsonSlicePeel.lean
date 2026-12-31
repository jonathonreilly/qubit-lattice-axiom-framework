import WilsonSlicePowerGap

/-!
Read the exact prediction at each near plane, with the far plane
held fixed. Use a single separated set of rotations on that plane.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Time.Shift
open Fold Wave Response Response.Screen
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N] (w : Shift N) (β : ℝ)

def layer (i : ℕ) : Slab N :=
  ⟨min (w.a+i) w.b,w.H+w.a,by have := w.start; have := w.le; omega,
    by have := w.room; omega,w.inner.right⟩

omit [NeZero N] in
theorem contained (i : ℕ) : Within (w.layer (i+1)) (w.layer i) := by
  simp only [Within,layer]
  omega

def nextField (i : ℕ) := pred ct β (w.layer i)

def level (i : ℕ) := energyOf β (w.nextField β i)

theorem level_nn (i : ℕ) : 0 ≤ w.level β i := (Wave.square _).pos _

theorem level_start : w.level β 0 = corr G N β (2*w.a) := by
  have e : w.layer 0 = w.first := by simp [layer,first,cut,min_eq_left w.le]
  rw [level,nextField,e]
  exact (pred_power ct β w.first).trans
    (Time.identity w.first ct (su_symm 2 (by decide)) (su_cyclic 2 (by decide)) β
      (opposite w.per w.early)).symm

theorem level_end :
    w.level β (w.b-w.a) = corr G N β (2*w.b) - w.far ct β := by
  have e : w.layer (w.b-w.a) = w.inner := by simp [layer,inner,Nat.add_sub_of_le w.le]
  rw [level,nextField,e,w.far_eq ct (su_symm 2 (by decide)) (su_cyclic 2 (by decide)),sub_sub_cancel]
  rfl

theorem decrement (i : ℕ) :
    energyOf β (w.nextField β i - w.nextField β (i+1)) = w.level β i - w.level β (i+1) := by
  change test _ (_ - _) (_ - _) = test _ (pred ct β (w.layer i)) (pred ct β (w.layer i)) -
    test _ (pred ct β (w.layer (i+1))) (pred ct β (w.layer (i+1)))
  rw [pred_power,pred_power]
  exact excess ct β (w.contained i)

def onPlane (i : ℕ) (a : Sweep w) :=
  ∀ p ∈ a.D, (p.val.1 2).val = w.a+i

theorem peel {i : ℕ} (l : i < w.b-w.a) {a : Sweep w} (h : w.onPlane i a) :
    a.saving β (w.nextField β i) ≤ w.level β i - w.level β (i+1) := by
  let f := w.nextField β i
  have o (p : Face N) (hp : p ∈ a.D) : outside p (w.nextField β (i+1)) := by
    have k : ¬ 3 ≤ (w.layer (i+1)).depth.r p.val.1 := by
      rw [Slab.exterior,h p hp]
      simp only [layer]
      omega
    exact outside_kept p (w.layer (i+1)).depth (tailMask 3) (predict_keep _ _ _)
      (by simp [tailMask,k])
  have e : a.slope β f ^ 2 ≤ a.price β f * (w.level β i - w.level β (i+1)) := by
    rw [← decrement]
    exact gradient β a.D a.I f a.sep o
  have p : 0 ≤ a.price β f := by rw [← a.cost]; exact (Wave.square _).pos _
  rcases p.eq_or_lt with z|z
  · change a.slope β f ^ 2 / a.price β f ≤ _
    rw [← z,div_zero,← decrement]
    exact (Wave.square _).pos _
  exact (div_le_iff₀' z).mpr e

#print axioms level_start
#print axioms level_end
#print axioms decrement
#print axioms peel
end ObliqueWilson.Time.Shift
