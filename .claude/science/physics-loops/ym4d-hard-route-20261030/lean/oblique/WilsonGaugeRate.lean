import WilsonGaugeProduct
import WilsonGaugeCriterion

/-!
The annulus ratio can vary with radius, cutoff and list length.
As an example the hypothesis accommodates logarithmic improvement
over the inverse eighth power, with no 1024-fold steps.
-/
noncomputable section
open MeasureTheory YangMills.Wilson StressCharge Filter Finset
namespace ObliqueWilson.Wave.Band.Transverse
open Fold
variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)

variable {A : Axis} {D : ℕ} (P : Rotation A D) (hd : 6 ≤ D)
  {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
  {ι : Type*} (u : ι → Cutoff) (l : Filter ι)
  (w : ι → ℝ) (space : ∀ k, ∀ᶠ i in l, room (u i) k) (matchAxis : matched p G u l w)

include P hd curl ct s cy space matchAxis in
theorem gap_of_product (j : ℕ)
    (h : ∃ᶠ m : ℕ in atTop, ∃ᶠ i in l, ∃ r : ℕ → ℝ,
      (∀ k < m, compares ct (u i) (j+k) (r k)) ∧
      factor (j+8) * (penalty r m * (w i^2 * power (u i) G j)) ≤ floorW P) : Gap A := by
  by_contra low
  obtain ⟨m,f,b⟩ := (h.and_eventually
    (product_floor P hd p curl ct u l w space matchAxis low j)).exists
  obtain ⟨i,⟨r,a,e⟩,t⟩ := (f.and_eventually b).exists
  exact not_lt.mpr e (t r fun k hk => ratio ct s cy (a k hk))

def slow (k : ℕ) : ℝ := (k+1:ℝ) / (256 * (k+2:ℝ))

theorem slow_large (k : ℕ) : 1/1024 < slow k := by
  rw [slow,lt_div_iff₀ (by positivity)]
  linarith [show (0:ℝ) ≤ k by positivity]

theorem slow_product (m : ℕ) : penalty slow m = 1/(m+1:ℝ) := by
  induction m with
  | zero => simp [penalty]
  | succ m ih =>
    have a : 1/4 ≤ 256*slow m := by linarith only [slow_large m]
    rw [penalty,prod_range_succ,← penalty,ih,max_eq_right a,slow,Nat.cast_succ]
    rw [show (m:ℝ)+1+1 = m+2 by ring]
    field_simp

#print axioms ratio
#print axioms gap_of_product
#print axioms slow_large
#print axioms slow_product
end ObliqueWilson.Wave.Band.Transverse
