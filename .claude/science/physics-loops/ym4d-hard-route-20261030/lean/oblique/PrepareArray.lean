import PrepareSpace
import PrepareDerivative
import PrepareVelocity

/-! Locality and spectral support give the segment hypotheses for the
same measurement at all translates. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Preparation
open StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) {v : H} {u K : ℝ} {D : Op H}

structure Local (T : HermitianScalarTheory H) (u : ℝ) (D : Op H) : Prop where
  symm : Herm D
  norm : ‖D‖ ≤ 1
  commute : ∀ a b, Far u a b → ∀ x, move T a D (move T b D x) = move T b D (move T a D x)

def sample (T : HermitianScalarTheory H) (u : ℝ) (D : Op H) (v : H)
    (a : RealVec4) (i : Site) := reading (move T (a + spot u i) D) v

theorem light_cone (hu : 0 < u) (k : Fin 3) {s : ℝ} (hs : |s| = 1)
    (p : RealVec4) (hp : p ∈ closedFutureCone) :
    0 ≤ freq (light u k s) p ∧ u * freq (light u k s) p ≤ 2 * p 0 := by
  have b : |p k.succ| ≤ p 0 := by
    have t : spaceNorm (spacePart p) ≤ p 0 := sub_nonneg.mp hp
    have q : p k.succ ^ 2 ≤ ∑ i : Fin 3, spacePart p i ^ 2 :=
      Finset.single_le_sum (f := fun i => spacePart p i ^ 2)
        (fun _ _ => sq_nonneg _) (Finset.mem_univ k)
    exact (by simpa only [spaceNorm,Real.sqrt_sq_eq_abs] using Real.sqrt_le_sqrt q :
      |p k.succ| ≤ spaceNorm (spacePart p)).trans t
  have a : |s * p k.succ| ≤ p 0 := by rwa [abs_mul,hs,one_mul]
  have e : u * freq (light u k s) p = p 0 - s * p k.succ := by
    have z : light u k s 0 = u⁻¹ := rfl
    have f (j : Fin 3) : light u k s j.succ = if j = k then s/u else 0 := Fin.cons_succ _ _ _
    rw [freq,z,show (1:Fin 4) = (0:Fin 3).succ from rfl,
      show (2:Fin 4) = (1:Fin 3).succ from rfl,show (3:Fin 4) = (2:Fin 3).succ from rfl,
      f 0,f 1,f 2]
    fin_cases k <;> norm_num [Fin.ext_iff] <;> field_simp
    ring_nf
    rfl
  refine ⟨nonneg_of_mul_nonneg_right ?_ hu,?_⟩ <;> rw [e] <;>
    linarith [(abs_le.mp a).1,(abs_le.mp a).2]

include hE in
theorem light_segment (hv : ‖v‖ = 1) (hu : 0 < u) (h : Pulse.SlowAt T v (K * u))
    (loc : Local T u D) (a : RealVec4) (k : Fin 3) {s : ℝ} (hs : |s| = 1) :
    Segment v (1 + K^2) (sample T u D v a) (sample T u D v (light u k s + a)) := by
  let d := light u k s
  let B := fun i => move T (a + spot u i) D
  have spec := light_cone hu k hs
  refine ⟨ray T d, fun i => line T d (B i),fun i => move T d (B i) - B i,
    ray_positive hE (fun p hp => (spec p hp).1),ray_slow hE hv hu h spec,
    fun i => line_change T d (B i) (move_herm T D loc.symm _)
      ((move_norm T D _).trans loc.norm),?_,?_⟩
  · intro i j hij x
    have c (b : ℝ) (hb : b ∈ Set.Icc (0:ℝ) 1) :
        move T (b • d) (B j) (line T d (B i) x) =
          line T d (B i) (move T (b • d) (B j) x) := by
      apply line_comm
      intro r hr y
      unfold B
      rw [move_add,move_add]
      exact loc.commute _ _ (far_lights hu hij.symm a k hs hb hr) y
    have z := c 0 ⟨le_rfl,zero_le_one⟩
    have w := c 1 ⟨zero_le_one,le_rfl⟩
    rw [zero_smul,move_zero] at z
    rw [one_smul] at w
    rw [_root_.sub_apply,_root_.sub_apply,map_sub,z,w]
  · intro i
    rw [sub_sq_comm]
    simp only [sample,reading,B,d,move_add,add_assoc,_root_.sub_apply,inner_sub_right,Complex.sub_re]

#print axioms light_cone
#print axioms light_segment
end StressCharge.Preparation
