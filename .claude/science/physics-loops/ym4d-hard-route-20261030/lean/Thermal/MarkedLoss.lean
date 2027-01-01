import Thermal.MarkedLink

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section

variable {R : Box}

def markedLoss (β : ℝ) (e : Edge R) : PairFn (Slice R) :=
  ⟨fun z => (β * loss (z.2 e) (z.1 e))^2,by
    have ha : Continuous (fun z : Slice R × Slice R => (z.2 e,z.1 e)) := by fun_prop
    have hc (p : SU2 × SU2 → ℝ) (hp : Continuous p) :
        Continuous (fun z : Slice R × Slice R => (β*p (z.2 e,z.1 e))^2) := by
      have h : Continuous (fun z : Slice R × Slice R => p (z.2 e,z.1 e)) :=
        hp.comp ha
      fun_prop
    simpa only using hc _ loss_cont⟩

theorem marked_loss_bound {β : ℝ} (hb : 0 ≤ β) (e : Edge R) (n : ℕ) :
    markedMean β R n (markedLoss β e * temporal β R) ≤ 32 * Real.exp 2 * Z β (n+2) R := by
  let p (k : EntryIndex) := coordFourth β (e,k) * temporal β R
  have h : markedMean β R n (markedLoss β e * temporal β R) ≤
      markedMean β R n ((2:ℝ) • ∑ k, p k) := by
    refine marked_order _ _ fun x y => ?_
    simp only [p,ContinuousMap.smul_apply,smul_eq_mul,ContinuousMap.sum_apply,
      ContinuousMap.mul_apply,← Finset.sum_mul,← mul_assoc]
    exact mul_le_mul_of_nonneg_right (edge_fourth hb e x y) (Real.exp_pos _).le
  rw [map_smul,map_sum,smul_eq_mul] at h
  have hn : Fintype.card EntryIndex = 8 := by decide
  refine h.trans (mul_le_mul_of_nonneg_left
    (Finset.sum_le_sum (s := Finset.univ) fun k _ => marked_fourth hb n (e,k)) (by norm_num)
    |>.trans_eq ?_)
  rw [Finset.sum_const,Finset.card_univ,hn,nsmul_eq_mul]
  push_cast
  ring

theorem marked_loss_fixed (β : ℝ) (e : Edge R) (x y : Slice R) (g : Gauges R) :
    (markedLoss β e * temporal β R) (gaugeAction R (x,g),gaugeAction R (y,g)) =
      (markedLoss β e * temporal β R) (x,y) := by
  simp only [ContinuousMap.mul_apply,temporal_gauge,markedLoss,ContinuousMap.coe_mk,loss]
  rw [show gaugeAction R (y,g) e * (gaugeAction R (x,g) e)⁻¹ =
    g e.1 * (y e * (x e)⁻¹) * (g e.1)⁻¹ by simp [gaugeAction,mul_assoc],halfTrace_conjugate]

#print axioms marked_loss_bound
#print axioms marked_loss_fixed
end
end GapChain.Thermal
