import Thermal.LiftLocal

namespace GapChain.Thermal
open Wilson
noncomputable section
variable {N : Sides}

def siteGauge (g : Site N → SU2) (U : Config N) : Config N :=
  fun e => g e.1 * U e * (g (step e.1 e.2))⁻¹

theorem site_inverse (g : Site N → SU2) (U : Config N) :
    siteGauge g (siteGauge g⁻¹ U) = U := by
  funext e
  simp [siteGauge,mul_assoc]

theorem site_trace (g : Site N → SU2) (U : Config N) (x : Site N) (i j : Dir) :
    halfTrace (transport (siteGauge g U) x i j) = halfTrace (transport U x i j) := by
  have ht : transport (siteGauge g U) x i j = g x * transport U x i j * (g x)⁻¹ := by
    simp [siteGauge,transport,steps_swap x i j,mul_assoc]
  rw [ht,halfTrace_conjugate]

theorem site_lift (g : Site N → SU2) (c : BitLink N) (U : Config N) :
    liftBy c (siteGauge g U) = siteGauge g (liftBy c U) := by
  funext e
  simp only [liftBy,siteGauge,← mul_assoc,bitUnit_comm]

theorem site_density (β : ℝ) (g : Site N → SU2) (U : Config N) :
    density β (siteGauge g U) = density β U := by
  simp only [density,action_eq_geometric,site_trace]

theorem corrected_invariant (β : ℝ) (k : ℕ) (p : Site N × Plane)
    (g : Site N → SU2) (U : Config N) :
    liftCorrected β k p (siteGauge g U) = liftCorrected β k p U := by
  simp only [liftCorrected,liftMean,liftMass,site_lift,site_density,
    faceValue,plaquetteValue,defectPenalty,scorePatch,totalLoss,site_trace]

theorem patch_gauge (k : ℕ) (p : Site N × Plane) (g : Site N → SU2) (U V : Config N) :
    patchField k p (siteGauge g U) V =
      siteGauge g (patchField k p U (siteGauge g⁻¹ V)) := by
  classical
  funext e
  by_cases h : e ∈ nearLinks k p
  · simp only [siteGauge,patchField,if_pos h]
  simp only [siteGauge,patchField,if_neg h]
  exact (congrFun (site_inverse g V) e).symm

theorem local_trace_gauge (β : ℝ) (k : ℕ) (p : Site N × Plane)
    (g : Site N → SU2) (U : Config N) :
    localTrace β k p (siteGauge g U) = localTrace β k p U := by
  have ht (h : Site N → SU2) (X : Config N) :
      localTrace β k p X ≤ localTrace β k p (siteGauge h X) := by
    refine local_trace_ge (sub_le_self _ (norm_nonneg _)) fun V => ?_
    rw [patch_gauge,corrected_invariant]
    exact local_trace_le β k p X (siteGauge h⁻¹ V)
  refine le_antisymm ?_ (ht g U)
  have hi := ht g⁻¹ (siteGauge g U)
  have he := site_inverse g⁻¹ U
  rw [inv_inv] at he
  rwa [he] at hi

#print axioms site_inverse
#print axioms site_trace
#print axioms site_lift
#print axioms site_density
#print axioms corrected_invariant
#print axioms patch_gauge
#print axioms local_trace_gauge
end
end GapChain.Thermal
