import WilsonSliceThermal

/-!
Enlarge a difference of equal-length increments into a symmetric
second difference. No bound on the first differences is needed.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time
open Fold Wave Information

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)

theorem Information.centered {m n R s q : ℕ} (le : m ≤ n) (positive : 1 ≤ q)
    (fit : n+q*s ≤ m+R) (left : R ≤ m) (right : m+R < N) :
    (q:ℝ) * (J ct β N (n+s) - J ct β N n - (J ct β N m - J ct β N (m-s))) ≤
      J ct β N (m+R) + J ct β N (m-R) - 2 * J ct β N m := by
  have hs := Nat.mul_le_mul_right s positive
  rw [one_mul] at hs
  let l := m-q*s
  let u := m+R-q*s
  have a := amplify ct β (N := N) (l := l) (n := u) (q := q) (s := s)
    (by unfold l u; omega) (by unfold u; omega)
  have b := Information.convex ct β (N := N) (l := n) (n := u) (s := s)
    (by unfold u; omega) (by unfold u; omega)
  have c := Information.convex ct β (N := N) (l := m-R) (n := m) (s := R-q*s)
    (by omega) (by omega)
  rw [show l+q*s = m by unfold l; omega,show u+q*s = m+R by unfold u; omega] at a
  rw [show m-R+(R-q*s)=l by unfold l; omega,show m+(R-q*s)=u by unfold u; omega] at c
  linarith only [a,c,mul_le_mul_of_nonneg_left b (Nat.cast_nonneg (α := ℝ) q)]

namespace Shift.Buffer
variable {w : Shift N} (r : w.Buffer) (p : Information.Partition N)
  [IsProbabilityMeasure (law G N β)]

def fits (q : ℕ) := w.a+r.c+q*(w.b-w.a)+2*p.t ≤ w.H

theorem unmarked (q : ℕ) (hq : 0 < q) (h : r.fits p q) :
    (q:ℝ) * r.diagram.info ct β ≤ p.cost ct β := by
  have := p.per
  have := w.per
  have := w.le
  have := w.room
  have := p.lengths.1
  unfold fits at h
  have e := centered ct β (N := N) (m := w.H+1) (n := w.H+w.a+r.c+1)
    (s := w.b-w.a) (q := q) (R := w.H-2*p.t)
    (by omega) hq (by omega) (by omega) (by omega)
  rw [show w.H+w.a+r.c+1+(w.b-w.a)=w.H+w.b+r.c+1 by omega,
    show w.H+1-(w.b-w.a) = w.H+w.a-w.b+1 by omega,
    show w.H+1+(w.H-2*p.t)=N-2*p.t+1 by omega,
    show w.H+1-(w.H-2*p.t)=2*p.t+1 by omega] at e
  rw [r.formula ct β]
  have f := p.curvature ct β
  rw [show p.H = w.H by omega] at f
  exact e.trans f

theorem far_partition (q : ℕ) (hq : 0 < q) (h : r.fits p q)
    (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1) :
    (q:ℝ) * w.far ct β ≤ 64 * p.cost ct β := by
  refine (mul_le_mul_of_nonneg_left (r.far_le ct β tr) (Nat.cast_nonneg q)).trans ?_
  rw [mul_left_comm]
  exact mul_le_mul_of_nonneg_left (r.unmarked ct β p q hq h) (by norm_num)

#print axioms Information.centered
#print axioms unmarked
#print axioms far_partition
end Shift.Buffer
end ObliqueWilson.Time
