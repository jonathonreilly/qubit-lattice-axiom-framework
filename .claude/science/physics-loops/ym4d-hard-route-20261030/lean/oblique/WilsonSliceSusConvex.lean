import WilsonSliceSusOperator

/-!
A spatial observable has a convex autocorrelation on the even
time grid. Use adjacent translates to put three readings in
the same reflection inequality.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Columns
open Fold Wave Response
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

open Curvature
variable {f : Obs G N} (p : spatialOnly f)

omit [NeZero N] in
theorem near_shift (t : ZMod N) (small : t = 1 ∨ t = -1) (p : spatialOnly f) :
    near (slide 2 t f) := by
  intro U V h
  apply p.wall (Fold.move (Pi.single 2 t) U)
  intro x hx
  apply h
  simp only [Pi.add_apply,Pi.single_eq_same,hx,add_zero]
  exact small.elim (fun k => Or.inr (Or.inr k)) Or.inl

include p
omit [NeZero N] in
theorem reflect_shift (r t : ZMod N) : theta r (slide 2 t f) = slide 2 (2*r-t) f := by
  ext U
  apply p (Fold.move (Pi.single 2 t) (Time.reflect r U))
  intro x hx i hi
  have e : rev r (Pi.single 2 t + x) = Pi.single 2 (2*r-t) + x := by
    funext k
    by_cases a : k = 2 <;> simp [rev,a,hx,two_mul]
  simp [Fold.move,Time.reflect,invert,perm,hi,e]

def time (f : Obs G N) (t : ℕ) := cross β 2 f f (2*t)

omit p in
theorem as_auto (f : Obs G N) (d : ℕ) : time β f d = auto β f (2*d) := by
  change (∫ U, slide 2 (2*(d:ZMod N)) f U * f U ∂law G N β) = _
  simp only [auto,point,slide,apply_tr,Nat.cast_mul,Nat.cast_ofNat,mul_comm]

omit p in
theorem slide_pair (f : Obs G N) (x y : ZMod N) :
    bil β (slide 2 x f) (slide 2 y f) = cross β 2 f f (y-x) := by
  simpa only [add_sub_cancel] using shift_pair β 2 x (y-x) f f

variable {B : ℕ} (per : N = 2*B)
include per

theorem convex (d : ℕ) (lo : 4 ≤ d) (hi : d+4 ≤ B) :
    2*time β f d ≤ time β f (d-1) + time β f (d+1) := by
  have h := Columns.mirror β per lo hi (near_shift 1 (Or.inl rfl) p)
    (near_shift (-1) (Or.inr rfl) p)
  rw [reflect_shift p,reflect_shift p,slide_pair,slide_pair,slide_pair,
    show (2:ZMod N)*d- -1-1 = 2*d by ring,
    show (2:ZMod N)*d-1-1 = 2*↑(d-1:ℕ) by rw [Nat.cast_sub (by omega : 1 ≤ d)]; push_cast; ring,
    show (2:ZMod N)*d- -1- -1 = 2*↑(d+1:ℕ) by push_cast; ring] at h
  exact h

omit p in
theorem reverse (f : Obs G N) (d : ℕ) (h : d ≤ B) :
    time β f (B-d) = time β f d := by
  have a : (2:ZMod N)*B = 0 := by rw [← Nat.cast_two,← Nat.cast_mul,← per,ZMod.natCast_self]
  have e := slide_pair β f (2*d) 0
  rw [slide_zero,sym,zero_sub] at e
  rw [time,Nat.cast_sub h,mul_sub,a,zero_sub,← e]
  rfl

theorem decreasing {a b : ℕ} (lo : 3 ≤ a) (le : a ≤ b) (hi : 2*b ≤ B) :
    time β f b ≤ time β f a := by
  induction b,le using Nat.le_induction with
  | base => exact le_rfl
  | succ b ab ih =>
    have k (n : ℕ) (bn : b ≤ n) (nh : n+4 ≤ B) :
        time β f (b+1)-time β f b ≤ time β f (n+1)-time β f n := by
      induction n,bn using Nat.le_induction with
      | base => exact le_rfl
      | succ n hn prev =>
        have t := convex β p per (n+1) (by omega) nh
        rw [Nat.add_sub_cancel] at t
        linarith only [t,prev (by omega)]
    have t := k (B-(b+1)) (by omega) (by omega)
    rw [show B-(b+1)+1=B-b by omega,reverse β per _ b (by omega),
      reverse β per _ (b+1) (by omega)] at t
    linarith only [t,ih (by omega)]

#print axioms convex
#print axioms decreasing

end ObliqueWilson.Time.Columns
