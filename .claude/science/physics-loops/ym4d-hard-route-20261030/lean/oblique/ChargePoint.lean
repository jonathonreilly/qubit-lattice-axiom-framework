import ChargeWardWindow

/-! Point fields compressed on both sides by the full energy projection.
No bounded point operator on the whole spectrum is presumed. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E)

structure Corners (E : FourBorelSet → BddOp H) where
  field : ℝ → Fin 3 → BddOp H
  compress : ∀ a b, 0 < a → a ≤ b → ∀ i x,
    field a i x = E (low a) (field b i (E (low a) x))

variable {F : Corners E}

def Corners.N (F : Corners E) (a : ℝ) := ‖F.field a‖

include hE in
theorem increasing (F : Corners E) (a b : ℝ) (ha : 0 < a) (h : a ≤ b) :
    F.N a ≤ F.N b := by
  apply (pi_norm_le_iff_of_nonneg (norm_nonneg _)).mpr
  intro i
  refine ContinuousLinearMap.opNorm_le_bound _ (norm_nonneg _) fun x => ?_
  rw [F.compress a b ha h i x]
  refine (shrink hE _ _).trans (((F.field b i).le_opNorm _).trans ?_)
  exact mul_le_mul (norm_le_pi_norm _ _) (shrink hE _ _) (norm_nonneg _) (norm_nonneg _)

/-- Only a bounded extension from energy-bounded inputs is needed.
Every finite output cutoff above the input cutoff sees the same smear. -/
structure Implements (T : HermitianScalarTheory H) (E : FourBorelSet → BddOp H)
    (F : Corners E) where
  W : ∀ b : ℝ, 0 < b → Window T E b
  smear : ∀ b (hb : 0 < b) n, ∃ f : Fin 3 → RealVec4 → ℂ,
    (∀ i, Integrable (f i)) ∧ ∀ a, b < a → ∀ x, E (low b) x = x →
    E (low a) ((W b hb).charge n x) =
      ∑ i, ∫ z : RealVec4, f i z • T.rep (pureTranslation z)
        (F.field a i ((T.rep (pureTranslation z)).symm x))

variable (I : Implements T E F)

include hE I in
theorem exclude_inner {a b : ℝ} (hb : 0 < b) (h : b < a) (z : F.N a = 0) :
    E (band b) = 0 := by
  apply window_exclude hE (I.W b hb) hb h
  intro n x hx
  obtain ⟨f,_,q⟩ := I.smear b hb n
  have zero : F.field a = 0 := norm_eq_zero.mp z
  rw [q a h x hx]
  simp [zero]

include hE in
theorem exhaust (a : ℝ) (h : ∀ b, 0 < b → b < a → E (band b) = 0) :
    E (band a) = 0 := by
  ext x
  apply (project_iff hE _ x).mpr
  let r (n : ℕ) : ℝ := a - 1/(n+1 : ℝ)
  have q : ∀ᵐ p ∂diagPos hE.isPVM x, ∀ n : ℕ, p ∉ (band (r n)).1 := by
    apply ae_all_iff.mpr
    intro n
    by_cases hr : 0 < r n
    · apply (project_iff hE _ x).mp
      rw [h _ hr (sub_lt_self _ (by positivity))]
      rfl
    · exact Eventually.of_forall fun _ hp => hr (lt_trans hp.1 hp.2)
  filter_upwards [q] with p hp
  intro ha
  obtain ⟨n,hn⟩ := exists_nat_one_div_lt (sub_pos.mpr
    (show p 0 < a from ha.2))
  exact hp n ⟨ha.1,show p 0 < r n by unfold r; linarith⟩

include hE I in
theorem exclude {a : ℝ} (z : F.N a = 0) : E (band a) = 0 :=
  exhaust hE a fun _ hb h => exclude_inner hE I hb h z

#print axioms increasing
#print axioms exclude_inner
#print axioms exhaust
#print axioms exclude
end StressCharge.Wightman
