import WilsonResponseVariance
import WilsonPair

/-! The exact incidence matrix for the four oriented corner averages. -/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ) (d : Step) (p : Face N)
attribute [local instance] countable prob

def deltaFace (q : Face N) (p : Face N) : ℝ := if p = q then 1 else 0

def patch (x : Site N) (a b : Fin 4) (h : a < b) (p : Face N) :=
  (deltaFace ⟨(x,a,b),h⟩ p + deltaFace ⟨(x-Pi.single a 1,a,b),h⟩ p +
   deltaFace ⟨(x-Pi.single b 1,a,b),h⟩ p +
   deltaFace ⟨(x-Pi.single a 1-Pi.single b 1,a,b),h⟩ p) / 4

def stencil (x : Site N) (p : Face N) :=
  patch x 0 2 (by decide) p + patch x 0 3 (by decide) p -
    (patch x 1 2 (by decide) p + patch x 1 3 (by decide) p)

def stress (x : Site N) : Obs G N := source (stencil x)

theorem sample (x : Site N) (a b : Fin 4) (h : a < b) (f : Face N → ℝ) :
    ∑ p, patch x a b h p * f p =
      (f ⟨(x,a,b),h⟩ + f ⟨(x-Pi.single a 1,a,b),h⟩ +
       f ⟨(x-Pi.single b 1,a,b),h⟩ + f ⟨(x-Pi.single a 1-Pi.single b 1,a,b),h⟩) / 4 := by
  simp [patch,deltaFace,div_mul_eq_mul_div,add_mul,← sum_div,sum_add_distrib]

theorem stress_eval (x : Site N) (U : Field G N) : stress x U = mark G x U := by
  rw [stress,apply_source]
  simp only [stencil,sub_mul,add_mul,sum_sub_distrib,sum_add_distrib,
    sample x _ _ _ (energy G U),mark,sides,atCorner,Bool.false_eq_true,↓reduceIte]

theorem read_stress (hn : 2 ≤ N) (x : Site N) :
    test (law G N β) (probe β d p) (stress x) = stencil x p * (4*d.y^2) :=
  read_source β d p hn _

theorem stress_pair (x y : Site N) :
    test (law G N β) (stress x) (stress y) = pair G β (y-x) := by
  rw [symmetry]
  change (∫ U, stress x U * stress y U ∂law G N β) = _
  rw [pair,← translate_int x ct β (fun U => mark G 0 U * mark G (y-x) U)]
  simp only [translate_mark,stress_eval,add_zero,add_sub_cancel]

def weights (a : Site N → ℝ) (p : Face N) := ∑ x, a x * stencil x p

theorem combine (a : Site N → ℝ) : source (weights a) = ∑ x, a x • stress x := by
  simp only [source,weights,stress,sum_smul,mul_smul,smul_sum]
  rw [sum_comm]

#print axioms stress_eval
#print axioms read_stress
#print axioms stress_pair
#print axioms combine
end ObliqueWilson.Response
