import RadiusExcludeZero

/-! A single link can enter only two faces for each transverse direction. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Seam
open LinkMirror Overlap.Two

open Local Tube
variable {B : ℕ} (per : N = 2*B) (size : 4 ≤ B)
variable {x : Site N} {a : Fin 4} {U V : Field G N}
  (bp : 0 ≤ β) (small : β ≤ 1/64000)

def rowFaces (x : Site N) (a : Fin 4) : Finset (Site N × Fin 4 × Fin 4) :=
  univ.biUnion fun i : Fin 4 =>
    {(x,min a i,max a i),(x-axisAt N i,min a i,max a i)}

omit [NeZero N] in
theorem row_count (x : Site N) (a : Fin 4) : (rowFaces x a).card ≤ 8 := by
  let k (i : Fin 4) : Finset (Site N × Fin 4 × Fin 4) :=
    {(x,min a i,max a i),(x-axisAt N i,min a i,max a i)}
  have h (i : Fin 4) : (k i).card ≤ 2 :=
    (card_insert_le _ _).trans (Nat.add_le_add_right (card_singleton _).le 1)
  exact (card_biUnion_le (s:=univ) (t:=k)).trans
    ((sum_le_sum (fun i _ => h i)).trans (by simp))

omit [NeZero N] in
theorem row_mem (p : Face N) (e : singleAt x a U V)
    (w : YangMills.Wilson.energy G U p ≠ YangMills.Wilson.energy G V p) :
    p.val ∈ rowFaces x a := by
  obtain ⟨i,h,t⟩ := touch p e w
  have d : p.val.2 = (min a i,max a i) := by
    have r := p.property
    rcases h with h|h <;> rw [h] at r ⊢
    · change a < i at r
      rw [min_eq_left r.le,max_eq_right r.le]
    change i < a at r
    rw [min_eq_right r.le,max_eq_left r.le]
  refine mem_biUnion.mpr ⟨i,mem_univ _,?_⟩
  rcases t with t|t
  · exact mem_insert.mpr (Or.inl (Prod.ext t d))
  exact mem_insert_of_mem (mem_singleton.mpr (Prod.ext (eq_sub_of_add_eq t) d))

theorem single_cost (e : singleAt x a U V) : |action G U - action G V| ≤ 16 := by
  classical
  let s := univ.filter (fun p : Face N => YangMills.Wilson.energy G U p ≠ YangMills.Wilson.energy G V p)
  have c : s.card ≤ (rowFaces x a).card := by
    apply card_le_card_of_injOn Subtype.val
    · exact fun p hp => row_mem p e (mem_filter.mp hp).2
    exact Subtype.val_injective.injOn
  let h (p : Face N) := YangMills.Wilson.energy G U p - YangMills.Wilson.energy G V p
  have b (p) : |h p| ≤ 2 := by
    have v := (abs_sub _ _).trans (add_le_add (trace_bound p V) (trace_bound p U))
    unfold h
    rwa [traceFace,traceFace,show 1 - YangMills.Wilson.energy G V p -
      (1 - YangMills.Wilson.energy G U p) = YangMills.Wilson.energy G U p -
        YangMills.Wilson.energy G V p by ring,one_add_one_eq_two] at v
  have r : ∑ p ∈ s, h p = ∑ p, h p := by
    apply sum_subset (filter_subset _ _)
    intro p hp n
    exact sub_eq_zero.mpr (not_ne_iff.mp fun t => n (mem_filter.mpr ⟨hp,t⟩))
  rw [action,action,← sum_sub_distrib,← r]
  refine (abs_sum_le_sum_abs _ _).trans ((sum_le_sum (fun p _ => b p)).trans ?_)
  rw [sum_const,nsmul_eq_mul]
  have u : (s.card:ℝ) ≤ 8 := by exact_mod_cast c.trans (row_count x a)
  linarith


#print axioms row_count
#print axioms row_mem
#print axioms single_cost
end Seam
end ObliqueWilson.Time.Staple.Radius
