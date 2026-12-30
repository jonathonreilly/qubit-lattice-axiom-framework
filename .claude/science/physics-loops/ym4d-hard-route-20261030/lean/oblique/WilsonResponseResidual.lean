import WilsonResponseContact

/-!
Subtract an explicit finite range kernel from the actual translation
invariant pair. The remainder is positive semidefinite for signed
test functions, with the identical separated entries.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ) (d : Step) (p : Face N)
attribute [local instance] countable prob

def loss (β : ℝ) := 1 / penalty β

theorem loss_pos : 0 < loss β := by
  have h := scale_pos β
  unfold loss penalty
  positivity

def residual (x y : Site N) := pair G β (y-x) - loss β * contact x y

theorem same (hn : 2 ≤ N) (D : Depth N) (x y : Site N) (h : D.r x + 4 < D.r y) :
    residual β x y = pair G β (y-x) := by
  rw [residual,separate_contact hn D x y h,mul_zero,sub_zero]

theorem sym (x y : Site N) : residual β x y = residual β y x := by
  rw [residual,residual,← stress_pair,← stress_pair,symmetry]
  simp only [contact,mul_comm]

theorem self (hn : 2 ≤ N) (x : Site N) :
    residual β x x = pair G β (0 : Site N) - loss β := by
  rw [residual,diag hn,sub_self,mul_one]

theorem expand_pair (a b : Site N → ℝ) :
    test (law G N β) (source (weights a)) (source (weights b)) =
      ∑ x, ∑ y, a x * b y * pair G β (y-x) := by
  rw [combine,combine,symmetry,map_sum]
  apply sum_congr rfl
  intro x _
  rw [map_smul,symmetry,map_sum,smul_eq_mul,mul_sum]
  apply sum_congr rfl
  intro y _
  rw [map_smul,smul_eq_mul,stress_pair,mul_assoc]

theorem expand_contact (a b : Site N → ℝ) :
    ∑ p, weights a p * weights b p = ∑ x, ∑ y, a x * b y * contact x y := by
  simp only [weights,contact,sum_mul,mul_sum]
  conv_rhs => rw [sum_comm]
  rw [sum_comm]
  apply sum_congr rfl
  intro x _
  rw [sum_comm]
  apply sum_congr rfl
  intro y _
  apply sum_congr rfl
  intro p _
  ring

theorem positive (hn : 2 ≤ N) (a : Site N → ℝ) :
    0 ≤ ∑ x, ∑ y, a x * a y * residual β x y := by
  have u := regression β hn (weights a) 0 univ (fun _ _ _ _ _ => rfl)
  simp only [sub_zero,sq,expand_pair,expand_contact] at u
  have h := scale_pos β
  have p : 0 < penalty β := by unfold penalty; positivity
  simp only [residual,mul_sub,mul_left_comm (_ * a _) (loss β),
    sum_sub_distrib,← mul_sum (a := loss β)]
  rw [sub_nonneg,loss,one_div,inv_mul_le_iff₀ p]
  exact u

theorem two_points (hn : 2 ≤ N) (x y : Site N) (s : ℝ) :
    0 ≤ residual β x x + s * residual β x y + s * residual β y x + s^2 * residual β y y := by
  let a := fun i => (if x = i then (1:ℝ) else 0) + (if y = i then s else 0)
  have h := positive β hn a
  simp only [a,add_mul,mul_add,ite_mul,mul_ite,zero_mul,mul_zero,one_mul,mul_one,
    sum_add_distrib,sum_ite_eq,mem_univ,↓reduceIte] at h
  linarith only [h]

theorem strict_bound (hn : 2 ≤ N) (D : Depth N) (y : Site N) (far : 4 < D.r y) :
    |pair G β y| + loss β ≤ pair G β (0 : Site N) := by
  have h (s : ℝ) := two_points β hn 0 y s
  have e : D.r 0 + 4 < D.r y := by rw [D.origin]; exact far
  simp only [self β hn,sym β y 0,same β hn D 0 y e,sub_zero] at h
  rw [← le_sub_iff_add_le,abs_le]
  constructor <;> linarith only [h 1,h (-1)]

#print axioms same
#print axioms expand_pair
#print axioms expand_contact
#print axioms positive
#print axioms strict_bound
end ObliqueWilson.Response
