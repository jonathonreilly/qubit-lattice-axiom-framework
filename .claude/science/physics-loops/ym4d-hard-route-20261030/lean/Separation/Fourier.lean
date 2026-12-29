import Axial
import Peak

/-! One-sided Fourier lower bound. The Fourier measure may have a
singular part. Its mass in shrinking intervals is used directly. -/
open Filter Topology MeasureTheory Finset Set
namespace Separation
noncomputable section

variable (ν : Measure ℝ) [IsFiniteMeasure ν]

theorem wave_int (i : ℕ) : Integrable (fun x => wave x i) ν := by
  refine (integrable_const (1:ℝ)).mono' (by unfold wave; fun_prop) ?_
  exact Eventually.of_forall fun x => by
    rw [Real.norm_eq_abs]
    exact Real.abs_cos_le_one _

theorem arc_int (k : ℕ) : Integrable (arc k) ν :=
  integrable_finsetSum _ fun i _ => (wave_int ν i).add (wave_int ν (i+1))

theorem peak_int (n : ℕ) : Integrable (peak n) ν :=
  integrable_finsetSum _ fun j _ => arc_int ν (2*j+1)

/-- The offset variable is longitudinal momentum minus π. A constant
plateau in the samples is allowed, including a vacuum contribution. -/
def Samples (f : ℕ → ℝ) (a : ℝ) : Prop :=
  ∀ i, f i = a + (-1:ℝ)^i * ∫ x, wave x i ∂ν

theorem arc_read {f : ℕ → ℝ} {a : ℝ} (s : Samples ν f a) (k : ℕ) :
    ∫ x, arc k x ∂ν = axial f k := by
  unfold arc axial
  have hi (i : ℕ) : Integrable (fun x => wave x i + wave x (i+1)) ν :=
    (wave_int ν i).add (wave_int ν (i+1))
  rw [integral_finsetSum _ (fun i _ => hi i)]
  refine sum_congr rfl fun i _ => ?_
  rw [integral_add (wave_int ν i) (wave_int ν (i+1)), delta, s, s, pow_succ]
  have e : (-1:ℝ)^i * (-1:ℝ)^i = 1 := by rw [← mul_pow]; norm_num
  generalize (∫ x, wave x i ∂ν) = x
  generalize (∫ x, wave x (i+1) ∂ν) = y
  linear_combination -(x+y) * e

theorem peak_read {f : ℕ → ℝ} {a : ℝ} (s : Samples ν f a) (n : ℕ) :
    ∫ x, peak n x ∂ν = ∑ j ∈ range n, axial f (2*j+1) := by
  unfold peak
  rw [integral_finsetSum _ (fun j _ => arc_int ν (2*j+1))]
  exact sum_congr rfl fun j _ => arc_read ν s _

def window (n : ℕ) : Set ℝ := Icc (-(1/(2*n))) (1/(2*n))

theorem peak_mass (n : ℕ) (hn : 0 < n) :
    ν.real (window n) * (n:ℝ)^2 ≤ ∫ x, peak n x ∂ν := by
  calc
    _ = ∫ _ in window n, (n:ℝ)^2 ∂ν := by rw [setIntegral_const, smul_eq_mul]
    _ ≤ ∫ x in window n, peak n x ∂ν := by
      apply integral_mono_ae (integrable_const _) (peak_int ν n).integrableOn
      filter_upwards [ae_restrict_mem (μ := ν)
        (show MeasurableSet (window n) from measurableSet_Icc)] with x hx
      exact peak_lower n hn x (abs_le.mpr hx)
    _ ≤ _ := setIntegral_le_integral (peak_int ν n)
      (Eventually.of_forall fun x => peak_nonneg x n)

theorem density_le {f : ℕ → ℝ} {a D b : ℝ} (s : Samples ν f a)
    (hl : Tendsto (axial f) atTop (𝓝 D))
    (mass : ∀ᶠ n in atTop, b ≤ ν.real (window n) * (n:ℝ)) :
    b ≤ D := by
  by_contra! lt
  obtain ⟨r,hr,hrb⟩ := exists_between lt
  obtain ⟨K,hK⟩ := eventually_atTop.1 ((tendsto_order.1 hl).2 r hr)
  let value := fun j => axial f (2*j+1)
  let y := ∑ j ∈ range K, value j
  have upper (n : ℕ) (hn : K ≤ n) :
      (∑ j ∈ range n, value j) ≤ y + ((n:ℝ)-K)*r := by
    induction n, hn using Nat.le_induction with
    | base => simp [y]
    | succ n hn ih =>
      have h : value n < r := hK _ (by omega)
      rw [sum_range_succ, Nat.cast_succ]
      linarith
  obtain ⟨k,hk⟩ := exists_nat_gt ((y-K*r)/(b-r))
  obtain ⟨n,hm,hn,hkn,hpos⟩ := (mass.and ((eventually_ge_atTop K).and
    ((eventually_ge_atTop k).and (eventually_gt_atTop 0)))).exists
  have low := peak_mass ν n hpos
  rw [peak_read ν s] at low
  have u := upper n hn
  have hgt := (div_lt_iff₀ (by linarith : 0 < b-r)).mp
    (hk.trans_le (by exact_mod_cast hkn : (k:ℝ) ≤ n))
  change ν.real (window n) * (n:ℝ)^2 ≤ ∑ j ∈ range n, value j at low
  linarith [mul_le_mul_of_nonneg_right hm (Nat.cast_nonneg (α := ℝ) n)]

#print axioms density_le
end
end Separation
