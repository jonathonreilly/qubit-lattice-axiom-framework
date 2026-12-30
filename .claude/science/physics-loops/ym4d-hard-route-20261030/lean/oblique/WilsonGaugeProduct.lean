import WilsonTransversePeak

/-!
A variable ratio at each physical step. The truncation at 1/1024
retains a possible earlier peak even when a later ratio vanishes.
No uniform starting bound is required separately.
-/
noncomputable section
open MeasureTheory YangMills.Wilson StressCharge Filter Finset
namespace ObliqueWilson.Wave.Band.Transverse
open Fold

def penalty (r : ℕ → ℝ) (m : ℕ) :=
  ∏ i ∈ range m, max (1/4) (256*r i)

theorem ratio_prefix (x r : ℕ → ℝ) (m : ℕ) (pos : ∀ i, 0 ≤ x i)
    (step : ∀ i < m, x (i+1) ≤ r i * x i)
    (k : ℕ) (hk : k ≤ m) :
    1024^k * x k ≤ 4^m * (penalty r m * x 0) := by
  induction m generalizing k with
  | zero =>
    have : k = 0 := by omega
    simp [this,penalty]
  | succ m ih =>
    have h := ih (fun i hi => step i (by omega))
    let d := max (1/4) (256*r m)
    have l : 1 ≤ 4*d := by linarith only [show 1/4 ≤ d from le_max_left _ _]
    have p : 1024*r m ≤ 4*d := by linarith only [show 256*r m ≤ d from le_max_right _ _]
    rw [show penalty r (m+1) = penalty r m * d from prod_range_succ _ _,pow_succ (4:ℝ),
      show 4^m * 4 * (penalty r m * d * x 0) = 4*d * (4^m * (penalty r m * x 0)) by ring]
    rcases hk.eq_or_lt with eq|lt
    · subst k
      calc
        _ ≤ 1024^m * 1024 * (r m * x m) := by
          rw [pow_succ]
          exact mul_le_mul_of_nonneg_left (step _ (by omega)) (by positivity)
        _ = 1024*r m * (1024^m * x m) := by ring
        _ ≤ _ := mul_le_mul p (h m le_rfl) (mul_nonneg (by positivity) (pos m)) (by linarith only [l])
    · have v := h k (by omega)
      exact v.trans (le_mul_of_one_le_left ((mul_nonneg (by positivity) (pos k)).trans v) l)

variable {A : Axis} {D : ℕ} (P : Rotation A D) (hd : 6 ≤ D)
  {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
  {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) {ι : Type*} (u : ι → Cutoff) (l : Filter ι)
  (w : ι → ℝ) (space : ∀ k, ∀ᶠ i in l, room (u i) k) (matchAxis : matched p G u l w)

include P hd curl ct space matchAxis in
theorem product_floor (low : ¬Gap A) (j : ℕ) :
    ∀ᶠ m : ℕ in atTop, ∀ᶠ i in l, ∀ r : ℕ → ℝ,
      (∀ k < m, power (u i) G (j+k+1) ≤ r k * power (u i) G (j+k)) →
      floorW P < factor (j+8) * (penalty r m * (w i^2 * power (u i) G j)) := by
  filter_upwards [peaks P hd p curl ct u l w space matchAxis low j] with m hit
  obtain ⟨k,hk,h⟩ := hit
  filter_upwards [h] with i b
  intro r step
  let x (n : ℕ) := w i^2 * power (u i) G (j+n)
  have t : ∀ n, 0 ≤ x n := fun n => mul_nonneg (sq_nonneg _) (power_nn _ _ _)
  have a : ∀ n < m, x (n+1) ≤ r n * x n := by
    intro n hn
    unfold x
    rw [← Nat.add_assoc,mul_left_comm (r n)]
    exact mul_le_mul_of_nonneg_left (step n hn) (sq_nonneg _)
  have z := b.trans_le (mul_le_mul_of_nonneg_left (ratio_prefix x r m t a k hk.le)
    (factor_pos _).le)
  rw [mul_left_comm (factor _)] at z
  exact lt_of_mul_lt_mul_left z (by positivity)

#print axioms ratio_prefix
#print axioms product_floor
end ObliqueWilson.Wave.Band.Transverse
