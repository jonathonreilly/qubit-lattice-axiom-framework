import WilsonOverlap

/-!
Pass from independent log weight increments to the two normalized
vectors used in WilsonOverlap. The bound for the original density
needs a bounded range only over the choices on one patch.
-/
noncomputable section
open Finset Real
namespace ObliqueWilson.Overlap
variable {A I : Type*} [Fintype A] [Nonempty A]

def floorAmp (A : Type*) [Fintype A] := exp (-3) / √(Fintype.card A : ℝ)

theorem floor_pos : 0 < floorAmp A := by
  have : 0 < (Fintype.card A : ℝ) := by exact_mod_cast Fintype.card_pos
  unfold floorAmp
  positivity

def z (f : A → ℝ) := √(∑ i, exp (f i))
def amp (f : A → ℝ) (i : A) := exp (f i / 2) / z f

theorem zp (f : A → ℝ) : 0 < z f :=
  sqrt_pos.mpr (sum_pos (fun i _ => exp_pos (f i)) univ_nonempty)

theorem norm (f : A → ℝ) : ∑ i, amp f i ^ 2 = 1 := by
  have p := zp f
  have a (i : A) : exp (f i / 2)^2 = exp (f i) := by rw [sq,← exp_add,add_halves]
  have b : z f ^ 2 = ∑ i, exp (f i) := sq_sqrt (sum_nonneg fun _ _ => (exp_pos _).le)
  simp only [amp,div_pow,a,← sum_div,← b]
  exact div_self (by positivity)

theorem patch (f g : A → ℝ) (span : ∀ i j, f i ≤ f j + 6)
    (gap : ∃ i j, (g j - f j) + 1/2 ≤ (g i - f i)) :
    Split (floorAmp A) (amp f) (amp g) := by
  refine ⟨?_,fun i => div_nonneg (exp_pos _).le (zp g).le,norm f,norm g,?_⟩
  · intro j
    have n : 0 < (Fintype.card A : ℝ) := by exact_mod_cast Fintype.card_pos
    have a : z f ≤ √(Fintype.card A : ℝ) * exp ((f j + 6)/2) := by
      have s : ∑ i, exp (f i) ≤ (Fintype.card A : ℝ) * exp (f j+6) := by
        simpa only [sum_const,nsmul_eq_mul,card_univ] using
          sum_le_sum (s := univ) (fun i _ => exp_le_exp.mpr (span i j))
      have b : √(exp (f j+6)) = exp ((f j+6)/2) := by
        rw [← sqrt_sq (exp_pos ((f j+6)/2)).le,sq,← exp_add,add_halves]
      simpa only [z,sqrt_mul n.le,b] using sqrt_le_sqrt s
    rw [floorAmp,amp,div_le_div_iff₀ (by positivity) (zp f)]
    refine (mul_le_mul_of_nonneg_left a (exp_pos (-3)).le).trans_eq ?_
    rw [mul_left_comm,← exp_add,show -3+(f j+6)/2 = f j/2 by ring,mul_comm]
  · obtain ⟨i,j,h⟩ := gap
    refine ⟨i,j,?_⟩
    have a := exp_le_exp.mpr (show 1/4+(f i/2+g j/2) ≤ f j/2+g i/2 by linarith only [h])
    rw [exp_add,exp_add,exp_add] at a
    have b := mul_le_mul_of_nonneg_right (add_one_le_exp (1/4))
      (mul_pos (exp_pos (f i/2)) (exp_pos (g j/2))).le
    have p := zp f
    have q := zp g
    unfold amp
    field_simp
    linarith only [a,b]

variable [Fintype I]

def profile (x : ℝ) (f : I → A → ℝ) (s : I → A) := exp (x + ∑ i, f i (s i))

theorem squares (x : ℝ) (f : I → A → ℝ) (s : I → A) :
    profile x f s = (tensor (exp (x/2) * ∏ i, z (f i)) (fun i => amp (f i)) s)^2 := by
  have e (t : ℝ) : exp (t/2)^2 = exp t := by rw [sq,← exp_add,add_halves]
  have a (i : I) : z (f i) * amp (f i) (s i) = exp (f i (s i)/2) :=
    mul_div_cancel₀ _ (zp _).ne'
  rw [tensor,mul_assoc,← prod_mul_distrib,mul_pow,← prod_pow,e,profile,exp_add,Real.exp_sum]
  simp only [a,e]

theorem patches (x y : ℝ) (f g : I → A → ℝ) (span : ∀ l i j, f l i ≤ f l j + 6)
    (gap : ∀ l, ∃ i j, (g l j - f l j) + 1/2 ≤ (g l i - f l i)) :
    Separated (floorAmp A) (profile x f) (profile y g) :=
  ⟨_,_,_,_,mul_nonneg (exp_pos _).le (prod_nonneg fun i _ => (zp (f i)).le),
    mul_nonneg (exp_pos _).le (prod_nonneg fun i _ => (zp (g i)).le),
    fun i => patch _ _ (span i) (gap i),squares x f,squares y g⟩

#print axioms patch
#print axioms squares
#print axioms patches
end ObliqueWilson.Overlap
