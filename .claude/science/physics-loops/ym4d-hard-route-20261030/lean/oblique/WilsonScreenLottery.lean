import WilsonScreenSubtract

/-!
Independent retention of the separated test sites. These probabilities
are a way to compute a deterministic bound under the Wilson law.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response.Screen
open Overlap.Two Fold Wave

variable {N : ℕ} (β : ℝ)

def keep (β : ℝ) := 2/(2+gapStep β^2)
def drop (β : ℝ) := gapStep β^2/(2+gapStep β^2)

theorem odds : 0 < drop β ∧ 0 < keep β ∧ drop β + keep β = 1 := by
  have h := (delta β).1
  unfold drop keep
  exact ⟨by positivity,by positivity,by rw [← add_div,add_comm,div_self (by positivity)]⟩

def slope (B : Finset (Face N)) (p : Face N) :=
  if p ∈ B then gapStep β / 2 else -1 / gapStep β

def mass (D B : Finset (Face N)) :=
  ∏ p ∈ D, if p ∈ B then keep β else drop β

variable {D : Finset (Face N)}

theorem lethal {B : Finset (Face N)} {p : Face N} (off : p ∉ B) :
    slope β B p * gapStep β = -1 := by
  rw [slope,if_neg off,div_mul_cancel₀ _ (delta β).1.ne']

theorem distinct {A B : Finset (Face N)} (ha : A ⊆ D) (hb : B ⊆ D) (ne : A ≠ B) :
    ∃ p ∈ D, slope β A p * slope β B p * 2 = -1 := by
  have eq (S T : Finset (Face N)) (p : Face N) (hs : p ∈ S) (ht : p ∉ T) :
      slope β S p * slope β T p * 2 = -1 := by
    rw [show slope β S p = gapStep β / 2 from if_pos hs]
    linarith only [lethal β ht]
  by_cases s : A ⊆ B
  · obtain ⟨p,h,k⟩ := not_subset.mp (show ¬ B ⊆ A from fun m => ne (Subset.antisymm s m))
    exact ⟨p,hb h,by rw [mul_comm (slope _ A _)]; exact eq B A p h k⟩
  obtain ⟨p,h,k⟩ := not_subset.mp s
  exact ⟨p,ha h,eq A B p h k⟩

theorem normal (D B : Finset (Face N)) :
    mass β D B * (∏ p ∈ D, (1+slope β B p*slope β B p*2)) = 1 := by
  rw [mass,← prod_mul_distrib]
  apply prod_eq_one
  intro p _
  have h := (delta β).1
  by_cases b : p ∈ B <;> simp only [slope,b,↓reduceIte,keep,drop] <;> field_simp
  all_goals ring

def chance (D : Finset (Face N)) (E : Finset (Finset (Face N))) :=
  ∑ B ∈ E, mass β D B

theorem total (D : Finset (Face N)) : chance β D D.powerset = 1 := by
  classical
  have t := prod_add (fun _ : Face N => keep β) (fun _ => drop β) D
  simp only [add_comm (keep β), (odds β).2.2,prod_const_one] at t
  rw [chance,t]
  apply sum_congr rfl
  intro B h
  rw [mass,prod_ite,filter_mem_eq_inter,inter_eq_right.mpr (mem_powerset.mp h)]
  congr 1
  apply prod_congr _ (fun _ _ => rfl)
  ext p
  simp

theorem price {E : Finset (Finset (Face N))} (sub : E ⊆ D.powerset) :
    bill D (remove E (slope β) (mass β D)) = 1 - chance β D E :=
  saved E _ _ D (fun _ ha _ hb => distinct β (mem_powerset.mp (sub ha))
    (mem_powerset.mp (sub hb))) (fun B _ => normal β D B)

#print axioms odds
#print axioms lethal
#print axioms distinct
#print axioms normal
#print axioms total
#print axioms price
end ObliqueWilson.Response.Screen
