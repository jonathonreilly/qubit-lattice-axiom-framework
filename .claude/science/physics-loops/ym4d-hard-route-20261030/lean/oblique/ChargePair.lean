import ChargeLayer

/-! Estimate an ordered matrix element and its increment as the cutoff
between the two fields is raised. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) {F : Corners E}
  {a b r u v : ℝ} {k : ℕ} {x y : H}

def pair (T : HermitianScalarTheory H) (A B : Layer E) (b r : ℝ) (k : ℕ)
    (x y : H) (u : ℝ) : ℂ :=
  ⟪jet T r (A.op u) k 0 (E (low b) x), B.op u (E (low b) y)⟫_ℂ

include hE in
theorem op_input (B : BddOp H) (b : ℝ) (x : H) :
    ‖B (E (low b) x)‖ ≤ ‖B‖ * ‖x‖ :=
  (B.le_opNorm _).trans (mul_le_mul_of_nonneg_left (shrink hE _ _) (norm_nonneg _))

include hE in
theorem pair_bound (A B : Layer E) (b : ℝ) (k : ℕ) (hr : 0 < r) (x y : H) (u : ℝ) :
    ‖pair T A B b r k x y u‖ ≤ ‖A.op u‖ * ‖B.op u‖ * ‖x‖ * ‖y‖ := by
  have q := (op_input hE (jet T r (A.op u) k 0) b x).trans
    (mul_le_mul_of_nonneg_right (norm_smoothed T hr _ _) (norm_nonneg _))
  refine (norm_inner_le_norm _ _).trans ((mul_le_mul q (op_input hE (B.op u) b y)
    (norm_nonneg _) (by positivity)).trans_eq ?_)
  ring

include hE in
theorem pair_step (A B : Layer E) (hb : 0 ≤ b) (h : b < u) (l : u ≤ v)
    (hr : 0 < r) (k : ℕ) (x y : H) :
    ‖pair T A B b r k x y v - pair T A B b r k x y u‖ ≤
      2 * (2/(r*(u-b)))^k * ‖A.op v‖ * ‖B.op v‖ * ‖x‖ * ‖y‖ := by
  have hu := hb.trans_lt h
  let z := jet T r (A.op v) k 0 (E (low b) x)
  let w := B.op v (E (low b) y)
  have p : ⟪E (low u) z,E (low u) w⟫_ℂ = ⟪E (low u) z,w⟫_ℂ := by
    have e := isAdjointOp_adjointOp (E (low u)) (E (low u) z) w
    rw [(hE.isPVM.isProj _).adjoint_self,nested hE (le_refl _)] at e
    exact e.symm
  have d : pair T A B b r k x y v - pair T A B b r k x y u =
      ⟪cross E u b (jet T r (A.op v) k 0) x,w⟫_ℂ := by
    rw [pair,pair,coherent_jet hE A k r hu l (nested hE h.le x),
      B.coherent u v hu l _ (nested hE h.le y), p, ← inner_sub_left]
    rfl
  rw [d]
  have q := ((cross E u b (jet T r (A.op v) k 0)).le_opNorm x).trans
    (mul_le_mul_of_nonneg_right (smoothed_cross hE _ hb h hr k) (norm_nonneg _))
  have t := sub_pos.mpr h
  refine (norm_inner_le_norm _ _).trans ((mul_le_mul q (op_input hE (B.op v) b y)
    (norm_nonneg _) (by positivity)).trans_eq ?_)
  ring

#print axioms op_input
#print axioms pair_bound
#print axioms pair_step
end StressCharge.Wightman
