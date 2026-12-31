import WilsonSliceSigns

/-!
Test all predictions at once with an alternating sum of weighted
martingale differences. Each interior force reads two coefficients.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Time.Shift
open Fold Wave Response
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N] (w : Shift N) (β : ℝ)

theorem tower {i k : ℕ} (h : k ≤ i) :
    test (law G N β) (w.nextField β i) (w.nextField β k) = w.level β i := by
  have incl : Within (w.layer i) (w.layer k) := by simp only [Within,layer]; omega
  change test _ (pred ct β (w.layer i)) (pred ct β (w.layer k)) =
    test _ (pred ct β (w.layer i)) (pred ct β (w.layer i))
  rw [nested ct β incl,pred_power]

variable (c : ℕ → ℝ)

def diff (i : ℕ) := c i • (w.nextField β i - w.nextField β (i+1))
def weighted (n : ℕ) := ∑ i ∈ range n, c i^2 * (w.level β i - w.level β (i+1))

theorem alternated (n : ℕ) :
    energyOf β (alternate (w.diff β c) n) = w.weighted β c n := by
  rw [alt_diagonal,weighted]
  · apply sum_congr rfl
    intro i _
    rw [← w.decrement]
    exact (Wave.square (law G N β)).scale _ _
  intro i _ k hk
  let μ := law G N β
  rw [diff,diff,map_smul,map_sub,symmetry μ _ (w.nextField β k),
    symmetry μ _ (w.nextField β (k+1)),map_smul,map_smul,map_sub,map_sub]
  simp only [symmetry μ (w.nextField β k) (w.nextField β i),
    symmetry μ (w.nextField β k) (w.nextField β (i+1)),
    symmetry μ (w.nextField β (k+1)) (w.nextField β i),
    symmetry μ (w.nextField β (k+1)) (w.nextField β (i+1))]
  unfold μ
  rw [w.tower β hk.le,w.tower β (by omega : k ≤ i+1),
    w.tower β hk,w.tower β (by omega : k+1 ≤ i+1),sub_self,smul_zero]

theorem two_terms {i n : ℕ} (hi : i < n) (hn : n+1 ≤ w.b-w.a)
    {a : Sweep w} (h : w.onPlane (i+1) a) :
    test (law G N β) (a.direction β (w.nextField β (i+1))) (alternate (w.diff β c) (n+1)) =
      (-1:ℝ)^(i+1) * (c i+c (i+1)) * a.slope β (w.nextField β (i+1)) := by
  have hi' : i+1 < w.b-w.a := by omega
  unfold alternate
  rw [map_sum]
  simp only [diff,map_smul,map_sub,smul_eq_mul,w.detects β hi' h,Nat.succ.injEq,
    mul_sub,mul_ite,mul_zero]
  rw [sum_sub_distrib,sum_ite_eq',sum_ite_eq',
    if_pos (mem_range.mpr (by omega : i+1 < n+1)),if_pos (mem_range.mpr (by omega : i < n+1)),
    pow_succ]
  ring

#print axioms tower
#print axioms alternated
#print axioms two_terms
end ObliqueWilson.Time.Shift
