import WilsonSliceFlowNorm

/-! Inflate the excess on one block, leaving the common part unchanged. -/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Flow
open Fold Wave Transfer

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]

def expand (X Y : PairKernel G N) (z : ℝ) := X ⊓ Y + z • (X - X ⊓ Y)

variable {X Y : PairKernel G N} {z : ℝ}

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem expand_strict (hx : Strict X) (hy : Strict Y) (hz : 0 ≤ z) :
    Strict (expand X Y z) := by
  intro x
  exact add_pos_of_pos_of_nonneg (lt_min (hx x) (hy x))
    (mul_nonneg hz (sub_nonneg.mpr (min_le_left _ _)))

theorem expand_pair {f : Obs G N} (pf : Pos f) (X Y : PairKernel G N) (hz : 0 ≤ z) :
    ip f (act (expand X Y z) f) ≤ ip f (act X f) + z * ip f (act |Y-X| f) := by
  have a : expand X Y z ≤ X + z • |Y-X| := by
    intro x
    change min (X x) (Y x) + z*(X x - min (X x) (Y x)) ≤ X x + z*|Y x-X x|
    refine add_le_add (min_le_left _ _) (mul_le_mul_of_nonneg_left ?_ hz)
    rcases le_total (X x) (Y x) with h|h
    · rw [min_eq_left h,sub_self]
      exact abs_nonneg _
    · rw [min_eq_right h,abs_sub_comm]
      exact le_abs_self _
  have t := mono (tensor f f) (fun _ => (mul_pos (pf _) (pf _)).le) a
  rw [map_add,map_smul,smul_eq_mul,interchange (tensor f f) _,interchange (tensor f f) X,
    interchange (tensor f f) |Y-X|,tensor_pair,tensor_pair,tensor_pair] at t
  exact t

namespace Powers
variable {K : ℕ → PairKernel G N} {n L : ℕ} {B M : ℝ}
  (a : Powers K (n*(4*L+2))) (pn : 0 < n) (pl : 0 < L)
  (pm : 1 ≤ M) (root : hs (K (n*(4*L+2))) ≤ M^n)
  (hb : 1 ≤ B) (hsq : hs (K L) ≤ B)
  (hz : 0 < z) (l : z^2 ≤ (L:ℝ)) (b : z^2*Real.log B ≤ (L:ℝ))
include a pn pl pm root hb hsq hz l b

theorem operator {f : Obs G N} (pf : Pos f) :
    n2 (act (expand (K (4*L+2)) (K (4*L)) z) f) ≤ (60*M)^2*n2 f := by
  have h : 4*L+2 ≤ n*(4*L+2) := Nat.le_mul_of_pos_left _ pn
  rw [show 60*M = 4*(15*M) by ring]
  refine norm_bound (expand_strict (a.strict (by omega) h)
    (a.strict (by omega) (by omega)) hz.le) pf (by linarith only [pm]) ?_
  intro u pu unit
  have cap := a.envelope (by omega) pn pm root unit
  have t := a.estimate pu unit pl h cap hb hsq hz l b
  have e : ip u (act (K (4*L+2)) u) = moment (K 1) u (2*L+1) :=
    a.integrated u (j:=0) (by omega) h (by omega)
  refine (expand_pair pu _ _ hz.le).trans ?_
  rw [e]
  unfold variation at t
  linarith only [t,cap (2*L+1) (by omega)]

end Powers
#print axioms expand_strict
#print axioms expand_pair
#print axioms Powers.operator
end ObliqueWilson.Time.Flow
