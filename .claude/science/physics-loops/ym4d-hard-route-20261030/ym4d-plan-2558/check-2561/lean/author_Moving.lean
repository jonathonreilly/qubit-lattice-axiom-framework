import Std

namespace Moving

-- Rational margins for the field and cap test, clearing pi by its upper bound.
theorem margins :
    let s : Rat := 11/2
    let s₁ : Rat := 17/3
    let s₂ : Rat := 35/6
    let z : Rat := 1/100
    5 < s ∧ s < s₁ ∧ s₁ < s₂ ∧ s₂ < 6 ∧
    0 < z ∧ z < 1 ∧ 4 * 3 * ((22/7 : Rat)^2) < 11 * s * (2-z) := by
  decide +kernel
#print axioms margins

theorem division (x : Rat) :
    x^4 * (1-x)^4 =
    (x^6-4*x^5+5*x^4-4*x^2+4)*(1+x^2)-4 := by
  grind
#print axioms division

theorem integral :
    (1/7-4/6+5/5-4/3+4 : Rat) = 22/7 := by
  decide +kernel
#print axioms integral

theorem counts :
    2 * (4 - 1) = (6 : Nat) ∧ 2 * (3 - 1) = (4 : Nat) ∧
    3 * 2^3 = (24 : Nat) ∧ 3 * (2*3) = (18 : Nat) ∧
    (6 - 1) + (6 - 1) = (10 : Nat) := by
  decide +kernel
#print axioms counts

-- A refined component has nonnegative weight. It has at least one marked
-- angular hit if its retained count is positive.
abbrev Entry := Rat × Rat × Rat
def wt (e : Entry) := e.1
def marks (e : Entry) := e.2.1
def hits (e : Entry) := e.2.2
def ok (e : Entry) := 0 ≤ wt e ∧ 0 ≤ hits e ∧ hits e ≤ marks e
def charged (k : Rat) (e : Entry) :=
  if marks e ≤ k then hits e * wt e else 0
def occupied (e : Entry) := if 0 < hits e then wt e else 0
def total (f : Entry → Rat) : List Entry → Rat
  | [] => 0
  | e :: xs => f e + total f xs

theorem truncated (xs : List Entry) (k : Rat) (hk : 0 ≤ k)
    (h : ∀ e ∈ xs, ok e) :
    total (charged k) xs ≤ k * total occupied xs := by
  induction xs with
  | nil => simp [total]
  | cons e xs ih =>
    have hx := ih (fun t ht => h t (by simp [ht]))
    obtain ⟨ha,hb,hc⟩ := h e (by simp)
    have he : charged k e ≤ k * occupied e := by
      unfold charged occupied
      by_cases hp : 0 < hits e
      · rw [ite_eq_left hp]
        split
        · have hm := Rat.mul_nonneg (show 0 ≤ k - hits e by grind) ha
          grind
        · exact Rat.mul_nonneg hk ha
      · rw [ite_eq_right hp]
        have hz : hits e = 0 := by grind
        simp [hz]
    simp only [total]
    grind
#print axioms truncated

theorem tail (xs : List Entry) (k : Rat) (h : ∀ e ∈ xs, ok e) :
    k * total (fun e => if k < marks e then wt e else 0) xs ≤
      total (fun e => marks e * wt e) xs := by
  induction xs with
  | nil => simp [total]
  | cons e xs ih =>
    have hx := ih (fun t ht => h t (by simp [ht]))
    obtain ⟨ha,hb,hc⟩ := h e (by simp)
    have he : k * (if k < marks e then wt e else 0) ≤ marks e * wt e := by
      split
      · have hm := Rat.mul_nonneg (show 0 ≤ marks e - k by grind) ha
        grind
      · have hm := Rat.mul_nonneg (show 0 ≤ marks e by grind) ha
        grind
    simp only [total]
    grind
#print axioms tail

theorem square (x : Rat) : 0 ≤ x*x := by
  by_cases h : 0 ≤ x
  · exact Rat.mul_nonneg h h
  · have h' : 0 ≤ -x := by grind
    have p := Rat.mul_nonneg h' h'
    grind
#print axioms square

-- Split the squared norm of a big component into fast and slow terms.
theorem forcePrice (small fast slow K b loss : Rat)
    (hs : small ≤ K * loss) (hf : fast*fast ≤ 18*b*loss) :
    small+(fast+slow)*(fast+slow) ≤ (K+36*b)*loss + 2*slow*slow := by
  have h := square (fast-slow)
  grind
#print axioms forcePrice

-- Exact contribution needed at the angular union, with no division by H.
theorem credit (test cost error C U rate H : Rat)
    (a : test ≤ C * U + cost + error)
    (g : C * (rate * H) + cost + error ≤ test) (p : 0 < C) :
    rate * H ≤ U := by
  apply Rat.le_of_mul_le_mul_left _ p
  grind
#print axioms credit

theorem joint (s t U d rate H width : Rat)
    (p : 0 ≤ rate) (r : rate*H ≤ U)
    (upper : U ≤ d * (s-t)) (area : width*t ≤ H) :
    (d+width*rate)*t ≤ d*s := by
  have a := Rat.mul_nonneg p (show 0 ≤ H-width*t by grind)
  grind
#print axioms joint

-- Innovations on either side are orthogonal in the martingale.
theorem bridge (p q x : Rat) :
    (p+q)*(x*x*p + (1-x)*(1-x)*q) =
    p*q + ((p+q)*x-q)*((p+q)*x-q) := by
  grind
#print axioms bridge

end Moving
