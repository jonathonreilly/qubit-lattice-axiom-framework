import WilsonDamp
import WilsonProfile

/-!
Only the part of the evolved square above a threshold for the
total change of ratios is charged. Its coefficient is bounded
independently of the size of those ratios.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
  (K : ℕ → Bool) (b : ℕ)

def excess (j : ℕ) : Obs G N :=
  let a := damp d ct β K b (j+2+1)
  ⟨fun U => max 0 (2*(j:ℝ)+4 - ((j:ℝ)+4)^2/2 * a U),
    continuous_const.max (continuous_const.sub (continuous_const.mul a.continuous))⟩

theorem excess_eq (j : ℕ) (U : Field G N) :
    let L := width d ct β K b (j+2+1) U
    excess d ct β K b j U = max 0 (((2*(j:ℝ)+4)*L - (j:ℝ)^2)/(4+L)) := by
  have p := denom_pos d ct β K b (j+2+1) U
  let L := width d ct β K b (j+2+1) U
  change max (0:ℝ) (2*(j:ℝ)+4 - ((j:ℝ)+4)^2/2 * (2/(4+L))) = _
  apply congrArg (max (0:ℝ))
  dsimp only [L]
  field_simp
  ring

theorem excess_zero (j : ℕ) (U : Field G N)
    (small : (2*(j:ℝ)+4)*width d ct β K b (j+2+1) U ≤ (j:ℝ)^2) :
    excess d ct β K b j U = 0 := by
  rw [excess_eq]
  exact max_eq_left (div_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr small)
    (denom_pos d ct β K b _ U).le)

theorem excess_le (j : ℕ) (U : Field G N) : excess d ct β K b j U ≤ 2*(j:ℝ)+4 := by
  have p := denom_pos d ct β K b (j+2+1) U
  dsimp only [excess,damp,ContinuousMap.coe_mk]
  exact max_le (by positivity) (sub_le_self _ (by positivity))

variable [IsProbabilityMeasure (law G N β)]

def charge (j : ℕ) :=
  let f := evolve d ct β b j
  test (law G N β) f (excess d ct β K b j * f)

theorem charge_lower (j : ℕ) :
    let μ := law G N β
    let f := evolve d ct β b j
    let a := damp d ct β K b (j+2+1)
    (2*(j:ℝ)+4) * test μ f f - ((j:ℝ)+4)^2/2 * test μ (a*f) f ≤ charge d ct β K b j := by
  let μ := law G N β
  let f := evolve d ct β b j
  let a := damp d ct β K b (j+2+1)
  dsimp only [charge]
  rw [symmetry μ (_ * _) f,← smul_eq_mul (2*(j:ℝ)+4),← smul_eq_mul (((j:ℝ)+4)^2/2),← map_smul,← map_smul,
    ← map_sub]
  apply integral_mono (mul_int μ _ _) (mul_int μ _ _)
  intro U
  have e : 2*(j:ℝ)+4 - ((j:ℝ)+4)^2/2 * a U ≤ excess d ct β K b j U := le_max_right _ _
  simp only [ContinuousMap.mul_apply,ContinuousMap.smul_apply,ContinuousMap.sub_apply,smul_eq_mul]
  linarith only [mul_le_mul_of_nonneg_right e (sq_nonneg (f U))]

variable {K b} (h : Grid K b) (symm : SymmTrace G)
include h symm

theorem pay_capped (j : ℕ) :
    ((j:ℝ)+4)^2 * corr d ct β b (2*(j+1)) ≤
      (j:ℝ)^2 * corr d ct β b (2*j) + 4 * charge d ct β K b j := by
  let μ := law G N β
  let f := evolve d ct β b j
  let y := project d (walls b 1) ct β f
  have k := evolve_even d ct β h.pos j
  have step : sweep d ct β b f = evolve d ct β b (j+1) := by
    rw [evolve,pow_succ',Module.End.mul_apply]
    rfl
  have p : test μ f f = corr d ct β b (2*j) := by
    rw [two_mul]; exact corr_pair d ct β b h.pos j j
  have r : test μ f (evolve d ct β b (j+1)) = corr d ct β b (2*j+1) := by
    rw [two_mul,add_assoc]; exact corr_pair d ct β b h.pos j (j+1)
  have a := dissipation d ct β h symm k (evolve_odd d ct β symm b j)
    (j+2) y (project_kept d _ ct β _) (next_inside d ct β h.pos j)
  rw [energy d ct β k,map_sub (test μ f),step,p,r] at a
  have l := charge_lower d ct β K b j
  dsimp only at l
  rw [p] at l
  have c := corr_anti d ct β b h.pos (show 2*j+1 ≤ 2*(j+1) by omega)
  linarith only [l,mul_le_mul_of_nonneg_left a (sq_nonneg ((j:ℝ)+4)),
    mul_le_mul_of_nonneg_left c (sq_nonneg ((j:ℝ)+4))]

#print axioms excess_eq
#print axioms excess_zero
#print axioms excess_le
#print axioms pay_capped
end ObliqueWilson.Wave
