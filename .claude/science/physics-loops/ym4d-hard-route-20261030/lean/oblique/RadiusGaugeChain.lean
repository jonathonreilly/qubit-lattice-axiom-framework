import RadiusTimeUpper

/-! Averaging an independent site gauge charges exactly one Haar factor per nonclosing time link. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Line
open Overlap.Two Tube

def siteGauge (V : Field G N) (x : Site N) := V x 3

def changed (U V : Field G N) := Fold.gauge (siteGauge V) U

omit [NeZero N] in
theorem gauge_cont : Continuous (Function.uncurry (changed (N:=N))) := by
  unfold Function.uncurry changed Fold.gauge siteGauge
  fun_prop

theorem change_int (V : Field G N) (f : Field G N → ℝ) :
    (∫ U, f (changed U V) ∂base G N) = ∫ U, f U ∂base G N := by
  simpa only [changed,vary,Pi.one_apply,one_mul] using vary_int (G:=G) 1 (siteGauge V) f

def gaugeTree (U : Field G N) (e : Edge N) (V : Field G N) := bare e (changed U V)

theorem gauge_triangular (U : Field G N) : triangular (temporal N) (gaugeTree U) := by
  rintro ⟨y,i⟩ he ⟨x,j⟩ hk le t V
  have a : i = 3 := mem_singleton.mp (mem_product.mp he).2
  have b : j = 3 := mem_singleton.mp (mem_product.mp hk).2
  subst i j
  have d := time_off (x:=x) (y:=y) (mem_product.mp hk).1 le
  simp only [gaugeTree,bare,changed,Fold.gauge,siteGauge,actAt,Prod.mk.injEq,and_true,
    ← show axisAt N 3 = Pi.single (3 : Fin 4) 1 from rfl,if_neg d]
  split <;> simp [mul_assoc]

theorem gauge_integral (U : Field G N) :
    (∫ V, productW β (temporal N) bare (changed U V) ∂base G N) = I β ^ F N := by
  change (∫ V, productW β (temporal N) (gaugeTree U) V ∂base G N) = _
  have c : ∀ e ∈ temporal N, Continuous (gaugeTree U e) := by
    intro e _
    unfold gaugeTree bare changed Fold.gauge siteGauge
    fun_prop
  rw [triangular_int β c (gauge_triangular U),card_temporal]

#print axioms gauge_cont
#print axioms change_int
#print axioms gauge_triangular
#print axioms gauge_integral
end Line
end ObliqueWilson.Time.Staple.Radius
