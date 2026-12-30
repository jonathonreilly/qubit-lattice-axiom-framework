import WilsonSampleGap

/-!
The old fourth-power sum dominates the sum of the normalized
new tests. Finite choice of a good scale works before passage
to the limit in the cutoff. No diagonal limit is assumed.
-/
noncomputable section
open StressCharge Finset Filter YangMills.Wilson
namespace ObliqueWilson.Wave
open Fold
variable (c : ℕ → ℝ)

def fourthCost (m : ℕ) := ∑ j ∈ range (4^m), count 4 j * c j
def quotientAt (m : ℕ) := sampled c m / R m
def level (k : ℕ) := R k^8 * c (4^k)

theorem sample_step (m : ℕ) :
    2 * quotientAt c (m+1) = quotientAt c m + level c m := by
  have := R_pos m
  rw [quotientAt,quotientAt,R_succ,sampled,sampled,sum_range_succ,level]
  field_simp
  ring

theorem count_four (n : ℕ) : ∑ j ∈ range n, count 4 j = (n:ℝ)^4 := by
  induction n with
  | zero => simp
  | succ n ih => rw [sum_range_succ,ih,Nat.cast_succ,count]; ring

variable (nn : ∀ j, 0 ≤ c j) (anti : Antitone c)
include anti in
theorem fourth_increase (m : ℕ) :
    fourthCost c m + 255/256 * level c (m+1) ≤ fourthCost c (m+1) := by
  have e : 4^m ≤ (4:ℕ)^(m+1) := Nat.pow_le_pow_right (by decide) (by omega)
  have a : ∑ j ∈ Ico (4^m) (4^(m+1)), count 4 j = 255/256 * R (m+1)^8 := by
    have h := sum_range_add_sum_Ico (count 4) e
    rw [count_four,count_four,cast_steps,cast_steps,R_succ] at h
    rw [R_succ]
    linarith only [h]
  rw [fourthCost,fourthCost,← sum_range_add_sum_Ico _ e,level,← mul_assoc,← a,sum_mul]
  exact add_le_add le_rfl (sum_le_sum fun j hj =>
    mul_le_mul_of_nonneg_left (anti (mem_Ico.mp hj).2.le) (count_nn _ _))

include nn in
theorem quotientAt_nn (k : ℕ) : 0 ≤ quotientAt c k :=
  div_nonneg (add_nonneg (nn 0) (sum_nonneg fun j _ =>
    mul_nonneg (pow_nonneg (R_pos j).le _) (nn _))) (R_pos _).le

include nn anti in
theorem samples_total (m : ℕ) :
    (∑ k ∈ range (m+1), quotientAt c k) ≤ 4 * fourthCost c m := by
  have h (n : ℕ) : (∑ k ∈ range (n+1), quotientAt c k) + 2 * quotientAt c (n+1) ≤
      4 * fourthCost c n := by
    induction n with
    | zero =>
      rw [sample_step]
      norm_num [quotientAt,sampled,R,level,fourthCost,count]
      linarith only [nn 0,anti (show 0 ≤ 1 by decide)]
    | succ n ih =>
      have p : 0 ≤ level c (n+1) := mul_nonneg (pow_nonneg (R_pos _).le _) (nn _)
      rw [sum_range_succ]
      linarith only [ih,sample_step c (n+1),fourth_increase c anti n,p]
  linarith only [h m,quotientAt_nn c nn (m+1)]

include nn anti in
theorem choose_sample {m N : ℕ} (large : 2*N ≤ m) {t : ℝ} (p : 0 ≤ t)
    (small : 8 * fourthCost c m ≤ t*m) :
    ∃ k ∈ Ico N (m+1), quotientAt c k ≤ t := by
  by_contra! bad
  have lt : (∑ _k ∈ Ico N (m+1), t) < ∑ k ∈ Ico N (m+1), quotientAt c k :=
    sum_lt_sum_of_nonempty (nonempty_Ico.mpr (by omega)) bad
  have le : (∑ k ∈ Ico N (m+1), quotientAt c k) ≤ ∑ k ∈ range (m+1), quotientAt c k :=
    sum_le_sum_of_subset_of_nonneg (fun _ hj => mem_range.mpr (mem_Ico.mp hj).2)
      (fun j _ _ => quotientAt_nn c nn j)
  have z : (m:ℝ) ≤ 2 * ((m+1-N:ℕ):ℝ) := by exact_mod_cast (show m ≤ 2*(m+1-N) by omega)
  rw [sum_const,Nat.card_Ico,nsmul_eq_mul] at lt
  linarith only [lt,le,samples_total c nn anti m,small,mul_le_mul_of_nonneg_left z p]

theorem samples_of_sweeps {G : GaugeModel} [SecondCountableTopology G.Carrier]
    (ct : Continuous G.normalizedRealTrace) {ι : Type*} (u : ι → Cutoff) (l : Filter ι)
    (rate : ∀ ε : ℝ, 0 < ε → ∃ᶠ m : ℕ in atTop, ∃ᶠ i in l,
      (∀ k < m, room (u i) k) ∧ bill ct (u i) m ≤ ε * m * |bare G u 1 (index 0) i|) :
    sampleTest ct u l := by
  intro ε ep
  rw [frequently_atTop]
  intro N
  obtain ⟨m,h,large⟩ := ((rate (ε/8) (by positivity)).and_eventually
    (eventually_ge_atTop (2*N))).exists
  let U (k : ℕ) (i : ι) := (∀ j < k, room (u i) j) ∧
    sampled (sequenceAt ct (u i)) k ≤ ε * R k * |bare G u 1 (index 0) i|
  have pick : ∃ᶠ i in l, ∃ k ∈ Ico N (m+1), U k i := by
    refine h.mono ?_
    rintro i ⟨ok,b⟩
    let a := sequenceAt ct (u i)
    let t := ε * |bare G u 1 (index 0) i|
    have s : 8 * fourthCost a m ≤ t*m := by
      change fourthCost a m ≤ _ at b
      unfold t
      linarith only [b]
    obtain ⟨k,hk,hq⟩ := choose_sample a (sequenceAt_nn ct _) (sequenceAt_anti ct _)
      large (by unfold t; positivity) s
    have km := (mem_Ico.mp hk).2
    refine ⟨k,hk,fun j hj => ok j (by omega),?_⟩
    refine ((div_le_iff₀ (R_pos k)).mp hq).trans ?_
    unfold t
    exact le_of_eq (by ring)
  obtain ⟨k,hk,hits⟩ := (frequently_exists_finset _).mp pick
  exact ⟨k,(mem_Ico.mp hk).1,hits⟩

#print axioms fourth_increase
#print axioms samples_total
#print axioms choose_sample
#print axioms samples_of_sweeps
end ObliqueWilson.Wave
