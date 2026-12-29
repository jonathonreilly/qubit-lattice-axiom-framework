import WilsonGauge
import WilsonChord
import WilsonChain

/-!
Cost over an entire interval of consecutive layers. The powers
must be nonzero to use a ratio. A nonvanishing final prediction
already guarantees this at every earlier cut.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Topology
namespace ObliqueWilson.Overlap
open Fold
variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (d : Depth N) (β : ℝ)

/-- A test using r patches at radius r. The two log profiles are
required on every field. -/
structure Patches (G : GaugeModel) (r : ℕ) where
  rotate : (Fin r → Moves) → Field G N
  frame : (Fin r → Moves) → Site N → G.Carrier
  off : ∀ s y, d.r y ≤ r → frame s y = 1
  same : ∀ s y, d.r y = r → ∀ j, rotate s y j = 1
  profiles : ∀ U, ∃ (x y : ℝ) (f g : Fin r → Moves → ℝ),
    (∀ l i j, f l i ≤ f l j + 6) ∧ (∀ l, Chord (f l) (g l)) ∧
    (∀ s, -β * action G (vary (rotate s) (frame s) U) = x + ∑ i, f i (s i)) ∧
    (∀ s, -β * action G (flip d r (vary (rotate s) (frame s) U)) = y + ∑ i, g i (s i))

def rho := 1 - Real.exp (-6)/3200

theorem rho_mem : 0 < rho ∧ rho < 1 := by
  unfold rho
  have h : Real.exp (-6) ≤ 1 := Real.exp_le_one_iff.mpr (by norm_num)
  constructor <;> linarith only [h,Real.exp_pos (-6)]

variable (ct : Continuous G.normalizedRealTrace) (symm : SymmTrace G) (cy : Cyclic G)
include ct symm cy

theorem near_one (r : ℕ) (hr : 2 < r) (h : Patches d β G r)
    (pos : 0 < powerAt d β G r) : 1 - rho ^ r ≤ ratio d β G r (r+1) := by
  have e := obstruction d r hr β ct symm (fun s => vary (h.rotate s) (h.frame s))
    (fun s => vary_cont _ _) (fun s => vary_int _ _)
    (fun s => vary_fixed _ _ d hr ct cy β (h.off s) (h.same s)) h.profiles
  rw [ratio,le_div_iff₀ pos]
  simpa only [rho,Fintype.card_fin] using e

omit ct symm cy in
private theorem deficit (a : ℕ → ℝ) (r k : ℕ)
    (terms : ∀ j < k, 1 - rho ^ (r+j) ≤ a j ∧ a j ≤ 1 ∧ 0 ≤ a j) :
    (1 - ∏ j ∈ range k, a j) * (1 - rho) ≤ rho ^ r - rho ^ (r+k) := by
  induction k with
  | zero => simp
  | succ k ih =>
    have prev := ih (fun j hj => terms j (by omega))
    obtain ⟨low,high,_⟩ := terms k (by omega)
    have t : ∏ j ∈ range k, a j ≤ 1 := prod_le_one
      (fun j hj => (terms j (by have := mem_range.mp hj; omega)).2.2)
      (fun j hj => (terms j (by have := mem_range.mp hj; omega)).2.1)
    have e := mul_le_mul_of_nonneg_right t (sub_nonneg.mpr high)
    have b : (∏ j ∈ range k, a j) * (1-a k) ≤ rho ^ (r+k) := by linarith only [e,low]
    have s := mul_le_mul_of_nonneg_right b (sub_nonneg.mpr rho_mem.2.le)
    rw [prod_range_succ,← Nat.add_assoc,pow_succ]
    linarith only [prev,s]

theorem interval (r k : ℕ) (hr : 2 < r)
    (test : ∀ j < k, Patches d β G (r+j))
    (last : 0 < powerAt d β G (r+k)) :
    (1 - rho^r/(1-rho)) * powerAt d β G r ≤ bound d β (fun j => r+j) G k := by
  let a := fun j => ratio d β G (r+j) (r+j+1)
  have terms (j : ℕ) (hj : j < k) : 1 - rho ^ (r+j) ≤ a j ∧ a j ≤ 1 ∧ 0 ≤ a j := by
    have pos := last.trans_le ((step d ct symm β (r := r+j) (R := r+k) (by omega)
      (by omega)).trans (paid_le d β ct symm _ _))
    exact ⟨near_one d β ct symm cy (r+j) (by omega) (test j hj) pos,
      ratio_le d β ct symm _ _, ratio_nn _ _ _ _ _⟩
  have e : 1 - ∏ j ∈ range k, a j ≤ rho^r/(1-rho) := by
    rw [le_div_iff₀ (sub_pos.mpr rho_mem.2)]
    exact (deficit a r k terms).trans (sub_le_self _ (pow_nonneg rho_mem.1.le _))
  rw [mul_comm]
  exact mul_le_mul_of_nonneg_left (show 1 - rho^r/(1-rho) ≤ ∏ j ∈ range k, a j
    by linarith only [e]) (power_nn _ _ _ _)

omit ct symm cy in
theorem vanishing : Filter.Tendsto (fun r : ℕ => rho^r/(1-rho)) Filter.atTop (𝓝 0) := by
  simpa only [zero_div] using
    (tendsto_pow_atTop_nhds_zero_of_lt_one rho_mem.1.le rho_mem.2).div_const (1-rho)

#print axioms near_one
#print axioms interval
#print axioms vanishing
end ObliqueWilson.Overlap
