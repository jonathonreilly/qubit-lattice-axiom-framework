import WilsonPlaneProximity

/-! Recovery of the actual centered products of WilsonDefinitions
along every volume sequence with physical side tending to infinity. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Smeared
open Fold Wave
open Information Cylinder Response
attribute [local instance] Response.countable Response.prob
attribute [local instance] Cylinder.suCompact

variable (L K : ℕ) [NeZero L] (j : ℕ) (β : ℝ) {k : ℕ}
  (f : Fin k → Point → ℝ) (I : Finset (Fin k))

def separates : Prop :=
  (∀ i ∈ I, onSide true (f i)) ∧ (∀ i ∈ Iᶜ, onSide false (f i))

def onePlane := estimate β (packet L K j β f I) (packet L K j β f Iᶜ)

theorem volume {ι : Type*} (l : Filter ι) (v : ι → ℕ)
    (size : Tendsto (fun t => physicalSide L (v t)) l atTop) (q : ℕ) :
    ∀ᶠ t in l, ∃ H, siteCount L (v t) K = 2*H ∧ 4*q+2 ≤ H := by
  filter_upwards [size.eventually (eventually_ge_atTop (2 * (4*(q:ℝ)+2)))] with t h
  have a : 4*q+2 ≤ L^(v t) := by
    unfold physicalSide at h
    exact_mod_cast le_of_mul_le_mul_left h (by norm_num : (0:ℝ) < 2)
  exact ⟨_,rfl,a.trans (pow_le_pow_right₀ (NeZero.one_le : 1 ≤ L) (Nat.le_add_right _ K))⟩

theorem centered_loss (bp : 0 < β) (compact : ∀ i, HasCompactSupport (f i))
    (cut : separates f I) {ι : Type*} (l : Filter ι) (v : ι → ℕ)
    (size : Tendsto (fun t => physicalSide L (v t)) l atTop) :
    Tendsto (fun t => centeredMoment G L (v t) K β f - onePlane L K (v t) β f I)
      l (nhds 0) := by
  obtain ⟨n,a,b⟩ := ((covered_all L K I f (fun i _ => compact i) cut.1).and
    (covered_all L K Iᶜ f (fun i _ => compact i) cut.2)).exists
  obtain ⟨A,x⟩ := packet_read L K β f I a
  obtain ⟨T,y⟩ := packet_read L K β f Iᶜ b
  apply Metric.tendsto_nhds.mpr
  intro ε ep
  obtain ⟨q,d⟩ := (proximity bp n A T ep).exists
  filter_upwards [volume L K l v size q] with t h
  rw [Real.dist_eq,sub_zero,recombine L K (v t) β f I]
  exact d h _ _ (x _) (y _)

#print axioms volume
#print axioms centered_loss
end ObliqueWilson.Time.Smeared
