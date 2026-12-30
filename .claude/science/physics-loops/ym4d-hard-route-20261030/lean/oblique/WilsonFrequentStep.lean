import WilsonFrequentSets

/-!
An annulus with a test only for frequent events forces a drop
unless the prediction is already small on the fourth moment
scale. A single fourth moment at any earlier radius suffices.
-/
noncomputable section
open MeasureTheory YangMills.Wilson StressCharge
namespace ObliqueWilson.Wave.Band
open Fold

theorem floor_bound {p v w q t δ F : ℝ} (pp : 0 < p) (tp : 0 < t) (dp : 0 < δ)
    (eq : 65536*δ*t^2 = p) (nn : 0 ≤ q) (small : q ≤ p/8192)
    (high : v < 1024*p) (cs : w^2 ≤ v*q)
    (loss : p-w ≤ (1/2)*p + (1/t^2)*F) :
    p^2 ≤ 524288*δ*F := by
  have h : w ≤ 3*p/8 := by
    by_contra! bad
    have a := mul_le_mul_of_nonneg_right high.le nn
    have b := mul_le_mul_of_nonneg_left small (show 0 ≤ 1024*p by positivity)
    nlinarith only [cs,a,b,pow_le_pow_left₀ (show 0 ≤ 3*p/8 by positivity) bad.le 2,sq_pos_of_pos pp]
  have u : p/8 ≤ (1/t^2)*F := by linarith only [loss,h]
  rw [div_mul_eq_mul_div,one_mul,le_div_iff₀ (sq_pos_of_pos tp)] at u
  calc
    p^2 = 524288*δ*(p/8*t^2) := by rw [← eq]; ring
    _ ≤ _ := mul_le_mul_of_nonneg_left u (by positivity)

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
  [IsProbabilityMeasure (law G N β)] (s : SymmTrace G)

include ct in
theorem read_loss {r : ℕ → ℕ} (inc : StrictMono r) {a k : ℕ} (le : a ≤ r 0)
    {g : Obs G N} (kg : Kept d (mask r k 0) g) {t : ℝ} (tp : 0 < t) :
    readout β g - readout β (clip t g) ≤
      (1/2)*(square (law G N β)).q g + (1/t^2)*Orbit.fourth β (probe d ct β a) := by
  have e {u : Obs G N} (ku : Kept d (mask r k 0) u) :
      readout β u = test (law G N β) (probe d ct β a) u := by
    have kt : Kept d (tailMask a) u := Kept.mono d ku
      fun _ h => decide_eq_true (le.trans (within inc (by decide) h).1)
    rw [symmetry]
    exact test_prediction d ct β a u.continuous kt
  rw [e kg,e (clip_kept d kg t),← map_sub]
  exact clip_loss β tp g (probe d ct β a)

include ct s in
theorem frequent_step {r : ℕ → ℕ} (inc : StrictMono r) (start : 2 < r 0)
    {k z a : ℕ} (far : r (2*2^k) ≤ z) (early : a ≤ r 0)
    {δ : ℝ} (dp : 0 < δ) (large : 128 ≤ R k) (bound : frequent d β G r k δ) :
    powerAt d β G z ≤ powerAt d β G (r 0) / 1024 ∨
    powerAt d β G z ^ 2 ≤ 524288*δ*Orbit.fourth β (probe d ct β a) := by
  let p := powerAt d β G z
  by_cases low : p ≤ powerAt d β G (r 0)/1024
  · exact Or.inl low
  right
  have pp : 0 < p := lt_of_le_of_lt
    (div_nonneg (Fold.power_nn d β G _) (by norm_num)) (not_le.mp low)
  let t := Real.sqrt (p/(65536*δ))
  have tp : 0 < t := by unfold t; positivity
  have eq : 65536*δ*t^2 = p := by
    unfold t
    rw [Real.sq_sqrt (by positivity : 0 ≤ p/(65536*δ))]
    field_simp
  obtain ⟨g,h,kg,kh,e,b,_,l,odd⟩ := witness d ct β inc start far
  obtain ⟨og,oh⟩ := odd s
  have small := clipped_mass d β dp.le large bound g h kg kh og oh tp.le eq l
  have cs := inner d ct β inc (clip_kept d kg t)
  have high : powerAt d β G (r 0) < 1024*p := by linarith only [not_le.mp low]
  refine floor_bound pp tp dp eq ((square _).pos _) small high cs ?_
  have loss := read_loss d ct β inc early kg tp
  rw [e] at loss
  linarith only [loss,b]

#print axioms floor_bound
#print axioms read_loss
#print axioms frequent_step
end ObliqueWilson.Wave.Band
