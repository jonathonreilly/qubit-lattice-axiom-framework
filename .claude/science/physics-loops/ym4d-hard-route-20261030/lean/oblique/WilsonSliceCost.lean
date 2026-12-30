import WilsonSlicePairing

/-!
Two upper bounds on the price of the far wall. The fourth moment
in each bound and the marked second moment use the same doubled
piece. The path mismatch requires no insertion at all.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time
open Fold Wave Split

namespace Split
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  {β : ℝ} {ct : Continuous G.normalizedRealTrace} {d : Depth N}

def second (β : ℝ) (A f : Obs G N) := mass β (A*f)
def fourth (β : ℝ) (A f : Obs G N) := mass β (A*f*f)

variable (p : Paths d ct β) [IsProbabilityMeasure (law G N β)]

def Paths.distance := mass β (p.S-p.L)

theorem Paths.distance_eq :
    p.distance = mass β p.S + mass β p.L - 2 := by
  unfold Paths.distance mass
  rw [map_sub,sym β (_-_) p.S,sym β (_-_) p.L,map_sub,map_sub,sym β p.L p.S,p.unit]
  ring

theorem Paths.short (v : Obs G N) (hv : Kept d wall v) :
    energyOf β v ≤ second β p.S v + Real.sqrt (fourth β p.S v * p.distance) := by
  have h := bound β (p.S*v*v) (p.L-p.S)
  have e : mass β (p.L-p.S) = p.distance := by
    rw [p.distance_eq]
    unfold mass
    rw [map_sub,sym β (_-_) p.S,sym β (_-_) p.L,map_sub,map_sub,sym β p.L p.S,p.unit]
    ring
  rw [e,carry,sub_mul,map_sub,p.pair v v hv hv] at h
  change test (law G N β) v v ≤ dot β (p.S*v) (p.S*v) + _
  unfold fourth
  linarith only [h]

theorem Paths.long (u : Obs G N) (hu : Kept d wall u) :
    second β p.L u ≤ energyOf β u + Real.sqrt (fourth β p.L u * p.distance) := by
  have h := bound β (p.L*u*u) (p.L-p.S)
  have e : mass β (p.L-p.S) = p.distance := by
    rw [show p.L-p.S = -(p.S-p.L) by abel,mass,map_neg,sym,map_neg,neg_neg]
    rfl
  rw [e,carry,sub_mul,map_sub,sym β (p.L*u) (p.S*u),p.pair u u hu hu] at h
  change dot β (p.L*u) (p.L*u) ≤ test (law G N β) u u + _
  unfold fourth
  linarith only [h]
end Split

namespace Shift
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (w : Shift N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)

theorem common_wall : Kept w.inner.depth wall (w.common ct β) := by
  intro U V
  apply predict_layer w.inner.depth ct β (by decide)
  intro x hx
  simp [sew,wall,hx]

variable (s : SymmTrace G) (cy : Cyclic G)

include cy in
theorem twin_wall : Kept w.inner.depth wall (w.twin ct β) := by
  intro U V
  apply spatial w.outer ct cy
  intro x hx i hi
  simp [Time.reflect,invert,perm,hi,sew,wall,w.walls x hx]

variable [IsProbabilityMeasure (law G N β)] (p : Paths w.inner.depth ct β)
include s cy

theorem short_bound :
    w.far ct β + w.mismatch ct β ≤
      second β p.S (w.twin ct β) - corr G N β (2*w.b) +
        Real.sqrt (fourth β p.S (w.twin ct β) * p.distance) := by
  rw [w.cost ct s cy]
  linarith only [p.short _ (w.twin_wall ct β cy)]

theorem long_bound :
    w.far ct β ≤ corr G N β (2*w.b) - second β p.L (w.common ct β) +
        Real.sqrt (fourth β p.L (w.common ct β) * p.distance) := by
  rw [w.far_eq ct s cy]
  linarith only [p.long _ (w.common_wall ct β)]

theorem marked :
    dot β (p.S*w.twin ct β) (p.L*w.common ct β) = corr G N β (2*w.b) := by
  rw [p.pair _ _ (w.twin_wall ct β cy) (w.common_wall ct β),symmetry]
  exact w.dual ct cy β s

#print axioms Paths.distance_eq
#print axioms Paths.short
#print axioms Paths.long
#print axioms short_bound
#print axioms long_bound
#print axioms marked
end Shift
end ObliqueWilson.Time
