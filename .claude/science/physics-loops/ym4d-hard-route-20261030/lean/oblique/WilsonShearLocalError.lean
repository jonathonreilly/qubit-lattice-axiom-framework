import WilsonShearLocalSignal

/-! A two-sided estimate, including the extra high energies admitted
by a polynomial on a finite grid. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear

def cost (j : ℕ) (E : ℝ) := exp (-(1/2*R j)) * exp (-(1/2)*E)

theorem compare (j : ℕ) {E V : ℝ} (e : 0 ≤ E) (v : 0 ≤ V) (w : V ≤ 1) :
    exp (-(R (j+2))*E)*V ≤ exp (-E)*V*response j E + cost j E ∧
    exp (-E)*V*response j E ≤ exp (-(R j)*E)*V + cost j E := by
  have r := R_pos j
  have a : 1 ≤ R j := one_le_pow₀ (by norm_num : (1:ℝ) ≤ 2)
  have b : R (j+2) = 4*R j := by unfold R; rw [pow_add]; ring
  have d := bounded j e
  have c : 0 ≤ cost j E := by unfold cost; positivity
  rcases le_total E (R j) with h|h
  · obtain ⟨l,u⟩ := sample_value j e h
    constructor
    · apply le_add_of_le_of_nonneg _ c
      rw [mul_right_comm (exp (-E))]
      apply mul_le_mul_of_nonneg_right _ v
      refine le_trans ?_ (mul_le_mul_of_nonneg_left l (exp_pos _).le)
      rw [← Real.exp_add,b]
      apply exp_monotone
      linarith only [mul_le_mul_of_nonneg_right a e,e]
    · apply le_add_of_le_of_nonneg _ c
      rw [mul_right_comm (exp (-E))]
      apply mul_le_mul_of_nonneg_right _ v
      exact (mul_le_of_le_one_left d.1 (exp_le_one_iff.mpr (by linarith))).trans u
  · have k : exp (-E) ≤ cost j E := by
      rw [cost,← Real.exp_add]
      apply exp_monotone
      linarith only [h]
    constructor
    · apply le_add_of_nonneg_of_le (mul_nonneg (by positivity) d.1)
      apply (mul_le_of_le_one_right (exp_pos _).le w).trans
      refine le_trans (exp_monotone ?_) k
      rw [b]
      linarith only [mul_le_mul_of_nonneg_right a e,e]
    · apply le_add_of_nonneg_of_le (by positivity)
      exact (mul_le_of_le_one_right (by positivity) d.2).trans
        ((mul_le_of_le_one_right (exp_pos _).le w).trans k)

variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α} (K : Momentum p) (P : Shape)

theorem allowed (j : ℕ) :
    Integrable (fun z => base K P z * response j (p.law.E z)) p.law.μ := by
  have E : AEMeasurable p.law.E p.law.μ := by
    apply (p.law.finite 1 one_pos).aemeasurable.log.neg.congr
    exact .of_forall fun x => by simp
  have q : Continuous (response j) := by
    unfold response
    exact ((pulse j).continuous.comp (by fun_prop : Continuous (fun e : ℝ =>
      exp (-(tick j)*e)))).pow 2
  have i : Integrable (base K P) p.law.μ := by
    unfold base
    simpa only [neg_mul,one_mul] using (visible K P one_pos).1
  refine i.mono_nonneg (i.aemeasurable.mul
    (q.measurable.comp_aemeasurable E)).aestronglyMeasurable ?_ ?_
  · exact .of_forall fun z => mul_nonneg (by unfold base; positivity)
      (bounded j (p.law.positive z)).1
  · exact .of_forall fun z => mul_le_of_le_one_right (by unfold base; positivity)
      (bounded j (p.law.positive z)).2

#print axioms compare
#print axioms allowed
end ObliqueWilson.Time.Shear.Probe.LocalTime
