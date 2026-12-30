import WilsonFrequentStep
import WilsonBandDensity

/-!
The probability threshold at fixed k is independent of the
cutoff. This costs a fourth moment bound at the first shell.
The count of exceptions uses a majorant with a moving floor.
-/
noncomputable section
open MeasureTheory YangMills.Wilson StressCharge Filter
namespace ObliqueWilson.Wave.Band
open Fold

def threshold (k : ℕ) : ℝ := (524288 * ((1024:ℝ)^(k+1))^2)⁻¹

theorem threshold_pos (k : ℕ) : 0 < threshold k := by unfold threshold; positivity

theorem floor_le {x F H : ℝ} {k : ℕ} (hp : 0 ≤ H) (base : F ≤ H^2)
    (low : x^2 ≤ 524288 * threshold k * F) : x ≤ H/1024^(k+1) := by
  have h := low.trans (mul_le_mul_of_nonneg_left base
    (mul_nonneg (by norm_num) (threshold_pos k).le))
  have eq : 524288 * threshold k * H^2 = (H/1024^(k+1))^2 := by
    rw [threshold]
    field_simp
  rw [eq] at h
  exact le_of_sq_le_sq h (by positivity)

variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (c : Cutoff)

def firstFourth : ℝ :=
  letI := probability (N := periodN c) G ct c.beta
  Orbit.fourth c.beta (probe (box (periodN c)) ct c.beta (shell c 0))

theorem first_bound : power c G 0 ^ 2 ≤ firstFourth ct c := by
  let := probability (N := periodN c) G ct c.beta
  let μ := law G (periodN c) c.beta
  let f := probe (box (periodN c)) ct c.beta (shell c 0)
  have a : test μ 1 (f*f) = power c G 0 := by
    change (∫ U, f U * f U * (1:ℝ) ∂μ) = ∫ U, f U ^ 2 ∂μ
    simp only [sq,mul_one]
  have b : test μ 1 1 = 1 := by
    change (∫ _U, (1:ℝ)*1 ∂law G (periodN c) c.beta) = 1
    simp
  rw [← a]
  exact (Orbit.cs c.beta 1 (f*f)).trans (by rw [b,one_mul]; exact le_rfl)

def covered (G : GaugeModel) (k : ℕ) : Prop :=
  ∃ (r : ℕ → ℕ) (j : ℕ), StrictMono r ∧ r 0 = shell c k ∧
    r (2*2^j) ≤ shell c (k+1) ∧ 128 ≤ R j ∧
    frequent (box (periodN c)) c.beta G r j (threshold k)

include s in
theorem covered_step {H : ℝ} (hp : 0 ≤ H) (base : firstFourth ct c ≤ H^2)
    {k : ℕ} (ok : covered c G k) :
    power c G (k+1) ≤ power c G k / 1024 ∨ power c G (k+1) ≤ H/1024^(k+1) := by
  let := probability (N := periodN c) G ct c.beta
  obtain ⟨r,j,inc,e,h,p,b⟩ := ok
  have a : shell c 0 ≤ r 0 := by rw [e]; exact (growing c).monotone (Nat.zero_le k)
  have d := frequent_step _ ct _ s inc ((start c).trans_le a) h a (threshold_pos k) p b
  rw [e] at d
  exact d.imp id (floor_le hp base)

include s in
theorem majorant {H : ℝ} (hp : 0 ≤ H) (base : firstFourth ct c ≤ H^2) :
    ∃ x : ℕ → ℝ, power c G ≤ x ∧ x 0 ≤ H ∧ Antitone x ∧
      ∀ k, covered c G k → x (k+1) ≤ x k / 1024 := by
  refine ⟨fun k => max (power c G k) (H/1024^k),fun _ => le_max_left _ _,?_,?_,?_⟩
  · simpa using (le_of_sq_le_sq ((first_bound ct c).trans base) hp)
  · intro i j ij
    exact max_le_max (power_anti ct c ij)
      (div_le_div_of_nonneg_left hp (by positivity) (pow_le_pow_right₀ (by norm_num) ij))
  · intro k ok
    have a : power c G k / 1024 ≤ max (power c G k) (H/1024^k) / 1024 :=
      div_le_div_of_nonneg_right (le_max_left _ _) (by norm_num)
    have b : H/1024^(k+1) ≤ max (power c G k) (H/1024^k) / 1024 := by
      rw [pow_succ,← div_div]
      exact div_le_div_of_nonneg_right (le_max_right _ _) (by norm_num)
    refine max_le ?_ b
    exact (covered_step ct s c hp base ok).elim (fun h => h.trans a) (fun h => h.trans b)

variable {ι : Type*} (u : ι → Cutoff) (l : Filter ι)
  (space : ∀ k, ∀ᶠ i in l, room (u i) k)
  (C : ℝ) (base : ∀ᶠ i in l, firstFourth ct (u i) ≤ (C * |bare G u 1 (index 0) i|)^2)

include s space base in
theorem gap_of_frequent {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
    {A : Axis} {D : ℕ} (P : Rotation A D) (hd : 6 ≤ D)
    (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
    (matchPair : Bridge.matchOne p l G u)
    (good : ∀ L : ℕ, ∃ᶠ m in atTop, ∃ᶠ i in l,
      10 * failures (covered (u i) G) m + L ≤ m) : Gap A := by
  apply gap ct s u l p P hd curl matchPair
  apply (tests ct s u l).mpr
  refine test_of_majorant u l space |C| G (fun i => covered (u i) G) ?_ good
  filter_upwards [base] with i h
  refine majorant ct s (u i) (mul_nonneg (abs_nonneg C) (abs_nonneg _)) ?_
  simpa only [mul_pow,sq_abs] using h

#print axioms floor_le
#print axioms first_bound
#print axioms covered_step
#print axioms majorant
#print axioms gap_of_frequent
end ObliqueWilson.Wave.Band
