import Spatial

/-! Average a sum of translates at stride N. Each coefficient
appears in N distinct slots, disjoint from every other block. -/

open scoped InnerProductSpace NNReal CStarAlgebra
open Excitation
namespace Momentum
noncomputable section

def slot (N : ℕ) (p : ℤ × ℤ) := p.1 * N + p.2

theorem slot_strict {N : ℕ} {p q : ℤ × ℤ} (hp : p.2 ∈ line N) (hq : q.2 ∈ line N)
    (h : p.1 < q.1) : slot N p < slot N q := by
  have hf : p.1 + 1 ≤ q.1 := by omega
  have hi := mul_le_mul_of_nonneg_right hf (Int.natCast_nonneg N)
  unfold slot
  linarith only [hi,(Finset.mem_Ico.mp hp).2,(Finset.mem_Ico.mp hq).1]

theorem slot_inj (N : ℕ) (s : Finset ℤ) :
    Set.InjOn (slot N) (↑(s ×ˢ line N) : Set (ℤ × ℤ)) := by
  intro p hp q hq h
  have hp' := (Finset.mem_product.mp hp).2
  have hq' := (Finset.mem_product.mp hq).2
  have he : p.1 = q.1 := by
    rcases lt_trichotomy p.1 q.1 with hlt|he|hgt
    · exact ((slot_strict hp' hq' hlt).ne h).elim
    · exact he
    · exact ((slot_strict hq' hp' hgt).ne h.symm).elim
  unfold slot at h
  rw [he] at h
  exact Prod.ext he (add_left_cancel h)

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]

def stride (N : ℕ) (y : ℤ → E) (s : Finset ℤ) (c : ℤ → ℂ) :=
  combo (fun i => y (i * N)) s c

theorem placed (N : ℕ) (s : Finset ℤ) (c : ℤ → ℂ) :
    ∃ w : ℤ → ℂ, ∀ p ∈ s ×ˢ line N, w (slot N p) = c p.1 := by
  classical
  let P := s ×ˢ line N
  let R := fun k => ∃ p ∈ P, slot N p = k
  refine ⟨fun k => if h : R k then c (Classical.choose h).1 else 0,fun p hp => ?_⟩
  have h : R (slot N p) := ⟨p,hp,rfl⟩
  have he : Classical.choose h = p :=
    slot_inj N s (Classical.choose_spec h).1 hp (Classical.choose_spec h).2
  simp only [dif_pos h,he]

theorem spread {U : ℤ → E →L[ℂ] E} {y : ℤ → E}
    (hy : ∀ i j, U j (y i) = y (i+j))
    {N : ℕ} (s : Finset ℤ) (c w : ℤ → ℂ)
    (hw : ∀ p ∈ s ×ˢ line N, w (slot N p) = c p.1) :
    combo y ((s ×ˢ line N).image (slot N)) w =
      ∑ j ∈ line N, U j (stride N y s c) := by
  unfold combo
  rw [Finset.sum_image (slot_inj N s)]
  trans ∑ p ∈ s ×ˢ line N, c p.1 • y (slot N p)
  · exact Finset.sum_congr rfl fun p hp => by rw [hw p hp]
  rw [Finset.sum_product,Finset.sum_comm]
  simp only [slot,stride,combo,map_sum,map_smul,hy]

theorem spread_energy {N : ℕ} (s : Finset ℤ) (c w : ℤ → ℂ)
    (hw : ∀ p ∈ s ×ˢ line N, w (slot N p) = c p.1) :
    energy ((s ×ˢ line N).image (slot N)) w = N * energy s c := by
  unfold energy
  rw [Finset.sum_image (slot_inj N s)]
  trans ∑ p ∈ s ×ˢ line N, ‖c p.1‖^2
  · exact Finset.sum_congr rfl fun p hp => by rw [hw p hp]
  rw [Finset.sum_product,Finset.sum_comm]
  simp only [Finset.sum_const,count,nsmul_eq_mul]

theorem spread_norm {U : ℤ → E →L[ℂ] E} {y : ℤ → E}
    (hy : ∀ i j, U j (y i) = y (i+j)) {K : ℝ}
    (h : ∀ s c, ‖combo y s c‖^2 ≤ K * energy s c)
    {N : ℕ} (hn : 0 < N) (s : Finset ℤ) (c : ℤ → ℂ) :
    ‖mean U N (stride N y s c)‖^2 ≤ K / N * energy s c := by
  obtain ⟨w,hw⟩ := placed N s c
  have hh := h ((s ×ˢ line N).image (slot N)) w
  rw [spread hy s c w hw,spread_energy s c w hw] at hh
  rw [mean_apply,norm_smul,Complex.norm_real,Real.norm_eq_abs,mul_pow,sq_abs]
  have hn' : 0 < (N:ℝ) := by exact_mod_cast hn
  rw [inv_pow]
  field_simp
  linarith only [hh]

theorem stride_gram (y : ℤ → E) {b d : ℝ} (hb : 0 ≤ b)
    (hd : ∀ i, ‖y i‖^2 = d)
    (h : ∀ i j, i ≠ j → ‖⟪y i,y j⟫_ℂ‖ ≤ b * weight (j-i))
    {N : ℕ} (hn : 0 < N) (s : Finset ℤ) (c : ℤ → ℂ) :
    (d - b * ((N:ℝ)^2)⁻¹ * cost) * energy s c ≤ ‖stride N y s c‖^2 := by
  have hh (i j : ℤ) (hij : i ≠ j) :
      ‖⟪y (i*N),y (j*N)⟫_ℂ‖ ≤ (b * ((N:ℝ)^2)⁻¹) * weight (j-i) := by
    have hn' : (N:ℤ) ≠ 0 := by exact_mod_cast hn.ne'
    apply (h _ _ (fun he => hij (mul_right_cancel₀ hn' he))).trans
    rw [← sub_mul,weight,weight,Int.cast_mul,Int.cast_natCast,mul_pow,mul_inv]
    exact le_of_eq (by ring)
  have hg := gram (fun i : ℤ => y (i*N)) (b := b * ((N:ℝ)^2)⁻¹)
    (by positivity) (fun _ => hd _) hh s c
  unfold stride
  linarith only [(abs_le.mp hg).1]

#print axioms slot_strict
#print axioms slot_inj
#print axioms placed
#print axioms spread
#print axioms spread_energy
#print axioms spread_norm
#print axioms stride_gram
end
end Momentum
