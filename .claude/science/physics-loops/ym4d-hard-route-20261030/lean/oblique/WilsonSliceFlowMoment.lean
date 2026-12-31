import WilsonSliceFlowEndpoints

/-! Charge the backward correction to the second difference of even moments. -/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Flow
open Fold Wave Transfer

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]

def n2 (v : Obs G N) := ip v v

theorem n2_nn (v : Obs G N) : 0 ≤ n2 v := (square _).pos v

theorem sub_sq (v w : Obs G N) :
    n2 (v-w) = n2 v - 2*ip v w + n2 w := by
  unfold n2
  rw [map_sub,ip_sym (_-_) v,ip_sym (_-_) w,map_sub,map_sub,ip_sym w v]
  ring

theorem young (v w : Obs G N) (d : ℝ) :
    2*d*ip |v| w ≤ n2 v + d^2*n2 w := by
  have a := n2_nn (|v| - d • w)
  have b : n2 |v| = n2 v := by
    apply integral_congr_ae
    filter_upwards with x
    change |v x| * |v x| = v x * v x
    exact abs_mul_abs_self _
  rw [sub_sq,b,map_smul,smul_eq_mul] at a
  have e : n2 (d • w) = d^2*n2 w := (square _).scale _ _
  rw [e] at a
  linarith only [a]

variable {T : PairKernel G N} (s : Sym T) (f : Obs G N)

def moment (T : PairKernel G N) (f : Obs G N) (i : ℕ) := n2 (orbit T f i)

theorem moment_nn (i : ℕ) : 0 ≤ moment T f i := n2_nn _

include s

theorem cross (i j r : ℕ) (e : i+j = r+r) :
    ip (orbit T f i) (orbit T f j) = moment T f r := by
  unfold moment n2
  rw [shift_ip s,← orbit_add,add_comm j,e,shift_ip s,← orbit_add]

theorem curvature (i : ℕ) :
    n2 (orbit T f (i+2) - orbit T f i) =
      moment T f (i+2) - 2*moment T f (i+1) + moment T f i := by
  rw [sub_sq,cross s f (i+2) i (i+1) (by omega)]
  rfl

theorem convex (i : ℕ) :
    2*moment T f (i+1) ≤ moment T f i + moment T f (i+2) := by
  have h := n2_nn (orbit T f (i+2) - orbit T f i)
  rw [curvature s] at h
  linarith only [h]

namespace Powers
variable {K : ℕ → PairKernel G N} {m i j r : ℕ} (a : Powers K m)
omit s
include a

theorem integrated (hi : 0 < i) (hm : i ≤ m) (e : i+j = r+r) :
    ip f (act (K i) (orbit (K 1) f j)) = moment (K 1) f r := by
  rw [a.apply_at _ hi hm,← shift_ip a.sym]
  exact cross a.sym f i j r e

theorem correction (hi : 0 < i) (hm : i ≤ m) (d : ℝ) (j : ℕ) :
    2*d*ip f (act (K i) |orbit (K 1) f (j+2) - orbit (K 1) f j|) ≤
      moment (K 1) f (j+2) - 2*moment (K 1) f (j+1) + moment (K 1) f j +
      d^2*moment (K 1) f i := by
  rw [a.apply_at _ hi hm,← shift_ip a.sym,ip_sym,← curvature a.sym]
  exact young _ _ _

end Powers
#print axioms young
#print axioms convex
#print axioms Powers.correction
end ObliqueWilson.Time.Flow
