import WilsonDoubling

/-!
The rate hypothesis uses only positive conditional updates of
products and one source square at time zero. No estimate uniform
in cutoff for these products is supplied.
-/
noncomputable section
open YangMills.Wilson MeasureTheory StressCharge Filter Finset
namespace ObliqueWilson.Wave
open Fold Orbit
variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (symm : SymmTrace G)

def pathCost (c : Cutoff) (K : ℕ → Bool) (m : ℕ) :=
  letI := probability (N := periodN c) G ct c.beta
  blockCost (box (periodN c)) ct c.beta symm K (c.L^c.K) m

theorem bill_path (c : Cutoff) {K : ℕ → Bool} (h : Grid K (c.L^c.K)) (m : ℕ) :
    bill ct c m ≤ pathCost ct symm c K m := by
  let := probability (N := periodN c) G ct c.beta
  exact doubling (box (periodN c)) ct c.beta symm h m

theorem gap_of_blocks {ι α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
    (l : Filter ι) (u : ι → Cutoff) {A : Axis} {D : ℕ} (P : Rotation A D)
    (hd : 6 ≤ D) (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
    (matchPair : Bridge.matchOne p l G u)
    (rate : ∀ ε : ℝ, 0 < ε → ∃ᶠ m : ℕ in atTop, ∃ᶠ i in l,
      (∀ k < m, room (u i) k) ∧ ∃ K, Grid K ((u i).L^(u i).K) ∧
        pathCost ct symm (u i) K m ≤ ε * m * |bare G u 1 (index 0) i|) :
    Gap A := by
  apply gap_of_sweeps ct p l u P hd curl matchPair
  intro ε ep
  refine (rate ε ep).mono fun m hm => hm.mono ?_
  rintro i ⟨ok,K,h,small⟩
  exact ⟨ok,(bill_path ct symm (u i) h m).trans small⟩

#print axioms bill_path
#print axioms gap_of_blocks
end ObliqueWilson.Wave
