import Thermal.UniformOrbit

/-! The minimum action to join two endpoints drops at most by a
factor t after t time steps, by a weighted squared-distance inequality. -/

namespace GapChain.Thermal
open Wilson
noncomputable section

theorem entry_path (t a b c : ℝ) :
    2*((t+1)*(a*b) + t*(t+1)*(b*c) - t*(a*c)) ≤
      a*a + (t+1)^2*(b*b) + t^2*(c*c) := by
  linarith only [sq_nonneg (a-(t+1)*b+t*c)]

theorem loss_path (t : ℝ) (a b c : SU2) :
    t * loss a c ≤ (t+1) * loss a b + t*(t+1) * loss b c := by
  have ha := align_self a
  have hb := congrArg (fun x => (t+1)^2*x) (align_self b)
  have hc := congrArg (fun x => t^2*x) (align_self c)
  have h := Finset.sum_le_sum (s := Finset.univ) (fun i _ =>
    Finset.sum_le_sum (s := Finset.univ) (fun j _ =>
      add_le_add (entry_path t (a.val i j).re (b.val i j).re (c.val i j).re)
        (entry_path t (a.val i j).im (b.val i j).im (c.val i j).im)))
  simp only [loss,halfTrace_mul_inv_entries,Fin.sum_univ_two] at *
  linarith only [ha,hb,hc,h]

variable {R : Box}

theorem temporal_path (t : ℝ) (a b c : Slice R) :
    t * temporalAction (a,c) ≤ (t+1) * temporalAction (a,b) + t*(t+1) * temporalAction (b,c) := by
  simp only [temporalAction,Finset.mul_sum,← Finset.sum_add_distrib]
  apply Finset.sum_le_sum
  intro e _
  have h := loss_path t (a e) (b e) (c e)
  rw [loss_swap (a e) (c e),loss_swap (a e) (b e),loss_swap (b e) (c e)] at h
  exact h

theorem join_path {t β : ℝ} (ht : 0 < t) (hβ : 0 ≤ β) (a b c : Slice R) (g h : Gauges R) :
    Real.exp (-β * temporalAction (a,gaugeAction R (b,g)) / t) *
      Real.exp (-β * temporalAction (b,gaugeAction R (c,h))) ≤
      Real.exp (-β * temporalAction (a,gaugeAction R (c,g*h)) / (t+1)) := by
  have hp := temporal_path t a (gaugeAction R (b,g)) (gaugeAction R (gaugeAction R (c,h),g))
  have he := Real.exp_injective (temporal_gauge (-1) R b (gaugeAction R (c,h)) g)
  change -(-1:ℝ) * temporalAction _ = -(-1:ℝ) * temporalAction _ at he
  rw [neg_neg,one_mul,one_mul] at he
  rw [he,gauge_mul] at hp
  rw [← Real.exp_add,Real.exp_le_exp,le_div_iff₀ (by positivity)]
  field_simp
  linarith only [mul_le_mul_of_nonneg_left hp hβ]

#print axioms entry_path
#print axioms loss_path
#print axioms temporal_path
#print axioms join_path
end
end GapChain.Thermal
