import PrepareCluster
import PrepareDetector

/-! Local bounded operators and their double commutant. The locality
and vacuum density tests need only hold for the generating family.
No norm closure or spectral calculus for local algebras is assumed. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Preparation
open StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
open ContinuousLinearMap
variable {T : HermitianScalarTheory H} {u : ℝ}

structure Room (T : HermitianScalarTheory H) (u : ℝ) where
  ops : Set (Op H)
  star : ∀ A ∈ ops, adjoint A ∈ ops
  localize : ∀ a b, Far u a b → ∀ A ∈ ops, ∀ B ∈ ops,
    Commute (move T a A) (move T b B)
  dense : ∀ x : H, ∀ ε : ℝ, 0 < ε → ∃ C : Op H, ‖x - C T.vacuum‖ ≤ ε ∧
    ∀ᶠ n in atTop, ∀ i : Site, n ≤ i.1 → ∀ A ∈ ops, Commute (move T (spot u i) A) C

def Inside (L : Room T u) (D : Op H) :=
  ∀ C : Op H, (∀ B ∈ L.ops, Commute B C) → Commute D C

variable {L : Room T u} {A B D : Op H}

theorem move_mul (T : HermitianScalarTheory H) (a : RealVec4) (A B : Op H) :
    move T a (A*B) = move T a A * move T a B := by
  ext x
  simp only [move_apply,mul_apply_eq_comp,← act_add,neg_add_cancel,act_zero]

theorem moved_comm (T : HermitianScalarTheory H) (a : RealVec4) (h : Commute A B) :
    Commute (move T a A) (move T a B) := by
  rw [Commute,SemiconjBy,← move_mul,← move_mul,h.eq]

theorem Inside.at_point (h : Inside L D) (a : RealVec4) (C : Op H)
    (p : ∀ B ∈ L.ops, Commute (move T a B) C) : Commute (move T a D) C := by
  have e : Commute D (move T (-a) C) := h _ (fun B m => by
    simpa only [move_add,neg_add_cancel,move_zero] using moved_comm T (-a) (p B m))
  simpa only [move_add,add_neg_cancel,move_zero] using moved_comm T a e

theorem Inside.local_op (h : Inside L D) (d : Herm D) (b : ‖D‖ ≤ 1) : Local T u D := by
  refine ⟨d,b,fun a c sep x => ?_⟩
  have e : Commute (move T a D) (move T c D) := by
    apply h.at_point
    intro A hA
    exact (h.at_point c _ (fun B hB => (L.localize _ _ sep A hA B hB).symm)).symm
  exact congrArg (fun P : Op H => P x) e.eq

theorem Inside.cyclic (h : Inside L D) : Cyclic T u D := by
  intro x ε he
  obtain ⟨C,b,g⟩ := L.dense x ε he
  refine ⟨C,b,?_⟩
  filter_upwards [g] with n hn
  intro i hi
  exact congrArg (fun P : Op H => P T.vacuum) (h.at_point _ C (hn i hi)).eq

omit [CompleteSpace H] in
theorem inverse_comm {R : Op H} (a : A * R = 1) (b : R * A = 1) (h : Commute A B) :
    Commute R B := by
  calc
    R * B = R * B * (A * R) := by rw [a,mul_one]
    _ = R * (B * A) * R := by rw [← mul_assoc,← mul_assoc]
    _ = B * R := by rw [← h.eq,← mul_assoc,b,one_mul]

theorem detector_inside {ι : Type} [Fintype ι] (F : ι → Op H)
    (f : ∀ i, F i ∈ L.ops) (c : ℂ) {R : Op H}
    (a : (1 + gram (fun i => c • F i)) * R = 1)
    (b : R * (1 + gram (fun i => c • F i)) = 1) : Inside L (1-R) := by
  intro C p
  apply (Commute.one_left C).sub_left
  apply inverse_comm a b
  apply (Commute.one_left C).add_left
  refine Commute.sum_left _ _ _ ?_
  intro i _
  rw [map_smulₛₗ]
  exact ((p _ (f i)).smul_left c).mul_left ((p _ (L.star _ (f i))).smul_left _)

#print axioms Inside.local_op
#print axioms Inside.cyclic
#print axioms detector_inside
end StressCharge.Preparation
