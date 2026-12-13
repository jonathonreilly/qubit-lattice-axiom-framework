namespace R2456

theorem nullCoords (a b : Int) :
    (a+b)^2-(b-a)^2 = 4*a*b ∧ 2*a+(b-a)=a+b ∧
    (a+b)+(b-a)=2*b := by
  grind
#print axioms nullCoords

theorem stripMargins :
    1 + 256 / 128 < 256 / 32 ∧
    2 * 256 + 1 < 3 * 256 ∧
    3 * 8 + 1 < 5 * 8 ∧ 2 * 4 + 1 < 6 * 4 ∧
    4 * (4 - 1) / 2 = 6 := by decide
#print axioms stripMargins

theorem costIncrement (c leftOld rightOld leftNew rightNew : Int) :
    (c + leftOld + rightNew) + (c + leftNew + rightOld) =
    (c + leftOld + rightOld) + (c + leftNew + rightNew) := by
  grind
#print axioms costIncrement

theorem swapPairWeights (c f g F G : Int) :
    (c*f*G)*(c*F*g) = (c*f*g)*(c*F*G) := by
  grind
#print axioms swapPairWeights

end R2456
