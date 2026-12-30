import WilsonScreenRelative
import WilsonScreenPower
import WilsonScreenDegree

/-!
Absolute summation test at the outer radius, with a completely
unrestricted residual at the inner radius.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response.Screen
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ)
attribute [local instance] countable prob

def size (f : Obs G N) := Real.sqrt (test (law G N β) f f)

theorem size_sq (f : Obs G N) : size β f ^ 2 = test (law G N β) f f :=
  Real.sq_sqrt ((Wave.square _).pos _)

variable {ι : Type*} (I : Finset ι) (a : ι → ℝ) (u : ι → Obs G N) (q : ι → ℝ)

def amount := ∑ i ∈ I, |a i| * q i * size β (u i)

theorem paid_sum (f g : Obs G N) (nonneg : ∀ i ∈ I, 0 ≤ q i)
    (price : ∀ i ∈ I, test (law G N β) g (u i) ^ 2 ≤
      q i ^ 2 * (test (law G N β) (u i) (u i) * test (law G N β) g g)) :
    test (law G N β) g f ≤
      (size β (f-combine I a u) + amount β I a u q) * size β g := by
  let μ := law G N β
  have nn (v : Obs G N) : 0 ≤ size β v := Real.sqrt_nonneg _
  have e (v : Obs G N) : test μ g v ≤ size β v * size β g := by
    apply le_of_sq_le_sq _ (mul_nonneg (nn _) (nn _))
    rw [mul_pow,size_sq,size_sq,mul_comm]
    exact Orbit.cs β g v
  have k : test μ g (combine I a u) ≤ amount β I a u q * size β g := by
    rw [combine,map_sum,amount,sum_mul]
    apply sum_le_sum
    intro i hi
    have r := nonneg i hi
    rw [map_smul,smul_eq_mul]
    apply le_of_sq_le_sq _ (mul_nonneg (mul_nonneg (mul_nonneg (abs_nonneg _) r)
      (nn _)) (nn _))
    rw [mul_pow,mul_pow,mul_pow,mul_pow,size_sq,size_sq,sq_abs]
    exact (mul_le_mul_of_nonneg_left (price i hi) (sq_nonneg (a i))).trans_eq (by ring)
  rw [add_mul]
  have b := e (f-combine I a u)
  rw [map_sub] at b
  exact (sub_le_iff_le_add.mp b).trans (add_le_add_right k _)

variable (d : Depth N) (t z : ℕ)
def billAt :=
  (size β (Wave.probe d ct β t - combine I a u) + amount β I a u q)^2

theorem expansion (le : t ≤ z) (nonneg : ∀ i ∈ I, 0 ≤ q i)
    (price : ∀ i ∈ I, let g := Wave.probe d ct β z
                      test (law G N β) g (u i) ^ 2 ≤
                        q i ^ 2 * (test (law G N β) (u i) (u i) * test (law G N β) g g)) :
    powerAt d β G z ≤ billAt β I a u q d t := by
  let g := Wave.probe d ct β z
  have h := paid_sum β I a u q (Wave.probe d ct β t) g nonneg price
  rw [tower β d le] at h
  have e : size β g ^ 2 = powerAt d β G z := (size_sq β g).trans (tower β d le_rfl)
  rcases (Fold.power_nn d β G z).eq_or_lt with v|v
  · rw [← v]
    exact sq_nonneg _
  have b := pow_le_pow_left₀ v.le h 2
  rw [mul_pow,e,sq (powerAt _ _ _ _)] at b
  exact le_of_mul_le_mul_right b v

#print axioms size_sq
#print axioms paid_sum
#print axioms expansion
end ObliqueWilson.Response.Screen
