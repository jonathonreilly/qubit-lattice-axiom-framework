namespace R2456.SeedChain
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
    cost 2 3 4 85000000 122649711 13583129 ∧
    cost 2 3 4 122649711 180258498 24201575 ∧
    cost 2 3 4 180258498 271600927 44760701 ∧
    later 2 2 271600927 271600927 := by decide +kernel
#print axioms step0
theorem step1 :
    cost 2 4 5 271600927 346864856 12031523 ∧
    cost 2 4 5 346864856 445809830 19874641 ∧
    cost 2 4 5 445809830 577956593 33403383 ∧
    later 2 3 577956593 138944973 := by decide +kernel
#print axioms step1
theorem step2 :
    cost 3 5 6 138944973 174097040 11694608 ∧
    cost 3 5 6 174097040 219843047 17252601 ∧
    cost 3 5 6 219843047 280310020 25866106 ∧
    later 3 4 280310020 85150036 := by decide +kernel
#print axioms step2
theorem step3 :
    cost 4 6 8 85150036 122875834 13620710 ∧
    cost 4 6 8 122875834 180609611 24272320 ∧
    cost 4 6 8 180609611 272169084 44901225 ∧
    later 4 5 272169084 110547391 := by decide +kernel
#print axioms step3
theorem step4 :
    cost 5 8 10 110547391 145671857 11518636 ∧
    cost 5 8 10 145671857 194010743 18218862 ∧
    cost 5 8 10 194010743 261944148 29453298 ∧
    later 5 6 261944148 126430090 := by decide +kernel
#print axioms step4
theorem step5 :
    cost 6 10 13 126430090 171633192 11420071 ∧
    cost 6 10 13 171633192 235565080 19357601 ∧
    cost 6 10 13 235565080 328091655 33624718 ∧
    later 6 8 328091655 105033278 := by decide +kernel
#print axioms step5
theorem step6 :
    cost 8 13 16 105033278 135145497 9173870 ∧
    cost 8 13 16 135145497 175352580 14007392 ∧
    cost 8 13 16 175352580 229925391 21755986 ∧
    later 8 10 229925391 89533111 := by decide +kernel
#print axioms step6
theorem step7 :
    cost 10 16 20 89533111 117179627 8131364 ∧
    cost 10 16 20 117179627 154731640 12686056 ∧
    cost 10 16 20 154731640 206620206 20150066 ∧
    later 10 13 206620206 64524498 := by decide +kernel
#print axioms step7
theorem step8 :
    cost 13 20 26 64524498 88513249 6943065 ∧
    cost 13 20 26 88513249 122769587 11485230 ∧
    cost 13 20 26 122769587 172712257 19417329 ∧
    later 13 17 172712257 49540578 := by decide +kernel
#print axioms step8
theorem step9 :
    cost 17 26 33 49540578 65960891 4621588 ∧
    cost 17 26 33 65960891 88576237 7254423 ∧
    cost 17 26 33 88576237 120207701 11572465 ∧
    later 17 21 120207701 42476788 := by decide +kernel
#print axioms step9
theorem step10 :
    cost 21 33 41 42476788 54579082 2779063 ∧
    cost 21 33 41 54579082 70518161 4156796 ∧
    cost 21 33 41 70518161 91721096 6282984 ∧
    later 21 27 91721096 24005879 := by decide +kernel
#print axioms step10
theorem step11 :
    cost 27 41 50 24005879 30271124 1495875 ∧
    cost 27 41 50 30271124 38343941 2141898 ∧
    cost 27 41 50 38343941 48825864 3091521 ∧
    later 27 32 48825864 18223097 := by decide +kernel
#print axioms step11
theorem step12 :
    cost 32 50 64 18223097 23843587 798258 ∧
    cost 32 50 64 23843587 31314485 1222087 ∧
    cost 32 50 64 31314485 41310706 1884074 ∧
    later 32 32 41310706 41310706 := by decide +kernel
#print axioms step12
theorem terminal :
    41310706 * 200 ≤ D := by decide +kernel
#print axioms terminal
end R2456.SeedChain
