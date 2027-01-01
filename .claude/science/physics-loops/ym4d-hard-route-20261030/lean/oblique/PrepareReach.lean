import PrepareApprox
import PrepareTests

/-! Propagation along a translated future ray. The contraction and the
translation offset may depend on the scale. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Preparation
open StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) {K : ℝ}

include hE in
theorem reach_ray (b d : Shift) (g : ∀ u, 0 < u → GoodRay u (d u))
    (h : ∀ i : Short, Reach T K (fun u => b u + i.val • d u)) (t : ℝ) :
    Reach T K (fun u => b u + t • d u) := by
  intro ε he
  obtain ⟨s,a,m⟩ := ray_approx hE K t (half_pos he)
  let L := ∑ i ∈ s, ‖a i‖
  have hl : 0 ≤ L := Finset.sum_nonneg (fun _ _ => norm_nonneg _)
  let η := ε/2/(L+1)
  have hp : 0 < η := by unfold η; positivity
  obtain ⟨S,δ,hδ,r,w⟩ := test_near (s := s) (a := fun i u => b u + i.val • d u)
    (fun i _ => h i) hp
  refine ⟨S,δ,hδ,r,fun u hu v hv slow R hr c => ?_⟩
  let z := ∑ i ∈ s, a i • ray T (d u) i.val v
  let Q := R.comp (act T (b u))
  have l : ‖Q (ray T (d u) t v - z)‖ ≤ ε/2 := by
    change ‖R (act T (b u) (ray T (d u) t v - z))‖ ≤ _
    refine (R.le_opNorm _).trans ?_
    rw [act_iso]
    exact (mul_le_of_le_one_left (norm_nonneg _) hr).trans (m u hu _ (g u hu) v hv slow)
  have p : ‖Q z‖ ≤ ε/2 := by
    unfold z
    rw [map_sum]
    refine (norm_sum_le _ _).trans ?_
    have e (i : Short) (hi : i ∈ s) : ‖Q (a i • ray T (d u) i.val v)‖ ≤ ‖a i‖ * η := by
      rw [map_smul,norm_smul]
      apply mul_le_mul_of_nonneg_left _ (norm_nonneg _)
      have y := w u hu v hv slow R hr c i hi
      rw [act_add] at y
      exact y
    refine (Finset.sum_le_sum e).trans ?_
    rw [← Finset.sum_mul]
    have k : η * (L+1) = ε/2 := div_mul_cancel₀ _ (by positivity)
    change L * η ≤ _
    linarith
  change ‖R (act T (b u + t • d u) v)‖ ≤ ε
  rw [act_add]
  change ‖Q (ray T (d u) t v)‖ ≤ _
  rw [map_sub] at l
  linarith [norm_le_norm_sub_add (Q (ray T (d u) t v)) (Q z)]

#print axioms reach_ray
end StressCharge.Preparation
