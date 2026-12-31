import WilsonSliceDifference

/-!
An arbitrary real amplitude at each of n interior planes. The matrix
of their forces is tridiagonal. The size of the alternating sum can
be computed with only the ordinary sum and the diagonal entries.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Time.Shift
open Fold Wave Response
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N] {w : Shift N}

structure Interior (w : Shift N) (n : ℕ) where
  j : ℕ → Sweep w
  room : n+1 ≤ w.b-w.a
  plane : ∀ i < n, w.onPlane (i+1) (j i)

namespace Interior
variable {n : ℕ} (s : Interior w n) (β : ℝ) (t c : ℕ → ℝ)

def move (i : ℕ) := t i • (s.j i).direction β (w.nextField β (i+1))
def charge := ∑ i ∈ range n, t i * (c i+c (i+1)) * (s.j i).slope β (w.nextField β (i+1))
def bill := ∑ i ∈ range n, (t i)^2 * (s.j i).price β (w.nextField β (i+1))
def ordinary := energyOf β (∑ i ∈ range n, s.move β t i)

theorem exact_reading :
    test (law G N β) (alternate (s.move β t) n) (alternate (w.diff β c) (n+1)) =
      -s.charge β t c := by
  let μ := law G N β
  let y := alternate (w.diff β c) (n+1)
  change test μ (∑ i ∈ range n, ((-1:ℝ)^i) • s.move β t i) y = _
  rw [symmetry,map_sum,charge,← sum_neg_distrib]
  apply sum_congr rfl
  intro i hi
  rw [map_smul,move,map_smul,symmetry μ y,smul_eq_mul,smul_eq_mul]
  unfold μ y
  rw [w.two_terms β c (mem_range.mp hi) s.room (s.plane i (mem_range.mp hi)),pow_succ]
  have e : (-1:ℝ)^i * (-1)^i = 1 := by rw [← sq,← pow_mul,mul_comm i,pow_mul]; simp
  linear_combination -t i * (c i+c (i+1)) * (s.j i).slope β (w.nextField β (i+1)) * e

theorem expenses : (∑ i ∈ range n, energyOf β (s.move β t i)) = s.bill β t := by
  unfold bill
  apply sum_congr rfl
  intro i _
  rw [← Sweep.cost]
  exact (Wave.square (law G N β)).scale _ _

theorem tridiagonal :
    energyOf β (alternate (s.move β t) n) + s.ordinary β t = 2*s.bill β t := by
  rw [← s.expenses]
  apply signs
  intro i hi k hk
  have r := s.room
  rw [move,move,map_smul,symmetry,map_smul,symmetry,
    w.distant β (by omega : i+1 < w.b-w.a) (by omega : k+1+1 < i+1)
      (s.plane i hi) (s.plane k (by omega)),smul_zero,smul_zero]

def spaced :=
  ∀ i < n, ∀ k < i, ∀ p ∈ (s.j i).D, ∀ q ∈ (s.j k).D, p.val.1 ∉ Local.nbr q.val.1

theorem equal_cost (h : s.spaced) : s.ordinary β t = s.bill β t := by
  rw [← s.expenses]
  apply diagonal
  intro i hi k hk
  have r := s.room
  rw [move,move,map_smul,symmetry,map_smul,symmetry,
    w.separate β (by omega : i+1 < w.b-w.a) (by omega : k+1 ≠ i+1)
      (s.plane i hi) (h i hi k hk),smul_zero,smul_zero]

theorem estimate :
    s.charge β t c ^ 2 ≤ (2*s.bill β t - s.ordinary β t) * w.weighted β c (n+1) := by
  have a := Orbit.cs β (alternate (s.move β t) n) (alternate (w.diff β c) (n+1))
  rw [s.exact_reading,neg_sq] at a
  rw [← w.alternated,← s.tridiagonal,add_sub_cancel_right]
  exact a

#print axioms exact_reading
#print axioms expenses
#print axioms tridiagonal
#print axioms equal_cost
#print axioms estimate
end Interior
end ObliqueWilson.Time.Shift
