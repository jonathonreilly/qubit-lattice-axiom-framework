namespace R2456
theorem logPacketMargin (d D : Int) :
  (64*D-(64*d+4))+1-64*D+64*d+1 = -2 := by omega
#print axioms logPacketMargin

theorem logPacketMesh :
  2*2 < 8 ∧ 1<2 ∧ 2<3 ∧ 3<4 ∧ 2<5 ∧ 1+7=8 ∧
  (1+1+1=3) ∧ (16>8) ∧ 2*1<4 := by decide
#print axioms logPacketMesh

theorem logPacketPrice (d : Nat) : 1+(d+1)+1 = d+3 := by omega
#print axioms logPacketPrice

theorem logPacketIndices (n l : Int) :
  (n-1+l)+(n-l)=2*n-1 ∧ (n-1+(1-l))=n-l := by omega
#print axioms logPacketIndices

end R2456
