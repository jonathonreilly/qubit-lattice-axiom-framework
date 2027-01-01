import RadiusLinkTriangle

/-! Count link defects in an enlarged plaquette sum. No distinctness of the four links is needed. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Line
open Overlap.Two Tube

abbrev Slot (N : ℕ) := Site N × Fin 4 × Fin 4

def corners (d : Site N → Fin 4 → ℝ) (p : Slot N) :=
  d p.1 p.2.1 + d (p.1 + axisAt N p.2.1) p.2.2 +
  d (p.1 + axisAt N p.2.2) p.2.1 + d p.1 p.2.2

theorem corner_sum (d : Site N → Fin 4 → ℝ) :
    ∑ p, corners d p = 16 * ∑ e : Edge N, d e.1 e.2 := by
  let r (j : Fin 4) := ∑ x, d x j
  have m (i j : Fin 4) : ∑ x, d (x + axisAt N i) j = r j :=
    Equiv.sum_comp (Equiv.addRight (axisAt N i)) (fun x => d x j)
  have c (i j : Fin 4) : ∑ x, corners d (x,i,j) = r i + r j + r i + r j := by
    simp only [corners,sum_add_distrib,m]
    rfl
  have e : ∑ t : Edge N, d t.1 t.2 = ∑ j, r j := by
    rw [Fintype.sum_prod_type,sum_comm]
  rw [Fintype.sum_prod_type,sum_comm,e]
  simp only [Fintype.sum_prod_type,c,sum_add_distrib,sum_const,card_univ,
    Fintype.card_fin,nsmul_eq_mul,← mul_sum,Nat.cast_ofNat]
  ring

def allLinks (U : Field G N) := ∑ e : Edge N, defect (bare e U)

theorem action_links (U : Field G N) : action G U ≤ 64 * allLinks U := by
  let d (x : Site N) (i : Fin 4) := defect (U x i)
  have h (x : Site N) (i) : 0 ≤ d x i := (defect_bound _).1
  have e (p : Face N) : energy G U p ≤ 4 * corners d p.val := by
    obtain ⟨⟨x,i,j⟩,a⟩ := p
    exact defect_four _ _ _ _
  have u : ∑ p : Face N, corners d p.val ≤ ∑ t, corners d t := by
    have s : (univ : Finset (Face N)).image Subtype.val ⊆ univ := subset_univ _
    rw [← sum_image (f:=corners d) Subtype.val_injective.injOn]
    refine sum_le_sum_of_subset_of_nonneg s ?_
    intro t _ _
    exact add_nonneg (add_nonneg (add_nonneg (h _ _) (h _ _)) (h _ _)) (h _ _)
  have z := sum_le_sum (s:=univ) (fun p _ => e p)
  rw [← mul_sum] at z
  rw [corner_sum] at u
  change _ ≤ 16 * allLinks U at u
  unfold action
  linarith only [u,z]

#print axioms corner_sum
#print axioms action_links
end Line
end ObliqueWilson.Time.Staple.Radius
