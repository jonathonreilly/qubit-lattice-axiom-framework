import WilsonCertificate
import WilsonSparse

/-!
The finite inequality for the isolated-distance theorem is equivalent
to a pointwise inequality with one-layer witnesses. There is no
evaluation of a partition function or an unknown field normalization
in the statement of the witness test.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Filter FaceRay StressCharge
namespace ObliqueWilson.Bridge
open Fold
variable {ι α : Type*} [MeasurableSpace α] (l : Filter ι)
  (G : GaugeModel) (u : ι → Cutoff) (b : ℕ)

def observable (c : Cutoff) (k : ℕ) (ε a : ℝ) (U : Field G (periodN c)) :=
  factor b k * (mark G 0 U * mark G (site c 1 (index k)) U) +
    (ε * a) * (mark G 0 U * mark G (site c 1 (index 0)) U)

def witness (c : Cutoff) (k : ℕ) (ε : ℝ) : Prop :=
  ∃ a : ℝ, (a = 1 ∨ a = -1) ∧
    ∃ H : Trial (box (periodN c)) G (beyond (box (periodN c))),
      ∀ U, H.sumAt U ≤ weight c.beta U * observable G b c k ε a U

def pointTest : Prop := ∀ ε : ℝ, 0 < ε → ∃ᶠ k : ℕ in atTop, ∃ᶠ i in l, witness G b (u i) k ε

variable [SecondCountableTopology G.Carrier] (ct : Continuous G.normalizedRealTrace)
include ct

theorem check_point (c : Cutoff) (k : ℕ) {ε : ℝ} (ep : 0 < ε) :
    witness G b c k ε ↔
      factor b k * (-pair G c.beta (site c 1 (index k))) ≤ ε * |pair G c.beta (site c 1 (index 0))| := by
  let y := fun j => site c 1 (index j)
  let f := fun j (U : Field G (periodN c)) => mark G 0 U * mark G (y j) U
  have cf (j : ℕ) : Continuous (f j) := (mark_cont ct 0).mul (mark_cont ct _)
  have : IsProbabilityMeasure (law G (periodN c) c.beta) := probability G ct c.beta
  have aux (a : ℝ) :
      (∃ H : Trial (box (periodN c)) G (beyond (box (periodN c))),
        ∀ U, H.sumAt U ≤ weight c.beta U * observable G b c k ε a U) ↔
      factor b k * (-pair G c.beta (y k)) ≤ ε * (a * pair G c.beta (y 0)) := by
    have h : Continuous (observable G b c k ε a) :=
      (continuous_const.mul (cf k)).add (continuous_const.mul (cf 0))
    rw [← certify _ ct c.beta h]
    have int (j : ℕ) (x : ℝ) : Integrable (fun U => x * f j U) (law G (periodN c) c.beta) :=
      (continuous_const.mul (cf j)).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
    change 0 ≤ (∫ U, factor b k * f k U + ε*a * f 0 U ∂law G (periodN c) c.beta) ↔ _
    rw [integral_add (int _ _) (int _ _),integral_const_mul,integral_const_mul]
    change 0 ≤ factor b k * pair G c.beta (y k) + ε*a * pair G c.beta (y 0) ↔ _
    constructor <;> intro <;> linarith
  constructor
  · rintro ⟨a,ha,H⟩
    refine (aux a |>.mp H).trans (mul_le_mul_of_nonneg_left ?_ ep.le)
    rcases ha with rfl|rfl
    · rw [one_mul]; exact le_abs_self _
    · rw [neg_one_mul]; exact neg_le_abs _
  · intro h
    rcases le_total 0 (pair G c.beta (y 0)) with t|t
    · refine ⟨1,Or.inl rfl,(aux _).mpr ?_⟩
      rw [one_mul,← abs_of_nonneg t]
      exact h
    · refine ⟨-1,Or.inr rfl,(aux _).mpr ?_⟩
      rw [neg_one_mul,← abs_of_nonpos t]
      exact h

theorem point_iff : pointTest l G u b ↔ oneTest l G u b := by
  constructor
  · intro h ε ep
    exact (h ε ep).mono fun k hk => hk.mono fun i hi => (check_point G b ct (u i) k ep).mp hi
  · intro h ε ep
    exact (h ε ep).mono fun k hk => hk.mono fun i hi => (check_point G b ct (u i) k ep).mpr hi

theorem gap_of_point (p : Data α) {A : Axis} {D : ℕ} (P : Rotation A D)
    (bp : 0 < b) (hd : 5*(b+1) < D)
    (curl : ∀ v, 0 < v → A.signal v = (p.u v).H)
    (matching : matchOne p l G u) (bound : pointTest l G u b) : Gap A :=
  isolated p l G u b P bp hd curl matching ((point_iff l G u b ct).mp bound)

#print axioms check_point
#print axioms point_iff
#print axioms gap_of_point
end ObliqueWilson.Bridge
