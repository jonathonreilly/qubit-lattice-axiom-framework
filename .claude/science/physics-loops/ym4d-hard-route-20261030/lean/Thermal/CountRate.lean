import Thermal.OneBox
import Thermal.Tail

/-! At any nonnegative rate strictly below the best seed rate, every
sufficiently large box passes. The two rates may differ arbitrarily little. -/

namespace GapChain.Thermal
open Filter ShortSteps Wilson.Assembly
noncomputable section

theorem late_trace {T : TorusData} {s : ℝ} (hs : 0 < s) (hf : HasSeedRate T s) :
    ∀ᶠ t : ℕ in atTop, (T.spectrum (cube (t+1))).thermal t ≤ Real.exp (-s*t) := by
  obtain ⟨N,hN⟩ := eventually_atTop.mp ((propagate_rate hs hf).and (factor hs))
  filter_upwards [eventually_ge_atTop (2*N+6)] with t ht
  let a := (t+1)/2
  have ha : 3 ≤ a := by unfold a; omega
  obtain ⟨⟨_,he⟩,hm⟩ := hN a (by unfold a; omega)
  rw [neg_zero,zero_mul,Real.exp_zero] at hm
  have hl := T.cube_enlarge ha (L := t+1) (by unfold a; omega) (by unfold a; omega)
  change 1 + _ ≤ (1 + T.seed a)^64 at hl
  have hc := TorusData.seed_polynomial (seed_nonneg T a) (by linarith)
  have hh : (T.spectrum (cube (t+1))).thermal a ≤ Real.exp (-s*a) := by linarith
  refine (extend_trace ha (by unfold a; omega : a ≤ t) (below_at ha hh)).trans
    ((mul_le_mul_of_nonneg_right hh (Real.exp_pos _).le).trans_eq ?_)
  rw [← Real.exp_add]
  congr 1
  ring

theorem pass_eventually {β : ℝ} {hβ : 0 < β} {r : ℝ} (hr : 0 ≤ r)
    (hb : r < best (torusData β hβ)) :
    ∀ᶠ t : ℕ in atTop, Pass hβ t r := by
  obtain ⟨s,hs,hu⟩ := exists_between hb
  have hs' := hr.trans_lt hs
  let C : ℝ := 2097152 * ↑⌈288*β+2⌉₊
  have hc : 0 < C := mul_pos (by norm_num) (lt_of_lt_of_le (by positivity) (Nat.le_ceil _))
  have ht := late_trace hs' (fit_below hs' hu)
  filter_upwards [eventually_ge_atTop 3, ht,
    absorb (sub_pos.mpr hs) (Real.exp 1 * C / 10082) 6] with t ht' hh hp
  have ht₀ : (0:ℝ) < t := by exact_mod_cast (show 0 < t by omega)
  intro k hk I hI
  refine (count_of_trace _ ht' k hk I hI).trans
    ((mul_le_mul_of_nonneg_left hh (Real.exp_pos _).le).trans ?_)
  change _ ≤ Real.exp (-r*t) / (C * (t:ℝ)^6)
  rw [le_div_iff₀ (by positivity), show -s*t = -(s-r)*t + -r*t by ring, Real.exp_add]
  convert mul_le_of_le_one_left (Real.exp_pos (-r*t)).le hp using 1
  ring

theorem counting_iff {β : ℝ} {hβ : 0 < β} (hb : BddAbove (rates (torusData β hβ)))
    {r : ℝ} (hr : 0 ≤ r) :
    r < best (torusData β hβ) ↔
      ∃ t : ℕ, 800 ≤ t ∧ r ≤ (t:ℝ)^2/2 ∧ Pass hβ t r := by
  constructor
  · intro h
    obtain ⟨N,hN⟩ := exists_nat_gt (2*r)
    obtain ⟨t,ht,hN',hp⟩ := ((eventually_ge_atTop 800).and
      ((eventually_ge_atTop N).and (pass_eventually hr h))).exists
    have hu := hN.trans_le (show (N:ℝ) ≤ t by exact_mod_cast hN')
    have ht' : (800:ℝ) ≤ t := by exact_mod_cast ht
    exact ⟨t,ht,by nlinarith,hp⟩
  · rintro ⟨t,ht,hu,hp⟩
    exact pass_best hb ht hr hu hp

theorem many_states {β : ℝ} {hβ : 0 < β} (hb : BddAbove (rates (torusData β hβ)))
    {t : ℕ} (ht : 800 ≤ t) {r : ℝ} (hr : 0 ≤ r) (hu : r ≤ (t:ℝ)^2/2)
    (hd : best (torusData β hβ) ≤ r) :
    ∃ k : ℕ, k < gridSize β t ∧ ∃ I : Finset ℕ,
      (∀ i ∈ I, Real.exp (-((k:ℝ)+1)) ≤
        ((torusData β hβ).spectrum (cube (t+1))).ratio i ^ t) ∧
      allowance β t r < I.card * Real.exp (-(k:ℝ)) := by
  have h : ¬ Pass hβ t r := fun hp => hd.not_gt (pass_best hb ht hr hu hp)
  unfold Pass Grid CountAt at h
  push Not at h
  exact h

#print axioms late_trace
#print axioms pass_eventually
#print axioms counting_iff
#print axioms many_states
end
end GapChain.Thermal
