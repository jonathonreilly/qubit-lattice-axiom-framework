import WilsonSliceStop
import WilsonSliceScale
import WilsonTimeShape

/-!
Recover the fraction of the original displacement in the error
term too. Short displacements allow more copies in the same torus.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Shift
open Fold Wave Response Regular
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N] (w : Shift N) (β : ℝ) (j : ℕ → Sweep w) (n : ℕ)

theorem secant {u d m : ℕ} (start : 3 ≤ u) (eq : w.a = u+d) (fit : w.a+m ≤ w.b) :
    (d:ℝ) * (corr G N β (2*w.a) - corr G N β (2*(w.a+m))) ≤
      (m:ℝ) * (corr G N β (2*u) - corr G N β (2*w.a)) := by
  have s : Shape (values G N β) u w.b 2 :=
    shape w.per ct β (su_symm 2 (by decide)) (su_cyclic 2 (by decide)) start
      (by have := w.room; omega)
  have l := (s.bound (h:=d) (x:=u) (p:=1) (by decide) le_rfl (by omega)).1
  have r := (s.bound (h:=m) (x:=w.a) (p:=1) (by decide) (by omega) (by omega)).2
  rw [pow_one,one_mul,← eq] at l
  rw [pow_one] at r
  simp only [Regular.block,← eq] at l r
  exact (mul_le_mul_of_nonneg_left r (Nat.cast_nonneg d)).trans
    ((mul_left_comm _ _ _).le.trans (mul_le_mul_of_nonneg_left l (Nat.cast_nonneg m)))

theorem no_shift (z : w.reached j n = 0) : (w.stopped j n).far ct β = 0 := by
  let v := w.stopped j n
  have e : v.last = v.inner := by
    simp only [v,last,inner,cut,stopped,z,Nat.add_zero]
  change energyOf β (pred ct β v.last - pred ct β v.inner) = 0
  rw [e,sub_self]
  simp [energyOf]

variable (r : w.Buffer) (p : Information.Partition N) {q : ℕ} (hq : 0 < q)
  (h : r.fits p q)
include hq h

theorem fraction :
    ((w.b-w.a:ℕ):ℝ) * (w.stopped j n).far ct β ≤
      (w.reached j n:ℝ) * (128*p.cost ct β/q) := by
  by_cases z : w.reached j n = 0
  · rw [w.no_shift β j n z,z]
    simp
  let m := w.reached j n
  let v := w.stopped j n
  have pos : 0 < m := Nat.pos_of_ne_zero z
  have endpt : w.a+m ≤ w.b := (w.bounds j n).2
  let R : v.Buffer := ⟨r.c,r.start,by
    change w.a+m+r.c+2 ≤ w.H
    have := r.room
    omega⟩
  let k := q * (w.b-w.a) / m
  have small : m ≤ q * (w.b-w.a) := le_trans (by omega : m ≤ w.b-w.a)
    (Nat.le_mul_of_pos_left _ hq)
  have kp : 1 ≤ k := (Nat.le_div_iff_mul_le pos).mpr (by simpa only [one_mul])
  have ok : R.fits p k := by
    have := Nat.div_mul_le_self (q*(w.b-w.a)) m
    change w.a + r.c + k * (w.a + m - w.a) + 2*p.t ≤ w.H
    rw [Nat.add_sub_cancel_left]
    unfold k
    unfold Buffer.fits at h
    omega
  have cover : q * (w.b-w.a) ≤ 2*(k*m) := by
    have l : q * (w.b-w.a) < (k+1)*m :=
      (Nat.div_lt_iff_lt_mul pos).mp (Nat.lt_succ_self _)
    have := Nat.le_mul_of_pos_left m kp
    rw [Nat.add_mul,one_mul] at l
    omega
  have e : (q:ℝ) * ((w.b-w.a:ℕ):ℝ) ≤ 2*(k*m:ℝ) := by exact_mod_cast cover
  have nn : 0 ≤ v.far ct β := (square _).pos _
  have a := R.far_partition ct β p k kp ok (su_bound 2 (by decide))
  rw [← mul_div_assoc,le_div_iff₀ (Nat.cast_pos.mpr hq)]
  change _ * v.far ct β * (q:ℝ) ≤ (m:ℝ) * (128*p.cost ct β)
  linarith only [mul_le_mul_of_nonneg_right e nn,
    mul_le_mul_of_nonneg_left a (Nat.cast_nonneg (α := ℝ) m)]

#print axioms secant
#print axioms no_shift
#print axioms fraction
end ObliqueWilson.Time.Shift
