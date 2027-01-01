import Thermal.FluxReduce

/-! Three sweeps suffice. Each one removes all components transverse
to a new axis and preserves the earlier vanishings. -/

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {N : Sides} {w : BitFace N}

theorem sweep_preserve {d : Dir} {r : Fin (N d)} (h : emptySlice w d r)
    {i : Dir} (hi : i ≠ d) (m : Fin (N i)) : emptySlice (residual w i m) d r := by
  have ht (x : Site N) (hx : x d = r) (j : Dir) (hj : j ≠ d) (k : Fin (N i)) :
      sweepSum w i x j k = 0 := by
    refine Finset.sum_eq_zero fun l _ => ?_
    split
    · exact h _ (by rw [Function.update_of_ne hi.symm,hx]) _ _ hi hj
    rfl
  have he (x : Site N) (hx : x d = r) (j : Dir) (hj : j ≠ d) :
      bitSweep w i m x j = 0 := by
    simp [bitSweep,sweepLine,ht x hx j hj]
  intro x hx j k hj hk
  have h₁ : step x j d = r := by simp only [step,if_neg hj.symm,hx]
  have h₂ : step x k d = r := by simp only [step,if_neg hk.symm,hx]
  simp only [residual,Pi.sub_apply,h x hx j k hj hk,bitCurl,he _ hx j hj,he _ hx k hk,
    he _ h₁ k hk,he _ h₂ j hj,sub_self]

theorem sweep_keep {d : Dir} (h : ∀ x, transverseZero w d x)
    {i : Dir} (hi : i ≠ d) (m : Fin (N i)) (x : Site N) :
    transverseZero (residual w i m) d x :=
  sweep_preserve (d := d) (r := x d) (fun y _ => h y) hi m x rfl

theorem fill_from_slices (hw : bitClosed w) (hm : ∀ i, ∃ m, emptySlice w i m) :
    ∃ c, bitCurl c = w := by
  obtain ⟨a,ha⟩ := hm 0
  obtain ⟨b,hb⟩ := hm 1
  obtain ⟨c,hc⟩ := hm 2
  let u := residual w 0 a
  let v := residual u 1 b
  let z := residual v 2 c
  have hu : bitClosed u := closed_sub hw (curl_closed _)
  have hv : bitClosed v := closed_sub hu (curl_closed _)
  have hu₀ : ∀ x, transverseZero u 0 x := sweep_axis hw ha
  have hv₀ : ∀ x, transverseZero v 0 x := sweep_keep hu₀ (by decide) b
  have hv₁ : ∀ x, transverseZero v 1 x :=
    sweep_axis hu (sweep_preserve hb (by decide) a)
  have hz₀ : ∀ x, transverseZero z 0 x := sweep_keep hv₀ (by decide) c
  have hz₁ : ∀ x, transverseZero z 1 x := sweep_keep hv₁ (by decide) c
  have hz₂ : ∀ x, transverseZero z 2 x :=
    sweep_axis hv (sweep_preserve (sweep_preserve hc (by decide) a) (by decide) b)
  have he (x : Site N) (j k : Dir) : z x j k = 0 := by
    have hh : ∀ j k : Dir, (j ≠ 0 ∧ k ≠ 0) ∨ (j ≠ 1 ∧ k ≠ 1) ∨ (j ≠ 2 ∧ k ≠ 2) := by decide
    rcases hh j k with h|h|h
    · exact hz₀ x j k h.1 h.2
    · exact hz₁ x j k h.1 h.2
    · exact hz₂ x j k h.1 h.2
  refine ⟨bitSweep w 0 a + bitSweep u 1 b + bitSweep v 2 c,?_⟩
  funext x j k
  have hf : w x j k - bitCurl (bitSweep w 0 a) x j k - bitCurl (bitSweep u 1 b) x j k -
      bitCurl (bitSweep v 2 c) x j k = 0 := he x j k
  simp only [bitCurl,Pi.add_apply] at hf ⊢
  linear_combination -hf

#print axioms sweep_preserve
#print axioms sweep_keep
#print axioms fill_from_slices
end
end GapChain.Thermal
