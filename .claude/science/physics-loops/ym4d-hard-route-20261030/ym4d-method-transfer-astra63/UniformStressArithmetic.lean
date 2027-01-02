namespace R2456

theorem uniformStressPowers :
    3+1=4 ∧ 5+1=6 ∧ 4+1=5 ∧
    4*2=8 ∧ 4*3=12 ∧ 2^4=16 ∧ 2^8=16^2 ∧
    4*2=8 ∧ 6*2=3*(2^2) ∧ 4*3=2*6 := by decide
#print axioms uniformStressPowers

theorem uniformStressWeights (w j k : Int) :
    w + k + (6-(w+k))=6 ∧ w+k+(j-(w+k))=j ∧
    w+k+(4-(w+k))=4 := by
  omega
#print axioms uniformStressWeights

theorem uniformStressAction (u v w x y z : Int) :
    (u+v+w)+(u+x+y)+(v+x+z)+(w+y+z)=2*(u+v+w+x+y+z) ∧
    (u+v+w)-(u+x+y)=v+w-x-y := by
  omega
#print axioms uniformStressAction

end R2456
