import RadiusTailSpread

/-! Normalize the actual Wilson clover by the raw reading at time one. Division by zero returns zero. All later readings to the middle of the box are bounded without matching. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Channel
open Shear.Smear Shear.Probe Shear.Probe.LocalTime Filter Topology
variable (L : Mesh)

def base (n : ℕ) := L.t n 1
def unit (n : ℕ) := Averages.raw L n (base L n)
def value (n k : ℕ) := (unit L n)⁻¹ * Averages.raw L n k

variable {n a b : ℕ}

theorem raw_nn (lo : 8 ≤ a) (hi : a ≤ L.B n+1) : 0 ≤ Averages.raw L n a :=
  LinkMirror.sign_all _ (N:=side L n) (B:=L.B n+1) rfl (L.bp n)
    Shear.gauge_invariant Shear.odd lo (by unfold side; omega)

theorem scale_nn (lo : 8 ≤ base L n) (hi : base L n ≤ L.B n+1) :
    0 ≤ (unit L n)⁻¹ := inv_nonneg.mpr (raw_nn L lo hi)

variable (lo : 8 ≤ base L n) (ba : base L n ≤ a) (ab : a ≤ b) (hi : b ≤ L.B n+1)
include lo ba ab hi

theorem down : value L n b ≤ value L n a :=
  mul_le_mul_of_nonneg_left (Averages.order_raw L (by omega) ab hi) (scale_nn L lo (by omega))

theorem mid : value L n b ^ 2 ≤ value L n a * value L n (2*b-a) := by
  have m : Averages.raw L n b ^ 2 ≤ Averages.raw L n a * Averages.raw L n (2*b-a) :=
    LinkMirror.midpoint _ (B:=L.B n+1) rfl (L.bp n) Shear.gauge_invariant Shear.odd
      (by omega) ab (by unfold side; omega)
  unfold value
  rw [mul_pow,mul_mul_mul_comm (unit L n)⁻¹ (Averages.raw L n a),← sq]
  exact mul_le_mul_of_nonneg_left m (sq_nonneg _)

omit ab hi in
theorem in_unit (room : a ≤ L.B n+1) : value L n a ∈ Set.Icc (0:ℝ) 1 := by
  have z := scale_nn L lo (ba.trans room)
  refine ⟨mul_nonneg z (raw_nn L (lo.trans ba) room),(down L lo le_rfl ba room).trans ?_⟩
  change (unit L n)⁻¹ * unit L n ≤ 1
  by_cases h : unit L n = 0
  · simp [h]
  rw [inv_mul_cancel₀ h]

#print axioms raw_nn
#print axioms scale_nn
#print axioms down
#print axioms mid
#print axioms in_unit
end Channel
end ObliqueWilson.Time.Staple.Radius
