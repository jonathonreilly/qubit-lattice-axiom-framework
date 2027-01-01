import RadiusPinCoeff

/-! Record a site support for one clover and a uniform cardinality estimate. No periodic distance function or volume factor enters. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Pin
open Overlap.Two Tangent Spatial.Spin Information.Junction Columns

def box (N : ℕ) [NeZero N] : Finset (Site N) :=
  Fintype.piFinset (fun _ : Fin 4 => ({0,1,-1} : Finset (ZMod N)))

theorem in_box {x : Site N} : x ∈ box N ↔ ∀ i, x i = 0 ∨ x i = 1 ∨ x i = -1 := by
  simp [box,Fintype.mem_piFinset]

theorem box_card : (box N).card ≤ 81 := by
  have e : ({0,1,-1} : Finset (ZMod N)).card ≤ 3 :=
    (card_insert_le _ _).trans (Nat.add_le_add_right ((card_insert_le _ _).trans
      (by rw [card_singleton])) _)
  rw [box,Fintype.card_piFinset]
  rw [prod_const,card_univ,Fintype.card_fin]
  exact (Nat.pow_le_pow_left e 4).trans (by decide)

variable (x : Site N)
theorem at_base (y : Site N) (miss : ∀ z ∈ box N, x + z ≠ y) :
    blind y (tr x (clover N)) := by
  intro U V e
  let A := Fold.move x U
  let B := Fold.move x V
  have a (z : Site N) (h : z ∈ box N) : A z = B z := e _ (miss _ h)
  have w (b : Fin 4) (i : Fin 4) (ne : i ≠ b) (s t : Bool) :
      plaquette A i b s t = plaquette B i b s t := by
    have u (j : Fin 4) : A (0-Pi.single j 1) = B (0-Pi.single j 1) := by
      apply a
      refine in_box.mpr fun k => ?_
      by_cases h : k = j <;> simp [h]
    have v (j : Fin 4) (p : Bool) : A (offset j p) = B (offset j p) := by
      apply a
      refine in_box.mpr fun k => ?_
      by_cases h : k = j <;> cases p <;> simp [h,offset]
    have r (j k : Fin 4) (d : j ≠ k) (p : Bool) :
        A (offset j p-Pi.single k 1) = B (offset j p-Pi.single k 1) := by
      apply a
      refine in_box.mpr fun l => ?_
      by_cases h : l = j
      · cases p <;> simp [h,d,offset]
      by_cases g : l = k <;> simp [h,g,Ne.symm d,offset]
    simp only [plaquette,Shear.edge,a 0 (in_box.mpr (by simp)),u,v,r i b ne,r b i ne.symm]
  have m (b : Fin 4) (h : b = 1 ∨ b = 3) : term A b = term B b := by
    have j : (0:Fin 4) ≠ b := by rcases h with rfl|rfl <;> decide
    have k : (2:Fin 4) ≠ b := by rcases h with rfl|rfl <;> decide
    simp only [term,w b 0 j,w b 2 k]
  exact congrArg₂ (· + ·) (m 1 (Or.inl rfl)) (m 3 (Or.inr rfl))

#print axioms in_box
#print axioms box_card
#print axioms at_base
end Pin
end ObliqueWilson.Time.Staple.Radius
