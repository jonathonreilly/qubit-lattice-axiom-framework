import WilsonProfile

/-!
A rate on the squared cut differences suffices for the earlier gap
test. The physical inputs, including the rate itself, are explicit.
-/
noncomputable section
open YangMills.Wilson MeasureTheory StressCharge Filter Finset
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace)

def allowance (c : Cutoff) (K : ℕ → Bool) (m : ℕ) :=
  letI := probability (N := periodN c) G ct c.beta
  fees (box (periodN c)) ct c.beta K (c.L^c.K) (4^m)

theorem bill_le (symm : SymmTrace G) (c : Cutoff) {K : ℕ → Bool} (h : Grid K (c.L^c.K)) (m : ℕ) :
    bill ct c m ≤ 16 * allowance ct c K m := by
  let := probability (N := periodN c) G ct c.beta
  exact weighted (box (periodN c)) ct c.beta h symm (4^m)

theorem gap_of_cuts (symm : SymmTrace G) {ι α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
    (l : Filter ι) (u : ι → Cutoff) {A : Axis} {D : ℕ} (P : Rotation A D)
    (hd : 6 ≤ D) (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
    (matchPair : Bridge.matchOne p l G u)
    (rate : ∀ ε : ℝ, 0 < ε → ∃ᶠ m : ℕ in atTop, ∃ᶠ i in l,
      (∀ k < m, room (u i) k) ∧ ∃ K, Grid K ((u i).L^(u i).K) ∧
        allowance ct (u i) K m ≤ ε * m * |bare G u 1 (index 0) i|) :
    Gap A := by
  apply gap_of_sweeps ct p l u P hd curl matchPair
  intro ε ep
  refine (rate (ε/16) (by positivity)).mono fun m hm => hm.mono ?_
  rintro i ⟨ok,K,h,small⟩
  exact ⟨ok, (bill_le ct symm (u i) h m).trans (by linarith only [small])⟩

#print axioms bill_le
#print axioms gap_of_cuts
end ObliqueWilson.Wave
