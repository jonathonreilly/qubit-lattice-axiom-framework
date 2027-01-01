import PreparePath
import ChargeReal

/-! Integrate a bounded observable along a line of the translation
representation. Only strong continuity is used. -/

noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Preparation
open StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable (T : HermitianScalarTheory H) (d : RealVec4) (B : Op H)

def act (a : RealVec4) : Op H :=
  (T.rep (pureTranslation a)).toContinuousLinearEquiv

theorem act_zero (x : H) : act T 0 x = x := by
  have z : time 0 = 0 := by ext i; fin_cases i <;> simp [time]
  rw [← z]
  exact tick_zero x

theorem act_add (a b : RealVec4) (x : H) : act T (a+b) x = act T a (act T b x) :=
  rep_add T a b x

theorem act_iso (a : RealVec4) (x : H) : ‖act T a x‖ = ‖x‖ :=
  (T.rep (pureTranslation a)).norm_map x

theorem act_dual (a : RealVec4) (x y : H) :
    ⟪act T a x,y⟫_ℂ = ⟪x,act T (-a) y⟫_ℂ := by
  have e : ⟪act T a x,act T a (act T (-a) y)⟫_ℂ = ⟪x,act T (-a) y⟫_ℂ :=
    (T.rep (pureTranslation a)).inner_map_map _ _
  rwa [← act_add,add_neg_cancel,act_zero] at e

def move (a : RealVec4) (D : Op H) : Op H := act T a * D * act T (-a)

theorem move_apply (a : RealVec4) (D : Op H) (x : H) :
    move T a D x = act T a (D (act T (-a) x)) := rfl

theorem move_add (a b : RealVec4) : move T a (move T b B) = move T (a+b) B := by
  ext x
  simp only [move_apply,act_add,neg_add_rev]

theorem move_zero : move T 0 B = B := by
  ext x
  simp only [move_apply,neg_zero,act_zero]

theorem move_herm (h : Herm B) (a : RealVec4) : Herm (move T a B) := by
  intro x y
  rw [move_apply,act_dual,h _ _,move_apply,act_dual,neg_neg]

theorem move_norm (a : RealVec4) : ‖move T a B‖ ≤ ‖B‖ := by
  apply ContinuousLinearMap.opNorm_le_bound _ (norm_nonneg _)
  intro x
  rw [move_apply,act_iso]
  simpa only [act_iso] using B.le_opNorm (act T (-a) x)

def ray (s : ℝ) := act T (s • d)

theorem ray_cont (x : H) : Continuous fun s => ray T d s x := by
  have h : Continuous fun s : ℝ => pureTranslation (s • d) :=
    ((continuous_id.smul continuous_const).prodMk continuous_const).subtype_mk _
  exact (T.rep_continuous x).comp h

theorem along_cont (x : H) : Continuous fun t : ℝ => move T (t • d) B x := by
  have g : Continuous fun t : ℝ => B (act T (-(t • d)) x) := by
    simp_rw [← neg_smul]
    exact B.continuous.comp ((ray_cont T d x).comp continuous_neg)
  rw [continuous_iff_continuousAt]
  intro s
  let y := fun t : ℝ => B (act T (-(t • d)) x)
  rw [Metric.continuousAt_iff]
  intro ε hp
  have c := ((show Continuous y from g).tendsto s).dist (tendsto_const_nhds (x := y s))
  have e := ((ray_cont T d (y s)).tendsto s).dist
    (tendsto_const_nhds (x := ray T d s (y s)))
  have u := c.add e
  simp only [dist_self,add_zero] at u
  obtain ⟨δ,hδ,a⟩ := Metric.eventually_nhds_iff.mp (u.eventually (gt_mem_nhds hp))
  refine ⟨δ,hδ,fun {t} ht => ?_⟩
  have z := dist_triangle (ray T d t (y t)) (ray T d t (y s)) (ray T d s (y s))
  have b : dist (ray T d t (y t)) (ray T d t (y s)) = dist (y t) (y s) :=
    (T.rep (pureTranslation (t • d))).dist_map _ _
  rw [b] at z
  exact z.trans_lt (a ht)

open intervalIntegral

theorem line_bound (x : H) (a b : ℝ) :
    ‖∫ t in a..b, move T (t • d) B x‖ ≤ ‖B‖ * ‖x‖ * |b-a| :=
  norm_integral_le_of_norm_le_const fun t _ =>
    ((move T (t • d) B).le_opNorm x).trans
      (mul_le_mul_of_nonneg_right (move_norm T B _) (norm_nonneg _))

def line : Op H :=
  LinearMap.mkContinuous
    (⟨⟨fun x => ∫ t in (0:ℝ)..1, move T (t • d) B x, by
       intro x y
       simp only [map_add]
       exact integral_add ((along_cont T d B x).intervalIntegrable _ _)
         ((along_cont T d B y).intervalIntegrable _ _)⟩,by
       intro z x
       simp only [map_smul, RingHom.id_apply]
       exact intervalIntegral.integral_smul _ _⟩ : H →ₗ[ℂ] H)
    ‖B‖ (fun x => by simpa using line_bound T d B x 0 1)

theorem line_apply (x : H) : line T d B x = ∫ t in (0:ℝ)..1, move T (t • d) B x := rfl

theorem line_norm : ‖line T d B‖ ≤ ‖B‖ := by
  apply ContinuousLinearMap.opNorm_le_bound _ (norm_nonneg _)
  intro x
  rw [line_apply]
  simpa using line_bound T d B x 0 1

#print axioms act_dual
#print axioms move_herm
#print axioms along_cont
#print axioms line_norm
end StressCharge.Preparation
