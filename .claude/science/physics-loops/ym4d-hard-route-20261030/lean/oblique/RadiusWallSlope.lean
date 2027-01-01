import RadiusGaugeChain
import RadiusSites
import RadiusEarlySite

/-! The divergence term in the corrected shear has a scalar trace formula. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Surface
open Overlap.Two Ward LinkMirror

def traceAt (i : Fin 4) (s t : Bool) (U : Field G N) := τ (plaquette U i 0 s t)

def splitAt (i : Fin 4) (s : Bool) (U : Field G N) :=
  traceAt i s false U - traceAt i s true U

def contrast (U : Field G N) :=
  splitAt 1 true U + splitAt 1 false U + (splitAt 3 true U + splitAt 3 false U)

variable (j : Fin 3) (i : Fin 4)

theorem spin_coord (w : SU) (s : Bool) :
    coord (spin Ward.unit j s * w) j.succ = if s then -τ w else τ w := by
  have e : τ (spin Ward.unit j (!s) * (spin Ward.unit j s * w)) = τ w := by
    rw [← Response.inverse,inv_mul_cancel_left]
  rw [Response.linear] at e
  cases s <;> simp [Ward.unit] at e ⊢ <;> linarith only [e]

omit [NeZero N] in
theorem slope_trace (hn : 2 ≤ N) (a : i ≠ 0) (U : Field G N) :
    slope j i N U = splitAt i true U / 4 := by
  simp only [Ward.slope,Ward.mag,ContinuousMap.coe_mk,Wall.component,Wall.impulse,
    Ward.moved _ j i hn a,↓reduceIte,Bool.false_eq_true,splitAt,traceAt]
  have r (s t : Bool) :
      coord ((show G.Carrier from spin Ward.unit j s) * plaquette U i 0 true t) j.succ =
        if s then -τ (plaquette U i 0 true t) else τ (plaquette U i 0 true t) :=
    spin_coord j _ s
  simp only [r,↓reduceIte,Bool.false_eq_true]
  ring

omit [NeZero N] in
theorem reversed_trace (b : i = 1 ∨ i = 3) (s t : Bool) (U : Field G N) :
    plaquette (mirror i U) i 0 s t = plaquette U i 0 (!s) t := by
  have e : swap i 0 = 0 := by rcases b with rfl|rfl <;> decide
  simp only [Ward.mirror,swap_square,swap_self,swap_two,e,Wall.at_origin,Shear.turn,↓reduceIte,
    show (0:Fin 4) ≠ 2 by decide]

omit [NeZero N] in
theorem slope_back (hn : 2 ≤ N) (b : i = 1 ∨ i = 3) (U : Field G N) :
    slope j i N (mirror i U) = splitAt i false U / 4 := by
  have a : i ≠ 0 := by rcases b with rfl|rfl <;> decide
  simp only [slope_trace j i hn a,splitAt,traceAt,reversed_trace i b,Bool.not_true]

#print axioms spin_coord
#print axioms slope_trace
#print axioms reversed_trace
#print axioms slope_back
end Surface
end ObliqueWilson.Time.Staple.Radius
