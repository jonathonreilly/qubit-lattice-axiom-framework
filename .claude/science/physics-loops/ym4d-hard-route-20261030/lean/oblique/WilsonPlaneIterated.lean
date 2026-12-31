import WilsonPlaneBoxes
import WilsonPlaneConverse
import Mathlib.Order.Filter.Curry

/-! The inner limit is volume. The outer parameter can change
the spacing, coupling and normalization in any way. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Curvature
open Fold Wave ObliqueWilson.Time.Dyadic
open StressCharge Wave.Band.Transverse

variable {A : Axis} {d : ℕ} (P : Rotation A d) (hd : 6 ≤ d)
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
open Response
attribute [local instance] Response.countable Response.prob

variable {ι : Type*} (u : ι → Cutoff) (l : Filter ι) (w : ι → ℝ)
  (grow : ∀ᶠ i in l, 1 < (u i).L) (bp : ∀ᶠ i in l, 0 < (u i).beta)

def boxes (a : ι × ℕ) := enlarge (u a.1) a.2

include grow in
theorem box_room (m : ℕ) :
    ∀ᶠ a in l.curry atTop, room (boxes u a) (m+1) := by
  exact eventually_curry_iff.mpr (grow.mono fun i hi => spacious (u i) hi _)

include grow bp in
theorem box_loss (m : ℕ) :
    Tendsto (fun a => (w a.1)^2 * missed (boxes u a) ct m) (l.curry atTop) (nhds 0) := by
  intro S h
  apply eventually_curry_iff.mpr
  filter_upwards [grow,bp] with i hi hβ
  exact volume_loss (u i) hi hβ (w i) m h

variable (sup : supported p A)
  (matchAxis : matched p G (boxes u) (l.curry atTop) (fun a => w a.1))

include grow bp sup matchAxis in
theorem box_saturation (g : Gap A) {ε : ℝ} (ep : 0 < ε) :
    ∀ᶠ m : ℕ in atTop, ∀ᶠ i in l, ∀ᶠ j : ℕ in atTop,
      (w i)^2 * shortfall (enlarge (u i) j) ct m < ε :=
  saturates p ct (su_symm 2 (by decide)) (su_cyclic 2 (by decide))
    _ _ _ matchAxis sup (box_room u l grow) (box_loss u l w grow bp) g ep

include grow bp sup matchAxis in
theorem box_passes (g : Gap A) (r : ℕ) :
    ∀ᶠ m : ℕ in atTop, ∀ᶠ i in l, ∀ᶠ j : ℕ in atTop,
      listTest P ct (enlarge (u i) j) (w i) m r :=
  all_late P p ct (su_symm 2 (by decide)) (su_cyclic 2 (by decide))
    _ _ _ matchAxis sup (box_room u l grow) (box_loss u l w grow bp) g r

#print axioms box_room
#print axioms box_loss
#print axioms box_saturation
#print axioms box_passes
end ObliqueWilson.Time.Curvature
