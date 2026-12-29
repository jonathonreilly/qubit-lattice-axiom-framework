import Time

/-! An upper estimate at late ages need only apply when the ratio
has already reached the putative threshold. -/

open Filter TorusRedraw.Transfer Excitation
open scoped NNReal InnerProductSpace
namespace Momentum
noncomputable section

theorem sparse_ratio {a : ℕ → ℝ} {r : ℝ} (hr : 0 < r) (hc : Curvature a r)
    (h : ∃ B : ℝ, ∃ᶠ k in atTop, r * a k ≤ a (k+1) → a k ≤ r^k * B) :
    ∀ i, a (i+1) ≤ r * a i := by
  obtain ⟨B,hB⟩ := h
  let b : ℕ → ℝ := fun k => a k / r^k
  have d (k : ℕ) : 2 * b (k+1) ≤ b (k+2) + b k := by
    dsimp [b]
    rw [pow_succ, pow_succ, pow_succ]
    field_simp
    nlinarith only [hc k]
  have comp (k : ℕ) : b k ≤ b (k+1) ↔ r * a k ≤ a (k+1) := by
    dsimp [b]
    rw [pow_succ]
    field_simp
  intro i
  by_contra! hi
  have ha : b i < b (i+1) := by
    dsimp [b]
    rw [pow_succ]
    field_simp
    linarith
  let δ := b (i+1) - b i
  have hp : 0 < δ := sub_pos.mpr ha
  have slope (k : ℕ) (hk : i ≤ k) : δ ≤ b (k+1) - b k := by
    induction k, hk using Nat.le_induction with
    | base => exact le_rfl
    | succ k _ ih => linarith only [ih,d k]
  have grow (k : ℕ) (hk : i ≤ k) : b i + ((k:ℝ) - i) * δ ≤ b k := by
    induction k, hk using Nat.le_induction with
    | base => simp
    | succ k hk ih =>
      rw [Nat.cast_succ]
      linarith only [ih,slope k hk]
  obtain ⟨n,hn⟩ := exists_nat_gt ((B - b i) / δ + i)
  obtain ⟨k,hk,hki,hkn⟩ :=
    (hB.and_eventually ((eventually_ge_atTop i).and (eventually_ge_atTop n))).exists
  have ht : (B - b i) / δ < (k:ℝ) - i :=
    lt_sub_iff_add_lt.mpr (hn.trans_le (by exact_mod_cast hkn))
  have hle : b k ≤ B := (div_le_iff₀ (pow_pos hr _)).mpr
    (by rw [mul_comm];exact hk ((comp k).mp (by linarith only [slope k hki,hp])))
  linarith only [hle,grow k hki,(div_lt_iff₀ hp).mp ht]

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    {T : ℝ≥0 → E →L[ℂ] E} {Ω : E} {r : ℝ} {x y : E}

def BoundedOrbit (T : ℝ≥0 → E →L[ℂ] E) (r : ℝ) (x : E) : Prop :=
  ∃ B : ℝ, ∀ k : ℕ, orbit T x k ≤ r^k * B

theorem of_ratio (hr : 0 < r) (h : ∀ k, orbit T x (k+1) ≤ r * orbit T x k) :
    BoundedOrbit T r x := by
  refine ⟨orbit T x 0,fun k => ?_⟩
  induction k with
  | zero => simp
  | succ k ih =>
    rw [pow_succ',mul_assoc]
    exact (h k).trans (mul_le_mul_of_nonneg_left ih hr.le)

theorem orbit_add (hx : BoundedOrbit T r x) (hy : BoundedOrbit T r y) :
    BoundedOrbit T r (x+y) := by
  obtain ⟨B,hB⟩ := hx
  obtain ⟨C,hC⟩ := hy
  refine ⟨2*(B+C),fun k => ?_⟩
  have h := hB k
  have h' := hC k
  unfold orbit at h h' ⊢
  rw [map_add]
  apply (pow_le_pow_left₀ (norm_nonneg _) (norm_add_le _ _) 2).trans
  linarith only [h,h',sq_nonneg (‖T k x‖ - ‖T k y‖)]

theorem orbit_scale (hx : BoundedOrbit T r x) (c : ℂ) : BoundedOrbit T r (c • x) := by
  obtain ⟨B,hB⟩ := hx
  refine ⟨‖c‖^2 * B,fun k => ?_⟩
  rw [orbit,map_smul,norm_smul,mul_pow,mul_left_comm (r^k)]
  exact mul_le_mul_of_nonneg_left (hB k) (sq_nonneg _)

theorem initial (d : Dynamics T Ω) (hr : 0 < r) (hx : BoundedOrbit T r x) :
    ‖T 1 x‖^2 ≤ r * ‖x‖^2 := by
  obtain ⟨B,hB⟩ := hx
  have h := sparse_ratio hr (curved d x r)
    ⟨B,(Eventually.of_forall fun k _ => hB k).frequently⟩ 0
  simpa only [orbit,zero_add,Nat.cast_zero,Nat.cast_one,d.zero] using h

#print axioms sparse_ratio
#print axioms of_ratio
#print axioms orbit_add
#print axioms orbit_scale
#print axioms initial
end
end Momentum
