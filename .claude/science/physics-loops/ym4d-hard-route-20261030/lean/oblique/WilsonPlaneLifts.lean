import WilsonPlaneTransverse

/-! Integer plaquette bases on the cover are in bijection with
a face on the torus and a winding vector. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Smeared
open Fold Wave

abbrev Lattice := Fin 4 → ℤ
abbrev Dir := {d : Fin 4 × Fin 4 // d.1 < d.2}
abbrev Cell := Lattice × Dir

variable (N : ℕ) [NeZero N]

def torus (v : Cell) : Face N :=
  ⟨(fun i => (v.1 i : ZMod N),v.2.val),v.2.property⟩

def cover (p : Face N) (z : Lattice) : Cell :=
  (fun i => ((p.val.1 i).val:ℤ) + N*z i,⟨p.val.2,p.property⟩)

theorem reduce (p : Face N) (z : Lattice) : torus N (cover N p z) = p := by
  apply Subtype.ext
  refine Prod.ext ?_ rfl
  funext i
  simp [torus,cover]

def liftEquiv : Face N × Lattice ≃ Cell where
  toFun a := cover N a.1 a.2
  invFun v := (torus N v,fun i => v.1 i / N)
  left_inv a := by
    refine Prod.ext (reduce N _ _) ?_
    funext i
    have p : (N:ℤ) ≠ 0 := by exact_mod_cast NeZero.ne N
    simp only [cover,Int.add_mul_ediv_left _ _ p,Int.ediv_eq_zero_of_lt
      (by omega : (0:ℤ) ≤ (a.1.val.1 i).val)
      (by exact_mod_cast (a.1.val.1 i).val_lt : ((a.1.val.1 i).val:ℤ) < N),zero_add]
  right_inv v := by
    refine Prod.ext ?_ rfl
    funext i
    simp only [cover,torus,ZMod.val_intCast,Int.emod_add_mul_ediv]

def bary (L K : ℕ) (v : Cell) : Point := fun i =>
  ((v.1 i:ℝ) + (if i=v.2.val.1 then 1/2 else 0) +
    (if i=v.2.val.2 then 1/2 else 0)) / (L:ℝ)^K

#print axioms reduce
#print axioms liftEquiv
end ObliqueWilson.Time.Smeared
