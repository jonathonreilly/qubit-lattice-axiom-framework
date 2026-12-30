import WilsonResponseSupport

/-! A bound on all the local measurements at once. -/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ) (d : Step) (p : Face N)
attribute [local instance] countable prob

def synth (a : Face N → ℝ) : Obs G N := ∑ p, a p • probe β d p

def budget := 400*(256*price β d)

theorem budget_pos : 0 < budget β d := by unfold budget price; positivity

theorem gram (hn : 2 ≤ N) (a : Face N → ℝ) :
    test (law G N β) (synth β d a) (synth β d a) ≤ budget β d * ∑ p, a p ^ 2 := by
  classical
  let μ := law G N β
  let f := fun p : Face N => a p • probe β d p
  let B := 256*price β d
  have bp : 0 ≤ B := by unfold B price; positivity
  let r := fun p q => if near p q then a p ^ 2 * B else 0
  have small (p : Face N) : test μ (f p) (f p) ≤ a p ^ 2 * B := by
    change (Wave.square μ).q (a p • probe β d p) ≤ _
    rw [(Wave.square μ).scale]
    exact mul_le_mul_of_nonneg_left (probe_bound β d p hn) (sq_nonneg _)
  have entry (p q : Face N) : 2*test μ (f p) (f q) ≤ r p q + r q p := by
    by_cases h : near p q
    · have k : near q p := ⟨h.2,h.1⟩
      simp only [r,h,k,↓reduceIte]
      have u : 0 ≤ test μ (f p-f q) (f p-f q) := (Wave.square μ).pos _
      rw [map_sub,symmetry _ (_-_) _,symmetry _ (_-_) _,map_sub,map_sub,
        symmetry μ (f q) (f p)] at u
      linarith only [small p,small q,u]
    have k : ¬near q p := fun t => h ⟨t.2,t.1⟩
    simp only [r,h,k,↓reduceIte,f,map_smul,smul_eq_mul]
    rw [symmetry,map_smul,symmetry,sparse β d p q h]
    simp
  have rows (p : Face N) : ∑ q, r p q ≤ budget β d * a p ^ 2 := by
    unfold r
    rw [← sum_filter,sum_const,nsmul_eq_mul]
    have v : (((univ.filter (near p)).card):ℝ) ≤ 400 := by exact_mod_cast degree p
    refine (mul_le_mul_of_nonneg_right v (mul_nonneg (sq_nonneg _) bp)).trans_eq ?_
    change _ = 400*B * _
    ring
  have t := sum_le_sum (s := univ) fun p _ => sum_le_sum (s := univ) fun q _ => entry p q
  simp only [sum_add_distrib,← mul_sum] at t
  rw [sum_comm (f := fun p q => r q p)] at t
  have h := sum_le_sum (s := univ) fun p _ => rows p
  rw [← mul_sum] at h
  have eq : test μ (∑ p, f p) (∑ p, f p) = ∑ p, ∑ q, test μ (f p) (f q) := by
    rw [map_sum]
    refine sum_congr rfl fun p _ => ?_
    rw [symmetry,map_sum]
  change test μ (∑ p, f p) (∑ p, f p) ≤ _
  rw [eq]
  linarith only [t,h]

theorem bessel (hn : 2 ≤ N) (g : Obs G N) :
    ∑ p, (test (law G N β) (probe β d p) g)^2 ≤ budget β d * test (law G N β) g g := by
  let μ := law G N β
  let a := fun p => test μ (probe β d p) g
  let z := synth β d a
  let C := budget β d
  have h : 0 ≤ test μ (C • g - z) (C • g - z) := (Wave.square μ).pos _
  rw [map_sub,symmetry _ (_-_) _,symmetry _ (_-_) _,map_sub,map_sub,map_smul,
    symmetry μ (C • g) _,symmetry μ (C • g) _,map_smul,map_smul] at h
  have e : test μ z g = ∑ p, a p ^ 2 := by
    rw [symmetry]
    unfold z synth
    rw [map_sum]
    apply sum_congr rfl
    intro p _
    rw [map_smul,smul_eq_mul,symmetry,sq]
  have b : test μ z z ≤ C * ∑ p, a p ^ 2 := gram β d hn _
  simp only [smul_eq_mul] at h
  change ∑ p, a p ^ 2 ≤ C * test μ g g
  apply le_of_mul_le_mul_left _ (show 0 < C from budget_pos β d)
  linarith only [h,b,congrArg (C * ·) e]

#print axioms gram
#print axioms bessel
end ObliqueWilson.Response
