import Thermal.FourthShift

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section

variable {R : Box}

abbrev EntryIndex := Fin 2 × Fin 2 × Fin 2

theorem edge_dot {β : ℝ} (hb : 0 ≤ β) (e : Edge R) (x y : Slice R) :
    ∑ k : EntryIndex, linkCoord β (e,k) x * linkCoord β (e,k) y =
      β * halfTrace (y e * (x e)⁻¹) := by
  rw [halfTrace_mul_inv_entries,show ∀ z : ℝ, β * (z/2) = β/2*z by intro z; ring]
  simp only [EntryIndex,Fintype.sum_prod_type,Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  simp only [Fin.sum_univ_two,linkCoord,if_true,one_ne_zero,if_false,ContinuousMap.smul_apply,
    smul_eq_mul,entryRe,entryIm,ContinuousMap.coe_mk]
  simp only [mul_mul_mul_comm (Real.sqrt (β/2)) _ (Real.sqrt (β/2)),
    Real.mul_self_sqrt (by positivity : 0 ≤ β/2)]
  ring

theorem edge_square {β : ℝ} (hb : 0 ≤ β) (e : Edge R) (x y : Slice R) :
    ∑ k : EntryIndex, (linkCoord β (e,k) x - linkCoord β (e,k) y)^2 =
      2 * (β * loss (y e) (x e)) := by
  have h (a b : ℝ) : (a-b)^2 = a*a+b*b-2*(a*b) := by ring
  simp only [h,Finset.sum_sub_distrib,Finset.sum_add_distrib,← Finset.mul_sum,edge_dot hb,
    align_self,loss]
  ring

theorem edge_fourth {β : ℝ} (hb : 0 ≤ β) (e : Edge R) (x y : Slice R) :
    (β * loss (y e) (x e)) ^ 2 ≤ 2 * ∑ k : EntryIndex, coordFourth β (e,k) (x,y) := by
  let d (k : EntryIndex) := linkCoord β (e,k) x - linkCoord β (e,k) y
  have h := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (fun _ : EntryIndex => (1:ℝ))
    (fun k => (d k)^2)
  have hs : ∑ k, (d k)^2 = 2 * (β * loss (y e) (x e)) := edge_square hb e x y
  have hn : Fintype.card EntryIndex = 8 := by decide
  simp only [one_mul,one_pow,Finset.sum_const,Finset.card_univ,hn,nsmul_eq_mul,
    Nat.cast_ofNat,mul_one,hs,← pow_mul,show 2*2 = (4:ℕ) from rfl] at h
  change _ ≤ 2 * ∑ k, (d k)^4
  linarith only [h]

#print axioms edge_dot
#print axioms edge_square
#print axioms edge_fourth
end
end GapChain.Thermal
