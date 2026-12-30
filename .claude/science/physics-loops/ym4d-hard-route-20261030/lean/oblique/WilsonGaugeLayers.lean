import WilsonRelativeDecay
import WilsonGauge

/-!
If the two sets of link origins are separated in depth, they
have no common endpoint. Conditioning a function from one set
onto the other then produces a gauge-invariant function, even
when the initial function was gauge dependent.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Wave.Band
open Fold

def invariant {G : GaugeModel} {N : ℕ} (f : Obs G N) :=
  ∀ (h : Site N → G.Carrier) (U : Field G N), f (Fold.gauge h U) = f U

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (cy : Cyclic G) (β : ℝ)

def touches (E : ℕ → Bool) (m : ℕ) := ∃ i, E i ∧ Nat.dist i m ≤ 1

theorem untouched {E O : ℕ → Bool} (sep : apart E O 3) {i j : ℕ} (oj : O j)
    (near : Nat.dist j i ≤ 1) : ¬touches E i := by
  rintro ⟨x,h,e⟩
  have u := sep x j h oj
  unfold Nat.dist at *
  omega

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem same_kept {E : ℕ → Bool} {f : Obs G N} (kf : Kept d E f)
    {U V : Field G N} (same : ∀ x, E (d.r x) → U x = V x) : f U = f V := by
  have e : sew d E U V = V := by
    funext x
    by_cases h : E (d.r x)
    · simp [sew,h,same x h]
    · simp [sew,h]
  exact (kf U V).symm.trans (congrArg f e)

include cy in
theorem project_gauge (E : ℕ → Bool) {f : Obs G N} (h : Site N → G.Carrier)
    (fixed : ∀ U, f (Fold.gauge h U) = f U) (U : Field G N) :
    project d E ct β f (Fold.gauge h U) = project d E ct β f U := by
  have change (g : Field G N → ℝ) : (∫ V, g (Fold.gauge h V) ∂base G N) =
      ∫ V, g V ∂base G N := by simpa [vary] using vary_int (1 : Field G N) h g
  have w (V : Field G N) : weight β (Fold.gauge h V) = weight β V := by
    simp only [weight,action,gauge_face cy]
  have e (V : Field G N) : sew d E (Fold.gauge h U) (Fold.gauge h V) =
      Fold.gauge h (sew d E U V) := by
    funext x a
    by_cases t : E (d.r x) <;> simp [sew,Fold.gauge,t]
  let W := Fold.gauge h U
  change marginal d E (fun V => weight β V * f V) W / marginal d E (weight β) W =
    marginal d E (fun V => weight β V * f V) U / marginal d E (weight β) U
  unfold marginal W
  rw [← change (fun V => weight β (sew d E (Fold.gauge h U) V) * f (sew d E (Fold.gauge h U) V)),
    ← change (fun V => weight β (sew d E (Fold.gauge h U) V))]
  simp only [e,w,fixed]

include cy in
theorem projected_invariant {E O : ℕ → Bool} (sep : apart E O 3) {f : Obs G N}
    (kf : Kept d O f) : invariant (project d E ct β f) := by
  classical
  intro h U
  let g := fun x : Site N => if touches E (d.r x) then h x else 1
  have next (x : Site N) (a : Fin 4) : Nat.dist (d.r x) (d.r (x+Pi.single a 1)) ≤ 1 := by
    have := d.near x a
    unfold Nat.dist
    omega
  have fixed (V : Field G N) : f (Fold.gauge g V) = f V := by
    apply same_kept d kf
    intro x k
    funext a
    have i := untouched sep k (show Nat.dist (d.r x) (d.r x) ≤ 1 by simp [Nat.dist])
    have j := untouched sep k (next x a)
    simp [Fold.gauge,g,i,j]
  refine Eq.trans ?_ (project_gauge d ct cy β E g fixed U)
  apply same_kept d (project_kept d E ct β f)
  intro x k
  funext a
  have i : touches E (d.r x) := ⟨_,k,by simp [Nat.dist]⟩
  have j : touches E (d.r (x+Pi.single a 1)) := ⟨_,k,next x a⟩
  simp [Fold.gauge,g,i,j]

#print axioms project_gauge
#print axioms projected_invariant
end ObliqueWilson.Wave.Band
