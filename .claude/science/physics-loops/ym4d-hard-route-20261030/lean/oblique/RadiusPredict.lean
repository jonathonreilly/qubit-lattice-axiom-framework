import RadiusGap

/-! Read the mean of a two-plane observable on successively
longer prefixes. The pin stays fixed on the left. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Sweep
variable {a b s i j : ℕ}

def wallsAt (N : ℕ) [NeZero N] (a b : ℕ) := planes N {a,b}
def readAt (a b : ℕ) := (wallsAt N a b).given ct β
def baseAt (a : ℕ) := (planes N {a}).given ct β

theorem retain (a b : ℕ) (f : Obs G N) :
    baseAt β a (readAt β a b f) = baseAt β a f := by
  refine Region.given_tower _ _ ct β ?_ f
  intro x h
  exact (Strip.has _ _).mpr (mem_insert.mpr
    (Or.inl (mem_singleton.mp ((Strip.has _ _).mp h))))

theorem nested (left : 3 ≤ a) (start : a+2 ≤ b) (right : b+s+3 ≤ N)
    (r : (wallsAt N a (b+s)).reads f) (le : i ≤ j) (hi : j ≤ s) :
    readAt β a (b+i) (readAt β a (b+j) f) = readAt β a (b+i) f := by
  let L : Slab N := ⟨a,b+j,left,by omega,by omega⟩
  have ha : L.a = a := rfl
  have hb : L.b = b+j := rfl
  have ext : L.around.reads f := by
    refine (wallsAt N a (b+s)).reads_mono _ ?_ r
    intro x m
    rw [L.in_around]
    simp only [wallsAt,Strip.has,mem_insert,mem_singleton] at m
    omega
  refine Strip.inside β L ∅ (wallsAt N a (b+i)) ext ?_
  intro x m
  rw [Strip.mem]
  simp only [wallsAt,Strip.has,mem_insert,mem_singleton] at m
  exact Or.inr (by omega)

def innovation (j : ℕ) (f : Obs G N) := Q β f - Q β ((rest N j).given ct β f)

theorem step (left : 3 ≤ a) (start : a+2 ≤ b) (right : b+s+3 ≤ N)
    (r : (wallsAt N a (b+s)).reads f) (hi : i < s) :
    innovation β (b+(i+1)) (readAt β a (b+(i+1)) f) ≤
      Q β (readAt β a (b+(i+1)) f) - Q β (readAt β a (b+i) f) := by
  let A := wallsAt N a (b+i)
  let y := readAt β a (b+(i+1)) f
  let x := readAt β a (b+i) f
  have k : A.reads x := project_kept _ _ ct β f
  have v : (rest N (b+(i+1))).reads x := by
    refine A.reads_mono _ ?_ k
    intro z h
    rw [Strip.off]
    simp only [A,wallsAt,Strip.has,mem_insert,mem_singleton] at h
    omega
  have p : A.given ct β y = x := nested β left start right r (by omega) hi
  have e : Q β (y-x) = Q β y - Q β x := by
    apply difference
    exact ((project_test _ _ ct β y x k).symm.trans (congrArg (test _ x) p))
  exact (Strip.optimal β _ y x v).trans e.le

#print axioms retain
#print axioms nested
#print axioms step
end Sweep
end ObliqueWilson.Time.Staple.Radius
