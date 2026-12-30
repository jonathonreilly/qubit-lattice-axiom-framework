import WilsonTimeConverge
import WilsonTimeDichotomy

/-!
A strict comparison at a fixed cutoff has a finite certificate
using only alternating updates and a final zero-coupling average.
A single iteration count works for the entire finite list.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Filter Finset Topology
namespace ObliqueWilson.Time.Dyadic
open Fold

variable (c : Cutoff) {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)

open scoped Classical in
def sample (k n : ℕ) : ℝ × ℝ :=
  if ok : room c k then
    let L := cut (period_eq c) (ready c ok)
    (L.top ct c.beta n,L.top ct c.beta n - L.width ct c.beta n)
  else (0,0)

def stage (m n : ℕ) (r : ℝ) :=
  (∑ k ∈ range m, 256^k * (sample c ct k n).1) < r * (sample c ct 0 n).2

include s cy

theorem endpoints {k : ℕ} (ok : room c k) (n : ℕ) :
    (sample c ct k n).2 ≤ entry c G k k ∧ entry c G k k ≤ (sample c ct k n).1 := by
  let := probability (N := periodN c) G ct c.beta
  rw [sample,dif_pos ok,diagonal]
  exact Slab.bracket _ ct c.beta s cy (opposite (period_eq c) (ready c ok)) n

theorem ends_limit {k : ℕ} (ok : room c k) :
    Tendsto (fun n => (sample c ct k n).1) atTop (𝓝 (entry c G k k)) ∧
    Tendsto (fun n => (sample c ct k n).2) atTop (𝓝 (entry c G k k)) := by
  let := probability (N := periodN c) G ct c.beta
  let L := cut (period_eq c) (ready c ok)
  let v := entry c G k k
  have diff (n) : (sample c ct k n).2 = (sample c ct k n).1 - L.width ct c.beta n := by
    rw [sample,dif_pos ok]
  have w := L.vanishing ct c.beta
  have t : Tendsto (fun n => (sample c ct k n).1) atTop (𝓝 v) := by
    have e : Tendsto (fun n => v + L.width ct c.beta n) atTop (𝓝 v) := by
      simpa only [add_zero] using w.const_add v
    apply tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds e
    · intro n
      exact (endpoints c ct s cy ok n).2
    · intro n
      exact sub_le_iff_le_add.mp ((diff n).ge.trans (endpoints c ct s cy ok n).1)
  refine ⟨t,?_⟩
  simp_rw [diff]
  simpa only [sub_zero] using t.sub w

theorem exact_stage {m : ℕ} (fits : ∀ k ≤ m, room c k) {r : ℝ} (rp : 0 ≤ r) :
    (∃ n, stage c ct m n r) ↔ series c G m < r * entry c G 0 0 := by
  have z := fits 0 (Nat.zero_le _)
  constructor
  · rintro ⟨n,h⟩
    have b : series c G m ≤ ∑ k ∈ range m, 256^k * (sample c ct k n).1 :=
      sum_le_sum fun k hk => mul_le_mul_of_nonneg_left
        (endpoints c ct s cy (fits k (mem_range.mp hk).le) n).2 (by positivity)
    exact b.trans_lt (lt_of_lt_of_le h (mul_le_mul_of_nonneg_left
      (endpoints c ct s cy z n).1 rp))
  · intro h
    have left : Tendsto (fun n => ∑ k ∈ range m, 256^k * (sample c ct k n).1) atTop
        (𝓝 (series c G m)) :=
      tendsto_finsetSum _ fun k hk =>
        (ends_limit c ct s cy (fits k (mem_range.mp hk).le)).1.const_mul _
    exact (left.eventually_lt ((ends_limit c ct s cy z).2.const_mul r) h).exists

#print axioms endpoints
#print axioms ends_limit
#print axioms exact_stage
end ObliqueWilson.Time.Dyadic
