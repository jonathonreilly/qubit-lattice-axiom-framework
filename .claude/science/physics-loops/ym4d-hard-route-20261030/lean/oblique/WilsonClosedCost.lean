import WilsonClosedLaw

/-!
If two exteriors agree off a set containing the updated site,
any two possible new configurations still agree off that set.
Conditional averages then differ by at most its oscillation cost.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Local.Star.Closed
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ) {f : Field G N → ℝ}

include ct in
theorem local_bound (i : Site N) (hf : Continuous f) {a b : ℝ}
    (U : Field G N) (lo : ∀ V, a ≤ f (put i U V)) (hi : ∀ V, f (put i U V) ≤ b) :
    a ≤ avg i β f U ∧ avg i β f U ≤ b := by
  let g (V : Field G N) := f (put i U V)
  have c : Continuous g := hf.comp ((put_cont i).comp (continuous_const.prodMk continuous_id))
  have h := sandwich ct i β c lo hi U
  have e : avg i β g U = avg i β f U := by
    have q (W : Field G N) : put i U (put i U W) = put i U W := by
      funext j
      by_cases h : j = i <;> simp [put,h]
    simp only [avg,g,q]
  rwa [e] at h

include ct in
theorem restricted_avg (i : Site N) (hf : Continuous f) {c : Site N → ℝ} (o : Osc f c)
    (S : Finset (Site N)) (mem : i ∈ S) {U V : Field G N} (eq : ∀ j ∉ S, U j = V j) :
    avg i β f U - avg i β f V ≤ ∑ j ∈ S, c j := by
  let m := ∑ j ∈ S, c j
  have l (W X Y : Field G N) (hw : ∀ j ∉ S, U j = W j) :
      f (put i U X) - f (put i W Y) ≤ m := by
    apply (le_abs_self _).trans
    apply restricted o S
    intro j h
    have ne : j ≠ i := fun a => h (a.symm ▸ mem)
    simp [put,ne,hw j h]
  have a (X : Field G N) : avg i β f U ≤ f (put i V X) + m := by
    apply (local_bound ct β i hf (a := f (put i U X)-m) U _ _).2
    · exact fun Y => by linarith only [l U X Y (fun _ _ => rfl)]
    · exact fun Y => by linarith only [l V Y X eq]
  have b : avg i β f U - m ≤ avg i β f V := by
    apply (local_bound ct β i hf (b := f (put i V V)+m) V _ _).1
    · exact fun Y => by linarith only [a Y]
    · intro Y
      have e : |f (put i V Y) - f (put i V V)| ≤ m := by
        apply restricted o S
        intro j h
        have ne : j ≠ i := fun a => h (a.symm ▸ mem)
        simp [put,ne]
      linarith only [(abs_le.mp e).2]
  change _ ≤ m
  linarith only [b]

#print axioms restricted_avg
end ObliqueWilson.Local.Star.Closed
