import WilsonPlaneSpatialShift

/-! Spatial control on the torus using signed representatives. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.LocalTrial
open Fold Wave Information Information.Junction Information.Patch Overlap.Two
open Response Cylinder
attribute [local instance] Response.countable Response.prob Cylinder.suCompact

variable {N : ℕ}

variable {d s t : ℕ} {x y : Site N}

theorem enlarge_range (a : withinRange d x) (b : d ≤ s) : withinRange s x := by
  intro i e
  obtain ⟨v,w,h,k,p⟩ := a i e
  exact ⟨v,w,h.trans b,k.trans b,p⟩

theorem add_range (a : withinRange d x) (b : withinRange s y) (c : d+s ≤ t) :
    withinRange t (x+y) := by
  intro i e
  obtain ⟨v,w,h,k,p⟩ := a i e
  obtain ⟨u,z,l,m,r⟩ := b i e
  exact ⟨v+u,w+z,by omega,by omega,by rw [Pi.add_apply,p,r,Nat.cast_add,Nat.cast_add]; abel⟩

theorem at_center (n d : ℕ) : withinRange d (Time.point (N:=N) n) := by
  intro i e
  exact ⟨0,0,by omega,by omega,by simp [Time.point,e]⟩

theorem beside (a : withinRange d x) (b : y ∈ Local.nbr x) :
    withinRange (d+1) y := by
  obtain ⟨z,h,k⟩ := mem_biUnion.mp b
  intro i e
  obtain ⟨u,v,g,r,p⟩ := a i e
  have t : ∃ w : ℕ, w ≤ d+1 ∧ z i = (u:ZMod N) - (w:ZMod N) := by
    rcases mem_insert.mp h with rfl|h
    · exact ⟨v,by omega,p⟩
    obtain ⟨j,_,rfl⟩ := mem_image.mp h
    by_cases f : i=j
    · subst j
      exact ⟨v+1,by omega,by simp only [Pi.sub_apply,p,Pi.single_eq_same,Nat.cast_add,Nat.cast_one]; abel⟩
    exact ⟨v,by omega,by simp [f,p]⟩
  obtain ⟨w,f,m⟩ := t
  rcases mem_insert.mp k with rfl|k
  · exact ⟨u,w,by omega,f,m⟩
  obtain ⟨j,_,rfl⟩ := mem_image.mp k
  by_cases q : i=j
  · subst j
    exact ⟨u+1,w,by omega,f,by simp only [Pi.add_apply,m,Pi.single_eq_same,Nat.cast_add,Nat.cast_one]; abel⟩
  exact ⟨u,w,by omega,f,by simp [q,m]⟩

#print axioms add_range
#print axioms beside
end ObliqueWilson.Time.LocalTrial
