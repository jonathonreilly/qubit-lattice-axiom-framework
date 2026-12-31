import WilsonSliceInflate

/-! Reflect the lower side of I to the upper side of J. -/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Transfer
open Fold Wave Split

structure Complement {N : ℕ} (I J : Slab N) where
  r : ℕ
  left : I.a + J.a = 2*r
  right : I.b + J.b = N + 2*r

namespace Complement
variable {G : GaugeModel} {N : ℕ} [NeZero N] {I J : Slab N} (h : Complement I J)

theorem reversed (x : Site N) :
    (rev h.r x 2).val = if (x 2).val ≤ 2*h.r then 2*h.r-(x 2).val
      else N+2*h.r-(x 2).val := by
  have := I.right
  have := J.right
  have := h.right
  have := (x 2).val_lt
  split
  · next e => exact reverse_val _ (by simp [two_mul]) x e (by omega)
  · exact reverse_val _ (by simp [two_mul]) x (by omega) (by omega)

theorem side_eq (x : Site N) (up : Bool) :
    side up (I.depth.r x) ↔ side (!up) (J.depth.r (rev h.r x)) := by
  have := I.right
  have := J.right
  have := h.left
  have := h.right
  have := (x 2).val_lt
  cases up <;> simp only [Bool.not_true,Bool.not_false,Information.upper,Information.lower,h.reversed] <;>
    split <;> omega

def replace (y : ℕ) (a : ℕ) (U V : Field G N) :=
  changeAt a U (move (point y - point a) V)

theorem ends_eq {y : ℕ} (l : I.a < y) (p : y < N) (U V : Field G N)
    (x : Site N) (hx : I.depth.r x = 3) (i : Fin 4) (hi : i ≠ 2) :
    setEnd I.b y (replace y I.a U V) x i =
      Time.reflect h.r (two J y V U) x i := by
  rw [Slab.wall] at hx
  have := I.span
  have := J.span
  have := I.right
  have := J.right
  have := h.left
  have := h.right
  simp only [replace,setEnd,Time.reflect,invert,perm,hi,↓reduceIte,two,rev_y]
  rcases hx with e|e
  · have g : (rev h.r x 2).val = J.a := by rw [h.reversed]; split <;> omega
    rw [if_neg (by omega),if_pos g,change_here I.a e]
    simp only [Fold.move,line e y]
  · have g : (rev h.r x 2).val = J.b := by rw [h.reversed]; split <;> omega
    rw [if_pos e,if_neg (by omega),change_else I.a (by rw [there y p]; omega)]

variable [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)
  (β : ℝ)
include h s cy

theorem identify {y : ℕ} (l : I.a < y) (p : y < N) (U V : Field G N) :
    lowerPath ct β y I false (replace y I.a U V) = kernel ct β y J (V,U) := by
  simp only [lowerPath,ContinuousMap.coe_mk,insert_one]
  rw [spatialPath ct cy β I false (h.ends_eq l p U V)]
  exact path_reverse I J h.r (fun x => h.side_eq x false)
    (fun x => h.side_eq x true) s cy β ct (two J y V U)

#print axioms side_eq
#print axioms identify
end Complement
end ObliqueWilson.Time.Transfer
