import WilsonTrial

/-!
Completeness of the single-layer trial space. A telescoping
decomposition gives the minimizer, without any density argument.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Fold
variable {N : ℕ} {G : GaugeModel} (d : Depth N)
  [NeZero N] [SecondCountableTopology G.Carrier]

/-- A general family of trial currents built by centering. -/
def center (r : ℕ) (h : ℕ → Field G N → ℝ) (hc : ∀ i, Continuous (h i)) : Trial d G r where
  h i U := h i U - marginal d (exceptAt i) (h i) U
  cont i := (hc i).sub (marginal_cont d _ (hc i))
  zero i _ U := by
    rw [average_sub d _ (hc i) (marginal_cont d _ (hc i)),
      average_kept d _ (marginal_kept d _ _),sub_self]

/-- Any continuous h minus its mean over the interior can be
redistributed across the interior layers. -/
theorem telescope_current (r : ℕ) (h : Field G N → ℝ) (hc : Continuous h) :
    ∃ H : Trial d G r, ∀ U, H.sumAt U = h U - marginal d (tailMask r) h U := by
  let f := fun i => marginal d (tailMask i) h
  have c (i : ℕ) : Continuous (f i) := marginal_cont d _ hc
  refine ⟨center d r f c,fun U => ?_⟩
  have a : Kept d (tailMask 0) h := by
    intro X Y
    rw [show sew d (tailMask 0) X Y = X by funext x; simp [sew,tailMask]]
  have e (i : ℕ) : (center d r f c).h i U = f i U - f (i+1) U := by
    simp only [center,f,average_next d i hc]
  unfold Trial.sumAt
  simp_rw [e]
  rw [sum_range_sub',show f 0 U = h U from average_kept d _ a U]

variable (ct : Continuous G.normalizedRealTrace) (β : ℝ)

include ct in
theorem attainable (r : ℕ) :
    ∃ H : Trial d G r, H.field β = predict d β r := by
  let h := fun U : Field G N => weight β U * mark G 0 U - weight β U * predict d β r U
  have a := weight_cont (N := N) ct β
  have b := predict_cont d ct β r
  have c : Continuous h := (a.mul (mark_cont ct _)).sub (a.mul b)
  obtain ⟨H,hh⟩ := telescope_current d r h c
  have z (U : Field G N) : marginal d (tailMask r) h U = 0 := by
    have p := marginal_pos d (tailMask r) a (fun _ => Real.exp_pos _) U
    have t : marginal d (tailMask r) (fun V => weight β V * predict d β r V) U =
        marginal d (tailMask r) (weight β) U * predict d β r U := by
      simp only [marginal,predict_keep d β r U,integral_mul_const]
    unfold h
    rw [average_sub d _ (f := fun V => weight β V * mark G 0 V)
      (g := fun V => weight β V * predict d β r V) (a.mul (mark_cont ct _)) (a.mul b),t,
      predict,mul_div_cancel₀ _ p.ne',sub_self]
  refine ⟨H,funext fun U => ?_⟩
  have l : weight β U ≠ 0 := (Real.exp_pos _).ne'
  rw [Trial.field,hh,z,sub_zero]
  unfold h
  field_simp
  ring

include ct in
theorem minimum (r : ℕ) :
    IsLeast {x : ℝ | ∃ H : Trial d G r, H.normSq β = x} (powerAt d β G r) := by
  obtain ⟨H,h⟩ := attainable d ct β r
  refine ⟨⟨H,?_⟩,?_⟩
  · rw [Trial.normSq,h,powerAt]
  · rintro _ ⟨K,rfl⟩
    exact K.bound β ct

#print axioms center
#print axioms telescope_current
#print axioms attainable
#print axioms minimum
end ObliqueWilson.Fold
