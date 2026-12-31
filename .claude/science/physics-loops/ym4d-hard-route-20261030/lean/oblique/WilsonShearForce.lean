import WilsonShearFourth
import WilsonPlaneQuadratic
import WilsonPlaneOriented

/-! The signed finite difference of the upper action. Its sum
with its reflection controls the fourth moment by Haar invariance
of the two changes of variables. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

namespace Wall
local notation "R" => Time.reflect (G:=G) (N:=N) 0
variable {B : ℕ}

open Information Information.Junction Overlap.Two
variable (d : Step) (j : Fin 3) {i : Fin 4} (hi : i ≠ 2) (per : N = 2*B)

def shifted (B : ℕ) (i : Fin 4) (U : Field G N) (s : Bool) :=
  piece B U - piece B (changeLinks (Tangent.moveLeg d j i s) 0 U)

def arm (B : ℕ) (i : Fin 4) (U : Field G N) :=
  β * (shifted d j B i U true - shifted d j B i U false)/2

theorem arm_cont : Continuous (arm (N:=N) β d j B i) := by
  have c (s) : Continuous (fun U : Field G N => shifted d j B i U s) :=
    (piece_cont B).sub ((piece_cont B).comp (change_cont _ _))
  exact (continuous_const.mul ((c true).sub (c false))).div_const _

include per in
theorem arm_reads : reads B (arm (N:=N) β d j B i) := by
  intro U V e
  have a (s) : shifted d j B i U s = shifted d j B i V s := by
    unfold shifted
    refine congrArg₂ (· - ·) (piece_reads per U V e) (piece_reads per _ _ ?_)
    intro x k h
    simp only [changeLinks,e x k h]
  simp only [arm,a]

omit [NeZero N] in
include hi in
theorem commute (r : SU) (U : Field G N) :
    changeLinks (Temporal.leg i r) 0 (R U) = R (changeLinks (Temporal.leg i r) 0 U) := by
  funext x a
  have z : rev (0:ZMod N) 0 = 0 := Time.fixed 0 rfl
  have e : rev (0:ZMod N) x = 0 ↔ x = 0 :=
    ⟨fun h => by rw [← twice 0 x,h,z],fun h => h ▸ z⟩
  by_cases h : a = 2
  · subst a
    simp [Time.reflect,invert,perm,changeLinks,Temporal.leg,Ne.symm hi]
  simp [Time.reflect,invert,perm,changeLinks,h,e]

include hi per
theorem together (U : Field G N) :
    arm β d j B i U + arm β d j B i (R U) =
      β * (Tangent.change d j i 0 U true - Tangent.change d j i 0 U false)/2 := by
  have a (s) : shifted d j B i U s + shifted d j B i (R U) s =
      Tangent.change d j i 0 U s := by
    unfold shifted Tangent.change Tangent.moveLeg
    rw [commute hi,← join per U,← join per (changeLinks _ _ U)]
    ring
  rw [← a,← a]
  unfold arm
  ring

omit hi per in
theorem fourth_exp (a b : ℝ) (h : -2 ≤ a+b) :
    ((a-b)/2)^4 ≤ 72 * (Real.exp a + Real.exp b) := by
  have e : |(a-b)/2| ≤ max a b + 1 := by
    rw [abs_le]
    constructor <;> linarith only [h,le_max_left a b,le_max_right a b]
  have k := (Real.pow_div_factorial_le_exp _ (abs_nonneg ((a-b)/2)) 4).trans
    (Real.exp_le_exp.mpr e)
  rw [Real.exp_add] at k
  norm_num [Nat.factorial,even_two,show |(a-b)/2|^4 = ((a-b)/2)^4 from
    Even.pow_abs (by decide : Even 4) _] at k
  have m : Real.exp (max a b) ≤ Real.exp a + Real.exp b := by
    rcases le_total a b with l|l
    · rw [max_eq_right l]; exact le_add_of_nonneg_left (Real.exp_pos _).le
    rw [max_eq_left l]; exact le_add_of_nonneg_right (Real.exp_pos _).le
  linarith only [k,m,mul_le_mul_of_nonneg_left
    (show Real.exp 1 ≤ 3 by linarith only [Real.exp_one_lt_d9]) (Real.exp_pos (max a b)).le]

theorem force_bound (dy : 0 < d.y) (bp : 0 < β) (fit : 80 * β * d.y^2 ≤ 1) :
    (∫ U, (arm β d j B i U + arm β d j B i (R U))^4 ∂law G N β) ≤ 144 := by
  let w (s) : Obs G N := Junction.relative ct β (Tangent.moveLeg d j i s) 0
  have a (U : Field G N) : (arm β d j B i U + arm β d j B i (R U))^4 ≤
      72 * (w true U + w false U) := by
    rw [together β d j hi per]
    have n := NeZero.pos N
    have b := abs_le.mp (Tangent.bounds d j dy i 0 U (by omega)).2
    simp only [w,Tangent.weight_ratio,mul_sub]
    exact fourth_exp _ _ (by linarith only [mul_le_mul_of_nonneg_left b.1 bp.le,fit])
  have c := arm_cont (N:=N) (B:=B) (i:=i) β d j
  have k : Integrable (fun U => (arm β d j B i U + arm β d j B i (R U))^4)
      (law G N β) := ((c.add (c.comp rev_cont)).pow 4).integrable_of_hasCompactSupport
        (HasCompactSupport.of_compactSpace _)
  have v (s) : Integrable (w s) (law G N β) := (w s).continuous.integrable_of_hasCompactSupport
    (HasCompactSupport.of_compactSpace _)
  have z := integral_mono k (((v true).add (v false)).const_mul 72) (fun U => a U)
  simp only [Pi.add_apply] at z
  rw [integral_const_mul,integral_add (v true) (v false)] at z
  simp only [w,mean_relative] at z
  linarith only [z]

#print axioms together
#print axioms force_bound
end Wall
end ObliqueWilson.Time.Shear
