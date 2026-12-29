import WilsonBox
import WilsonScale

/-!
A single physical offset at dyadic dilations. The finite-volume
test is homogeneous. Matching, the charge comparison, the common
curl and smallness of the Wilson sums all remain hypotheses.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter Topology FaceRay StressCharge
namespace ObliqueWilson.Bridge
open Fold

variable {ι α : Type*} [MeasurableSpace α] (p : Data α)
  (l : Filter ι) (G : GaugeModel) (u : ι → Cutoff)

def matchOne : Prop :=
  ∃ w : ι → ℝ, ∀ k, Tendsto (fun i => w i ^ 2 * bare G u 1 (index k) i)
    l (𝓝 (Offset.corr p Offset.unit 1 (R (k+7))))

theorem of_common (matching : Offset.Common p l (bare G u 1) (bare G u 2)) :
    matchOne p l G u := by
  obtain ⟨w,h⟩ := matching
  refine ⟨w,fun k => ?_⟩
  have a : 2 < index k := lt_of_lt_of_le (show 2 < (2:ℕ)^7 by decide)
    (pow_le_pow_right₀ (by decide) (by omega))
  have e : (index k : ℝ) = R (k+7) := by simp [index,R]
  rw [← e]
  exact (h _ a).1

def raw (n : ℕ) (i : ι) :=
  ∑ k ∈ range n, R (k+1) * (R (k+7)^8 * (-bare G u 1 (index k) i))

/-- Both sides have the same renormalization. No assumption that
the reference pair has a nonzero limit. -/
def test : Prop := ∀ ε : ℝ, 0 < ε → ∃ᶠ n : ℕ in atTop, ∃ᶠ i in l,
  raw G u n i ≤ ε * R n * |bare G u 1 (index 0) i|

theorem lift (matchPair : matchOne p l G u) (bound : test l G u) :
    ∀ ε : ℝ, 0 < ε → ∃ᶠ n : ℕ in atTop, Scale.window p n ≤ ε * R n := by
  obtain ⟨w,h⟩ := matchPair
  intro ε ep
  let b := |Offset.corr p Offset.unit 1 (R (0+7))|
  have bp : 0 ≤ b := abs_nonneg _
  let δ := ε/(b+1)
  have dp : 0 < δ := by unfold δ; positivity
  refine (bound δ dp).mono ?_
  intro n hits
  have lim : Tendsto (fun i => w i ^ 2 * raw G u n i) l (𝓝 (Scale.window p n)) := by
    unfold Scale.window Scale.sample
    apply (tendsto_finsetSum _ (fun k _ =>
      (((h k).neg.const_mul (R (k+7)^8)).const_mul (R (k+1))))).congr'
    filter_upwards with i
    rw [raw,mul_sum]
    exact sum_congr rfl fun k _ => by ring
  have ref : Tendsto (fun i => δ * R n * |w i ^ 2 * bare G u 1 (index 0) i|)
      l (𝓝 (δ * R n * b)) := (h 0).abs.const_mul _
  have a : δ * (b+1) = ε := div_mul_cancel₀ _ (by positivity)
  have z : δ * R n * b ≤ ε * R n := by
    linarith only [congrArg (· * R n) a,mul_pos dp (R_pos n)]
  refine le_trans ?_ z
  by_contra! bad
  apply hits
  filter_upwards [ref.eventually_lt lim bad] with i hi small
  rw [abs_mul, abs_of_nonneg (sq_nonneg _)] at hi
  exact (not_lt_of_ge (mul_le_mul_of_nonneg_left small (sq_nonneg (w i)))) (by
    rw [show w i ^ 2 * (δ * R n * |bare G u 1 (index 0) i|) =
      δ * R n * (w i ^ 2 * |bare G u 1 (index 0) i|) by ring]
    exact hi)

def upper (c : Cutoff) (n : ℕ) :=
  ∑ k ∈ range n, R (k+1) * (R (k+7)^8 * envelope c G k)

def boxTest : Prop := ∀ ε : ℝ, 0 < ε → ∃ᶠ n : ℕ in atTop, ∃ᶠ i in l,
  (∀ k < n, room (u i) k) ∧ upper G (u i) n ≤ ε * R n * |bare G u 1 (index 0) i|

variable [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (symm : SymmTrace G)

include ct symm in
theorem of_boxes (h : boxTest l G u) : test l G u := by
  intro ε ep
  refine (h ε ep).mono fun n hits => hits.mono ?_
  rintro i ⟨ok,small⟩
  refine le_trans ?_ small
  apply sum_le_sum
  intro k hk
  exact mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left
    ((neg_le_abs _).trans (box_pair _ ct symm k (ok k (mem_range.mp hk))))
    (pow_nonneg (R_pos _).le _)) (R_pos _).le

variable {A : Axis} {D : ℕ} (P : Rotation A D)
  (hd : 6 ≤ D) (curl : ∀ v, 0 < v → A.signal v = (p.u v).H)

omit [SecondCountableTopology G.Carrier] in
include P hd curl in
theorem gap (matchPair : matchOne p l G u) (bound : test l G u) : Gap A :=
  Scale.sparse p P curl hd (lift p l G u matchPair bound)

include P hd curl ct symm in
theorem gap_of_boxes (matchPair : matchOne p l G u) (bound : boxTest l G u) : Gap A :=
  gap p l G u P hd curl matchPair (of_boxes l G u ct symm bound)

#print axioms of_common
#print axioms lift
#print axioms gap
#print axioms gap_of_boxes
end ObliqueWilson.Bridge
