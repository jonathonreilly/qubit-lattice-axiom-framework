import RadiusPath

/-! Average over the inverse of an independent Haar field on
a selected set of sites. Left invariance removes those sites
from the dependence of the resulting function. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Spatial
open Response.Screen
open Sweep

namespace Links
open Overlap.Two
variable {a j : ℕ} {v : Obs G N}

variable (D : Finset (Site N))

def mask (X : Field G N) : Field G N := fun x => if x ∈ D then (X x)⁻¹ else 1

omit [NeZero N] in
theorem supported (X : Field G N) : onSet D (mask D X) :=
  fun _ u => if_neg u

omit [NeZero N] in
theorem mask_cont : Continuous (mask D) := by
  apply continuous_pi
  intro x
  by_cases h : x ∈ D
  · simp only [mask,if_pos h]
    exact (continuous_apply _).inv
  simp only [mask,if_neg h]
  exact continuous_const

def avg (v : Obs G N) : Obs G N := ⟨fun U => ∫ X, v (mask D X * U) ∂base G N,by
  have h := continuous_parametric_integral_of_continuous (μ := base G N)
    (f := fun U X => v (mask D X * U))
    (v.continuous.comp (((mask_cont D).comp continuous_snd).mul continuous_fst)) isCompact_univ
  simpa only [Measure.restrict_univ] using h⟩

theorem omit_sites (U V : Field G N) (e : ∀ x ∉ D, U x = V x) (v : Obs G N) :
    avg D v U = avg D v V := by
  let R := U * V⁻¹
  have t (X : Field G N) : mask D (R*X)*U = mask D X*V := by
    funext x
    by_cases b : x ∈ D
    · simp only [mask,if_pos b,R,Pi.mul_apply,Pi.inv_apply]
      group
    simp [mask,b,e x b]
  change (∫ X, v (mask D X * U) ∂base G N) = ∫ X, v (mask D X * V) ∂base G N
  rw [← left_int R (fun X => v (mask D X * U))]
  simp only [t]

theorem retained (h : spatialTest a j v) {A : Region N} (k : ∀ x, (x 2).val = a → A.has x)
    (l : ∀ x, (x 2).val = j → x ∉ D → A.has x) : A.reads (avg D v) := by
  intro U V
  let W := A.join U V
  let Y : Field G N := fun x => if x ∈ D then W x else U x
  have t (X : Field G N) (x : Site N) (b : x ∈ D ∨ A.has x) :
      (mask D X * W) x = (mask D X * Y) x := by
    have z : Y x = W x := by
      rcases b with m|m
      · exact if_pos m
      simp [Y,show W x = U x from if_pos m]
    rw [Pi.mul_apply,Pi.mul_apply,z]
  refine Eq.trans ?_ (omit_sites D Y U (fun _ m => if_neg m) v)
  change (∫ X, v (mask D X * W) ∂base G N) = ∫ X, v (mask D X * Y) ∂base G N
  apply integral_congr_ae
  filter_upwards with X
  apply h
  · exact fun x u => t X x (Or.inr (k x u))
  exact fun x u i _ => congrFun (t X x (or_iff_not_imp_left.mpr (l x u))) i

#print axioms mask_cont
#print axioms omit_sites
#print axioms retained
end Links
end Spatial
end ObliqueWilson.Time.Staple.Radius
