import WilsonBridge
import WilsonIsolated

/-!
Sparse alternatives. Each test compares just two finite-volume
numbers on the same lattice, at one selected distance and at one
fixed reference distance. No density of selected scales is assumed.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter Topology FaceRay StressCharge
namespace ObliqueWilson.Bridge
open Fold
variable {ι α : Type*} [MeasurableSpace α] (p : Data α)
  (l : Filter ι) (G : GaugeModel) (u : ι → Cutoff) (b : ℕ)

def factor (k : ℕ) := R ((k+7)/b)^10 * R (k+7)^8

theorem factor_pos (k : ℕ) : 0 < factor b k := mul_pos (pow_pos (R_pos _) _) (pow_pos (R_pos _) _)

def oneTest : Prop := ∀ ε : ℝ, 0 < ε → ∃ᶠ k : ℕ in atTop, ∃ᶠ i in l,
  factor b k * (-bare G u 1 (index k) i) ≤ ε * |bare G u 1 (index 0) i|

def oneBox : Prop := ∀ ε : ℝ, 0 < ε → ∃ᶠ k : ℕ in atTop, ∃ᶠ i in l,
  room (u i) k ∧ factor b k * envelope (u i) G k ≤ ε * |bare G u 1 (index 0) i|

theorem single (matching : matchOne p l G u) (bound : oneTest l G u b) :
    ∀ ε : ℝ, 0 < ε → ∃ᶠ j : ℕ in atTop, R (j/b)^10 * Scale.sample p j ≤ ε := by
  obtain ⟨w,h⟩ := matching
  intro ε ep
  let z := |Offset.corr p Offset.unit 1 (R (0+7))|
  have zp : 0 ≤ z := abs_nonneg _
  let δ := ε/(z+1)
  have dp : 0 < δ := by unfold δ; positivity
  rw [frequently_atTop]
  intro m
  obtain ⟨k,hits,hm⟩ := ((bound δ dp).and_eventually (eventually_ge_atTop m)).exists
  refine ⟨k+7,by omega,?_⟩
  have lim : Tendsto (fun i => w i^2 * (factor b k * (-bare G u 1 (index k) i)))
      l (𝓝 (R ((k+7)/b)^10 * Scale.sample p (k+7))) := by
    rw [Scale.sample,← mul_assoc]
    apply ((h k).neg.const_mul (factor b k)).congr'
    filter_upwards with i
    ring
  have ref : Tendsto (fun i => δ * |w i^2 * bare G u 1 (index 0) i|)
      l (𝓝 (δ * z)) := (h 0).abs.const_mul _
  have a : δ * (z+1) = ε := div_mul_cancel₀ _ (by positivity)
  refine le_trans ?_ (show δ*z ≤ ε by linarith only [a,dp])
  by_contra! bad
  apply hits
  filter_upwards [ref.eventually_lt lim bad] with i hi small
  rw [abs_mul, abs_of_nonneg (sq_nonneg _),mul_left_comm] at hi
  exact (not_lt_of_ge (mul_le_mul_of_nonneg_left small (sq_nonneg _))) hi

variable {A : Axis} {D : ℕ} (P : Rotation A D)
  (bp : 0 < b) (hd : 5*(b+1) < D) (curl : ∀ v, 0 < v → A.signal v = (p.u v).H)

include P bp hd curl in
theorem isolated (matching : matchOne p l G u) (bound : oneTest l G u b) : Gap A :=
  Scale.isolated p P curl b bp hd (single p l G u b matching bound)

variable [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (symm : SymmTrace G)

include ct symm in
theorem single_box (bound : oneBox l G u b) : oneTest l G u b := by
  intro ε ep
  refine (bound ε ep).mono fun k hits => hits.mono ?_
  rintro i ⟨ok,small⟩
  exact le_trans (mul_le_mul_of_nonneg_left
    ((neg_le_abs _).trans (box_pair _ ct symm k ok)) (factor_pos b k).le) small

include P bp hd curl ct symm in
theorem isolated_box (matching : matchOne p l G u) (bound : oneBox l G u b) : Gap A :=
  isolated p l G u b P bp hd curl matching (single_box l G u b ct symm bound)

#print axioms single
#print axioms isolated
#print axioms isolated_box
end ObliqueWilson.Bridge
