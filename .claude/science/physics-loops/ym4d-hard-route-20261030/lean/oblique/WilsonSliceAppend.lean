import WilsonSliceAdjoint

/-!
Append an interval with its left wall at the moving endpoint,
then use the same reference plane y again.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Transfer
open Fold Wave Split Information
variable {G : GaugeModel} {N : ℕ} [NeZero N]
  [SecondCountableTopology G.Carrier]

omit [SecondCountableTopology G.Carrier] in
theorem translate_base (p : Site N) (f : Field G N → ℝ) :
    (∫ V, f (move p V) ∂base G N) = ∫ V, f V ∂base G N := by
  let e : Field G N ≃ᵐ Field G N :=
    ⟨⟨move p,move (-p),fun U => by simpa using undo (-p) U,undo p⟩,
      (move_pres _).measurable,(move_pres _).measurable⟩
  have hp : MeasurePreserving e (base G N) (base G N) := move_pres _
  exact hp.integral_comp' f

theorem line {x : Site N} {z : ℕ} (hx : (x 2).val = z) (y : ℕ) :
    point y - point z + x = atY y x := by
  funext i
  by_cases h : i = 2
  · subst i
    simp only [Pi.add_apply,Pi.sub_apply,point,Pi.single_eq_same,atY,Function.update_self,
      ← hx,ZMod.natCast_zmod_val,sub_add_cancel]
  · simp [atY,point,h]

variable (ct : Continuous G.normalizedRealTrace) (β : ℝ) (y : ℕ) (I B C : Slab N)
  (h : Join I B C) (hy : I.a < y) (yn : y < N)
include h hy yn

theorem append (q : Bool) :
    operate y (kernel ct β y B) (lowerPath ct β y C q) = lowerPath ct β y I q := by
  ext U
  let X := setEnd I.b y U
  let p : Site N := point y - point C.b
  change (∫ V, kernel ct β y B (U,V) * lowerPath ct β y C q (changeAt y U V) ∂base G N) =
    insertAt ct β I q X
  rw [attach ct β I B C h]
  change _ = ∫ V, path B.depth β ct true ((ends I).join X V) *
    insertAt ct β C q ((ends I).join X V) ∂base G N
  rw [← translate_base p (fun V => path B.depth β ct true ((ends I).join X V) *
    insertAt ct β C q ((ends I).join X V))]
  apply integral_congr_ae
  filter_upwards with V
  let Z := (ends I).join X (move p V)
  have l := h.left
  have m := h.mid
  have r := h.right
  have := I.span
  have := B.span
  have atL (x : Site N) (hx : (x 2).val = I.a) : Z x = U x := by
    have k : (ends I).has x := (onEnds _ _).mpr (.inl hx)
    simp [Z,X,Region.join,sew,show (ends I).k _ = true from k,setEnd,hx,show I.a ≠ I.b by omega]
  have atR (x : Site N) (hx : (x 2).val = C.b) : Z x = V (atY y x) := by
    have k : ¬(ends I).has x := by rw [onEnds]; omega
    unfold Region.has at k
    simp [Z,Region.join,sew,k,Fold.move,p,line hx y]
  have u : path B.depth β ct true Z = kernel ct β y B (U,V) := by
    apply Band.same_kept B.depth (marginal_kept B.depth Split.wall (piece B.depth β true))
    intro x hx
    have t := (B.wall x).mp (of_decide_eq_true hx)
    rcases t with a|a
    · have k : (ends I).has x := (onEnds _ _).mpr (.inr (a.trans m.symm))
      simp [two,Z,X,Region.join,sew,show (ends I).k _ = true from k,setEnd,a,m]
    · rw [atR x (a.trans r.symm)]
      simp [two,a,show B.b ≠ B.a by omega]
  have v : insertAt ct β C q Z = lowerPath ct β y C q (changeAt y U V) := by
    apply Band.same_kept C.depth ((ends C).reads_avg (below ct β C q))
    intro x hx
    have t := (onEnds C x).mp hx
    rcases t with a|a
    · rw [atL x (a.trans l)]
      rw [setEnd,if_neg (by omega),change_else y (by omega)]
    · rw [atR x a,setEnd,if_pos a,change_here y (there y yn x)]
  exact congrArg₂ (· * ·) u.symm v.symm

#print axioms translate_base
#print axioms append
end ObliqueWilson.Time.Transfer
