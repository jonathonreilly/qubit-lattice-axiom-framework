import FaceRay

/-!
Dyadic signs on one ray. No division by a possibly small bare lattice
correlator. Different indices may use different frequent occurrences.
-/
noncomputable section
open Filter Topology Finset Real MeasureTheory StressCharge
namespace FaceRay

theorem power : (2:ℝ)^24 ≤ exp (((6:ℝ)^2-1)/2) := by
  have e := pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 35/768+1)
    (add_one_le_exp (35/768)) 16
  rw [← exp_nat_mul, show (↑(16:ℕ):ℝ) * (35/768) = 35/48 by norm_num] at e
  have b : 2 ≤ exp (35/48) := le_trans (by norm_num) e
  have u := pow_le_pow_left₀ (by norm_num) b 24
  rwa [← exp_nat_mul, show (↑(24:ℕ):ℝ) * (35/48) = (6^2-1)/2 by norm_num] at u

variable {α : Type*} [MeasurableSpace α] (p : Data α)

def V (i : ℕ) := (p.u (time i)).V
def signalAt (i : ℕ) := (p.u (time (i+1))).ray 6

theorem step (i : ℕ) :
    (if 0 ≤ signalAt p i then (2:ℝ)^24 else 1) * V p (i+1) ≤ V p i := by
  have h : time (i+1) = 2*time i := by unfold time; rw [R_succ]; ring
  have t := time_pos i
  split
  next sign =>
    unfold signalAt at sign
    unfold V
    rw [h] at sign ⊢
    exact (mul_le_mul_of_nonneg_right power (p.u _).bounds.1).trans
      (jump p t (by norm_num) sign)
  next =>
    rw [one_mul, V, V, p.heat _ (time_pos _), p.heat _ (time_pos _)]
    exact CurlRay.decreasing _ (log_le_log t (by linarith))

def count (n : ℕ) := ((range n).filter (fun i => 0 ≤ signalAt p i)).card

theorem next_count (i : ℕ) :
    count p (i+1) = count p i + if 0 ≤ signalAt p i then 1 else 0 := by
  unfold count
  rw [range_add_one, filter_insert]
  split <;> simp [*]

theorem loss (n : ℕ) : (2:ℝ)^(24*count p n) * V p n ≤ V p 0 := by
  induction n with
  | zero => simp [count]
  | succ i ih =>
    have e : (2:ℝ)^(24*count p (i+1)) = 2^(24*count p i) *
        (if 0 ≤ signalAt p i then (2:ℝ)^24 else 1) := by
      rw [next_count, mul_add, pow_add]
      split <;> simp
    rw [e, mul_assoc]
    exact (mul_le_mul_of_nonneg_left (step p i) (by positivity)).trans ih

theorem trim {i n : ℕ} (hi : i ≤ n) : count p n + i ≤ count p i + n := by
  induction n, hi using Nat.le_induction with
  | base => exact le_rfl
  | succ n _ ih =>
    rw [next_count]
    split <;> omega

/-- A long list with at least half of its signs gives a whole interval
of small normalised V readings, even if the final signs all fail. -/
theorem block {n i : ℕ} (freq : n ≤ 2 * count p n) (low : 7*n ≤ 8*i) (hi : i ≤ n) :
    (2:ℝ)^n * (R i ^ 8 * V p i) ≤ V p 0 := by
  have bound : n + i*8 ≤ 24 * count p i := by
    have := trim p hi
    omega
  unfold R
  rw [← mul_assoc, ← pow_mul, ← pow_add]
  exact (mul_le_mul_of_nonneg_right (pow_le_pow_right₀ (by norm_num) bound)
    (p.u _).bounds.1).trans (loss p i)

variable {ι : Type*} {l : Filter ι} {raw : ℕ → ι → ℝ}

/-- Matching only at the listed separated pairs. The normalisation
is unconstrained because the marks are identical at both ends. -/
def Lift (l : Filter ι) (raw : ℕ → ι → ℝ) : Prop :=
  ∃ scale : ℕ → ι → ℝ, ∀ j, Tendsto (fun i => scale j i ^ 2 * raw j i) l (𝓝 (signalAt p j))

