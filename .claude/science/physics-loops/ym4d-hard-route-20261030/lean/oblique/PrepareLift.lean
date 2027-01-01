import PrepareSingle

/-! A vacuum bound and a bound at the localization scale imply
the full polynomial operator estimate. The constant is independent
of the approximating observable and its localization radius. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Preparation
open StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
open StressCharge.Wightman.Pulse
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) {F : Corners E}
  {u V r : ℝ} {D : ℕ} {x w : H} {B : Op H}

variable (N : VacuumNet T)

theorem pulse_pair (hu : 0 < u) (h : Herm B) (localB : B ∈ N.ball (1/(2*u)))
    (x : H) (D : ℕ) :
    WeakPair T u x (jet T (spanTime D u) B (count D) 0 x)
      (jet T (spanTime D u) B (count D) 0 T.vacuum) := by
  let Q := jet T (spanTime D u) B (count D) 0
  have a : ContinuousLinearMap.adjoint Q = Q := by
    ext y
    apply ext_inner_left ℂ
    intro z
    rw [ContinuousLinearMap.adjoint_inner_right]
    exact jet_herm T (span_pos hu D) h _ _ _
  have t := bounded_pair (N.room hu) Q (pulse_inside N hu localB D) x
  rw [a] at t
  exact t

def ScaleBound (D : ℕ) (V : ℝ) (B : Op H) : Prop :=
  ∀ u, 0 < u → B ∈ N.ball (1/(2*u)) ∨ ‖B‖ ≤ V * weight D 0 u

include hE in
theorem lift_vacuum (unique : T.UniqueVacuum) (D : ℕ) :
    ∃ C : ℝ, 0 < C ∧ ∀ (V : ℝ), 0 ≤ V → ∀ B : Op H, Herm B → ScaleBound N D V B →
      (∀ v, 0 < v → ‖E (low v) (B T.vacuum)‖ ≤ V * weight D 0 v) →
      ∀ v, 0 < v → ‖truncate E B v‖ ≤ C * V * weight D 0 v := by
  obtain ⟨C,hC,k⟩ := uniform hE unique (chosenK D)
  have c := cost_pos D
  refine ⟨8 * (1 + C * cost D),by positivity,?_⟩
  intro V hv B h a b v p
  let F := triple hE B
  have r := weight_pos p 0 D
  suffices strength F D 0 ≤ 8 * (1 + C * cost D) * V by
    have t : ‖truncate E B v‖ ≤ F.N v := norm_le_pi_norm (F.field v) (0:Fin 3)
    exact t.trans (((all_scales (triple_bound hE B D) 0).2 v p).trans
      (mul_le_mul_of_nonneg_right this r.le))
  by_cases pos : 0 < strength F D 0
  · obtain ⟨u,x,hu,hx,slow,select⟩ := single_select hE B D pos
    let Q := jet T (spanTime D u) B (count D) 0
    have w := weight_pos hu 0 D
    apply le_of_mul_le_mul_right _ w
    apply select.trans
    rcases a u hu with loc|price
    · have g := (k u hu x _ _ hx.2 (pulse_pair N hu h loc x D) slow).trans
        (mul_le_mul_of_nonneg_left (single_vacuum hE hu hv b) hC.le)
      linarith only [g,mul_nonneg hv w.le]
    · have q := (Q.le_opNorm x).trans ((mul_le_of_le_one_right (norm_nonneg _) hx.2).trans
        ((norm_smoothed T (span_pos hu D) B _).trans price))
      change 8 * ‖Q x‖ ≤ _
      linarith only [q,mul_nonneg (mul_nonneg hC.le c.le) (mul_nonneg hv w.le)]
  exact (not_lt.mp pos).trans (by positivity)

#print axioms pulse_pair
#print axioms lift_vacuum
end StressCharge.Preparation
