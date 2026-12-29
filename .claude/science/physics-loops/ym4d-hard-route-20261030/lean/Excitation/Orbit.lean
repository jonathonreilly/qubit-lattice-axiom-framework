import Spectrum
import Disintegrate

/-! Second differences give the squared orbit of (1 - T(2)) v. -/

open TorusRedraw.Transfer
open scoped NNReal Topology InnerProductSpace

namespace Excitation
noncomputable section

def diff (a : ℕ → ℝ) (k : ℕ) := a k - 2 * a (k+1) + a (k+2)

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    {Ω : E} {T : ℝ≥0 → E →L[ℂ] E}

def move (T : ℝ≥0 → E →L[ℂ] E) : E →L[ℂ] E :=
  ContinuousLinearMap.id ℂ E - T (1+1)

def orbit (T : ℝ≥0 → E →L[ℂ] E) (v : E) (k : ℕ) := ‖T k v‖^2

theorem advance (d : Dynamics T Ω) (v : E) (k : ℕ) :
    T ((k+1:ℕ) : ℝ≥0) v = T 1 (T k v) := by
  rw [Nat.cast_succ, add_comm, d.add]

theorem orbit_diff (d : Dynamics T Ω) (v : E) (k : ℕ) :
    diff (orbit T v) k = orbit T (move T v) k := by
  have eq : T k (move T v) = T k v - T 1 (T 1 (T k v)) := by
    change T k (v - T (1+1) v) = _
    rw [map_sub, ← d.add, add_comm (k : ℝ≥0), d.add (1+1), d.add 1 1]
  unfold diff orbit
  rw [eq, norm_sub_sq (𝕜 := ℂ), ← d.symm, inner_self_eq_norm_sq (𝕜 := ℂ),
    advance d v (k+1), advance d v k]

theorem curved (d : Dynamics T Ω) (v : E) (r : ℝ) : Curvature (orbit T v) r := by
  intro k
  let x := T k v
  have h := sq_nonneg ‖(r:ℂ) • x - T 1 (T 1 x)‖
  rw [norm_sub_sq (𝕜 := ℂ), norm_smul, mul_pow, Complex.norm_real, Real.norm_eq_abs,
    sq_abs, inner_smul_left, Complex.conj_ofReal, ← d.symm,
    inner_self_eq_norm_sq_to_K] at h
  change 0 ≤ r^2 * ‖x‖^2 - 2 * ((r:ℂ) * (‖T 1 x‖:ℂ)^2).re + ‖T 1 (T 1 x)‖^2 at h
  rw [← Complex.ofReal_pow, ← Complex.ofReal_mul, Complex.ofReal_re] at h
  unfold orbit
  rw [advance d v (k+1), advance d v k]
  dsimp [x] at h
  linarith

def Simple (T : ℝ≥0 → E →L[ℂ] E) (Ω : E) : Prop :=
  ∀ x, (∀ t, T t x = x) → ∃ c : ℂ, x = c • Ω

theorem range_full [CompleteSpace E] (d : Dynamics T Ω) (hs : Simple T Ω)
    {v : E} (hv : ⟪Ω,v⟫_ℂ = 0) :
    v ∈ (LinearMap.range (move T).toLinearMap).topologicalClosure := by
  rw [← Submodule.orthogonal_orthogonal_eq_closure]
  apply (Submodule.mem_orthogonal _ _).mpr
  intro x hx
  have hz : ⟪move T x,x⟫_ℂ = 0 := ((Submodule.mem_orthogonal _ _).mp hx) _ ⟨x,rfl⟩
  change ⟪x - T (1+1) x,x⟫_ℂ = 0 at hz
  rw [inner_sub_left, d.add, d.symm, inner_self_eq_norm_sq_to_K,
    inner_self_eq_norm_sq_to_K] at hz
  have hnorm : ‖T 1 x‖ = ‖x‖ := by
    have heq : ‖x‖^2 = ‖T 1 x‖^2 := by exact_mod_cast (sub_eq_zero.mp hz)
    nlinarith [norm_nonneg x, norm_nonneg (T 1 x)]
  obtain ⟨c,rfl⟩ := hs x (fixed_of_equal d hnorm)
  rw [inner_smul_left, hv, mul_zero]

theorem from_moved [CompleteSpace E] (d : Dynamics T Ω) (hs : Simple T Ω)
    {ι : Type*} {A : ι → E} (hd : DenseRange A) {m : ℝ} (hm : 0 < m)
    (hb : ∀ i, orbit T (move T (A i)) 1 ≤ Real.exp (-m)^2 * orbit T (move T (A i)) 0) :
    Gap T Ω m := by
  have hstep (y : E) : ‖T 1 (move T y)‖ ≤ Real.exp (-m) * ‖move T y‖ := by
    apply hd.induction_on (p := fun x => ‖T 1 (move T x)‖ ≤ Real.exp (-m) * ‖move T x‖) y
    · exact isClosed_le (by fun_prop) (by fun_prop)
    intro i
    apply (sq_le_sq₀ (norm_nonneg _) (by positivity)).mp
    simpa only [mul_pow, orbit, Nat.cast_one, Nat.cast_zero, d.zero] using hb i
  apply allTimes d hm
  intro v hv
  have hmem := range_full d hs hv
  change v ∈ closure (↑(LinearMap.range (move T).toLinearMap) : Set E) at hmem
  refine (closure_minimal (t := {x | ‖T 1 x‖ ≤ Real.exp (-m) * ‖x‖}) ?_
    (isClosed_le (by fun_prop) (by fun_prop))) hmem
  rintro _ ⟨y,rfl⟩
  exact hstep y

#print axioms advance
#print axioms orbit_diff
#print axioms curved
#print axioms range_full
#print axioms from_moved

end
end Excitation
