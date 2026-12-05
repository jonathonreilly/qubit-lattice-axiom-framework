import Init
/- Lead replay for row 2212: the four rational claims of Margins.lean with
   denominators cleared by hand (pi bounds 31/10 and 22/7, w = 1/361). -/
namespace LeadReplay2212
-- 640/(9 p^4) + 512/(45 p^2) < 2, p = 31/10
theorem wide1 : 640*10^4*(45*31^2) + 512*10^2*(9*31^4) < 2*(9*31^4)*(45*31^2) := by decide
#print axioms wide1
-- (2u/3 + 3u^2/128) < 22/9, u = 22/7, i.e. 44/21 + 1452/6272 < 22/9
theorem wide2 : 3*22^2 = 1452 ∧ 128*7^2 = 6272 ∧ 44*6272*9 + 1452*21*9 < 22*21*6272 := by decide
#print axioms wide2
-- 22*37*5^4/(3*31^4) < 37/200
theorem cube1 : 22*37*5^4*200 < 37*3*31^4 := by decide
#print axioms cube1
-- 25/576 > 1/24 + 1/700
theorem cube2 : 576*700 + 576*24 < 25*24*700 := by decide
#print axioms cube2
-- 26*362*361^3/(9*360^5) < 1/100
theorem cube3 : 26*362*361^3*100 < 9*360^5 := by decide
#print axioms cube3
-- 17/90 + 37/200 + 1/100 < 13/80 + 2/9 (all times 3600)
theorem budget1 : 90*40 = 3600 ∧ 200*18 = 3600 ∧ 100*36 = 3600 ∧ 80*45 = 3600 ∧ 9*400 = 3600 ∧
    17*40 + 37*18 + 1*36 < 13*45 + 2*400 := by decide
#print axioms budget1
-- 13/80 < 44*49/(27*484)
theorem budget2 : 13*27*484 < 44*49*80 := by decide
#print axioms budget2
end LeadReplay2212
