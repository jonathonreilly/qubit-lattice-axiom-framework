import WilsonAggregate

/-!
The right side of staticCost uses just the starting prediction, the
marginal exchange responses and a single even-wall conditioning.
Smallness along the physical sequence remains a hypothesis.
-/
noncomputable section
open YangMills.Wilson MeasureTheory StressCharge Filter Finset
namespace ObliqueWilson.Wave
open Fold Orbit
variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (symm : SymmTrace G)

def staticCost (c : Cutoff) (K : ℕ → Bool) (m : ℕ) :=
  letI := probability (N := periodN c) G ct c.beta
  let d := box (periodN c)
  let b := c.L^c.K
  fourth c.beta (source d ct c.beta b) * (1 + aggregate d ct c.beta symm K b (4^m))

theorem bill_sq (c : Cutoff) {K : ℕ → Bool} (h : Grid K (c.L^c.K)) (m : ℕ) :
    bill ct c m ^ 2 ≤ 2048^2 * staticCost ct symm c K m := by
  let := probability (N := periodN c) G ct c.beta
  unfold staticCost
  dsimp only
  rw [← mul_assoc]
  exact joint_bound (box (periodN c)) ct c.beta h symm _

theorem gap_of_static {ι α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
    (l : Filter ι) (u : ι → Cutoff) {A : Axis} {D : ℕ} (P : Rotation A D)
    (hd : 6 ≤ D) (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
    (matchPair : Bridge.matchOne p l G u)
    (rate : ∀ ε : ℝ, 0 < ε → ∃ᶠ m : ℕ in atTop, ∃ᶠ i in l,
      (∀ k < m, room (u i) k) ∧ ∃ K, Grid K ((u i).L^(u i).K) ∧
        staticCost ct symm (u i) K m ≤ (ε * m * |bare G u 1 (index 0) i|)^2) :
    Gap A := by
  apply gap_of_sweeps ct p l u P hd curl matchPair
  intro ε ep
  refine (rate (ε/2048) (by positivity)).mono fun m hm => hm.mono ?_
  rintro i ⟨ok,K,h,small⟩
  refine ⟨ok,le_of_sq_le_sq ?_ (by positivity)⟩
  refine (bill_sq ct symm (u i) h m).trans ?_
  refine (mul_le_mul_of_nonneg_left small (sq_nonneg (2048:ℝ))).trans ?_
  exact le_of_eq (by ring)

#print axioms bill_sq
#print axioms gap_of_static
end ObliqueWilson.Wave
