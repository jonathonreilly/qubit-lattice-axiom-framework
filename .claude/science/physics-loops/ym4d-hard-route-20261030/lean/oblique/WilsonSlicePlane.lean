import WilsonSliceMarkov

/-!
Adding a distant plane to a block. The information gain for
the omitted arc equals the gain for the one plane at its end.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time.Information
open Fold Wave

variable {N : ℕ} [NeZero N] (L : Slab N)

def withPlane (y : ℕ) := times N fun i => (L.a ≤ i ∧ i ≤ y) ∨ L.b = i
def past (y : ℕ) := times N fun i => i ≤ y ∨ L.b ≤ i

theorem separation {y : ℕ} (lo : L.a ≤ y) (hi : y < L.b) :
    Sides L.depth (withPlane L y) (past L y) := by
  constructor
  · intro x hx
    have e := (L.in_around x).mp (by simpa [Slab.around,Region.has] using hx)
    rw [past,at_time]
    omega
  · intro x hx
    have e := (L.exterior x).mp hx
    rw [past,withPlane,at_time,at_time]
    omega
  · intro x hx
    have e := (L.in_around x).mp (by simpa [Slab.around,Region.has] using hx)
    rw [withPlane,at_time,Slab.wall]
    omega

variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)

def planeInfo (y : ℕ) := (withPlane L y).entropy ct β - J ct β N (y-L.a+1) -
  (J ct β N 1 - J ct β N 0)

theorem planeInfo_nn {y : ℕ} (lo : L.a ≤ y) (hi : y < L.b) : 0 ≤ planeInfo L ct β y := by
  have := L.right
  let m : Diagram N :=
    { E := block N 0 0
      D := block N L.a (y-L.a+1)
      A := block N L.b 1
      B := withPlane L y
      ed := by intro x h; rw [in_block] at h; omega
      ea := by intro x h; rw [in_block] at h; omega
      ab := by intro x h; rw [in_block] at h; rw [withPlane,at_time]; omega
      db := by intro x h; rw [in_block] at h; rw [withPlane,at_time]; omega
      meet := by intro x h k; rw [in_block] at h k; omega }
  have h := m.nonneg ct β
  rw [Diagram.info,linear ct β L.a (y-L.a+1) (by omega) (by omega) (fun x => in_block x _ _),
    linear ct β L.b 1 (by omega) (by omega) (fun x => in_block x _ _)] at h
  exact h

theorem past_eq {y : ℕ} (hi : y < L.b) :
    (past L y).entropy ct β = J ct β N (N-L.b+y+1) :=
  wrapped ct β L.b y (by have := L.right; omega) hi (fun x => at_time _ x)

theorem gain {x y : ℕ} (lo : L.a ≤ x) (le : x ≤ y) (hi : y < L.b) :
    J ct β N (N-L.b+y+1) - J ct β N (N-L.b+x+1) -
        (J ct β N (y-L.a+1) - J ct β N (x-L.a+1)) =
      planeInfo L ct β y - planeInfo L ct β x := by
  have e := (separation L lo (le.trans_lt hi)).equal ct β (separation L (lo.trans le) hi)
  rw [past_eq L ct β (le.trans_lt hi),past_eq L ct β hi] at e
  unfold planeInfo
  linarith only [e]

#print axioms separation
#print axioms planeInfo_nn
#print axioms gain
end ObliqueWilson.Time.Information
