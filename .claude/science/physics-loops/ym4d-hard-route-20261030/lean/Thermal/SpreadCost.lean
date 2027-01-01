import Thermal.TurnRange
import Thermal.EntropyUpper

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section

variable {R : Box}

theorem spread_scalar {H a b : ℝ} (hh : 0 ≤ H) (hu : H ≤ 1/4)
    (ha : 0 < a) (hb : 0 < b) (hl : Real.log a ≤ H + Real.log b)
    (hr : Real.log b ≤ H + Real.log a) : (a-b)^2 ≤ 4 * H^2 * a^2 := by
  have hm {x y : ℝ} (hx : 0 < x) (hy : 0 < y)
      (h : Real.log x ≤ H + Real.log y) : x-y ≤ H*x := by
    have he := Real.log_le_sub_one_of_pos (div_pos hy hx)
    rw [Real.log_div hy.ne' hx.ne'] at he
    have := (le_div_iff₀ hx).mp (show 1-H ≤ y/x by linarith)
    linarith
  have h₁ := hm ha hb hl
  have h₂ := hm hb ha hr
  have h₃ : b ≤ 2 * a := by nlinarith
  have h₄ : b-a ≤ 2*H*a := by nlinarith
  have h₅ : a-b ≤ 2*H*a := by nlinarith
  linarith only [mul_nonneg (sub_nonneg.mpr h₄) (sub_nonneg.mpr h₅)]

theorem spread_cost {k : PairFn (Slice R)} {H : ℝ} (hh : 0 ≤ H) (hu : H ≤ 1/4)
    (hk : StrictAmp k) (hs : endSpread H k) (s : List (Edge R)) :
    chainCost s k 1 ≤ 16*H^2 * costMass k := by
  let u : C(Slice R,ℝ) := ⟨fun x => k (x,1),by fun_prop⟩
  have hp : StrictAmp (1 : PairFn (Slice R)) := fun _ => one_pos
  have hv : StrictAmp (firstWeight u) := fun z => hk (z.1,1)
  have he (z) : logDist k 1 z - Real.log (u z.1) ≤ H := by
    simp only [logDist,ContinuousMap.one_apply,Real.log_one,sub_zero,sub_le_iff_le_add]
    exact hs z.1 z.2 1
  refine (chain_upper s hk hp hv hh he).trans ?_
  simp only [ContinuousMap.one_apply,mul_one,costMass,mass2,← integral_const_mul]
  refine integral_mono
    (Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _))
    (Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _))
    fun z => ?_
  have ht := spread_scalar hh hu (hk z) (hk (z.1,1)) (hs z.1 z.2 1) (hs z.1 1 z.2)
  change (4*H+3) * (k z - k (z.1,1))^2 ≤ _
  linarith only [ht,mul_le_mul_of_nonneg_right hu (sq_nonneg (k z - k (z.1,1)))]

#print axioms spread_scalar
#print axioms spread_cost
end
end GapChain.Thermal
