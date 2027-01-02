namespace R2456.SeedShort
set_option maxRecDepth 10000
def D : Nat := 10000000000
def cost (a b h y x v : Nat) : Prop :=
  0<a ∧ a<b ∧ b≤h ∧ x<D ∧
  x^b * D^a ≤ v^a * D^b ∧
  (D+y)^h * D^b * (D+v)^a < (D+x)^b * D^(h+a)
instance (a b h y x v : Nat) : Decidable (cost a b h y x v) := by unfold cost; infer_instance
def later (a t x y : Nat) : Prop :=
  0<a ∧ a≤t ∧ x^t * D^a ≤ y^a * D^t
instance (a t x y : Nat) : Decidable (later a t x y) := by unfold later; infer_instance
theorem step0 :
    cost 2 3 4 49000000 69253511 5763187 ∧
    cost 2 3 4 69253511 99078893 9862153 ∧
    cost 2 3 4 99078893 143990827 17278349 ∧
    later 2 3 143990827 17278350 := by decide +kernel
#print axioms step0
theorem step1 :
    cost 3 4 6 17278350 29044629 4144014 ∧
    cost 3 4 6 29044629 50046176 8560410 ∧
    cost 3 4 6 50046176 89122361 18477743 ∧
    later 3 4 89122361 18477744 := by decide +kernel
#print axioms step1
theorem step2 :
    cost 4 6 8 18477744 25505410 1288097 ∧
    cost 4 6 8 25505410 35432484 2109126 ∧
    cost 4 6 8 35432484 49611689 3494428 ∧
    later 4 4 49611689 49611689 := by decide +kernel
#print axioms step2
theorem terminal :
    49611689 * 200 ≤ D := by decide +kernel
#print axioms terminal
end R2456.SeedShort
