/-
Row 2595. Exact finite part of "Theorem S-sharp" (check.md, own additions).
F(x) = (1+x)^2 exp(4 x^(3/2)) - 1, used three times from x0 = 1/256.
Upper bounds q1, q2, q3 for the three iterates, through
  exp(y) <= 1/(1-y)  (0 <= y < 1)   and   x^(3/2) <= r  whenever  x^3 <= r^2.
Units: q1 = 882/10^5, r1 = 8284/10^7, q2 = 21102/10^6, r2 = 30654/10^7, q3 = 55593/10^6.
Core Lean, no native_decide, no sorry.
-/
namespace SharpE
/-- (257/256)^2 * (1024/1023) <= 1 + q1 ; here x0^(3/2) = 1/4096 and 4/4096 = 1/1024. -/
theorem s1 : 257*257*1024*100000 <= (100000+882)*(256*256*1023) := by decide
/-- q1^3 <= r1^2 : 882^3/10^15 <= 8284^2/10^14. -/
theorem p1 : 882*882*882 <= 8284*8284*10 := by decide
/-- (1+q1)^2/(1-4 r1) <= 1 + q2 : 1-4 r1 = (10^7-33136)/10^7. -/
theorem s2 : (100000+882)*(100000+882)*10000000*1000000 <= (1000000+21102)*(100000*100000*(10000000-33136)) := by decide
/-- q2^3 <= r2^2 : 21102^3/10^18 <= 30654^2/10^14. -/
theorem p2 : 21102*21102*21102 <= 30654*30654*10000 := by decide
/-- (1+q2)^2/(1-4 r2) <= 1 + q3 : 1-4 r2 = (10^7-122616)/10^7. -/
theorem s3 : (1000000+21102)*(1000000+21102)*10000000*1000000 <= (1000000+55593)*(1000000*1000000*(10000000-122616)) := by decide
/-- q3^2 <= 203/256^2, and 203 < 256: the squared map contracts at x0. -/
theorem sq : 55593*55593*(256*256) <= 203*(1000000*1000000) := by decide
theorem contr : 203 < 256 := by decide
/-- Constants of the check: 64 e^(64 x) <= 64/(1-64 x) at x = 1/5041 and at x = 1/4225. -/
theorem c71 : 64*5041 < 71*(5041-64) := by decide
theorem c65 : 64*4225 < 65*(4225-64) := by decide
end SharpE
#print axioms SharpE.s1
#print axioms SharpE.p1
#print axioms SharpE.s2
#print axioms SharpE.p2
#print axioms SharpE.s3
#print axioms SharpE.p2
#print axioms SharpE.sq
#print axioms SharpE.contr
#print axioms SharpE.c71
#print axioms SharpE.c65
