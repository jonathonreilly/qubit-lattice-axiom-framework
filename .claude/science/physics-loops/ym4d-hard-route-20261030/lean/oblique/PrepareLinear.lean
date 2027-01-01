import PrepareMajorize

/-! An identity before averaging. At fixed resolution, scalar
limits against linear tests of the three columns survive every
choice of averages. -/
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

def ShortDistance.cut (v : ℝ) (m : ℕ) (i : Fin 3) := truncate E (S.op i m) v

variable {S}

theorem ShortDistance.Averaged.linear (k : S.Averaged F) (hv : 0 < v)
    (f : (Fin 3 → Op H) → ℂ) (cont : Continuous f)
    (lin : ∀ a b, f (bisect a b) = bisect (f a) (f b)) {z : ℂ}
    (t : Tendsto (fun m => f (S.cut v m)) atTop (𝓝 z)) : f (F.field v) = z := by
  obtain ⟨y,h,l⟩ := k
  let g (a : Fin 3 → Op H) := f (fun i => truncate E (a i) v)
  have u (a b) : g (bisect a b) = bisect (g a) (g b) := by
    unfold g
    rw [← lin]
    exact congrArg f (funext fun i => truncate_mid (a i) (b i) E v)
  have p : Tendsto (fun n => g (y n)) atTop (𝓝 (f (F.field v))) :=
    (cont.tendsto _).comp (tendsto_pi_nhds.mpr (fun i => l i v hv) :
      Tendsto (fun n i => truncate E (y n i) v) atTop (𝓝 (F.field v)))
  apply tendsto_nhds_unique p
  apply Metric.tendsto_nhds.mpr
  intro ε he
  obtain ⟨m,e⟩ := eventually_atTop.1 (Metric.tendsto_nhds.mp t (ε/2) (half_pos he))
  filter_upwards [eventually_ge_atTop m] with n hn
  have r : ∀ a ∈ tailPool (fun l i => S.op i l) m, ‖g a - z‖ ≤ ε/2 := by
    intro a ha
    change Pool _ _ at ha
    induction ha with
    | take b =>
      obtain ⟨l,q,rfl⟩ := b
      have d := e l q
      rw [dist_eq_norm] at d
      exact d.le
    | @pair a b _ _ x y =>
      rw [u,show bisect (g a) (g b) - z = bisect (g a - z) (g b - z) by
        simp only [bisect,smul_eq_mul]; ring]
      exact bisect_bound x y
  rw [dist_eq_norm]
  exact (r _ (tailPool.nest _ hn (h n))).trans_lt (half_lt_self he)

structure Sample where
  size : ℕ
  idx : Fin size → Fin 3
  coeff : Fin size → ℂ
  place : Fin size → RealVec4
  step : Fin size → ℝ

def Sample.read (G : Sample) (T : HermitianScalarTheory H) (x : H) (A : Fin 3 → Op H) :=
  ∑ l, G.coeff l * ⟪x,move T (G.place l) (A (G.idx l))
    (act T (Wightman.space (G.step l)) x)⟫_ℂ

theorem Sample.cont (G : Sample) (T : HermitianScalarTheory H) (x : H) :
    Continuous (G.read T x) := by
  unfold read move
  fun_prop

theorem Sample.mid (G : Sample) (T : HermitianScalarTheory H) (x : H) (a b : Fin 3 → Op H) :
    G.read T x (bisect a b) = bisect (G.read T x a) (G.read T x b) := by
  simp only [read,bisect,Pi.smul_apply,Pi.add_apply,move_apply,smul_apply,add_apply,
    map_smul,map_add,inner_smul_right,inner_add_right,smul_eq_mul,← Finset.sum_add_distrib,
    Finset.mul_sum]
  exact Finset.sum_congr rfl fun i _ => by ring

#print axioms ShortDistance.Averaged.linear
#print axioms Sample.cont
#print axioms Sample.mid
end StressCharge.Preparation
