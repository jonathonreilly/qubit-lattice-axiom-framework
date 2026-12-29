import Persistence
import Seed

/-! Choose the number of spatial differences after fixing the observation
horizon. The one-step factor is independent of the horizon. -/

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace SpatialRank
noncomputable section

variable {σ : TupleFunctional} {p : IsPosSemidef (reflectionForm σ)}
    {S : CumulantFamily} {A : DecompositionData} {N : ℕ} {Z : PositiveSpan} {d : ℝ}

def op (σ : TupleFunctional) (p : IsPosSemidef (reflectionForm σ)) (N : ℕ) :=
  ContinuousLinearMap.id ℂ (PhysicalSpace σ p) - spaceShift σ p (space N)

theorem op_convex (hr : HasReconstruction σ p) (N : ℕ) : ConvexNorm (op σ p N) := by
  intro x
  let U := spaceShift σ p (space N)
  change 2 * ‖x - U x‖^2 ≤ ‖x‖^2 + ‖(x - U x) - U (x - U x)‖^2
  rw [map_sub]
  exact spatial_convex _ _ _ (shift_norm hr _ _) (shift_norm hr _ _)
    (by rw [← map_sub]; exact shift_norm hr _ _)

theorem apply_op (hr : HasReconstruction σ p) (N : ℕ) (Z : PositiveSpan) (m t : ℕ) :
    Phase.pulse σ p (iter N Z m) (t+1) =
      (op σ p N ^ m) (timeShift σ p t (Phase.pulse σ p Z 1)) := by
  induction m with
  | zero =>
    simp only [pow_zero,one_apply_eq_self,iter,Phase.pulse,← (dynamics hr).add,Nat.cast_add]
  | succ m ih =>
    rw [pulse_iter hr,ih,pow_succ',mul_apply_eq_comp]
    rfl

theorem rising (hr : HasReconstruction σ p) (hd : 0 < d) (hz : Start Z N d σ) (t : ℕ) :
    ∃ m, obs σ (iter N Z m) (t+1) < obs σ (iter N Z (m+1)) (t+1) := by
  let T := timeShift σ p
  let B := op σ p N
  let v := Phase.pulse σ p Z 1
  have h0 : obs σ Z 1 = ‖v‖^2 := readout hr _ _
  have h1 : obs σ (iter N Z 1) 1 = ‖B v‖^2 := by
    rw [readout hr]
    exact congrArg (fun w => ‖w‖^2) (pulse_iter hr N Z 0 1)
  have h : ‖v‖^2 < ‖B v‖^2 := by linarith only [hd,hz.2,h0,h1]
  have hc : Commute B (T t) := by
    show B * T t = T t * B
    ext w
    rw [mul_apply_eq_comp,mul_apply_eq_comp]
    change T t w - spaceShift σ p (space N) (T t w) = T t (w - spaceShift σ p (space N) w)
    rw [map_sub,time_space hr]
  have hdyn := dynamics hr
  obtain ⟨m,hm⟩ := grows (op_convex hr N) hc (hdyn.contraction t) (hdyn.symm t)
    (fun _ hw => survives hdyn hr.2.1.2.2.1 hw t) h
  have he (i : ℕ) : obs σ (iter N Z i) (t+1) = ‖(B^i) (T t v)‖^2 := by
    rw [readout hr]
    exact congrArg (fun w => ‖w‖^2) (apply_op hr N Z i t)
  exact ⟨m,by rw [he,he]; exact hm⟩

theorem strict_step (hr : HasReconstruction σ p) (hc : Momentum.ConeLaw σ p)
    (m t : ℕ) (hg : obs σ (iter N Z m) (t+1) < obs σ (iter N Z (m+1)) (t+1)) :
    Phase.defect σ (1 - 1 / expense N) (iter N Z m) (t+1) < 0 := by
  let w := Phase.pulse σ p (iter N Z m) (t+1)
  let U := spaceShift σ p (space N)
  let T := timeShift σ p
  have he : obs σ (iter N Z m) (t+1) = ‖w‖^2 := readout hr _ _
  have hf : obs σ (iter N Z m) (t+1+1) = ‖T 1 w‖^2 := by
    rw [readout hr,orbit,advance (dynamics hr)]
    rfl
  have h : obs σ (iter N Z (m+1)) (t+1) = ‖w - U w‖^2 := by
    rw [readout hr]
    exact congrArg (fun a => ‖a‖^2) (pulse_iter hr N Z m (t+1))
  have hh : ‖w‖^2 - (⟪w,U w⟫_ℂ).re ≤ Momentum.costAt N * (‖w‖^2 - ‖T 1 w‖^2) :=
    Momentum.spatial_cost hc (a := (N:ℝ)) (abs_of_nonneg (Nat.cast_nonneg N)).le _
  rw [he,h,norm_sub_sq (𝕜 := ℂ),show ‖U w‖ = ‖w‖ from shift_norm hr _ _] at hg
  change ‖w‖^2 < ‖w‖^2 - 2 * (⟪w,U w⟫_ℂ).re + ‖w‖^2 at hg
  rw [Phase.defect,hf,he,sub_neg,sub_mul,one_mul,one_div,inv_mul_eq_div,
    lt_sub_iff_add_lt,add_comm,← lt_sub_iff_add_lt,div_lt_iff₀ (constants N).1,expense]
  linarith only [hg,hh]

theorem early (hs : Rich S) (ha : A.IsCanonical (centredOf S)) (hd : 0 < d)
    (hz : ∀ x, Start Z N d (A.comp x)) (t : ℕ) :
    ∀ᶠ m in atTop, ∀ x,
      Phase.defect (A.comp x) (1 - 1 / expense N) (iter N Z m) (t+1) < 0 := by
  have := ha.compact
  obtain ⟨_,_,hb⟩ := hs.2.2
  obtain ⟨_,_,_,_,_,h⟩ := hb 1 ⟨zero_lt_one,le_rfl⟩
  choose p hr _ using fun x => (h A ha x).reconstruction.conditions.2.2
  let f x m := obs (A.comp x) (iter N Z m) (t+1)
  have hv (x) (m : ℕ) : 2 * f x (m+1) ≤ f x m + f x (m+2) := by
    let v := timeShift (A.comp x) (p x) t (Phase.pulse (A.comp x) (p x) Z 1)
    have he (n) : f x n = ‖(op (A.comp x) (p x) N ^ n) v‖^2 := by
      unfold f
      rw [readout (hr x)]
      exact congrArg (fun w => ‖w‖^2) (apply_op (hr x) N Z n t)
    rw [he,he,he]
    exact orbit_convex (op_convex (hr x) N) _ _
  have hU := uniform_growth f (fun m => (average ha (iter N Z m) (t+1)).1)
    hv (fun x => rising (hr x) hd (hz x) t)
  filter_upwards [hU] with m hm
  intro x
  exact strict_step (hr x) (Momentum.cone (hr x)
    ((h A ha x).reconstruction.energyBound (p x) 0)) m t (hm x)

theorem finite_horizon (hs : Rich S) (ha : A.IsCanonical (centredOf S)) (hd : 0 < d)
    (hz : ∀ x, Start Z N d (A.comp x)) (H : ℕ) :
    ∀ᶠ m in atTop, ∀ t : Fin H, ∀ x,
      Phase.defect (A.comp x) (1 - 1 / expense N) (iter N Z m) (t.val+1) < 0 :=
  eventually_all.mpr fun t => early hs ha hd hz t.val

#print axioms op_convex
#print axioms apply_op
#print axioms rising
#print axioms strict_step
#print axioms early
#print axioms finite_horizon
end
end SpatialRank
