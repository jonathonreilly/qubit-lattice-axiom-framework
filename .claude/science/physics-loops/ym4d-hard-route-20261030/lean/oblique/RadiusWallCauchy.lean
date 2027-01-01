import RadiusWallPair

/-! Cauchy inequalities for mixed tests across the two cuts. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Surface
open Overlap.Two Ward LinkMirror

variable {B : ℕ} (per : N = 2*B) (size : 4 ≤ B)
variable {g : Obs G N}

theorem mixed_cs (R : Obs G N → Obs G N)
    (e : bil β (R f) g = bil β (R g) f) (a : 0 ≤ bil β (R f) f)
    (h : ∀ z : ℝ, 0 ≤ bil β (R g - z • R f) (g - z • f)) :
    bil β (R g) f ^ 2 ≤ bil β (R f) f * bil β (R g) g := by
  apply Orbit.quad a
  intro z
  have k := h z
  rw [map_sub,map_smul,Columns.sym β _ g,Columns.sym β _ f,map_sub,map_sub,
    map_smul,map_smul] at k
  simp only [smul_eq_mul,Columns.sym β g (R f),Columns.sym β f (R g),
    Columns.sym β g (R g),Columns.sym β f (R f),e] at k
  linarith only [k]

include per
theorem site_cs (a : reads B f) (d : reads B g) :
    bil β (theta 0 g) f ^ 2 ≤ bil β (theta 0 f) f * bil β (theta 0 g) g := by
  have e : bil β (theta 0 f) g = bil β (theta 0 g) f := by
    rw [Columns.sym,Columns.sym β (theta 0 g)]
    exact Time.adjoint ct (su_symm 2 (by decide)) (su_cyclic 2 (by decide)) β 0 g f
  have w {v : Obs G N} (k : reads B v) : 0 ≤ bil β (theta 0 v) v :=
    Wall.positive β per (fun U V t => k U V (fun x i h => t x i (Or.inl h.1))) v.continuous
  apply mixed_cs β _ e (w a)
  intro z
  apply w (v:=g - z • f)
  intro U V t
  simp only [ContinuousMap.sub_apply,ContinuousMap.smul_apply,d U V t,a U V t]

include size in
theorem link_cs (bp : 0 ≤ β) (fa : Band.invariant f) (ga : Band.invariant g)
    (a : reads B f) (d : reads B g) :
    bil β (rho g) f ^ 2 ≤ bil β (rho f) f * bil β (rho g) g := by
  apply mixed_cs β rho (rho_bil β f g) (LinkMirror.positive β per (by omega) bp fa a)
  intro z
  have k : Band.invariant (g - z • f) := by
    intro h U
    simp only [ContinuousMap.sub_apply,ContinuousMap.smul_apply,fa h,ga h]
  apply LinkMirror.positive β per (by omega) bp k
  intro U V t
  simp only [ContinuousMap.sub_apply,ContinuousMap.smul_apply,d U V t,a U V t]

#print axioms mixed_cs
#print axioms site_cs
#print axioms link_cs
end Surface
end ObliqueWilson.Time.Staple.Radius
