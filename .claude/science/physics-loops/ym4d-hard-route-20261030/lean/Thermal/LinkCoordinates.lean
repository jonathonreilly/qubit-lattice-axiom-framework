import Thermal.GaussianBound

/-! The squared Euclidean variation is exactly twice β times the
Wilson temporal action, using eight real entries per link. -/

namespace GapChain.Thermal
open Wilson Kernel
noncomputable section
variable {R : Box}

abbrev Coord (R : Box) := Edge R × Fin 2 × Fin 2 × Fin 2

def linkCoord (β : ℝ) (k : Coord R) : C(Slice R, ℝ) :=
  Real.sqrt (β/2) • (if k.2.2.2 = 0 then entryRe k.1 k.2.1 k.2.2.1
    else entryIm k.1 k.2.1 k.2.2.1)

theorem coord_count (R : Box) : Fintype.card (Coord R) = 8 * Fintype.card (Edge R) := by
  simp only [Coord,Fintype.card_prod,Fintype.card_fin]
  ring

theorem link_dot {β : ℝ} (hb : 0 ≤ β) (x y : Slice R) :
    coordDot (linkCoord β) x y =
      β * Fintype.card (Edge R) - β * temporalAction (x,y) := by
  have he (e : Edge R) :
      ∑ k : Fin 2 × Fin 2 × Fin 2, linkCoord β (e,k) x * linkCoord β (e,k) y =
        β * halfTrace (y e * (x e)⁻¹) := by
    rw [halfTrace_mul_inv_entries, show ∀ z : ℝ, β * (z/2) = β/2*z by intro z; ring]
    simp only [Fintype.sum_prod_type,Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    simp only [Fin.sum_univ_two,linkCoord,if_true,one_ne_zero,if_false,ContinuousMap.smul_apply,
      smul_eq_mul,entryRe,entryIm,ContinuousMap.coe_mk]
    simp only [mul_mul_mul_comm (Real.sqrt (β/2)) _ (Real.sqrt (β/2)),
      Real.mul_self_sqrt (by positivity : 0 ≤ β/2)]
    ring
  unfold coordDot Coord
  rw [Fintype.sum_prod_type]
  simp only [he, temporalAction,Finset.sum_sub_distrib,Finset.sum_const,Finset.card_univ,
    nsmul_eq_mul,mul_one,← Finset.mul_sum]
  ring

theorem link_variation {β : ℝ} (hb : 0 ≤ β) (x y : Slice R) :
    ∑ k : Coord R, (linkCoord β k x - linkCoord β k y)^2 =
      2 * β * temporalAction (x,y) := by
  have hs (z : Slice R) : temporalAction (z,z) = 0 := by
    simp [temporalAction, show halfTrace 1 = 1 by simp [halfTrace]]
  let t : Coord R → C(Slice R, ℝ) := linkCoord β
  have he : ∑ k, (t k x - t k y)^2 = coordDot t x x + coordDot t y y - 2 * coordDot t x y := by
    unfold coordDot
    rw [← Finset.sum_add_distrib,Finset.mul_sum,← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl fun i _ => by ring
  unfold t at he
  rw [he,link_dot hb,link_dot hb,link_dot hb,hs,hs]
  ring

theorem temporal_coords {β : ℝ} (hb : 0 ≤ β) (x y : Slice R) :
    temporal β R (x,y) = Real.exp (-β * Fintype.card (Edge R)) *
      Real.exp (coordDot (linkCoord β) x y) := by
  change Real.exp (-β * temporalAction (x,y)) = _
  rw [← Real.exp_add,link_dot hb]
  congr 1
  ring

#print axioms coord_count
#print axioms link_dot
#print axioms link_variation
#print axioms temporal_coords
end
end GapChain.Thermal
