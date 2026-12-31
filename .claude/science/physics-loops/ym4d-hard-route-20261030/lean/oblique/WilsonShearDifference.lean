import WilsonShearUniform

/-! The centered action difference along one link is exactly
linear in the sine of the angle. Normalize at sine one. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

namespace Ward
open Information Information.Junction Overlap.Two
local notation "R" => Time.reflect (G:=G) (N:=N) 0
variable {B : ℕ} (per : N = 2*B) (d : Step) (j : Fin 3) (i : Fin 4)

def unit : Step := ⟨0,1,by norm_num,by norm_num,by norm_num⟩

def act (s : Bool) := changeLinks (N:=N) (Tangent.moveLeg d j i s) 0

def score (U : Field G N) :=
  β * (Tangent.change unit j i 0 U true - Tangent.change unit j i 0 U false)/2

theorem score_cont : Continuous (score (N:=N) β j i) := by
  have c : Continuous (fun U : Field G N => action G U) :=
    continuous_finsetSum _ fun p _ => face_cont G ct p
  have a (s) : Continuous (fun U : Field G N => Tangent.change unit j i 0 U s) :=
    c.sub (c.comp (change_cont _ _))
  exact (continuous_const.mul ((a true).sub (a false))).div_const _

omit [NeZero N] in
theorem inverse_act (s : Bool) (U : Field G N) :
    act d j i (!s) (act d j i s U) = U := by
  funext x a
  have e : Tangent.moveLeg d j i (!s) a = (Tangent.moveLeg d j i s a)⁻¹ := by
    by_cases h : a = i
    · have v (t) : Tangent.moveLeg d j i t a = (spin d j t : G.Carrier) := if_pos h
      rw [v,v]
      exact (Response.inverse d j s).symm
    simp [Tangent.moveLeg,Temporal.leg,h]
  by_cases a : x = 0 <;> simp [act,changeLinks,a,e]

theorem hom (hn : 2 ≤ N) (U : Field G N) :
    β * Tangent.change d j i 0 U true - β * Tangent.change d j i 0 U false =
      2*d.y * score β j i U := by
  have h (p : Face N) :
      Tangent.shift d j 0 i p U true - Tangent.shift d j 0 i p U false =
      d.y * (Tangent.shift unit j 0 i p U true - Tangent.shift unit j 0 i p U false) := by
    by_cases hit : Temporal.hit 0 i p
    · obtain ⟨t,e⟩ := Tangent.at_leg 0 i p U hn hit
      simp only [Tangent.shift,e,Response.linear,Bool.false_eq_true,↓reduceIte,
        show unit.y = 1 from rfl]
      ring
    simp only [Tangent.shift,Tangent.energyAfter,Temporal.unchanged 0 _ hit,sub_self,mul_zero]
  rw [← mul_sub,score,Tangent.local_sum,Tangent.local_sum,Tangent.local_sum,Tangent.local_sum,
    ← sum_sub_distrib,← sum_sub_distrib]
  simp_rw [h]
  rw [← mul_sum]
  ring

theorem ratio (s : Bool) (f : Obs G N) :
    (∫ U, Junction.relative ct β (Tangent.moveLeg d j i s) 0 U * f U ∂law G N β) =
      ∫ U, f (act d j i (!s) U) ∂law G N β := by
  rw [law_int ct,law_int ct,← change_int (Tangent.moveLeg d j i s) 0
    (fun U => weight β U * f (act d j i (!s) U))]
  refine congrArg (fun x : ℝ => x / (∫ U : Field G N, weight β U ∂base G N)) ?_
  apply integral_congr_ae
  filter_upwards with U
  change weight β U * (weight β (act d j i s U) / weight β U * f U) =
    weight β (act d j i s U) * f (act d j i (!s) (act d j i s U))
  have nz : weight β U ≠ 0 := (Real.exp_pos _).ne'
  rw [inverse_act,← mul_assoc,mul_div_cancel₀ _ nz]

theorem approx (hn : 2 ≤ N) (bp : 0 ≤ β) (dy : 0 < d.y)
    (small : 160 * (β*d.y) ≤ 1) (U : Field G N) :
    |Junction.relative ct β (Tangent.moveLeg d j i true) 0 U -
      Junction.relative ct β (Tangent.moveLeg d j i false) 0 U - 2*d.y*score β j i U| ≤
        2*(160*(β*d.y))^2 := by
  let a s := β * Tangent.change d j i 0 U s
  have e (s) : |Real.exp (a s) - 1 - a s| ≤ (160*(β*d.y))^2 := by
    have h : |a s| ≤ 160*(β*d.y) := by
      unfold a
      rw [abs_mul,abs_of_nonneg bp]
      linarith only [mul_le_mul_of_nonneg_left ((Tangent.bounds d j dy i 0 U hn).1 s) bp]
    apply (Real.abs_exp_sub_one_sub_id_le (h.trans small)).trans
    simpa only [sq_abs] using pow_le_pow_left₀ (abs_nonneg _) h 2
  rw [Tangent.weight_ratio,Tangent.weight_ratio,← hom β d j i hn]
  unfold a at e
  rw [abs_le]
  constructor <;> linarith only [abs_le.mp (e true),abs_le.mp (e false)]

#print axioms hom
#print axioms ratio
#print axioms approx
end Ward
end ObliqueWilson.Time.Shear
