namespace R2456.FluxResidual

theorem sphereMargins : 4 + 1 = 5 ∧ 4 * 4 > 4 ∧ 3*4 > 1 ∧
    2*(4-1)>4 := by decide +kernel
#print axioms sphereMargins

theorem powers : 8-2*4=0 ∧ 4+4=8 ∧ 4+3=7 ∧ 3*4=12 := by decide +kernel
#print axioms powers

theorem transverse : 2*3=6 ∧ 2*2=4 ∧ 2*3-4=2 := by decide +kernel
#print axioms transverse

theorem combine : 3*2*2=3*2+6 ∧ 3*4=3+6+3 ∧
   3*2*2-3*2=6 ∧ 3*2=6 := by decide +kernel
#print axioms combine

theorem endpoint : 3*2*2=4*3 ∧ 2*3*4=4*6 := by decide +kernel
#print axioms endpoint

end R2456.FluxResidual
