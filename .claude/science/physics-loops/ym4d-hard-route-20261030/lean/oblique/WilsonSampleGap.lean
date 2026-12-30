import WilsonSixBound

/-!
A sufficient condition using one positive Wilson correlation at
each dyadic radius, evaluated at the square of that radius in
wall units. The charge estimates, continuum identification and
smallness requirement remain hypotheses.
-/
noncomputable section
open MeasureTheory YangMills.Wilson StressCharge Filter Finset
namespace ObliqueWilson.Wave
open Fold

variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (c : Cutoff)

def sequenceAt (j : ℕ) :=
  letI := probability (N := periodN c) G ct c.beta
  corr (box (periodN c)) ct c.beta (c.L^c.K) j

theorem sequenceAt_nn (j) : 0 ≤ sequenceAt ct c j := by
  let := probability (N := periodN c) G ct c.beta
  exact corr_nn _ _ _ _ (pow_pos (NeZero.pos _) _) j

theorem sequenceAt_anti : Antitone (sequenceAt ct c) := by
  let := probability (N := periodN c) G ct c.beta
  exact corr_anti _ _ _ _ (pow_pos (NeZero.pos _) _)

def sampleFactor := 300 * R 7^8 * 1024
theorem sampleFactor_pos : 0 < sampleFactor := by unfold sampleFactor; have := R_pos 7; positivity

theorem sample_pair (k : ℕ) (ok : room c k) :
    R k ^ 12 * |pair G c.beta (site c 1 (index k))| ≤
      150 * sixth (sequenceAt ct c) (4^k) := by
  let := probability (N := periodN c) G ct c.beta
  let d := box (periodN c)
  let y := site c 1 (index k)
  let b := c.L^c.K
  have sep : 2 * shell c k ≤ radius (y 0) := separate c k ok
  have a := (start c).trans_le ((growing c).monotone (Nat.zero_le k))
  have far : (4+2*(6*2^k))*b ≤ shell c k := by
    rw [shell,index,Nat.mul_comm _ (2^(k+7)),pow_add]
    have t : 0 < (2:ℕ)^k := by positivity
    exact Nat.mul_le_mul_right b (by norm_num; omega)
  refine le_trans (mul_le_mul_of_nonneg_left ?_ (pow_nonneg (R_pos k).le 12))
    (six_power d ct c.beta (pow_pos (NeZero.pos _) _) k _ far)
  apply pair_bound y ct c.beta d a
  · exact (show shell c k + 2 ≤ radius (y 0) by omega).trans (component y 0)
  intro x hx
  have l : radius (x 0) ≤ shell c k := (component x 0).trans hx.le
  have t := radius_sub (x 0) ((-y+x) 0)
  rw [show x 0 - (-y+x) 0 = y 0 by simp only [Pi.add_apply,Pi.neg_apply]; abel] at t
  exact (show shell c k ≤ radius ((-y+x) 0) by omega).trans (component _ _)

variable {ι : Type*} (u : ι → Cutoff)

theorem sample_raw (i : ι) (m : ℕ) (ok : ∀ k < m, room (u i) k) :
    Bridge.raw G u m i ≤ sampleFactor * sampled (sequenceAt ct (u i)) m := by
  let a := sequenceAt ct (u i)
  have r := R_pos 7
  have h := mul_le_mul_of_nonneg_left
    (sixth_sum a (sequenceAt_nn ct _) (sequenceAt_anti ct _) m)
    (by positivity : 0 ≤ 300 * R 7^8)
  rw [← mul_assoc,mul_sum] at h
  refine le_trans ?_ h
  apply sum_le_sum
  intro k hk
  have z := R_pos k
  have b : R k ^ 12 * (-bare G u 1 (index k) i) ≤ 150 * sixth a (4^k) :=
    (mul_le_mul_of_nonneg_left (neg_le_abs _) (pow_nonneg z.le 12)).trans
      (sample_pair ct (u i) k (ok k (mem_range.mp hk)))
  rw [R_succ,show R (k+7) = R k * R 7 from pow_add _ _ _,
    ← mul_div_assoc,le_div_iff₀ (pow_pos z _)]
  linarith only [mul_le_mul_of_nonneg_left b (by positivity : 0 ≤ 2 * R 7^8)]

def sampleTest (l : Filter ι) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ᶠ m : ℕ in atTop, ∃ᶠ i in l,
    (∀ k < m, room (u i) k) ∧
      sampled (sequenceAt ct (u i)) m ≤ ε * R m * |bare G u 1 (index 0) i|

theorem gap_of_samples {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
    (l : Filter ι) {A : Axis} {D : ℕ} (P : Rotation A D)
    (hd : 6 ≤ D) (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
    (matchPair : Bridge.matchOne p l G u) (rate : sampleTest ct u l) : Gap A := by
  apply Bridge.gap p l G u P hd curl matchPair
  intro ε ep
  have fp := sampleFactor_pos
  refine (rate (ε/sampleFactor) (by positivity)).mono fun m hm => hm.mono ?_
  rintro i ⟨ok,h⟩
  refine (sample_raw ct u i m ok).trans ((mul_le_mul_of_nonneg_left h fp.le).trans ?_)
  rw [← mul_assoc,← mul_assoc,mul_div_cancel₀ _ fp.ne']

#print axioms sample_pair
#print axioms sample_raw
#print axioms gap_of_samples
end ObliqueWilson.Wave
