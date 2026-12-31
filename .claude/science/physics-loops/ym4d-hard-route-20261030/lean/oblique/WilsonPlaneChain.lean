import WilsonPlaneVariation

/-!
Carry a positive terminal weight along the upper arc. Integrating
in successive intervals gives exactly the same Haar average.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time.Information
open Fold Wave Split

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)

namespace Strip
abbrev one (N : ℕ) [NeZero N] (i : ℕ) := block N i 1

theorem has (i : ℕ) (x : Site N) : (one N i).has x ↔ (x 2).val = i := by
  rw [one,in_block]
  omega

theorem start (L : Slab N) : (one N L.a).sub L.closed := by
  intro x hx
  rw [has] at hx
  rw [Slab.in_closed]
  have := L.span
  omega

theorem last (L : Slab N) : (one N L.b).sub L.closed := by
  intro x hx
  rw [has] at hx
  rw [Slab.in_closed]
  have := L.span
  omega

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem product {R : Region N} {f g : Obs G N} (a : R.reads f) (b : R.reads g) :
    R.reads (f*g) := by
  intro U V
  simp only [ContinuousMap.mul_apply,a U V,b U V]

omit [SecondCountableTopology G.Carrier] in
theorem kept (L : Slab N) : L.closed.reads (part L.depth ct β true) := by
  intro U V
  apply localize
  intro x hx
  have e : 3 ≤ L.depth.r x := hx
  simp [Slab.closed,sew,tailMask,e]

theorem overlap {A B C : Region N} (f : Obs G N) (hf : C.reads f)
    (same : ∀ x, C.has x → (A.has x ↔ B.has x)) : A.avg f = B.avg f := by
  ext U
  change (∫ V, f (A.join U V) ∂base G N) = ∫ V, f (B.join U V) ∂base G N
  apply integral_congr_ae
  filter_upwards with V
  apply Band.same_kept C.d hf
  intro x hx
  have e := same x hx
  unfold Region.has at e
  simp only [Region.join,sew,e]

def send (L : Slab N) (g : Obs G N) :=
  (one N L.a).avg (part L.depth ct β true * g)

theorem positive (L : Slab N) {g : Obs G N} (p : ∀ U, 0 < g U) (U : Field G N) :
    0 < send ct β L g U :=
  marginal_pos _ _ (part L.depth ct β true * g).continuous
    (fun V => mul_pos (Real.exp_pos _) (p V)) U

theorem chain (L A B : Slab N) (l : L.a = A.a) (r : L.b = B.b) (m : A.b = B.a)
    {g : Obs G N} (hg : (one N L.b).reads g) :
    send ct β L g = send ct β A (send ct β B g) := by
  rw [r] at hg
  have e : part L.depth ct β true = part A.depth ct β true * part B.depth ct β true := by
    ext U
    exact join_pieces L A B l r m β U
  have k := product (kept ct β B) ((one N B.b).reads_mono _ (last B) hg)
  rw [send,l,e,mul_assoc,mul_comm (part A.depth ct β true),
    ← (one N A.a).tower _ (start A),A.closed.extract _ _ (kept ct β A),
    overlap _ k (B := one N B.a) (by
      intro x hx
      rw [Slab.in_closed] at hx
      rw [Slab.in_closed,has]
      have := A.span
      omega),mul_comm]
  rfl

#print axioms positive
#print axioms chain
end Strip
end ObliqueWilson.Time.Information
