import WilsonShearProduct

/-! Exact response of the spatial average, including the zero mode. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)
namespace Smear
variable {t B : ℕ}

def transform (N t : ℕ) [NeZero N] (u : Fin 3 → ℂ) :=
  ∑ x : Site N, (spatial N t x : ℂ) *
    ∏ i : Fin 4, ![u 0,u 1,1,u 2] i ^ (x i).val

def factor (t : ℕ) (u : ℂ) := 1 + (t:ℂ)*(1-u)

theorem response (t : ℕ) (u : Fin 3 → ℂ) (hu : ∀ i, u i ^ N = 1) :
    transform N t u * (∏ i, factor t (u i)) = 1 := by
  let g (i : Fin 4) (z : ZMod N) := (line t i z : ℂ) * ![u 0,u 1,1,u 2] i ^ z.val
  have h : transform N t u = ∏ i : Fin 4, ∑ z, g i z := by
    rw [Fintype.prod_sum (κ:=fun _ => ZMod N)]
    simp only [transform,spatial,Complex.ofReal_prod,g,prod_mul_distrib]
  rw [h,Fin.prod_univ_four,Fin.prod_univ_three]
  have a (i : Fin 3) := characteristic t (u i) (hu i)
  simp [g,line,factor,apply_ite Complex.ofReal]
  rw [mul_mul_mul_comm,a 2,mul_one,mul_mul_mul_comm,a 0,a 1,one_mul]

theorem power (t : ℕ) (u : Fin 3 → ℂ) (hu : ∀ i, u i ^ N = 1) :
    ‖transform N t u‖ ^ 2 = (∏ i, Complex.normSq (factor t (u i)))⁻¹ := by
  have h := congrArg Complex.normSq (response t u hu)
  rw [map_mul,map_prod,map_one,Complex.normSq_eq_norm_sq] at h
  exact eq_inv_of_mul_eq_one_left h

#print axioms response
#print axioms power
end Smear
end ObliqueWilson.Time.Shear
