import WilsonSums

/-!
From sixth moments on prefixes to a sum at just one update time
per scale. Earlier scale contributions receive geometric weights.
-/
noncomputable section
open StressCharge Finset
namespace ObliqueWilson.Wave

def sixth (c : ℕ → ℝ) (n : ℕ) := ∑ j ∈ range n, count 6 j * c j
def sampled (c : ℕ → ℝ) (m : ℕ) := c 0 + ∑ k ∈ range m, R k ^ 9 * c (4^k)

theorem cast_steps (k : ℕ) : (((4:ℕ)^k : ℕ) : ℝ) = R k ^ 2 := by
  rw [Nat.cast_pow,Nat.cast_ofNat,R,← pow_mul,Nat.mul_comm,pow_mul]
  norm_num

theorem sixth_upper {V : Type*} [AddCommGroup V] [Module ℝ V]
    (A : Module.End ℝ V) (f : V) (L : V →ₗ[ℝ] ℝ) (anti : Antitone (moment A f L)) (n : ℕ) :
    L (((sums A n)^6) f) ≤ sixth (moment A f L) n := by
  induction n with
  | zero => simp [sums,sixth]
  | succ n ih =>
    have h := grow A f L anti 6 n 0
    simp only [part,Nat.zero_add,pow_zero,Module.End.one_apply] at h
    rw [sixth,sum_range_succ]
    exact h.trans (add_le_add ih le_rfl)

theorem counts_six (n : ℕ) : ∑ j ∈ range n, count 6 j = (n:ℝ)^6 := by
  induction n with
  | zero => simp
  | succ n ih => rw [sum_range_succ,ih,Nat.cast_succ,count]; ring

variable (c : ℕ → ℝ) (nn : ∀ j, 0 ≤ c j) (anti : Antitone c)
include anti in
theorem sixth_lower (k : ℕ) : R k ^ 12 * c (2*4^k) ≤ sixth c (4^k) := by
  rw [show R k ^ 12 = (((4:ℕ)^k : ℕ) : ℝ)^6 by rw [cast_steps,← pow_mul],
    ← counts_six,sum_mul]
  exact sum_le_sum fun j hj => mul_le_mul_of_nonneg_left
    (anti (by have := mem_range.mp hj; omega)) (count_nn _ _)

include nn anti in
theorem sixth_step (k : ℕ) :
    sixth c (4^(k+1)) ≤ sixth c (4^k) + 4096 * R k ^ 12 * c (4^k) := by
  let n := (4:ℕ)^k
  let l := (4:ℕ)^(k+1)
  have le : n ≤ l := Nat.pow_le_pow_right (by decide) (by omega)
  have p : (∑ j ∈ Ico n l, count 6 j * c j) ≤ (l:ℝ)^6 * c n := by
    rw [← counts_six,sum_mul]
    apply le_trans (b := ∑ j ∈ Ico n l, count 6 j * c n)
    · exact sum_le_sum fun j hj => mul_le_mul_of_nonneg_left
        (anti (mem_Ico.mp hj).1) (count_nn 6 j)
    · exact sum_le_sum_of_subset_of_nonneg (fun _ hj => mem_range.mpr (mem_Ico.mp hj).2)
        (fun j _ _ => mul_nonneg (count_nn _ _) (nn _))
  have e : (l:ℝ)^6 = 4096 * R k ^ 12 := by
    unfold l
    rw [cast_steps,R_succ]
    ring
  rw [e] at p
  rw [sixth,sixth,← sum_range_add_sum_Ico _ le]
  exact add_le_add le_rfl p

include nn anti in
theorem sixth_sum (m : ℕ) :
    (∑ k ∈ range m, sixth c (4^k) / R k ^ 3) ≤ 1024 * sampled c m := by
  have one (k) : 0 ≤ sixth c (4^k) / R k ^ 3 :=
    div_nonneg (sum_nonneg fun j _ => mul_nonneg (count_nn _ _) (nn j)) (pow_nonneg (R_pos k).le _)
  have a (k : ℕ) : sixth c (4^(k+1)) / R (k+1)^3 ≤
      (sixth c (4^k) / R k ^ 3)/8 + 512 * R k ^ 9 * c (4^k) := by
    have r := R_pos k
    rw [R_succ]
    field_simp
    linarith only [sixth_step c nn anti k]
  have s (i : ℕ) :
      (∑ k ∈ range i, sixth c (4^k) / R k ^ 3) + 2 * (sixth c (4^i) / R i ^ 3) ≤
      1024 * sampled c i := by
    induction i with
    | zero =>
      norm_num [R,sixth,count,sampled]
      linarith only [nn 0]
    | succ i ih =>
      rw [sum_range_succ,sampled,sum_range_succ]
      rw [sampled] at ih
      linarith only [a i,ih,one i]
  linarith only [s m,one m]

#print axioms sixth_upper
#print axioms sixth_lower
#print axioms sixth_step
#print axioms sixth_sum
end ObliqueWilson.Wave
