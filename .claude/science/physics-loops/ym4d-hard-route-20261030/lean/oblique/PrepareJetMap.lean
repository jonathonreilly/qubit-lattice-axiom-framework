import PrepareMajorize

/-! Operator norm continuity and linearity of time averaging.
These are used before removing the intermediate energy cutoff. -/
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
variable {hE} {N : VacuumNet T} (S : ShortDistance hE N D)
variable {v : ℝ} {y : ℕ → Fin 3 → Op H}

open intervalIntegral

theorem average_sum (T : HermitianScalarTheory H) (r : ℝ) (A B : Op H) :
    Wightman.average T r (A+B) = Wightman.average T r A + Wightman.average T r B := by
  ext x
  simp only [Wightman.average,smul_apply,total_apply,add_apply,
    show ∀ t, orbit T (A+B) t x = orbit T A t x + orbit T B t x from
      fun t => by simp only [orbit_apply,add_apply,map_add]]
  rw [integral_add ((orbit_cont T _ _).intervalIntegrable _ _)
    ((orbit_cont T _ _).intervalIntegrable _ _),smul_add]

theorem average_scale (T : HermitianScalarTheory H) (r : ℝ) (A : Op H) (c : ℂ) :
    Wightman.average T r (c • A) = c • Wightman.average T r A := by
  ext x
  simp only [Wightman.average,smul_apply,total_apply,
    show ∀ t, orbit T (c • A) t x = c • orbit T A t x from
      fun t => by simp only [orbit_apply,smul_apply,map_smul]]
  rw [intervalIntegral.integral_smul,smul_comm]

def jetMap (T : HermitianScalarTheory H) (h : 0 < r) (k : ℕ) : Op H →L[ℂ] Op H :=
  LinearMap.mkContinuous
    (⟨⟨fun A => jet T r A k 0, by
       intro a b
       induction k with
       | zero => rfl
       | succ k ih =>
         change Wightman.average T r (jet T r (a+b) k 0) = _
         rw [ih,average_sum]
         rfl⟩,by
       intro c a
       change jet T r (c • a) k 0 = c • jet T r a k 0
       induction k with
       | zero => rfl
       | succ k ih =>
         change Wightman.average T r (jet T r (c • a) k 0) = _
         rw [ih,average_scale]
         rfl⟩ : Op H →ₗ[ℂ] Op H)
    1 (fun a => (norm_smoothed T h a k).trans_eq (one_mul _).symm)

#print axioms average_sum
#print axioms average_scale
#print axioms jetMap
end StressCharge.Preparation
