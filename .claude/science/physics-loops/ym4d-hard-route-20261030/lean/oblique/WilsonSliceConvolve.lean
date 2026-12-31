import WilsonSlicePower

/-! Convolution of upper Wilson kernels across an intermediate plane. -/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Transfer
open Fold Wave Split Information

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ) (I B C : Slab N) (h : Join I B C)
include h

theorem pieces_above :
    (three I C).avg (part C.depth ct β true) =
      path I.depth β ct true * path B.depth β ct true := by
  ext U
  let J := three I C
  let ν := base G N
  let X V := J.join U V
  let f := fun p : Field G N × Field G N => piece C.depth β true (X p.1)
  have i : (∫ p, f p ∂ν.prod ν) = ∫ V, piece C.depth β true (X V) ∂ν := by
    simpa [f] using integral_fun_fst (μ:=ν) (ν:=ν) (fun V => piece C.depth β true (X V))
  change (∫ V, piece C.depth β true (X V) ∂ν) =
    (∫ V, piece I.depth β true ((ends I).join U V) ∂ν) *
    ∫ W, piece B.depth β true ((ends B).join U W) ∂ν
  rw [← integral_prod_mul,← i,← exchange_int I.depth (tailMask 3) f]
  apply integral_congr_ae
  filter_upwards with p
  let Y := X (sew I.depth (tailMask 3) p.1 p.2)
  have l := h.left
  have m := h.mid
  have r := h.right
  have := I.span
  have := B.span
  have a : piece I.depth β true Y = piece I.depth β true ((ends I).join U p.1) := by
    apply localize
    intro x hx
    have t := (upper I x).mp hx
    have e : J.has x ↔ (ends I).has x := by
      rw [onEnds,show J.has x ↔ _ from joined I C x]
      omega
    unfold Region.has at e
    simp only [Y,X,Region.join,sew,e,tailMask,decide_eq_true (show 3 ≤ I.depth.r x from hx),↓reduceIte]
  have b : piece B.depth β true Y = piece B.depth β true ((ends B).join U p.2) := by
    apply localize
    intro x hx
    have t := (upper B x).mp hx
    have e : J.has x ↔ (ends B).has x := by
      rw [onEnds,show J.has x ↔ _ from joined I C x]
      omega
    by_cases k : (ends B).has x
    · simp [Y,X,Region.join,sew,show J.k _ = true from e.mpr k,
        show (ends B).k _ = true from k]
    · have v : ¬3 ≤ I.depth.r x := by rw [Slab.exterior]; rw [onEnds] at k; omega
      unfold Region.has at e k
      simp [Y,X,Region.join,sew,mt e.mp k,k,tailMask,v]
  change piece C.depth β true Y = _
  rw [join_pieces C I B l r m β Y,a,b]

theorem link :
    path C.depth β ct true = (ends C).avg (path I.depth β ct true * path B.depth β ct true) := by
  have a : (ends C).sub (three I C) := by
    intro x hx
    rw [onEnds] at hx
    rw [joined,← h.left]
    tauto
  rw [← pieces_above ct β I B C h,(ends C).tower _ a]
  rfl

theorem convolve (y : ℕ) (U V : Field G N) :
    kernel ct β y C (U,V) =
      ∫ W, kernel ct β y I (U,W) * kernel ct β y B (W,V) ∂base G N := by
  let X := two C y U V
  let p : Site N := point y - point I.b
  change path C.depth β ct true X = _
  rw [link ct β I B C h]
  change (∫ W, path I.depth β ct true ((ends C).join X W) *
    path B.depth β ct true ((ends C).join X W) ∂base G N) = _
  rw [← translate_base p (fun W => path I.depth β ct true ((ends C).join X W) *
    path B.depth β ct true ((ends C).join X W))]
  apply integral_congr_ae
  filter_upwards with W
  let Z := (ends C).join X (move p W)
  have l := h.left
  have m := h.mid
  have r := h.right
  have := I.span
  have := B.span
  have mid (x : Site N) (hx : (x 2).val = I.b) : Z x = W (atY y x) := by
    have k : ¬(ends C).has x := by rw [onEnds]; omega
    unfold Region.has at k
    simp [Z,Region.join,sew,k,Fold.move,p,line hx y]
  have side (x : Site N) (hx : (x 2).val = C.a ∨ (x 2).val = C.b) : Z x = X x :=
    if_pos ((onEnds C x).mpr hx)
  change path I.depth β ct true Z * path B.depth β ct true Z = _
  apply congrArg₂ (· * ·)
  · apply Band.same_kept I.depth (marginal_kept I.depth Split.wall (piece I.depth β true))
    intro x hx
    rcases (onEnds I x).mp hx with e|e
    · rw [side x (by omega)]
      simp [X,two,e,l]
    · rw [mid x e]
      simp [two,e,show I.b ≠ I.a by omega]
  · apply Band.same_kept B.depth (marginal_kept B.depth Split.wall (piece B.depth β true))
    intro x hx
    rcases (onEnds B x).mp hx with e|e
    · rw [mid x (by omega)]
      simp [two,e]
    · rw [side x (by omega)]
      simp [X,two,e,show B.b ≠ C.a by omega,show B.b ≠ B.a by omega]

#print axioms link
#print axioms convolve
end ObliqueWilson.Time.Transfer
