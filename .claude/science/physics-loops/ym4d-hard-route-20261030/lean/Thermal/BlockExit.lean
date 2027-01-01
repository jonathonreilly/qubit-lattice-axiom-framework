import Thermal.BlockCut

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box} {I : Type*}

/-- A nonempty proper subset of a coordinate circle has a forward exit. -/
theorem rotate_exit {n : ℕ} [NeZero n] (P : Fin n → Prop)
    (ha : ∃ a, P a) (hb : ∃ b, ¬P b) : ∃ j, P j ∧ ¬P (finRotate n j) := by
  by_contra! h
  obtain ⟨a,ha⟩ := ha
  obtain ⟨b,hb⟩ := hb
  have he (k : ℕ) : ∃ c : Fin n, P c ∧ c.val = (a.val+k) % n := by
    induction k with
    | zero => exact ⟨a,ha,by simp [Nat.mod_eq_of_lt a.isLt]⟩
    | succ k ih =>
      obtain ⟨u,hu,he⟩ := ih
      refine ⟨finRotate n u,h u hu,?_⟩
      have ho : (1 : Fin n).val = 1 % n := rfl
      simp only [finRotate_apply,Fin.val_add,he,ho,Nat.mod_add_mod,Nat.add_mod_mod,Nat.add_assoc]
  obtain ⟨c,hc,hv⟩ := he (n+b.val-a.val)
  rw [show a.val + (n+b.val-a.val) = b.val+n by omega,Nat.add_mod_right,
    Nat.mod_eq_of_lt b.isLt] at hv
  exact hb ((Fin.ext hv : c = b) ▸ hc)

def byStart (p : Vertex R → I) (j : Edge R) := p j.1

def missesPlane (p : Vertex R → I) (a : I) :=
  ∃ (d : Fin 3) (m : Fin (spatialSides R d)), ∀ x : Vertex R, x d = m → p x ≠ a

theorem block_exit (p : Vertex R → I) (a : I) (ha : ∃ y, p y = a)
    (hm : missesPlane p a) :
    ∃ i : Edge R, byStart p i = a ∧ isolatedEnd (byStart p) i := by
  obtain ⟨y,hy⟩ := ha
  obtain ⟨d,m,hm⟩ := hm
  let : NeZero (spatialSides R d) := ⟨by have h := m.isLt; omega⟩
  let P (u : Fin (spatialSides R d)) := ∃ x : Vertex R, p x = a ∧ x d = u
  obtain ⟨u,⟨x,hx,hxd⟩,hu⟩ := rotate_exit P ⟨y d,y,hy,rfl⟩ ⟨m,by
    rintro ⟨w,hw,he⟩; exact hm w he hw⟩
  refine ⟨(x,d),hx,?_⟩
  rintro ⟨z,l⟩ hj ht hz
  change p z = p x at hz
  change z = spatialStep x d ∨ spatialStep z l = spatialStep x d at ht
  have he : spatialStep x d d = finRotate (spatialSides R d) u := by simp [spatialStep,hxd]
  apply hu
  refine ⟨z,hz.trans hx,?_⟩
  rcases ht with h|h
  · exact (congrFun h d).trans he
  by_cases hl : l = d
  · subst l
    exfalso
    apply hj
    suffices z = x by rw [this]
    funext k
    have hh := congrFun h k
    by_cases hk : k = d
    · subst k; simpa [spatialStep] using hh
    simpa [spatialStep,hk] using hh
  have h₀ : spatialStep z l d = z d := by simp [spatialStep,Ne.symm hl]
  exact h₀.symm.trans ((congrFun h d).trans he)

#print axioms rotate_exit
#print axioms block_exit
end
end GapChain.Thermal
