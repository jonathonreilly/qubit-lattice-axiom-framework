import WilsonSampleMean

/-!
A single small normalized moment with bounded preceding cost.
The shift of the tested window is chosen before the cutoff.
-/
noncomputable section
open StressCharge Filter YangMills.Wilson
namespace ObliqueWilson.Wave
open Fold
variable (c : ℕ → ℝ)

theorem bounded_prefix {m : ℕ} {B : ℝ} (init : c 0 ≤ B)
    (h : ∀ k < m, level c k ≤ B) : quotientAt c m ≤ B := by
  induction m with
  | zero => simpa [quotientAt,sampled,R] using init
  | succ m ih =>
    linarith only [ih (fun k hk => h k (by omega)),h m (by omega),sample_step c m]

theorem after_dip (nn : ∀ i, 0 ≤ c i) (anti : Antitone c) (m d : ℕ) :
    quotientAt c (m+d) ≤ quotientAt c m / R d + R d ^ 8 * level c m := by
  have p : 0 ≤ level c m := mul_nonneg (pow_nonneg (R_pos _).le _) (nn _)
  induction d with
  | zero => simpa [R] using (le_add_of_nonneg_right p (a := quotientAt c m))
  | succ d ih =>
    have a : level c (m+d) ≤ R d ^ 8 * level c m := by
      have k := anti (show 4^m ≤ 4^(m+d) from Nat.pow_le_pow_right (by decide) (by omega))
      rw [level,level,show R (m+d) = R m * R d from pow_add _ _ _,mul_pow]
      rw [← mul_assoc,mul_comm (R d ^ 8)]
      exact mul_le_mul_of_nonneg_left k (by have := R_pos m; have := R_pos d; positivity)
    have q := mul_nonneg (pow_nonneg (R_pos d).le 8) p
    rw [← Nat.add_assoc,R_succ,show quotientAt c m / (2 * R d) = quotientAt c m / R d / 2 by ring]
    linarith only [ih,a,q,sample_step c (m+d)]

theorem choose_delay (B : ℝ) {ε : ℝ} (ep : 0 < ε) :
    ∃ d : ℕ, ∃ δ : ℝ, 0 < δ ∧ B / R d + R d ^ 8 * δ ≤ ε := by
  obtain ⟨d,h⟩ := pow_unbounded_of_one_lt (2*B/ε) (by norm_num : (1:ℝ) < 2)
  have p := R_pos d
  have a : B / R d ≤ ε / 2 := by
    apply (div_le_iff₀ p).mpr
    change 2*B/ε < R d at h
    linarith only [(div_lt_iff₀ ep).mp h]
  refine ⟨d,ε / (2*R d^8),by positivity,?_⟩
  rw [show R d ^ 8 * (ε / (2 * R d ^ 8)) = ε/2 by field_simp]
  linarith only [a]

theorem shift_bound (nn : ∀ i, 0 ≤ c i) (anti : Antitone c) {m d : ℕ} {ε B δ v : ℝ}
    (vp : 0 ≤ v) (delay : B / R d + R d ^ 8 * δ ≤ ε)
    (cost : quotientAt c m ≤ B*v) (dip : level c m ≤ δ*v) :
    quotientAt c (m+d) ≤ ε*v := by
  refine (after_dip c nn anti m d).trans ?_
  apply le_trans (add_le_add (div_le_div_of_nonneg_right cost (R_pos d).le)
    (mul_le_mul_of_nonneg_left dip (pow_nonneg (R_pos d).le _)))
  apply le_trans _ (mul_le_mul_of_nonneg_right delay vp)
  exact le_of_eq (by ring)

variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) {ι : Type*} (u : ι → Cutoff) (l : Filter ι)

/-- Room at any fixed radius eventually holds on the refining family. -/
theorem samples_of_dips (space : ∀ m, ∀ᶠ i in l, ∀ k < m, room (u i) k)
    (B : ℝ) (dips : ∀ δ : ℝ, 0 < δ → ∃ᶠ m in atTop, ∃ᶠ i in l,
      quotientAt (sequenceAt ct (u i)) m ≤ B * |bare G u 1 (index 0) i| ∧
      level (sequenceAt ct (u i)) m ≤ δ * |bare G u 1 (index 0) i|) :
    sampleTest ct u l := by
  intro ε ep
  obtain ⟨d,δ,dp,hs⟩ := choose_delay B ep
  rw [frequently_atTop]
  intro N
  obtain ⟨m,h,large⟩ := ((dips δ dp).and_eventually (eventually_ge_atTop N)).exists
  refine ⟨m+d,by omega,(h.and_eventually (space (m+d))).mono ?_⟩
  rintro i ⟨⟨cost,small⟩,ok⟩
  have a := shift_bound _ (sequenceAt_nn ct _) (sequenceAt_anti ct _) (abs_nonneg _) hs cost small
  refine ⟨ok,((div_le_iff₀ (R_pos (m+d))).mp a).trans ?_⟩
  exact le_of_eq (by ring)

theorem gap_of_dips {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
    {A : Axis} {D : ℕ} (P : Rotation A D) (hd : 6 ≤ D)
    (curl : ∀ t, 0 < t → A.signal t = (p.u t).H) (matchPair : Bridge.matchOne p l G u)
    (space : ∀ m, ∀ᶠ i in l, ∀ k < m, room (u i) k)
    (B : ℝ) (dips : ∀ δ : ℝ, 0 < δ → ∃ᶠ m in atTop, ∃ᶠ i in l,
      quotientAt (sequenceAt ct (u i)) m ≤ B * |bare G u 1 (index 0) i| ∧
      level (sequenceAt ct (u i)) m ≤ δ * |bare G u 1 (index 0) i|) :
    Gap A :=
  gap_of_samples ct u p l P hd curl matchPair (samples_of_dips ct u l space B dips)

#print axioms bounded_prefix
#print axioms after_dip
#print axioms samples_of_dips
#print axioms gap_of_dips
end ObliqueWilson.Wave
