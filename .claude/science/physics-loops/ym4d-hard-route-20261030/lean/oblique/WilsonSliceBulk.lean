import WilsonSliceSeam

/-!
Translate through a half period. This exactly interchanges the
two actions on an opposed cut, with the same treatment of the walls.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information
open Fold Wave Split

variable {N : ℕ} [NeZero N] (L : Slab N) {H : ℕ} (period : N = 2*H) (opp : L.b = L.a+H)
  {G : GaugeModel}

def slideFace (y : Site N) : Equiv.Perm (Face N) :=
  let f := fun (z : Site N) (p : Face N) => (⟨(z+p.val.1,p.val.2),p.property⟩ : Face N)
  ⟨f y,f (-y),fun p => by apply Subtype.ext; simp [f],
    fun p => by apply Subtype.ext; simp [f]⟩

include period opp

theorem switched (x : Site N) (up : Bool) :
    side up (L.depth.r x) ↔ side (!up) (L.depth.r (point H+x)) := by
  have := (x 2).val_lt
  have := L.right
  cases up <;> simp only [Bool.not_true,Bool.not_false,upper,lower,shifted x (show H < N by omega)] <;>
    split <;> omega

theorem changeSide (p : Face N) (up : Bool) :
    whole L.depth up p ↔ whole L.depth (!up) (slideFace (point H) p) := by
  simp only [whole,slideFace,Equiv.coe_fn_mk,add_assoc]
  exact and_congr (switched L period opp _ _)
    (and_congr (switched L period opp _ _) (switched L period opp _ _))

theorem halves (β : ℝ) (U : Field G N) :
    piece L.depth β true (Fold.move (point H) U) = piece L.depth β false U := by
  unfold piece
  congr 2
  refine Eq.trans ?_ (Equiv.sum_comp (slideFace (point H)) (fun p => fraction L.depth false p * energy G U p))
  apply sum_congr rfl
  intro p _
  have f : fraction L.depth true p = fraction L.depth false (slideFace (point H) p) := by
    have t := changeSide L period opp p true
    have u := changeSide L period opp p false
    rw [Bool.not_true] at t
    rw [Bool.not_false] at u
    by_cases a : whole L.depth true p
    · by_cases b : whole L.depth false p
      · simp [fraction,a,b,t.mp a,u.mp b]
      · simp [fraction,a,b,t.mp a,mt u.mpr b]
    · simp [fraction,a,mt t.mpr a]
  rw [f]
  simp only [slideFace,Equiv.coe_fn_mk,YangMills.Wilson.energy,Fold.move,add_assoc]

omit period opp in
theorem join_pieces (A B : Slab N) (l : L.a = A.a) (r : L.b = B.b) (m : A.b = B.a)
    (β : ℝ) (U : Field G N) :
    piece L.depth β true U = piece A.depth β true U * piece B.depth β true U := by
  rw [piece,piece,piece,← Real.exp_add,← mul_add,← sum_add_distrib]
  simp only [seam L A B l r m,add_mul]

variable [SecondCountableTopology G.Carrier] (ct : Continuous G.normalizedRealTrace) (β : ℝ)

def bulk := ∫ U, Real.log (part L.depth ct β true U) ∂law G N β

theorem half_cost :
    bulk L ct β = ∫ U, Real.log (piece L.depth β false U) ∂law G N β := by
  change (∫ U, Real.log (piece L.depth β true U) ∂law G N β) = _
  rw [← translate_int (point H) ct β (fun U => Real.log (piece L.depth β true U))]
  simp only [halves L period opp]

#print axioms halves
#print axioms join_pieces
#print axioms half_cost
end ObliqueWilson.Time.Information
