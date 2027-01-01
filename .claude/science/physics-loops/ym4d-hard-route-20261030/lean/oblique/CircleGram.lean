import CircleOperator

/-! Reflection positivity for odd sources in either active
direction. Both walls contribute a positive form. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear
namespace Circle
variable {N B : ℕ} [NeZero N]

theorem laplace (s : Finset ℕ) (h : ℕ → ℕ) (pos : ∀ i ∈ s, 0 < h i)
    (f : ℕ → ZMod N → ℝ) :
    0 ≤ ∑ x ∈ s, ∑ y ∈ s, arm (h x + h y) * line (f x) (f y) := by
  let g (x y : ℕ) (z : ℝ) :=
    exp (-(↑(h x + h y:ℕ):ℝ) * Control.energy z) * (line (f x) (f y)/2)
  have p (x y : ℕ) (hx : x ∈ s) : 0 < ((h x + h y:ℕ):ℝ) := by
    exact_mod_cast Nat.add_pos_left (pos x hx) (h y)
  have a (x : ℕ) (hx : x ∈ s) (y : ℕ) (_ : y ∈ s) : Integrable (g x y) Control.μ :=
    (Control.law.finite _ (p x y hx)).mul_const _
  have b : 0 ≤ ∫ z, ∑ x ∈ s, ∑ y ∈ s, g x y z ∂Control.μ := by
    refine integral_nonneg fun z => ?_
    have k := div_nonneg (squares s f (fun i => exp (-(h i:ℝ)*Control.energy z)))
      (show (0:ℝ) ≤ 2 by norm_num)
    simp only [sum_div] at k
    refine k.trans_eq (sum_congr rfl (fun x _ => sum_congr rfl fun y _ => ?_))
    simp only [g,Nat.cast_add,neg_add,add_mul,exp_add]
    ring
  rw [integral_finsetSum s (fun x hx => integrable_finsetSum s (a x hx))] at b
  refine b.trans_eq (sum_congr rfl (fun x hx => ?_))
  rw [integral_finsetSum s (a x hx)]
  apply sum_congr rfl
  intro y _
  unfold g arm
  rw [integral_mul_const,Control.mass _ (p x y hx)]
  ring

omit [NeZero N] in
theorem at_wall (per : N = 2*B) {x y : ℕ} (hx : x ∈ Ioo 0 B) (hy : y ∈ Ioo 0 B) :
    -K (-(x:ZMod N)) y = arm (x+y) + arm ((B-x)+(B-y)) := by
  have a := mem_Ioo.mp hx
  have b := mem_Ioo.mp hy
  have v : ((y:ZMod N) - (-x:ZMod N)).val = x+y := by
    rw [show (y:ZMod N) - (-x:ZMod N) = ↑(x+y:ℕ) by push_cast; ring,
      ZMod.val_natCast,Nat.mod_eq_of_lt (by omega)]
  have p : (y:ZMod N) - (-x:ZMod N) ≠ 0 := by
    intro e
    rw [e,ZMod.val_zero] at v
    omega
  rw [K,if_neg (Ne.symm (sub_ne_zero.mp p)),zero_sub,neg_neg,wrap,if_neg p,v]
  rw [show N-(x+y) = (B-x)+(B-y) by omega]

theorem gram (per : N = 2*B) (f : ℕ → ZMod N → ℝ) :
    0 ≤ ∑ x ∈ Ioo 0 B, ∑ y ∈ Ioo 0 B, -K (-(x:ZMod N)) y * line (f x) (f y) := by
  have a := laplace (Ioo 0 B) id (fun _ hx => (mem_Ioo.mp hx).1) f
  have b := laplace (Ioo 0 B) (fun x => B-x)
    (fun _ hx => Nat.sub_pos_of_lt (mem_Ioo.mp hx).2) f
  refine (add_nonneg a b).trans_eq ?_
  simp only [← sum_add_distrib]
  refine sum_congr rfl (fun x hx => sum_congr rfl fun y hy => ?_)
  rw [at_wall per hx hy,add_mul]
  rfl

#print axioms laplace
#print axioms at_wall
#print axioms gram
end Circle
end ObliqueWilson.Time.Shear.Probe.LocalTime
