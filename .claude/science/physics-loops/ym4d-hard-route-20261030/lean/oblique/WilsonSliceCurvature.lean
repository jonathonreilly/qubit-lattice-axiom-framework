import WilsonTimeGap

/-!
Sum by parts with the degree-nine polynomial vanishing at
−4 through 4. Its centered second difference is exactly 72
times the corresponding polynomial of degree seven.
-/
noncomputable section
open Finset
namespace ObliqueWilson.Time.Curvature

def H (i : ℕ) : ℝ :=
  (i-3:ℝ)*(i-2:ℝ)*(i-1:ℝ)*i*(i+1:ℝ)*(i+2:ℝ)*(i+3:ℝ)

def U (i : ℕ) : ℝ := (i-4:ℝ)*H i*(i+4:ℝ)

def diff (f : ℕ → ℝ) (i : ℕ) := f (i-1) - 2*f i + f (i+1)
def edge (f : ℕ → ℝ) (i : ℕ) := U (i+1) * f i - U i * f (i+1)

def signal (f : ℕ → ℝ) (n : ℕ) := ∑ i ∈ Ico 5 (n+1), H i * f i
def measured (q : ℕ → ℝ) (n : ℕ) := ∑ i ∈ Ico 5 (n+1), U i * q i

theorem critical {i : ℕ} (hi : 4 ≤ i) : diff U i = 72 * H i := by
  simp only [diff,U,H,Nat.cast_sub (by omega : 1 ≤ i),Nat.cast_succ]
  ring

theorem step (f : ℕ → ℝ) {i : ℕ} (hi : 4 ≤ i) :
    U i * diff f i - 72 * (H i * f i) = edge f (i-1) - edge f i := by
  rw [edge,edge,Nat.sub_add_cancel (by omega)]
  have h := critical hi
  unfold diff at *
  linear_combination f i * h

theorem telescope (f : ℕ → ℝ) {n : ℕ} (hn : 4 ≤ n) :
    measured (diff f) n - 72*signal f n = 362880*f 4 - edge f n := by
  induction n,hn using Nat.le_induction with
  | base => norm_num [measured,signal,edge,U,H]
  | succ n hn ih =>
    rw [measured,signal,sum_Ico_succ_top (by omega : 5 ≤ n+1),
      sum_Ico_succ_top (by omega : 5 ≤ n+1)]
    unfold measured signal at ih
    have s := step f (by omega : 4 ≤ n+1)
    rw [Nat.add_sub_cancel] at s
    linarith only [ih,s]

theorem U_nn {i : ℕ} (h : 4 ≤ i) : 0 ≤ U i := by
  have p : (4:ℝ) ≤ i := by exact_mod_cast h
  unfold U H
  have := sub_nonneg.mpr p
  have : (0:ℝ) ≤ i-3 := by linarith
  have : (0:ℝ) ≤ i-2 := by linarith
  have : (0:ℝ) ≤ i-1 := by linarith
  positivity

theorem rise {i : ℕ} (h : 4 ≤ i) : U i ≤ U (i+1) := by
  apply sub_nonneg.mp
  rw [show U (i+1)-U i = 9*H i*(i+4:ℝ) by simp only [U,H,Nat.cast_succ]; ring]
  have p : (4:ℝ) ≤ i := by exact_mod_cast h
  unfold H
  have : (0:ℝ) ≤ i-3 := by linarith
  have : (0:ℝ) ≤ i-2 := by linarith
  have : (0:ℝ) ≤ i-1 := by linarith
  positivity

theorem ceiling (f q : ℕ → ℝ) {n : ℕ} (hn : 4 ≤ n)
    (p : 0 ≤ f n) (down : f (n+1) ≤ f n)
    (test : ∀ i ∈ Ico 5 (n+1), q i ≤ diff f i) :
    measured q n - 72*signal f n ≤ 362880*f 4 := by
  have z : 0 ≤ edge f n := sub_nonneg.mpr
    ((mul_le_mul_of_nonneg_left down (U_nn hn)).trans (mul_le_mul_of_nonneg_right (rise hn) p))
  have x : measured q n ≤ measured (diff f) n := by
    apply sum_le_sum
    intro i hi
    have := mem_Ico.mp hi
    exact mul_le_mul_of_nonneg_left (test i hi) (U_nn (by omega))
  linarith only [x,z,telescope f hn]

#print axioms critical
#print axioms telescope
#print axioms ceiling
end ObliqueWilson.Time.Curvature
