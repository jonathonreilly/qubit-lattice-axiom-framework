import WilsonSlicePlane

/-!
Pay for changing the far wall by ordinary mutual information
between a single distant plane and a block of length H+1.
There is a divisor q for q fitting displacements.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time
open Fold Wave Information
variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)

theorem Slab.count (L : Slab N) :
    L.closed.entropy ct β = J ct β N (L.b-L.a+1) := by
  have := L.span
  have := L.right
  apply Information.linear ct β L.a _ (by omega) (by omega)
  intro x
  rw [L.in_closed]
  omega

theorem Slab.count_back (L : Slab N) :
    L.around.entropy ct β = J ct β N (N-L.b+L.a+1) :=
  wrapped ct β _ _ (by have := L.right; omega) (by have := L.span; omega) L.in_around

namespace Shift.Buffer
variable {w : Shift N} (r R : w.Buffer)

theorem formula :
    r.diagram.info ct β =
      J ct β N (w.H+w.b+r.c+1) - J ct β N (w.H+w.a+r.c+1) -
        (J ct β N (w.H+1) - J ct β N (w.H+w.a-w.b+1)) := by
  have := w.per
  have := r.room
  rw [Diagram.info]
  change (r.long.around.entropy ct β - w.last.closed.entropy ct β) -
    (r.short.around.entropy ct β - w.inner.closed.entropy ct β) = _
  rw [Slab.count,Slab.count,Slab.count_back,Slab.count_back]
  simp only [short,long,inner,last,cut]
  rw [show N-(N-r.c)+(w.H+w.b)+1=w.H+w.b+r.c+1 by omega,
    show N-(N-r.c)+(w.H+w.a)+1=w.H+w.a+r.c+1 by omega,Nat.add_sub_cancel]
  ring

def distant := planeInfo R.bridge ct β (w.H+w.b)

theorem pack (q : ℕ) (fit : R.c + (w.b-w.a) = r.c + q*(w.b-w.a)) :
    (q:ℝ) * r.diagram.info ct β ≤ R.distant ct β := by
  let s := w.b-w.a
  let x := w.H+w.b-q*s
  let y := w.H+w.b
  let l := w.H+1-q*s
  let n := w.H+w.a+r.c+1
  have := w.le
  have := w.per
  have := w.room
  have := R.room
  change R.c+s = r.c+q*s at fit
  have hs : w.a+s = w.b := by unfold s; omega
  have lo : R.bridge.a ≤ x := by simp only [bridge,x]; omega
  have le : x ≤ y := Nat.sub_le _ _
  have hi : y < R.bridge.b := by simp only [bridge,y]; omega
  have c := Information.amplify ct β (N := N) (l := l) (n := n) (q := q) (s := s)
    (by unfold l n; omega) (by unfold n; omega)
  have h := gain R.bridge ct β lo le hi
  rw [show N-R.bridge.b+y+1 = n+q*s by simp only [bridge,y,n]; omega,
    show N-R.bridge.b+x+1 = n by simp only [bridge,x,n]; omega,
    show y-R.bridge.a+1 = l+q*s by simp only [bridge,y,l]; omega,
    show x-R.bridge.a+1 = l by simp only [bridge,x,l]; omega] at h
  rw [r.formula ct β,show w.H+w.b+r.c+1 = n+s by unfold n; omega,
    show w.H+1 = l+q*s by unfold l; omega,
    show w.H+w.a-w.b+1 = l+q*s-s by unfold l; omega]
  exact c.trans (h.le.trans (sub_le_self _ (planeInfo_nn R.bridge ct β lo (le.trans_lt hi))))

variable [IsProbabilityMeasure (law G N β)]

theorem far_pack (q : ℕ) (fit : R.c + (w.b-w.a) = r.c + q*(w.b-w.a))
    (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1) :
    (q:ℝ) * w.far ct β ≤ 64 * R.distant ct β := by
  refine (mul_le_mul_of_nonneg_left (r.far_le ct β tr) (Nat.cast_nonneg q)).trans ?_
  rw [mul_left_comm]
  exact mul_le_mul_of_nonneg_left (r.pack ct β R q fit) (by norm_num)

theorem smooth_pack (q : ℕ) (fit : R.c + (w.b-w.a) = r.c + q*(w.b-w.a))
    (t : ℝ) (g : Obs G N) (hg : r.diagram.A.reads g)
    {M : ℝ} (bd : ∀ U, |g U| ≤ M) :
    (q:ℝ) * (t^2 * w.far ct β - 2 * energyOf β (t • pred ct β r.bridge - g)) ≤
      8*M^2 * R.distant ct β := by
  have a := sub_le_iff_le_add'.mpr (r.smooth ct β t g hg bd)
  apply (mul_le_mul_of_nonneg_left a (Nat.cast_nonneg q)).trans
  rw [mul_left_comm]
  exact mul_le_mul_of_nonneg_left (r.pack ct β R q fit) (by positivity)

#print axioms formula
#print axioms pack
#print axioms far_pack
#print axioms smooth_pack
end Shift.Buffer
end ObliqueWilson.Time
