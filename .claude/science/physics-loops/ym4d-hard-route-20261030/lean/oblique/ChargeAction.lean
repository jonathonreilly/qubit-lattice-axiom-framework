import ChargeTail

/-! The spatial Ward identity is an assumption. The commutator uses
both orders. Only the charge on bounded-energy inputs is needed. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E)

def shift (T : HermitianScalarTheory H) (s : ℝ) := T.rep (pureTranslation (space s))

theorem shift_zero (x : H) : shift T 0 x = x := by
  have k : space 0 = time 0 := by ext i; fin_cases i <;> simp [space,time]
  rw [shift,k]
  exact tick_zero x

def reading (T : HermitianScalarTheory H) (x : H) (A : BddOp H) (s : ℝ) :=
  ⟪x,shift T s (A T.vacuum)⟫_ℂ

def response (T : HermitianScalarTheory H) (x : H) (A : BddOp H) (s : ℝ)
    (Q : BddOp H) : ℂ :=
  Complex.I * (⟪Q x,shift T s (A T.vacuum)⟫_ℂ -
    ⟪x,shift T s (A ((shift T s).symm (Q T.vacuum)))⟫_ℂ)

structure Action (T : HermitianScalarTheory H) (E : FourBorelSet → BddOp H)
    (b : ℝ) (F : Smears T) where
  localOps : Set (BddOp H)
  cyclic : Dense ((fun A : BddOp H => A T.vacuum) '' localOps)
  ward : ∀ x, E (band b) x = x → ∀ A ∈ localOps, ∀ s : ℝ, ∃ d : ℂ,
    HasDerivAt (reading T x A) d s ∧
      Tendsto (fun n => response T x A s (F.Q n 0)) atTop (𝓝 d)

variable {b : ℝ} {F : Smears T} (W : Action T E b F)

theorem response_zero (s : ℝ) (x : H) (A : BddOp H)
    (hx : Tendsto (fun n => F.Q n 0 x) atTop (𝓝 0))
    (hv : Tendsto (fun n => F.Q n 0 T.vacuum) atTop (𝓝 0)) :
    Tendsto (fun n => response T x A s (F.Q n 0)) atTop (𝓝 0) := by
  have f := (shift T s).symm.continuous.continuousAt.tendsto.comp hv
  have g := (shift T s).continuous.continuousAt.tendsto.comp
    (A.continuous.continuousAt.tendsto.comp f)
  have i := hx.inner (𝕜 := ℂ) (tendsto_const_nhds (x := shift T s (A T.vacuum)))
  have j := (tendsto_const_nhds (x := x)).inner (𝕜 := ℂ) g
  simpa only [Function.comp_def,map_zero,inner_zero_left,inner_zero_right,sub_zero,
    mul_zero,response] using (i.sub j).const_mul Complex.I

include W in
theorem fixed_space {x : H} (hx : E (band b) x = x)
    (qx : Tendsto (fun n => F.Q n 0 x) atTop (𝓝 0))
    (qv : Tendsto (fun n => F.Q n 0 T.vacuum) atTop (𝓝 0)) (s : ℝ) :
    shift T s x = x := by
  have eq : ∀ y : H, ⟪x,shift T s y⟫_ℂ = ⟪x,y⟫_ℂ := by
    have c : Continuous (fun y => ⟪x,shift T s y⟫_ℂ) :=
      continuous_const.inner (shift T s).continuous
    have u : Continuous (fun y : H => ⟪x,y⟫_ℂ) := continuous_const.inner continuous_id
    intro y
    refine closure_minimal ?_ (isClosed_eq c u) (W.cyclic y)
    rintro _ ⟨A,hA,rfl⟩
    have h : ∀ t, HasDerivAt (reading T x A) 0 t := by
      intro t
      obtain ⟨d,l,k⟩ := W.ward x hx A hA t
      rwa [tendsto_nhds_unique k (response_zero t x A qx qv)] at l
    have r := is_const_of_deriv_eq_zero (fun t => (h t).differentiableAt)
      (fun t => (h t).deriv) s 0
    simpa only [reading,shift_zero,Set.mem_ofPred_eq] using r
  apply ext_inner_right ℂ
  intro y
  obtain ⟨z,rfl⟩ := (shift T s).surjective y
  rw [LinearIsometryEquiv.inner_map_map,eq z]

include W hE in
theorem exclude_band {a : ℝ} (hb : 0 < b) (sep : b < a)
    (small : ∀ n, ∀ x, E (low b) x = x → E (low a) (F.Q n 0 x) = 0) :
    E (band b) = 0 := by
  apply empty_band hE
  intro x hx
  have incl : (band b).1 ⊆ (low b).1 := by
    intro p hp
    change 0 < p 0 ∧ p 0 < b at hp
    exact show |p 0| ≤ b by rw [abs_of_pos hp.1]; exact hp.2.le
  have l : E (low b) x = x := by
    simpa only [hx] using subproject hE incl x
  exact fixed_space W hx (both_tails hE F hb.le sep small l)
    (both_tails hE F hb.le sep small (vacuum_low hE hb))

#print axioms response_zero
#print axioms fixed_space
#print axioms exclude_band
end StressCharge.Wightman
