import WilsonClock

/-!
The rate here uses only the initial source against the first
multiplier. Existence of affordable multipliers on the common
trajectory is open.
-/
noncomputable section
open YangMills.Wilson MeasureTheory StressCharge Filter Finset
namespace ObliqueWilson.Wave
open Fold Orbit
variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (symm : SymmTrace G)

def affordable (c : Cutoff) (m : ℕ) (r : ℝ) : Prop :=
  letI := probability (N := periodN c) G ct c.beta
  let d := box (periodN c)
  let b := c.L^c.K
  ∃ K z, Grid K b ∧ clock d ct c.beta symm K b (4^m) z ∧
    weightedPower d ct c.beta b (z 0) 0 ≤ r

theorem bill_of_clock (c : Cutoff) (m : ℕ) {r : ℝ} (a : affordable ct symm c m r) :
    bill ct c m ≤ 16 * r := by
  let := probability (N := periodN c) G ct c.beta
  obtain ⟨_,_,h,ok,small⟩ := a
  exact (clock_bound (box (periodN c)) ct c.beta h symm ok).trans
    (mul_le_mul_of_nonneg_left small (by norm_num))

theorem gap_of_clock {ι α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
    (l : Filter ι) (u : ι → Cutoff) {A : Axis} {D : ℕ} (P : Rotation A D)
    (hd : 6 ≤ D) (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
    (matchPair : Bridge.matchOne p l G u)
    (rate : ∀ ε : ℝ, 0 < ε → ∃ᶠ m : ℕ in atTop, ∃ᶠ i in l,
      (∀ k < m, room (u i) k) ∧
        affordable ct symm (u i) m (ε * m * |bare G u 1 (index 0) i|)) :
    Gap A := by
  apply gap_of_sweeps ct p l u P hd curl matchPair
  intro ε ep
  refine (rate (ε/16) (by positivity)).mono fun m hm => hm.mono ?_
  rintro i ⟨ok,a⟩
  exact ⟨ok,(bill_of_clock ct symm (u i) m a).trans (le_of_eq (by ring))⟩

#print axioms bill_of_clock
#print axioms gap_of_clock
end ObliqueWilson.Wave
