namespace R2456.LogFlux
theorem powers (j : Int) :
    (3-j)+(j-2)-1=0 ∧ (j+2)-2-2-2=j-4 ∧
    (j+2)-2-2=j-2 ∧ (-1)+(-2)+2+1=0 ∧ (-1)+(-4)+1= -4 := by omega
#print axioms powers
theorem endpoint :
   (16:Int)-1>0 ∧ 8>1 ∧ (2:Int)*8>1 ∧ (1:Int)+2=3 ∧
   (2:Int)*2*2=8 ∧ (8:Int)*3=4*6 ∧ (4:Int)*1*6=24 ∧
   (12:Int)*2=24 ∧ (2:Int)*12=24 ∧ (4:Int)*2=8 ∧
   (1:Int)+2=3 ∧ (3:Int)+2=5 ∧ (5:Int)+2=7 := by decide +kernel
#print axioms endpoint
theorem euler (d : Int) :
    (d-3+1)*(d-2+2)*(d-1+3)*(d+4)=(d-2)*d*(d+2)*(d+4) ∧
    (d-2)*d*(d+2)*(d+4)=d^4+4*d^3-4*d^2-16*d := by grind
#print axioms euler
theorem radial (m f w p q : Int) :
    (f+m*p)*(m*q-w)+f*w=m*(m*p*q+f*q-p*w) ∧
    (f+m*p)*(m*(-p)-(1-f))+f*(1-f)=m*(-m*p^2-p) := by grind
#print axioms radial
theorem lower (j : Int) :
    4*j+2*(2*(1-j))=4 ∧ (72:Int)=3*24 ∧ (4:Int)*6=24 := by omega
#print axioms lower
theorem hankel (r l : Int) :
    -2*(r^2+l^2)+8*l^2+2*(r^2+l^2)=8*l^2 ∧
    2*(1+l^2)^2*4=8*(1+2*l^2+l^4) := by grind
#print axioms hankel
theorem sign :
   (2:Int)*(-1)*(-1)*(-1)= -2 ∧ (-2:Int)*(-1)*(-1)= -2 ∧
   (1:Int)*2*2=4 ∧ (2:Int)*(-2+1)= -2 ∧ (-3:Int)-(-1)= -2 ∧
   (4:Int)*1=2*2 ∧ 2*2*2*3=4*6 := by decide +kernel
#print axioms sign
theorem delta (d a : Int) (ha : a>0) (hd : 12*d≤a) :
    2*d-a<0 ∧ 4*2*d*144≤4*a*24 ∧ 12*(a-2*d)≥10*a := by omega
#print axioms delta
theorem strict :
    (6:Int)-1=5 ∧ 5^2=25 ∧ 12^2=144 ∧
    25>2*12 ∧ 2*12=24 ∧ 12*3=36 ∧
    5*6<36 ∧ (2:Int)*6=12 := by decide +kernel
#print axioms strict
end R2456.LogFlux
