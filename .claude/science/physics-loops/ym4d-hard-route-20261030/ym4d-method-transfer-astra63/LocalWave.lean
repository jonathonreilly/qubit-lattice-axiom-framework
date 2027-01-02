namespace R2456.LocalWave

theorem blocks : (4:Nat)+1=5 ∧ 6+2+2=10 ∧ 5*2=10 ∧
     4-1=3 ∧ 1-1=0 ∧ 4-1-2=1 ∧ 4-1-3=0 ∧
     1+2+1=4 ∧ 2+2=4 ∧ 1+1=2 ∧ 5-2=3 ∧
     2*2=4 ∧ 2+3=5 ∧ 4+4=8 := by decide +kernel
#print axioms blocks

theorem scale (j b m d t : Int) (h : m>b) (u : b>4) (v : j>d-1) :
    m-b>0 ∧ m>4 ∧ d-1-j<0 ∧ (d+1)-(2+j)=d-1-j ∧
    (3+1+t) - (4+1) = t-1 := by omega
#print axioms scale

theorem spin (a b c : Int) : 2*a+2*a-4*a=0 ∧
    2*a-a=a ∧ (2*b+2*c-c)=2*b+c ∧
    2*(4*a)+a=9*a ∧ 2*a+2*a-a=3*a := by omega
#print axioms spin

theorem solve (x : Int) (h : 2*4*x+x=0) : x=0 := by omega
#print axioms solve

theorem scalar (phi dd tr : Int) :
   -3*(-2)*phi = 6*phi ∧ 6*2=3*4 ∧ 6*1=3*2 ∧
   -2*phi+(-2)*phi-(-1)*phi = -3*phi ∧
    4*dd-2*tr-2*phi+2*tr = 2*(2*dd-phi) := by omega
#print axioms scalar

theorem symmetry {x y z : Int} (a : x+y=0) (b : y+z=0) (c : z+x=0) :
    x=0 ∧ y=0 ∧ z=0 := by omega
#print axioms symmetry

theorem energies (j : Nat) : 2*(j+1)=2*j+2 ∧
     2*(j+1)-1=2*j+1 ∧ 2*j+1>0 ∧ 2*(j+1)>0 := by omega
#print axioms energies

theorem field : (2:Int)-1=1 ∧ 4-1=3 ∧
    4-2-2=0 ∧ 2-2=0 ∧ 4-2=2 ∧
    -3+1= -2 ∧ -3+2= -1 ∧ -2*2= -4 ∧
    -2+1= -1 ∧ -1+2=1 ∧ 4*2+1=9 ∧
    6*2-2*2=8 ∧ 3*2=6 ∧ 6-2=4 ∧ 2*2*2=8 := by decide +kernel
#print axioms field

end R2456.LocalWave
