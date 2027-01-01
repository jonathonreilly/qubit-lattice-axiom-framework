import ArmHigh

/-! A quadratic estimate on every high-energy tail. Its
constant depends on the rotation bound alone. -/
noncomputable section
open Filter Topology MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Preparation.Reserve
open StressCharge.Wightman
local notation "cut" => StressCharge.band

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) {F : Corners E} {D P j : ℕ} {C V : ℝ}

open StressCharge.Wightman.Pulse
variable {a b c : ℝ}

variable {A B : Layer E} {L : ℝ} (hb : 0 < b) (hL : 0 ≤ L)
  (cost : Cost F A B L) (high : ∀ v, b ≤ v → F.N v ≤ c * v^5)

include hE hb hL cost high in
theorem high_ordered (n D : ℕ) (x y : H) :
    ‖pair T A B b (2/b) (Wightman.order D) x y (height b n)‖ ≤
      5*L*c^2*(4*b)^10 * ‖x‖ * ‖y‖ := by
  let z := fun m => pair T A B b (2/b) (Wightman.order D) x y (height b m)
  have u : ‖z 0‖ ≤ L*c^2*(4*b)^10*‖x‖*‖y‖ := by
    apply (pair_bound hE A B b _ (by positivity : 0 < 2/b) x y _).trans
    apply mul_le_mul_of_nonneg_right _ (norm_nonneg _)
    apply mul_le_mul_of_nonneg_right _ (norm_nonneg _)
    have t := height_gt hb 0
    apply (cost _ (hb.trans t)).trans
    apply (mul_le_mul_of_nonneg_left
      (pow_le_pow_left₀ (norm_nonneg _) (high _ t.le) 2) hL).trans
    rw [mul_pow,← pow_mul,← mul_assoc]
    exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (hb.trans t).le
      (by rw [height,show R 0 = 1 by rfl]; linarith) _) (by positivity)
  have g : ∀ m, ‖z (m+1) - z m‖ ≤ 2*L*c^2*(4*b)^10*‖x‖*‖y‖ / R m :=
    fun m => (high_step hE hb hL cost high m D x y).trans_eq (by ring)
  exact (sum_dyadic (by positivity) u g n).trans_eq (by ring)

def coefficient (C : ℝ) := 10*C*2^5*4^10

include hE hb high in
theorem quadratic (hc : 0 ≤ C) (turn : Turns T F D C) :
    F.N b ≤ coefficient C * c^2 * b^5 := by
  let L := C * (2/b)^5
  have r : 0 < 2/b := by positivity
  have hl : 0 ≤ L := mul_nonneg hc (pow_pos r _).le
  suffices F.N b ≤ 2 * (5*L*c^2*(4*b)^10) from
    this.trans_eq (by unfold coefficient L; field_simp; ring)
  have t : 0 ≤ 2 * (5*L*c^2*(4*b)^10) := by positivity
  apply (pi_norm_le_iff_of_nonneg t).mpr
  intro e
  obtain ⟨M,d,p,h⟩ := turn _ r e
  refine inner_bound _ t fun x y => ?_
  apply le_of_tendsto (((h _ hb x y).comp (height_limit hb)).norm)
  filter_upwards with n
  have g := high_ordered hE hb hl (M.cost F d p) high n D
  simp only [Function.comp_apply,bracket,norm_mul,Complex.norm_I,one_mul]
  refine (norm_sub_le _ _).trans ?_
  rw [norm_star]
  exact (add_le_add (g x y) (g y x)).trans_eq (by ring)

#print axioms high_ordered
#print axioms quadratic
end StressCharge.Preparation.Reserve
