import Thermal.RibbonAnchor

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {U V : Config N} {E : Finset (Site N)}

theorem ribbon_once (o : Fin (N 0)) (d : ℕ) (x : Site N) (a : ℝ) (ha : 0 ≤ a) :
    (∑ i : Fin d, if ribbonCross o i.val x then a else 0) ≤ a := by
  by_cases he : ∃ i : Fin d, ribbonCross o i.val x
  · obtain ⟨i,hi⟩ := he
    rw [Finset.sum_eq_single_of_mem i (Finset.mem_univ _),if_pos hi]
    exact fun j _ hj => if_neg (fun ht => hj (Fin.ext (ht.1.symm.trans hi.1)))
  push Not at he
  simp only [he,if_false,Finset.sum_const_zero]
  exact ha

theorem seam_sum (o : Fin (N 0)) (d : ℕ) (hm : mates U V) :
    (∑ i : Fin d, max (seamRise o i.val U V) 0) ≤ 2 * ∑ x, endpointCost U V x := by
  let c (x : Site N) := endpointCost U V x + endpointCost U V (step x 0)
  have hc (x) : 0 ≤ c x := add_nonneg (endpoint_nonneg ..) (endpoint_nonneg ..)
  have h (i : Fin d) : max (seamRise o i.val U V) 0 ≤
      ∑ x, if ribbonCross o i.val x then c x else 0 := by
    apply max_le
    · exact Finset.sum_le_sum fun x _ => by split; exact ribbon_delta_bound hm x; exact le_rfl
    exact Finset.sum_nonneg fun x _ => by split; exact hc x; exact le_rfl
  refine (Finset.sum_le_sum (s := Finset.univ) (fun i _ => h i)).trans ?_
  rw [Finset.sum_comm]
  refine (Finset.sum_le_sum (fun x _ => ribbon_once o d x (c x) (hc x))).trans_eq ?_
  have hs : ∑ x, endpointCost U V (step x 0) = ∑ x, endpointCost U V x :=
    Equiv.sum_comp (stepBijection N 0) (endpointCost U V)
  unfold c
  rw [Finset.sum_add_distrib,hs,two_mul]

theorem ribbon_charge (o : Fin (N 0)) (d : ℕ) (ha : anchored E) {β : ℝ} (hb : 0 < β)
    (U Y Z : Config N) :
    let V := refit E U Y
    let W := refit E U Z
    (∑ i : Fin d, max (β * seamRise o i.val V W) 0) ≤
      4 * β * (totalLoss (anchorSet E) V + totalLoss (anchorSet E) W) := by
  dsimp only
  have h := seam_sum o d (refit_mates E U Y Z)
  have ht := endpoint_sum ha U Y Z
  dsimp only at ht
  have he (r : ℝ) : max (β*r) 0 = β * max r 0 := by rw [mul_max_of_nonneg _ _ hb.le,mul_zero]
  simp only [he,← Finset.mul_sum]
  linarith only [mul_le_mul_of_nonneg_left h hb.le,mul_le_mul_of_nonneg_left ht hb.le]

#print axioms ribbon_once
#print axioms seam_sum
#print axioms ribbon_charge
end
end GapChain.Thermal
