import WilsonResponseString

/-! A centered adjoint difference and its conditional second moment. -/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response.Screen
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ)
attribute [local instance] countable prob

def score (p : Face N) (g : Obs G N) : Obs G N :=
  g - (1/2 : ℝ) • (transport β (choose β) p true g + transport β (choose β) p false g)

def changeAt (p : Face N) (f : Obs G N) : Obs G N :=
  f - (1/2 : ℝ) • (pull (choose β) p true f + pull (choose β) p false f)

variable (p : Face N) {g : Obs G N}

theorem difference (h : outside p g) (f : Obs G N) :
    test (law G N β) (score β p g) f = test (law G N β) g (changeAt β p f) := by
  let μ := law G N β
  rw [score,changeAt,symmetry μ (_-_) f,map_sub,map_smul,map_add,
    symmetry μ f g,symmetry μ f (transport _ _ _ true _),
    symmetry μ f (transport _ _ _ false _),adjoint β _ p _ h,adjoint β _ p _ h,
    map_sub,map_smul,map_add]

theorem centered (h : outside p g) {f : Obs G N} (k : outside p f) :
    test (law G N β) (score β p g) f = 0 := by
  rw [difference β p h,changeAt,pull_out _ p _ k,pull_out _ p _ k,
    map_sub,map_smul,map_add,smul_eq_mul]
  ring

theorem active (h : outside p g) {f : Obs G N} (k : harmonic (choose β) p f) :
    test (law G N β) (score β p g) f = gapStep β * test (law G N β) g f := by
  rw [difference β p h,changeAt,k,map_sub,map_smul,map_smul]
  simp only [smul_eq_mul,gapStep]
  ring

theorem cost (hn : 2 ≤ N) (h : outside p g) :
    test (law G N β) (score β p g) (score β p g) ≤ 2 * test (law G N β) g g := by
  let μ := law G N β
  let d := choose β
  let a := transport β d p true g + transport β d p false g
  have l : price β d ≤ 3 := by
    have b : 400*(256*price β d) ≤ 307200 := (calibrated β).2
    linarith
  have u : test μ a a ≤ 12 * test μ g g := by
    have b := (two μ _ _ (second β d p hn true h) (second β d p hn false h)).1
    have v : 0 ≤ test μ g g := (Wave.square μ).pos g
    linarith only [b,mul_le_mul_of_nonneg_right l v]
  have e : test μ (g - (1/2 : ℝ) • a) g = 0 := centered β p h h
  rw [symmetry,map_sub,map_smul,smul_eq_mul] at e
  change test μ (g - (1/2 : ℝ) • a) (g - (1/2 : ℝ) • a) ≤ _
  rw [map_sub,map_smul,symmetry μ (_-_) g,symmetry μ (_-_) a,map_sub,map_smul,
    map_sub,map_smul,symmetry μ a g]
  simp only [smul_eq_mul]
  linarith only [u,e]

theorem score_out (q : Face N) (far : q.val.1 ∉ Local.nbr p.val.1)
    (h : outside q g) : outside q (score β p g) := by
  intro U V e
  simp only [score,ContinuousMap.sub_apply,ContinuousMap.smul_apply,
    ContinuousMap.add_apply,h U V e,remote β _ p _ q far h U V e]

#print axioms difference
#print axioms centered
#print axioms active
#print axioms cost
#print axioms score_out
end ObliqueWilson.Response.Screen
