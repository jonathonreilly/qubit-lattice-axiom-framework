import Thermal.Propagation

namespace GapChain.Thermal
open Filter ShortSteps
noncomputable section

def rates (T : TorusData) : Set ℝ := {r | r = 0 ∨ 0 < r ∧ HasSeedRate T r}

def best (T : TorusData) := sSup (rates T)

theorem lower_best {T : TorusData} {D : ℝ} (hd : 0 < D)
    (hl : ∀ n : ℕ, 800 ≤ n → Real.exp (-D*n) < 20164*T.seed n) :
    BddAbove (rates T) ∧ 0 ≤ best T ∧ best T ≤ D := by
  have h : D ∈ upperBounds (rates T) := by
    intro r hr
    rcases hr with he|⟨_,n,hn,h⟩
    · exact he.le.trans hd.le
    by_contra! hlt
    have he : -r*n ≤ -D*n :=
      mul_le_mul_of_nonneg_right (by linarith) (Nat.cast_nonneg _)
    exact (hl n hn).not_ge (h.trans (Real.exp_le_exp.mpr he))
  have hz : (0:ℝ) ∈ rates T := Or.inl rfl
  exact ⟨⟨D,h⟩,le_csSup ⟨D,h⟩ hz,csSup_le ⟨0,hz⟩ h⟩

theorem fit_below {T : TorusData} {r : ℝ} (hr : 0 < r) (hb : r < best T) :
    HasSeedRate T r := by
  have hh : ∃ s ∈ rates T, r < s := by
    by_contra! h
    exact hb.not_ge (csSup_le (show (rates T).Nonempty from ⟨0,Or.inl rfl⟩) h)
  obtain ⟨s,hs,hu⟩ := hh
  rcases hs with he|⟨_,n,hn,h⟩
  · linarith
  exact ⟨n,hn,h.trans (Real.exp_le_exp.mpr
    (mul_le_mul_of_nonneg_right (by linarith) (Nat.cast_nonneg _)))⟩

theorem factor {r s : ℝ} (hrs : r < s) :
    ∀ᶠ n : ℕ in atTop, 20164 * Real.exp (-s*n) ≤ Real.exp (-r*n) := by
  obtain ⟨N,hN⟩ := exists_nat_gt (20164/(s-r))
  filter_upwards [eventually_ge_atTop N] with n hn
  have hh := (div_lt_iff₀ (sub_pos.mpr hrs)).mp
    (hN.trans_le (show (N:ℝ) ≤ n by exact_mod_cast hn))
  have hu : 20164 ≤ Real.exp ((n:ℝ)*(s-r)) := by linarith [Real.add_one_le_exp ((n:ℝ)*(s-r))]
  refine (mul_le_mul_of_nonneg_right hu (Real.exp_pos _).le).trans_eq ?_
  rw [← Real.exp_add]
  congr 1
  ring

theorem boost {T : TorusData} {r g : ℝ} (hr : 0 < r) (hf : HasSeedRate T r) (hg : r < g)
    (hp : ∃ᶠ n in atTop, Below (T.spectrum (cube (2*n))) g) :
    HasSeedRate T ((3*r+g)/4) := by
  obtain ⟨N,hN⟩ := eventually_atTop.mp (propagate_rate hr hf)
  have hx := factor (show (3*r+g)/4 < (2*r+g)/3 by linarith)
  have hy := factor (show 0 < r from hr)
  obtain ⟨M,hM⟩ := eventually_atTop.mp hy
  obtain ⟨n,hb,hn,h800,hu⟩ := (hp.and_eventually
    ((eventually_ge_atTop (2*(N+M+3))).and ((eventually_ge_atTop 800).and hx))).exists
  let t := (n+1)/2
  have ht : 3 ≤ t := by unfold t; omega
  have he := (hN t (by unfold t; omega)).2
  have hm := hM t (by unfold t; omega)
  rw [neg_zero,zero_mul,Real.exp_zero] at hm
  have hl := T.cube_enlarge ht (L := 2*n) (by unfold t; omega) (by unfold t; omega)
  change 1 + _ ≤ (1 + T.seed t)^64 at hl
  have hc := TorusData.seed_polynomial (seed_nonneg T t) (by linarith)
  have hs : (T.spectrum (cube (2*n))).thermal t ≤ Real.exp (-r*t) := by linarith
  have hn' : (3:ℝ)*t ≤ 2*n := by exact_mod_cast (show 3*t ≤ 2*n by unfold t; omega)
  have hz := mul_nonneg (sub_nonneg.mpr hg.le) (sub_nonneg.mpr hn')
  refine ⟨n,h800,le_trans (mul_le_mul_of_nonneg_left ?_ (by norm_num : (0:ℝ) ≤ 20164)) hu⟩
  refine (extend_trace ht (by unfold t; omega : t ≤ n) hb).trans
    ((mul_le_mul_of_nonneg_right hs (Real.exp_pos _).le).trans ?_)
  rw [← Real.exp_add,Real.exp_le_exp]
  linarith only [hz]

#print axioms lower_best
#print axioms fit_below
#print axioms factor
#print axioms boost
end
end GapChain.Thermal
