import WilsonPlaneShell

/-! All terms away from the shell keep their expected energy. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Patch
open Fold Wave Split Strip Junction

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)
open Local

theorem one_step {x y : Site N} (h : y ∈ dst x) (i : Fin 4) :
    (y i).val = 0 ∨ (x i).val ≤ (y i).val ∧ (y i).val ≤ (x i).val+1 := by
  rcases mem_insert.mp h with rfl|h
  · exact Or.inr ⟨le_rfl,by omega⟩
  obtain ⟨a,_,rfl⟩ := mem_image.mp h
  by_cases e : i = a
  · subst a
    rw [Pi.add_apply,Pi.single_eq_same,← ZMod.natCast_zmod_val (x i),← Nat.cast_succ,
      ZMod.natCast_zmod_val,ZMod.val_natCast]
    have := (x i).val_lt
    by_cases k : (x i).val+1 < N
    · rw [Nat.mod_eq_of_lt k]; omega
    rw [show (x i).val.succ=N by omega,Nat.mod_self]
    exact Or.inl rfl
  simp only [Pi.add_apply,Pi.single_eq_of_ne e,add_zero]
  omega

theorem advance {x y : Site N} (h : y ∈ dst x) {i : Fin 4} (hi : (x i).val+1 < N) :
    (x i).val ≤ (y i).val ∧ (y i).val ≤ (x i).val+1 := by
  rcases mem_insert.mp h with rfl|h
  · omega
  obtain ⟨a,_,rfl⟩ := mem_image.mp h
  by_cases e : i = a
  · subst a
    rw [Pi.add_apply,Pi.single_eq_same,← ZMod.natCast_zmod_val (x i),← Nat.cast_succ,
      ZMod.natCast_zmod_val,ZMod.val_natCast_of_lt hi]
    omega
  simp only [Pi.add_apply,Pi.single_eq_of_ne e,add_zero]
  omega

def plaquette (p : Face N) : Obs G N := ⟨fun U => energy G U p,face_cont G ct p⟩

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem local_face {p : Face N} {R : Region N}
    (h : ∀ y ∈ dst p.val.1, R.has y) : R.reads (plaquette ct p) := by
  intro U V
  apply read_face
  intro y hy
  exact if_pos (h y hy)

omit [SecondCountableTopology G.Carrier] in
theorem untouched {n : ℕ} (fit : n+2 ≤ N) (p : Face N) (h : p ∉ boundary N n) :
    intact (n+1) (plaquette ct p) := by
  let x := p.val.1
  intro j
  by_cases a : x ∈ squareBox N 0 (n+2)
  · have b : x ∈ squareBox N 1 n := by
      by_contra v
      exact h (mem_filter.mpr ⟨mem_univ _,mem_sdiff.mpr ⟨a,v⟩⟩)
    rw [inside] at b
    have near (y : Site N) (hy : y ∈ dst x) (i : Fin 4) :=
      advance hy (by have := b i; omega : (x i).val+1 < N)
    by_cases d : (x 2).val < time j
    · left
      apply local_face
      intro y hy
      rw [left_at]
      have := near y hy 2
      omega
    right
    apply local_face
    intro y hy
    rw [right_at]
    refine ⟨fun i => ?_,by have := near y hy 2; omega⟩
    have := near y hy i
    have := b i
    omega
  left
  apply local_face
  intro y hy
  rw [left_at]
  intro c
  exfalso
  apply a
  rw [inside]
  intro i
  have := c i
  have := one_step (x:=x) hy i
  omega

#print axioms advance
#print axioms untouched
end ObliqueWilson.Time.Information.Patch
