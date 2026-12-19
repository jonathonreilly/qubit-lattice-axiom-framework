-- Row 2257, Lemma S (flux subadditivity), the finite case check.
-- e_i = true means "flux component i odd"; z_i = true means "twist in direction i".
-- (1 - (-1)^{e.z})/2 is the parity of the number of i with e_i && z_i.
def ind (b : Bool) : Nat := if b then 1 else 0

theorem r2257_subadd : ∀ e1 e2 e3 z1 z2 z3 : Bool,
    ind ((e1 && z1) ^^ (e2 && z2) ^^ (e3 && z3))
      ≤ ind (e1 && z1) + ind (e2 && z2) + ind (e3 && z3) := by decide

#print axioms r2257_subadd
