import RadiusSingle

/-! A singleton trial with a prescribed lower bound in terms
of the cost of the corresponding rotation. The multipliers
read only the pin and the moving plane. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Spatial
open Response.Screen
open Sweep

namespace Links
open Overlap.Two
variable {a j : ℕ} {v : Obs G N}

theorem local_read (h : spatialTest a j v) : (wallsAt N a j).reads v := by
  intro U V
  apply h
  · intro x e
    have u : (wallsAt N a j).has x := (Strip.has _ _).mpr (mem_insert.mpr (Or.inl e))
    exact if_pos u
  intro x e l _
  have u : (wallsAt N a j).has x :=
    (Strip.has _ _).mpr (mem_insert.mpr (Or.inr (mem_singleton.mpr e)))
  exact congrFun (show (wallsAt N a j).join U V x = U x from if_pos u) l

def fee := 4*(1+limitAt β)

theorem fee_pos : 0 < fee β := by unfold fee limitAt; positivity

theorem offer (p : Face N) (i : Move) (hn : 2 ≤ N) (h : spatialTest a j v)
    (e : (p.val.1 2).val = j) : ∃ w : Trial N, w.pinned a j ∧
      Q β (Screen.jump β p i v) ≤ fee β * (2*w.gain β v - w.cost β) := by
  let A := wallsAt N a j
  let y := damped β p i A v
  let w : Trial N := ⟨{p},by intro q r u t; simp only [mem_singleton] at r t; simp [r,t],
    fun _ => i,fun _ => (1/4:ℝ) • y⟩
  have m : A.reads (Screen.jump β p i v) := by
    have r := local_read h
    intro U V
    have c : v (rot β p i (A.join U V)) = v (rot β p i U) := by
      apply Band.same_kept _ r
      intro x k
      funext l
      exact congrArg (fun z : Fin 4 → SU =>
        moves (Response.choose β) p i.1.castSucc i.2 i.2 x l * z l) (if_pos k)
    change v (A.join U V)-v (rot β p i (A.join U V)) = _
    rw [c,show v (A.join U V) = v U from r U V]
    rfl
  refine ⟨w,⟨by simp [Trial.onPlane,w,e],?_⟩,?_⟩
  · intro q _ U V
    exact congrArg (fun z : ℝ => (1/4:ℝ)*z) (Spatial.reads β p i A v U V)
  have t := direct β p i A v hn
  rw [responseAt,show A.given ct β _ = _ from Wave.fixed _ ct β m] at t
  simp only [w,Trial.gain,Trial.cost,sum_singleton,Trial.entry,↓reduceIte]
  rw [Columns.sym,map_smul,smul_eq_mul,Columns.sym,scale_diagonal]
  unfold y fee
  rw [benefit]
  have l : 0 < 1+limitAt β := by unfold limitAt; positivity
  linarith only [t,mul_le_mul_of_nonneg_left (debit β p i A v) l.le]

#print axioms local_read
#print axioms fee_pos
#print axioms offer
end Links
end Spatial
end ObliqueWilson.Time.Staple.Radius
