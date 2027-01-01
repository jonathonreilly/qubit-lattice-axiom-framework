import PreparePrice

/-! Estimate a difference uniformly in both approximation indices.
Below a fixed threshold use its vacuum column. Above it, one extra
power absorbs both of the individual estimates. -/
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

variable {N : VacuumNet T} (S : LocalFamily N E D)

omit [CompleteSpace H] in
theorem truncate_sub (E : FourBorelSet → BddOp H) (A B : Op H) (v : ℝ) :
    truncate E (A-B) v = truncate E A v - truncate E B v := by
  rw [truncate,mul_sub,sub_mul]
  rfl

theorem LocalFamily.difference (i : Fin 3) (n m : ℕ) (v : ℝ) (hv : 0 < v) :
    ‖truncate E (S.op i n - S.op i m) v‖ ≤ 2*S.majorant * weight D 0 v := by
  rw [truncate_sub]
  exact (norm_sub_le _ _).trans ((add_le_add (S.bound i n _ hv)
    (S.bound i m _ hv)).trans_eq (by ring))

theorem VacuumNet.enlarge {r s : ℝ} (N : VacuumNet T) (hr : 0 < r) (h : r ≤ s)
    (b : B ∈ N.ball r) : B ∈ N.ball s := by
  simpa only [move_zero] using N.extend _ _ hr 0 (fun j => by simpa using h) _ b

include hE in
theorem pair_estimate (unique : T.UniqueVacuum) :
    ∃ C : ℝ, 0 < C ∧ ∀ (s V : ℝ), 0 < s → 0 ≤ V → 2*S.majorant ≤ V*s →
      ∀ (i : Fin 3) (n m : ℕ),
      S.op i n ∈ N.ball (1/(2*s)) → S.op i m ∈ N.ball (1/(2*s)) →
      ‖E (low s) ((S.op i n - S.op i m) T.vacuum)‖ ≤ V →
      ∀ v, 0 < v → ‖truncate E (S.op i n - S.op i m) v‖ ≤ C * V * weight (D+1) 0 v := by
  obtain ⟨C,c,h⟩ := lift_corners hE unique (D+1)
  refine ⟨C,c,?_⟩
  intro s V hs hp p i n m a b k
  let A := S.op i n - S.op i m
  have high (v : ℝ) (l : s ≤ v) :
      ‖truncate E A v‖ ≤ V * weight (D+1) 0 v :=
    high_gain hs l hp p (S.difference i n m v (hs.trans_le l))
  apply h V hp A
  · intro v hv
    rcases le_total v s with l|l
    · have o : 1/(2*s) ≤ 1/(2*v) := by gcongr
      exact Or.inl (near_sub N hv (S.herm i n) (S.herm i m)
        (N.enlarge (by positivity) o a) (N.enlarge (by positivity) o b) _)
    exact Or.inr (high _ l)
  intro v hv
  rcases le_total v s with l|l
  · have r : 1 ≤ weight (D+1) 0 v := one_le_pow₀
      (le_add_of_nonneg_right (mul_nonneg (R_pos _).le hv.le))
    rw [← smaller hE l]
    exact (shrink hE _ _).trans (k.trans (le_mul_of_one_le_right hp r))
  · have t := (truncate E A v).le_opNorm T.vacuum
    rw [truncate_apply,vacuum_low hE hv,T.norm_vacuum,mul_one] at t
    exact t.trans (high v l)

#print axioms LocalFamily.difference
#print axioms VacuumNet.enlarge
#print axioms pair_estimate
end StressCharge.Preparation
