import WilsonSliceInsert

/-!
Attach an upper interval B at the right end of I to obtain C.
Integrate all but the three planes, then their common seam.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Transfer
open Fold Wave Split Information

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ) (I B C : Slab N)

structure Join (I B C : Slab N) : Prop where
  left : C.a = I.a
  mid : I.b = B.a
  right : C.b = B.b

def three := times N fun t => t = I.a ∨ t = I.b ∨ t = C.b

theorem joined (x : Site N) :
    (three I C).has x ↔ (x 2).val = I.a ∨ (x 2).val = I.b ∨ (x 2).val = C.b :=
  at_time _ _

variable (h : Join I B C) (q : Bool)
include h

omit [SecondCountableTopology G.Carrier] in
theorem decompose : below ct β I q = part B.depth ct β true * below ct β C q := by
  ext U
  have e : piece I.depth β false U = piece B.depth β true U * piece C.depth β false U := by
    apply mul_left_cancel₀ (show piece I.depth β true U ≠ 0 from (Real.exp_pos _).ne')
    rw [pieces,← mul_assoc,← join_pieces C I B h.left h.right h.mid,pieces]
  change piece I.depth β false U * markAt ct q U =
    piece B.depth β true U * (piece C.depth β false U * markAt ct q U)
  rw [e,mul_assoc]

theorem separate :
    (three I C).avg (below ct β I q) = path B.depth β ct true * insertAt ct β C q := by
  ext U
  let J := three I C
  let ν := base G N
  let X V := J.join U V
  let f := fun p : Field G N × Field G N => below ct β I q (X p.1)
  have i : (∫ p, f p ∂ν.prod ν) = ∫ V, below ct β I q (X V) ∂ν := by
    simpa [f] using integral_fun_fst (μ:=ν) (ν:=ν) (fun V => below ct β I q (X V))
  change (∫ V, below ct β I q (X V) ∂ν) =
    (∫ V, piece B.depth β true ((ends B).join U V) ∂ν) *
    ∫ W, below ct β C q ((ends C).join U W) ∂ν
  rw [← integral_prod_mul,← i,← exchange_int B.depth (tailMask 3) f]
  apply integral_congr_ae
  filter_upwards with p
  let Y := X (sew B.depth (tailMask 3) p.1 p.2)
  have l := h.left
  have m := h.mid
  have r := h.right
  have := I.span
  have := B.span
  have a : piece B.depth β true Y = piece B.depth β true ((ends B).join U p.1) := by
    apply localize
    intro x hx
    have t := (upper B x).mp hx
    have e : J.has x ↔ (ends B).has x := by
      rw [onEnds,show J.has x ↔ _ from joined I C x]
      omega
    unfold Region.has at e
    simp only [Y,X,Region.join,sew,e,tailMask,decide_eq_true (show 3 ≤ B.depth.r x from hx),↓reduceIte]
  have b : below ct β C q Y = below ct β C q ((ends C).join U p.2) := by
    apply below_eq
    intro x hx
    have t := (lower C x).mp hx
    have e : J.has x ↔ (ends C).has x := by
      rw [onEnds,show J.has x ↔ _ from joined I C x]
      omega
    by_cases k : (ends C).has x
    · simp [Y,X,Region.join,sew,show J.k _ = true from e.mpr k,
        show (ends C).k _ = true from k]
    · have v : ¬3 ≤ B.depth.r x := by rw [Slab.exterior]; rw [onEnds] at k; omega
      unfold Region.has at e k
      simp [Y,X,Region.join,sew,mt e.mp k,k,tailMask,v]
  change below ct β I q Y = _
  rw [decompose ct β I B C h,ContinuousMap.mul_apply,b]
  exact congrArg (· * _) a

theorem attach :
    insertAt ct β I q = (ends I).avg (path B.depth β ct true * insertAt ct β C q) := by
  have a : (ends I).sub (three I C) := by
    intro x hx
    rw [onEnds] at hx
    rw [joined]
    tauto
  rw [← separate ct β I B C h,(ends I).tower _ a]
  rfl

#print axioms decompose
#print axioms separate
#print axioms attach
end ObliqueWilson.Time.Transfer
