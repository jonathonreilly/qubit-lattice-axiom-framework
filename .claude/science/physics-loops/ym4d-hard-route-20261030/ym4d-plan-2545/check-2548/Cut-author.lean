import Std

namespace Cut

-- In the two-dimensional range of the control kernel the first three
-- moments of h after the constant are 0, 1, 0.
theorem bridge (s t x y : Rat) :
    1 + s*x*0 + t*y*0 + s*x*t*y*1 = 1+s*t*x*y ∧
    0 + s*x*1 + t*y*1 + s*x*t*y*0 = s*x+t*y := by
  constructor <;> grind
#print axioms bridge

theorem waveSum (p q r : Rat) :
    2*p*(2*(p+q)+3*r)+2*q*(2*(p+q)+3*r) =
      2*(p+q)*(2*p+2*q+3*r) := by grind
#print axioms waveSum

-- The bracket of two imaginary quaternion vectors and the squared cross product.
theorem bracketNorm (a b c x y z : Rat) :
    (b*z-c*y-(y*c-z*b))^2+(c*x-a*z-(z*a-x*c))^2+(a*y-b*x-(x*b-y*a))^2 =
    4*((a^2+b^2+c^2)*(x^2+y^2+z^2)-(a*x+b*y+c*z)^2) := by grind
#print axioms bracketNorm

theorem slope : 3 * (2*4+0) / 3 = (8 : Nat) ∧
    2 * 11 * 8 * 3 = (11 * 48 : Nat) ∧ 2 * 11 < (3 * 3^2 : Nat) := by decide +kernel
#print axioms slope

theorem angleCheck :
    2*(1/5 : Rat)/(1-(1/5 : Rat)^2) = 5/12 ∧
    2*(5/12 : Rat)/(1-(5/12 : Rat)^2) = 120/119 ∧
    ((120/119 : Rat) - 1/239) / (1+(120/119 : Rat)*(1/239)) = 1 ∧
    4*(1/5 : Rat) < 3/2 ∧
    (314/100 : Rat) < 4*(4*((1/5 : Rat)-(1/5 : Rat)^3/3)-(1/239 : Rat)) := by decide +kernel
#print axioms angleCheck

theorem goodFive :
    (5 : Rat) * (2/(15/4)) = 8/3 ∧
    (8/3 : Rat)*11 < 3*(314/100 : Rat)^2 ∧
    (2/(15/4) : Rat) < 2 := by decide +kernel
#print axioms goodFive

theorem polarRatio (l : Rat) :
    (l+1)*(2*l+1)*4*(l+2) = (2*l+4)*(2*l+1)*(2*l+2) := by grind
#print axioms polarRatio

theorem tiltJensen (u t s w : Rat) :
    (1-u)*t^2+u*s^2 =
    (1-u)*(t-w)^2 + u*(s-w)^2 + 2*w*((1-u)*t+u*s)-w^2 := by grind
#print axioms tiltJensen

theorem tiltSlack (w m b : Rat) :
    (w*m+2*b^2)^2 - w^2*(2*w*m-w^2+4*b^2) =
      (w^2-w*m-2*b^2)^2 := by grind
#print axioms tiltSlack

theorem tiltChord (u : Rat) :
    2 - 2*u*(1-u)*4 = 2*(1-2*u)^2 := by grind
#print axioms tiltChord

theorem priceConstants :
    (1+6+6 : Nat) = 13 ∧ (2+6*2 : Nat) = 14 ∧
    4^2 = (16 : Nat) ∧ 16/2 = (8 : Nat) ∧ 2*13 = (26 : Nat) ∧
    2*(2*(1+6)+2) = (32 : Nat) ∧
    32*2^3/2 = (128 : Nat) ∧ 6*2 = (12 : Nat) ∧
    4*6*2 = (48 : Nat) ∧ (4 : Rat)^2 < 4*12 := by decide +kernel
#print axioms priceConstants

theorem volumeCounts (n : Rat) :
    (4*n^4-(n^4-1))-3*(n-1)*n^3 = 3*n^3+1 := by grind
#print axioms volumeCounts

theorem variationSquare (c l f g : Rat) :
    (c+l)*(c*(f-g)^2+l*g^2) - c*l*f^2 = ((c+l)*g-c*f)^2 := by grind
#print axioms variationSquare

theorem contrastSquare (s t m : Rat) :
    m*(2*t*s-t^2*m) = s^2 - (t*m-s)^2 := by grind
#print axioms contrastSquare

-- Telescoping the removed squared norms with arbitrary nonnegative scalar prices.
structure Step where
  loss : Rat
  price : Rat

def expense : List Step → Rat
  | [] => 0
  | x :: xs => x.price * x.loss + expense xs

def leftOver (s : Rat) : List Step → Rat
  | [] => s
  | x :: xs => leftOver (s-x.loss) xs

theorem pay (w s : Rat) (xs : List Step)
    (h : ∀ x ∈ xs, 0 ≤ x.loss ∧ x.price ≤ w) :
    expense xs ≤ w * (s-leftOver s xs) := by
  induction xs generalizing s with
  | nil => simp only [expense, leftOver]; grind
  | cons x xs ih =>
    have hx := h x (by simp)
    have hx' := Rat.mul_le_mul_of_nonneg_right hx.2 hx.1
    have ht := ih (s-x.loss) (by
      intro v hv
      exact h v (by simp [hv]))
    simp only [expense, leftOver]
    grind
#print axioms pay

theorem reverseSmall (p d : Rat) :
    1-(1-d)*(1-p^2+d*(1+p)^2) = ((1-d)*p-d)^2 := by grind
#print axioms reverseSmall

theorem reverseLarge (p d : Rat) :
    4*d-(1-p^2+d*(1+p)^2) = (1-p)*(2*(2*d-1)+(1-d)*(1-p)) := by grind
#print axioms reverseLarge

theorem compatible (s v k q : Rat) :
    v^2*s^2-(1-s)*(k+q*v*s) = (v^2+q*v)*s^2+(k-q*v)*s-k := by grind
#print axioms compatible

end Cut
