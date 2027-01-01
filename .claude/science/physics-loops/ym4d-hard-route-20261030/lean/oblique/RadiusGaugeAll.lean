import RadiusLinkCount

/-! Average the changed field in both orders and bound the Wilson action pointwise. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Line
open Overlap.Two Tube

omit [NeZero N] in
theorem changed_cont (U : Field G N) : Continuous (changed U) :=
  by unfold changed Fold.gauge siteGauge; fun_prop

omit [NeZero N] in
theorem bare_cont (s : Finset (Edge N)) : Continuous (productW β s bare) := by
  apply product_cont
  intro k _
  unfold bare
  fun_prop

theorem changed_all (N : ℕ) [NeZero N] :
    (∫ U, ∫ V, productW β univ bare (changed U V) ∂base G N ∂base G N) =
      I β ^ (4*N^4) := by
  let f := productW (N:=N) β univ bare
  let Y (U V) := f (changed U V)
  have c : Continuous (Function.uncurry Y) := (bare_cont β univ).comp gauge_cont
  have d (V) : (∫ U, Y U V ∂base G N) = I β ^ (4*N^4) := by
    have sz : (univ : Finset (Edge N)).card = 4*N^4 := by
      simp [Edge,Site,ZMod.card,mul_comm]
    rw [change_int V f,bare_int,sz]
  change (∫ U, ∫ V, Y U V ∂base G N ∂base G N) = _
  rw [integral_integral_swap (c.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))]
  simp only [d,integral_const,probReal_univ,one_smul]

theorem links_partial (U : Field G N) :
    ∑ k ∈ temporal N, defect (bare k U) ≤ allLinks U :=
  sum_le_sum_of_subset_of_nonneg (subset_univ _) fun _ _ _ => (defect_bound _).1

theorem gauge_compare (bp : 0 ≤ β) (U V : Field G N) :
    productW (128*β) univ bare (changed U V) ≤
      weight β U * productW (64*β) (temporal N) bare (changed U V) := by
  have e : action G (changed U V) = action G U := by
    simp only [changed,action,gauge_face (G:=G) (su_cyclic 2 (by decide))]
  have a := action_links (changed U V)
  rw [e] at a
  rw [product_exp,product_exp,weight,← Real.exp_add,Real.exp_le_exp]
  change -(128*β)*allLinks (changed U V) ≤ _
  linarith only [mul_le_mul_of_nonneg_left a bp,
    mul_le_mul_of_nonneg_left (links_partial (changed U V)) bp]

#print axioms changed_cont
#print axioms bare_cont
#print axioms changed_all
#print axioms links_partial
#print axioms gauge_compare
end Line
end ObliqueWilson.Time.Staple.Radius
