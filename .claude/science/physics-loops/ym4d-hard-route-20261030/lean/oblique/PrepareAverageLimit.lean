import PrepareBlend
import PrepareDamping

/-! Strong convergence after a common choice of finite averages.
Only the component-zero vacuum column needs to be minimized. -/
noncomputable section
open Filter Topology MeasureTheory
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

variable (P : LocalFamily N E D) {y : ℕ → Fin 3 → Op H}

variable {P}
open ContinuousLinearMap

include hE in
theorem LocalFamily.vacuum_of_first (sym : P.Symmetry)
    (a : CauchySeq (fun n => damp E 1 (P.op 0 n T.vacuum))) :
    P.OnVacuum := by
  intro i v hv
  have t := low_cauchy hE one_pos a v
  obtain ⟨U,_,comm,g⟩ := sym i
  obtain ⟨x,h⟩ := cauchySeq_tendsto_of_complete t
  suffices Tendsto (fun n => E (low v) (P.op i n T.vacuum)) atTop (𝓝 (U x)) from
    this.cauchySeq
  apply ((U.continuous.tendsto _).comp h).congr'
  filter_upwards [g] with n hn
  have c := congrArg (fun A : Op H => A (P.op 0 n T.vacuum)) (comm v hv).eq
  simpa only [Function.comp_apply,mul_apply_eq_comp,hn] using c

include hE in
theorem LocalFamily.average (unique : T.UniqueVacuum) (sym : P.Symmetry)
    (b : ∀ n, heat hE (P.op 0 n T.vacuum) 1 ≤ V) :
    ∃ y : ℕ → Fin 3 → Op H, P.Blend y ∧ ∃ F : Corners E,
      (∀ i v, 0 < v → Tendsto (fun n => truncate E (y n i) v) atTop (𝓝 (F.field v i))) ∧
      PolynomialBound F D ∧ LocalColumns T F D ∧ Isotropic T F := by
  let f (a : Fin 3 → Op H) := damp E 1 (a 0 T.vacuum)
  have l (a b) : f (bisect a b) = bisect (f a) (f b) := by
    simp only [f,bisect,Pi.smul_apply,Pi.add_apply,smul_apply,add_apply,map_smul,map_add]
  have w (n) : ‖f (P.row n)‖^2 ≤ V := by
    unfold f
    rw [damp_sq hE one_pos]
    exact b n
  obtain ⟨y,k,g⟩ := choose_tail P.row f l w
  change P.Blend y at k
  have a := k.symmetric sym
  obtain ⟨F,c,p,r⟩ := k.family.full hE unique (LocalFamily.vacuum_of_first hE a g)
  exact ⟨y,k,F,c,p,r,k.family.isotropic hE (φ:=id) strictMono_id
    (fun i v hv => matrix_of_norm (c i v hv)) a⟩

#print axioms LocalFamily.vacuum_of_first
#print axioms LocalFamily.average
end StressCharge.Preparation
