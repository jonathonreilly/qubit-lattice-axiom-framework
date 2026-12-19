namespace R2456.SeedOne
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
    cost 2 3 4 81300000 117082403 12668858 ∧
    cost 2 3 4 117082403 171632735 22485378 ∧
    cost 2 3 4 171632735 257686150 41365342 ∧
    later 2 2 257686150 257686150 := by decide +kernel
#print axioms step0
theorem step1 :
    cost 2 4 5 257686150 328714348 10805313 ∧
    cost 2 4 5 328714348 421827453 17793841 ∧
    cost 2 4 5 421827453 545702949 29779171 ∧
    later 2 3 545702949 127477770 := by decide +kernel
#print axioms step1
theorem step2 :
    cost 3 5 6 127477770 159311073 10086565 ∧
    cost 3 5 6 159311073 200524266 14800563 ∧
    cost 3 5 6 200524266 254646527 22040914 ∧
    later 3 4 254646527 74917571 := by decide +kernel
#print axioms step2
theorem step3 :
    cost 4 6 8 74917571 107520215 11148982 ∧
    cost 4 6 8 107520215 156902943 19653805 ∧
    cost 4 6 8 156902943 234116760 35821912 ∧
    later 4 5 234116760 91577891 := by decide +kernel
#print axioms step3
theorem step4 :
    cost 5 8 10 91577891 119937544 8439724 ∧
    cost 5 8 10 119937544 158508385 13185105 ∧
    cost 5 8 10 158508385 211893555 20979175 ∧
    later 5 6 211893555 98026005 := by decide +kernel
#print axioms step4
theorem step5 :
    cost 6 10 13 98026005 132106146 7382527 ∧
    cost 6 10 13 132106146 179592348 12316285 ∧
    cost 6 10 13 179592348 246950282 20941891 ∧
    later 6 8 246950282 71913878 := by decide +kernel
#print axioms step5
theorem step6 :
    cost 8 13 16 71913878 91610280 4877074 ∧
    cost 8 13 16 91610280 117411977 7299325 ∧
    cost 8 13 16 117411977 151603803 11057423 ∧
    later 8 10 151603803 53197060 := by decide +kernel
#print axioms step6
theorem step7 :
    cost 10 16 20 53197060 68718447 3461923 ∧
    cost 10 16 20 68718447 89289405 5263564 ∧
    cost 10 16 20 89289405 116851138 8094923 ∧
    later 10 13 116851138 30755504 := by decide +kernel
#print axioms step7
theorem step8 :
    cost 13 20 25 30755504 39782853 2028732 ∧
    cost 13 20 25 39782853 51738630 3039431 ∧
    cost 13 20 25 51738630 67723613 4599146 ∧
    later 13 16 67723613 21386598 := by decide +kernel
#print axioms step8
theorem step9 :
    cost 16 25 32 21386598 28043110 1028558 ∧
    cost 16 25 32 28043110 36924717 1581005 ∧
    cost 16 25 32 36924717 48862906 2449234 ∧
    later 16 16 48862906 48862906 := by decide +kernel
#print axioms step9
theorem terminal :
    48862906 * 200 ≤ D := by decide +kernel
#print axioms terminal
end R2456.SeedOne
