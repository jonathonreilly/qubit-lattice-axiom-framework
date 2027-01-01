import Thermal.PolarRows

namespace GapChain.Thermal
open Wilson Filter
noncomputable section

/-- Bound the conditional laws in dual form. Test functions have values in [0,1].
For w i = 1 the integration variable is the new value of link i. -/
def variationBounds {R : Box} (β : ℝ) (s t : ℕ) (x z : Slice R) (c : Edge R → Edge R → ℝ) :=
  ∀ i j, i ≠ j → ∀ w v : Slice R, w i = 1 → (∀ l, l ≠ j → v l = w l) →
    ∀ f : C(SU2,ℝ), (∀ g, 0 ≤ f g ∧ f g ≤ 1) →
      meanTilt linkHaar (linkField β s t x z i w) f -
      meanTilt linkHaar (linkField β s t x z i v) f ≤ c i j

theorem variation_polar {R : Box} {β : ℝ} {s t : ℕ} {x z : Slice R}
    {c : Edge R → Edge R → ℝ} (h : variationBounds β s t x z c) : polarCosts β s t x z c :=
  fun i j hij w hw => h i j hij w (turn j (dark R) w) hw
    (fun _ hl => turn_other _ _ _ hl) polarRead polar_range

theorem variation_weight {r : ℝ} (hr : r < 3) :
    ∀ᶠ β : ℝ in atTop, ∀ (R : Box), R.Valid → ∀ s t : ℕ, ∀ x z : Slice R,
      ∀ c : Edge R → Edge R → ℝ, variationBounds β s t x z c →
        ∀ u : Edge R → ℝ, (∀ i, 0 < u i) →
          ∃ i, r*u i < ∑ j ∈ Finset.univ.erase i, c i j * u j := by
  filter_upwards [polar_uniform hr] with β hh
  intro R hv s t x z c hc u hu
  obtain ⟨a⟩ := has_vertex hv
  obtain ⟨i,_,hi⟩ := Finset.exists_min_image Finset.univ u ⟨(a,0),Finset.mem_univ _⟩
  have he := hh R hv s t x z c (variation_polar hc) i
  refine ⟨i,(mul_lt_mul_of_pos_right he (hu i)).trans_le ?_⟩
  rw [Finset.sum_mul]
  refine Finset.sum_le_sum fun j hj => mul_le_mul_of_nonneg_left (hi j (Finset.mem_univ _)) ?_
  have hn : i ≠ j := (Finset.mem_erase.mp hj).1.symm
  simpa using hc i j hn 1 1 rfl (fun _ _ => rfl) polarRead polar_range

#print axioms variation_polar
#print axioms variation_weight
end
end GapChain.Thermal
