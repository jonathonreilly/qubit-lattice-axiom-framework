import Thermal.Contacts

/-! If the dyadic test fails at finite bare coupling, the first failure
forces positive peaks at every sublinear order, from the left. -/

namespace GapChain.Thermal
open ShortSteps Wilson.Assembly Set Filter Topology
noncomputable section

def dyad (m : ℕ) := 2^m * 3

def Cold (B : ℝ) : Prop :=
  ∃ m : ℕ, ∀ x, ∀ hx : 0 < x, x ≤ B → (torusData x hx).seed (dyad m) ≤ 1/150

theorem dyad_ge (m : ℕ) : 3 ≤ dyad m :=
  Nat.le_mul_of_pos_left _ (pow_pos (by decide : 0 < (2:ℕ)) m)

theorem dyad_add (d m : ℕ) : dyad (d+m) = 2^d * dyad m := by
  unfold dyad
  rw [pow_add,mul_assoc]

theorem cold_start : Cold (1/2000) := by
  refine ⟨0, fun _ hx h => ?_⟩
  simpa [dyad] using fixed_seed hx h

theorem cold_mono {a b : ℝ} (h : Cold b) (hab : a ≤ b) : Cold a := by
  obtain ⟨m,hm⟩ := h
  exact ⟨m,fun x hx he => hm x hx (he.trans hab)⟩

theorem seed_raise {x : ℝ} (hx : 0 < x) {m n : ℕ} (hle : m ≤ n)
    (h : (torusData x hx).seed (dyad m) ≤ 1/150) :
    (torusData x hx).seed (dyad n) ≤ 1/150 := by
  obtain ⟨d,rfl⟩ := Nat.exists_eq_add_of_le hle
  rw [Nat.add_comm,dyad_add]
  have h₁ : (3/5:ℝ)^(2^d) ≤ (3/5:ℝ)^1 :=
    pow_le_pow_of_le_one (by norm_num) (by norm_num) (show 1 ≤ (2:ℕ)^d from Nat.succ_le_of_lt (by positivity))
  rw [pow_one] at h₁
  linarith [powers _ (dyad_ge m) h d]

theorem join_cold {x a : ℝ} (ha : Cold a) {m : ℕ}
    (h : ∀ y, ∀ hy : 0 < y, a < y → y ≤ x →
      (torusData y hy).seed (dyad m) ≤ 1/150) : Cold x := by
  obtain ⟨n,hn⟩ := ha
  refine ⟨max m n,fun y hy he => ?_⟩
  rcases le_or_gt y a with hl | hl
  · exact seed_raise hy (le_max_right _ _) (hn y hy hl)
  · exact seed_raise hy (le_max_left _ _) (h y hy hl he)

theorem cold_small {a : ℝ} (h : Cold a) :
    ∃ m, ∀ y, 0 < y → y ≤ a → pressure (dyad m) y < level 2 := by
  obtain ⟨m,hm⟩ := h
  refine ⟨4+m,fun y hy he => ?_⟩
  rw [dyad_add]
  exact level_of_seed hy (dyad_ge _) (hm y hy he) (by decide)

def FirstFailure (c : ℝ) : Prop :=
  1/2000 < c ∧ (∀ x, x < c → Cold x) ∧ ∀ m, level 2 ≤ pressure (dyad m) c

theorem frontier {B : ℝ} (hB : ¬ Cold B) : ∃ c ≤ B, FirstFailure c := by
  let s := {x : ℝ | Cold x}
  have hb : B ∈ upperBounds s := fun _ hx => le_of_not_gt fun he =>
    hB (cold_mono hx he.le)
  have hs : s.Nonempty := ⟨_,cold_start⟩
  let c := sSup s
  have ht : 1/2000 ≤ c := le_csSup ⟨B,hb⟩ (show 1/2000 ∈ s from cold_start)
  have hl (x : ℝ) (hx : x < c) : Cold x := by
    obtain ⟨y,hy,he⟩ := exists_lt_of_lt_csSup hs hx
    exact cold_mono hy he.le
  have hr (m : ℕ) : level 2 ≤ pressure (dyad m) c := by
    by_contra! hu
    have hv : ∀ᶠ y in 𝓝 c, pressure (dyad m) y < level 2 :=
      (pressure_smooth _).continuous.continuousAt.eventually (gt_mem_nhds hu)
    obtain ⟨d,hd,hw⟩ := Metric.eventually_nhds_iff.mp hv
    have hh : Cold (c + d/2) := by
      refine join_cold (hl (c-d/2) (by linarith)) (m := m) ?_
      intro y hy hy₁ hy₂
      apply seed_of_level hy (dyad_ge _) (le_refl 2)
      exact (hw (y := y) (by rw [Real.dist_eq,abs_lt]; constructor <;> linarith)).le
    have he : c + d/2 ≤ c := le_csSup ⟨B,hb⟩ (show c + d/2 ∈ s from hh)
    linarith
  refine ⟨c,csSup_le hs hb,ht.lt_of_ne ?_,hl,hr⟩
  intro he
  obtain ⟨m,hm⟩ := cold_small cold_start
  exact (hm c (by linarith) he.ge).not_ge (hr m)

#print axioms dyad_ge
#print axioms dyad_add
#print axioms cold_start
#print axioms cold_mono
#print axioms seed_raise
#print axioms join_cold
#print axioms cold_small
#print axioms frontier
end
end GapChain.Thermal
