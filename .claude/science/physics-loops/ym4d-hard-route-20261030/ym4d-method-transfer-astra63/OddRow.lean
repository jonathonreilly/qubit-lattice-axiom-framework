namespace R2456.OddRow
theorem signed : 2*(3:Int)=6 ∧ 2*(-4)= -8 ∧ 4*1/2=2 ∧
    (-2)*3= -6 ∧ 3*2=6 ∧ 24*3=2*36 ∧ 3*12=36 ∧ (-4)*(-1)=2*2 ∧
    (-2)*2=(-4:Int) ∧ 6*3=18 ∧ (3:Int)*24=4*18 := by decide +kernel
#print axioms signed
theorem meter (x a z u v g j : Int)
   (hh : 4*x+u+v-2*a=36*g)
   (hk : u-2*a+z=36*(g-j)) :
   z-v=4*x-36*j ∧ 2*a=4*x+u+v-36*g := by omega
#print axioms meter
theorem diagonal (x y p m a g : Int)
   (hz : 3*y=2*x)
   (hk : 4*y+2*(m-y+p)-4*a/3=24*g)
   (hd : 4*a=3*(4*a/3)) : 2*(x-a)=36*g-3*p-3*m := by omega
#print axioms diagonal
theorem remove (x y z w a b d e j : Int)
   (h1 : w = 4*x+y-36*j) (h2 : j=d+2*e)
   (h3 : 4*x+2*z-3*y-w=72*(a+b-e)+108*d) :
   z-2*y=36*(a+b+d-2*e) := by omega
#print axioms remove
theorem comm (x y v w a b f g u j k t : Int)
   (h1 : 2*a=4*x+y+v-36*(u+j+2*f))
   (h2 : 2*b=4*x+v+w-36*(j+k+2*g))
   (h3 : a+b-2*v=36*(f+g+j-2*t)) :
   8*x+y-2*v+w=36*(u+4*j+k+4*(f+g)-4*t) := by omega
#print axioms comm
theorem crossed (s q : Int) :
   (q-s)^2-2*s*q=s^2-4*s*q+q^2 ∧ 2*(q-s)*(-2)=4*(s-q) := by grind
#print axioms crossed
end R2456.OddRow
