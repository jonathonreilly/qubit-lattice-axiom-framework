import PrepareVelocity

/-! A finite collection of tests of a contraction on small translates.
Both the list and the tolerance have to work for every scale. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Preparation
open StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {K : ℝ}

abbrev Shift := ℝ → RealVec4

def Tiny (b : Shift) : Prop :=
  ∀ u : ℝ, 0 < u → ∀ j : Fin 4, |b u j| ≤ 1/(4*u)

def Checks (T : HermitianScalarTheory H) (S : Finset Shift) (δ u : ℝ) (v : H)
    (R : Op H) : Prop := ∀ b ∈ S, ‖R (act T (b u) v)‖ ≤ δ

def Tests (T : HermitianScalarTheory H) (K : ℝ) (P : ℝ → H → Op H → Prop) : Prop :=
  ∃ (S : Finset Shift) (δ : ℝ), 0 < δ ∧ (∀ b ∈ S, Tiny b) ∧
    ∀ (u : ℝ), 0 < u → ∀ v : H, ‖v‖ = 1 → Pulse.SlowAt T v (K*u) →
    ∀ R : Op H, ‖R‖ ≤ 1 → Checks T S δ u v R → P u v R

def Reach (T : HermitianScalarTheory H) (K : ℝ) (a : Shift) : Prop :=
  ∀ ε : ℝ, 0 < ε → Tests T K fun u v R => ‖R (act T (a u) v)‖ ≤ ε

theorem tiny_test {b : Shift} (h : Tiny b) : Reach T K b := by
  intro ε he
  exact ⟨{b}, ε, he, by simpa using h, fun _ _ _ _ _ _ _ c => c b (Finset.mem_singleton_self _)⟩

theorem test_all {ι : Type} {s : Finset ι} {P : ι → ℝ → H → Op H → Prop}
    (h : ∀ i ∈ s, Tests T K (P i)) :
    Tests T K fun u v R => ∀ i ∈ s, P i u v R := by
  classical
  induction s using Finset.induction_on with
  | empty => exact ⟨∅,1,one_pos,by simp,by simp⟩
  | @insert i s hi ih =>
    obtain ⟨A,a,ha,t,f⟩ := h i (Finset.mem_insert_self i s)
    obtain ⟨B,b,hb,r,g⟩ := ih fun j hj => h j (Finset.mem_insert_of_mem hj)
    refine ⟨A ∪ B,min a b,lt_min ha hb,?_,?_⟩
    · intro x hx
      exact (Finset.mem_union.mp hx).elim (t x) (r x)
    intro u hu v hv slow R hR c j hj
    rcases Finset.mem_insert.mp hj with rfl|p
    · exact f u hu v hv slow R hR fun x hx =>
        (c x (Finset.mem_union_left _ hx)).trans (min_le_left _ _)
    · exact g u hu v hv slow R hR (fun x hx =>
        (c x (Finset.mem_union_right _ hx)).trans (min_le_right _ _)) j p

theorem test_near {ι : Type} {s : Finset ι} {a : ι → Shift}
    (h : ∀ i ∈ s, Reach T K (a i)) {ε : ℝ} (he : 0 < ε) :
    Tests T K fun u v R => ∀ i ∈ s, ‖R (act T (a i u) v)‖ ≤ ε :=
  test_all (P := fun i u v R => ‖R (act T (a i u) v)‖ ≤ ε) fun i hi => h i hi ε he

#print axioms tiny_test
#print axioms test_all
#print axioms test_near
end StressCharge.Preparation
