import PrepareApproximation
import PrepareCoherent

/-! Start with a sequence of bounded observables in a vacuum net.
The output includes a common subsequence and the actual limiting
corners. These may be zero. A test for survival is given below. -/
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

variable {N : VacuumNet T}

/-- The quantitative hypothesis is on fixed-energy compressions.
There is no convergence hypothesis. -/
structure LocalFamily (N : VacuumNet T) (E : FourBorelSet → BddOp H) (D : ℕ) where
  op : Fin 3 → ℕ → Op H
  herm : ∀ i n, Herm (op i n)
  localize : ∀ i r, 0 < r → ∀ᶠ n in atTop, op i n ∈ N.ball r
  majorant : ℝ
  nonneg : 0 ≤ majorant
  bound : ∀ i n v, 0 < v → ‖truncate E (op i n) v‖ ≤ majorant * weight D 0 v

variable (S : LocalFamily N E D)

def LocalFamily.Limit (φ : ℕ → ℕ) (F : Corners E) :=
  ∀ i v, 0 < v → MatrixLimit (fun n => truncate E (S.op i (φ n)) v) (F.field v i)

def LocalFamily.approx {φ : ℕ → ℕ} (inc : StrictMono φ) (l : S.Limit φ F) :
    Approximation N F D where
  op i n := S.op i (φ n)
  herm i n := S.herm i (φ n)
  localize i r hr := inc.tendsto_atTop.eventually (S.localize i r hr)
  majorant := S.majorant
  nonneg := S.nonneg
  bound i n := S.bound i (φ n)
  converges := l

include hE in
theorem LocalFamily.extract [TopologicalSpace.SeparableSpace H] :
    ∃ φ : ℕ → ℕ, StrictMono φ ∧ ∃ F : Corners E, S.Limit φ F ∧
      PolynomialBound F D ∧ LocalColumns T F D := by
  obtain ⟨φ,inc,F,t⟩ := subsequence hE S.op (fun m => S.majorant * weight D 0 (m+1))
    (fun i n m => S.bound i n _ (by positivity))
  have l : S.Limit φ F := fun i v _ => t i v
  let P := S.approx inc l
  exact ⟨φ,inc,F,l,P.polynomial,P.columns hE⟩

variable {φ : ℕ → ℕ}

def LocalFamily.Symmetry : Prop :=
  ∀ i, ∃ U : Op H, (∀ z, ‖U z‖ = ‖z‖) ∧
    (∀ v, 0 < v → Commute U (E (low v))) ∧
    ∀ᶠ n in atTop, U (S.op 0 n T.vacuum) = S.op i n T.vacuum

include hE in
theorem LocalFamily.isotropic (inc : StrictMono φ) (l : S.Limit φ F) (r : S.Symmetry) :
    Isotropic T F := by
  intro v hv i
  obtain ⟨U,k,c,g⟩ := r i
  suffices F.field v i T.vacuum = U (F.field v 0 T.vacuum) by rw [this,k]
  apply ext_inner_left ℂ
  intro y
  apply tendsto_nhds_unique_of_eventuallyEq (l i v hv T.vacuum y)
    ((WeakLimit.map (l 0 v hv T.vacuum) U) y)
  filter_upwards [inc.tendsto_atTop.eventually g] with n hn
  have e (z : H) : U (E (low v) z) = E (low v) (U z) :=
    congrArg (fun Q : Op H => Q z) (c v hv).eq
  simp only [truncate_apply,vacuum_low hE hv,e,hn]

theorem LocalFamily.survival (inc : StrictMono φ) (l : S.Limit φ F)
    {i : Fin 3} {v : ℝ} (hv : 0 < v) {x y : H} {d : ℝ} (hd : 0 < d)
    (t : ∀ᶠ n in atTop, d ≤ ‖⟪x,truncate E (S.op i n) v y⟫_ℂ‖) :
    F.field v i y ≠ 0 := by
  have a := ge_of_tendsto (l i v hv y x).norm (inc.tendsto_atTop.eventually t)
  intro e
  rw [e,inner_zero_right,norm_zero] at a
  exact hd.not_ge a

#print axioms LocalFamily.extract
#print axioms LocalFamily.isotropic
#print axioms LocalFamily.survival
end StressCharge.Preparation
