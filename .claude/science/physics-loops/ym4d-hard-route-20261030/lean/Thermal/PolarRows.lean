import Thermal.BridgeRows
import Thermal.PolarLink

namespace GapChain.Thermal
open Wilson Filter
noncomputable section

variable {R : Box} {β : ℝ} {c : Edge R → Edge R → ℝ}

/-- It suffices to bound one test, for exterior changes by central signs. -/
def polarCosts (β : ℝ) (s t : ℕ) (x z : Slice R) (c : Edge R → Edge R → ℝ) :=
  ∀ i j, i ≠ j → ∀ w, w i = 1 →
    polarMean β s t x z i w - polarMean β s t x z i (turn j (dark R) w) ≤ c i j

theorem polar_band (hv : R.Valid) (hb : 0 ≤ β) (s t : ℕ) (x z : Slice R)
    (h : polarCosts β s t x z c) (i : Edge R) (k : Fin 3) :
    1 - polarError β ≤ ∑ j ∈ bandSet i k, c i j := by
  refine (band_polar hv hb s t x z i k).trans ?_
  have he := band_telescope i (fun w => -polarMean β s t x z i w) (c i)
    (fun j hij w hw => by linarith only [h i j hij w hw])
    (bandSet i k) (by simp [bandSet]) (bandSigns i k) (by
      intro j
      by_cases hj : j = i <;> simp [bandSet,bandSigns,hj])
  linarith only [he]

theorem polar_row (hv : R.Valid) (hb : 0 ≤ β) (s t : ℕ) (x z : Slice R)
    (h : polarCosts β s t x z c) (i : Edge R) :
    3*(1 - polarError β) ≤ ∑ j ∈ Finset.univ.erase i, c i j := by
  rw [← band_partition]
  have hh := Finset.sum_le_sum (s := Finset.univ)
    (fun k _ => polar_band hv hb s t x z h i k)
  norm_num at hh
  linarith only [hh]

theorem polar_limit : Tendsto polarError atTop (nhds 0) := by
  have hf : Tendsto (fun b : ℝ => -b/4) atTop atBot := by
    apply tendsto_atBot.mpr
    intro a
    filter_upwards [eventually_ge_atTop (-4*a)] with b hb
    linarith
  have he : Tendsto (fun b : ℝ => Real.exp (-b/4)) atTop (nhds 0) :=
    Real.tendsto_exp_atBot.comp hf
  change Tendsto (fun b : ℝ => Real.exp (-b/4) / poleMass 1 +
    Real.exp (-b/4) / poleMass centerMinus) atTop (nhds 0)
  simpa only [zero_div,add_zero] using
    (he.div_const (poleMass 1)).add (he.div_const (poleMass centerMinus))

theorem polar_uniform {r : ℝ} (hr : r < 3) :
    ∀ᶠ b : ℝ in atTop, ∀ (Q : Box), Q.Valid → ∀ s t : ℕ, ∀ x z : Slice Q,
      ∀ d : Edge Q → Edge Q → ℝ, polarCosts b s t x z d →
        ∀ i, r < ∑ j ∈ Finset.univ.erase i, d i j := by
  filter_upwards [eventually_ge_atTop (0:ℝ),
    polar_limit.eventually (gt_mem_nhds (by linarith : (0:ℝ) < 1-r/3))] with b hb he
  intro Q hv s t x z d h i
  change polarError b < 1-r/3 at he
  exact lt_of_lt_of_le (by linarith only [he]) (polar_row hv hb s t x z h i)

#print axioms polar_band
#print axioms polar_row
#print axioms polar_limit
#print axioms polar_uniform
end
end GapChain.Thermal
