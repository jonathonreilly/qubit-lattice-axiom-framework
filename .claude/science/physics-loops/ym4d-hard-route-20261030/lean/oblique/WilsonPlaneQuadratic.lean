import WilsonPlaneSignedChange

/-! The exponential ratios have a cancellation at small angles
that is uniform in volume and in every β at least one. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Tangent
open Fold Wave Information Information.Junction Information.Patch Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N]
variable (d : Step) (j : Fin 3) (dy : 0 < d.y)
variable (β : ℝ) (bp : 1 ≤ β) (small : 160 * (β*d.y) ≤ 1)

theorem weight_ratio (i : Fin 4) (x : Site N) (U : Field G N) (b : Bool) :
    Junction.relative ct β (moveLeg d j i b) x U = Real.exp (β * change d j i x U b) := by
  simp only [Junction.relative,ContinuousMap.coe_mk,weight,← Real.exp_sub,change]
  congr 1
  ring

include bp dy small

theorem correction_cost (i : Fin 4) (x : Site N) (U : Field G N)
    (hn : 2 ≤ N) (L : Slab N) (hi : i < 2) :
    |Temporal.correction L x hi (spin d j true) β U| ≤ 3 := by
  have v : 0 < β := by linarith
  have a := mul_le_mul_of_nonneg_left (cost_rest d j dy i x U hn L hi true) v.le
  have k : |-β * Temporal.rest L x hi (spin d j true) U| ≤ 1 := by
    rw [abs_mul,abs_neg,abs_of_pos v]
    linarith only [small,a]
  have z := Real.abs_exp_sub_one_le k
  rw [abs_le] at z
  simp only [Temporal.correction,ContinuousMap.coe_mk,abs_of_pos (Real.exp_pos _)]
  linarith only [z,k]

theorem combined (i : Fin 4) (hn : 2 ≤ N) (x : Site N) (U : Field G N) :
    |Patch.diff ct β (moveLeg d j i true) (moveLeg d j i false) x U| ≤
      51360 * (β*d.y)^2 := by
  have v : 0 < β := by linarith
  let a := fun b => β * change d j i x U b
  have z (b) : |a b| ≤ 160 * (β*d.y) := by
    unfold a
    rw [abs_mul,abs_of_pos v]
    linarith only [mul_le_mul_of_nonneg_left ((bounds d j dy i x U hn).1 b) v.le]
  have err (b) : |Real.exp (a b) - 1 - a b| ≤ (160*(β*d.y))^2 := by
    apply (Real.abs_exp_sub_one_sub_id_le ((z b).trans small)).trans
    simpa only [sq_abs] using pow_le_pow_left₀ (abs_nonneg _) (z b) 2
  have c : |a true + a false| ≤ 160 * (β*d.y)^2 := by
    unfold a
    rw [← mul_add,abs_mul,abs_of_pos v]
    apply (mul_le_mul_of_nonneg_left (bounds d j dy i x U hn).2 v.le).trans
    linarith only [mul_nonneg (sub_nonneg.mpr bp) (mul_nonneg v.le (sq_nonneg d.y))]
  simp only [Patch.diff,ContinuousMap.add_apply,ContinuousMap.sub_apply,
    ContinuousMap.one_apply,weight_ratio]
  change |1 - Real.exp (a true) + (1 - Real.exp (a false))| ≤ _
  rw [abs_le]
  constructor <;> linarith only [abs_le.mp c,abs_le.mp (err true),abs_le.mp (err false)]

theorem rotation_loss (i : Fin 4) (L : Slab N) (l : L.a = 5) (op : L.opposed)
    {q : ℕ} (large : 3 ≤ q) (fit : 2*q+3 < N) :
    q * (Patch.loss ct β (moveLeg d j i true) L (2*q+3))^2 ≤
      110592 * β * (51360 * (β*d.y)^2)^2 := by
  have v : 0 < β := by linarith
  have a := pair_radius ct β (moveLeg d j i true) L l op (su_symm 2 (by decide))
    (su_cyclic 2 (by decide)) (su_bound 2 (by decide)) (moveLeg d j i false) large fit
    (by positivity : 0 < 51360 * (β*d.y)^2) (combined d j dy β bp small i (by omega))
  rwa [abs_of_pos v] at a

#print axioms correction_cost
#print axioms combined
#print axioms rotation_loss
end ObliqueWilson.Time.Tangent
