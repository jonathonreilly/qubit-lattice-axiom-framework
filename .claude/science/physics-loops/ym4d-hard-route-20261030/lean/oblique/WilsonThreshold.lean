import WilsonCapped

/-!
A sufficient criterion in terms of the fraction of a squared
iterate carried by configurations above a cut threshold.
-/
noncomputable section
open YangMills.Wilson MeasureTheory StressCharge Filter Finset
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace)

def threshold (c : Cutoff) (K : ℕ → Bool) (m : ℕ) :=
  letI := probability (N := periodN c) G ct c.beta
  capped (box (periodN c)) ct c.beta K (c.L^c.K) (4^m)

theorem threshold_compare (symm : SymmTrace G) (c : Cutoff)
    {K : ℕ → Bool} (h : Grid K (c.L^c.K)) (m : ℕ) :
    bill ct c m ≤ 16 * threshold ct c K m ∧ threshold ct c K m ≤ 337 * bill ct c m := by
  let := probability (N := periodN c) G ct c.beta
  exact ⟨capped_lower (box (periodN c)) ct c.beta K _ h symm _,
    capped_upper (box (periodN c)) ct c.beta K _ h.pos (pow_pos (by norm_num : 0 < 4) m)⟩

theorem gap_of_threshold (symm : SymmTrace G) {ι α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
    (l : Filter ι) (u : ι → Cutoff) {A : Axis} {D : ℕ} (P : Rotation A D)
    (hd : 6 ≤ D) (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
    (matchPair : Bridge.matchOne p l G u)
    (rate : ∀ ε : ℝ, 0 < ε → ∃ᶠ m : ℕ in atTop, ∃ᶠ i in l,
      (∀ k < m, room (u i) k) ∧ ∃ K, Grid K ((u i).L^(u i).K) ∧
        threshold ct (u i) K m ≤ ε * m * |bare G u 1 (index 0) i|) :
    Gap A := by
  apply gap_of_sweeps ct p l u P hd curl matchPair
  intro ε ep
  refine (rate (ε/16) (by positivity)).mono fun m hm => hm.mono ?_
  rintro i ⟨ok,K,h,small⟩
  exact ⟨ok, (threshold_compare ct symm (u i) h m).1.trans (by linarith only [small])⟩

#print axioms threshold_compare
#print axioms gap_of_threshold
end ObliqueWilson.Wave
