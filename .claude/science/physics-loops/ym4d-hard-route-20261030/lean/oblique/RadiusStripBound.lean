import RadiusStripMirror

/-! Control the exponential moment of a single cell by the pressure on a whole periodic line. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Board
open Columns
variable {B : ℕ}

def lm (f : Field G N → ℝ) := Real.log (∫ U, Real.exp (f U) ∂law G N β)

theorem lm_le {f g : Field G N → ℝ} (a : Continuous f) (b : Continuous g)
    (h : ∀ U, f U ≤ g U) : lm β f ≤ lm β g := by
  have i := (Real.continuous_exp.comp a).integrable_of_hasCompactSupport (μ:=law G N β) (HasCompactSupport.of_compactSpace _)
  have p : 0 < ∫ U, Real.exp (f U) ∂law G N β := by
    apply (integral_pos_iff_support_of_nonneg (fun _ => (Real.exp_pos _).le) i).mpr
    rw [show Function.support (fun U => Real.exp (f U)) = Set.univ from
      Set.eq_univ_of_forall (fun _ => (Real.exp_pos _).ne'),measure_univ]
    exact zero_lt_one
  exact Real.log_le_log p (integral_mono i
    ((Real.continuous_exp.comp b).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))
    fun U => Real.exp_le_exp.mpr (h U))

theorem sum_period (u : ZMod N → ℝ) : ∑ k ∈ range N, u k = ∑ t, u t := by
  apply sum_bij' (fun (i : ℕ) _ => (i:ZMod N)) (fun (r : ZMod N) _ => r.val)
  · exact fun _ _ => mem_univ _
  · exact fun r _ => mem_range.mpr r.val_lt
  · exact fun _ hi => ZMod.val_natCast_of_lt (mem_range.mp hi)
  · exact fun r _ => ZMod.natCast_zmod_val r
  · exact fun _ _ => rfl

variable {Y : SumField N} (d : Fits B Y) (per : N = 2*B)
include d per

theorem along_line :
    (N:ℝ) * lm β (Y 0) ≤ lm β (fun U => ∑ t, Y t U) := by
  let H (n : ℕ) := Real.log (cost β Y n)
  have z : H 0 = 0 := by simp [H,cost,run]
  have p := NeZero.pos N
  have g : 2*H 1 ≤ H 0 + H 2 :=
    mirror_log β d per (a:=0) (b:=1) (by omega) (by omega)
  have step (i : ℕ) (hi : i < B) : 2*H 1 ≤ H (2*(i+1)) - H (2*i) := by
    induction i with
    | zero => norm_num; linarith only [z,g]
    | succ i ih =>
      have a : 2*H (2*(i+1)) ≤ H (2*i) + H (2*(i+1+1)) := by
        simpa only [show i+(i+1+1) = 2*(i+1) by omega] using
          mirror_log β d per (a:=i) (b:=i+1+1) (by omega) (by omega)
      linarith only [a,ih (by omega)]
  have k (i : ℕ) (hi : i ≤ B) : (2:ℝ)*i*H 1 ≤ H (2*i) := by
    induction i with
    | zero => simp [z]
    | succ i ih =>
      rw [Nat.cast_succ]
      linarith only [ih (by omega),step i (by omega)]
  have e : H 1 = lm β (Y 0) := by simp [H,lm,cost,run]
  have t : H N = lm β (fun U => ∑ r, Y r U) := by
    have r (U) := sum_period (fun t => Y t U)
    simp only [H,lm,cost,run,r]
  rw [← e,← t]
  have r := k B le_rfl
  rw [← per,← Nat.cast_two (R:=ℝ),← Nat.cast_mul,← per] at r
  exact r

#print axioms lm_le
#print axioms sum_period
#print axioms along_line
end Board
end ObliqueWilson.Time.Staple.Radius
