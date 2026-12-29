import Concentration
import Spatial

/-! A Wilson reading is the real part of a quadratic form in the
coefficients. This identity holds before taking any limits. -/

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace SpatialRank
noncomputable section

def raw (X Y : PositiveSpan) (k : ℕ) : FormalSpan :=
  reflMulShift X Y.val (((k:ℝ)+k) • timeBasisVec)

def second (X Y : PositiveSpan) (k : ℕ) : FormalSpan :=
  raw X Y k - (raw X Y (k+1) + raw X Y (k+1)) + raw X Y (k+2)

def sense (r : ℝ) (X Y : PositiveSpan) (k : ℕ) : FormalSpan :=
  second X Y (k+1) - (r:ℂ) • second X Y k

variable {ι : Type} [Fintype ι]

def mix (X : ι → PositiveSpan) (z : Vec ι) : PositiveSpan :=
  ∑ i, (z i : ℂ) • X i

def matrixAt (r : ℝ) (X : ι → PositiveSpan) (k : ℕ) (v : FormalSpan →ₗ[ℂ] ℂ)
    (i j : ι) := v (sense r (X i) (X j) k)

theorem raw_sum (X : ι → PositiveSpan) (k : ℕ) (v : FormalSpan →ₗ[ℂ] ℂ)
    (z : Vec ι) :
    v (raw (mix X z) (mix X z) k) =
      ∑ i, ∑ j, conj (z i) * (z j * v (raw (X i) (X j) k)) := by
  simp only [raw,reflMulShift,reflectConj,mix,Submodule.coe_sum,Submodule.coe_smul_of_tower,
    map_sum,map_smulₛₗ,LinearMap.sum_apply,LinearMap.smul_apply,RingHom.id_apply,
    smul_eq_mul,Finset.mul_sum]
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl fun _ _ => Finset.sum_congr rfl fun _ _ => mul_left_comm _ _ _

theorem second_sum (X : ι → PositiveSpan) (k : ℕ) (v : FormalSpan →ₗ[ℂ] ℂ)
    (z : Vec ι) :
    v (second (mix X z) (mix X z) k) =
      ∑ i, ∑ j, conj (z i) * (z j * v (second (X i) (X j) k)) := by
  simp only [second,map_sub,map_add,raw_sum,mul_add,mul_sub,Finset.sum_sub_distrib,
    Finset.sum_add_distrib]

theorem sense_sum (r : ℝ) (X : ι → PositiveSpan) (k : ℕ) (v : FormalSpan →ₗ[ℂ] ℂ)
    (z : Vec ι) :
    (v (sense r (mix X z) (mix X z) k)).re = quad (matrixAt r X k v) z := by
  simp only [sense,map_sub,map_smul,smul_eq_mul,second_sum,Finset.mul_sum,
    quad,matrixAt,mul_sub,Finset.sum_sub_distrib]
  congr 2
  exact Finset.sum_congr rfl fun _ _ => Finset.sum_congr rfl fun _ _ => by ring

theorem continuum (r : ℝ) (X : ι → PositiveSpan) (k : ℕ) (σ : TupleFunctional)
    (z : Vec ι) :
    Phase.defect σ r (mix X z) k = quad (matrixAt r X k σ.spanExtension) z := by
  rw [← sense_sum]
  simp only [Phase.defect,obs,sense,map_sub,map_smul,smul_eq_mul,Complex.sub_re,
    Complex.mul_re,Complex.ofReal_re,Complex.ofReal_im,zero_mul,sub_zero]
  rfl

theorem finite (r : ℝ) (X : ι → PositiveSpan) (k : ℕ) (z : Vec ι)
    (L M : ℕ) (g₀ : ℝ) (K v : ℕ → ℕ+) (j : ℕ) :
    let f := values L M g₀ K v j (mix X z)
    diff f (k+1) - r * diff f k = quad (matrixAt r X k (torus L M g₀ K v j)) z := by
  intro f
  rw [← sense_sum]
  simp only [f,sense,second,raw,map_add,map_sub,map_smul,smul_eq_mul,
    Complex.sub_re,Complex.add_re,Complex.mul_re,Complex.ofReal_re,Complex.ofReal_im,zero_mul,sub_zero,diff,values,Stage2.connectedValue]
  ring

def translateTest (a : Point) (Z : PositiveSpan) := (Phase.shifted_test a Z).choose

def array (s : ι → Site) (D : ℝ) (Z : PositiveSpan) (i : ι) :=
  translateTest (place D (s i)) Z

variable {σ : TupleFunctional} {p : IsPosSemidef (reflectionForm σ)}

theorem raw_shift (hr : HasReconstruction σ p) (a b : Point) (Z : PositiveSpan) (k : ℕ) :
    σ.spanExtension (raw (translateTest a Z) (translateTest b Z) k) =
      shiftedPair σ p Z Z (b-a) (k+k) := by
  have he := hr.2.2.2 (translateTest a Z) (translateTest b Z) ((k:ℝ≥0)+k) 0
  have hz : embedSpatial 0 = 0 := by ext i; fin_cases i <;> rfl
  rw [hr.2.2.1.2.2.2.1.map_zero,one_apply_eq_self,hz,add_zero,
    NNReal.coe_add,NNReal.coe_natCast] at he
  rw [raw,reflMulShift,← he,translateTest,translateTest,(Phase.shifted_test a Z).choose_spec σ p hr,
    (Phase.shifted_test b Z).choose_spec σ p hr,time_space hr,shift_pair hr,← time_space hr]
  rfl

theorem diagonal (hr : HasReconstruction σ p) (r : ℝ) (Z : PositiveSpan) (a : Point)
    (k : ℕ) : σ.spanExtension (sense r (translateTest a Z) (translateTest a Z) k) =
      (Phase.defect σ r Z k : ℂ) := by
  have h0 (i : ℕ) : σ.spanExtension (raw (translateTest a Z) (translateTest a Z) i) =
      ((σ.spanExtension (pair Z i)).re : ℂ) := by
    rw [raw_shift hr,sub_self,shiftedPair,hr.2.2.1.2.2.2.1.map_zero,one_apply_eq_self,
      (dynamics hr).add,← (dynamics hr).symm,inner_self_eq_norm_sq_to_K,pairing hr,
      orbit,Complex.ofReal_pow]
    rfl
  simp only [sense,second,Phase.defect,obs,stencil,map_sub,map_add,map_smul,h0,
    smul_eq_mul,Complex.sub_re,Complex.add_re,Complex.ofReal_sub,Complex.ofReal_add,
    Complex.ofReal_mul]

#print axioms raw_sum
#print axioms second_sum
#print axioms sense_sum
#print axioms continuum
#print axioms finite
#print axioms raw_shift
#print axioms diagonal
end
end SpatialRank