open scoped Classical in
def Test (l : Filter ι) (raw : ℕ → ι → ℝ) : Prop :=
  ∀ m : ℕ, ∃ n : ℕ, m ≤ n ∧ n ≤ 2 * ((range n).filter
    (fun j => ∃ᶠ i in l, 0 ≤ raw j i)).card

theorem transfer (lifted : Lift p l raw) (test : Test l raw) :
    ∀ m : ℕ, ∃ n : ℕ, m ≤ n ∧ n ≤ 2 * count p n := by
  classical
  obtain ⟨w,hw⟩ := lifted
  intro m
  obtain ⟨n,mn,f⟩ := test m
  refine ⟨n,mn,f.trans (Nat.mul_le_mul_left _ (card_le_card ?_))⟩
  intro j hj
  obtain ⟨mem,r⟩ := mem_filter.mp hj
  refine mem_filter.mpr ⟨mem, ?_⟩
  by_contra! bad
  exact r (((hw j).eventually (gt_mem_nhds bad)).mono fun i neg pos =>
    (not_lt.mpr (mul_nonneg (sq_nonneg _) pos)) neg)

theorem lists (lifted : Lift p l raw) (test : Test l raw) (v : ℕ → ℝ)
    (curl : ∀ j, v j = R j ^ 8 * (p.u (R j)).H)
    (ε : ℝ) (hp : 0 < ε) (m : ℕ) :
    ∃ n : ℕ, m ≤ n ∧ n ≤ 9 * ((range n).filter (fun i => v i ≤ ε)).card := by
  obtain ⟨b,hb⟩ := pow_unbounded_of_one_lt (4 * 16^8 * V p 0 / ε)
    (by norm_num : (1:ℝ) < 2)
  obtain ⟨n,mn,f⟩ := transfer p lifted test (m+b+100)
  have price : 4 * 16^8 * V p 0 ≤ (2:ℝ)^n * ε := by
    have u : (2:ℝ)^b ≤ 2^n := pow_le_pow_right₀ (by norm_num) (by omega)
    exact (div_lt_iff₀ hp).mp hb |>.le.trans (mul_le_mul_of_nonneg_right u hp.le)
  have size : n+4 ≤ 9 * (Ico (n+4-n/8) (n+4)).card := by
    rw [Nat.card_Ico]
    omega
  refine ⟨n+4, by omega, size.trans (Nat.mul_le_mul_left _ (card_le_card ?_))⟩
  intro j hj
  obtain ⟨lo,hi⟩ := mem_Ico.mp hj
  refine mem_filter.mpr ⟨mem_range.mpr hi, ?_⟩
  obtain ⟨i,rfl⟩ : ∃ i : ℕ, j = i+4 := ⟨j-4,by omega⟩
  rw [curl]
  refine (later p i).trans ?_
  apply le_of_mul_le_mul_left _ (by positivity : (0:ℝ) < 2^n)
  rw [mul_left_comm]
  exact (mul_le_mul_of_nonneg_left (block p f (i := i) (by omega) (by omega))
    (by positivity)).trans price

theorem gap (lifted : Lift p l raw) (test : Test l raw)
    {A : Axis} {D : ℕ} (charge : Rotation A D) (enough : 90 ≤ D)
    (curl : ∀ t, 0 < t → A.signal t = (p.u t).H) : Gap A := by
  apply sparse charge 9 enough
  exact lists p lifted test (reading A) (fun j => by rw [reading, curl _ (R_pos j)])

theorem phases (lifted : Lift p l raw) (test : Test l raw)
    {Ω : Type*} [MeasurableSpace Ω] (ν : Measure Ω) [IsProbabilityMeasure ν]
    (phase : Ω → Axis)
    (meas : ∀ i, Measurable (fun w => reading (phase w) i))
    (int : ∀ i, Integrable (fun w => reading (phase w) i) ν)
    (charges : ∀ᵐ w ∂ν, ∃ D : ℕ, 180 ≤ D ∧ Nonempty (Rotation (phase w) D))
    (curl : ∀ j, mean ν phase j = R j ^ 8 * (p.u (R j)).H) :
    ∀ᵐ w ∂ν, Gap (phase w) :=
  mixture ν phase 9 meas int charges (lists p lifted test _ curl)

#print axioms power
#print axioms step
#print axioms block
#print axioms transfer
#print axioms lists
#print axioms gap
#print axioms phases
end FaceRay
