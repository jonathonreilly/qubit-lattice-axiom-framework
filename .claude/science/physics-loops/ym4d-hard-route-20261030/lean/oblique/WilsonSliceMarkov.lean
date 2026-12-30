import WilsonSliceConvex

/-!
When the two walls are fixed, adding the whole lower side to
the retained set has a density quotient independent of what was
retained on the upper side.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time.Information
open Fold Wave Split

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)

def part (up : Bool) : Obs G N := ⟨piece d β up,piece_cont d β ct up⟩

structure Sides (d : Depth N) (Z A : Region N) : Prop where
  lo : ∀ x, d.r x ≤ 3 → A.has x
  hi : ∀ x, 3 ≤ d.r x → (A.has x ↔ Z.has x)
  wall : ∀ x, d.r x ≤ 3 → (Z.has x ↔ d.r x = 3)

variable {d} {Z A : Region N} (h : Sides d Z A)
include h

omit [NeZero N] in
theorem Sides.sub : Z.sub A := by
  intro x hx
  rcases le_total (d.r x) 3 with k|k
  · exact h.lo x k
  · exact (h.hi x k).mpr hx

omit [SecondCountableTopology G.Carrier] in
theorem Sides.lower : A.reads (part d ct β false) := by
  intro U V
  apply localize
  intro x hx
  simp only [sew,show A.k (A.d.r x) = true from h.lo x hx,↓reduceIte]

theorem Sides.upper : Z.reads (A.avg (part d ct β true)) := by
  intro U V
  change (∫ W, piece d β true (A.join (Z.join U V) W) ∂base G N) =
    ∫ W, piece d β true (A.join U W) ∂base G N
  apply integral_congr_ae
  filter_upwards with W
  apply localize
  intro x hx
  have e := h.hi x hx
  unfold Region.has at e
  by_cases k : Z.k (Z.d.r x) <;> simp [Region.join,sew,e,k]

theorem Sides.lower_avg : Z.avg (part d ct β false) = path d β ct false := by
  ext U
  change (∫ V, piece d β false (Z.join U V) ∂base G N) =
    ∫ V, piece d β false (sew d Split.wall U V) ∂base G N
  apply integral_congr_ae
  filter_upwards with V
  apply localize
  intro x hx
  have e := h.wall x hx
  unfold Region.has at e
  simp only [Region.join,sew,Split.wall,e,decide_eq_true_eq]

theorem Sides.decompose : A.density ct β = A.avg (part d ct β true) * part d ct β false := by
  have e : (⟨weight β,weight_cont ct β⟩ : Obs G N) =
      part d ct β true * part d ct β false := by
    ext U
    exact (pieces d β U).symm
  rw [Region.density,e,A.extract _ _ (h.lower ct β)]

theorem Sides.product :
    A.density ct β * path d β ct false = Z.density ct β * part d ct β false := by
  have t : Z.avg (A.density ct β) = Z.density ct β :=
    Z.tower A h.sub ⟨weight β,weight_cont ct β⟩
  rw [← t,h.decompose ct β,mul_comm (A.avg _),Z.extract _ _ (h.upper ct β),h.lower_avg ct β]
  ring

theorem Sides.log_ratio (U : Field G N) :
    A.logD ct β U - Z.logD ct β U =
      Real.log (part d ct β false U) - Real.log (path d β ct false U) := by
  have e := congrArg (fun f : Obs G N => Real.log (f U)) (h.product ct β)
  simp only [ContinuousMap.mul_apply] at e
  rw [Real.log_mul (A.pos ct β U).ne' (path_pos d β ct false U).ne',
    Real.log_mul (Z.pos ct β U).ne' (show 0 < part d ct β false U from Real.exp_pos _).ne'] at e
  simp only [Region.logD,ContinuousMap.coe_mk]
  linarith only [e]

variable {Y B : Region N}
theorem Sides.equal (h' : Sides d Y B) :
    A.entropy ct β - Z.entropy ct β = B.entropy ct β - Y.entropy ct β := by
  let μ := law G N β
  let := probability (N := N) G ct β
  have f (R : Region N) := integrable μ (R.logD ct β).continuous
  unfold Region.entropy
  rw [← integral_sub (f A) (f Z),← integral_sub (f B) (f Y)]
  apply integral_congr_ae
  filter_upwards with U
  rw [h.log_ratio ct β,h'.log_ratio ct β]

#print axioms Sides.upper
#print axioms Sides.product
#print axioms Sides.equal
end ObliqueWilson.Time.Information
