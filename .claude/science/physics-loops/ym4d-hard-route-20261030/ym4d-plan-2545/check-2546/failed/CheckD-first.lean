import Std
/-! Row 2546, check 0.  Ordered-field steps used for (16), (17) summed, and (24)-(25), rational inputs. -/
namespace CheckD
/-- one row = (response r, loss l, cost w) -/
structure Row where
  r : Rat
  l : Rat
  w : Rat
def ok : List Row → Prop
  | [] => True
  | x :: t => 0 ≤ x.l ∧ 0 ≤ x.w ∧ x.r*x.r ≤ x.l*x.w ∧ ok t
def sr : List Row → Rat | [] => 0 | x :: t => x.r + sr t
def sl : List Row → Rat | [] => 0 | x :: t => x.l + sl t
def sw : List Row → Rat | [] => 0 | x :: t => x.w + sw t

theorem sq_le (x y : Rat) (hy : 0 ≤ y) (h : x*x ≤ y*y) : x ≤ y := by
  rcases Rat.le_total x y with h1 | h1
  · exact h1
  · have hx : 0 ≤ x := Rat.le_trans hy h1
    have a : 0 ≤ (x-y)*(x+y) := Rat.mul_nonneg (by grind) (by grind)
    have b : (x-y)*(x+y) = 0 := by grind
    rcases Rat.mul_eq_zero.mp b with c | c <;> grind
#print axioms sq_le

theorem pairStep (R r A l W w : Rat) (hA : 0 ≤ A) (hl : 0 ≤ l) (hW : 0 ≤ W) (hw : 0 ≤ w)
    (h1 : R*R ≤ A*W) (h2 : r*r ≤ l*w) : (r+R)*(r+R) ≤ (l+A)*(w+W) := by
  have n1 : 0 ≤ A*w := Rat.mul_nonneg hA hw
  have n2 : 0 ≤ l*W := Rat.mul_nonneg hl hW
  have s1 : (R*R)*(r*r) ≤ (A*W)*(l*w) := by
    have p : (R*R)*(r*r) ≤ (A*W)*(r*r) := Rat.mul_le_mul_of_nonneg_right h1 (by
      rcases Rat.le_total 0 r with h | h
      · exact Rat.mul_nonneg h h
      · have := Rat.mul_nonneg (show 0 ≤ -r by grind) (show 0 ≤ -r by grind); grind)
    have q : (A*W)*(r*r) ≤ (A*W)*(l*w) := Rat.mul_le_mul_of_nonneg_left h2 (Rat.mul_nonneg hA hW)
    exact Rat.le_trans p q
  have s2 : 0 ≤ (A*w-l*W)*(A*w-l*W) := by
    rcases Rat.le_total 0 (A*w-l*W) with h | h
    · exact Rat.mul_nonneg h h
    · have := Rat.mul_nonneg (show 0 ≤ -(A*w-l*W) by grind) (show 0 ≤ -(A*w-l*W) by grind); grind
  have key : 2*(R*r) ≤ A*w+l*W := sq_le _ _ (by grind) (by grind)
  grind
#print axioms pairStep

theorem sums_nonneg (t : List Row) (h : ok t) : 0 ≤ sl t ∧ 0 ≤ sw t := by
  induction t with
  | nil => exact ⟨by simp only [sl]; grind, by simp only [sw]; grind⟩
  | cons x xs ih =>
    simp only [ok] at h
    have := ih h.2.2.2
    simp only [sl, sw]
    exact ⟨by grind, by grind⟩
#print axioms sums_nonneg

/-- (sum r)^2 <= (sum loss)(sum cost) for any number of rows, also when the total cost is zero -/
theorem aggregate (t : List Row) (h : ok t) : sr t * sr t ≤ sl t * sw t := by
  induction t with
  | nil => simp only [sr, sl, sw]; grind
  | cons x xs ih =>
    simp only [ok] at h
    have n := sums_nonneg xs h.2.2.2
    have := pairStep (sr xs) x.r (sl xs) x.l (sw xs) x.w n.1 h.1 n.2 h.2.1 (ih h.2.2.2) h.2.2.1
    simp only [sr, sl, sw]
    exact this
#print axioms aggregate

/-- the set of b >= 0 with b^2 <= C + E b is an interval from zero -/
theorem interval (y b C E : Rat) (hy : 0 ≤ y) (hyb : y ≤ b) (hC : 0 ≤ C)
    (h : b*b ≤ C + E*b) : y*y ≤ C + E*y := by
  rcases Rat.le_total y E with h1 | h1
  · have := Rat.mul_nonneg hy (show 0 ≤ E - y by grind); grind
  · have := Rat.mul_nonneg (show 0 ≤ b - y by grind) (show 0 ≤ b + y - E by grind); grind
#print axioms interval

/-- one duration.  x = s * exp(-2 T m), kap = 1/(rho T).  If (5) in the limit holds at b >= v x and the
threshold polynomial is positive at s, then x < s, hence m > 0. -/
theorem one_duration (v k kap s x b : Rat) (hv : 0 ≤ v) (hk : 0 ≤ k) (hx : 0 ≤ x)
    (hx1 : x ≤ 1) (hs : 0 ≤ s) (hb : v*x ≤ b)
    (h5 : b*b ≤ (1-x)*(k+b*kap)) (hP : (1-s)*(k+v*s*kap) < v*v*s*s) : x < s := by
  have q := interval (v*x) b ((1-x)*k) ((1-x)*kap) (Rat.mul_nonneg hv hx) hb
    (Rat.mul_nonneg (by grind) hk) (by grind)
  rcases Rat.le_total s x with h | h
  · exfalso
    -- x P(s) - s P(x) = -(x-s) ( (v^2+v kap) x s + k )
    have hx0 : 0 < x := by
      rcases Rat.le_total x 0 with g | g
      · have e : x = 0 := Rat.le_antisymm g hx
        have e2 : s = 0 := Rat.le_antisymm (by grind) hs
        subst e2; grind
      · rcases Rat.le_total 0 x with _ | _ <;> grind
    have a1 : 0 < x*(v*v*s*s - (1-s)*(k+v*s*kap)) := Rat.mul_pos hx0 (by grind)
    have a2 : 0 ≤ s*((1-x)*(k+v*x*kap) - v*x*(v*x)) := Rat.mul_nonneg hs (by grind)
    have a3 : 0 ≤ (x-s)*k := Rat.mul_nonneg (by grind) hk
    have a4 : 0 ≤ (x-s)*(v*v*(x*s)) := Rat.mul_nonneg (by grind) (Rat.mul_nonneg (Rat.mul_nonneg hv hv) (Rat.mul_nonneg hx hs))
    rcases Rat.le_total 0 kap with g | g
    · have a5 : 0 ≤ (x-s)*(v*kap*(x*s)) := Rat.mul_nonneg (by grind) (Rat.mul_nonneg (Rat.mul_nonneg hv g) (Rat.mul_nonneg hx hs))
      grind
    · grind
  · rcases Rat.lt_or_eq_of_le h with g | g
    · exact g
    · subst g; exfalso; grind
#print axioms one_duration
end CheckD
