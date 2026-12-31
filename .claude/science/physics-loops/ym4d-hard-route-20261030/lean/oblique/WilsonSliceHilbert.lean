import WilsonSliceBracket

/-!
The transfer also carries all variables off the refreshed plane.
Exchange the plane in two Haar fields to obtain the same squared
operator bound as for a kernel acting on just one plane.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Transfer
open Fold Wave Split Information

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (y : ℕ) (K : PairKernel G N) (f : Obs G N)

def rowSq : Obs G N :=
  ⟨fun U => ∫ V, K (U,V)*K (U,V) ∂base G N,by
    simpa only [Measure.restrict_univ] using
      continuous_parametric_integral_of_continuous (μ:=base G N)
        (f:=fun U V => K (U,V)*K (U,V)) (K.continuous.mul K.continuous) isCompact_univ⟩

theorem row_int : (∫ U, rowSq K U ∂base G N) = hs K :=
  (integral_prod _ (bil_int K K)).symm

theorem row_cs (U : Field G N) :
    operate y K f U * operate y K f U ≤
      ∫ V, rowSq K U * (f (changeAt y U V) * f (changeAt y U V)) ∂base G N := by
  rw [integral_const_mul,← sq]
  let x : Obs G N := ⟨fun V => K (U,V),K.continuous.comp (continuous_const.prodMk continuous_id)⟩
  let v : Obs G N := ⟨fun V => f (changeAt y U V),f.continuous.comp
    ((sew_cont _ _).comp (continuous_const.prodMk continuous_id))⟩
  have z : Z G N 0 = 1 := by simp [Z,Fold.weight]
  have a := cs 0 x v
  simp only [mass,dot,z,inv_one,one_smul] at a
  rw [symmetry _ x v] at a
  exact a

theorem row_cont :
    Continuous (fun p : Field G N × Field G N =>
      rowSq K p.1 * (f (changeAt y p.1 p.2) * f (changeAt y p.1 p.2))) :=
  ((rowSq K).continuous.comp continuous_fst).mul
    ((f.continuous.mul f.continuous).comp (sew_cont _ _))

theorem row_pair (h : readsLeft y K) :
    (∫ p, rowSq K p.1 * (f (changeAt y p.1 p.2) * f (changeAt y p.1 p.2))
      ∂(base G N).prod (base G N)) =
        (∫ U, f U * f U ∂base G N) * hs K := by
  rw [← exchange_int (off y N).d (off y N).k,← row_int,← integral_prod_mul]
  apply integral_congr_ae
  filter_upwards with p
  have eq : rowSq K (changeAt y p.1 p.2) = rowSq K p.2 := by
    simp only [rowSq,ContinuousMap.coe_mk,h _ _ _]
  change rowSq K (changeAt y p.1 p.2) *
    (f (changeAt y (changeAt y p.1 p.2) (changeAt y p.2 p.1)) *
      f (changeAt y (changeAt y p.1 p.2) (changeAt y p.2 p.1))) = _
  rw [exchange_plane y p,eq,mul_comm]

theorem op_bound (β : ℝ) (h : readsLeft y K) :
    mass β (operate y K f) ≤ hs K * mass β f := by
  let ν := base G N
  let g := operate y K f
  have i := Information.integrable (ν.prod ν) (row_cont y K f)
  have a := integral_mono (mul_int ν g g) i.integral_prod_left (row_cs y K f)
  rw [← integral_prod _ i,row_pair y K f h] at a
  have z : 0 ≤ Z G N β := integral_nonneg fun _ => (Real.exp_pos _).le
  change _ * (∫ U, g U * g U ∂ν) ≤ hs K * (_ * ∫ U, f U * f U ∂ν)
  rw [mul_comm (hs K),mul_assoc]
  exact mul_le_mul_of_nonneg_left a (inv_nonneg.mpr z)

#print axioms row_cs
#print axioms row_pair
#print axioms op_bound
end ObliqueWilson.Time.Transfer
