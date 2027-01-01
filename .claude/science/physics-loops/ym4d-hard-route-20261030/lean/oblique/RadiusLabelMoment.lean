import RadiusLabelHalves

/-! The law of an arbitrary string of cell labels is cyclic. Its moment pairs the two independently labelled halves. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Board
open Columns
variable {B : ℕ}

variable {ι : Type} (Y : ι → SumField N) (v w : ZMod N → ι)

def rowWeight (B : ℕ) (U : Field G N) :=
  Real.exp (∑ i ∈ range B, Y (v i) i U)
def logField (U : Field G N) := ∑ t, Y (v t) t U
def moment := ∫ U, Real.exp (logField Y v U) ∂law G N β

variable (d : ∀ i, Fits B (Y i))
include d

omit [NeZero N] in
theorem row_cont : Continuous (rowWeight Y v B) :=
  Real.continuous_exp.comp (continuous_finsetSum _ (fun _ _ => (d _).cont _))

omit [NeZero N] in
theorem row_reads : Wall.reads B (rowWeight Y v B) := by
  intro U V h
  apply congrArg Real.exp
  exact sum_congr rfl (fun i hi => (d _).read i (mem_range.mp hi) U V h)

theorem row_pair (per : N = 2*B) (U : Field G N) :
    Real.exp (logField Y (joinLabels v w B) U) =
      rowWeight Y v B U * rowWeight Y w B (Time.reflect 0 U) := by
  rw [logField,halves per,rowWeight,rowWeight,Real.exp_add]
  congr 2
  · exact sum_congr rfl (fun i hi =>
      congrArg (fun j => Y j i U) (labels_first v w per (mem_range.mp hi)))
  refine sum_congr rfl fun i hi => ?_
  rw [labels_back v w per (mem_range.mp hi),(d _).refl]

theorem moment_shift (z : ZMod N) :
    moment β Y (fun t => v (t+z)) = moment β Y v := by
  unfold moment
  rw [← translate_int (Pi.single 2 z) ct β (fun U =>
    Real.exp (logField Y (fun t => v (t+z)) U))]
  apply integral_congr_ae
  filter_upwards with U
  apply congrArg Real.exp
  refine Eq.trans ?_ (Equiv.sum_comp (Equiv.addRight z) (fun t => Y (v t) t U))
  apply sum_congr rfl
  intro t _
  rw [(d _).slide,add_comm z t]
  rfl

#print axioms row_cont
#print axioms row_reads
#print axioms row_pair
#print axioms moment_shift
end Board
end ObliqueWilson.Time.Staple.Radius
