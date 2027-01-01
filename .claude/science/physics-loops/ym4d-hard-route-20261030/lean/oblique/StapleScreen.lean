import StapleFar
import WilsonPlaneNested

/-! Conditional independence with additional planes retained.
Fix the whole closed slab and any chosen collection of time
planes. Integrating a past test only requires the ends and pins. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Response Columns Shear
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}
namespace Strip
variable {s j : ℕ} {H : Finset ℕ} {q : ℝ}
open Split

def planes (N : ℕ) [NeZero N] (H : Finset ℕ) := times N (· ∈ H)
theorem has (x : Site N) (K : Finset ℕ) :
    (planes N K).has x ↔ (x 2).val ∈ K := at_time _ _

def fill (L : Slab N) (K : Finset ℕ) :=
  times N fun i => i ∈ K ∨ L.a ≤ i ∧ i ≤ L.b

theorem mem (L : Slab N) (K : Finset ℕ) (x : Site N) :
    (fill L K).has x ↔ (x 2).val ∈ K ∨ L.a ≤ (x 2).val ∧ (x 2).val ≤ L.b := at_time _ _

def edges (L : Slab N) (K : Finset ℕ) := planes N (insert L.a (insert L.b K))

theorem ends (L : Slab N) (K : Finset ℕ) (x : Site N) :
    (edges L K).has x ↔ (x 2).val = L.a ∨ (x 2).val = L.b ∨ (x 2).val ∈ K := by
  simp only [edges,has,Finset.mem_insert]

variable (L : Slab N) (K : Finset ℕ)

theorem past_formula (U : Field G N) :
    let A := fill L K
    A.given ct β f U =
    (∫ V, piece L.depth β false (A.join U V) * f (A.join U V) ∂base G N) /
      (∫ V, piece L.depth β false (A.join U V) ∂base G N) := by
  let A := fill L K
  have e (V : Field G N) :
      weight β (A.join U V) = piece L.depth β true U * piece L.depth β false (A.join U V) := by
    rw [← pieces L.depth]
    refine congrArg (fun z : ℝ => z * piece L.depth β false (A.join U V)) ?_
    apply localize
    intro x h
    have k : A.has x := (mem L K _).mpr (Or.inr ((L.exterior x).mp h))
    unfold Region.has at k
    simp only [Region.join,sew,k,↓reduceIte]
  change (∫ V, weight β (A.join U V) * f (A.join U V) ∂base G N) /
    (∫ V, weight β (A.join U V) ∂base G N) = _
  simp only [e,mul_assoc,integral_const_mul]
  exact mul_div_mul_left _ _ (show 0 < piece L.depth β true U from Real.exp_pos _).ne'

theorem boundary (hf : L.around.reads f) :
    (edges L K).reads ((fill L K).given ct β f) := by
  intro U W
  let A := fill L K
  let D := edges L K
  have same (V : Field G N) (x : Site N) (hx : L.depth.r x ≤ 3) :
      A.join (D.join U W) V x = A.join U V x := by
    have h : L.around.has x := by simpa [Region.has,Slab.around] using hx
    have i := (L.in_around x).mp h
    have p : A.has x ↔ D.has x := by
      rw [mem,ends]
      have := L.span
      by_cases e : (x 2).val ∈ K <;> simp [e]
      omega
    unfold Region.has at p
    by_cases k : D.k (D.d.r x) <;> simp [Region.join,sew,p,k]
  have w (V) : piece L.depth β false (A.join (D.join U W) V) =
      piece L.depth β false (A.join U V) := localize L.depth β (same V)
  have t (V) : f (A.join (D.join U W) V) = f (A.join U V) := by
    apply Band.same_kept _ hf
    intro x h
    exact same V x (of_decide_eq_true h)
  change A.given ct β f (D.join U W) = A.given ct β f U
  rw [past_formula,past_formula]
  simp only [A,D] at w t
  simp only [D,w,t]

theorem inside (R : Region N) (hf : L.around.reads f) (incl : R.sub (fill L K)) :
    R.given ct β ((edges L K).given ct β f) = R.given ct β f := by
  have sub : (edges L K).sub (fill L K) := by
    intro x h
    rw [ends] at h
    rw [mem]
    have := L.span
    rcases h with h|h|h
    · exact Or.inr (by omega)
    · exact Or.inr (by omega)
    · exact Or.inl h
  rw [← (edges L K).given_tower _ ct β sub f,
    Wave.fixed _ ct β (boundary β L K hf),R.given_tower _ ct β incl]

#print axioms boundary
#print axioms inside
end Strip
end ObliqueWilson.Time.Staple
