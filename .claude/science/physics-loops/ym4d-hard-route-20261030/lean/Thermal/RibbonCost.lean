import Thermal.RibbonProduct

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
theorem cross_loss_entry (a b c d : ℝ) :
    2*(a*b + c*d - a*d - c*b) ≤
      a*a + b*b + c*c + d*d - 2*(a*c + b*d) := by
  linarith only [sq_nonneg (a-c-(b-d))]

theorem cross_loss (a b c d : SU2) :
    loss a d + loss c b - (loss a b + loss c d) ≤ loss a c + loss b d := by
  have h := Finset.sum_le_sum (s := Finset.univ) (fun i _ =>
    Finset.sum_le_sum (s := Finset.univ) (fun j _ =>
      add_le_add (cross_loss_entry (a.val i j).re (b.val i j).re (c.val i j).re (d.val i j).re)
        (cross_loss_entry (a.val i j).im (b.val i j).im (c.val i j).im (d.val i j).im)))
  have ha := align_self a
  have hb := align_self b
  have hc := align_self c
  have hd := align_self d
  simp only [loss,halfTrace_mul_inv_entries,Fin.sum_univ_two] at *
  linarith only [ha,hb,hc,hd,h]

theorem ribbon_anchor (a c v w r : SU2) :
    loss (a*r) (c*r) ≤ 2*(loss (a*v) w + loss (c*v) w) := by
  have ht := loss_path 1 (a*v) w (c*v)
  rw [loss_swap w (c*v)] at ht
  have hs : loss (a*r) (c*r) = loss (a*v) (c*v) := by simp [loss,mul_assoc]
  rw [hs]
  linarith only [ht]

#print axioms cross_loss_entry
#print axioms cross_loss
#print axioms ribbon_anchor
end
end GapChain.Thermal
