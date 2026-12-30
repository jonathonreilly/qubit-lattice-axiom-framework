import WilsonSliceFraction
import WilsonSliceThermalGap

/-!
Bound the total savings by the fraction of planes reached. The
coefficient uses the previous dyadic pair and the scalar cost.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Filter
namespace ObliqueWilson.Time.Dyadic
open Fold Wave Wave.Band.Transverse Response
attribute [local instance] Response.countable Response.prob

variable (c : Cutoff) {k : ℕ}

def toll (h : room c (k+1)) :=
  64 * (quarter c (available c h)).cost ct c.beta / multiples c k

theorem toll_nn (h : room c (k+1)) : 0 ≤ toll c h := by
  have f : 0 ≤ (slide c h).far ct c.beta := (square _).pos _
  exact div_nonneg ((mul_nonneg (Nat.cast_nonneg _) f).trans (priced c h)) (Nat.cast_nonneg _)

variable (h : room c (k+1+1)) (j : ℕ → (slide c h).Sweep) (n : ℕ)

theorem speed :
    (shell c k:ℝ) * (slide c h).saved c.beta j n ≤
      ((slide c h).reached j n:ℝ) * (pair G c.beta (location c k) -
        pair G c.beta (location c (k+1)) + toll c h) := by
  let w := slide c h
  let m := w.reached j n
  let d := shell c k
  let p := quarter c (available c h)
  let q := multiples c (k+1)
  have eq : w.a = d + d := (double c k).trans (two_mul _)
  have eq' : w.b - w.a = d+d := by
    have v : w.b = 2*w.a := double c (k+1)
    omega
  have lo : 3 ≤ d := (start c).trans_le ((growing c).monotone (Nat.zero_le _))
  have a := w.secant c.beta lo eq (w.bounds j n).2
  have b := w.by_plane c.beta j n
  have f := w.fraction c.beta j n (buffer c h) p (many c h).1 (fits_quarter c h)
  rw [eq',Nat.cast_add,show (128:ℝ)*p.cost ct c.beta/q = 2*toll c h by
    change (128:ℝ)*p.cost ct c.beta/q = 2*(64*p.cost ct c.beta/q)
    ring] at f
  change (d:ℝ) * w.saved c.beta j n ≤ (m:ℝ) *
    (corr G (periodN c) c.beta (2*d) - corr G (periodN c) c.beta (2*w.a) + toll c h)
  unfold m
  linarith only [a,f,mul_le_mul_of_nonneg_left b (Nat.cast_nonneg (α:=ℝ) d)]

theorem required {η : ℝ}
    (ok : 257*η*(pair G c.beta (location c k) - pair G c.beta (location c (k+1)) +
      toll c h) < 128*pair G c.beta (location c (k+1)))
    (target : 256*pair G c.beta (location c (k+1)) ≤ 257*(slide c h).saved c.beta j n) :
    η * shell c (k+1) < ((slide c h).reached j n:ℝ) := by
  have dec := lower_time ct c.beta (su_symm 2 (by decide)) (su_cyclic 2 (by decide))
    (period_eq c) (show 3 ≤ shell c k from
      (start c).trans_le ((growing c).monotone (Nat.zero_le _)))
    ((growing c).monotone (show k ≤ k+1 by omega))
    (by have := fit c h; simp only [double] at this ⊢; omega)
  change pair G c.beta (location c (k+1)) ≤ pair G c.beta (location c k) at dec
  have dp : 0 < (shell c k:ℝ) := by
    exact_mod_cast lt_of_lt_of_le (by decide : 0 < 3)
      ((start c).trans_le ((growing c).monotone (Nat.zero_le k)))
  by_contra! bad
  rw [double,Nat.cast_mul,Nat.cast_ofNat] at bad
  have u := (speed c h j n).trans (mul_le_mul_of_nonneg_right bad
    (add_nonneg (sub_nonneg.mpr dec) (toll_nn c h)))
  linarith only [u,mul_lt_mul_of_pos_left ok dp,mul_le_mul_of_nonneg_left target dp.le]

#print axioms toll_nn
#print axioms speed
#print axioms required
end ObliqueWilson.Time.Dyadic
