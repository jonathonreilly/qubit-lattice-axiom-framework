import Thermal.ModeSymmetry
import Thermal.WilsonGap

/-! A mode slower than the sheet estimate is visible in the ordinary
centre-invariant space. No magnetic sectors have been introduced. -/

namespace GapChain.Thermal
open Wilson Wilson.Assembly Kernel MeasureTheory
noncomputable section
variable {R : Box} {β : ℝ} {L : ℕ}

theorem real_ratio (hb : 0 < β) (hR : R.Valid) (j : ℕ)
    (hp : 0 < ((torusData β hb).spectrum R).ratio j) :
    ∃ f : C(Slice R, ℝ), realMode β
      (((torusData β hb).spectrum R).ratio j * ‖transfer β R‖) f ∧ 0 < ‖trial f‖^2 := by
  rw [torusData_spectrum β hb _ hR] at hp ⊢
  obtain ⟨hB,⟨t,ht,e,hz,hr,hn⟩,_⟩ := (transfer_boxSpectrum β hb R hR).choose_spec
  have hi : j ∈ Set.range e := by
    by_contra h
    exact hp.ne' (hn j h)
  obtain ⟨i,rfl⟩ := hi
  have he : i ≠ t := by rintro rfl; exact hp.ne' hz
  rw [hr i he,hB,div_mul_cancel₀ _ (norm_pos_iff.mpr (transfer_ne_zero β R)).ne']
  obtain ⟨w,b,k,_,hh,_⟩ := exists_positive_slot_basis (transfer β R) (transfer_compact β R)
    (transfer_positive hb.le R)
  exact real_mode hb.le i.1.property (b.orthonormal.norm_eq_one _) (hh i)

theorem real_top (hb : 0 < β) (hR : R.Valid) :
    ∃ f : C(Slice R, ℝ), realMode β ‖transfer β R‖ f ∧ 0 < ‖trial f‖^2 := by
  obtain ⟨_,⟨t,ht,_⟩,_⟩ := (transfer_boxSpectrum β hb R hR).choose_spec
  obtain ⟨w,b,k,_,hh,_⟩ := exists_positive_slot_basis (transfer β R) (transfer_compact β R)
    (transfer_positive hb.le R)
  rw [← ht]
  exact real_mode hb.le t.1.property (b.orthonormal.norm_eq_one _) (hh t)

theorem different_modes (hb : 0 ≤ β) {l m : ℝ} (hl : l < m)
    {f u : C(Slice R, ℝ)} (hf : realMode β l f) (hu : realMode β m u) :
    (∫ x, u x * f x ∂sliceHaar R) = 0 := by
  have h := form_symm hb u f
  rw [mode_form hf,mode_form hu] at h
  have he : (∫ x, f x * u x ∂sliceHaar R) = ∫ x, u x * f x ∂sliceHaar R :=
    integral_congr_ae (ae_of_all _ fun x => mul_comm _ _)
  rw [he] at h
  exact (mul_eq_zero.mp (by rw [sub_mul,h,sub_self] :
    (l-m) * (∫ x, u x * f x ∂sliceHaar R) = 0)).resolve_left (sub_ne_zero.mpr hl.ne)

theorem slow_even (hb : 0 < β) (hL : 3 ≤ L) (j : ℕ)
    (hs : Real.exp (-sheetRate β L) < ((torusData β hb).spectrum (cube L)).ratio j) :
    ∃ f : C(Slice (cube L), ℝ), realMode β
      (((torusData β hb).spectrum (cube L)).ratio j * ‖transfer β (cube L)‖) f ∧
      0 < ‖trial f‖^2 ∧ (∀ b x, f (seam (cube L) b * x) = f x) ∧
      ∀ u, realMode β ‖transfer β (cube L)‖ u → (∫ x, u x * f x ∂sliceHaar (cube L)) = 0 := by
  have hv : (cube L).Valid := ⟨hL,hL,hL⟩
  obtain ⟨f,hf,hn⟩ := real_ratio hb hv j ((Real.exp_pos _).trans hs)
  have ht := norm_pos_iff.mpr (transfer_ne_zero β (cube L))
  have hu := (finite_ratio hb hv j).trans_lt (sub_lt_self _ (fraction_bounds hb _).1)
  exact ⟨f,hf,hn,mode_even hb.le hf (mul_lt_mul_of_pos_right hs ht),
    fun _ => different_modes hb.le (mul_lt_of_lt_one_left ht hu) hf⟩

#print axioms real_ratio
#print axioms real_top
#print axioms different_modes
#print axioms slow_even
end
end GapChain.Thermal
