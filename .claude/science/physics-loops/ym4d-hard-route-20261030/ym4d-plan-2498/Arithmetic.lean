import Init

namespace Plan2498

-- lost j counts discarded endpoints 1,...,j. cost j is d times the number
-- of marked indices in [0,j), with lambda = 1/d. The step hypothesis says
-- each discarded endpoint has a witnessing past block.
theorem pastCover (cost lost : Nat → Nat)
    (start : lost 0 = 0)
    (mono : ∀ j, cost j ≤ cost (j+1))
    (lip : ∀ i j, i ≤ j → lost j + i ≤ lost i + j)
    (step : ∀ j, lost j < lost (j+1) →
        ∃ i, i ≤ j ∧ cost i + (j+1) ≤ cost (j+1) + i)
    (n : Nat) : lost n ≤ cost n := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    cases n with
    | zero => omega
    | succ j =>
      by_cases h : lost j < lost (j+1)
      · obtain ⟨i, hij, pay⟩ := step j h
        have hi : i < j+1 := by omega
        have earlier := ih i hi
        have amount := lip i (j+1) (by omega)
        omega
      · have earlier := ih j (by omega)
        have more := mono j
        omega
#print axioms pastCover

theorem densitySlack (a b d n : Nat)
    (pos : 0 < d) (high : 4*d*a < n) (middle : 2*b ≤ n) :
    b + a + d*a < n := by
  have ha : a ≤ d*a := by
    simpa using Nat.mul_le_mul_right a pos
  rw [Nat.mul_assoc] at high
  omega
#print axioms densitySlack

theorem timeFactors :
    (2:Nat)^3 = 8 ∧ 2^4 - 1 = (15:Nat) ∧
    (2:Rat) - 1/8 = 15/8 ∧ (2:Rat) - 2^2/8 = 3/2 ∧
    (4:Nat) * 3 = 12 ∧ (8:Nat) * 3 = 24 := by decide +kernel
#print axioms timeFactors

theorem boxCosts :
    (4:Rat)/64 - 1 ≤ -(1/2)/64 ∧
    (16:Rat)/64 - 1 ≤ -(1/2)/64 ∧
    (20:Rat)/64 - 1/2 ≤ -(1/4)/64 ∧
    (8:Nat)+8+4 = 20 ∧ (8:Nat)*3 = 24 ∧ (8:Nat)+4 = 12 := by decide +kernel
#print axioms boxCosts

theorem momentCosts :
    (1:Rat)/3 + (2/3)/4 = 1/2 ∧
    (1:Rat)/4/3 = 1/12 ∧ (1:Rat)/12/64 = 1/768 ∧
    (24:Rat)/64 - 3/2 ≤ -1-1/768 ∧
    (16:Rat)/64 - 3/2 ≤ -1-1/768 ∧
    (2:Rat)*(-1-1/768) ≤ -2-1/512 := by decide +kernel
#print axioms momentCosts

theorem observationCosts :
    (2:Rat) + (1/512)/2 - 2 - 1/512 = -1/1024 ∧
    (2:Rat) + (1/512)/2 - 2 = 1/1024 ∧
    (2:Rat) - (2+(1/512)/2) = -1/1024 ∧
    0 < (1:Rat)/1024 := by decide +kernel
#print axioms observationCosts

theorem cellCosts (k : Nat) :
    3*k + 3 = 3*(k+1) ∧ 3^4-1 = (80:Nat) ∧ (80:Nat)^2 = 6400 ∧
    (4:Nat)*3/2 = 6 ∧ (6:Nat)-1 = 5 ∧ (1:Rat)/12 < 1/6 := by
  constructor
  · omega
  · decide +kernel
#print axioms cellCosts

end Plan2498
