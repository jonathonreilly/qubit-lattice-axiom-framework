import WilsonSliceResetStep

/-!
An explicit trial depending only on the current state captures
the entire curvature. In the stationary law the backward and
forward transitions agree by detailed balance.
-/
noncomputable section
open Finset
namespace ObliqueWilson.Time.Reset

variable (K : ℕ)

def signal (i : ℕ) := ip mark (predict K (2*i))
def raw (i : ℕ) := ∑ j ∈ range (K+1), mass j * stay j ^ (2*i)
def trial (i : ℕ) := predict K (i-1) - predict K (i+1)
def read (i : ℕ) (g : State K → ℝ) :=
  (ip g (predict K (i-1)) - ip g (predict K (i+1)))^2 / ip g g

theorem unit (x : State K) : mark x ^ 2 = 1 := by
  unfold mark
  split <;> norm_num

theorem signal_eq (i : ℕ) : signal K i = raw K i / total K := by
  have e (x : State K) :
      pi x * mark x * predict K (2*i) x = pi x * stay x.1.val ^ (2*i) := by
    rw [forward]
    linear_combination pi x * stay x.1.val^(2*i) * unit K x
  rw [signal,ip]
  simp_rw [e]
  rw [Fintype.sum_prod_type,raw,← levels,Finset.sum_div]
  apply sum_congr rfl
  intro j _
  simp only [pi,Fintype.sum_bool,div_mul_eq_mul_div]
  ring

theorem nonneg (i : ℕ) : 0 ≤ signal K i := by
  rw [signal_eq]
  exact div_nonneg (sum_nonneg fun j _ =>
    mul_nonneg (by unfold mass; positivity) (pow_nonneg (live j).1.le _)) (total_pos K).le

theorem decreases : Antitone (signal K) := by
  intro i j h
  rw [signal_eq,signal_eq]
  apply div_le_div_of_nonneg_right _ (total_pos K).le
  apply sum_le_sum
  intro k _
  exact mul_le_mul_of_nonneg_left (pow_le_pow_of_le_one (live k).1.le (live k).2.le
    (Nat.mul_le_mul_left 2 h)) (by unfold mass; positivity)

theorem cost {i : ℕ} (h : 1 ≤ i) :
    ip (trial K i) (trial K i) = Curvature.diff (signal K) i := by
  simp only [Curvature.diff,trial,ip,signal,Pi.sub_apply,mul_sum,
    ← sum_sub_distrib,← sum_add_distrib]
  apply sum_congr rfl
  intro x _
  simp only [forward,two_mul,pow_add]
  have z : stay x.1.val ^ (i-1) * stay x.1.val ^ (i+1) =
      stay x.1.val ^ i * stay x.1.val ^ i := by rw [← pow_add,← pow_add]; congr 1; omega
  linear_combination -2 * pi x * mark x ^ 2 * z

theorem captures {i : ℕ} (h : 1 ≤ i) :
    read K i (trial K i) = Curvature.diff (signal K) i := by
  have a : ip (trial K i) (predict K (i-1)) - ip (trial K i) (predict K (i+1)) =
      ip (trial K i) (trial K i) := by
    simp only [ip,trial,Pi.sub_apply,← sum_sub_distrib,← mul_sub]
  rw [read,a,← cost K h]
  by_cases e : ip (trial K i) (trial K i) = 0
  · simp [e]
  rw [sq,mul_div_cancel_right₀ _ e]

#print axioms signal_eq
#print axioms decreases
#print axioms cost
#print axioms captures
end ObliqueWilson.Time.Reset
