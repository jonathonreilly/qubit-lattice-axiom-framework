import StressCharge

/-!
# A check of the physical boundary of the charge criterion

This is a model of the numerical hypotheses. No field theory is
assigned to it. Compile StressCharge.lean to StressCharge.olean in
a scratch directory and add that directory to LEAN_PATH.
-/

noncomputable section
namespace StressControl
open StressCharge

/-- Scale-invariant heat, with no positive lower bound for the
nonzero energies. -/
def model : Axis where
  energy := Set.Ici 0
  excited := ⟨1, Set.mem_Ici.mpr zero_le_one, zero_lt_one⟩
  Q t := 1 / t^10
  signal t := t^2 * (1 / t^10)
  realize _ _ := rfl
  pos t ht := by positivity
  decay t u ht h := by gcongr
  N v := v^5
  norm v hv := by positivity
  compression u v hu h := by gcongr
  threshold v hv h := by exact ((pow_pos hv 5).ne' h).elim

theorem unit_reading (j : ℕ) : reading model j = 1 := by
  have r := R_pos j
  change R j ^ 8 * (R j ^ 2 * (1 / R j ^ 10)) = 1
  field_simp

theorem band_bounds (j i : ℕ) : 1/32 ≤ x model j i ∧ x model j i ≤ 1 := by
  have h := R_pos j
  have u := R_pos i
  have b : 1 ≤ R i := one_le_pow₀ (by norm_num : (1:ℝ) ≤ 2)
  have lo : 0 ≤ 1/R i := by positivity
  have hi := (div_le_one u).mpr b
  change 1/32 ≤ R j ^ 5 * (band j i)^5 ∧ R j ^ 5 * (band j i)^5 ≤ 1
  rw [← mul_pow, show R j * band j i = (1 + 1/R i)/2 by unfold band; field_simp]
  constructor
  · rw [show (1:ℝ)/32 = (1/2:ℝ)^5 by norm_num]
    gcongr
    linarith
  · exact pow_le_one₀ (by positivity) (by linarith)

def estimates (D : ℕ) (h : 5 ≤ D) : Rotation model D where
  B := 1
  C := 1024
  initial := one_pos
  const_pos := by norm_num
  small_time t pos small := by
    change t^(2*D) * (1 / t^10) ≤ 1
    rw [← mul_div_assoc, mul_one, div_le_one (by positivity)]
    exact pow_le_pow_of_le_one pos.le small (by omega)
  charge _ := 1
  nonnegative _ := zero_le_one
  at_one j := by
    rw [mul_one]
    exact (band_bounds j 0).2.trans (one_le_pow₀ (by norm_num : (1:ℝ) ≤ 2))
  compare j W pos hW := by
    have u := R_pos j
    have estimate := hW (R j) u
    change R j ^ 10 * (1 / R j ^ 10) ≤ W * (max 1 (R j / R j))^(2*D) at estimate
    rw [div_self u.ne', max_self, one_pow, mul_one, mul_one_div, div_self
      (by positivity)] at estimate
    linarith
  rotation j i := by
    have lo := (band_bounds j i).1
    have sq : (1/32:ℝ)^2 ≤ (x model j i)^2 := by gcongr
    have f : (1:ℝ) ≤ (4^i)^5 := one_le_pow₀ (one_le_pow₀ (by norm_num))
    refine (band_bounds j (i+1)).2.trans ?_
    calc
      (1:ℝ) = 1024 * 1 * (1/32)^2 := by norm_num
      _ ≤ 1024 * (4^i)^5 * (x model j i)^2 := by gcongr
      _ ≤ _ := mul_le_mul_of_nonneg_left (le_add_of_nonneg_right (by positivity))
        (by positivity)

theorem gapless : ¬ Gap model := by
  rintro ⟨_, m, hp, bound⟩
  have positive : 0 < m/2 := by positivity
  have b := bound (m/2) (Set.mem_Ici.mpr positive.le) positive
  linarith

theorem no_small_lists (k : ℕ) : ¬ SmallLists model k := by
  intro h
  obtain ⟨n, hn, count⟩ := h (1/2) (by norm_num) 1
  have c : hits model (1/2) n = 0 := by
    unfold hits
    norm_num [unit_reading]
  rw [c, Nat.mul_zero] at count
  omega

/-- Even all sufficiently large exponents at once do not supply
the missing smallness of the measurements. -/
theorem control : (∀ D : ℕ, 5 ≤ D → Nonempty (Rotation model D)) ∧
    (∀ j, reading model j = 1) ∧ (∀ k, ¬ SmallLists model k) ∧ ¬ Gap model :=
  ⟨fun D h => ⟨estimates D h⟩, unit_reading, no_small_lists, gapless⟩

#print axioms control
end StressControl
