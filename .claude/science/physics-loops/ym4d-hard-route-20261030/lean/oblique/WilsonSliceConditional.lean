import WilsonSliceRegion

/-!
A quotient of marginals gives the conditional density against a
fresh Haar field for all additional links. Its normalization and
its integrals against tests hold pointwise in the retained field.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time.Information
open Fold Wave

namespace Region
variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (A B : Region N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
  (U : Field G N)

def conditional (V : Field G N) := B.density ct β (A.join U V) / A.density ct β U

theorem positive (V : Field G N) : 0 < A.conditional B ct β U V :=
  div_pos (B.pos ct β _) (A.pos ct β _)

theorem cont : Continuous (A.conditional B ct β U) :=
  ((B.density ct β).continuous.comp ((sew_cont A.d A.k).comp
    (continuous_const.prodMk continuous_id))).div_const _

theorem normalize (h : A.sub B) :
    (∫ V, A.conditional B ct β U V ∂base G N) = 1 := by
  unfold conditional
  rw [integral_div]
  change A.avg (B.density ct β) U / A.density ct β U = 1
  have e : A.avg (B.density ct β) = A.density ct β :=
    A.tower B h ⟨weight β,weight_cont ct β⟩
  rw [e,div_self (A.pos ct β _).ne']

abbrev given := project A.d A.k ct β

theorem evaluate (h : A.sub B) (f : Obs G N) (hf : B.reads f) :
    (∫ V, A.conditional B ct β U V * f (A.join U V) ∂base G N) =
      A.given ct β f U := by
  let w : Obs G N := ⟨weight β,weight_cont ct β⟩
  have e : A.avg (B.density ct β * f) = A.avg (w*f) := by
    rw [density,← B.extract w f hf,A.tower B h]
  simp only [conditional,div_mul_eq_mul_div,integral_div]
  change A.avg (B.density ct β * f) U / A.density ct β U = _
  rw [e]
  rfl

theorem log_eq (V : Field G N) :
    Real.log (A.conditional B ct β U V) = (B.logD ct β - A.logD ct β) (A.join U V) := by
  rw [conditional,Real.log_div (B.pos ct β _).ne' (A.pos ct β _).ne',
    ContinuousMap.sub_apply,show A.logD ct β (A.join U V) = _ from A.log_reads ct β U V]
  rfl

variable [IsProbabilityMeasure (law G N β)]

theorem mean (f : Obs G N) :
    (∫ V, A.given ct β f V ∂law G N β) = ∫ V, f V ∂law G N β := by
  have e := project_test A.d A.k ct β f 1 (fun _ _ => rfl)
  change (∫ V, A.given ct β f V * 1 ∂law G N β) = ∫ V, f V * 1 ∂law G N β at e
  simpa only [mul_one] using e

#print axioms normalize
#print axioms evaluate
#print axioms log_eq
#print axioms mean
end Region
end ObliqueWilson.Time.Information
