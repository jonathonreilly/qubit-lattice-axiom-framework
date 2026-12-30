import WilsonScreenRange

/-!
Split the Wilson integral into a positive residual and a positive
part on which one can average over the six moves and two copies of
the identity. The latter has a uniform lower mass.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response.Screen
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ)
attribute [local instance] countable prob
variable (p : Face N)

def idle : Obs G N :=
  1 - (1/10:ℝ) • common β p - (1/20:ℝ) • back β p (common β p)
def takeStep : Obs G N := (2/5:ℝ) • common β p

theorem signs (hn : 2 ≤ N) (U : Field G N) :
    0 ≤ idle β p U ∧ 0 ≤ takeStep β p U := by
  obtain ⟨a,b⟩ := common_bounds β p U
  simp only [idle,takeStep,ContinuousMap.sub_apply,ContinuousMap.smul_apply,
    ContinuousMap.one_apply,smul_eq_mul]
  constructor <;> linarith only [a,b,back_le β p hn U]

theorem far_parts (q : Face N) (far : q.val.1 ∉ Local.nbr p.val.1) :
    outside q (idle β p) ∧ outside q (takeStep β p) := by
  constructor <;> intro U V h
  all_goals
    have e : ∀ x ∈ Local.nbr p.val.1, U x = V x :=
      fun x hx => h x (by rintro rfl; exact far hx)
    simp only [idle,takeStep,ContinuousMap.sub_apply,ContinuousMap.one_apply,
      ContinuousMap.smul_apply,common_local β p e,back,ContinuousMap.sum_apply,
      push,ContinuousMap.mul_apply,moved,ContinuousMap.coe_mk,
      rel_local β p _ e,common_local β p (rot_local β p _ e)]

variable {g f h : Obs G N}

theorem separate (out : outside p g)
    (relate : forward β p f = (8:ℝ) • h - (2:ℝ) • f) :
    test (law G N β) f g =
      test (law G N β) f (idle β p * g) + test (law G N β) h (takeStep β p * g) := by
  rw [idle,takeStep,sub_mul,sub_mul,one_mul,smul_mul_assoc,smul_mul_assoc,smul_mul_assoc,
    map_sub,map_sub,map_smul,map_smul,map_smul,six_pair β p _ _ out,relate,map_sub,
    map_smul,map_smul,symmetry _ (_ * g) h,symmetry _ (_ * g) f]
  simp only [smul_eq_mul]
  ring

theorem equal_step (out : outside p g) (fix : outside p f) :
    test (law G N β) f g =
      test (law G N β) f (idle β p * g) + test (law G N β) f (takeStep β p * g) := by
  apply separate β p out
  have e (i : Move) : moved β p i f = f := by
    ext U
    exact (fix U _ (unchanged _ _ _ _ _ U)).symm
  simp only [forward,e,sum_const,six]
  module

theorem enough (out : outside p g) (fix : outside p f) (pos : ∀ U, 0 ≤ g U * f U) :
    2 * test (law G N β) f g ≤ 35 * test (law G N β) f (takeStep β p * g) := by
  have h := average β p (g := g*f)
    (fun U V e => by simp only [ContinuousMap.mul_apply,fix U V e,out U V e]) pos
  have k (a : Obs G N) : test (law G N β) 1 (a*f) = test (law G N β) f a := by
    apply integral_congr_ae
    filter_upwards with U
    simp only [ContinuousMap.mul_apply,ContinuousMap.one_apply,mul_one]
  rw [k,← mul_assoc,k] at h
  rw [takeStep,smul_mul_assoc,map_smul,smul_eq_mul]
  linarith

#print axioms signs
#print axioms far_parts
#print axioms separate
#print axioms equal_step
#print axioms enough
end ObliqueWilson.Response.Screen
