import WilsonSliceGeometry
import WilsonTimeCompare

/-!
The displacement of the far plane accounts for part of the
power lost at the near plane. The excess for the complementary
slab includes this cost and a nonnegative difference of predictions.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time.Shift
open Fold Wave

variable {N : ℕ} [NeZero N] (w : Shift N) {G : GaugeModel}
  [SecondCountableTopology G.Carrier] (ct : Continuous G.normalizedRealTrace)
  (s : SymmTrace G) (cy : Cyclic G) (β : ℝ)

def before := pred ct β w.first
def after := pred ct β w.last
def common := pred ct β w.inner

def near := energyOf β (w.before ct β - w.common ct β)
def far := energyOf β (w.after ct β - w.common ct β)
def mismatch := energyOf β (w.twin ct β - w.common ct β)

variable [IsProbabilityMeasure (law G N β)]
include s cy

theorem near_eq :
    w.near ct β = corr G N β (2*w.a) - energyOf β (w.common ct β) := by
  have h := Time.identity w.first ct s cy β (opposite w.per w.early)
  change corr G N β (2*w.a) = _ at h
  rw [h]
  change test _ (_ - _) (_ - _) = _ - test (law G N β) (pred ct β w.inner) (pred ct β w.inner)
  rw [pred_power]
  exact excess ct β w.left

theorem far_eq :
    w.far ct β = corr G N β (2*w.b) - energyOf β (w.common ct β) := by
  have h := Time.identity w.last ct s cy β (opposite w.per w.late)
  change corr G N β (2*w.b) = _ at h
  rw [h]
  change test _ (_ - _) (_ - _) = _ - test (law G N β) (pred ct β w.inner) (pred ct β w.inner)
  rw [pred_power]
  exact excess ct β w.right

theorem balance :
    corr G N β (2*w.b) + w.near ct β = corr G N β (2*w.a) + w.far ct β := by
  rw [w.near_eq ct s cy,w.far_eq ct s cy]
  ring

theorem cost :
    w.far ct β + w.mismatch ct β = energyOf β (w.twin ct β) - corr G N β (2*w.b) := by
  let μ := law G N β
  let u := pred ct β w.inner
  let v := w.twin ct β
  rw [w.far_eq ct s cy]
  change _ - test μ u u + test μ (v-u) (v-u) = test μ v v - _
  rw [map_sub,symmetry μ (v-u) v,symmetry μ (v-u) u,map_sub,map_sub,symmetry μ v u]
  rw [show test μ u v = _ from w.dual ct cy β s]
  ring

theorem outer_eq :
    powerAt w.outer.depth β G 3 =
      corr G N β (2*w.b) + w.far ct β + w.mismatch ct β := by
  have h := w.cost ct s cy β
  have e : energyOf β (w.twin ct β) = powerAt w.outer.depth β G 3 :=
    (isometry ct s cy β (w.b : ZMod N) (pred ct β w.outer) (pred ct β w.outer)).trans (pred_power ct β w.outer)
  rw [e] at h
  linarith only [h]

theorem squeeze :
    0 ≤ w.far ct β ∧ w.far ct β ≤ w.near ct β ∧
    corr G N β (2*w.b)^2 ≤
      (corr G N β (2*w.a) - w.near ct β) * powerAt w.outer.depth β G 3 := by
  have h := lower_time ct β s cy w.per w.start w.le
    (by have := w.room; have := w.le; omega)
  have i := w.balance ct s cy β
  refine ⟨(square _).pos _,by linarith only [h,i],?_⟩
  have z := Orbit.cs β (pred ct β w.inner) (w.twin ct β)
  rw [w.dual ct cy β s,twin,isometry ct s cy β,pred_power ct β w.outer] at z
  rw [w.near_eq ct s cy,sub_sub_cancel]
  exact z

#print axioms balance
#print axioms cost
#print axioms outer_eq
#print axioms squeeze
end ObliqueWilson.Time.Shift
