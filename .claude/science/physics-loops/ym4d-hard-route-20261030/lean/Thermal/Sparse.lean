import Thermal.RatioLimit

/-! A sparse spectral test with an allowance for the number of states. -/

namespace GapChain.Thermal
open Filter ShortSteps
noncomputable section

def Sparse (T : TorusData) (g : ℝ) : Prop :=
  ∃ᶠ t : ℕ in atTop, Below (T.spectrum (cube (4*t))) g ∧
    (T.spectrum (cube (4*t))).thermal t ≤ Real.exp (g/2*t)

theorem start_sparse {T : TorusData} {g : ℝ} (hg : 0 < g) (h : Sparse T g) :
    HasSeedRate T (g/8) := by
  obtain ⟨t,⟨hb,hh⟩,ht,hf⟩ := (h.and_eventually
    ((eventually_ge_atTop 800).and (factor (show g/4 < g/2 by linarith)))).exists
  have hn : t ≤ 2*t := by omega
  refine ⟨2*t,by omega,?_⟩
  unfold TorusData.seed
  rw [show 2*(2*t) = 4*t by ring]
  have he := (extend_trace (by omega : 3 ≤ t) hn hb).trans
    (mul_le_mul_of_nonneg_right hh (Real.exp_pos _).le)
  rw [← Real.exp_add,show g/2*t + -g*((↑(2*t:ℕ):ℝ)-t) = -(g/2)*t by push_cast; ring] at he
  refine (mul_le_mul_of_nonneg_left he (by norm_num : (0:ℝ) ≤ 20164)).trans (hf.trans_eq ?_)
  push_cast
  congr 1
  ring

theorem best_of_sparse {T : TorusData} (hb : BddAbove (rates T))
    {g : ℝ} (hg : 0 < g) (h : Sparse T g) : g ≤ best T := by
  have hh : g/8 ≤ best T :=
    le_csSup hb (show g/8 ∈ rates T from Or.inr ⟨by positivity,start_sparse hg h⟩)
  by_contra! hlt
  obtain ⟨N,hN⟩ := eventually_atTop.mp (no_spikes hb (by linarith : 0 < best T) hlt)
  obtain ⟨t,⟨ht,_⟩,hn⟩ := (h.and_eventually (eventually_ge_atTop N)).exists
  exact hN (2*t) (by omega) (by rw [show 2*(2*t) = 4*t by ring]; exact ht)

theorem sparse_below {T : TorusData} {g : ℝ} (hg : 0 < g) (hu : g < best T) :
    Sparse T g := by
  obtain ⟨N,hN⟩ := eventually_atTop.mp (propagate_rate hg (fit_below hg hu))
  apply Filter.Eventually.frequently
  filter_upwards [eventually_ge_atTop N,eventually_ge_atTop 3,factor hg] with t hn ht hf
  rw [neg_zero,zero_mul,Real.exp_zero] at hf
  have hc := T.cube_enlarge ht (L := 4*t) (by omega) le_rfl
  change 1 + _ ≤ (1 + T.seed t)^64 at hc
  have he := (hN t hn).2
  have hh := TorusData.seed_polynomial (seed_nonneg T t) (by linarith)
  have hpos : 1 ≤ Real.exp (g/2*t) := Real.one_le_exp_iff.mpr (by positivity)
  refine ⟨?_,by linarith⟩
  have h := (hN (2*t) (by omega)).1
  rw [show 2*(2*t) = 4*t by ring] at h
  exact h

#print axioms start_sparse
#print axioms best_of_sparse
#print axioms sparse_below
end
end GapChain.Thermal
