import StapleCycle

/-! Strict conditional variance loss coexists with the plateau.
The exterior weights may depend on any fixed choice of pins. -/
noncomputable section
open Matrix Finset
namespace ObliqueWilson.Time.Staple.Cycle

theorem bridge (i j k : State) : (T^2) i k ≤ 6 * (T i j * T j k) := by
  fin_cases i <;> fin_cases j <;> fin_cases k <;>
    norm_num [T,sq,Matrix.mul_apply,Fin.sum_univ_succ]

def mean (h : State → ℝ) := (∑ j, h j)/3

theorem local_loss (i k : State) (g : ℝ) (h : State → ℝ) :
    (T^2) i k * (g-mean h)^2 ≤ 2 * ∑ j, T i j * T j k * (g-h j)^2 := by
  have p : 0 ≤ (T^2) i k := by
    fin_cases i <;> fin_cases k <;> norm_num [T,sq,Matrix.mul_apply,Fin.sum_univ_succ]
  have c : 3*(g-mean h)^2 ≤ ∑ j, (g-h j)^2 := by
    simp only [mean,Fin.sum_univ_succ,Finset.univ_eq_empty,Finset.sum_empty,add_zero]
    change 3*(g-(h 0+(h 1+h 2))/3)^2 ≤ (g-h 0)^2+((g-h 1)^2+(g-h 2)^2)
    linarith only [sq_nonneg (h 0 - h 1),sq_nonneg (h 1 - h 2),sq_nonneg (h 2 - h 0)]
  have a := sum_le_sum (s:=univ) fun j _ =>
    mul_le_mul_of_nonneg_right (bridge i j k) (sq_nonneg (g-h j))
  simp only [mul_assoc (6:ℝ),← mul_sum] at a
  linarith only [a,mul_le_mul_of_nonneg_left c p]

/-- Index the possible exteriors in one pin fiber by I. The
factor w includes every transition except the two meeting the
center. Center g by subtracting its conditional mean. -/
theorem loss {I : Type*} [Fintype I] (w g : I → ℝ) (x y : I → State)
    (p : ∀ i, 0 ≤ w i) (h : State → ℝ)
    (z : ∑ i, w i * (T^2) (x i) (y i) * g i = 0) :
    (∑ i, w i * (T^2) (x i) (y i) * g i ^ 2) ≤
      2 * ∑ i, w i * ∑ j, T (x i) j * T j (y i) * (g i - h j)^2 := by
  have r := sum_le_sum (s:=univ) fun i _ =>
    mul_le_mul_of_nonneg_left (local_loss (x i) (y i) (g i) h) (p i)
  have b (i : I) : w i * (T^2) (x i) (y i) * g i ^ 2 -
      w i * (T^2) (x i) (y i) * g i * (2 * mean h) ≤
      w i * ((T^2) (x i) (y i) * (g i - mean h)^2) := by
    have a : 0 ≤ (T^2) (x i) (y i) := by
      generalize x i = v
      generalize y i = u
      fin_cases v <;> fin_cases u <;> norm_num [T,sq,Matrix.mul_apply,Fin.sum_univ_succ]
    linarith only [mul_nonneg (mul_nonneg (p i) a) (sq_nonneg (mean h))]
  have m := sum_le_sum (s:=univ) fun i _ => b i
  rw [sum_sub_distrib,← sum_mul,z,zero_mul,sub_zero] at m
  refine (m.trans r).trans_eq ?_
  rw [mul_sum]
  exact sum_congr rfl fun i _ => mul_left_comm _ _ _

theorem at_32 : pair 6 22 = pair 8 20 ∧ 0 < pair 6 22 := by
  rw [plateau,plateau]
  exact ⟨rfl,by positivity⟩

#print axioms local_loss
#print axioms loss
#print axioms at_32
end ObliqueWilson.Time.Staple.Cycle
