import StapleThreeLags

/-! Remove the absolute locations from both event tests by
Wilson translation invariance. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Response Columns Shear
attribute [local instance] Response.countable Response.prob
namespace Triple
open Strip
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

open _root_.ObliqueWilson.Time.Staple.Binary
variable {A B H A' B' H' : Region N} {y : Site N}

def carries (y : Site N) (A B : Region N) := ∀ x, A.has x ↔ B.has (y+x)

omit [NeZero N] in
theorem undo_carries (h : carries y A B) : carries (-y) B A := by
  intro x
  simpa using (h (-y+x)).symm

omit [NeZero N] in
theorem move_reads (h : carries y A B) (r : A.reads f) : B.reads (tr y f) := by
  intro U V
  have e : Fold.move y (B.join U V) = A.join (Fold.move y U) (Fold.move y V) := by
    funext x
    have k := h x
    unfold Region.has at k
    simp only [Region.join,sew,Fold.move,k]
  change f (Fold.move y (B.join U V)) = f (Fold.move y U)
  rw [e]
  exact r _ _

theorem same_error (y : Site N) (x z : Obs G N) (i : ℕ) :
    err β (flag (tr y x) i) (flag (tr y z) i) = err β (flag x i) (flag z i) :=
  translate_int y ct β (fun U => |flag x i U - flag z i U|)

theorem transport {k : ℝ} (a : carries y A A') (b : carries y B B') (h : carries y H H')
    (cmp : Decisions β A B H k) : Decisions β A' B' H' k := by
  intro x z r t i
  obtain ⟨g,l,v⟩ := cmp _ _ (move_reads (undo_carries a) r) (move_reads (undo_carries b) t) i
  refine ⟨tr y g,move_reads h l,?_⟩
  rw [same_error β (-y) x z] at v
  rw [← same_error β (-y) x (tr y g),← tr_add,neg_add_cancel,tr_zero]
  exact v

theorem shift_plane {a t : ℕ} (x : Site N) (ha : t+a < N) :
    (x 2).val = a ↔ ((point t+x : Site N) 2).val = t+a := by
  rw [Information.shifted x (by omega)]
  have := (x 2).val_lt
  split <;> omega

theorem shift_pair {a b t : ℕ} (ha : t+a < N) (hb : t+b < N) :
    carries (point t) (planes N {a,b}) (planes N {t+a,t+b}) := by
  intro x
  simp only [Strip.has,mem_insert,mem_singleton]
  exact or_congr (shift_plane x ha) (shift_plane x hb)

theorem shift_one {a t : ℕ} (ha : t+a < N) :
    carries (point t) (planes N {a}) (planes N {t+a}) := by
  intro x
  simp only [Strip.has,mem_singleton]
  exact shift_plane x ha

#print axioms transport
#print axioms shift_pair
#print axioms shift_one

end Triple
end ObliqueWilson.Time.Staple
