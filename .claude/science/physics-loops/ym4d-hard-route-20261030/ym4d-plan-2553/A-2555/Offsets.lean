import Std

namespace Offsets

-- g = n-l.  Both coordinates and ticket counts use integers.
def X (l g k : Int) := l * (3*k - min k l - max (k-g) 0)
def Y (l g k : Int) := (3*(l+g) - 2*l) * k

theorem totals (l g : Int) (hl : 0 < l) (hg : 0 < g) :
    X l g 0 = 0 ∧ Y l g 0 = 0 ∧ X l g (l+g) = Y l g l := by
  unfold X Y
  rw [show min 0 l = 0 by omega,
      show max (0-g) 0 = 0 by omega,
      show min (l+g) l = l by omega,
      show max (l+g-g) 0 = l by omega]
  grind
#print axioms totals

theorem parent_increment (l g x : Int) :
    X l g (x+1) - X l g x =
      l * (3 - (if x < l then 1 else 0) - (if g ≤ x then 1 else 0)) := by
  unfold X
  rw [← Int.mul_sub]
  congr 1
  split <;> split <;> omega
#print axioms parent_increment

theorem child_increment (l g y : Int) :
    Y l g (y+1) - Y l g y = 3*(l+g)-2*l := by
  unfold Y
  grind
#print axioms child_increment

theorem parent_mono (l g i j : Int) (hl : 0 < l) (hij : i ≤ j) :
    X l g i ≤ X l g j := by
  unfold X
  apply Int.mul_le_mul_of_nonneg_left _ (by omega : 0 ≤ l)
  omega
#print axioms parent_mono

theorem prefix_bounds (l g k : Int) (hl : 0 < l) (hr : l ≤ 3*g)
    (hk : 0 ≤ k) (hk' : k ≤ l) :
    X l g k ≤ Y l g k ∧ Y l g k ≤ X l g (k+g) := by
  have h₁ := Int.mul_nonneg (by omega : 0 ≤ 3*g-l) hk
  have h₂ := Int.mul_nonneg (by omega : 0 ≤ 3*g-l) (by omega : 0 ≤ l-k)
  have h₃ := Int.mul_nonneg (by omega : 0 ≤ l) (by omega : 0 ≤ max (k-g) 0)
  have h₄ := Int.mul_nonneg (by omega : 0 ≤ l) (by omega : 0 ≤ l-min (k+g) l)
  have da : Y l g k - X l g k = (3*g-l)*k + l*max (k-g) 0 := by
    unfold X Y
    rw [show min k l = k by omega]
    grind
  have db : X l g (k+g) - Y l g k = (3*g-l)*(l-k) + l*(l-min (k+g) l) := by
    unfold X Y
    rw [show max (k+g-g) 0 = k by omega]
    grind
  omega
#print axioms prefix_bounds

theorem paired_offsets (l g x y t : Int) (hl : 0 < l)
    (hr : l ≤ 3*g) (hy : 0 ≤ y) (hy' : y < l)
    (px : X l g x ≤ t) (qx : t < X l g (x+1))
    (py : Y l g y ≤ t) (qy : t < Y l g (y+1)) :
    y ≤ x ∧ x ≤ y+g := by
  constructor
  · apply Int.le_of_not_gt
    intro h
    have hp := (prefix_bounds l g y hl hr hy (by omega)).1
    have hm := parent_mono l g (x+1) y hl (by omega)
    omega
  · apply Int.le_of_not_gt
    intro h
    have hp := (prefix_bounds l g (y+1) hl hr (by omega) (by omega)).2
    have hm := parent_mono l g (y+1+g) x hl (by omega)
    omega
#print axioms paired_offsets

end Offsets
