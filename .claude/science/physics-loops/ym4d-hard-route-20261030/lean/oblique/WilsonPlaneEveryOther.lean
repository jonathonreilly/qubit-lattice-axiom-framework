import WilsonPlaneCaptured

/-! An even subgrid gives q^4 origins. No two share a plaquette. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Patch
open Fold Wave Split Strip Junction

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)

theorem grid {q : ℕ} (fit : 2*q+3 < N) :
    ∃ D : Finset (Face N), Response.spaced D ∧ D.card = q^4 ∧
      ∀ p ∈ D, central (2*q+3) p.val.1 ∧
        ∃ j, 1 ≤ j ∧ j ≤ q ∧ (p.val.1 2).val = time j := by
  let f : (Fin 4 → Fin q) → Face N := fun x =>
    ⟨(fun i => (time ((x i).val+1):ZMod N),0,1),show (0:Fin 4)<1 by decide⟩
  have e (x : Fin 4 → Fin q) (i : Fin 4) :
      ((f x).val.1 i).val = time ((x i).val+1) :=
    ZMod.val_natCast_of_lt (by have := (x i).isLt; unfold time; omega)
  have c (x : Fin 4 → Fin q) : central (2*q+3) (f x).val.1 := by
    intro i
    rw [e]
    have := (x i).isLt
    unfold time
    omega
  have close (x y : Fin 4 → Fin q) (h : (f y).val.1 ∈ Local.nbr (f x).val.1) : x = y := by
    funext i
    have b := c x i
    have a := neighbour h i (by omega) (by omega)
    rw [e,e] at a
    unfold time at a
    exact Fin.ext (by omega)
  refine ⟨univ.image f,?_,?_,?_⟩
  · intro p hp u hu ne h
    obtain ⟨x,_,rfl⟩ := mem_image.mp hp
    obtain ⟨y,_,rfl⟩ := mem_image.mp hu
    exact ne (congrArg f (close x y h).symm)
  · have inj : Function.Injective f := fun x y a =>
      close x y (by rw [a]; exact Local.self_nbr _)
    rw [card_image_of_injective _ inj]
    simp
  intro p hp
  obtain ⟨x,_,rfl⟩ := mem_image.mp hp
  exact ⟨c x,(x 2).val+1,by omega,(x 2).isLt,e x 2⟩

#print axioms grid
end ObliqueWilson.Time.Information.Patch
