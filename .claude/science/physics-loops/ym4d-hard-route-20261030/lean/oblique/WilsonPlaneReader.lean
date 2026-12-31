import WilsonPlaneFaceLimit
import WilsonPlaneUniversal

/-! A single continuous expression with finitely many link slots.
A slot can also be a fixed group element. The available links
and evaluation parameters may vary from box to box. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Cylinder
open Fold Wave Information Information.Junction Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob
open Temporal
local instance suCompact : CompactSpace SU := inferInstanceAs (CompactSpace G.Carrier)

variable {N : ℕ}

abbrev Link (N : ℕ) := Site N × Fin 4

def fetch (e : Link N) (U : Field G N) : SU := U e.1 e.2

def raw (S : Finset (Link N)) (v : Field G N → SU) : Prop :=
  (∃ a, ∀ U, v U = a) ∨ ∃ x ∈ S, ∀ U, v U = fetch x U

theorem raw.cont {S : Finset (Link N)} {v : Field G N → SU} (h : raw S v) :
    Continuous v := by
  rcases h with ⟨a,h⟩|⟨x,_,h⟩
  · rw [funext h]; exact continuous_const
  rw [funext h]
  exact (continuous_apply x.2).comp (continuous_apply x.1)

structure Reader (Z : Type) [TopologicalSpace Z] where
  I : Type
  [fin : Fintype I]
  P : Type
  [top : TopologicalSpace P]
  [compact : CompactSpace P]
  [sep : T2Space P]
  expr : C(P × (I → SU),Z)

attribute [instance] Reader.fin Reader.top Reader.compact Reader.sep

variable {Z W : Type} [TopologicalSpace Z] [TopologicalSpace W]
  {R : Reader Z} {S : Finset (Link N)} {f : Field G N → Z}

def Reader.uses (R : Reader Z) (S : Finset (Link N)) (f : Field G N → Z) :=
  ∃ (p : R.P) (u : R.I → Field G N → SU), (∀ i, raw S (u i)) ∧
    ∀ U, f U = R.expr (p,fun i => u i U)

theorem Reader.uses.cont (h : R.uses S f) : Continuous f := by
  obtain ⟨p,u,r,e⟩ := h
  rw [funext e]
  exact R.expr.continuous.comp (continuous_const.prodMk (continuous_pi (fun i => (r i).cont)))

theorem Reader.uses.thin (h : R.uses S f) :
    ∃ T ⊆ S, T.card ≤ Fintype.card R.I ∧ R.uses T f := by
  classical
  obtain ⟨p,u,r,e⟩ := h
  have a (i) : ∃ T : Finset (Link N), T ⊆ S ∧ T.card ≤ 1 ∧ raw T (u i) := by
    rcases r i with h|⟨x,b,w⟩
    · exact ⟨∅,empty_subset _,by simp,Or.inl h⟩
    exact ⟨{x},singleton_subset_iff.mpr b,by simp,Or.inr ⟨x,mem_singleton_self _,w⟩⟩
  choose T s k t using a
  refine ⟨univ.biUnion T,biUnion_subset.mpr (fun i _ => s i),card_biUnion_le.trans
    ((sum_le_sum (fun i _ => k i)).trans (by simp)),p,u,?_,e⟩
  intro i
  rcases t i with h|⟨x,b,w⟩
  · exact Or.inl h
  exact Or.inr ⟨x,mem_biUnion.mpr ⟨i,mem_univ _,b⟩,w⟩

def Reader.post (R : Reader Z) (g : C(Z,W)) : Reader W where
  I := R.I
  P := R.P
  expr := g.comp R.expr

theorem Reader.uses.post (g : C(Z,W)) (h : R.uses S f) :
    (R.post g).uses S (fun U => g (f U)) := by
  obtain ⟨p,u,r,e⟩ := h
  exact ⟨p,u,r,fun U => congrArg g (e U)⟩

#print axioms Reader.uses.cont
#print axioms Reader.uses.thin
#print axioms Reader.uses.post
end ObliqueWilson.Time.Cylinder
