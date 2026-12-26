namespace R2456.RelativeGaugeB

theorem letterAlgebra : (0:Int)+1=1 ∧ (1:Int)+(-1)=0 ∧
    (-1:Int)+1=0 ∧ (-2:Int)+1= -1 ∧ 1+2=3 ∧ 4-(1+2)=1 ∧ 4-(1+1)=2 := by decide +kernel
#print axioms letterAlgebra

theorem localGhost (a c b d t : Nat)
    (w : a+c+2*b+2*d+t=5) (gh : c=b+2*d+1) :
    (b=0 ∧ d=0 ∧ c=1 ∧ t+a=4) ∨
    (b=1 ∧ d=0 ∧ c=2 ∧ a+t=1) ∨
    (b=0 ∧ d=1 ∧ c=3 ∧ t=0 ∧ a=0) := by
  by_cases hb : b=0
  · by_cases hd : d=0 <;> omega
  · omega
#print axioms localGhost
theorem ghostShift (a c b d t : Nat)
    (w : a+c+2*b+2*d+t=3) (gh : c+1=b+2*d) :
    (b=1 ∧ d=0 ∧ c=0 ∧ a+t=1) ∨
    (b=0 ∧ d=1 ∧ c=1 ∧ t=0 ∧ a=0) := by omega
#print axioms ghostShift
theorem noPotential (m t : Nat) (h : m+t=4) (hd : 1≤t) (hm : m>0) :
  (m=1 ∧ t=3) ∨ (m=2 ∧ t=2) ∨ (m=3 ∧ t=1) := by omega
#print axioms noPotential
theorem growth (n l m r b : Int) :
   n+2-2*l + (m+b-2*r)-2 = (n+m)+b-2*(l+r) ∧
   n+b-2*l-2 = n+b-2*(l+1) ∧
   n+b-2*l-1 = n+(b-1)-2*l ∧
   n-1+b-2*l = n+(b-1)-2*l ∧
   (n+b-2*l)+m-2*r=n+m+b-2*(l+r) := by omega
#print axioms growth
theorem cubic : (1:Int)+2-2*1=1 ∧ (1:Int)+2-2*0=3 ∧ (5:Int)-4=1 := by decide +kernel
#print axioms cubic
theorem radial : 4*2=8 ∧ 4-2=2 ∧ 4-3=1 ∧ 4-1=3 := by decide +kernel
#print axioms radial
theorem mollifier (v : Int) : 4*v-4*v=0 ∧ 4*v-v=3*v := by omega
#print axioms mollifier
theorem transverse (x y z w : Int) :
   let q := x*x+y*y+z*z+w*w
   (q-x*x)*x+(-x*y)*y+(-x*z)*z+(-x*w)*w=0 := by
  dsimp
  grind
#print axioms transverse
theorem projector (q x y delta : Int) :
   -(x*y) - (q*delta-x*y) = -q*delta ∧
   ((q*delta-x*y)*q) - q*x*y + x*y*q = (q*delta-x*y)*q := by grind
#print axioms projector
theorem rotationSpins : (3-2=1) ∧ (3+2=5) ∧
    (3-0=3) ∧ (1+2=3) ∧ (3-2+1=2) := by decide +kernel
#print axioms rotationSpins
theorem gaugeDepth (w d w1 w2 v k : Int) :
    (w1+w2)-(w1+w2)=0 ∧
    (w-d)+(v-4)+4-w1-w2=(w+v-w1-w2)-d ∧
    (w-d)+(v-4)+4-4=(w+v-3)-(d+1) ∧
    (w-d)+(v-3)+4-w1-w2=(w+v-w1-w2)-(d-1) ∧
    (w-d)-4=(w-3)-(d+1) ∧
    w-d=(w-1)-(d-1) ∧
    k+(w-d)-k=w-d := by omega
#print axioms gaugeDepth
end R2456.RelativeGaugeB
