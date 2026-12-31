import Thermal.Mismatch

/-! On a fixed open set of gauges around the identity the diagonal
cost is small. All sites use the same neighborhood. -/

namespace GapChain.Thermal
open Set Filter Topology MeasureTheory Wilson
noncomputable section

theorem near_one {δ : ℝ} (hd : 0 < δ) :
    ∃ s : Set SU2, MeasurableSet s ∧ 0 < linkHaar.real s ∧
      ∀ x ∈ s, ∀ y ∈ s, loss x y ≤ δ/12 := by
  have hz : loss 1 1 = 0 := by rw [loss,align_self,sub_self]
  have he := (loss_cont.tendsto ((1:SU2),1)).eventually
    (gt_mem_nhds (show loss 1 1 < δ/12 by rw [hz]; positivity))
  change {z : SU2 × SU2 | loss z.1 z.2 < δ/12} ∈ 𝓝 ((1:SU2),1) at he
  rw [nhds_prod_eq] at he
  obtain ⟨s,hs,t,ht,hu⟩ := Filter.mem_prod_iff.mp he
  have hi : (1:SU2) ∈ interior (s ∩ t) := mem_interior_iff_mem_nhds.mpr (inter_mem hs ht)
  refine ⟨interior (s ∩ t),isOpen_interior.measurableSet,?_,?_⟩
  · rw [measureReal_def]
    exact ENNReal.toReal_pos (IsOpen.measure_pos linkHaar isOpen_interior ⟨_,hi⟩).ne'
      (measure_ne_top _ _)
  · intro x hx y hy
    have hxy : (x,y) ∈ s ×ˢ t := ⟨(interior_subset hx).1,(interior_subset hy).2⟩
    have huv := hu hxy
    change loss x y < δ/12 at huv
    exact huv.le

def averageLink (β : ℝ) {R : Box} (u v : Slice R) :=
  ∫ g, temporal β R (u,gaugeAction R (v,g)) ∂gaugeHaar R

theorem kernel_factor (β : ℝ) {R : Box} (u v : Slice R) :
    transferKernel β R (u,v) = halfWeight β R u * halfWeight β R v * averageLink β u v := rfl

theorem average_pos (β : ℝ) {R : Box} (u v : Slice R) : 0 < averageLink β u v := by
  have hh := transferKernel_pos β R (u,v)
  rw [kernel_factor] at hh
  exact pos_of_mul_pos_right hh (mul_nonneg (Real.exp_pos _).le (Real.exp_pos _).le)

theorem near_cost {δ : ℝ} {s : Set SU2} (hs : ∀ x ∈ s, ∀ y ∈ s, loss x y ≤ δ/12)
    {R : Box} {g : Gauges R} (hg : ∀ i, g i ∈ s) :
    temporalAction ((1:Slice R),gaugeAction R (1,g)) ≤ δ/4 * Fintype.card (Vertex R) := by
  unfold temporalAction
  refine (Finset.sum_le_sum (s := Finset.univ) (g := fun _ => δ/12) ?_).trans_eq ?_
  · intro e _
    simpa [gaugeAction,loss] using hs _ (hg e.1) _ (hg (spatialStep e.1 e.2))
  · rw [Finset.sum_const,Finset.card_univ,nsmul_eq_mul]
    unfold Edge
    rw [Fintype.card_prod,Fintype.card_fin]
    push_cast
    ring

theorem diagonal_bound {δ β : ℝ} (hβ : 0 ≤ β) {s : Set SU2} (hm : MeasurableSet s)
    (hs : ∀ x ∈ s, ∀ y ∈ s, loss x y ≤ δ/12) (R : Box) :
    linkHaar.real s ^ Fintype.card (Vertex R) *
      Real.exp (-β * (δ/4 * Fintype.card (Vertex R))) ≤ averageLink β (1:Slice R) 1 := by
  let A : Set (Gauges R) := univ.pi (fun _ => s)
  let d := Real.exp (-β * (δ/4 * Fintype.card (Vertex R)))
  have ha : MeasurableSet A := MeasurableSet.univ_pi (fun _ => hm)
  have hw : (gaugeHaar R).real A = linkHaar.real s ^ Fintype.card (Vertex R) := by
    unfold A gaugeHaar
    rw [measureReal_def,Measure.pi_pi,Finset.prod_const,Finset.card_univ,ENNReal.toReal_pow]
    rfl
  have hi : Integrable (fun g => temporal β R ((1:Slice R),gaugeAction R (1,g))) (gaugeHaar R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  have he := integral_indicator (μ := gaugeHaar R) (f := fun _ => d) ha
  rw [setIntegral_const,hw,smul_eq_mul] at he
  refine he.ge.trans (integral_mono ((integrable_const d).indicator ha) hi ?_)
  intro g
  by_cases hg : g ∈ A
  · rw [Set.indicator_of_mem hg]
    exact Real.exp_le_exp.mpr (mul_le_mul_of_nonpos_left
      (near_cost hs (g := g) (fun i => hg i (mem_univ _))) (neg_nonpos.mpr hβ))
  · rw [Set.indicator_of_notMem hg]
    exact (Real.exp_pos _).le

#print axioms near_one
#print axioms kernel_factor
#print axioms average_pos
#print axioms near_cost
#print axioms diagonal_bound
end
end GapChain.Thermal
