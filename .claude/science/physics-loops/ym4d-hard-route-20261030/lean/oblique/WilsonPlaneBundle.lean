import WilsonPlaneReader

/-! Combine link expressions while keeping a fixed slot count. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Cylinder
open Fold Wave Information Information.Junction Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob
open Temporal
attribute [local instance] suCompact

variable {N : ℕ} {Z W : Type} [TopologicalSpace Z] [TopologicalSpace W]
  {R : Reader Z} {T : Reader W} {S : Finset (Link N)} {f : Field G N → Z}
  {g : Field G N → W}

def Reader.pair (R : Reader Z) (T : Reader W) : Reader (Z × W) where
  I := R.I ⊕ T.I
  P := R.P × T.P
  expr := ⟨fun a => (R.expr (a.1.1,fun i => a.2 (.inl i)),
    T.expr (a.1.2,fun i => a.2 (.inr i))),by fun_prop⟩

theorem Reader.uses.pair (h : R.uses S f) (b : T.uses S g) :
    (R.pair T).uses S (fun U => (f U,g U)) := by
  obtain ⟨p,u,r,e⟩ := h
  obtain ⟨q,v,s,d⟩ := b
  refine ⟨(p,q),Sum.elim u v,?_,fun U => Prod.ext (e U) (d U)⟩
  rintro (i|i)
  · exact r i
  exact s i

variable {ι : Type} [Fintype ι]

def Reader.vec (R : Reader Z) (ι : Type) [Fintype ι] : Reader (ι → Z) where
  I := ι × R.I
  P := ι → R.P
  expr := ⟨fun a i => R.expr (a.1 i,fun j => a.2 (i,j)),by fun_prop⟩

theorem Reader.uses.vec {v : ι → Field G N → Z} (h : ∀ i, R.uses S (v i)) :
    (R.vec ι).uses S (fun U i => v i U) := by
  unfold Reader.uses at h
  choose p u r e using h
  exact ⟨p,fun a => u a.1 a.2,fun a => r a.1 a.2,fun U => funext (fun i => e i U)⟩

def single : Reader SU where
  I := Unit
  P := Unit
  expr := ⟨fun a => a.2 (),by fun_prop⟩

theorem slot {x : Link N} (h : x ∈ S) : single.uses S (fetch x) :=
  ⟨(),fun _ => fetch x,fun _ => Or.inr ⟨x,h,fun _ => rfl⟩,fun _ => rfl⟩

def parameter (Z : Type) [TopologicalSpace Z] [CompactSpace Z] [T2Space Z] : Reader Z where
  I := Fin 0
  P := Z
  expr := ⟨Prod.fst,continuous_fst⟩

theorem preset [CompactSpace Z] [T2Space Z] (S : Finset (Link N)) (z : Z) :
    (parameter Z).uses S (fun _ => z) :=
  ⟨z,fun _ _ => 1,fun _ => Or.inl ⟨1,fun _ => rfl⟩,fun _ => rfl⟩

theorem Reader.bound (A : Reader ℝ) {w : Field G N → ℝ} (h : A.uses S w)
    (U : Field G N) : |w U| ≤ ‖A.expr‖ := by
  obtain ⟨p,u,_,e⟩ := h
  rw [e,← Real.norm_eq_abs]
  exact A.expr.norm_coe_le_norm _

#print axioms Reader.uses.pair
#print axioms Reader.uses.vec
#print axioms Reader.bound
end ObliqueWilson.Time.Cylinder
