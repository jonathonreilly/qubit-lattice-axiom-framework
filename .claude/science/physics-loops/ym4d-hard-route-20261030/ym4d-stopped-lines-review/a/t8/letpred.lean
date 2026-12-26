abbrev P := {n : Nat} → Fin n → Prop
def both (p q : P) : P := fun {_} F => p F ∧ q F
def A (k : Nat) : P := fun {_} _ => k = k
def plain (k : Nat) : P := both (A k) (A k)
def bad (k : Nat) : P := let u := k; @both (@A u) (@A u)
