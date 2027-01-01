import RadiusChannelInterior

/-! Translate clock positions and the room needed for the doubling bound into strict comparisons of physical times. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Channel
open Shear.Smear Shear.Probe Shear.Probe.LocalTime Filter Topology
variable (L : Mesh)

open Averages
def stamp (x : ℝ) (n : ℕ) := L.t n x
def reading (n : ℕ) (x : ℝ) := value L n (stamp L x n)

variable {a b : ℕ → ℕ} {x y : ℝ}

theorem clock (xp : 0 < x) : AtTime L (stamp L x) x := L.scale x xp

theorem add (hx : AtTime L a x) (hy : AtTime L b y) :
    AtTime L (fun n => a n + b n) (x+y) := by
  unfold AtTime at *
  simpa only [Nat.cast_add,mul_add] using hx.add hy

theorem earlier (hx : AtTime L a x) (hy : AtTime L b y) (xy : x < y) :
    ∀ᶠ n in atTop, a n < b n := by
  unfold AtTime at hx hy
  filter_upwards [hx.eventually_lt hy xy] with n h
  exact_mod_cast lt_of_mul_lt_mul_left h (L.pos n).le

theorem placement (hx : AtTime L a x) (xp : 0 < x) :
    ∀ᶠ n in atTop, 8 ≤ a n ∧ a n+4 ≤ L.B n+1 := by
  have hi := add L hx (clock L one_pos)
  have lo := earlier L (clock L (show 0 < x/2 by positivity)) hx (by linarith)
  have up := earlier L hi (clock L (show 0 < x+2 by positivity)) (by linarith)
  filter_upwards [lo,up,L.fits (x/2) (by positivity),L.fits (x+2) (by positivity),L.fits 1 one_pos]
    with n l u s t r
  unfold stamp at l u
  omega

theorem separated (hx : AtTime L a x) (hy : AtTime L b y) (xy : x < y) {m : ℕ}
    (room : 1 + (2:ℝ)^m * (y-x) < y) :
    ∀ᶠ n in atTop, base L n + 2^m*(b n-a n) ≤ b n := by
  have e : 1 + (2:ℝ)^m*y < y + (2:ℝ)^m*x := by linarith
  have h : AtTime L (base L) 1 := L.scale 1 one_pos
  have o := earlier L hx hy xy
  unfold AtTime at hx hy h
  filter_upwards [(h.add (hy.const_mul _)).eventually_lt (hy.add (hx.const_mul _)) e,o] with n k t
  have u : base L n + 2^m*b n < b n + 2^m*a n := by
    apply Nat.cast_lt (α:=ℝ) |>.mp
    apply lt_of_mul_lt_mul_left _ (L.pos n).le
    push_cast
    linarith only [k]
  rw [Nat.mul_sub]
  have := Nat.mul_le_mul_left (2^m) t.le
  omega

#print axioms clock
#print axioms add
#print axioms earlier
#print axioms placement
#print axioms separated
end Channel
end ObliqueWilson.Time.Staple.Radius
