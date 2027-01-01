import RadiusOpenChains

/-! Retain the time plaquettes with nonclosing time links. Their Haar integral is exact. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Line
open Overlap.Two Tube

def lineLoop (k : Edge N) (U : Field G N) :=
  U k.1 k.2 * U (k.1 + axisAt N k.2) 3 *
    (U (k.1 + axisAt N 3) k.2)⁻¹ * (U k.1 3)⁻¹

omit [NeZero N] in
theorem line_cont (k : Edge N) : Continuous (lineLoop k) := by
  unfold lineLoop
  fun_prop

theorem line_triangular : triangular (spatial N) lineLoop := by
  intro e he k hk le t U
  have a : e.2 < 3 := mem_Iio.mp (mem_product.mp he).2
  have b := time_off (x:=k.1) (y:=e.1) (mem_product.mp hk).1 le
  have d (x : Site N) : (x,3) ≠ e := fun h => a.ne' (congrArg Prod.snd h)
  have r : (k.1 + axisAt N 3,k.2) ≠ e := fun h => b (congrArg Prod.fst h)
  simp only [lineLoop,actAt,if_neg (d _),if_neg r,Prod.mk.eta]
  split <;> simp [mul_assoc]

theorem time_product :
    (∫ U, productW β (spatial N) lineLoop U ∂base G N) = I β ^ (3*F N) := by
  rw [triangular_int β (fun k _ => line_cont k) line_triangular,card_spatial]

omit [NeZero N] in
theorem product_exp (s : Finset (Edge N)) (Y : Edge N → Field G N → G.Carrier)
    (U : Field G N) :
    productW β s Y U = Real.exp (-β * ∑ k ∈ s, defect (Y k U)) := by
  rw [mul_sum,Real.exp_sum]
  rfl

#print axioms line_triangular
#print axioms time_product
#print axioms product_exp
end Line
end ObliqueWilson.Time.Staple.Radius
