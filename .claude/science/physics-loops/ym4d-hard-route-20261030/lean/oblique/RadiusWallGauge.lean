import RadiusWallRemainder

/-! Project onto gauge invariant functions, preserving pairings against invariant tests. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Surface
open Overlap.Two Ward LinkMirror

open Line

def sampleGauge (U V : Field G N) := Line.changed U V⁻¹

omit [NeZero N] in
theorem sample_cont : Continuous (Function.uncurry (sampleGauge (N:=N))) :=
  by
    unfold Function.uncurry sampleGauge Line.changed Fold.gauge siteGauge
    fun_prop

def project (f : Obs G N) : Obs G N :=
  ⟨fun U => ∫ V, f (sampleGauge U V) ∂base G N, by
    have h := continuous_parametric_integral_of_continuous (μ:=base G N)
      (f:=fun U V => f (sampleGauge U V)) (f.continuous.comp sample_cont) isCompact_univ
    simpa only [Measure.restrict_univ] using h⟩

theorem project_gauge (f : Obs G N) : Band.invariant (project f) := by
  intro g U
  let A : Field G N := fun x _ => (g x)⁻¹
  have t (V : Field G N) : sampleGauge (Fold.gauge g U) V = sampleGauge U (A*V) := by
    funext x i
    simp [sampleGauge,Line.changed,Fold.gauge,siteGauge,A,mul_assoc]
  change (∫ V, f (sampleGauge (Fold.gauge g U) V) ∂base G N) = _
  simp_rw [t]
  exact Spatial.Links.left_int A (fun V => f (sampleGauge U V))

theorem project_bil (f g : Obs G N) (h : Band.invariant g) :
    bil β g (project f) = bil β g f := by
  let a (U V : Field G N) := f (sampleGauge U V) * g U
  have c : Continuous (Function.uncurry a) :=
    (f.continuous.comp sample_cont).mul (g.continuous.comp continuous_fst)
  have e (V : Field G N) :
      (∫ U, a U V ∂law G N β) = bil β g f := by
    have w := Spatial.Links.gauge_int β (siteGauge V⁻¹) (fun U => f U * g U)
    simp only [h (siteGauge V⁻¹)] at w
    exact w
  change (∫ U, (∫ V, f (sampleGauge U V) ∂base G N) * g U ∂law G N β) = _
  simp_rw [← integral_mul_const]
  change (∫ U, ∫ V, a U V ∂base G N ∂law G N β) = _
  rw [integral_integral_swap (f:=a) (c.integrable_of_hasCompactSupport
    (HasCompactSupport.of_compactSpace _))]
  simp only [e,integral_const,probReal_univ,one_smul]

def H (β : ℝ) (N : ℕ) [NeZero N] := project (current β N)

#print axioms project_gauge
#print axioms project_bil
end Surface
end ObliqueWilson.Time.Staple.Radius
