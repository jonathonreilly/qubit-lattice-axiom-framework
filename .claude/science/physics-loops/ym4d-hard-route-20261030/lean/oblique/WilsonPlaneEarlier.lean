import WilsonPlaneEnvelope
import WilsonPlaneShortfall

/-! Price each previous dyadic point individually. The allowed
price is the same as for the initial envelope. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Curvature
open Fold Wave ObliqueWilson.Time.Dyadic
open StressCharge Wave.Band.Transverse

variable {A : Axis} {d : ℕ} (P : Rotation A d) (hd : 6 ≤ d)
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)

def earlier (m r : ℕ) (z : ℕ → ℝ) :=
  W P 8 ≤ 4^m * (4^r * floorW P) ∧
    ∀ k < m, factor 8 * 1024^k * z k ≤ 4^m * (4^r * floorW P)

include hd curl in
theorem history {m r : ℕ} (b : earlier P m r (Z p)) :
    W P (8+m) ≤ 4^r * floorW P := by
  by_contra! h
  obtain ⟨k,hk,v⟩ := scale_hit P hd 8 m b.1 (mul_lt_mul_of_pos_left h (by positivity))
  have a := v.trans_le (transverse_read p curl 8 k)
  rw [Nat.add_comm 8 k] at a
  exact (not_le_of_gt a) (b.2 k hk)

include curl in
theorem current_reading (m : ℕ) :
    4096 * StressCharge.reading A (8+m) ≤ factor 8 * (256^m * Z p m) := by
  have h := transverse_read p curl 8 m
  apply le_of_mul_le_mul_left _ (by positivity : (0:ℝ) < 4^m)
  unfold Z
  rw [Nat.add_comm m 8]
  rw [show (1024:ℝ)^m = 4^m * 256^m by rw [← mul_pow]; norm_num] at h
  linarith only [h]

def scaledPair (G : GaugeModel) (c : Cutoff) (w : ℝ) (k : ℕ) :=
  w^2 * pair G c.beta (location c k)

def listTest {G : GaugeModel} [SecondCountableTopology G.Carrier]
    (ct : Continuous G.normalizedRealTrace) (c : Cutoff) (w : ℝ) (m r : ℕ) :=
  room c (m+1) ∧ earlier P m r (scaledPair G c w) ∧
    1024^r * (factor 8 * (w^2 * shortfall c ct m)) ≤ floorW P

#print axioms history
#print axioms current_reading
end ObliqueWilson.Time.Curvature
