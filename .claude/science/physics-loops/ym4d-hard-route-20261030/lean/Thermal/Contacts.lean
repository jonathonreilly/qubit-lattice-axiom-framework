import Thermal.Bands
import Thermal.Regularity
import Thermal.Decay

namespace GapChain.Thermal
open ShortSteps Wilson.Assembly
noncomputable section

theorem contact {n k : ℕ} {B x : ℝ} (hx : 1/2000 ≤ x) (hB : 0 < B)
    (hs : ∀ y, 0 < y → y ≤ x → pressure n y < level k)
    (hb : level k ≤ pressure n B) :
    ∃ a, Hit (pressure n) k a ∧ x < a ∧ a ≤ B := by
  have hxb : x < B := lt_of_not_ge fun h => (hs B hB h).not_ge hb
  obtain ⟨a,ha,he,hl⟩ := first_hit (pressure_smooth n).continuous hxb.le
    (hs x (by linarith) le_rfl) hb
  have hh : Hit (pressure n) k a := by
    refine ⟨hx.trans_lt ha,he,?_⟩
    intro y hy hya
    rcases le_total y x with h | h
    · exact hs y hy h
    · exact hl y h hya
  exact ⟨a,hh,ha,hit_before hh hB hb⟩

def lengthAt (p q : ℕ) : ℕ := 2^(2*(p+q)+3)*3

theorem length_eq (p q : ℕ) : lengthAt p q = 24 * 4^(p+q) := by
  rw [lengthAt, pow_add, pow_mul]
  ring

theorem length_lower {p q : ℕ} (hp : 1 ≤ p) (hq : 2 ≤ q) : 800 ≤ lengthAt p q := by
  rw [length_eq]
  have h := Nat.pow_le_pow_right (by decide : 0 < 4) (show 3 ≤ p+q by omega)
  omega

theorem many_of_level {p q : ℕ} {B : ℝ} (hB : 0 < B)
    (hbad : level (4^p) ≤ pressure (lengthAt p q) B) :
    4 * (missing (pressure (lengthAt p q)) B p q : ℝ) < B + 112 := by
  have hn : 3 ≤ lengthAt p q := by
    unfold lengthAt
    exact Nat.le_mul_of_pos_left _ (by positivity)
  have hits (i : ℕ) (hi : i ≤ q) :
      ∃ a, Hit (pressure (lengthAt p q)) (4^(p+i)) a ∧ a ≤ B := by
    have hk := Nat.pow_le_pow_right (by decide : 0 < 4) (show p ≤ p+i by omega)
    have hl : 8 * 4^(p+i) ≤ (2:ℕ)^(2*(p+q)+3) := by
      rw [pow_add 2, pow_mul, mul_comm 8]
      exact Nat.mul_le_mul_right 8 (Nat.pow_le_pow_right (by decide : 0 < 4) (show p+i ≤ p+q by omega))
    have hs (y : ℝ) (hy : 0 < y) (hy' : y ≤ 1/2000) :=
      level_of_seed hy (by decide : 3 ≤ 3) (fixed_seed hy hy') hl
    obtain ⟨a,ha,_,ha'⟩ := contact le_rfl hB hs
      ((level_anti.antitone hk).trans hbad)
    exact ⟨a,ha,ha'⟩
  choose! t ht using hits
  exact count_missing (pressure_smooth _) (fun _ hy => (pressure_bounds hy hn).1) (t := t) ht

theorem many {p q : ℕ} (hp : 1 ≤ p) {B : ℝ} (hB : 0 < B)
    (hbad : ¬ ordinary B (lengthAt p q)) :
    4 * (missing (pressure (lengthAt p q)) B p q : ℝ) < B + 112 := by
  have h := Nat.pow_le_pow_right (by decide : 0 < 4) hp
  exact many_of_level hB ((level_anti.antitone (by omega : 2 ≤ 4^p)).trans
    (failure_level hbad).le)

theorem majority {q : ℕ} (hq : 448 ≤ q) {B : ℝ} (hB : 0 < B) (hu : B ≤ 3/2 * (q : ℝ))
    (hbad : ¬ ordinary B (lengthAt q q)) :
    2 * missing (pressure (lengthAt q q)) B q q < q := by
  have hm := many (by omega : 1 ≤ q) hB hbad
  have hq' : (448:ℝ) ≤ q := by exact_mod_cast hq
  exact_mod_cast (show 2 * (missing (pressure (lengthAt q q)) B q q : ℝ) < q by linarith)

#print axioms contact
#print axioms length_eq
#print axioms length_lower
#print axioms many_of_level
#print axioms many
#print axioms majority
end
end GapChain.Thermal
