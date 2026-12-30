import WilsonResponseLocal
import WilsonResponsePacking

/-!
Application to conditional means under the Wilson measure. A
local mark has a fixed loss at the first cut. For observables
with the rotation law the bound improves with the support size.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ) (d : Step) (p : Face N)
attribute [local instance] countable prob
variable (D : Depth N) (K : ℕ → Bool)

omit [NeZero N] in
theorem outside_kept {f : Obs G N} (h : Kept D K f) (k : K (D.r p.val.1) = false) :
    outside p f := by
  intro U V e
  have a : sew D K U V = V := by
    funext x
    by_cases v : x = p.val.1
    · subst x
      simp [sew,k]
    simp [sew,e x v]
  exact (h U V).symm.trans (congrArg f a)

theorem projection_decay (hn : 2 ≤ N) (f : Obs G N) (S : Finset (Face N))
    (lin : ∀ p ∈ S, harmonic (choose β) p f)
    (hide : ∀ p ∈ S, K (D.r p.val.1) = false) :
    let g := project D K ct β f
    test (law G N β) g g ≤ factor β ^ ((bases S).card / 25) * test (law G N β) f f := by
  let g := project D K ct β f
  let μ := law G N β
  have a := project_kept D K ct β f
  have b := decay β hn f g S lin (fun p hp => outside_kept p D K a (hide p hp))
  have e : test μ g g = test μ g f := project_test D K ct β f g a
  rw [symmetry _ f g,← e,sq,← mul_assoc] at b
  rcases ((Wave.square μ).pos g).eq_or_lt with z|pos
  · change test μ g g ≤ _
    change 0 = test μ g g at z
    rw [← z]
    exact mul_nonneg (pow_nonneg (factor_bounds β).1 _) ((Wave.square μ).pos _)
  exact le_of_mul_le_mul_right b pos

theorem first_cut (hn : 2 ≤ N) (r : ℕ) (hr : 2 < r) :
    powerAt D β G r + loss β ≤ pair G β (0 : Site N) := by
  let μ := law G N β
  let f := stress (0 : Site N)
  let g : Obs G N := ⟨predict D β r,predict_cont D ct β r⟩
  have k : Kept D (tailMask r) g := predict_keep D β r
  have t : test μ g f = test μ g g := by
    change (∫ U, stress 0 U * predict D β r U ∂μ) = _
    simp only [stress_eval]
    exact test_prediction D ct β r g.continuous k
  let S := univ.filter (fun p : Face N => D.r p.val.1 ≤ 2)
  have off (p : Face N) (hp : p ∈ S) : outside p g := by
    have b := (mem_filter.mp hp).2
    exact outside_kept p D _ k (by simp [tailMask,show ¬ r ≤ D.r p.val.1 by omega])
  have a := regression β hn (stencil (0 : Site N)) g S off
  have s : ∑ p ∈ S, stencil (0 : Site N) p ^ 2 = 1 := by
    rw [← diag hn (0 : Site N)]
    simp only [sq,contact]
    apply sum_subset (filter_subset _ _)
    intro p hp miss
    have u : D.r 0 + 2 < D.r p.val.1 := by
      rw [D.origin,zero_add]
      exact lt_of_not_ge (fun k => miss (mem_filter.mpr ⟨hp,k⟩))
    rw [vanish p hn D 0 (Or.inl u),zero_mul]
  change _ ≤ penalty β * test μ (f-g) (f-g) at a
  rw [s,map_sub,symmetry μ (_-_) f,symmetry μ (_-_) g,map_sub,map_sub,symmetry μ f g,t] at a
  have x : test μ f f = pair G β (0 : Site N) := by
    unfold f
    rw [stress_pair,sub_zero]
  have y : test μ g g = powerAt D β G r := by
    unfold powerAt
    simp only [sq]
    rfl
  rw [x,y] at a
  have p : 0 < penalty β := by have := scale_pos β; unfold penalty; positivity
  rw [add_comm,← le_sub_iff_add_le,loss,div_le_iff₀ p]
  linarith only [a]

#print axioms outside_kept
#print axioms projection_decay
#print axioms first_cut
end ObliqueWilson.Response
