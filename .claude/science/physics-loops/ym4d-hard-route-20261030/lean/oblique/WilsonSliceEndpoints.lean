import WilsonSliceBulk

/-!
Endpoint entropies and an opposed pair. With unnormalized
marginals the empty set contributes the log partition function.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time.Information
open Fold Wave Split
variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)

def both (L : Slab N) : Region N := ⟨L.depth,Split.wall⟩

theorem at_both (L : Slab N) (x : Site N) :
    (both L).has x ↔ (x 2).val = L.a ∨ (x 2).val = L.b := by
  simpa only [both,Region.has,wall,decide_eq_true_eq] using L.wall x

theorem entire (x : Site N) : (block N 0 N).has x :=
  (in_block _ _ _).mpr ⟨Nat.zero_le _,by simpa using (x 2).val_lt⟩

theorem ends_low (L : Slab N) : Sides L.depth (both L) L.around := by
  constructor
  · intro x hx; simpa [Slab.around,Region.has] using hx
  · intro x hx
    simp only [both,wall,Slab.around,Region.has,decide_eq_true_eq]
    omega
  · intro x _
    simp [both,wall,Region.has]

theorem ends_all (L : Slab N) : Sides L.depth L.closed (block N 0 N) := by
  constructor
  · exact fun x _ => entire x
  · intro x hx
    exact iff_of_true (entire x) ((L.in_closed x).mpr ((L.exterior x).mp hx))
  · intro x hx
    simp only [Slab.closed,Region.has,tailMask,decide_eq_true_eq]
    omega

theorem J_zero (N : ℕ) [NeZero N] : J ct β N 0 = Real.log (Split.Z G N β) := by
  let A := block N 0 0
  let := probability (N := N) G ct β
  have e (U V : Field G N) : A.join U V = V := by
    funext x
    have h : ¬A.has x := by unfold A; rw [in_block]; omega
    unfold Region.has at h
    simp [Region.join,sew,h]
  have g (U : Field G N) : A.density ct β U = Split.Z G N β := by
    change (∫ V, weight β (A.join U V) ∂base G N) = _
    simp only [e,Split.Z]
  change (∫ U, Real.log (A.density ct β U) ∂law G N β) = _
  simp [g]

theorem J_all (N : ℕ) [NeZero N] :
    J ct β N N = ∫ U, Real.log (weight β U) ∂law G N β := by
  let A := block N 0 N
  have e (U V : Field G N) : A.join U V = U := by
    funext x
    simp only [Region.join,sew,show A.k (A.d.r x) = true from entire x,↓reduceIte]
  have g (U : Field G N) : A.density ct β U = weight β U := by
    change (∫ V, weight β (A.join U V) ∂base G N) = _
    simp [e]
  change (∫ U, Real.log (A.density ct β U) ∂law G N β) = _
  simp only [g]

theorem middle_floor (L : Slab N) {H : ℕ} (per : N = 2*H) (opp : L.b = L.a+H) :
    2*J ct β N 1 + J ct β N N - Real.log (Split.Z G N β) ≤ 2*J ct β N (H+1) := by
  have := L.span
  have := L.right
  let m : Diagram N :=
    { E := block N 0 0
      D := block N L.a 1
      A := block N L.b 1
      B := both L
      ed := by intro x h; rw [in_block] at h; omega
      ea := by intro x h; rw [in_block] at h; omega
      ab := by intro x h; rw [in_block] at h; rw [at_both]; omega
      db := by intro x h; rw [in_block] at h; rw [at_both]; omega
      meet := by intro x h k; rw [in_block] at h k; omega }
  have h := m.nonneg ct β
  rw [Diagram.info,Information.linear ct β L.a 1 (by omega) (by omega) (fun x => in_block x _ _),
    Information.linear ct β L.b 1 (by omega) (by omega) (fun x => in_block x _ _)] at h
  change 0 ≤ (both L).entropy ct β - J ct β N 1 - (J ct β N 1 - J ct β N 0) at h
  have k := (ends_low L).equal ct β (ends_all L)
  rw [Slab.count_back,Slab.count,show N-L.b+L.a+1=H+1 by omega,show L.b-L.a+1=H+1 by omega] at k
  rw [← J_zero ct β N]
  unfold J at *
  linarith only [h,k]

#print axioms ends_low
#print axioms ends_all
#print axioms J_zero
#print axioms J_all
#print axioms middle_floor
end ObliqueWilson.Time.Information
