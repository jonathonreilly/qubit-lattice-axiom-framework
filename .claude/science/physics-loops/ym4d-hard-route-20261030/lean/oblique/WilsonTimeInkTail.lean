import WilsonTimeInkMix

/-!
The mixture has a nonzero reference. Each eighth difference
dominates the contribution of any one of the mixture components.
-/
noncomputable section
namespace ObliqueWilson.Time.Ink
open Regular

def signal (b N t : ℕ) :=
  mix b (2*t-1) (N-2*t-1) (fun a _ d _ => label a * label d)

variable {b : ℕ} (bp : 1 ≤ b) (N : ℕ)
include bp

theorem commute (t p : ℕ) :
    Summable (fun k => fraction k * diff (read (rate b k) N) p t) ∧
    diff (signal b N) p t = ∑' k, fraction k * diff (read (rate b k) N) p t := by
  induction p generalizing t with
  | zero =>
    exact ⟨exists_avg bp (m:=2*t-1) (n:=N-2*t-1) (fun a _ d _ => label a*label d),rfl⟩
  | succ p ih =>
    obtain ⟨x,u⟩ := ih t
    obtain ⟨y,v⟩ := ih (t+1)
    simp only [diff.eq_2,mul_sub]
    exact ⟨x.sub y,by rw [u,v,x.tsum_sub y]⟩

theorem component (k t : ℕ) (lo : 1 ≤ t) (fit : 2*(t+8) < N) :
    fraction k * localCost (read (rate b k) N) t ≤ localCost (signal b N) t := by
  obtain ⟨a,x⟩ := commute bp N t 8
  have f (i : ℕ) : 0 ≤ fraction i * diff (read (rate b i) N) 8 t := by
    have p : 0 < rate b i := by linarith only [(valid bp i).1]
    have v := cost_pos p lo fit
    rw [localCost] at v
    have tp : (0:ℝ) < t := by exact_mod_cast lo
    exact mul_nonneg (fp _).le (nonneg_of_mul_nonneg_right v (by positivity))
  rw [localCost,localCost,x,mul_left_comm]
  exact mul_le_mul_of_nonneg_left (a.le_tsum k (fun i _ => f i)) (by positivity)

theorem raw (k : ℕ) :
    0 < read (rate b k) N b ∧ 128 * (b:ℝ)^2 * read (rate b k) N b ≤ 1 := by
  obtain ⟨x,y⟩ := valid bp k
  have u : 0 < rate b k := by linarith
  have s : 0 < (b:ℝ) := by exact_mod_cast bp
  rw [read,correlation]
  constructor
  · have := sub_pos.mpr y
    positivity
  have e : (1-rate b k)/4 ≤ 1/(16*(b:ℝ)) := by
    rw [rate,speed,sub_sub_cancel]
    have v : (b:ℝ) ≤ scale b k := by exact_mod_cast (above (b:=b) k)
    have : 0 < (scale b k : ℝ) := s.trans_le v
    field_simp
    linarith
  have t (p : ℕ) : rate b k ^ p ≤ 1 := pow_le_one₀ u.le y.le
  have p := mul_le_mul (pow_le_pow_left₀ (by linarith : 0 ≤ (1-rate b k)/4) e 2)
    (add_le_add (t (2*b-1)) (t (N-2*b-1))) (by positivity) (by positivity)
  apply (mul_le_mul_of_nonneg_left (div_le_self (by positivity)
    (le_add_of_nonneg_right (by positivity))) (by positivity : 0 ≤ 128 * (b:ℝ)^2)).trans
  apply (mul_le_mul_of_nonneg_left p (by positivity : 0 ≤ 128 * (b:ℝ)^2)).trans
  field_simp
  norm_num

theorem reference : 0 < signal b N b ∧ 128 * (b:ℝ)^2 * signal b N b ≤ 1 := by
  obtain ⟨a,e⟩ := commute bp N b 0
  change Summable (fun k => fraction k * read (rate b k) N b) at a
  change signal b N b = ∑' k, fraction k * read (rate b k) N b at e
  rw [e]
  have pos (k : ℕ) := mul_pos (fp k) (raw bp N k).1
  refine ⟨(pos 0).trans_le (a.le_tsum _ (fun k _ => (pos k).le)),?_⟩
  rw [← tsum_mul_left]
  refine ((a.mul_left _).tsum_le_tsum (fun k => ?_) finite).trans_eq unit
  rw [mul_left_comm]
  exact mul_le_of_le_one_right (fp _).le (raw bp N k).2

#print axioms commute
#print axioms component
#print axioms raw
#print axioms reference
end ObliqueWilson.Time.Ink
