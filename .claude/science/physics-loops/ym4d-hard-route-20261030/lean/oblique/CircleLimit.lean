import CircleGram

/-! For any mesh in the Wilson tests, each fixed positive
physical time has the critical heat limit. The backward term
vanishes by the volume condition in Mesh. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear
namespace Circle
variable (L : Mesh) (d : ℕ → ℕ) {x : ℝ}

def away (n : ℕ) := L.a n * ((side L n:ℝ) - d n)

theorem far (hx : 0 < x) (h : Tendsto (fun n => L.a n * d n) atTop (𝓝 x)) :
    Tendsto (away L d) atTop atTop := by
  apply tendsto_atTop.2
  intro a
  let r := |a|+x+2
  have p : 0 < r := by unfold r; positivity
  have w : x+a < r := by unfold r; linarith [le_abs_self a]
  have t := (L.scale r p).sub h
  filter_upwards [t.eventually (lt_mem_nhds (show a < r-x by linarith)),L.fits r p] with n hn f
  have b : L.t n r ≤ side L n := by unfold side; omega
  unfold away
  rw [mul_sub]
  exact hn.le.trans (sub_le_sub (mul_le_mul_of_nonneg_left (Nat.cast_le.mpr b) (L.pos n).le) le_rfl)

def pairAt (n k : ℕ) := -K (0 : ZMod (side L n)) (k:ZMod (side L n))
def rescale (n : ℕ) := 2 / L.a n ^ 8

theorem interior (n k : ℕ) (a : 0 < k) (b : k < side L n) :
    pairAt L n k = arm k + arm (side L n-k) := by
  have r : (k : ZMod (side L n)).val = k := by rw [ZMod.val_natCast,Nat.mod_eq_of_lt b]
  have z : (k:ZMod (side L n)) ≠ 0 := by
    intro e
    rw [e,ZMod.val_zero] at r
    omega
  rw [pairAt,K,if_neg (Ne.symm z),zero_sub,neg_neg,sub_zero,wrap,if_neg z,r]

theorem match_heat (hx : 0 < x) (h : Tendsto (fun n => L.a n * d n) atTop (𝓝 x)) :
    Tendsto (fun n => rescale L n * pairAt L n (d n)) atTop (𝓝 (Control.data.u x).V) := by
  have k := far L d hx h
  have a := ((h.pow 8).const_mul 3).inv₀ (by positivity)
  have b := (k.inv_tendsto_atTop.pow 8).const_mul (3:ℝ)⁻¹
  rw [zero_pow (by decide : (8:ℕ) ≠ 0),mul_zero] at b
  have u := a.add b
  rw [add_zero] at u
  rw [show (Control.data.u x).V = 1/(3*x^8) from Control.value x,one_div]
  apply u.congr'
  filter_upwards [h.eventually (lt_mem_nhds hx),k.eventually (eventually_gt_atTop 0)]
    with n hn fn
  have dn : 0 < d n := Nat.cast_pos.mp (pos_of_mul_pos_right hn (L.pos n).le)
  have l : d n < side L n :=
    Nat.cast_lt.mp (sub_pos.mp (pos_of_mul_pos_right fn (L.pos n).le))
  have f := L.pos n
  have s : 0 < (side L n : ℝ) - d n := sub_pos.mpr (Nat.cast_lt.mpr l)
  dsimp only [Pi.inv_apply,away,rescale]
  rw [interior L n (d n) dn l,arm,arm,Nat.cast_sub l.le]
  field_simp
  ring

#print axioms far
#print axioms interior
#print axioms match_heat
end Circle
end ObliqueWilson.Time.Shear.Probe.LocalTime
