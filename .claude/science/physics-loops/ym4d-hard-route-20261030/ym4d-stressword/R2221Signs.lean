/-! Row 2221: finite checks on the plane coefficients of T11 - T22 (core Lean, no Mathlib).
Axes 0,1,2 are spatial (physical 1,2,3); axis 3 is time (physical 4). -/

def diagL (i : Fin 4) : Int := if i = 0 then 1 else if i = 1 then -1 else 0
def planeSign (i j : Fin 4) : Int := diagL i + diagL j
def swap01 (i : Fin 4) : Fin 4 := if i = 0 then 1 else if i = 1 then 0 else i
/-- Reflection of axis k acts on a plane (i,j) by fixing it; we record the axes it keeps. -/
def reflectAxis (_k : Fin 4) (i : Fin 4) : Fin 4 := i

theorem table :
    planeSign 0 1 = 0 ∧ planeSign 0 2 = 1 ∧ planeSign 0 3 = 1 ∧
    planeSign 1 2 = -1 ∧ planeSign 1 3 = -1 ∧ planeSign 2 3 = 0 := by decide

theorem swap_odd : ∀ i j : Fin 4, planeSign (swap01 i) (swap01 j) = -planeSign i j := by decide

theorem symm : ∀ i j : Fin 4, planeSign i j = planeSign j i := by decide

theorem sum_zero :
    planeSign 0 1 + planeSign 0 2 + planeSign 0 3 + planeSign 1 2 + planeSign 1 3 + planeSign 2 3 = 0 := by
  decide

/-- Every permutation of the axes that fixes axes 0 and 1 fixes every coefficient. -/
theorem fix01 : ∀ p : Fin 4 → Fin 4, p 0 = 0 → p 1 = 1 →
    (∀ i j : Fin 4, i ≠ j → p i ≠ p j) → ∀ i j : Fin 4, planeSign (p i) (p j) = planeSign i j := by
  intro p h0 h1 hinj i j
  have hd : ∀ k : Fin 4, diagL (p k) = diagL k := by
    intro k
    by_cases k0 : k = 0
    · subst k0; rw [h0]
    by_cases k1 : k = 1
    · subst k1; rw [h1]
    have a : p k ≠ 0 := by rw [← h0]; exact hinj k 0 k0
    have b : p k ≠ 1 := by rw [← h1]; exact hinj k 1 k1
    simp [diagL, a, b, k0, k1]
  simp [planeSign, hd]

#print axioms table
#print axioms swap_odd
#print axioms symm
#print axioms sum_zero
#print axioms fix01
