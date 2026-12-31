import WilsonPlaneGauge

/-! Haar averaging in one slot is a continuous operation in the
uniform norm. Under a gauge change off the retained links, the
numerator of a prediction is invariant. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Cylinder
open Fold Wave Information Information.Junction Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob
open Temporal
attribute [local instance] suCompact

local instance unitHaar : IsProbabilityMeasure (haar G) := ⟨Measure.haarMeasure_self⟩

def meanLink : C(C(SU,ℝ),ℝ) where
  toFun g := ∫ t, g t ∂haar G
  continuous_toFun := by
    apply LipschitzWith.continuous (K:=1)
    apply LipschitzWith.of_dist_le_mul
    intro f g
    have k (w : C(SU,ℝ)) : Integrable (fun t : G.Carrier => w t) (haar G) :=
      (show Continuous (fun t : G.Carrier => w t) from w.continuous).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
    simp only [NNReal.coe_one,one_mul,dist_eq_norm_sub,← integral_sub (k f) (k g)]
    simpa only [probReal_univ,mul_one] using norm_integral_le_of_norm_le_const
      (μ:=haar G) (f:=fun t => f t - g t)
      (ae_of_all _ fun t => (f-g).norm_coe_le_norm t)

variable {N : ℕ} [NeZero N] (B : Region N) (β : ℝ) (U : Field G N)

theorem off_links (h : Site N → G.Carrier)
    (fix : ∀ x, B.has x → ∀ V, Fold.gauge h V x = V x) (f : Obs G N) :
    (∫ V, weight β (B.join U V) * f (Fold.gauge h (B.join U V)) ∂base G N) =
      ∫ V, weight β (B.join U V) * f (B.join U V) ∂base G N := by
  have e (V : Field G N) : B.join U (vary 1 h V) = Fold.gauge h (B.join U V) := by
    funext x
    by_cases k : B.has x
    · rw [fix x k]
      unfold Region.has at k
      simp [Region.join,sew,k]
    funext i
    unfold Region.has at k
    simp [Region.join,sew,k,vary,Fold.gauge]
  rw [← vary_int 1 h (fun V => weight β (B.join U V) * f (B.join U V))]
  simp only [e,weight,action,gauge_face (su_cyclic 2 (by decide))]

#print axioms meanLink
#print axioms off_links
end ObliqueWilson.Time.Cylinder
