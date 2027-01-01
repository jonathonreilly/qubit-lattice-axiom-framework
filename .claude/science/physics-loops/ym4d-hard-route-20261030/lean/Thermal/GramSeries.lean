import Thermal.GramEntries

/-! Reserve the zeroth and fourth terms of the exponential series.
Both are needed to control a loop after subtracting its mean. -/

namespace GapChain.Thermal
open Wilson Kernel Filter
noncomputable section

variable {X : Type*} [TopologicalSpace X] [CompactSpace X]
variable {q r : PairFn X}

def InCone (q : PairFn X) := q ∈ closure {p | FiniteGram p}

theorem cone_add (hq : InCone q) (hr : FiniteGram r) : InCone (q+r) := by
  refine (isClosed_closure.preimage (show Continuous (fun k : PairFn X => k+r) by
    fun_prop)).closure_subset_iff.mpr ?_ hq
  exact fun _ h => subset_closure (FiniteGram.add h hr)

theorem cone_mul (hq : InCone q) (hr : InCone r) : InCone (q*r) := by
  refine (isClosed_closure.preimage (show Continuous (fun k : PairFn X => q*k) by
    fun_prop)).closure_subset_iff.mpr ?_ hr
  intro p hp
  refine (isClosed_closure.preimage (show Continuous (fun k : PairFn X => k*p) by
    fun_prop)).closure_subset_iff.mpr ?_ hq
  exact fun _ h => subset_closure (FiniteGram.mul h hp)

omit [CompactSpace X] in
theorem cone_scale (hq : InCone q) {c : ℝ} (hc : 0 ≤ c) : InCone (c • q) := by
  refine (isClosed_closure.preimage (continuous_const_smul c)).closure_subset_iff.mpr ?_ hq
  exact fun _ h => subset_closure (FiniteGram.smul h hc)

theorem reserve_four (hq : FiniteGram q) :
    InCone (NormedSpace.exp q - (1 + (1/24:ℝ) • q^4)) := by
  let a (n : ℕ) := ((n.factorial:ℝ)⁻¹) • q^n
  have ht : HasSum a (NormedSpace.exp q) := NormedSpace.exp_series_hasSum_exp' (𝕂 := ℝ) q
  have he : ∑ n ∈ ({0,4} : Finset ℕ), a n = 1 + (1/24:ℝ) • q^4 := by
    norm_num [a,Nat.factorial]
  rw [← he]
  apply mem_closure_of_tendsto (ht.sub_const (∑ n ∈ ({0,4} : Finset ℕ), a n))
  filter_upwards [eventually_ge_atTop ({0,4} : Finset ℕ)] with s hs
  change FiniteGram ((∑ n ∈ s, a n) - _)
  rw [← Finset.sum_sdiff_eq_sub hs]
  exact FiniteGram.sum _ _ fun n _ => (hq.pow n).smul (by positivity)

def fourWeight (β : ℝ) := min (1/2:ℝ) ((β/2)^4/(24*8192))

theorem fourWeight_pos {β : ℝ} (hb : 0 < β) : 0 < fourWeight β := by
  unfold fourWeight
  positivity

theorem center_four (hq : FiniteGram q) {f : C(X, ℝ)} (hf : Controls (q^4) 4096 f)
    {α β : ℝ} (ha : |α| ≤ 1) (hb : 0 < β) :
    InCone (NormedSpace.exp ((β/2) • q) -
      fourWeight β • gram (f - ContinuousMap.const X α)) := by
  let w := fourWeight β
  have hw : 0 ≤ w := (fourWeight_pos hb).le
  have hw₀ : 0 ≤ 1 - 2*w*α^2 := by
    have h := pow_le_pow_left₀ (abs_nonneg α) ha 2
    rw [sq_abs,one_pow] at h
    linarith only [mul_le_mul_of_nonneg_left h hw,show w ≤ 1/2 from min_le_left _ _]
  have hw₄ : 0 ≤ 1/24*(β/2)^4-8192*w := by
    linarith only [show w ≤ (β/2)^4/(24*8192) from min_le_right _ _]
  have k := (FiniteGram.const (X := X) hw₀).add ((hq.pow 4).smul hw₄)
  have p := (FiniteGram.smul hf (show 0 ≤ 2*w by positivity)).add
    ((FiniteGram.atom (f + ContinuousMap.const X α)).smul hw)
  have h := cone_add (reserve_four (hq.smul (show 0 ≤ β/2 by positivity))) (k.add p)
  convert h using 1
  ext z
  simp only [ContinuousMap.smul_apply,smul_eq_mul,ContinuousMap.sub_apply,
    ContinuousMap.add_apply,ContinuousMap.const_apply,ContinuousMap.one_apply,
    ContinuousMap.pow_apply,gram,ContinuousMap.coe_mk,w]
  ring

#print axioms cone_add
#print axioms cone_mul
#print axioms cone_scale
#print axioms reserve_four
#print axioms fourWeight_pos
#print axioms center_four
end
end GapChain.Thermal
