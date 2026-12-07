namespace Row2335
-- twist criterion: 8*delta/(1+delta) < 1/1928, delta = 281609/4345181175
theorem twistConst : 8 * 281609 * 1928 < 4345181175 + 281609 := by decide
#print axioms twistConst
-- sufficient half-time trace: 515 t + t^2 <= 1/32768 at t = 1/16875521
theorem halfTrace : (515 * 16875521 + 1) * 32768 ≤ 16875521 * 16875521 := by decide
#print axioms halfTrace
-- later-crossing threshold: (1 + 1/2063)^4 <= 516/515
theorem quarticRoot : 2064 * 2064 * 2064 * 2064 * 515 ≤ 516 * (2063 * 2063 * 2063 * 2063) := by decide
#print axioms quarticRoot
-- 17-state control: period 2k passes, period k fails
theorem seventeenPass : 3145727 * 32768 < 137441050624 := by decide
#print axioms seventeenPass
theorem seventeenFail : 27262976 < 419635 * 32768 := by decide
#print axioms seventeenFail
-- row 2333 ceiling: (515^-2 + 2/32768)/(1 - 2/32768) = 281609/4345181175 < 1/4096
theorem ceilingEq : (32768 + 2 * 265225) * 4345181175 = 281609 * (265225 * (32768 - 2)) := by decide
#print axioms ceilingEq
theorem ceilingLt : 281609 * 4096 < 4345181175 := by decide
#print axioms ceilingLt
end Row2335
