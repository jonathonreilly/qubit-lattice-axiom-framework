import Std

-- probe which tools are available in the bare 4.36.0 toolchain
example (x : Rat) : 0 ≤ x * x := by grind
example (x y : Rat) (h : 0 ≤ x) (h2 : 0 ≤ y) : 0 ≤ x * y := Rat.mul_nonneg h h2
#check @Rat.mul_nonneg
#check @Rat.le_total
#check @Rat.neg_nonneg
#check @Nat.choose
#check @Rat.mul_self_nonneg
