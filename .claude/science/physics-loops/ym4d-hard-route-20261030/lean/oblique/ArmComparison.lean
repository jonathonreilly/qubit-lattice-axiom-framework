import ArmSpatial
import WilsonShearTimeLoss

/-! Use the mixed correlation twice. In the two errors the mixed
terms have opposite signs, and the factors at twice the separation
are each bounded by the corresponding original reading. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

open Curvature

theorem cancel {x y z c : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y) (hc : 0 ≤ c)
    (u : (-x+z)^2 ≤ 9 * (c*x)) (v : (-z+y)^2 ≤ 9 * (c*y)) :
    |Real.sqrt x - Real.sqrt y| ≤ 3 * Real.sqrt c := by
  have a {p d : ℝ} (hp : 0 ≤ p) (e : d^2 ≤ 9 * (c*p)) :
      |d| ≤ 3 * Real.sqrt c * Real.sqrt p := by
    apply le_of_sq_le_sq _ (by positivity)
    rw [sq_abs,mul_pow,mul_pow,Real.sq_sqrt hc,Real.sq_sqrt hp]
    linarith only [e]
  have b := (abs_add_le (-x+z) (-z+y)).trans (add_le_add (a hx u) (a hy v))
  rcases (show 0 ≤ Real.sqrt x + Real.sqrt y by positivity).eq_or_lt with w|w
  · rw [show Real.sqrt x - Real.sqrt y = 0 by
      linarith only [w,Real.sqrt_nonneg x,Real.sqrt_nonneg y],abs_zero]
    positivity
  apply le_of_mul_le_mul_right _ w
  rw [← abs_of_pos w,← abs_mul,mul_comm (_ - _) (_ + _),← sq_sub_sq,Real.sq_sqrt hx,Real.sq_sqrt hy,
    abs_sub_comm,show y-x = -x+z+(-z+y) by ring,abs_of_pos w,mul_add]
  exact b

theorem paid (q : ℕ) : 0 ≤ cost β q := by
  unfold cost Tangent.price
  positivity

variable {B d q : ℕ} (per : N = 2*B) (hd : 4 ≤ d) (room : 4*d ≤ B)
  (bp : 1 ≤ β) (large : 3 ≤ q) (fit : 2*q+3 < N)
include per hd room

theorem positive_pair (s : ℕ) :
    0 ≤ V β (stress β N) (2*d) ∧ 0 ≤ Columns.time β (wallScore β s N) d := by
  let L : Slab N := ⟨5,5+B,by decide,by omega,by omega⟩
  have op : L.opposed := by change 5+B+(5+B) = N+(5+5); omega
  have p {h : Obs G N} (nh : near h) : 0 ≤ gram β d h := by
    rw [← gram_eq β per hd (by omega) nh L rfl op]
    exact nonneg _ _
  have g := spatial_all β s (N:=N) (by omega)
  rw [two_mul,← gram_stress,← gram_plane β g]
  exact ⟨p (stress_odd β).1,p (plane_near g)⟩

theorem compare_at (hb : 0 ≤ β) {s : ℕ} {K : ℝ} (k : Budget β N s K) :
    |Real.sqrt (V β (stress β N) (2*d)) -
      Real.sqrt (Columns.time β (wallScore β s N) d)| ≤
        3 * Real.sqrt K := by
  let F := stress β N
  let W := wallScore β s N
  let t := 2*d
  let M := bil β (slide 2 (t:ZMod N) F) W
  have p : spatialOnly W := spatial_all β _ (by omega)
  have f : F ∈ oddSlab := stress_odd β
  have r := positive_pair β per hd room s
  have c := k.1
  apply cancel (z:=M) r.1 r.2 c
  · have a := insert_at β per (show 4 ≤ t by unfold t; omega)
      (by unfold t; omega) f.1 hb k
    have e : bil β (slide 2 (t:ZMod N) F) F = -V β F t := by
      rw [V,neg_neg,Columns.sym]; rfl
    rw [map_add,e,gram_stress,← two_mul] at a
    exact a.trans (mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left
      (Smear.time_mono β per F f hd (show d ≤ t by unfold t; omega)
        (by unfold t; omega)) c) (by norm_num))
  have a := insert_at β per (show 4 ≤ t by unfold t; omega)
    (by unfold t; omega) (plane_near p) hb k
  have e : bil β (slide 2 (t:ZMod N) W) F = -M := by
    have b := interchange β t F W
    rw [plane_fixed p,show theta 0 F = -F from reverses β,map_neg,Columns.sym β (-_),
      map_neg,Columns.sym β W] at b
    exact b
  have m : bil β (slide 2 (t:ZMod N) W) W = Columns.time β W d := by
    unfold t
    rw [Columns.sym,Columns.time,Nat.cast_mul,Nat.cast_ofNat]; rfl
  rw [map_add,e,m,gram_plane β p] at a
  exact a.trans (mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left
    (Columns.decreasing β p per (by omega) (show d ≤ t by unfold t; omega)
      (by unfold t; omega)) c) (by norm_num))

include bp large fit in
theorem comparison :
    |Real.sqrt (V β (stress β N) (2*d)) -
      Real.sqrt (Columns.time β (wallScore β (2*q+3) N) d)| ≤
        3 * Real.sqrt (cost β q) :=
  compare_at β per hd room (by linarith) (explicit_budget β per (by omega) bp large fit)

#print axioms cancel
#print axioms positive_pair
#print axioms compare_at
#print axioms comparison
end Arm
end ObliqueWilson.Time.Shear.Ward
