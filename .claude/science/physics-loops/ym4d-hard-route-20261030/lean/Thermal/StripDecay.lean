import Thermal.StripProjection
import Thermal.CrossRatio

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section

variable {R : Box}

theorem through_full {F : C(Slice R × Slice R,ℝ)} {r : ℝ} (h : through F r)
    (x y u v : Slice R) :
    F (x,y) - F (u,y) - (F (x,v) - F (u,v)) ≤ 4*r*Fintype.card (Edge R) := by
  suffices ht : ∀ s : Finset (Edge R), ∀ z : Slice R, (∀ e, e ∉ s → z e = v e) →
      F (x,z) - F (u,z) - (F (x,v) - F (u,v)) ≤ 4*r*s.card by
    simpa using ht Finset.univ y (by simp)
  intro s
  induction s using Finset.induction_on with
  | empty =>
    intro z hz
    rw [show z = v by funext i; exact hz i (by simp)]
    simp
  | @insert i s hi ih =>
    intro z hz
    let g := z * v⁻¹
    have ha : ∀ j, j ∉ s → turn i g z j = v j := by
      intro j hj
      by_cases he : j = i
      · subst j; simp [turn,g,rotateLink,mul_assoc]
      rw [turn_other _ _ _ he,hz j (by simp [he,hj])]
    rw [Finset.card_insert_of_notMem hi,Nat.cast_add,Nat.cast_one]
    linarith only [ih _ ha,h i g u x z]

def stripError (β q : ℝ) (t : ℕ) (R : Box) :=
  4 * (β*q^t) * Fintype.card (Edge R)

theorem raw_mix {β q : ℝ} (hb : 0 ≤ β) (hq : 0 ≤ q) (h : (β*q+12*β)*q + β ≤ q)
    (t : ℕ) (x y u v : Slice R) :
    rawStrip β R t (x,y) * rawStrip β R t (u,v) ≤
      Real.exp (stripError β q t R) * (rawStrip β R t (x,v) * rawStrip β R t (u,y)) := by
  have hh := through_full (slab_control hb hq h R t).1 x y u v
  simp only [rawStrip,halfWeight,ContinuousMap.coe_mk,← Real.exp_add,Real.exp_le_exp]
  unfold stripError
  linarith only [hh]

theorem cylinder_mix {β q : ℝ} (hb : 0 ≤ β) (hq : 0 ≤ q) (h : (β*q+12*β)*q + β ≤ q)
    (t : ℕ) (x y u v : Slice R) :
    Real.log (cylinder β R t (x,y)) - Real.log (cylinder β R t (u,y)) -
      (Real.log (cylinder β R t (x,v)) - Real.log (cylinder β R t (u,v))) ≤
        stripError β q t R := by
  have hk := cylinder_strict β R t
  suffices he : cylinder β R t (x,y) * cylinder β R t (u,v) ≤
      Real.exp (stripError β q t R) * (cylinder β R t (u,y) * cylinder β R t (x,v)) by
    have hl := Real.log_le_log (mul_pos (hk _) (hk _)) he
    rw [Real.log_mul (hk _).ne' (hk _).ne',Real.log_mul (Real.exp_pos _).ne'
      (mul_pos (hk _) (hk _)).ne',Real.log_exp,Real.log_mul (hk _).ne' (hk _).ne'] at hl
    linarith only [hl]
  simp_rw [end_project]
  rw [← integral_prod_mul,← integral_prod_mul,← integral_const_mul]
  refine integral_mono (Continuous.integrable_of_hasCompactSupport (by fun_prop)
    (HasCompactSupport.of_compactSpace _)) (Continuous.integrable_of_hasCompactSupport
    (by fun_prop) (HasCompactSupport.of_compactSpace _)) ?_
  rintro ⟨g,l⟩
  simpa only [mul_comm (rawStrip β R t (x,gaugeAction R (v,l)))] using
    raw_mix hb hq h t x (gaugeAction R (y,g)) u (gaugeAction R (v,l))

#print axioms through_full
#print axioms raw_mix
#print axioms cylinder_mix
end
end GapChain.Thermal
