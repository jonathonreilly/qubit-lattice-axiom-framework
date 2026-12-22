import Std

namespace Pin

/-- Component incidence at integer times on a lifted strict grid. -/
theorem open_cover (s : Nat → Int) (hm : ∀ i j, i < j → s i < s j)
    (i j : Nat) (h : i + 2 ≤ j) (t u : Int)
    (ht : t < s (i + 2)) (hu : s j < u) : t + 2 ≤ u := by
  by_cases e : i + 2 = j
  · rw [e] at ht
    omega
  · have a := hm (i+2) j (by omega)
    omega
#print axioms open_cover

theorem gap_belongs_to_two (a b c d t : Int)
    (h1 : a < b) (h2 : c < d) (ht : b < t ∧ t < c) :
    (a < t ∧ t < c) ∧ (b < t ∧ t < d) := by
  omega
#print axioms gap_belongs_to_two

theorem add_hidden_partition_coordinate (p q : Int) :
    p^2 + q^2 + 2*p*q = (p+q)^2 := by grind
#print axioms add_hidden_partition_coordinate

theorem pin_resistance (m i d : Int) :
    i*d+(m+1-i)*d = (m+1)*d ∧
    2*(i*d)*((m+1-i)*d) = 2*i*(m+1-i)*d^2 := by
  constructor <;> grind
#print axioms pin_resistance

theorem odd_middle_pin (k : Int) :
    2*(k+1)*((2*k+1)+1-(k+1)) = (k+1)*((2*k+1)+1) := by
  grind
#print axioms odd_middle_pin

theorem cross_contraction (x y z a b c : Int) :
    (x*a+y*b+z*c)^2 + (x*b-y*a)^2 + (x*c-z*a)^2 + (y*c-z*b)^2 =
    (x^2+y^2+z^2)*(a^2+b^2+c^2) := by grind
#print axioms cross_contraction

theorem off_axis_sum (xs : List Int) (ys : List Int)
    (h : xs.length = ys.length) :
    2 * (List.zipWith (fun x y => x*y) xs ys).sum +
    (List.zipWith (fun x y => (x-y)^2) xs ys).sum =
    (xs.map (fun x => x^2)).sum + (ys.map (fun y => y^2)).sum := by
  induction xs generalizing ys with
  | nil =>
    cases ys <;> simp_all
  | cons a as ih =>
    cases ys with
    | nil => simp at h
    | cons b bs =>
      simp only [List.length_cons, Nat.succ.injEq] at h
      have t := ih bs h
      simp only [List.zipWith, List.map_cons, List.sum_cons]
      grind
#print axioms off_axis_sum

end Pin
