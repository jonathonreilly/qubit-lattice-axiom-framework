import Thermal.LayerLoss
import Thermal.SheetAverage
import Thermal.RealPair

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {L : ℕ}

def layerRate (β : ℝ) (L : ℕ) (b : Bits) := (L:ℝ) * Real.exp (-2*β*activeDirs b*(L:ℝ)^2)

def rowWeight (β : ℝ) (x : Slice (cube L)) : C(RowSpace L, ℝ) :=
  ⟨fun z => temporal β (cube L) (x,gaugeAction (cube L) z),by fun_prop⟩

theorem row_bound {β : ℝ} (hb : 0 ≤ β) (b : Bits) (x : Slice (cube L))
    (f : C(RowSpace L, ℝ)) (hf : ∀ s z, f (moveSheet b s * z) = -f z) :
    let μ := (sliceHaar (cube L)).prod (gaugeHaar (cube L))
    (∫ z, rowWeight β x z * f z ∂μ) ≤
      Real.exp (-layerRate β L b) * ∫ z, rowWeight β x z * |f z| ∂μ := by
  let μ := (sliceHaar (cube L)).prod (gaugeHaar (cube L))
  let : μ.IsMulLeftInvariant := ⟨fun c =>
    ((measurePreserving_mul_left (sliceHaar (cube L)) c.1).prod
      (measurePreserving_mul_left (gaugeHaar (cube L)) c.2)).map_eq⟩
  let w := rowWeight β x
  let c := moveSheet (L := L) b
  let m (s : Fin L) := Real.exp (-2 * β * layerSize b s)
  have hw (z : RowSpace L) : 0 < w z := Real.exp_pos _
  have he (z : RowSpace L) : w z = Real.exp (-β * rowCost x z) := rfl
  have hd (s t : Fin L) (h : s ≠ t) (z : RowSpace L) :
      w (c s*z) * w (c t*z) = w z * w (c s*(c t*z)) := by
    simp only [he,← Real.exp_add,← mul_add,c,disjoint_cost b x s t h]
  have hm (s : Fin L) (z : RowSpace L) : m s * w z ≤ w (c s*z) := by
    unfold m c
    rw [he,he,← Real.exp_add,Real.exp_le_exp]
    linarith only [mul_le_mul_of_nonneg_left (change_cost b x s z) hb]
  refine (asymmetry_bound μ w hw c (move_twice b) hd f hf Finset.univ m hm).trans ?_
  exact mul_le_mul_of_nonneg_right (Real.exp_le_exp.mpr (neg_le_neg (layer_rate b L)))
    (integral_nonneg fun z => mul_nonneg (hw _).le (abs_nonneg _))

def rowTest (β : ℝ) (x : Slice (cube L)) (f : C(Slice (cube L), ℝ)) :
    C(RowSpace L, ℝ) :=
  ⟨fun z => halfWeight β (cube L) x * halfWeight β (cube L) z.1 * (f x * f z.1),by fun_prop⟩

theorem row_integral (β : ℝ) (x : Slice (cube L)) (f : C(Slice (cube L), ℝ)) :
    (∫ z, rowWeight β x z * rowTest β x f z
        ∂(sliceHaar (cube L)).prod (gaugeHaar (cube L))) =
    ∫ y, transferKernel β (cube L) (x,y) * (f x * f y) ∂sliceHaar (cube L) := by
  rw [integral_prod _ (Continuous.integrable_of_hasCompactSupport
    (by fun_prop) (HasCompactSupport.of_compactSpace _))]
  apply integral_congr_ae
  filter_upwards with y
  let w := halfWeight β (cube L)
  let k := fun g => temporal β (cube L) (x,gaugeAction (cube L) (y,g))
  change (∫ g, k g * (w x * w y * (f x * f y)) ∂gaugeHaar (cube L)) =
    w x * w y * (∫ g, k g ∂gaugeHaar (cube L)) * (f x * f y)
  rw [integral_mul_const]
  ring

#print axioms row_bound
#print axioms row_integral
end
end GapChain.Thermal
