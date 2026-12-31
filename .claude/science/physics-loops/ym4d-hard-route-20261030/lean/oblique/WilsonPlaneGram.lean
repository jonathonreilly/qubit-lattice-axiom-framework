import WilsonPlaneTaylor

/-!
Exact domination of a scalar trace on a finite set of SU(2) points
by a Gram matrix from the temporal Wilson action. The scalar term
is one summand at every degree.
-/
noncomputable section
open Finset
namespace ObliqueWilson.Time.TraceApprox
open Overlap.Two Response

def inner (x y : SU) := τ (x⁻¹*y)

theorem dot (x y : SU) : inner x y = ∑ j : Fin 4, coord x j * coord y j := by
  unfold inner τ G
  rw [reTrace]
  change ((Matrix.conjTranspose x.val * y.val) 0 0).re = _
  simp [Matrix.mul_apply,Fin.sum_univ_two,Fin.sum_univ_four,coord,Complex.mul_re]
  ring

theorem symmetric (x y : SU) : inner x y = inner y x := by
  rw [dot,dot]
  exact sum_congr rfl (fun _ _ => mul_comm _ _)

variable {ι : Type*} [Fintype ι] (x : ι → SU) (u : ι → ℝ)

def quad (n : ℕ) := ∑ i, ∑ j, u i * u j * inner (x i) (x j) ^ n
def scalar (n : ℕ) := ∑ i, u i * τ (x i) ^ n

theorem expand (n : ℕ) : quad x u (n+1) =
    ∑ k : Fin 4, quad x (fun i => u i * coord (x i) k) n := by
  unfold quad
  simp only [pow_succ]
  rw [sum_comm (f:=fun k i => ∑ j, u i * coord (x i) k * (u j * coord (x j) k) *
    inner (x i) (x j) ^ n)]
  apply sum_congr rfl
  intro i _
  rw [sum_comm (f:=fun k j => u i * coord (x i) k * (u j * coord (x j) k) *
    inner (x i) (x j) ^ n)]
  apply sum_congr rfl
  intro j _
  rw [dot,mul_sum,mul_sum]
  apply sum_congr rfl
  intro k _
  ring

theorem diagonal (n : ℕ) : (scalar x u n)^2 ≤ quad x u n := by
  induction n generalizing u with
  | zero =>
    simp only [scalar,quad,pow_zero,mul_one,sq,sum_mul_sum]
    exact le_rfl
  | succ n ih =>
    rw [expand]
    refine le_trans ?_ (single_le_sum (fun k _ =>
      (sq_nonneg _).trans (ih (fun i => u i * coord (x i) k))) (mem_univ 0))
    refine le_trans ?_ (ih _)
    apply le_of_eq
    congr 1
    apply sum_congr rfl
    intro i _
    have a : coord (x i) 0 = τ (x i) := (reTrace (x i)).symm
    simp only [a,pow_succ]
    ring

#print axioms dot
#print axioms diagonal
end ObliqueWilson.Time.TraceApprox
