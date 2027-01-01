import RadiusTimeProduct
import WilsonTimePressure

/-! Project the time plaquettes into the Wilson face sum and discard the other nonnegative terms. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Line
open Overlap.Two Tube

def timeFace (e : ↥(spatial N)) : Face N :=
  ⟨(e.val.1,e.val.2,3),mem_Iio.mp (mem_product.mp e.property).2⟩

theorem timeFace_inj : Function.Injective (timeFace (N:=N)) := by
  intro e k eq
  exact Subtype.ext (congrArg (fun p : Face N => (p.val.1,p.val.2.1)) eq)

omit [NeZero N] in
theorem pos_face (U : Field G N) (p : Face N) : 0 ≤ energy G U p := by
  obtain ⟨⟨x,i,j⟩,h⟩ := p
  exact (defect_bound (U x i * U (x+axisAt N i) j * (U (x+axisAt N j) i)⁻¹ * (U x j)⁻¹)).1

theorem keep_time (U : Field G N) :
    ∑ k ∈ spatial N, defect (lineLoop k U) ≤ action G U := by
  have c : (spatial N).attach.image timeFace ⊆ univ := subset_univ _
  have s := sum_le_sum_of_subset_of_nonneg (f:=energy G U) c (fun p _ _ => pos_face U p)
  rw [sum_image timeFace_inj.injOn] at s
  rw [← sum_attach (spatial N) (fun k => defect (lineLoop k U))]
  exact s

theorem upper_chain (N : ℕ) [NeZero N] (bp : 0 ≤ β) :
    Pressure.partition G N β ≤ I β ^ (3*F N) := by
  rw [← time_product β]
  refine integral_mono
    ((weight_cont ct β).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))
    ((product_cont β (fun k _ => line_cont k)).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)) ?_
  intro U
  rw [product_exp]
  exact Real.exp_le_exp.mpr (mul_le_mul_of_nonpos_left (keep_time U) (neg_nonpos.mpr bp))

#print axioms timeFace_inj
#print axioms pos_face
#print axioms keep_time
#print axioms upper_chain
end Line
end ObliqueWilson.Time.Staple.Radius
