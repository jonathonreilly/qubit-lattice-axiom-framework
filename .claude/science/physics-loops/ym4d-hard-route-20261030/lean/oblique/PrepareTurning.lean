import PrepareTorqueMap
import PrepareLinear

/-! Rotation tested directly on the approximating family. Use two
approximation indices in the quadratic expression. No exchange of
the three limits and no estimate uniform in the middle energy. -/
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

def ShortDistance.Observe (v : ℝ) (f : Triple H → ℂ) (z : ℂ) :=
  Tendsto (fun m => f (S.cut v m)) atTop (𝓝 z)

def ShortDistance.Twice (v : ℝ) (L : Triple H →L[ℂ] Op H)
    (d : Fin 3) (x y : H) (z : ℂ) :=
  ∃ w : ℕ → ℂ, (∀ m, S.Observe v (testPair L d x y (S.cut v m)) (w m)) ∧
    Tendsto w atTop (𝓝 z)

def ShortDistance.Turn (C : ℝ) :=
  ∀ r : ℝ, ∀ hr : 0 < r, ∀ e : Fin 3, ∃ (M : Mixer E) (d : Fin 3),
    ‖M.op‖ ≤ C*r^5 ∧ ∀ b : ℝ, 0 < b → ∀ x y : H, ∃ (z : ℂ) (g : ℝ → ℂ),
      S.Observe b (fun a => ⟪x,a e y⟫_ℂ) z ∧
      (∀ v, 0 < v → S.Twice v ((jetMap T hr (order D)).comp M.op)
        d (E (low b) x) (E (low b) y) (g v)) ∧ Tendsto g atTop (𝓝 z)

variable {S}

theorem ShortDistance.Averaged.entry (k : S.Averaged F) (hv : 0 < v)
    (d : Fin 3) (x y : H) {z : ℂ}
    (p : S.Observe v (fun a => ⟪x,a d y⟫_ℂ) z) : ⟪x,F.field v d y⟫_ℂ = z := by
  apply k.linear hv (fun a => ⟪x,a d y⟫_ℂ) (by fun_prop) _ p
  intro a b
  simp only [bisect,Pi.smul_apply,Pi.add_apply,smul_apply,add_apply,inner_smul_right,
    inner_add_right,smul_eq_mul]

theorem ShortDistance.Averaged.twice (k : S.Averaged F) (hv : 0 < v)
    {L : Triple H →L[ℂ] Op H} {d : Fin 3} {x y : H} {z : ℂ}
    (p : S.Twice v L d x y z) : testPair L d x y (F.field v) (F.field v) = z := by
  obtain ⟨w,g,l⟩ := p
  have a := test_first L d x y (F.field v)
  apply k.linear hv _ a.1 a.2
  apply l.congr'
  filter_upwards with n
  have h := test_second L d x y (S.cut v n)
  exact (k.linear hv _ h.1 h.2 (g n)).symm

def Turns (T : HermitianScalarTheory H) (F : Corners E) (D : ℕ) (C : ℝ) :=
  ∀ r : ℝ, 0 < r → ∀ e : Fin 3, ∃ (M : Mixer E) (d : Fin 3),
    ‖M.op‖ ≤ C*r^5 ∧ ∀ b : ℝ, 0 < b → ∀ x y : H,
    Tendsto (bracket T (M.layer F) (component F d) b r (order D) x y)
      atTop (𝓝 ⟪x,F.field b e y⟫_ℂ)

theorem jetMap_apply (T : HermitianScalarTheory H) (hr : 0 < r) (k : ℕ) (a : Op H) :
    jetMap T hr k a = jet T r a k 0 := rfl

theorem test_is_bracket (T : HermitianScalarTheory H) (M : Mixer E) (F : Corners E)
    (d : Fin 3) (hr : 0 < r) (b : ℝ) (k : ℕ) (x y : H) (v : ℝ) :
    bracket T (M.layer F) (component F d) b r k x y v =
      testPair ((jetMap T hr k).comp M.op) d (E (low b) x) (E (low b) y)
        (F.field v) (F.field v) := by
  simp only [testPair,ContinuousLinearMap.comp_apply,jetMap_apply,bracket,pair,Mixer.layer,component]

theorem ShortDistance.Averaged.turns (k : S.Averaged F) {C : ℝ} (a : S.Turn C) : Turns T F D C := by
  intro r hr e
  obtain ⟨M,d,p,g⟩ := a r hr e
  refine ⟨M,d,p,fun b hb x y => ?_⟩
  obtain ⟨z,f,u,h,l⟩ := g b hb x y
  rw [k.entry hb e x y u]
  apply l.congr'
  filter_upwards [eventually_gt_atTop (0:ℝ)] with v hv
  rw [test_is_bracket T M F d hr]
  exact (k.twice hv (h v hv)).symm

#print axioms ShortDistance.Averaged.entry
#print axioms ShortDistance.Averaged.twice
#print axioms ShortDistance.Averaged.turns
end StressCharge.Preparation
