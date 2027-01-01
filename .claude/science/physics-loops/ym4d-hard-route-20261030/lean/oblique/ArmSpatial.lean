import ArmGauge
import ArmInsertion

/-! The prediction only depends on spatial links. This makes its
even-time autocorrelation nonincreasing out to half the period. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

open Curvature
variable (s : ℕ)

theorem spatial_score (j : Fin 3) (i : Fin 4) (hn : 2 ≤ N) :
    spatialOnly (localScore β s j i N) := by
  intro U V h
  let g := fun y : Site N =>
    let x := y - Pi.single 2 1
    if x 2 = 0 then (V x 2)⁻¹ * U x 2 else 1
  have z : (1 : ZMod N) ≠ 0 := by
    intro e
    have t : (1 : ZMod N).val = 1 := by
      rw [← Nat.cast_one (R:=ZMod N),ZMod.val_natCast_of_lt (by omega)]
    rw [e,ZMod.val_zero] at t
    contradiction
  have w (x : Site N) (hx : x 2 = 0) : g x = 1 := by simp [g,hx,z]
  rw [← gauge_score β j i s g (w 0 rfl) U]
  apply on_plane
  intro x hx
  funext k
  simp only [Fold.gauge,w x hx,one_mul]
  by_cases a : k = 2
  · subst k
    have t : g (x + Pi.single 2 1) = (V x 2)⁻¹ * U x 2 := by
      simp only [g,add_sub_cancel_right,hx,↓reduceIte]
    rw [t]
    group
  rw [w _ (by simp [hx,Ne.symm a]),inv_one,mul_one,h x hx k a]

omit [NeZero N] in
theorem spatial_back {f : Obs G N} (p : spatialOnly f) (i : Fin 4) (a : i ≠ 2) :
    spatialOnly (turnBack i f) := by
  intro U V e
  apply p (Ward.mirror i U) (Ward.mirror i V)
  intro x hx k hk
  rw [mirror_link,mirror_link,e _ ((mirror_time i a x).trans hx) k hk,
    e (flip i x - Pi.single i 1) (by simp [mirror_time i a,hx,Ne.symm a]) k hk]

omit [NeZero N] in
theorem spatial_combine {u : Fin 3 → Fin 4 → Obs G N} (h : ∀ j i, spatialOnly (u j i)) :
    spatialOnly (combineAll u) := by
  intro U V e
  simp only [combineAll,ContinuousMap.smul_apply,ContinuousMap.sum_apply,smul_eq_mul]
  apply congrArg ((1/4:ℝ) * ·)
  apply sum_congr rfl
  intro j _
  simp only [ContinuousMap.add_apply,h j 1 U V e,h j 3 U V e,
    spatial_back (h j 1) 1 (by decide) U V e,spatial_back (h j 3) 3 (by decide) U V e]

theorem spatial_all (hn : 2 ≤ N) : spatialOnly (wallScore β s N) :=
  spatial_combine (u:=fun j i => localScore β s j i N) fun j i => spatial_score β s j i hn

omit [NeZero N] in
theorem plane_near {f : Obs G N} (p : spatialOnly f) : near f :=
  fun U V e => p.wall U V fun x hx => e x (Or.inr (Or.inl hx))

omit [NeZero N] in
theorem plane_fixed {f : Obs G N} (p : spatialOnly f) : theta 0 f = f := by
  have e := reflect_shift p 0 0
  simpa only [mul_zero,sub_zero,slide_zero] using e

theorem gram_plane {f : Obs G N} (p : spatialOnly f) (t : ℕ) :
    gram β t f = Columns.time β f t := by
  rw [gram_time,plane_fixed p,Columns.sym,Nat.cast_add,← two_mul]
  rfl

#print axioms spatial_score
#print axioms spatial_all
#print axioms gram_plane
end Arm
end ObliqueWilson.Time.Shear.Ward
