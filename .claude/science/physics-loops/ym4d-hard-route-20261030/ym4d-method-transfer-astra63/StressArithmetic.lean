namespace R2456

theorem stressShellMargins :
    4^2*5 < 12^2 ∧ 4^2*2 < 12^2 ∧ 1+2^2=5 ∧ 1+1^2=2 ∧
    3 < 4 ∧ 2 < 3 ∧ 5-1=4 ∧ 5*1=1*5 ∧ 4-2=2 := by decide
#print axioms stressShellMargins

theorem stressTranslations (z : Int) :
    (1+z)-2*z = 1-z ∧ (1+z)+z=1+2*z ∧ 4+2*(-1: Int)=2 ∧
    (1+z)-z=1 := by grind
#print axioms stressTranslations

end R2456
