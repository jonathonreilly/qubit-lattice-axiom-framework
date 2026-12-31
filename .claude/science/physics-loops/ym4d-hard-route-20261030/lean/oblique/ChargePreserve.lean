import ChargeAverage

/-! Any real-linear reading of two operator columns constant throughout
the time window survives averaging. This covers the two orders in
the Ward identity, including conjugation in the first slot. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

variable {T : HermitianScalarTheory H} {Z : Type} [NormedAddCommGroup Z]
  [NormedSpace ℝ Z] [CompleteSpace Z] {r : ℝ} (hr : 0 < r)

theorem column (T : HermitianScalarTheory H) (L : H →L[ℝ] Z) (x : H)
    (B : BddOp H) (r t : ℝ) :
    L (orbit T (average T r B) t x) =
      r⁻¹ • ∫ u in t..t+r, L (orbit T B u x) := by
  have e : orbit T (average T r B) t x = r⁻¹ • orbit T (total T B r) t x := by
    simp only [orbit_apply,average,_root_.smul_apply,tick_smul]
  rw [e,map_smul,slide,L.intervalIntegral_comp_comm
    ((orbit_cont T B x).intervalIntegrable _ _)]

include hr in
theorem preserve (B : BddOp H) (L M : H →L[ℝ] Z) (x y : H) (z : Z) (k : ℕ)
    (h : ∀ u : ℝ, 0 ≤ u → u ≤ k*r →
      L (orbit T B u x) - M (orbit T B u y) = z) :
    L (jet T r B k 0 x) - M (jet T r B k 0 y) = z := by
  have all : ∀ j : ℕ, ∀ t : ℝ, 0 ≤ t → t+j*r ≤ k*r →
      L (orbit T (jet T r B j 0) t x) - M (orbit T (jet T r B j 0) t y) = z := by
    intro j
    induction j with
    | zero =>
      intro t ht b
      exact h t ht (by simpa using b)
    | succ j ih =>
      intro t ht b
      rw [jet,column,column,← smul_sub,← intervalIntegral.integral_sub
        (f := fun u => L (orbit T (jet T r B j 0) u x))
        (g := fun u => M (orbit T (jet T r B j 0) u y))
        ((L.continuous.comp (orbit_cont T _ x)).intervalIntegrable _ _)
        ((M.continuous.comp (orbit_cont T _ y)).intervalIntegrable _ _)]
      have e : Set.EqOn (fun u => L (orbit T (jet T r B j 0) u x) -
          M (orbit T (jet T r B j 0) u y)) (fun _ => z) (Set.uIcc t (t+r)) := by
        intro u hu
        rw [Set.uIcc_of_le (by linarith)] at hu
        push_cast at b
        exact ih u (ht.trans hu.1) (by linarith [hu.2])
      rw [intervalIntegral.integral_congr e,intervalIntegral.integral_const,
        add_sub_cancel_left,inv_smul_smul₀ hr.ne']
  simpa only [orbit_apply,neg_zero,tick_zero] using all k 0 le_rfl (by simp)

def left (v : H) : H →L[ℝ] ℂ :=
  ⟨⟨⟨fun x => ⟪x,v⟫_ℂ,fun _ _ => inner_add_left _ _ _⟩,by
    intro c x
    change ⟪c • x,v⟫_ℂ = c • ⟪x,v⟫_ℂ
    rw [← Complex.coe_smul,inner_smul_left,Complex.conj_ofReal,Complex.real_smul]⟩,
    continuous_id.inner continuous_const⟩

def right (T : HermitianScalarTheory H) (s : ℝ) (A : BddOp H) (x : H) : H →L[ℝ] ℂ :=
  ((innerSL ℂ x).comp
    (((shift T s).toContinuousLinearEquiv : H →L[ℂ] H).comp
      (A.comp ((shift T s).symm.toContinuousLinearEquiv : H →L[ℂ] H)))).restrictScalars ℝ

include hr in
theorem preserve_ward (B : BddOp H) (A : BddOp H) (x : H) (s : ℝ) (d : ℂ) (k : ℕ)
    (h : ∀ u : ℝ, 0 ≤ u → u ≤ k*r → response T x A s (orbit T B u) = d) :
    response T x A s (jet T r B k 0) = d := by
  let L := left (shift T s (A T.vacuum))
  let M := right T s A x
  have z : ∀ u : ℝ, 0 ≤ u → u ≤ k*r →
      L (orbit T B u x) - M (orbit T B u T.vacuum) = d / Complex.I := by
    intro u hu b
    rw [eq_div_iff Complex.I_ne_zero,mul_comm]
    exact h u hu b
  have v := preserve hr B L M x T.vacuum _ k z
  exact (mul_comm _ _).trans ((eq_div_iff Complex.I_ne_zero).mp v)

#print axioms column
#print axioms preserve
#print axioms preserve_ward
end StressCharge.Wightman
