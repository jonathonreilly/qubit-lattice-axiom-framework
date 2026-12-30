import WilsonScreenFamily
import WilsonResponsePredict

/-!
Each subset can be tested with its own exterior function. The best
multipliers are conditional projections. The bound is independent
of the number of subsets.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response.Screen
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ)
attribute [local instance] countable prob

variable (d : Depth N) (K : ℕ → Bool)

def read (A : Finset (Face N)) (f : Obs G N) :=
  project d K ct β (mixed β A f)

variable {D : Finset (Face N)}

theorem swap (A : Finset (Face N)) (f g : Obs G N) :
    test (law G N β) (mixed β A g) f = test (law G N β) g (mixed β A f) := by
  apply integral_congr_ae
  filter_upwards with U
  simp only [mixed,ContinuousMap.mul_apply]
  ring

theorem best (A : Finset (Face N)) (f : Obs G N) :
    let μ := law G N β
    let h := read β d K A f
    test μ (mixed β A h) f = test μ h h := by
  dsimp only
  rw [swap]
  exact (project_test d K ct β _ _ (project_kept d K ct β _)).symm

def powerSum (D : Finset (Face N)) (f : Obs G N) :=
  ∑ A ∈ D.powerset, test (law G N β) (read β d K A f) (read β d K A f) / 2^A.card

theorem bessel (hn : 2 ≤ N) (sep : spaced D) (hide : ∀ p ∈ D, K (d.r p.val.1) = false)
    (f : Obs G N) : powerSum β d K D f ≤ test (law G N β) f f := by
  classical
  let μ := law G N β
  let h := fun A => read β d K A f
  let z := fun A : Finset (Face N) => (1 / (2:ℝ)^A.card) • mixed β A (h A)
  let v := ∑ A ∈ D.powerset, z A
  have out (A) (p) (hp : p ∈ D) : outside p (h A) :=
    outside_kept p d K (project_kept _ _ _ _ _) (hide p hp)
  have pair : test μ f v = powerSum β d K D f := by
    unfold v
    rw [powerSum,map_sum]
    apply sum_congr rfl
    intro A _
    change test μ f ((1/(2:ℝ)^A.card) • mixed β A (h A)) = test μ (h A) (h A) / _
    rw [map_smul,smul_eq_mul,symmetry μ f _,best,div_mul_eq_mul_div,one_mul]
  have orth (A) (ha : A ∈ D.powerset) (B) (hb : B ∈ D.powerset) (ne : B ≠ A) :
      test μ (z A) (z B) = 0 := by
    unfold z
    rw [map_smul,symmetry,map_smul,orthogonal β sep (out B) (out A)
      (mem_powerset.mp hb) (mem_powerset.mp ha) ne,smul_zero,smul_zero]
  have norm : test μ v v ≤ powerSum β d K D f := by
    change test μ v (∑ A ∈ D.powerset, z A) ≤ _
    rw [map_sum,powerSum]
    apply sum_le_sum
    intro A ha
    rw [symmetry]
    unfold v
    rw [map_sum,sum_eq_single_of_mem A ha (orth A ha)]
    change (Wave.square μ).q ((1/(2:ℝ)^A.card) • mixed β A (h A)) ≤
      test μ (h A) (h A) / 2^A.card
    rw [(Wave.square μ).scale]
    apply (mul_le_mul_of_nonneg_left (energy β hn sep (out A) A (mem_powerset.mp ha))
      (sq_nonneg _)).trans_eq
    dsimp only [μ]
    field_simp
  have t : 0 ≤ test μ (f-v) (f-v) := (Wave.square μ).pos _
  rw [map_sub,symmetry μ (f-v) f,symmetry μ (f-v) v,map_sub,map_sub,
    symmetry μ v f,pair] at t
  linarith only [t,norm]

#print axioms swap
#print axioms best
#print axioms bessel
end ObliqueWilson.Response.Screen
