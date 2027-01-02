/-! Row 2251: plane-coefficient tables for the diagonal stress components (axes 0..3, time = 3). -/
def mem (p : Fin 4 × Fin 4) (μ : Fin 4) : Int := if p.1 = μ ∨ p.2 = μ then 1 else 0
def planes : List (Fin 4 × Fin 4) := [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]

/-- Coefficient of F_p^2 in T_11 - T_22 equals the released d_p (13,14 -> 1; 23,24 -> -1; 12,34 -> 0). -/
theorem d_table : planes.map (fun p => mem p 0 - mem p 1) = [0, 1, 1, -1, -1, 0] := by decide
#print axioms d_table

/-- Sum over nu = 2,3,4 of the (T_11 - T_nunu) coefficients is 4[1 in p] - 2, i.e. 4 T_11 (traceless part). -/
theorem triplet_sum : ∀ p ∈ planes,
    (mem p 0 - mem p 1) + (mem p 0 - mem p 2) + (mem p 0 - mem p 3) = 4 * mem p 0 - 2 := by decide
#print axioms triplet_sum

/-- Exchange of axes 1 and 2 negates the d_p table (plane list permuted accordingly). -/
def swap01 (μ : Fin 4) : Fin 4 := if μ = 0 then 1 else if μ = 1 then 0 else μ
theorem d_exchange_odd : ∀ p ∈ planes,
    (mem (swap01 p.1, swap01 p.2) 0 - mem (swap01 p.1, swap01 p.2) 1) = -(mem p 0 - mem p 1) := by decide
#print axioms d_exchange_odd
