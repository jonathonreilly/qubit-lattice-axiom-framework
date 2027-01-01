import PrepareRiesz
import PrepareExhaust

/-! A common subsequence at all real energies. Countably many
integer cuts suffice, without needing a continuity assumption on
the spectral measure at any energy. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Preparation
open StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
open StressCharge.Wightman.Pulse
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) {F : Corners E}
  {u V r : ℝ} {D : ℕ} {x w : H} {B : Op H}

variable {A : ℕ → Op H}

include hE in
theorem truncate_nested {v : ℝ} (hv : u ≤ v) (B : Op H) :
    truncate E (truncate E B v) u = truncate E B u := by
  ext x
  simp only [truncate_apply,nested hE hv,smaller hE hv]

include hE in
theorem MatrixLimit.truncate_limit (t : MatrixLimit A B) (v : ℝ) :
    MatrixLimit (fun n => truncate E (A n) v) (truncate E B v) := by
  intro x y
  have a (z : H) : ⟪E (low v) y,z⟫_ℂ = ⟪y,E (low v) z⟫_ℂ := by
    have q := isAdjointOp_adjointOp (E (low v)) y z
    rwa [(hE.isPVM.isProj _).adjoint_self] at q
  simp only [truncate_apply,← a]
  exact t _ _

omit [CompleteSpace H] in
theorem MatrixLimit.unique {B' : Op H} (h : MatrixLimit A B) (k : MatrixLimit A B') :
    B = B' := by
  ext x
  exact weak_unique (h x) (k x)

include hE in
theorem real_cuts (A : Fin 3 → ℕ → Op H)
    (h : ∀ i (m : ℕ), ∃ B, MatrixLimit (fun n => truncate E (A i n) (m+1)) B) :
    ∃ F : Corners E, ∀ i v, MatrixLimit (fun n => truncate E (A i n) v) (F.field v i) := by
  have t (v : ℝ) (i : Fin 3) : ∃ B, MatrixLimit (fun n => truncate E (A i n) v) B := by
    obtain ⟨m,l⟩ := exists_nat_gt v
    obtain ⟨B,r⟩ := h i m
    have p : v ≤ (m:ℝ)+1 := by linarith
    refine ⟨truncate E B v,?_⟩
    simpa only [truncate_nested hE p] using r.truncate_limit hE v
  choose f s using t
  refine ⟨⟨f,?_⟩,fun i v => s v i⟩
  intro a b _ l i x
  have h := (s b i).truncate_limit hE a
  simp only [truncate_nested hE l] at h
  exact congrArg (fun Q : Op H => Q x) ((s a i).unique h)

include hE in
theorem subsequence [TopologicalSpace.SeparableSpace H]
    (A : Fin 3 → ℕ → Op H) (M : ℕ → ℝ)
    (b : ∀ i n (m : ℕ), ‖truncate E (A i n) (m+1)‖ ≤ M m) :
    ∃ φ : ℕ → ℕ, StrictMono φ ∧ ∃ F : Corners E,
      ∀ i v, MatrixLimit (fun n => truncate E (A i (φ n)) v) (F.field v i) := by
  obtain ⟨φ,a,t⟩ := select_matrices
    (fun p : Fin 3 × ℕ => fun n => truncate E (A p.1 n) (p.2+1))
    (fun p => M p.2) (fun p n => b _ n _)
  exact ⟨φ,a,real_cuts hE (fun i n => A i (φ n))
    (fun i m => matrix_complete (fun n => b i (φ n) m) (t (i,m)))⟩

#print axioms truncate_nested
#print axioms MatrixLimit.truncate_limit
#print axioms real_cuts
#print axioms subsequence
end StressCharge.Preparation
