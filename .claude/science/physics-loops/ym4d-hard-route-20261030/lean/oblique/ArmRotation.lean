import ArmResidual

/-! Approximate the derivative by rotating only one link.
First localize the density ratio at a nonzero angle. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

open Tangent
variable (d : Step) (j : Fin 3) (i : Fin 4) (dy : 0 < d.y)
  (bp : 1 ≤ β) (small : 160 * (β*d.y) ≤ 1)
def force (N : ℕ) [NeZero N] : Obs G N :=
  tr (Time.point 5) ⟨score β j i,score_cont β j i⟩

def twist (N : ℕ) [NeZero N] : Obs G N :=
  Junction.relative ct β (moveLeg d j i true) (Time.point 5)

include dy bp small

theorem first_order (hn : 2 ≤ N) (U : Field G N) :
    |(twist β d j i N - 1 - d.y • force β j i N) U| ≤ 51280 * (β*d.y)^2 := by
  let V := Fold.move (Time.point 5) U
  have e := Ward.approx β d j i hn (by linarith) dy small V
  have a := combined d j dy β bp small i hn 0 V
  simp only [Patch.diff, ContinuousMap.add_apply, ContinuousMap.sub_apply,
    ContinuousMap.one_apply] at a
  have m : twist β d j i N U = Junction.relative ct β (moveLeg d j i true) 0 V := by
    simp only [V, move_relative, add_zero, twist]
  change |twist β d j i N U - 1 - d.y * score β j i V| ≤ _
  rw [m,abs_le]
  constructor <;> linarith only [abs_le.mp e,abs_le.mp a]

variable (L : Slab N) (l : L.a = 5) (op : L.opposed)
  {q : ℕ} (large : 3 ≤ q) (fit : 2*q+3 < N)
include l op large fit

theorem rotate_bound :
    Q β (residue β L (2*q+3) (twist β d j i N)) ≤
      16 * (price β q * (β*d.y)^2) := by
  let x : Site N := Time.point 5
  let r := moveLeg d j i true
  let w := wallRatio ct β r x L
  have hx : (Information.both L).has x :=
    (at_both L _).mpr (Or.inl ((point_time L l).trans l.symm))
  have h (U) := LocalTrial.ratio_squared β L op r x hx U
  have p : (Information.both L).given ct β (twist β d j i N) = w*w := by
    ext U
    exact (h U).2.trans (sq _)
  have b (U) : |twist β d j i N U| ≤ 3 := by
    rw [twist,weight_ratio,abs_of_pos (Real.exp_pos _)]
    apply (Real.exp_le_exp.mpr _).trans (by linarith only [Real.exp_one_lt_d9] : Real.exp 1 ≤ 3)
    have k := (abs_le.mp ((bounds d j dy i x U (by omega)).1 true)).2
    exact (mul_le_mul_of_nonneg_left k (by linarith : 0 ≤ β)).trans (by linarith only [small])
  have a (U) : |w U| ≤ 2 := by
    have v := (abs_le.mp (given_abs ct β (Information.both L) _ b U)).2
    rw [p, ContinuousMap.mul_apply, ← sq] at v
    exact le_of_sq_le_sq (by rw [sq_abs]; linarith only [v]) (by norm_num)
  rw [residue_apply, p]
  exact (squared β (Patch.patch N (2*q+3)) w a).trans
    (mul_le_mul_of_nonneg_left (small_loss d j dy β bp small L l op i large fit) (by norm_num))

#print axioms first_order
#print axioms rotate_bound
end Arm
end ObliqueWilson.Time.Shear.Ward
