import Thermal.PinScore

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {β : ℝ} {o : Fin (N 0)} {r d : ℕ} {E : Finset (Site N)}
variable {f g : Config N → ℝ} {ι : Type} [Fintype ι]
variable {F G : ι → Config N → ℝ} {R S : Site N → Prop}

def pinReads (E : Finset (Site N)) (o : Fin (N 0)) (r d : ℕ) (f : Config N → ℝ) :=
  Continuous f ∧ (∀ X, 0 < f X) ∧
  ∀ V W : Config N, (∀ e, pinned o r d E e → V e = W e) → f V = f W

theorem pin_reads (β : ℝ) (E : Finset (Site N)) (o : Fin (N 0)) (r d : ℕ)
    (hf : pinTest R f) : pinReads E o r d (bulkMean β E o r d f) :=
  ⟨bulk_cont β E o r d hf.1,pin_positive β E o r d hf.1 hf.2.1,
    fun _ _ he => bulk_pins β f he⟩

def pinInfoBound (β : ℝ) (o : Fin (N 0)) (r l d : ℕ) (b : ℝ) :=
  ∀ (ι : Type) [Fintype ι] [Nonempty ι] (F G : ι → Config N → ℝ),
    (∀ i, pinReads (stripGrid N) o r d (F i)) →
    (∀ i, pinReads (stripGrid N) o l d (G i)) → pinScore β F G ≤ b

/-- Every positive finite separated test has a score controlled by
the corresponding pin bound. There is no factor for the number of terms. -/
theorem pin_info_grid [Nonempty ι] {l : ℕ} {b : ℝ} (hb : 0 < β) (hd : 0 < d)
    (hN : ∀ i, 2 ≤ N i) (h₂ : N 2 % 2 = 0) (h₃ : N 3 % 2 = 0) (hsep : r+d < l)
    (hi : pinInfoBound β o r l d b)
    (hf : ∀ i, pinTest (fun x => ribbonHeight o x ≤ r) (F i))
    (hg : ∀ i, pinTest (fun x => l+d ≤ ribbonHeight o x) (G i)) :
    pinScore β F G ≤ b + 8 * (stripKeys N).card * stripToll β 4 4 d := by
  have hr : ∀ i j : Dir, i ≠ j → canReflect N i ∨ canReflect N j := fun i _ _ => Or.inl (hN i)
  obtain ⟨_,ca,ma,ra⟩ := strip_collection hb hd hr (strip_grid_family h₂ h₃ o r hd)
  obtain ⟨_,cb,mb,rb⟩ := strip_collection hb hd hr (strip_grid_family h₂ h₃ o l hd)
  have hh := hi ι _ _ (fun i => pin_reads β _ o r d (hf i)) (fun i => pin_reads β _ o l d (hg i))
  unfold stripGrid at hh
  apply (pin_score_two ca cb ra rb hsep hf hg).trans
  exact add_le_add hh (by linarith only [ma,mb])

#print axioms pin_reads
#print axioms pin_info_grid
end
end GapChain.Thermal
