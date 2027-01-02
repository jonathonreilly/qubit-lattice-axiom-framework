namespace R2456.TraceRate

theorem relative : 4*(25-24)*500 = 25*80 := by decide +kernel
#print axioms relative

theorem entries : 4*(25-24) < 24 ∧ 4*(25-24) < 25*(26-16) ∧
   4*(25-24) < 25*(30-16) ∧ 4*(25-24) < 25*40 := by decide +kernel
#print axioms entries

theorem radii : 24*20 > 19*25 ∧ 19*9 > 8*20 ∧ 24*100 > 80*25 := by decide +kernel
#print axioms radii

theorem products : 2*2 = 4 ∧ 1+4 < 9 ∧ 1+4 < 10 ∧ 4*4=16 := by decide +kernel
#print axioms products

theorem units : 500 * 24 > 80 * 25 ∧ 3 * 3 = 9 := by decide +kernel
#print axioms units

end R2456.TraceRate
