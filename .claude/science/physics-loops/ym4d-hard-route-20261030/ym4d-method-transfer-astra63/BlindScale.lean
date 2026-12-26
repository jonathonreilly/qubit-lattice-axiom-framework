namespace R2456.BlindScale
theorem packet :
    (1/8+1/4+3/8:Rat)=3/4 ∧
    (2/8-1/8:Rat)=1/8 ∧
    (16/8:Rat)=2 ∧ (1/2-1/9:Rat)=7/18 ∧
    (2/9:Rat)<1 ∧ (1/8:Rat)>0 := by decide +kernel
#print axioms packet
theorem support :
    (1/9*5:Rat)=5/9 ∧ (5/9-1:Rat)= -4/9 ∧
    (1/8+1/8:Rat)=1/4 ∧ (1+1/9:Rat)>1 ∧
    (1/9:Rat)<5/9 ∧ (1/16:Rat)<1/8 := by decide +kernel
#print axioms support
end R2456.BlindScale
