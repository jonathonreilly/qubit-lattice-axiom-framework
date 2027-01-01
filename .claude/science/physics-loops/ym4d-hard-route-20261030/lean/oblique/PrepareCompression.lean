import PrepareEndpoint

/-! The finite-energy compression of a bounded observable. The
time averages of the compressions determine its true output by
exhaustion. Locality of the compressed observable is not assumed. -/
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

def truncate (E : FourBorelSet → BddOp H) (B : Op H) (v : ℝ) : Op H :=
  E (low v) * B * E (low v)

omit [CompleteSpace H] in
theorem truncate_apply (v : ℝ) (y : H) :
    truncate E B v y = E (low v) (B (E (low v) y)) := rfl

include hE

theorem smaller {v : ℝ} (le : u ≤ v) (y : H) :
    E (low u) (E (low v) y) = E (low u) y := by
  have t := hE.isPVM
  apply ext_inner_left ℂ
  intro x
  have a (v : ℝ) (x y : H) : ⟪E (low v) x,y⟫_ℂ = ⟪x,E (low v) y⟫_ℂ := by
    have q := isAdjointOp_adjointOp (E (low v)) x y
    rwa [(t.isProj _).adjoint_self] at q
  rw [← a,← a,← a,nested hE le]

def cuts (B : Op H) : Layer E where
  op := truncate E B
  coherent a b _ h y hY := by
    have k : E (low b) y = y := by rw [← hY,nested hE h]
    rw [truncate_apply,truncate_apply,k,hY,smaller hE h]

theorem jet_truncate (v : ℝ) (k : ℕ) (y : H) :
    jet T r (truncate E B v) k 0 y =
      E (low v) (jet T r B k 0 (E (low v) y)) := by
  induction k generalizing y with
  | zero => rfl
  | succ k ih =>
    let L := (E (low v)).restrictScalars ℝ
    have t (s : ℝ) : orbit T (jet T r (truncate E B v) k 0) s y =
        L (orbit T (jet T r B k 0) s (E (low v) y)) := by
      rw [orbit_apply,orbit_apply,ih,commute hE,commute hE]
      rfl
    simp only [jet,Wightman.average,_root_.smul_apply,total_apply]
    change _ = L (r⁻¹ • ∫ t in (0:ℝ)..r, orbit T (jet T r B k 0) t (E (low v) y))
    rw [map_smul,← L.intervalIntegral_comp_comm
      ((orbit_cont T _ (E (low v) y)).intervalIntegrable _ _)]
    simp_rw [t]

theorem true_output (hx : InBand E u x) (B : Op H) :
    Output T (cuts hE B) D u x (jet T (spanTime D u) B (count D) 0 x) := by
  intro v hv
  change _ = jet T _ (truncate E B v) _ _ _
  have a : E (low v) x = x := by rw [← hx.1,nested hE hv]
  rw [jet_truncate hE,a]

theorem unique_output {A : Layer E} {y : H}
    (a : Output T A D u x w) (b : Output T A D u x y) : w = y := by
  apply tendsto_nhds_unique_of_eventuallyEq (cutoff_limit hE w) (cutoff_limit hE y)
  filter_upwards [eventually_ge_atTop u] with v hv
  exact (a _ hv).trans (b _ hv).symm

#print axioms smaller
#print axioms cuts
#print axioms jet_truncate
#print axioms true_output
#print axioms unique_output
end StressCharge.Preparation
