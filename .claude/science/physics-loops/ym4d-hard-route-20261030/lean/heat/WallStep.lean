import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Abel

/-!
One lattice step versus an interval containing m steps. This works in
a varying wall space. Only the scalar norm needs to converge.
-/
noncomputable section
open Finset Filter Topology
namespace WallStep
section
variable {H : Type*} [NormedAddCommGroup H] [NormedSpace ℝ H]

def avg (U : H → H) (m : ℕ) (v : H) : H :=
  (m : ℝ)⁻¹ • ∑ j ∈ range m, U^[j] v

omit [NormedSpace ℝ H] in
theorem iterate (U : H → H) (c : ∀ x y, ‖U x - U y‖ ≤ ‖x - y‖) (j : ℕ) (x y : H) :
    ‖U^[j] x - U^[j] y‖ ≤ ‖x - y‖ := by
  induction j with
  | zero => exact le_rfl
  | succ j ih =>
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply']
    exact (c _ _).trans ih

omit [NormedSpace ℝ H] in
theorem walk (U : H → H) (c : ∀ x y, ‖U x - U y‖ ≤ ‖x - y‖) (j : ℕ) (v : H) :
    ‖U^[j] v - v‖ ≤ (j:ℝ) * ‖U v - v‖ := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [Function.iterate_succ_apply, Nat.cast_add, Nat.cast_one, add_mul, one_mul, add_comm]
    have tri := dist_triangle (U^[j] (U v)) (U^[j] v) v
    simp only [dist_eq_norm] at tri
    exact tri.trans (add_le_add (iterate U c j _ _) ih)

theorem contract (U : H → H) (c : ∀ x y, ‖U x - U y‖ ≤ ‖x - y‖)
    (m : ℕ) (hm : 0 < m) (x y : H) :
    ‖avg U m x - avg U m y‖ ≤ ‖x - y‖ := by
  have mp : (0:ℝ) < m := by exact_mod_cast hm
  unfold avg
  rw [← smul_sub, ← sum_sub_distrib, norm_smul, Real.norm_eq_abs, abs_of_pos (by positivity)]
  apply (inv_mul_le_iff₀ mp).mpr
  refine (norm_sum_le _ _).trans ?_
  simpa using sum_le_sum (s := range m) (fun j _ => iterate U c j x y)

theorem replace (U : H → H) (c : ∀ x y, ‖U x - U y‖ ≤ ‖x - y‖)
    (m n : ℕ) (hm : 0 < m) (v : H) :
    ‖(avg U m)^[n] v - v‖ ≤ (n:ℝ)*m * ‖U v - v‖ := by
  refine (walk _ (contract U c m hm) n v).trans ?_
  rw [mul_assoc]
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  have mp : (0:ℝ) < m := by exact_mod_cast hm
  have id : (m:ℝ)⁻¹ • (∑ _ ∈ range m, v) = v := by
    rw [sum_const, card_range, ← Nat.cast_smul_eq_nsmul ℝ, inv_smul_smul₀ mp.ne']
  conv_lhs => arg 1; rhs; rw [← id]
  unfold avg
  rw [← smul_sub, ← sum_sub_distrib, norm_smul, Real.norm_eq_abs, abs_of_pos (by positivity)]
  apply (inv_mul_le_iff₀ mp).mpr
  refine (norm_sum_le _ _).trans ?_
  have h : ∀ j ∈ range m, ‖U^[j] v - v‖ ≤ (m:ℝ) * ‖U v - v‖ := by
    intro j hj
    exact (walk U c j v).trans (mul_le_mul_of_nonneg_right
      (by exact_mod_cast (mem_range.mp hj).le) (norm_nonneg _))
  simpa using sum_le_sum h

/-- The first-order average is exactly the coarse difference quotient. -/
theorem telescope (U : H →ₗ[ℝ] H) (m : ℕ) (v : H) (a : ℝ) :
    avg U m (a⁻¹ • (U v - v)) = ((m:ℝ)*a)⁻¹ • (U^[m] v - v) := by
  have step (j : ℕ) : (U : H → H)^[j] (a⁻¹ • (U v - v)) =
      a⁻¹ • ((U : H → H)^[j+1] v - (U : H → H)^[j] v) := by
    induction j with
    | zero => rfl
    | succ j ih =>
      rw [Function.iterate_succ_apply', ih, map_smul, map_sub]
      rw [Function.iterate_succ_apply' _ (j+1), Function.iterate_succ_apply' _ j]
  unfold avg
  simp_rw [step]
  rw [← smul_sum, sum_range_sub (fun j => (U : H → H)^[j] v),
    Function.iterate_zero_apply, smul_smul, mul_inv]

omit [NormedSpace ℝ H] in
theorem curl (x y x' y' : H) (b c : ℝ)
    (hx : ‖x'-x‖ ≤ b) (hy : ‖y'-y‖ ≤ c) :
    |‖x'-y'‖ - ‖x-y‖| ≤ b+c := by
  refine (abs_norm_sub_norm_le _ _).trans ?_
  rw [show x'-y'-(x-y) = x'-x-(y'-y) by abel]
  exact (norm_sub_le _ _).trans (add_le_add hx hy)
end

/-- l can be a single refinement filter or the ordered volume and mesh filter.
The error allowance C*r is only needed eventually for each fixed r. -/
theorem recover {ι : Type*} {l : Filter ι} (fine : ι → ℝ) (block : ℝ → ι → ℝ)
    (limit : ℝ → ℝ) (target C : ℝ)
    (small : Tendsto limit (𝓝[>] 0) (𝓝 target))
    (fixed : ∀ r, 0 < r → Tendsto (block r) l (𝓝 (limit r)))
    (err : ∀ r, 0 < r → ∀ᶠ i in l, |block r i - fine i| ≤ C*r) :
    Tendsto fine l (𝓝 target) := by
  have p : Tendsto (fun r => C*r) (𝓝[>] (0:ℝ)) (𝓝 0) := by
    simpa using (tendsto_const_nhds (x := C)).mul
      (tendsto_id.mono_left (nhdsWithin_le_nhds (a := (0:ℝ)) (s := Set.Ioi 0)))
  refine Metric.tendsto_nhds.mpr ?_
  intro ε he
  have h : 0 < ε/3 := by positivity
  have right : ∀ᶠ r : ℝ in 𝓝[>] 0, 0 < r := self_mem_nhdsWithin
  obtain ⟨r, hr, a, b⟩ := (right.and
    ((Metric.tendsto_nhds.mp small _ h).and (Metric.tendsto_nhds.mp p _ h))).exists
  change 0 < r at hr
  filter_upwards [Metric.tendsto_nhds.mp (fixed r hr) _ h, err r hr] with i hi ri
  simp only [Real.dist_eq, sub_zero, abs_lt] at a b hi ⊢
  obtain ⟨l₁,l₂⟩ := abs_le.mp ri
  constructor <;> linarith

#print axioms replace
#print axioms telescope
#print axioms curl
#print axioms recover
end WallStep
