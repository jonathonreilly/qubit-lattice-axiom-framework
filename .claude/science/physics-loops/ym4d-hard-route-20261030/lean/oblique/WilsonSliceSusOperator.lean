import WilsonSliceSusDirections

/-! A finite upper bound dual to the SU(2) coefficient estimate. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Columns
open Fold Wave Response
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

variable {B : ℕ}

theorem square_sum (f : Dir → Obs G N) :
    Q β (∑ a, f a) ≤ (Fintype.card Dir : ℝ) * ∑ a, Q β (f a) := by
  have p := sum_le_sum (s:=univ) fun a _ =>
    sum_le_sum (s:=univ) fun b _ => two β (f a) (f b)
  simp only [sum_add_distrib,sum_const,nsmul_eq_mul,card_univ,← mul_sum] at p
  rw [Q,bil_sum]
  simp only [map_sum]
  linarith only [p]

theorem apply_price (b : Face N → ℝ) (A : Obs G N → ℝ)
    (join : ∀ f : Dir → Obs G N, A (∑ a, f a) ≤ (Fintype.card Dir : ℝ) * ∑ a, A (f a))
    (one : ∀ a, A (expand (arm b a) (seed β N a)) ≤
      budget β B axes (seed β N a) * norm2 (arm b a)) :
    A (src β b) ≤ cost β N B * ∑ p, b p ^ 2 := by
  rw [break_up,cost,mul_assoc,sum_mul]
  apply (join _).trans
  apply mul_le_mul_of_nonneg_left _ (Nat.cast_nonneg _)
  apply sum_le_sum
  intro a _
  refine (one a).trans (mul_le_mul_of_nonneg_left ?_ (budget_nn β _ _ _))
  rw [directions]
  exact single_le_sum (f:=fun k => ∑ x, b (bind k x)^2)
    (fun _ _ => sum_nonneg fun _ _ => sq_nonneg _) (mem_univ a)

theorem operator (per : N = 2*B) (b : Face N → ℝ) :
    Q β (src β b) ≤ cost β N B * ∑ p, b p ^ 2 :=
  apply_price β b (Q β) (square_sum β) (fun a => single_bound β per a (arm b a))

def toll (B : ℕ) (f : Obs G N) := 32*Q β f + 2*chi β B 2 f

theorem toll_sum (f : Dir → Obs G N) :
    toll β B (∑ a, f a) ≤ (Fintype.card Dir : ℝ) * ∑ a, toll β B (f a) := by
  have a := square_sum β (fun j => pile B 2 (f j))
  have t := div_le_div_of_nonneg_right a (Nat.cast_nonneg B)
  simp only [toll,chi,map_sum,sum_add_distrib,← mul_sum,← sum_div]
  rw [mul_div_assoc] at t
  linarith only [t,square_sum β f]

theorem plane_bound (per : N = 2*B) (b : Face N → ℝ)
    (onPlane : ∀ p, b p ≠ 0 → p.val.1 2 = 0) :
    toll β B (src β b) ≤ cost β N B * ∑ p, b p ^ 2 := by
  apply apply_price β b (toll β B) (toll_sum β)
  intro a
  let js : List (Fin 4) := [0,1,3]
  have s : supported js (arm b a) := by
    intro x hx i hi
    have ne : i = 2 := by fin_cases i <;> simp [js] at *
    rw [ne]
    exact onPlane _ hx
  have k : based js (seed β N a) :=
    fun j _ => ⟨_,fits_plaquette β (bind a 0) j rfl⟩
  have t := tensor β per (by decide : js.Nodup) k s
  have q := tensor β per (by decide : js.Nodup) (pile_based k (by decide : (2:Fin 4) ∉ js) B) s
  rw [toll,chi,expand_pile,axes,budget]
  apply (add_le_add (mul_le_mul_of_nonneg_left t (by norm_num : (0:ℝ) ≤ 32))
    (mul_le_mul_of_nonneg_left (div_le_div_of_nonneg_right q (Nat.cast_nonneg B))
      (by norm_num : (0:ℝ) ≤ 2))).trans_eq
  unfold js
  ring

#print axioms operator
#print axioms plane_bound

end ObliqueWilson.Time.Columns
