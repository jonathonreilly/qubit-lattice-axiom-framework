namespace R2456

-- Logs doubled to avoid halves in the shell and Hessian estimates.
theorem rayShellPrice (z s : Int) :
  2*s-2*(s+z)-3*(s-z)= z-3*s ∧ s-3*s = -2*s := by omega
#print axioms rayShellPrice
theorem squaredThickness : 1<(2:Nat) ∧ (2:Nat)<3 ∧ (3:Nat)-2=1 := by decide
#print axioms squaredThickness
theorem angularTailPrice (t e : Int) :
  2*t-2*(2*t-e)= -2*t+2*e := by omega
#print axioms angularTailPrice
theorem transversePrices (s z : Int) :
  (-3*z+2*s-3*(s-z) = -s) ∧ (-3*z+2*s-2*(s-z) = -z) ∧
  (-3*z-2*s+2*s+(s+z)-2*(s-z) = -s) ∧
  (-3*z-4*s+2*s+2*(s+z)-2*(s-z) = z-2*s) := by omega
#print axioms transversePrices
theorem centralPrices (s z : Int) :
  (-4*z-2*s+2*s+(s+z)-3*(s-z) = -2*s) ∧
  (-4*z-4*s+2*s+2*(s+z)-3*(s-z) = z-3*s) := by omega
#print axioms centralPrices
theorem sumMargins :
    (1:Nat)*8+1*2 ≤ 4*4 ∧ (1:Nat)*16 < 4*8 ∧
    (2:Nat)*105 < 3*99 ∧ (105:Nat)<200 ∧ 3*(100-99)<99 := by decide
#print axioms sumMargins
theorem fourthShell (s z l : Int) :
  (4*(s-z)+3*l-3*s+2*(z-s)-l = 2*(l-z)-s) ∧
  (4*(s-z)+3*l-3*s+(z-s)-2*s = 3*(l-z)-2*s) ∧
  (4*(s-z)+3*l-3*s+l-3*s=4*(l-z)-2*s) ∧
  (4*(s-z)+2*l-2*s+2*(z-s)-l = l-2*z) ∧
  (4*(s-z)+2*l-2*s+(z-s)-2*l = s-3*z) := by omega
#print axioms fourthShell
theorem gramFourth :
  (4:Nat)*3*2*1=24 ∧ (2:Nat)*24=48 ∧ (2:Nat)*2=4 ∧
  (-4:Int)+4=0 ∧ (2:Int)*(-1)+(-2)*(-1)=0 := by decide
#print axioms gramFourth
theorem quadraticSpan (a b c : Int) :
  (a-b)+b=a ∧ (c-b)+b=c ∧ 0+0+b=b := by omega
#print axioms quadraticSpan
theorem chargeShell (r z : Int) :
  (2*r-(r+z)-3*(r-z)= 2*(z-r)) ∧
  (-2*r+2*r-3*(r-z)=3*(z-r)) ∧
  (-2*r-2*z+2*r+(r+z)-3*(r-z)=2*(z-r)) := by omega
#print axioms chargeShell
theorem localSigns :
  (-2:Int)*(-1)=2 ∧ (2:Int)*2=4 ∧ (-1:Int)*(-1)=1 ∧
  (4:Nat)*1=4 := by decide
#print axioms localSigns
end R2456
