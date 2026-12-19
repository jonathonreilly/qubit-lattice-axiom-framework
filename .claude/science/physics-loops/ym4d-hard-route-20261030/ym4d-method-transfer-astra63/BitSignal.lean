namespace R2456.BitSignal

theorem noise : (2:Nat)*2=4 ∧ 2*4=8 ∧ 2*2*2/4=2 ∧ 2*1=2 ∧
    2*3=6 ∧ 2*5+2=12 ∧ 2*6+2=14 ∧ 5>3 ∧ 6>5 ∧ 6+1=7 ∧
    3+2=5 ∧ 5-3=2 ∧ 2+2=4 := by decide +kernel
#print axioms noise

theorem mirror : (2:Nat)^2=4 ∧ 4-1=3 ∧ 2+1=3 ∧ 2-1=1 ∧
    2*32=64 ∧ 32*125=4*1000 ∧ 64*125=8*1000 ∧
    4*2=8 ∧ 2*4=8 ∧ 4/2=2 ∧ 2*2*2=8 := by decide +kernel
#print axioms mirror

theorem letters (b : Nat) : 2^(b+1) = 2^b * 2 ∧
    (b+1)*2 = b*2+2 ∧ (b+1)^2=(b+1)*(b+1) := by
   refine ⟨rfl,?_,?_⟩
   · omega
   · rw [Nat.pow_two]
#print axioms letters

theorem rank (r : Nat) (h : 0<r) :
    2*r>r ∧ 2*r-1≥1 ∧ 2*r-1+1=2*r ∧ 2*r-r=r ∧ 2*r+1≤4*r ∧
    r+1≤2*r := by omega
#print axioms rank

theorem dilation (t : Nat) : 2*(2*t)=4*t ∧ 4*t/2=2*t ∧ 4*t/4=t ∧
    2*t - t= t := by omega
#print axioms dilation

theorem algebra (u v h z w : Int) :
   (1+u*z+v*w+h*z*w)*h - (u+h*w)*(v+h*z) = h-u*v := by
   simp only [Int.add_mul,Int.mul_add,Int.one_mul]
   have A : (u*z)*h=u*(h*z) := by ac_rfl
   have B : (v*w)*h=h*w*v := by ac_rfl
   have C : h*z*w*h = h*w*(h*z) := by ac_rfl
   rw [A,B,C]
   omega
#print axioms algebra

end R2456.BitSignal
