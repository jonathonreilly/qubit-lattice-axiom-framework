import RadiusStable

/-! An exterior function can serve as a random bound for a
multiplier that reads the changed links. Its squared norm
charges at most six times in the diagonal estimate. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Spatial
open Response.Screen
variable (p : Face N) (i : Move)

variable {e h : Obs G N}

theorem dominated (b : ∀ U, |h U| ≤ e U) : Q β h ≤ Q β e := by
  let μ := law G N β
  refine integral_mono (mul_int μ h h) (mul_int μ e e) fun U => ?_
  rw [← sq,← sq,← sq_abs (h U)]
  exact pow_le_pow_left₀ (abs_nonneg _) (b U) _

theorem envelope (k : Response.outside p e) (b : ∀ U, |h U| ≤ e U) :
    diagonal β p i h ≤ 6*Q β e := by
  have a := dominated β b
  have d : Q β (moved β p i h) ≤ Q β e := by
    apply dominated
    intro U
    exact (b (rot β p i U)).trans_eq (k U _ (unchanged _ _ _ _ _ U)).symm
  have t : Q β (Screen.jump β p i h) ≤ 4*Q β e :=
    (Response.two (law G N β) h _ a d).2
  rw [diagonal]
  linarith only [t,d]

def signed (g e : Obs G N) (ε : ℝ) (hp : 0 < ε) : Obs G N :=
  ⟨fun U => g U / (|g U|+ε)*e U,
    (g.continuous.div (g.continuous.abs.add continuous_const)
      (fun _ => (add_pos_of_nonneg_of_pos (abs_nonneg _) hp).ne')).mul e.continuous⟩

variable {A : Region N} {ε : ℝ} (hp : 0 < ε)

omit [NeZero N] in
theorem signed_reads (k : A.reads h) (l : A.reads e) : A.reads (signed h e ε hp) := by
  intro U V
  simp only [signed,ContinuousMap.coe_mk,k U V,l U V]

omit [NeZero N] in
theorem signed_le (g : Obs G N) (z : ∀ U, 0 ≤ e U) (U) : |signed g e ε hp U| ≤ e U := by
  have p := add_pos_of_nonneg_of_pos (abs_nonneg (g U)) hp
  simp only [signed,ContinuousMap.coe_mk,abs_mul,abs_div,abs_of_pos p,abs_of_nonneg (z U)]
  exact mul_le_of_le_one_left (z U) ((div_le_one p).mpr (le_add_of_nonneg_right hp.le))

theorem signed_lower (g : Obs G N) (z : ∀ U, 0 ≤ e U) :
    bil β e |g| ≤ bil β (signed g e ε hp) g + ε * ∫ U, e U ∂law G N β := by
  let μ := law G N β
  have c := (integrable μ e.continuous).const_mul ε
  have l := mul_int μ g (signed g e ε hp)
  rw [← integral_const_mul]
  change _ ≤ (∫ U, g U * signed g e ε hp U ∂μ) + ∫ U, ε*e U ∂μ
  rw [← integral_add l c]
  refine integral_mono (mul_int μ |g| e) (l.add c) fun U => ?_
  have p := add_pos_of_nonneg_of_pos (abs_nonneg (g U)) hp
  have a : |g U| ≤ g U * (g U/(|g U|+ε)) + ε := by
    field_simp
    nlinarith only [sq_abs (g U),sq_nonneg ε]
  change |g U| * e U ≤ g U * (g U / (|g U|+ε)*e U) + ε*e U
  rw [← mul_assoc,← add_mul]
  exact mul_le_mul_of_nonneg_right a (z U)

#print axioms dominated
#print axioms envelope
#print axioms signed_reads
#print axioms signed_le
#print axioms signed_lower
end Spatial
end ObliqueWilson.Time.Staple.Radius
