namespace R2456.SeedShortB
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
    later 2 3 144000000 17280001 := by decide +kernel
#print axioms step0
theorem step1 :
    cost 3 4 6 17280001 29047522 4144564 ∧
    cost 3 4 6 29047522 50051427 8561607 ∧
    cost 3 4 6 50051427 89132355 18480506 ∧
    later 3 4 89132355 18480507 := by decide +kernel
#print axioms step1
theorem step2 :
    cost 4 6 8 18480507 25509294 1288391 ∧
    cost 4 6 8 25509294 35437997 2109618 ∧
    cost 4 6 8 35437997 49619610 3495265 ∧
    later 4 4 49619610 49619610 := by decide +kernel
#print axioms step2
theorem terminal :
    49619610 * 200 ≤ D := by decide +kernel
#print axioms terminal
end R2456.SeedShortB
