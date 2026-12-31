import WilsonShearGeometric

/-! The three spatial weights and a point mass in time. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)
namespace Smear
variable {t B : ℕ}

def line (t : ℕ) (i : Fin 4) (z : ZMod N) : ℝ :=
  if i = 2 then (if z = 0 then 1 else 0) else w t z

def spatial (N t : ℕ) (x : Site N) : ℝ :=
  ∏ i, line t i (x i)

omit [NeZero N] in
theorem zero_time : Ward.spatial (spatial N t) := by
  intro x hx
  by_contra h
  apply hx
  exact prod_eq_zero (mem_univ 2) (by simp [line,h])

theorem unit (N t : ℕ) [NeZero N] : ∑ x, spatial N t x = 1 := by
  rw [show ∑ x, spatial N t x = ∏ i, ∑ z : ZMod N, line t i z from
    (Fintype.prod_sum (κ:=fun _ => ZMod N) (line t)).symm]
  simp [line,mass]

theorem energy (ht : 0 < t) (fit : 2*t ≤ N) :
    (t:ℝ)^3 * norm2 (spatial N t) ≤ 1 := by
  have a : norm2 (spatial N t) = ∏ i, ∑ z : ZMod N, line t i z ^ 2 := by
    simp only [norm2,spatial,← prod_pow]
    exact (Fintype.prod_sum (κ:=fun _ => ZMod N) (fun i z => line t i z ^ 2)).symm
  have k := pow_le_pow_left₀ (by positivity) (square_mass (N:=N) ht fit) 3
  rw [a]
  rw [mul_pow,one_pow] at k
  simpa [Fin.prod_univ_four,line,ite_pow,pow_succ,mul_assoc] using k

def sample (N : ℕ) [NeZero N] (β : ℝ) (t : ℕ) :=
  β^2 * |V β (expand (spatial N t) (clover N)) t|

theorem pair_bound (per : N = 2*B) (bp : 0 ≤ β) (ht : 14 ≤ t) (fit : t ≤ B) :
    (t:ℝ)^4 * sample N β t ≤ 5374781568 := by
  rw [sample,← mul_assoc]
  exact inverse_four β per bp zero_time ht fit (energy (by omega) (by omega))

#print axioms zero_time
#print axioms unit
#print axioms energy
#print axioms pair_bound
end Smear
end ObliqueWilson.Time.Shear
