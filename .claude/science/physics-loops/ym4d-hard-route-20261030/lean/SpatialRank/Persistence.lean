import Power

/-! A commuting symmetric injection cannot move a vector into
the closed subspace of vectors with bounded spatial powers. -/

open Filter Module
open scoped Topology InnerProductSpace ComplexConjugate

namespace SpatialRank
noncomputable section

theorem increments {f : ℕ → ℝ} (h : ∀ n, 2 * f (n+1) ≤ f n + f (n+2)) :
    Monotone (fun n => f (n+1) - f n) := by
  apply monotone_nat_of_le_succ
  intro n
  change f (n+1) - f n ≤ f (n+2) - f (n+1)
  linarith only [h n]

theorem bounded_drop {f : ℕ → ℝ} (h : ∀ n, 2 * f (n+1) ≤ f n + f (n+2))
    {c : ℝ} (hc : ∀ n, f n ≤ c) (n : ℕ) : f (n+1) ≤ f n := by
  by_contra! hn
  obtain ⟨k,hk⟩ := exists_nat_gt ((c - f n) / (f (n+1) - f n))
  have hl (j : ℕ) : f n + j * (f (n+1) - f n) ≤ f (n+j) := by
    induction j with
    | zero => simp
    | succ j ih =>
      have hm : f (n+1) - f n ≤ f (n+j+1) - f (n+j) :=
        increments h (Nat.le_add_right n j)
      rw [Nat.cast_succ,← Nat.add_assoc n j 1]
      linarith only [ih,hm]
  linarith only [hl k,hc (n+k),(div_lt_iff₀ (sub_pos.mpr hn)).mp hk]

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]

def bounded (B : E →L[ℂ] E) : Submodule ℂ E where
  carrier := {x | ∃ c : ℝ, ∀ n : ℕ, ‖(B^n) x‖ ≤ c}
  zero_mem' := ⟨0,by simp⟩
  add_mem' := by
    rintro x y ⟨c,hc⟩ ⟨d,hd⟩
    exact ⟨c+d,fun n => by rw [map_add]; exact (norm_add_le _ _).trans (add_le_add (hc n) (hd n))⟩
  smul_mem' := by
    rintro a x ⟨c,hc⟩
    exact ⟨‖a‖*c,fun n => by rw [map_smul,norm_smul]; gcongr; exact hc n⟩

variable {B : E →L[ℂ] E}

def ConvexNorm (B : E →L[ℂ] E) :=
  ∀ x, 2 * ‖B x‖^2 ≤ ‖x‖^2 + ‖B (B x)‖^2

theorem orbit_convex (h : ConvexNorm B) (x : E) (n : ℕ) :
    2 * ‖(B^(n+1)) x‖^2 ≤ ‖(B^n) x‖^2 + ‖(B^(n+2)) x‖^2 := by
  rw [pow_succ' B (n+1),pow_succ' B n,mul_apply_eq_comp,mul_apply_eq_comp]
  exact h _

theorem bounded_iff (h : ConvexNorm B) (x : E) :
    x ∈ bounded B ↔ ∀ n : ℕ, ‖(B^n) x‖ ≤ ‖x‖ := by
  constructor
  · rintro ⟨c,hc⟩
    have hd := bounded_drop (f := fun n : ℕ => ‖(B^n) x‖^2)
      (orbit_convex h x) (c := c^2) (fun n => pow_le_pow_left₀ (norm_nonneg _) (hc n) 2)
    intro n
    induction n with
    | zero => simp
    | succ n ih =>
      exact ((sq_le_sq₀ (norm_nonneg _) (norm_nonneg _)).mp (hd n)).trans ih
  · exact fun hx => ⟨_,hx⟩

theorem bounded_closed (h : ConvexNorm B) : IsClosed (bounded B : Set E) := by
  have he : (bounded B : Set E) = ⋂ n : ℕ, {x : E | ‖(B^n) x‖ ≤ ‖x‖} := by
    ext x
    rw [Set.mem_iInter]
    exact bounded_iff h x
  rw [he]
  exact isClosed_iInter (fun n => isClosed_le (by fun_prop) (by fun_prop))

