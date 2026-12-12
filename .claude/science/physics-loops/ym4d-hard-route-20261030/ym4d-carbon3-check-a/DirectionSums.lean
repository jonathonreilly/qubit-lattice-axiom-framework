import Data8
import Data12

open SquareCheck

theorem total8_0 : Table8.pay0.foldl (·+·) 0 = 12359418628 := by decide +kernel
#print axioms total8_0

theorem total8_1 : Table8.pay1.foldl (·+·) 0 = 12359418628 := by decide +kernel
#print axioms total8_1

theorem total8_2 : Table8.pay2.foldl (·+·) 0 = 12754897056 := by decide +kernel
#print axioms total8_2

theorem total8_3 : Table8.pay3.foldl (·+·) 0 = 12754897056 := by decide +kernel
#print axioms total8_3

theorem total12_0 : Table12.pay0.foldl (·+·) 0 = 27953561750 := by decide +kernel
#print axioms total12_0

theorem total12_1 : Table12.pay1.foldl (·+·) 0 = 27953561750 := by decide +kernel
#print axioms total12_1

theorem total12_2 : Table12.pay2.foldl (·+·) 0 = 28601301060 := by decide +kernel
#print axioms total12_2

theorem total12_3 : Table12.pay3.foldl (·+·) 0 = 28601301064 := by decide +kernel
#print axioms total12_3
