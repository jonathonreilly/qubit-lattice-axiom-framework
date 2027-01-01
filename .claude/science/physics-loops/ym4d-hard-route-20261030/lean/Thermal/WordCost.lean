import Thermal.FiveWords

namespace GapChain.Thermal
open Wilson
noncomputable section

theorem tr_loss (x y : SU2) : ‖tr2 x - tr2 y‖^2 ≤ 8 * loss x y := by
  have hx := align_self x
  have hy := align_self y
  simp only [loss,halfTrace_mul_inv_entries,Fin.sum_univ_two] at hx hy ⊢
  simp only [tr2,Matrix.trace,Matrix.diag_apply,Fin.sum_univ_two,Complex.sq_norm,
    Complex.normSq_apply,Complex.sub_re,Complex.sub_im,Complex.add_re,Complex.add_im]
  linarith only [hx,hy,
    sq_nonneg (((x.val 0 0).re - (y.val 0 0).re) - ((x.val 1 1).re - (y.val 1 1).re)),
    sq_nonneg (((x.val 0 0).im - (y.val 0 0).im) - ((x.val 1 1).im - (y.val 1 1).im)),
    sq_nonneg ((x.val 1 0).re - (y.val 1 0).re),sq_nonneg ((x.val 1 0).im - (y.val 1 0).im),
    sq_nonneg ((x.val 0 1).re - (y.val 0 1).re),sq_nonneg ((x.val 0 1).im - (y.val 0 1).im)]

theorem five_cost (u v : Triple) : ∑ i, loss (five u i) (five v i) ≤ 3 * separation u v := by
  have he := loss_product (u 0) (u 1) (v 0) (v 1) 1
  have hz : 0 ≤ loss (u 2) (v 2) := sub_nonneg.mpr (halfTrace_le_one _)
  have hh : loss 1 1 = 0 := by rw [loss,align_self,sub_self]
  simp only [separation,Fin.sum_univ_succ,Finset.univ_eq_empty,Finset.sum_empty,add_zero]
  change loss 1 1 + (loss (u 0) (v 0) + (loss (u 1) (v 1) + (loss (u 2) (v 2) +
    loss (u 0 * u 1) (v 0 * v 1)))) ≤
    3 * (loss (u 0) (v 0) + (loss (u 1) (v 1) + loss (u 2) (v 2)))
  rw [hh]
  linarith only [he,hz]

theorem wordPair_cost (i j : Fin 5) (u v : Triple) :
    ‖wordPair i j u - wordPair i j v‖^2 ≤
    16 * (loss (five u i) (five v i) + loss (five u j) (five v j)) := by
  have hi : 0 ≤ loss (five u i) (five v i) := sub_nonneg.mpr (halfTrace_le_one _)
  by_cases h : i = j
  · subst j
    simp only [wordPair,offTrace,if_true,sub_self,norm_zero]
    linarith only [hi]
  have hh (x y : SU2) : loss x⁻¹ y⁻¹ = loss x y := by
    unfold loss
    rw [inv_inv,← halfTrace_inv (x⁻¹*y),mul_inv_rev,inv_inv]
    have hc : halfTrace (y⁻¹*x) = halfTrace (x*y⁻¹) := congrArg (fun z : ℂ => z.re/2) (tr_cycle ..)
    rw [hc]
  simp only [wordPair,offTrace,if_neg h]
  refine (tr_loss _ _).trans ?_
  have he := loss_product (five u i) (five u j)⁻¹ (five v i) (five v j)⁻¹ 1
  rw [hh] at he
  linarith only [he]

theorem words_cost (u v : Triple) :
    ∑ i, ∑ j, ‖wordPair i j u - wordPair i j v‖^2 ≤ 480 * separation u v := by
  refine le_trans (Finset.sum_le_sum fun i _ =>
    Finset.sum_le_sum fun j _ => wordPair_cost i j u v) ?_
  simp only [← Finset.mul_sum,Finset.sum_add_distrib,Finset.sum_const,Finset.card_univ,
    nsmul_eq_mul,Fintype.card_fin]
  norm_num only [Nat.cast_ofNat]
  linarith only [five_cost u v]

#print axioms tr_loss
#print axioms five_cost
#print axioms wordPair_cost
#print axioms words_cost
end
end GapChain.Thermal
