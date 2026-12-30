import Thermal.Frontier

namespace GapChain.Thermal
open ShortSteps Wilson.Assembly Set
noncomputable section

theorem near_peak {c x R : ℝ} (hx : 1/2000 ≤ x) (hxc : x < c)
    (hd : 2*(c-x) < R) (hp : c-x < x)
    {n k : ℕ} (hn : 3 ≤ n) (hk : 2 ≤ k)
    (hs : ∀ y, 0 < y → y ≤ x → pressure n y < level (2*k))
    (hc : level 2 ≤ pressure n c) :
    ∃ y ∈ Ioc (c-R) c, 0 < y ∧ pressure n y ≤ level k ∧
      ((k : ℝ)/(128*R))^k < iteratedDeriv k (pressure n) y := by
  have hs' (y) (hy : 0 < y) (he : y ≤ x) := (hs y hy he).trans_le
    (level_anti.antitone (by omega : k ≤ 2*k))
  obtain ⟨b,hb,hxb,hbc⟩ := contact hx (by linarith : 0 < c) hs'
    ((level_anti.antitone hk).trans hc)
  have hsmall : ∀ y ∈ Icc (x-(b-x)) x, |pressure n y| ≤ level (2*k) := by
    rintro y ⟨hy,hy'⟩
    have hpos : 0 < y := by linarith
    rw [abs_of_nonneg (pressure_bounds hpos hn).1]
    exact (hs y hpos hy').le
  obtain ⟨y,⟨hy,hy'⟩,hh⟩ := peak (pressure_smooth n) hxb (by linarith : b-x ≤ R)
    (by omega : 0 < k) hsmall hb.2.1.ge
  have hpos : 0 < y := by linarith
  exact ⟨y,⟨by linarith,hy'.trans hbc⟩,hpos,hit_le hb hpos hy',hh⟩

theorem deep_cold {x : ℝ} (hx : Cold x) :
    ∃ D : ℕ, 0 < D ∧ ∀ N k : ℕ, 2 ≤ k → D*k ≤ 2^N →
    ∀ y, 0 < y → y ≤ x → pressure (dyad N) y < level (2*k) := by
  obtain ⟨m,hm⟩ := hx
  refine ⟨16*2^m,by positivity,fun N k hk hNk y hy he => ?_⟩
  have hle : m ≤ N := by
    apply (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp
    refine le_trans ?_ hNk
    exact (Nat.le_mul_of_pos_left _ (by decide : 0 < 16)).trans
      (Nat.le_mul_of_pos_right _ (by omega))
  obtain ⟨d,rfl⟩ := Nat.exists_eq_add_of_le hle
  rw [pow_add] at hNk
  rw [Nat.add_comm,dyad_add]
  apply level_of_seed hy (dyad_ge _) (hm y hy he)
  apply le_of_mul_le_mul_left _ (show 0 < (2 : ℕ)^m by positivity)
  linarith

theorem forced_orders {c : ℝ} (hc : FirstFailure c) {R : ℝ} (hR : 0 < R) :
    ∃ D : ℕ, 0 < D ∧ ∀ N k : ℕ, 2 ≤ k → D*k ≤ 2^N →
      ∃ y ∈ Ioc (c-R) c, 0 < y ∧ pressure (dyad N) y ≤ level k ∧
        ((k : ℝ)/(128*R))^k < iteratedDeriv k (pressure (dyad N)) y := by
  let x := max ((c + 1/2000)/2) (c-R/4)
  have hl : (c + 1/2000)/2 ≤ x := le_max_left _ _
  have hr : c-R/4 ≤ x := le_max_right _ _
  have hxc : x < c := max_lt (by linarith [hc.1]) (by linarith)
  obtain ⟨D,hD,hw⟩ := deep_cold (hc.2.1 x hxc)
  exact ⟨D,hD,fun N k hk hNk => near_peak (by linarith [hc.1]) hxc
    (by linarith) (by linarith) (dyad_ge N) hk (hw N k hk hNk) (hc.2.2 N)⟩

/-- Only one order at one size for each D. The degree can increase
and the tested set shrinks with it. -/
def Control (B R : ℝ) : Prop :=
  ∀ D : ℕ, 0 < D → ∃ N k : ℕ, 2 ≤ k ∧ D*k ≤ 2^N ∧
    ¬ Spike (pressure (dyad N)) B R k

theorem cold_of_control {B R : ℝ} (hR : 0 < R) (h : Control B R) : Cold B := by
  by_contra hB
  obtain ⟨c,hc,hf⟩ := frontier hB
  obtain ⟨D,hD,hh⟩ := forced_orders hf hR
  obtain ⟨N,k,hk,hNk,he⟩ := h D hD
  obtain ⟨y,hy,hp,hl,hu⟩ := hh N k hk hNk
  exact he ⟨y,hp,hy.2.trans hc,hl,hu⟩

theorem lattice_of_control {B R : ℝ} (hR : 0 < R) (h : Control B R) :
    ∃ m, 0 < Real.log (5/3) / (dyad m : ℝ) ∧
      ∀ β, ∀ hβ : 0 < β, β ≤ B → ∀ L, 2 * dyad m ≤ L →
        ((Real.log (5/3) / (dyad m : ℝ) : ℝ) : EReal) ≤
          ((torusData β hβ).spectrum (cube L)).gap := by
  obtain ⟨m,hm⟩ := cold_of_control hR h
  have hp : 0 < dyad m := lt_of_lt_of_le (by decide) (dyad_ge m)
  refine ⟨m,div_pos (Real.log_pos (by norm_num)) (by positivity),?_⟩
  intro β hβ hB L hL
  exact lattice _ (dyad_ge m) (hm β hβ hB) hL

#print axioms near_peak
#print axioms deep_cold
#print axioms forced_orders
#print axioms cold_of_control
#print axioms lattice_of_control
end
end GapChain.Thermal
