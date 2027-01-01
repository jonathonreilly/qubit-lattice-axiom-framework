import RadiusGaugeAll

/-! Lower bound for the Wilson partition function by an exact integration over additional gauge variables. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Line
open Overlap.Two Tube

theorem changed_integrable (s : Finset (Edge N)) (U : Field G N) :
    Integrable (fun V => productW β s bare (changed U V)) (base G N) :=
  ((bare_cont β s).comp (changed_cont U)).integrable_of_hasCompactSupport
    (HasCompactSupport.of_compactSpace _)

theorem lower_chain (N : ℕ) [NeZero N] (bp : 0 ≤ β) :
    I (128*β) ^ (4*N^4) ≤ Pressure.partition G N β * I (64*β) ^ F N := by
  have h (U : Field G N) :
      (∫ V, productW (128*β) univ bare (changed U V) ∂base G N) ≤
        weight β U * I (64*β) ^ F N := by
    rw [← gauge_integral _ U,← integral_const_mul]
    exact integral_mono (changed_integrable _ _ U)
      ((changed_integrable _ _ U).const_mul _) (gauge_compare β bp U)
  have c : Continuous (Function.uncurry (fun U V : Field G N =>
      productW (128*β) univ bare (changed U V))) :=
    (bare_cont (128*β) univ).comp gauge_cont
  have i := c.integrable_of_hasCompactSupport (μ:=(base G N).prod (base G N))
    (HasCompactSupport.of_compactSpace _)
  rw [← changed_all,Pressure.partition,← integral_mul_const]
  exact integral_mono i.integral_prod_left
    (((weight_cont ct β).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)).mul_const _) h

theorem pos_partition (N : ℕ) [NeZero N] : 0 < Pressure.partition G N β :=
  Z_pos G ct N β

#print axioms changed_integrable
#print axioms lower_chain
#print axioms pos_partition
end Line
end ObliqueWilson.Time.Staple.Radius
