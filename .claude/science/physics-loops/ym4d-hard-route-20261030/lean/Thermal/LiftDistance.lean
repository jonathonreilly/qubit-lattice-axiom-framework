import Thermal.LiftCorrelation

/-! A single periodic coordinate supplies a separation certificate.
No metric on the large configuration space is needed. -/

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {N : Sides} {n : ℕ}

def cyclicGap (a b : Fin n) :=
  let m := (a.val-b.val)+(b.val-a.val)
  min m (n-m)

theorem cyclic_self (a : Fin n) : cyclicGap a a = 0 := by simp [cyclicGap]

theorem cyclic_next (a b : Fin n) :
    cyclicGap a (finRotate _ b) ≤ cyclicGap a b + 1 ∧
      cyclicGap a b ≤ cyclicGap a (finRotate _ b) + 1 := by
  by_cases h : b.val+1 < n
  · simp only [cyclicGap,turn_no_wrap b h]
    omega
  cases n with
  | zero => exact b.elim0
  | succ n =>
    have hb : b = Fin.last n := Fin.ext (by simp; omega)
    rw [hb,finRotate_last]
    simp only [cyclicGap,Fin.val_zero,Fin.val_last]
    omega

theorem cross_small (x : Site N) (a b : Option Dir) (i : Dir) (o : Fin (N i)) :
    cyclicGap o (crossStep N b x i) ≤ cyclicGap o (crossStep N a x i) + 1 := by
  have h (d : Option Dir) :
      crossStep N d x i = x i ∨ crossStep N d x i = finRotate _ (x i) := by
    cases d with
    | none => exact Or.inl rfl
    | some j =>
      change step x j i = _ ∨ step x j i = _
      by_cases he : i = j
      · exact Or.inr (if_pos he)
      exact Or.inl (if_neg he)
  rcases h a with ha|ha <;> rcases h b with hb|hb <;> rw [ha,hb] <;>
    first | exact (cyclic_next o (x i)).1 | exact (cyclic_next o (x i)).2 | omega

theorem move_small (p : Site N × Plane) (a : Fin 512) (i : Dir) (o : Fin (N i)) :
    cyclicGap o ((cubeMoves N p a).1 i) ≤ cyclicGap o (p.1 i) + 1 := by
  let : Nonempty CrossMove := ⟨none,none,⟨(0,1),by decide⟩⟩
  let r := Function.invFun crossCode a
  have h := cross_small ((crossStep N r.1).symm p.1) r.1 r.2.1 i o
  rw [Equiv.apply_symm_apply] at h
  exact h

theorem height_range {X : Type} {d : Moves X} {s : Finset X} (hs : linkedBy d s)
    (f : X → ℕ) (hf : ∀ x a, f (d x a) ≤ f x + 1)
    {p q : X} (hp : p ∈ s) (hq : q ∈ s) (hz : f p = 0) :
    f q + 1 ≤ s.card := by
  have he : Finset.Icc 0 (f q) ⊆ s.image f := by
    intro l hl
    by_cases h0 : l = 0
    · exact Finset.mem_image.mpr ⟨p,hp,hz.trans h0.symm⟩
    let t := s.filter (fun x => f x < l)
    have ht : t.Nonempty := ⟨p,Finset.mem_filter.mpr ⟨hp,by omega⟩⟩
    have hsub : t ⊂ s := ⟨Finset.filter_subset _ _,fun h =>
      (not_lt.mpr (Finset.mem_Icc.mp hl).2) (Finset.mem_filter.mp (h hq)).2⟩
    obtain ⟨x,hx,y,hy,hn,⟨b,hb⟩,_⟩ := hs.2 t ht hsub
    have h₁ := (Finset.mem_filter.mp hx).2
    have h₂ : ¬ f y < l := fun h => hn (Finset.mem_filter.mpr ⟨hy,h⟩)
    have h₃ := hf x b
    rw [hb] at h₃
    exact Finset.mem_image.mpr ⟨y,hy,by omega⟩
  simpa only [Nat.card_Icc,Nat.sub_zero] using
    (Finset.card_le_card he).trans Finset.card_image_le

theorem coordinate_separation (i : Dir) (p q : Site N × Plane) :
    separatedFaces (cyclicGap (p.1 i) (q.1 i) + 1) p q := by
  intro s hs hp hq
  exact height_range hs (fun r => cyclicGap (p.1 i) (r.1 i)) (fun r a => move_small r a i _)
    hp hq (cyclic_self _)

theorem coordinate_covariance {β : ℝ} (hb : 64 ≤ β)
    (hN : ∀ i j : Dir, i ≠ j → canReflect N i ∨ canReflect N j)
    (p q : Site N × Plane) (i : Dir) {k : ℕ} (hn : ∀ j, k ≤ N j)
    (hk : k ≤ cyclicGap (p.1 i) (q.1 i) + 1) :
    |wilsonCov β (faceValue p) (faceValue q) -
      wilsonCov β (liftMean β (faceValue p)) (liftMean β (faceValue q))| ≤
        8 * Real.exp (-(β*k/4)) :=
  lift_covariance hb hn (fun s hs hp hq => hk.trans (coordinate_separation i p q s hs hp hq)) hN

#print axioms cyclic_self
#print axioms cyclic_next
#print axioms cross_small
#print axioms move_small
#print axioms height_range
#print axioms coordinate_separation
#print axioms coordinate_covariance
end
end GapChain.Thermal
