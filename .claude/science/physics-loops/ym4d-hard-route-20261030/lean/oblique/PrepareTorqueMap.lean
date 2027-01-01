import PrepareJetMap

/-! A linear smearing on finite compressions, with the same action
before or after a further compression. Only its norm and its
compatibility are needed for the separated-energy estimate. -/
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

abbrev Triple (H : Type) [NormedAddCommGroup H] [InnerProductSpace ℂ H] := Fin 3 → Op H

structure Mixer (E : FourBorelSet → BddOp H) where
  op : Triple H →L[ℂ] Op H
  cut : ∀ (a : Triple H) v, 0 < v →
    op (fun i => truncate E (a i) v) = truncate E (op a) v

variable (M : Mixer E)

def Mixer.layer (F : Corners E) : Layer E where
  op v := M.op (F.field v)
  coherent u v hu h x hx := by
    have a : F.field u = fun i => truncate E (F.field v i) u := by
      funext i
      ext w
      exact F.compress u v hu h i w
    rw [a,M.cut _ u hu,truncate_apply,hx]

theorem Mixer.cost (F : Corners E) (d : Fin 3) {L : ℝ} (p : ‖M.op‖ ≤ L) :
    Cost F (M.layer F) (component F d) L := by
  intro v _
  rw [sq,← mul_assoc]
  have a := (M.op.le_opNorm (F.field v)).trans (mul_le_mul_of_nonneg_right p (norm_nonneg _))
  exact mul_le_mul a (norm_le_pi_norm (F.field v) d) (norm_nonneg _) ((norm_nonneg _).trans a)

def testPair (L : Triple H →L[ℂ] Op H) (d : Fin 3) (x y : H) (a b : Triple H) :=
  Complex.I * (⟪L a x,b d y⟫_ℂ - star ⟪L a y,b d x⟫_ℂ)

variable (L : Triple H →L[ℂ] Op H) (d : Fin 3) (x z : H)

omit [CompleteSpace H] in
theorem test_first (b : Triple H) :
    Continuous (fun a => testPair L d x z a b) ∧
    ∀ a c, testPair L d x z (bisect a c) b =
      bisect (testPair L d x z a b) (testPair L d x z c b) := by
  constructor
  · unfold testPair; fun_prop
  intro a c
  simp only [testPair,bisect,map_smul,map_add,smul_apply,add_apply,inner_smul_left,
    inner_add_left,map_inv₀,map_ofNat,star_mul,star_add,star_inv₀,star_ofNat,smul_eq_mul]
  ring

omit [CompleteSpace H] in
theorem test_second (a : Triple H) :
    Continuous (testPair L d x z a) ∧
    ∀ b c, testPair L d x z a (bisect b c) =
      bisect (testPair L d x z a b) (testPair L d x z a c) := by
  constructor
  · unfold testPair; fun_prop
  intro b c
  simp only [testPair,bisect,Pi.smul_apply,Pi.add_apply,smul_apply,add_apply,inner_smul_right,
    inner_add_right,star_mul,star_add,star_inv₀,star_ofNat,smul_eq_mul]
  ring

#print axioms Mixer.cost
#print axioms test_first
#print axioms test_second
end StressCharge.Preparation
