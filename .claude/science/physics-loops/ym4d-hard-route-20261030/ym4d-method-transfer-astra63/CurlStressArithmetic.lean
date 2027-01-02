namespace R2456

theorem curlTrace (t trJ dxJ dyT : Int) :
    3*(t+trJ) + dxJ - t - dyT - trJ =
      2*(t+trJ) + dxJ - dyT := by omega
#print axioms curlTrace

theorem spatialAverages :
    3 * 5 = 15 ∧ 3*3 + 6*1 = 15 ∧ 2*3-2*1=4 ∧ 3^2=9 := by decide
#print axioms spatialAverages

theorem shearShell (s r : Int) :
    4*3*(s+r)*r = 12*(r^2+s*r) ∧
    18*r*s + 6*r^2 + 2*(s+r)*r = 8*r^2 + 20*s*r ∧
    12*(2*s^2) + 4*2*s*(r+r) * 2 = 24*s^2 + 16*s*r := by grind
#print axioms shearShell

theorem spinMultiplicity (w : Int) :
     3*(2+w)*(2*w+1) + 3*w = 6*(1+3*w+w*w) := by grind
#print axioms spinMultiplicity

theorem spinCurl (s r : Int) :
    2*s*(s^2 + 3*s*(s+2*r)+(s+2*r)^2) =
        10*s^3 + 20*s^2*r + 8*s*r^2 := by grind
#print axioms spinCurl

theorem spinComparison (s r : Int) :
    6*(s+r)*(6*s^2+4*s*r)-3*(10*s^3+20*s^2*r+8*s*r^2)=6*s^3 ∧
    3*(10*s^3+20*s^2*r+8*s*r^2)-5*(s+r)*(6*s^2+4*s*r)=10*s^2*r+4*s*r^2 := by grind
#print axioms spinComparison

theorem spinPhysical (s r : Int) :
   (s+2*r)^2 - 4*(s+r)*r = s^2 := by grind
#print axioms spinPhysical

end R2456
