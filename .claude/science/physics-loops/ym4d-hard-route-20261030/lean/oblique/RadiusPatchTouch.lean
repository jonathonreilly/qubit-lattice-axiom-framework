import RadiusPatchPrice

/-! Classify faces that change under modification of one bottom link. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Seam
open LinkMirror Overlap.Two

open Local Tube
variable {B : ℕ} (per : N = 2*B) (size : 4 ≤ B)

def singleAt (x : Site N) (a : Fin 4) (U V : Field G N) :=
  ∀ y i, ¬ (y = x ∧ i = a) → U y i = V y i

def vertical (x : Site N) {a : Fin 4} (l : a < 2) : Face N := ⟨(x,a,2),l⟩

variable {x : Site N} {a : Fin 4} {U V : Field G N}

omit [NeZero N] in
theorem touch (p : Face N) (e : singleAt x a U V)
    (w : YangMills.Wilson.energy G U p ≠ YangMills.Wilson.energy G V p) :
    ∃ i : Fin 4, (p.val.2 = (a,i) ∨ p.val.2 = (i,a)) ∧
      (p.val.1 = x ∨ p.val.1 + axisAt N i = x) := by
  obtain ⟨⟨y,b,c⟩,h⟩ := p
  by_cases f : y = x ∧ b = a
  · exact ⟨c,Or.inl (congrArg (·,c) f.2),Or.inl f.1⟩
  by_cases g : y + axisAt N b = x ∧ c = a
  · exact ⟨b,Or.inr (congrArg (b,·) g.2),Or.inr g.1⟩
  by_cases j : y + axisAt N c = x ∧ b = a
  · exact ⟨c,Or.inl (congrArg (·,c) j.2),Or.inr j.1⟩
  by_cases k : y = x ∧ c = a
  · exact ⟨b,Or.inr (congrArg (b,·) k.2),Or.inl k.1⟩
  exact (w (by simp only [YangMills.Wilson.energy,e y b f,e _ c g,e _ b j,e y c k])).elim

theorem touch_class (hx : x ∈ origins N) (z : x 2 = 0) (l : a < 2)
    (p : Face N) (e : singleAt x a U V)
    (w : YangMills.Wilson.energy G U p ≠ YangMills.Wilson.energy G V p) :
    p ∈ patch N ∨ p = vertical x l ∨ crosses B p := by
  classical
  obtain ⟨i,h,t⟩ := touch p e w
  by_cases b : i = 2
  · subst i
    have d : p.val.2 = (a,2) := by
      rcases h with h|h
      · exact h
      have u := p.property
      rw [h] at u
      exact (not_lt_of_ge l.le u).elim
    right
    rcases t with t|t
    · exact Or.inl (Subtype.ext (Prod.ext t d))
    have f : p.val.1 2 = -1 := by
      have g := congrFun t 2
      simp only [Pi.add_apply,axisAt,Pi.single_eq_same,z] at g
      exact eq_neg_of_add_eq_zero_left g
    right
    refine ⟨Or.inr (congrArg Prod.snd d),Or.inr ?_⟩
    rw [f]
    have k := Shear.Wall.val_back (0:ZMod N)
    have := NeZero.pos N
    simp at k
    omega
  left
  refine mem_filter.mpr ⟨mem_univ _,?_,?_,?_⟩
  · rcases t with t|t
    · rw [t]; exact self_stem hx
    rw [eq_sub_of_add_eq t]
    exact mem_biUnion.mpr ⟨x,hx,step_src x i⟩
  · rcases t with t|t
    · rw [t,z]
    simpa [axisAt,Ne.symm b,z] using congrFun t 2
  rcases h with h|h <;> simp [LinkMirror.temporal,h,l.ne,b]


#print axioms touch
#print axioms touch_class
end Seam
end ObliqueWilson.Time.Staple.Radius
