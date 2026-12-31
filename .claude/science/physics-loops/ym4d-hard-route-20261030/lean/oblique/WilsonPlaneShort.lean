import WilsonPlaneDeficit

/-! Only two layers on either side of the changed links suffice.
The longer path integrals are still those of opposite planes. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Junction
open Fold Wave Split Strip

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)
variable (r : Fin 4 → G.Carrier) (x : Site N)

omit [SecondCountableTopology G.Carrier] in
theorem short_right (L B C : Slab N) (l : L.a = B.a) (b : L.b = C.b)
    (e : B.b = C.a) (h : (x 2).val = B.a) :
    halfRatio ct β r x L true = halfRatio ct β r x B true := by
  ext U
  have a : piece C.depth β true (changeLinks r x U) = piece C.depth β true U := by
    symm
    apply localize
    intro y hy
    rw [upper] at hy
    apply fixed
    have := B.span
    rintro rfl
    omega
  simp only [halfRatio,ContinuousMap.coe_mk,join_pieces L B C l b e β,a]
  exact mul_div_mul_right _ _ (Real.exp_pos _).ne'

omit [SecondCountableTopology G.Carrier] in
theorem short_pair (J A B : Slab N) (l : J.a = A.a) (v : J.b = B.b)
    (e : A.b = B.a) (h : (x 2).val = A.b) :
    relative ct β r x = halfRatio ct β r x A true * halfRatio ct β r x B true := by
  ext U
  have := A.span
  have := B.span
  have z := change_part ct β r J (x:=x) (by omega) (by omega) U
  rw [join_pieces J A B l v e,join_pieces J A B l v e] at z
  simp only [halfRatio,ContinuousMap.coe_mk,ContinuousMap.mul_apply,div_mul_div_comm]
  rw [← z]
  exact (mul_div_cancel_left₀ _ (show 0 < piece A.depth β true U * piece B.depth β true U from
    mul_pos (Real.exp_pos _) (Real.exp_pos _)).ne').symm

theorem identify (s : SymmTrace G) (cy : Cyclic G) (L : Slab N)
    (l : L.a = 5) (op : L.opposed) (h : (x 2).val = 5) :
    discarded ct β r x L (one N 5) = errorAt ct β r N 2 := by
  let := probability (N:=N) G ct β
  have := L.right
  unfold Slab.opposed at op
  let A : Slab N := ⟨3,5,le_rfl,le_rfl,by omega⟩
  let B : Slab N := ⟨5,7,by omega,le_rfl,by omega⟩
  let C : Slab N := ⟨7,L.b,by omega,by omega,L.right⟩
  let J : Slab N := ⟨3,7,le_rfl,by decide,by omega⟩
  have a : halfRatio ct β r x L true = halfRatio ct β r x B true :=
    short_right ct β r x L B C l rfl rfl h
  have b : halfRatio ct β r x L false = halfRatio ct β r x A true := by
    have e := short_pair ct β r x J A B rfl rfl rfl h
    rw [relative_product ct β r x L,a] at e
    ext U
    apply mul_right_cancel₀ (show 0 < halfRatio ct β r x B true U from
      div_pos (Real.exp_pos _) (Real.exp_pos _)).ne'
    exact congrArg (fun f : Obs G N => f U) e
  have w : (both L).has x := (at_both L x).mpr (Or.inl (h.trans l.symm))
  have sub : (one N 5).sub (both L) := fun y hy =>
    (at_both L y).mpr (Or.inl (((has _ _).mp hy).trans l.symm))
  have left : A.closed.reads (halfRatio ct β r x L false) := by
    rw [b]
    exact changed_half ct β r x A true _ (kept ct β A) (last A _ ((has _ _).mpr h))
  have right : B.closed.reads (halfRatio ct β r x L true) := by
    rw [a]
    exact changed_half ct β r x B true _ (kept ct β B) (start B _ ((has _ _).mpr h))
  exact (loss_eq ct β r x L w op s cy (cut A B rfl) sub left right).symm.trans
    (uniform ct β r A B rfl rfl rfl x h)

#print axioms short_right
#print axioms short_pair
#print axioms identify
end ObliqueWilson.Time.Information.Junction
