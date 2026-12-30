import WilsonSlicePrice

/-!
Bound the symmetric second difference at half the period by
two squared path integrals divided by the original partition
function. The bulk action cancels at every coupling.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time.Information
open Fold Wave Split

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)

theorem double_slope {t : ℕ} (lo : 2 ≤ t) (hi : 2*t ≤ N) :
    J ct β N (N-2*t+1) - J ct β N 1 ≤ J ct β N (N-t+1) - J ct β N (t+1) := by
  have h := Information.convex ct β (N := N) (l := 1) (n := t+1) (s := N-2*t)
    (by omega) (by omega)
  rwa [show 1+(N-2*t)=N-2*t+1 by omega,show t+1+(N-2*t)=N-t+1 by omega] at h

structure Partition (N : ℕ) where
  A : Slab N
  B : Slab N
  L : Slab N
  l : L.a = A.a
  r : L.b = B.b
  m : A.b = B.a
  H : ℕ
  t : ℕ
  per : N = 2*H
  opp : L.b = L.a+H
  first : A.b = A.a+t

namespace Partition
variable (p : Partition N)

def cost := Real.log (doubled p.A.depth ct β) + Real.log (doubled p.B.depth ct β) -
  Real.log (Split.Z G N β)

omit [NeZero N] in
theorem lengths : 2 ≤ p.t ∧ p.t+2 ≤ p.H ∧ p.B.b = p.B.a+(p.H-p.t) := by
  have := p.A.span
  have := p.B.span
  have := p.l
  have := p.r
  have := p.m
  have := p.opp
  have := p.first
  omega

variable [IsProbabilityMeasure (law G N β)]

theorem bulk_eq :
    2 * (bulk p.A ct β + bulk p.B ct β) = J ct β N N := by
  let μ := law G N β
  have a : bulk p.L ct β = bulk p.A ct β + bulk p.B ct β := by
    change (∫ U, Real.log (piece p.L.depth β true U) ∂μ) = _
    have e (U : Field G N) : Real.log (piece p.L.depth β true U) =
        Real.log (piece p.A.depth β true U) + Real.log (piece p.B.depth β true U) := by
      rw [join_pieces p.L p.A p.B p.l p.r p.m β]
      exact Real.log_mul (Real.exp_pos _).ne' (Real.exp_pos _).ne'
    simp_rw [e]
    exact integral_add (log_int p.A ct β true) (log_int p.B ct β true)
  rw [← a,two_mul,J_all ct β N]
  have c := half_cost p.L p.per p.opp ct β
  have k (U : Field G N) : Real.log (weight β U) =
      Real.log (piece p.L.depth β true U) + Real.log (piece p.L.depth β false U) := by
    rw [← pieces p.L.depth β U]
    exact Real.log_mul (Real.exp_pos _).ne' (Real.exp_pos _).ne'
  simp_rw [k]
  rw [integral_add (log_int p.L ct β true) (log_int p.L ct β false),← c]
  rfl

theorem curvature :
    J ct β N (N-2*p.t+1) + J ct β N (2*p.t+1) - 2*J ct β N (p.H+1) ≤ p.cost ct β := by
  obtain ⟨lo,hi,k⟩ := p.lengths
  have := p.per
  have a := double_slope ct β (N := N) lo (by omega)
  have b := double_slope ct β (N := N) (t := p.H-p.t) (by omega) (by omega)
  rw [show N-2*(p.H-p.t)+1 = 2*p.t+1 by omega] at b
  unfold cost
  linarith only [a,b,price p.A ct β p.first,price p.B ct β k,p.bulk_eq ct β,
    middle_floor ct β p.L p.per p.opp]

#print axioms double_slope
#print axioms bulk_eq
#print axioms curvature
end Partition
end ObliqueWilson.Time.Information
