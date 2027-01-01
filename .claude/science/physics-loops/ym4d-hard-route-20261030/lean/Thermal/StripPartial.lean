import Thermal.StripApart

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {A B : Finset (Site N)} {β : ℝ} {f g : Config N → ℝ}

def stripSlice (B : Finset (Site N)) (f : Config N → ℝ) (Y Z : Config N) := f (refit B Z Y)

def stripPartial (β : ℝ) (A B : Finset (Site N)) (U : Config N)
    (f : Config N → ℝ) (Y : Config N) := ribbonIntegral β A (stripSlice B f Y) U

theorem strip_slice_cont (B : Finset (Site N)) (cf : Continuous f) (Y : Config N) :
    Continuous (stripSlice B f Y) :=
  cf.comp ((refit_cont B).comp (continuous_id.prodMk continuous_const))

theorem strip_partial_cont (β : ℝ) (A B : Finset (Site N)) (U : Config N)
    (cf : Continuous f) : Continuous (stripPartial β A B U f) := by
  have hc : Continuous (fun z : Config N × Config N =>
      density β (refit A U z.2) * f (refit B (refit A U z.2) z.1)) :=
    (((ribbon_density_cont β).comp (refit_fibre_cont A U)).comp continuous_snd).mul
      (cf.comp ((refit_cont B).comp
        (((refit_fibre_cont A U).comp continuous_snd).prodMk continuous_fst)))
  unfold stripPartial ribbonIntegral stripSlice
  simpa only [Measure.restrict_univ] using
    continuous_parametric_integral_of_continuous (μ := haar N)
      (f := fun Y X => density β (refit A U X) * f (refit B (refit A U X) Y))
      hc (isCompact_univ : IsCompact (Set.univ : Set (Config N)))

theorem strip_partial_pos (β : ℝ) (A B : Finset (Site N)) (U : Config N)
    (cf : Continuous f) (pf : ∀ X, 0 < f X) (Y : Config N) :
    0 < stripPartial β A B U f Y :=
  collar_integral_pos β A U (strip_slice_cont B cf Y) (fun _ => pf _)

theorem strip_slice_reads {P : Site N → Prop} (hf : ribbonReads (A ∪ B) P f) (Y : Config N) :
    ribbonReads A P (stripSlice B f Y) := by
  intro Z W he
  apply hf
  intro e h
  simp only [refit]
  split
  · rfl
  exact he e (h.imp_right fun t => t.imp_left fun hm ha => hm (Finset.mem_union_left _ ha))

theorem strip_partial_reads {P : Site N → Prop} (hf : ribbonReads (A ∪ B) P f)
    (β : ℝ) (U : Config N) : ribbonReads B P (stripPartial β A B U f) := by
  intro Y W he
  have eq : stripSlice B f Y = stripSlice B f W := by
    funext Z
    apply hf
    intro e h
    simp only [refit]
    split
    · exact he e (h.imp_right fun t => t.imp_left fun hm hb => hm (Finset.mem_union_right _ hb))
    rfl
  unfold stripPartial
  rw [eq]

#print axioms strip_slice_cont
#print axioms strip_partial_cont
#print axioms strip_partial_pos
#print axioms strip_slice_reads
#print axioms strip_partial_reads
end
end GapChain.Thermal
