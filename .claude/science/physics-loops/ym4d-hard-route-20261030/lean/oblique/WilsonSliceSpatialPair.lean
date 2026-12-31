import WilsonSliceSpatialTest

/-!
Mixed reflection estimate. The second factor is an autocorrelation
at positive time, so it need not include a contact contribution.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time.Curvature
open Fold Wave

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G) (β : ℝ)
  {d B : ℕ} (per : N = 2*B) (r : Ready B d) {g : Obs G N}

def auto (g : Obs G N) (t : ℕ) :=
  ∫ U, g U * g (move (point t) U) ∂law G N β

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem shifted (h : spatialOnly g) (d : ℕ) (U : Field G N) :
    theta (d : ZMod N) g U = g (move (point (2*d)) U) := by
  apply h (Time.reflect d U)
  intro x hx i hi
  have a : rev (d : ZMod N) x = point (2*d) + x := by
    funext j
    by_cases hj : j = 2 <;> simp [rev,point,hj,hx,two_mul]
  simp [Time.reflect,Fold.move,invert,perm,hi,a]

omit [SecondCountableTopology G.Carrier] in
theorem shifted_kept (h : spatialOnly g) :
    Kept (cut per r).depth (tailMask 3) (theta (d : ZMod N) g) := by
  intro U V
  rw [shifted h,shifted h]
  apply h.wall
  intro x hx
  have t : 3 ≤ (cut per r).depth.r (point (2*d)+x) := by
    unfold Ready at r
    rw [Slab.exterior,Pi.add_apply,hx,add_zero,point,Pi.single_eq_same,
      ZMod.val_natCast,Nat.mod_eq_of_lt (by omega)]
    simp only [cut]
    omega
  simp [Fold.move,sew,tailMask,t]

variable [IsProbabilityMeasure (law G N β)]
include s cy

theorem autocorrelation (h : spatialOnly g) :
    let v := view ct β (cut per r) g
    auto β g (2*d) = test (law G N β) v v := by
  let μ := law G N β
  let v := view ct β (cut per r) g
  have e : auto β g (2*d) = test μ (theta (d : ZMod N) g) g := by
    change _ = ∫ U, g U * theta (d : ZMod N) g U ∂μ
    simp only [auto,shifted h,μ]
  have k : theta (d : ZMod N) v = v := view_fixed ct cy β _ h.wall (opposite per r)
  have t : test μ (theta (d : ZMod N) g) v = test μ (theta (d : ZMod N) g) g :=
    project_test _ _ ct β g _ (shifted_kept per r h)
  have l : test μ v v = test μ v g := project_test _ _ ct β g _ (project_kept _ _ _ _ _)
  change _ = test μ v v
  rw [e,← t,symmetry,adjoint ct s cy β,k,symmetry,l]

include ct per r in
theorem mixed (h : spatialOnly g) :
    read β g (2*d) ^ 2 ≤ auto β g (2*d) * corr G N β (2*d) := by
  let μ := law G N β
  let v := view ct β (cut per r) g
  let f := pred ct β (cut per r)
  have e : read β g (2*d) = test μ (theta (d : ZMod N) g) (src ct N) := by
    rw [read,← translate_int (point (2*d)) ct β
      (fun U => mark G (-point (2*d)) U * g U)]
    change _ = ∫ U, mark G 0 U * theta (d : ZMod N) g U ∂μ
    simp only [translate_mark,add_neg_cancel,shifted h,μ]
  have fix : theta (d : ZMod N) f = f := by
    ext U
    exact prediction_rev _ ct cy β (opposite per r) U
  have a : test μ f f = corr G N β (2*d) := (pred_power ct β (cut per r)).trans
    (Time.identity _ ct s cy β (opposite per r)).symm
  have z : test μ f v = test μ f g :=
    project_test _ _ ct β g f (predict_keep _ _ _)
  have t : test μ (theta (d : ZMod N) g) f = test μ (theta (d : ZMod N) g) (src ct N) :=
    pred_test ct β _ _ (shifted_kept per r h)
  rw [e,← t,symmetry,adjoint ct s cy β,fix,symmetry,← z,symmetry,
    ← a,autocorrelation ct s cy β per r h]
  exact Orbit.cs β v f

#print axioms shifted_kept
#print axioms autocorrelation
#print axioms mixed
end ObliqueWilson.Time.Curvature
