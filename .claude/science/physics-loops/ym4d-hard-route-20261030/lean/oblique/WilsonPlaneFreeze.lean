import WilsonPlaneSpread

/-! Evaluate an expansion with all links outside a fixed spatial
radius frozen. Inside the radius no link is modified. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.LocalTrial
open Fold Wave Information Information.Junction Information.Patch Overlap.Two
open Response Cylinder
attribute [local instance] Response.countable Response.prob Cylinder.suCompact

variable {N : ℕ}

def confined (d : ℕ) (S : Finset (Link N)) := ∀ e ∈ S, withinRange d e.1

open scoped Classical
def freeze (d : ℕ) (U : Field G N) : Field G N :=
  fun x => if withinRange d x then U x else 1

variable {S : Finset (Link N)} {d : ℕ} {f : Obs G N} {R : Reader ℝ}

theorem truncate_reader (U : Field G N) (p : R.uses S f) (b : confined d S) :
    f (freeze d U) = f U := by
  refine agrees p ?_
  intro e h
  simp only [fetch,freeze,if_pos (b e h)]
  rfl

theorem freeze_reader (d : ℕ) (p : R.uses S f) :
    R.uses (S.filter fun e => withinRange d e.1) (fun U => f (freeze d U)) := by
  classical
  obtain ⟨u,v,c,e⟩ := p
  refine ⟨u,fun i U => v i (freeze d U),?_,fun U => e _⟩
  intro i
  rcases c i with ⟨z,h⟩|⟨z,a,h⟩
  · exact Or.inl ⟨z,fun _ => h _⟩
  by_cases r : withinRange d z.1
  · exact Or.inr ⟨z,mem_filter.mpr ⟨a,r⟩,fun U => by exact (h _).trans (congrFun (show freeze d U z.1 = U z.1 from if_pos r) z.2)⟩
  exact Or.inl ⟨1,fun U => by exact (h _).trans (congrFun (show freeze d U z.1 = 1 from if_neg r) z.2)⟩

variable [NeZero N]

theorem send_frozen (L : Slab N) (β : ℝ) (r : Fin 4 → G.Carrier) (x : Site N)
    (h : withinRange d x) (g w : Obs G N) (e : ∀ V, w V = g (freeze (d+1) V))
    (U : Field G N) :
    sendUp L β r x g (freeze (d+1) U) = sendUp L β r x w U := by
  have t := near_half ct β r x L true (U:=freeze (d+1) U) (V:=U)
    (fun y a _ => if_pos (beside h a))
  have p : changeLinks r x (freeze (d+1) U) = freeze (d+1) (changeLinks r x U) := by
    funext y i
    by_cases k : y=x
    · subst y
      simp only [freeze,changeLinks,if_pos (enlarge_range h (Nat.le_succ _))]
    simp only [freeze,changeLinks,k,↓reduceIte]
    split <;> simp only [changeLinks,k,↓reduceIte]
  simp only [sendUp,moved,ContinuousMap.mul_apply,ContinuousMap.coe_mk,t,p,e]

#print axioms truncate_reader
#print axioms freeze_reader
#print axioms send_frozen
end ObliqueWilson.Time.LocalTrial
