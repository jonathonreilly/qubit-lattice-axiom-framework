import WilsonResponseMove

/-! One step of a contraction against exterior probes. -/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ) (d : Step) (p : Face N)
attribute [local instance] countable prob

def harmonic (p : Face N) (f : Obs G N) : Prop :=
  pull d p true f + pull d p false f = (2*d.x) • f

def deviation (g : Obs G N) :=
  transport β d p true g + transport β d p false g - (2*d.x) • g

theorem test_deviation {f g : Obs G N} (h : outside p g) :
    test (law G N β) f (deviation β d p g) =
    test (law G N β) g (pull d p true f + pull d p false f - (2*d.x) • f) := by
  let μ := law G N β
  rw [deviation,map_sub,map_add,map_smul,symmetry μ f _,symmetry μ f _,symmetry μ f g,
    adjoint β d p _ h,adjoint β d p _ h,map_sub,map_add,map_smul]

theorem mean_deviation {g : Obs G N} (h : outside p g) :
    test (law G N β) g (deviation β d p g) = (2*(1-d.x)) * test (law G N β) g g := by
  rw [test_deviation β d p h,pull_out d p true h,pull_out d p false h,
    map_sub,map_add,map_smul,smul_eq_mul]
  ring

theorem bound_deviation (hn : 2 ≤ N) {g : Obs G N} (h : outside p g) :
    test (law G N β) (deviation β (choose β) p g) (deviation β (choose β) p g) ≤
      12 * test (law G N β) g g := by
  let μ := law G N β
  let t := choose β
  let a := transport β t p true g + transport β t p false g
  have v : 0 ≤ test μ g g := (Wave.square μ).pos g
  have l : price β t ≤ 3 := by
    have k : 400*(256*price β t) ≤ 307200 := (calibrated β).2
    linarith
  have b : test μ a a ≤ 12 * test μ g g := by
    have s := (two μ _ _ (second β t p hn true h) (second β t p hn false h)).1
    linarith only [s,mul_le_mul_of_nonneg_right l v]
  have e : test μ g a = 2 * test μ g g := by
    have u := mean_deviation β t p h
    rw [deviation,map_sub,map_smul,smul_eq_mul] at u
    unfold a
    linarith only [u]
  change test μ (a - (2*t.x) • g) (a - (2*t.x) • g) ≤ _
  rw [map_sub,map_smul,symmetry μ (_-_) a,symmetry μ (_-_) g,
    map_sub,map_smul,map_sub,map_smul,symmetry μ a g,e]
  simp only [smul_eq_mul]
  have k : t.x^2 ≤ 2*t.x := by nlinarith only [t.pos,t.hi]
  linarith only [b,mul_le_mul_of_nonneg_right k v]

def gapStep (β : ℝ) := 1-(choose β).x
def factor (β : ℝ) := 1-gapStep β ^ 2/3

theorem factor_bounds : 0 ≤ factor β ∧ factor β < 1 := by
  have a := (choose β).pos
  have e : gapStep β = 1/scale β := by change 1-(1-1/scale β) = _; ring
  have h : 0 < gapStep β := e.symm ▸ one_div_pos.mpr (scale_pos _)
  have b : gapStep β ≤ 1 := sub_le_self _ a
  unfold factor
  constructor <;> nlinarith

def improve (g : Obs G N) := g - (gapStep β/6) • deviation β (choose β) p g

theorem preserve {f g : Obs G N} (h : outside p g) (hf : harmonic (choose β) p f) :
    test (law G N β) f (improve β p g) = test (law G N β) f g := by
  rw [improve,map_sub,map_smul,test_deviation β _ p h,hf,sub_self,map_zero,smul_zero,sub_zero]

theorem shrink (hn : 2 ≤ N) {g : Obs G N} (h : outside p g) :
    test (law G N β) (improve β p g) (improve β p g) ≤ factor β * test (law G N β) g g := by
  let μ := law G N β
  let z := deviation β (choose β) p g
  have b : test μ z z ≤ 12*test μ g g := bound_deviation β p hn h
  have e : test μ g z = 2*gapStep β * test μ g g := mean_deviation β _ p h
  change test μ (g - (gapStep β/6) • z) (g - (gapStep β/6) • z) ≤ _
  rw [map_sub,map_smul,symmetry μ (_-_) g,symmetry μ (_-_) z,map_sub,map_smul,map_sub,
    map_smul,symmetry μ z g,e]
  simp only [smul_eq_mul,factor]
  linarith only [mul_le_mul_of_nonneg_left b (sq_nonneg (gapStep β))]

theorem improve_out (q : Face N) (far : q.val.1 ∉ Local.nbr p.val.1)
    {g : Obs G N} (h : outside q g) : outside q (improve β p g) := by
  intro U V k
  simp only [improve,deviation,ContinuousMap.sub_apply,ContinuousMap.add_apply,
    ContinuousMap.smul_apply,h U V k,remote β _ p _ q far h U V k]

#print axioms bound_deviation
#print axioms factor_bounds
#print axioms preserve
#print axioms shrink
#print axioms improve_out
end ObliqueWilson.Response