theorem bounded_forward {T : E →L[ℂ] E} (hc : Commute B T) (ht : ∀ v, ‖T v‖ ≤ ‖v‖)
    {x : E} (hx : x ∈ bounded B) : T x ∈ bounded B := by
  obtain ⟨c,hc'⟩ := hx
  refine ⟨c,fun n => ?_⟩
  rw [← mul_apply_eq_comp,(hc.pow_left n).eq,mul_apply_eq_comp]
  exact (ht _).trans (hc' n)

theorem bounded_backward [CompleteSpace E] {T : E →L[ℂ] E}
    (h : ConvexNorm B) (hc : Commute B T) (ht : ∀ v, ‖T v‖ ≤ ‖v‖)
    (hs : ∀ v w, ⟪T v,w⟫_ℂ = ⟪v,T w⟫_ℂ) (hi : ∀ v, v ≠ 0 → T v ≠ 0)
    {x : E} (hx : T x ∈ bounded B) : x ∈ bounded B := by
  have : IsClosed (bounded B : Set E) := bounded_closed h
  have : CompleteSpace (bounded B) := IsClosed.completeSpace_coe
  obtain ⟨y,hy,z,hz,hxz⟩ := Submodule.exists_add_mem_mem_orthogonal (K := bounded B) x
  rw [hxz,map_add] at hx
  have hu := (bounded B).sub_mem hx (bounded_forward hc ht hy)
  rw [add_sub_cancel_left] at hu
  have ho : T z ∈ (bounded B)ᗮ := by
    apply (Submodule.mem_orthogonal _ _).mpr
    intro v hv
    rw [← hs]
    exact (Submodule.mem_orthogonal _ _).mp hz _ (bounded_forward hc ht hv)
  have he : T z = 0 := (inner_self_eq_zero (𝕜 := ℂ)).mp
    ((Submodule.mem_orthogonal _ _).mp ho _ hu)
  have hh : z = 0 := Classical.byContradiction fun hn => hi z hn he
  rwa [hxz,hh,add_zero]

theorem grows [CompleteSpace E] {T : E →L[ℂ] E}
    (h : ConvexNorm B) (hc : Commute B T) (ht : ∀ v, ‖T v‖ ≤ ‖v‖)
    (hs : ∀ v w, ⟪T v,w⟫_ℂ = ⟪v,T w⟫_ℂ) (hi : ∀ v, v ≠ 0 → T v ≠ 0)
    {x : E} (hx : ‖x‖^2 < ‖B x‖^2) :
    ∃ n : ℕ, ‖(B^n) (T x)‖^2 < ‖(B^(n+1)) (T x)‖^2 := by
  by_contra! hf
  have hb : T x ∈ bounded B := by
    refine ⟨‖T x‖,fun n => ?_⟩
    induction n with
    | zero => simp
    | succ n ih => exact ((sq_le_sq₀ (norm_nonneg _) (norm_nonneg _)).mp (hf n)).trans ih
  have he := (bounded_iff h x).mp (bounded_backward h hc ht hs hi hb) 1
  rw [pow_one] at he
  exact hx.not_ge (pow_le_pow_left₀ (norm_nonneg _) he 2)

theorem uniform_growth {X : Type*} [TopologicalSpace X] [CompactSpace X]
    (f : X → ℕ → ℝ) (hc : ∀ n, Continuous fun x => f x n)
    (hv : ∀ x n, 2*f x (n+1) ≤ f x n + f x (n+2))
    (h : ∀ x, ∃ n, f x n < f x (n+1)) :
    ∀ᶠ n in atTop, ∀ x, f x n < f x (n+1) := by
  let U (n) := {x | f x n < f x (n+1)}
  obtain ⟨s,hs⟩ := isCompact_univ.elim_finite_subcover U
    (fun n => isOpen_lt (hc n) (hc _)) (fun x _ => Set.mem_iUnion.mpr (h x))
  filter_upwards [eventually_ge_atTop (s.sup id)] with n hn
  intro x
  obtain ⟨m,hm,hx⟩ := Set.mem_iUnion₂.mp (hs (Set.mem_univ x))
  have hmn : m ≤ n := (Finset.le_sup (f := id) hm).trans hn
  exact sub_pos.mp ((sub_pos.mpr (show f x m < f x (m+1) from hx)).trans_le
    (increments (hv x) hmn))

#print axioms increments
#print axioms bounded_drop
#print axioms orbit_convex
#print axioms bounded_iff
#print axioms bounded_closed
#print axioms bounded_forward
#print axioms bounded_backward
#print axioms grows
#print axioms uniform_growth
end
end SpatialRank
