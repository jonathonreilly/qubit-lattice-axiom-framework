import WilsonTimeDyadic
import WilsonTimeCompare

/-!
Compare one squared sum on two walls with its diagonal part.
The constants are independent of the coupling, period, group,
and length of the list.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Dyadic
open Fold Wave

variable (c : Cutoff) {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)

def packet (m : ℕ) : Obs G (periodN c) :=
  ∑ k ∈ range m, (16:ℝ)^k • vector c ct k

def total (m : ℕ) := energyOf c.beta (packet c ct m)

def diag (G : GaugeModel) (k : ℕ) := 256^k * entry c G k k

def series (G : GaugeModel) (m : ℕ) := ∑ k ∈ range m, diag c G k

def row (G : GaugeModel) (k : ℕ) := 2 * 16^k * ∑ i ∈ range k, 16^i * entry c G k i

theorem geometric (k : ℕ) : 15*(∑ i ∈ range k, (16:ℝ)^i) = 16^k-1 := by
  induction k with
  | zero => simp
  | succ k ih => rw [sum_range_succ,pow_succ]; linarith only [ih]

include s cy
theorem increment {k : ℕ} (ok : ∀ i < k+1, room c i) :
    total c ct (k+1) = total c ct k + diag c G k + row c G k := by
  let := probability (N := periodN c) G ct c.beta
  let μ := law G (periodN c) c.beta
  let v := vector c ct k
  let w := packet c ct k
  have x := ok k (by omega)
  have a : test μ v v = entry c G k k := inner c ct s cy x x
  have b : test μ v w = ∑ i ∈ range k, 16^i * entry c G k i := by
    unfold w packet
    rw [map_sum]
    apply sum_congr rfl
    intro i hi
    rw [map_smul,smul_eq_mul,inner c ct s cy x (ok i (by have := mem_range.mp hi; omega))]
  have e : packet c ct (k+1) = w + (16:ℝ)^k • v := sum_range_succ _ _
  rw [total,e]
  change test μ (w + (16:ℝ)^k • v) (w + (16:ℝ)^k • v) =
    test μ w w + 256^k * entry c G k k + 2*16^k*(∑ i ∈ range k, 16^i * entry c G k i)
  rw [map_add,map_smul,symmetry μ (_+_) w,symmetry μ (_+_) v,map_add,map_smul,
    map_add,map_smul,symmetry μ w v,a,b,show (256:ℝ)^k = (16^k)^2 by
      rw [← pow_mul,Nat.mul_comm,pow_mul]; norm_num]
  simp only [smul_eq_mul]
  ring

include ct in
theorem row_bounds {k : ℕ} (ok : ∀ i < k+1, room c i) :
    0 ≤ row c G k ∧ row c G k ≤ (512/15) * (series c G k - series c G (k-1)) := by
  have t := ok k (by omega)
  constructor
  · exact mul_nonneg (by positivity) (sum_nonneg fun i hi =>
      mul_nonneg (by positivity)
        (positive c ct s cy t (ok i (by have := mem_range.mp hi; omega))))
  cases k with
  | zero => simp [row]
  | succ k =>
    have h := ok k (by omega)
    have p := positive c ct s cy h h
    rw [Nat.add_sub_cancel,series,sum_range_succ,← series,add_sub_cancel_left,diag,row]
    have e (i : ℕ) : entry c G (k+1) i = entry c G i (k+1) := by
      rw [entry,entry,Nat.add_comm]
    have b := sum_le_sum (s := range (k+1)) fun i hi =>
      mul_le_mul_of_nonneg_left ((e i).le.trans (previous c ct s cy (mem_range.mp hi) t))
        (by positivity : (0:ℝ) ≤ 16^i)
    rw [← sum_mul] at b
    refine (mul_le_mul_of_nonneg_left b (by positivity : (0:ℝ) ≤ 2 * 16^(k+1))).trans ?_
    rw [← mul_assoc,← mul_assoc]
    apply mul_le_mul_of_nonneg_right _ p
    have g := geometric (k+1)
    rw [show (256:ℝ)^k = (16^k)^2 by rw [← pow_mul,Nat.mul_comm,pow_mul]; norm_num]
    have z := mul_le_mul_of_nonneg_left (g.le.trans (sub_le_self _ zero_le_one))
      (by positivity : (0:ℝ) ≤ 16^(k+1))
    rw [pow_succ] at z ⊢
    linarith only [z]

theorem equivalence {m : ℕ} (ok : ∀ i < m, room c i) :
    series c G m ≤ total c ct m ∧ total c ct m ≤ (1+512/15)*series c G m := by
  suffices strong : series c G m ≤ total c ct m ∧
      total c ct m ≤ series c G m + (512/15)*series c G (m-1) by
    have h : series c G (m-1) ≤ series c G m :=
      sum_le_sum_of_subset_of_nonneg (range_mono (Nat.sub_le _ _)) fun i hi _ =>
        mul_nonneg (by positivity) (positive c ct s cy (ok i (mem_range.mp hi))
          (ok i (mem_range.mp hi)))
    exact ⟨strong.1,by linarith only [h,strong.2]⟩
  induction m with
  | zero => simp [series,total,packet,energyOf]
  | succ m ih =>
    obtain ⟨p,q⟩ := ih (fun i hi => ok i (by omega))
    obtain ⟨a,b⟩ := row_bounds c ct s cy ok
    rw [increment c ct s cy ok,Nat.add_sub_cancel,series,sum_range_succ,← series]
    constructor <;> linarith only [p,q,a,b]

#print axioms increment
#print axioms row_bounds
#print axioms equivalence
end ObliqueWilson.Time.Dyadic
