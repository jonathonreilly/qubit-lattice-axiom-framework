import StapleBits

/-! Binary comparison. If the middle plane can forecast an
endpoint event, the pins alone must be able to forecast it
within a fixed factor in mean absolute error. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Response Columns Shear
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}
namespace Binary

def err (x y : Field G N → ℝ) := ∫ U, |x U - y U| ∂law G N β

def flag (f : Obs G N) (i : ℕ) (U : Field G N) := bit (f U) i

def Compare (A B H : Region N) (K : ℝ) : Prop :=
  ∀ (x y : Obs G N), A.reads x → B.reads y → ∀ (i : ℕ) (ε : ℝ), 0 < ε →
    ∃ z : Obs G N, H.reads z ∧ err β (flag x i) z ≤ K * err β (flag x i) (flag y i) + ε

theorem bit_int (f : Obs G N) (i : ℕ) : Integrable (flag f i) (law G N β) := by
  have e : flag f i = {U | (i:ℝ)+1 ≤ f U}.indicator (fun _ => (1:ℝ)) := by
    funext U
    simp [flag,bit,Set.indicator]
  exact e.symm ▸ (integrable_const _).indicator (isClosed_le continuous_const f.continuous).measurableSet

def fits (x : Obs G N) (n : ℕ) := ∀ U, 0 ≤ x U ∧ x U ≤ n

theorem cost (x y : Obs G N) (n : ℕ) (a : fits x n) (b : fits y n) :
    (∑ i ∈ range n, err β (flag x i) (flag y i)) ≤ err β x y + 1 := by
  let μ := law G N β
  let F i (U : Field G N) := |flag x i U - flag y i U|
  have l (i) : Integrable (F i) μ := ((bit_int β x i).sub' (bit_int β y i)).abs
  have v := ((integrable μ x.continuous).sub' (integrable μ y.continuous)).abs
  have h := integral_mono (integrable_finsetSum (range n) fun i _ => l i)
    (v.add (integrable_const (1:ℝ)))
    (fun U => disagreement (a U).1 (a U).2 (b U).1 (b U).2)
  simp only [Pi.add_apply] at h
  rw [integral_finsetSum _ (fun i _ => l i),integral_add v (integrable_const _),
    integral_const,probReal_univ,one_smul] at h
  exact h

theorem total (x : Obs G N) (z : ℕ → Obs G N) (n : ℕ) (a : fits x n) :
    err β x (∑ i ∈ range n, z i : Obs G N) ≤ 1 + ∑ i ∈ range n, err β (flag x i) (z i) := by
  let μ := law G N β
  let F i (U : Field G N) := |flag x i U - z i U|
  have l (i) : Integrable (F i) μ :=
    ((bit_int β x i).sub' (integrable μ (z i).continuous)).abs
  have s := integrable_finsetSum (range n) fun i _ => l i
  let y := ∑ i ∈ range n, z i
  have h := integral_mono ((integrable μ x.continuous).sub' (integrable μ y.continuous)).abs
    ((integrable_const (1:ℝ)).add s) (fun U => by
      change |x U-y U| ≤ 1 + ∑ i ∈ range n, F i U
      rw [show y U = ∑ i ∈ range n, z i U from ContinuousMap.sum_apply _ _ _]
      exact predict (a U).1 (a U).2 (fun i => z i U))
  simp only [Pi.add_apply] at h
  rw [integral_add (integrable_const _) s,integral_const,probReal_univ,one_smul,
    integral_finsetSum _ (fun i _ => l i)] at h
  exact h

#print axioms cost
#print axioms total
end Binary
end ObliqueWilson.Time.Staple
