import WilsonBandDistance

/-!
At small plaquette coefficient an estimate for odd continuous
observables follows from the site comparison. There is no lower
bound on their first moment, even if most of their mass is rare.
-/
noncomputable section
open MeasureTheory YangMills.Wilson StressCharge
namespace ObliqueWilson.Wave.Band
open Fold

def signAt (ε x : ℝ) := x/(|x|+ε)

theorem sign_bound {ε : ℝ} (p : 0 < ε) (x : ℝ) : |signAt ε x| ≤ 1 := by
  rw [signAt,abs_div,abs_of_pos (by positivity : 0 < |x|+ε),div_le_iff₀ (by positivity)]
  linarith only [p]

theorem sign_error {ε : ℝ} (p : 0 < ε) (x y : ℝ) :
    |x| ≤ signAt ε y * x + 2*|x-y| + ε := by
  have h : |y| ≤ signAt ε y * y + ε := by
    rw [signAt,div_mul_eq_mul_div,← sub_le_iff_le_add,le_div_iff₀ (by positivity)]
    nlinarith only [sq_abs y,sq_nonneg ε]
  have a := (le_abs_self (signAt ε y * (y-x))).trans
    (by rw [abs_mul,abs_sub_comm y x]; exact mul_le_of_le_one_left (abs_nonneg _) (sign_bound p y) :
      |signAt ε y * (y-x)| ≤ |x-y|)
  have t := abs_add_le (x-y) y
  rw [sub_add_cancel] at t
  linarith only [h,a,t]

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G)
  (β : ℝ) [IsProbabilityMeasure (law G N β)] (tr : ∀ x, |G.normalizedRealTrace x| ≤ 1)

include ct s tr in
theorem separated_estimate (small : |β| ≤ 1/64000) {E O : ℕ → Bool}
    {b : ℕ} (gap : apart E O b) (few : 4 * (volumeOn d O : ℝ) ≤ 2^b)
    (f g : Obs G N) (kf : Kept d E f) (kg : Kept d O g) (af : antisymmetric f) :
    (∫ U, |f U| ∂law G N β) ≤ 4 * ∫ U, |f U - g U| ∂law G N β := by
  let μ := law G N β
  let a := ∫ U, |f U| ∂μ
  let z := ∫ U, |f U-g U| ∂μ
  change a ≤ 4*z
  by_contra! bad
  let ε := (a-4*z)/4
  have p : 0 < ε := by unfold ε; linarith only [bad]
  let v : Obs G N := ⟨fun U => signAt ε (g U),
    g.continuous.div (g.continuous.abs.add continuous_const)
      fun U => ne_of_gt (show 0 < |g U|+ε by positivity)⟩
  have kv : Kept d O v := fun U V => congrArg (signAt ε) (kg U V)
  have h := relative_mix d ct s β tr small (weightOn d E b) (weightOn_pos d E b)
    (anchor d E b) (weightOn_near d E b) f v kf kv af (fun _ => sign_bound p _)
  rw [mask_cost d E O b gap] at h
  have ub : (volumeOn d O : ℝ) * (2/(2:ℝ)^b) ≤ 1/2 := by
    rw [← mul_div_assoc,div_le_iff₀ (by positivity)]
    linarith only [few]
  have m : (∫ U, v U * f U ∂μ) ≤ (1/2)*a :=
    h.trans (mul_le_mul_of_nonneg_right ub (integral_nonneg fun _ => abs_nonneg _))
  have i := f.continuous.abs.integrable_of_hasCompactSupport (μ := μ)
    (HasCompactSupport.of_compactSpace _)
  have j := ((f.continuous.sub g.continuous).abs.integrable_of_hasCompactSupport
    (μ := μ) (HasCompactSupport.of_compactSpace _)).const_mul (2:ℝ)
  have x := mul_int μ v f
  have q : Integrable (fun _ => ε) μ := integrable_const ε
  have l := integral_mono i ((x.add j).add q) fun U => sign_error p (f U) (g U)
  rw [integral_add' (x.add j) q,integral_add' x j,integral_const_mul,integral_const] at l
  have one : μ.real Set.univ = 1 := by simp [μ]
  rw [one,one_smul] at l
  change a ≤ (∫ U, v U * f U ∂μ) + 2*z + ε at l
  unfold ε at l
  linarith only [l,m,bad]

include ct s tr in
theorem small_absolute (small : |β| ≤ 1/64000) {r : ℕ → ℕ} {k b : ℕ}
    (large : 384 ≤ R k) (gap : apart (mask r k 0) (mask r k 1) b)
    (few : 4 * (volumeOn d (mask r k 1) : ℝ) ≤ 2^b) :
    absoluteGap (G := G) d β r k := by
  intro f g kf kg af _
  have a := separated_estimate d ct s β tr small gap few f g kf kg af
  have h : 0 ≤ (∫ U, |f U - g U| ∂law G N β) := integral_nonneg fun _ => abs_nonneg _
  linarith only [a,mul_le_mul_of_nonneg_right large h]

#print axioms sign_error
#print axioms separated_estimate
#print axioms small_absolute
end ObliqueWilson.Wave.Band
