import ChargeOrders

/-! Locality and a gap on a single vacuum vector force a vanishing
operator corner. Here the differentiability of each explicit order
on its own half is kept separate from locality. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

open StressCharge.Annulus
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E)

variable {x y : H} {z : ℂ} {s b a M t : ℝ}
open HilbertToolkit

include hE in
theorem bottom_bound (Q : BddOp H) (x y : H) (ht : 0 < t) (h : t*b ≤ 1/2)
    (n : ℕ) (e : Edge z) (hz : z.im ≤ 0) :
    ‖bottom E b (n*t) Q x y z‖ ≤
      ‖x‖ * (‖adjointOp Q‖ * ‖y‖) * Real.exp (-4*n*angle z) := by
  have q := tube_norm hE (by positivity : 0 ≤ n*t) (by simpa using hz : 0 ≤ (-z).im) y
  have r := ((adjointOp Q).le_opNorm _).trans (mul_le_mul_of_nonneg_left q (norm_nonneg _))
  have m := (masked_norm hE ht h n hz e _).trans
    (mul_le_mul_of_nonneg_left r (Real.exp_pos _).le)
  exact (norm_inner_le_norm _ _).trans ((mul_le_mul_of_nonneg_left m
    (norm_nonneg x)).trans_eq (by ring))

include hE in
theorem top_bound (A : BddOp H) (x : H) (ht : 0 < t) (hM : t*M = 512)
    (n : ℕ) (e : Edge z) (hz : 0 ≤ z.im) {w : H} (hw : E (low M) w = 0) (b : ℝ) :
    ‖topOrder E b (n*t) A x w z‖ ≤
      ‖x‖ * (‖A‖ * ‖w‖) * Real.exp (-64*n*angle z) := by
  have q := tube_high hE ht hM n hz e hw
  have r := (A.le_opNorm _).trans (mul_le_mul_of_nonneg_left q (norm_nonneg _))
  have d := (shrink hE (low b) _).trans r
  have m := (tube_norm hE (by positivity : 0 ≤ n*t) (by simp : 0 ≤ Complex.I.im) _).trans d
  exact (norm_inner_le_norm _ _).trans ((mul_le_mul_of_nonneg_left m
    (norm_nonneg x)).trans_eq (by ring))

def RegularPair (T : HermitianScalarTheory H) (E : FourBorelSet → BddOp H)
    (b : ℝ) (Q A : BddOp H) : Prop :=
  ∀ s : ℝ, 0 < s → ∀ x : H,
    DifferentiableOn ℂ (bottom E b s Q x (A T.vacuum)) south ∧
    DifferentiableOn ℂ (topOrder E b s A x (Q T.vacuum)) north

def LocalColumn (T : HermitianScalarTheory H) (E : FourBorelSet → BddOp H)
    (b : ℝ) (Q : BddOp H) : Prop :=
  Dense {y | ∃ A : BddOp H, y = A T.vacuum ∧ LocalPair T E b Q A ∧ RegularPair T E b Q A}

include hE in
theorem continue_pair {Q A : BddOp H} (ht : 0 < t) (hM : t*M = 512) (h : t*b ≤ 1/2)
    (hx : E (low b) x = x) (hv : E (low M) (Q T.vacuum) = 0)
    (l : LocalPair T E b Q A) (r : RegularPair T E b Q A) :
    Continuations E t (Q x) (A T.vacuum) := by
  let L := ‖x‖ * (‖adjointOp Q‖ * ‖A T.vacuum‖)
  let U := ‖x‖ * (‖A‖ * ‖Q T.vacuum‖)
  refine ⟨max L U,le_max_of_le_left (by unfold L; positivity),?_⟩
  filter_upwards [local_seam hE l ht x,eventually_gt_atTop 0] with n dn hn
  obtain ⟨s,d⟩ := r (n*t) (by positivity) x
  exact ⟨_,_,s,d,dn,at_center hE Q hx _ n t,
    fun _ e hz => (bottom_bound hE Q x _ ht h n e hz).trans
      (mul_le_mul_of_nonneg_right (le_max_left _ _) (Real.exp_pos _).le),
    fun _ e hz => (top_bound hE A x ht hM n e hz hv b).trans
      (mul_le_mul_of_nonneg_right (le_max_right _ _) (Real.exp_pos _).le)⟩

include hE in
theorem local_corner {Q : BddOp H} (hm : 0 < M) (hb : b ≤ M/1024)
    (l : LocalColumn T E b Q) (hv : E (low M) (Q T.vacuum) = 0)
    (hx : E (low b) x = x) :
    E (low (M/1024)) (Q x) = 0 := by
  have ht : 0 < 512/M := by positivity
  have e : 512/M * (M/1024) = 1/2 := by field_simp; norm_num
  apply separation hE ht e.le
  apply l.mono
  rintro _ ⟨A,rfl,p,r⟩
  exact continue_pair hE ht (div_mul_cancel₀ _ hm.ne')
    ((mul_le_mul_of_nonneg_left hb ht.le).trans e.le) hx hv p r

#print axioms bottom_bound
#print axioms top_bound
#print axioms continue_pair
#print axioms local_corner
end StressCharge.Wightman
