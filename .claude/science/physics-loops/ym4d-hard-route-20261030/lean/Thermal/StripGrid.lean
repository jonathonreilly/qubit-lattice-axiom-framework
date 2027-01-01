import Thermal.StripParity

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {r d : ℕ} {o : Fin (N 0)}

theorem strip_grid_half (h₂ : N 2 % 2 = 0) (h₃ : N 3 % 2 = 0) :
    2 * (stripGrid N).card = Fintype.card (Site N) := by
  let f (x : Site N) : ℕ := if x ∈ stripGrid N then 1 else 0
  have ha : ∑ x, f (step x 2) = ∑ x, f x := Equiv.sum_comp (stepBijection N 2) f
  have hh : ∑ x, f x = (stripGrid N).card := by simp [f]
  have he (x : Site N) : f (step x 2) + f x = 1 := by
    simp only [f,strip_grid_step h₂ h₃ x (Or.inl (rfl : (2:Dir) = 2))]
    by_cases h : x ∈ stripGrid N <;> simp [h]
  have h := Finset.sum_congr (s₁ := Finset.univ) rfl (fun x _ => he x)
  simp only [Finset.sum_add_distrib,ha,hh,Finset.sum_const,smul_eq_mul,mul_one,
    Finset.card_univ] at h
  omega

theorem strip_grid_family (h₂ : N 2 % 2 = 0) (h₃ : N 3 % 2 = 0)
    (o : Fin (N 0)) (r : ℕ) (hd : 0 < d) :
    stripFamily o r d 4 4 (stripKeys N) (stripColumn (N := N)) := by
  refine ⟨?_,fun _ hu _ hv h => strip_grid_disjoint h₂ h₃ hu hv h⟩
  intro u hu
  have hs (x : Site N) (hx : x ∈ collar o r d (stripColumn u)) : x ∈ stripGrid N :=
    Finset.mem_biUnion.mpr ⟨_,hu,((collar_mem _).mp hx).1⟩
  have he (a : ℕ) : ((collar o a 1 (stripColumn u)).card:ℝ) ≤ 4 := by
    exact_mod_cast strip_column_size o a 1 u
  refine ⟨fun x hx hy => ?_,?_,he r,he _⟩
  · exact (strip_grid_step h₂ h₃ x (Or.inl rfl)).mp (hs _ hy) (hs _ hx)
  have hh := strip_column_size o r d u
  exact_mod_cast (show (collar o r d (stripColumn u)).card ≤ d*4 by omega)

theorem strip_grid_two {β : ℝ} {l : ℕ} {f g : Config N → ℝ} (hb : 0 < β) (hd : 0 < d)
    (hN : ∀ i, 2 ≤ N i) (h₂ : N 2 % 2 = 0) (h₃ : N 3 % 2 = 0) (hsep : r+d < l)
    (hf : bulkReads (fun x => ribbonHeight o x ≤ r) f)
    (hg : bulkReads (fun x => l+d ≤ ribbonHeight o x) g)
    (cf : Continuous f) (cg : Continuous g) (pf : ∀ X, 0 < f X) (pg : ∀ X, 0 < g X)
    (bf : ∀ X, f X ≤ 1) (bg : ∀ X, g X ≤ 1) :
    |wilsonCov β f g - wilsonCov β (bulkMean β (stripGrid N) o r d f)
      (bulkMean β (stripGrid N) o l d g)| ≤
      8 * (stripKeys N).card * stripToll β 4 4 d := by
  refine (strip_two hb hd hd (fun i _ _ => Or.inl (hN i)) (strip_grid_family h₂ h₃ o r hd)
    (strip_grid_family h₂ h₃ o l hd) hsep hf hg cf cg pf pg bf bg).trans ?_
  exact le_of_eq (by ring)

#print axioms strip_grid_half
#print axioms strip_grid_family
#print axioms strip_grid_two
end
end GapChain.Thermal
