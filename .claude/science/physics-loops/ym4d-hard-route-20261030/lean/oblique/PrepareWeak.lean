import PrepareProjection
import PrepareRoom
import PrepareTests

/-! Weak local input. Only a matrix-element identity against the
commutant is required. There need not be a bounded operator with
the specified columns. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Preparation
open StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
open ContinuousLinearMap
variable {T : HermitianScalarTheory H} {u : ℝ} {x w z : H}

def Outer (L : Room T u) (C : Op H) := ∀ A ∈ L.ops, Commute A C

theorem outer_mul (L : Room T u) (A B : Op H) (a : Outer L A) (b : Outer L B) :
    Outer L (A*B) := fun X h => (a X h).mul_right (b X h)

theorem outer_star (L : Room T u) (A : Op H) (a : Outer L A) : Outer L (adjoint A) := by
  intro B h
  have k := (a _ (L.star B h)).star_star
  simpa only [ContinuousLinearMap.star_eq_adjoint,adjoint_adjoint] using k

def WeakPair (T : HermitianScalarTheory H) (u : ℝ) (x w z : H) :=
  ∃ L : Room T u, ∀ b : RealVec4, (∀ j, |b j| ≤ 1/(4*u)) →
    ∀ C : Op H, Outer L C →
      ⟪C (act T b w),T.vacuum⟫_ℂ = ⟪C (act T b x),act T b z⟫_ℂ

theorem bounded_pair (L : Room T u) (B : Op H)
    (b : ∀ a : RealVec4, (∀ j, |a j| ≤ 1/(4*u)) → Inside L (move T a B)) (x : H) :
    WeakPair T u x (B x) (adjoint B T.vacuum) := by
  refine ⟨L,fun a ha C h => ?_⟩
  have e := congrArg (fun Q : Op H => Q (act T a x)) (b a ha C h).eq
  change move T a B (C (act T a x)) = C (move T a B (act T a x)) at e
  rw [move_apply,move_apply,← act_add,neg_add_cancel,act_zero] at e
  rw [← e,act_dual,act_vac,← adjoint_inner_right,act_dual T (-a),neg_neg]

theorem weak_detector (hu : 0 < u) (hx : ‖x‖ ≤ 1) (h : WeakPair T u x w z)
    {S : Finset Shift} (sm : ∀ b ∈ S, Tiny b) {r : ℝ} (hr : 0 < r) :
    ∃ R : Op H, ‖R‖ ≤ 1 ∧ Local T u (1-R) ∧ Cyclic T u (1-R) ∧
      reading (1-R) T.vacuum ≤ (S.card:ℝ) * (‖z‖ / r) ∧ Checks T S r u w R := by
  classical
  obtain ⟨L,p⟩ := h
  let W := fun b : S => act T (b.val u) w
  let X := fun b : S => (r:ℂ) • act T (b.val u) x
  let Z := fun b : S => (r:ℂ)⁻¹ • act T (b.val u) z
  let R := receiver (Outer L) W X
  have inside : Inside L (1-R) := fun _ k => (Commute.one_left _).sub_left
    (relation_commutes W X (outer_mul L) (outer_star L) k)
  have m : Herm (1-R) ∧ ‖1-R‖ ≤ 1 := receiver_other
  refine ⟨R,receiver_norm,inside.local_op m.1 m.2,inside.cyclic,?_,?_⟩
  · have e (b : S) (C : Op H) (hc : Outer L C) :
        ⟪C (W b),T.vacuum⟫_ℂ = ⟪C (X b),Z b⟫_ℂ := by
      unfold W X Z
      rw [p _ (sm b.val b.property u hu) C hc,map_smul,inner_smul_left,
        inner_smul_right,Complex.conj_ofReal,← mul_assoc,
        mul_inv_cancel₀ (Complex.ofReal_ne_zero.mpr hr.ne'),one_mul]
    have k : ‖(1-R) T.vacuum‖ ≤ ∑ i, ‖Z i‖ := receiver_bound e
    refine (le_abs_self _).trans ((re_unit T.norm_vacuum _).trans (k.trans_eq ?_))
    simp only [Z,norm_smul,act_iso,norm_inv,Complex.norm_real,
      Real.norm_of_nonneg hr.le,Finset.sum_const,Finset.card_univ,Fintype.card_coe,
      nsmul_eq_mul,div_eq_inv_mul]
  · intro b hb
    have a : ‖R (W ⟨b,hb⟩)‖ ≤ ‖X ⟨b,hb⟩‖ :=
      receiver_test (fun _ _ => Commute.one_right _) _
    apply a.trans
    rw [show X ⟨b,hb⟩ = (r:ℂ) • act T (b u) x from rfl,norm_smul,act_iso,
      Complex.norm_real,Real.norm_of_nonneg hr.le]
    exact mul_le_of_le_one_right hr.le hx

#print axioms bounded_pair
#print axioms weak_detector
end StressCharge.Preparation
