namespace R2456.SeedChainB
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
    cost 2 4 5 272000000 347386053 12067707 ∧
    cost 2 4 5 347386053 446499647 19936194 ∧
    cost 2 4 5 446499647 578886490 33510957 ∧
    later 2 3 578886490 139280439 := by decide +kernel
#print axioms step0
theorem step1 :
    cost 3 5 6 139280439 174530619 11743189 ∧
    cost 3 5 6 174530619 220411215 17326978 ∧
    cost 3 5 6 220411215 281067611 25982724 ∧
    later 3 4 281067611 85457020 := by decide +kernel
#print axioms step1
theorem step2 :
    cost 4 6 8 85457020 123338586 13697726 ∧
    cost 4 6 8 123338586 181328338 24417350 ∧
    cost 4 6 8 181328338 273332525 45189442 ∧
    later 4 5 273332525 111138402 := by decide +kernel
#print axioms step2
theorem step3 :
    cost 5 8 10 111138402 146477894 11620782 ∧
    cost 5 8 10 146477894 195130270 18387363 ∧
    cost 5 8 10 195130270 263536450 29740284 ∧
    later 5 6 263536450 127352899 := by decide +kernel
#print axioms step3
theorem step4 :
    cost 6 10 13 127352899 172925830 11563779 ∧
    cost 6 10 13 172925830 237411541 19611150 ∧
    cost 6 10 13 237411541 330800427 34088674 ∧
    later 6 8 330800427 106191092 := by decide +kernel
#print axioms step4
theorem step5 :
    cost 8 13 16 106191092 136680674 9343812 ∧
    cost 8 13 16 136680674 177417838 14276462 ∧
    cost 8 13 16 177417838 232755398 22192801 ∧
    later 8 10 232755398 90912732 := by decide +kernel
#print axioms step5
theorem step6 :
    cost 10 16 20 90912732 119040056 8338905 ∧
    cost 10 16 20 119040056 157278746 13021832 ∧
    cost 10 16 20 157278746 210175563 20707686 ∧
    later 10 13 210175563 65971581 := by decide +kernel
#print axioms step6
theorem step7 :
    cost 13 20 26 65971581 90562036 7191845 ∧
    cost 13 20 26 90562036 125723417 11913103 ∧
    cost 13 20 26 125723417 177072622 20176617 ∧
    later 13 17 177072622 51182453 := by decide +kernel
#print axioms step7
theorem step8 :
    cost 17 26 33 51182453 68208133 4864560 ∧
    cost 17 26 33 68208133 91694959 7648693 ∧
    cost 17 26 33 91694959 124611510 12227122 ∧
    later 17 21 124611510 44407284 := by decide +kernel
#print axioms step8
theorem step9 :
    cost 21 33 41 44407284 57111895 2984394 ∧
    cost 21 33 41 57111895 73871819 4471639 ∧
    cost 21 33 41 73871819 96211353 6773050 ∧
    later 21 27 96211353 25527324 := by decide +kernel
#print axioms step9
theorem step10 :
    cost 27 41 50 25527324 32226251 1645018 ∧
    cost 27 41 50 32226251 40874518 2360189 ∧
    cost 27 41 50 40874518 52129057 3414629 ∧
    later 27 32 52129057 19693228 := by decide +kernel
#print axioms step10
theorem step11 :
    cost 32 50 64 19693228 25793376 902572 ∧
    cost 32 50 64 25793376 33916368 1384410 ∧
    cost 32 50 64 33916368 44808534 2139199 ∧
    later 32 32 44808534 44808534 := by decide +kernel
#print axioms step11
theorem terminal :
    44808534 * 200 ≤ D := by decide +kernel
#print axioms terminal
end R2456.SeedChainB
