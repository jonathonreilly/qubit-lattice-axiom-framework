import Thermal.SwapSide
import Thermal.BothLinks

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section

variable {R : Box} {k : PairFn (Slice R)}

theorem sum_sides {c : SU2 → SU2 → ℝ} (hc : Continuous (Function.uncurry c))
    {d : SU2 → ℝ} (hd : Integrable d linkHaar)
    (he : ∀ h, d h ≤ ∫ t, c h t + c t h ∂linkHaar) :
    (∫ h, d h ∂linkHaar) ≤ 2 * twiceMean c := by
  have hr : Continuous (Function.uncurry (fun h t => c t h)) :=
    hc.comp (continuous_swap : Continuous (Prod.swap : SU2 × SU2 → SU2 × SU2))
  have hj : Integrable (fun h => ∫ t, c h t + c t h ∂linkHaar) linkHaar :=
    Continuous.integrable_of_hasCompactSupport
      (link_mean_cont (F := fun h t => c h t + c t h) (hc.add hr))
      (HasCompactSupport.of_compactSpace _)
  refine (integral_mono hd hj he).trans_eq ?_
  have ht := mean_combine (f := c) (g := fun h t => c t h) hc hr 1 1
  rw [mean_transpose c hc] at ht
  simpa only [twiceMean,one_mul,two_mul] using ht

theorem local_swap (f e : Edge R) (hk : StrictAmp k) (z : Slice R × Slice R) :
    (∫ h, (k (put e h z) - recoupled f e k hk (put e h z))^2 ∂linkHaar) ≤
      2 * swapLoss f e k z := by
  have hi : Integrable (fun h =>
      (k (put e h z) - recoupled f e k hk (put e h z))^2) linkHaar :=
    Continuous.integrable_of_hasCompactSupport (by unfold put; fun_prop)
      (HasCompactSupport.of_compactSpace _)
  rw [swapLoss,← mul_div_assoc,le_div_iff₀ (sq_pos_of_pos (hidden_pos e (front_pos f hk) z)),
    ← integral_mul_const]
  exact sum_sides (side_fixed f e k z) (hi.mul_const _) (two_sides f e hk z)

def swapCharge (f e : Edge R) (k : PairFn (Slice R)) :=
  ∫ z, swapLoss f e k z ∂boundaryLaw R

theorem square_swap (f e : Edge R) (hk : StrictAmp k) :
    pairSquare k hk f e ≤ 2 * swapCharge f e k := by
  let q := (k - recoupled f e k hk)^2
  have hi : Integrable (Function.uncurry (fun (z : Slice R × Slice R) h => q (put e h z)))
      ((boundaryLaw R).prod linkHaar) :=
    Continuous.integrable_of_hasCompactSupport (by unfold Function.uncurry put; fun_prop)
      (HasCompactSupport.of_compactSpace _)
  have he : pairSquare k hk f e = ∫ z, ∫ h, q (put e h z) ∂linkHaar ∂boundaryLaw R := by
    rw [integral_integral_swap (f := fun z h => q (put e h z)) hi]
    simp only [put_integral e _ q,integral_const,probReal_univ,one_smul]
    rfl
  rw [he,swapCharge,← integral_const_mul]
  exact integral_mono hi.integral_prod_left (((swap_cont f e hk).integrable_of_hasCompactSupport
    (HasCompactSupport.of_compactSpace _)).const_mul _) (local_swap f e hk)

def swapSum (s l : List (Edge R)) (k : PairFn (Slice R)) :=
  along l fun v e => along s fun u f => swapCharge f e (twoEnds k u v)

theorem sum_swap (s l : List (Edge R)) (hk : StrictAmp k) :
    squareSum s l _ hk ≤ 2 * swapSum s l k := by
  rw [swapSum,← along_scale]
  refine along_le l _ _ fun v e _ _ => ?_
  rw [← along_scale]
  exact along_le s _ _ fun u f _ _ => square_swap f e (twoEnds_pos hk u v)

#print axioms sum_sides
#print axioms local_swap
#print axioms square_swap
#print axioms sum_swap
end
end GapChain.Thermal
