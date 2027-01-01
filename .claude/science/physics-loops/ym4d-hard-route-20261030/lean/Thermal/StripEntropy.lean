import Thermal.StripDecay
import Thermal.ChainRow

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section

variable {R : Box}

/-- Squaring the small error keeps the rate when a strip is doubled. -/
theorem close_factor {a b d : ℝ} (ha : 0 < a) (hb : 0 < b)
    (hl : Real.log b ≤ Real.log a) (hu : Real.log a - Real.log b ≤ 2*d) :
    (a-b)^2 ≤ (2*d)^2 * a^2 := by
  have he := Real.log_le_sub_one_of_pos (div_pos hb ha)
  rw [Real.log_div hb.ne' ha.ne'] at he
  have h₁ := (Real.log_le_log_iff hb ha).mp hl
  have h₂ : (1 - 2*d)*a ≤ b := (le_div_iff₀ ha).mp (by linarith only [hu,he])
  rw [← mul_pow]
  exact pow_le_pow_left₀ (sub_nonneg.mpr h₁) (by linarith only [h₂]) _

theorem strip_product {k : PairFn (Slice R)} (hk : StrictAmp k) {d : ℝ}
    (hd : 0 ≤ d) (hd' : d ≤ 1)
    (h : ∀ x y u v, Real.log (k (x,y)) - Real.log (k (u,y)) -
      (Real.log (k (x,v)) - Real.log (k (u,v))) ≤ d)
    (s : List (Edge R)) :
    chainCost s k (lastWeight (rowAt k 1)) ≤ 44*d^2*costMass k := by
  let q := lastWeight (rowAt k 1)
  let u : C(Slice R,ℝ) := Real.exp (-d) • colAt k (1,1)
  have hq : StrictAmp q := fun z => hk (1,z.2)
  have hu : StrictAmp (firstWeight u) :=
    fun z => mul_pos (Real.exp_pos _) (div_pos (hk (z.1,1)) (hk (1,1)))
  have hl (z : Slice R × Slice R) :
      0 ≤ logDist k q z - Real.log (u z.1) ∧ logDist k q z - Real.log (u z.1) ≤ 2*d := by
    change 0 ≤ Real.log (k z) - Real.log (k (1,z.2)) -
      Real.log (Real.exp (-d) * (k (z.1,1) / k (1,1))) ∧
        Real.log (k z) - Real.log (k (1,z.2)) -
          Real.log (Real.exp (-d) * (k (z.1,1) / k (1,1))) ≤ 2*d
    rw [Real.log_mul (Real.exp_pos _).ne' (div_pos (hk _) (hk _)).ne',
      Real.log_div (hk _).ne' (hk _).ne',Real.log_exp]
    rcases z with ⟨x,y⟩
    constructor <;> linarith only [h x y 1 1,h 1 y x 1]
  refine (chain_upper s hk hq hu (show 0 ≤ 2*d by positivity) (fun z => (hl z).2)).trans ?_
  have he : (∫ z, (k z - u z.1*q z)^2 ∂boundaryLaw R) ≤ (2*d)^2*costMass k := by
    unfold costMass mass2
    rw [← integral_const_mul]
    refine integral_mono (Continuous.integrable_of_hasCompactSupport (by fun_prop)
      (HasCompactSupport.of_compactSpace _)) (Continuous.integrable_of_hasCompactSupport
      (by fun_prop) (HasCompactSupport.of_compactSpace _)) fun z => ?_
    have hp : 0 < u z.1 := hu z
    have hh := hl z
    unfold logDist at hh
    apply close_factor (hk z) (mul_pos hp (hq z)) <;>
      rw [Real.log_mul hp.ne' (hq z).ne'] <;> linarith only [hh.1,hh.2]
  refine (mul_le_mul_of_nonneg_left he (by positivity : 0 ≤ 4*(2*d)+3)).trans ?_
  have hh : 0 ≤ costMass k := (cost_pos hk).le
  rw [← mul_assoc]
  apply mul_le_mul_of_nonneg_right _ hh
  linarith only [mul_le_mul_of_nonneg_right hd' (sq_nonneg d)]

#print axioms close_factor
#print axioms strip_product
end
end GapChain.Thermal
