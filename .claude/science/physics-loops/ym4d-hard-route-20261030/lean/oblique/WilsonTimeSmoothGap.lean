import WilsonTimeContract
import WilsonTimeLocal

/-!
A sufficient condition with no field normalization in the bound.
It uses the same one compactly supported test at every dilation.
No pointwise Wilson matching is assumed.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Filter Topology StressCharge
namespace ObliqueWilson.Time.Angular
open Wave.Band.Transverse ObliqueWilson.Time.Dyadic

theorem geometric (f : ℕ → ℝ) (h : ∀ᶠ k : ℕ in atTop, 257*f (k+1) ≤ f k)
    {ε : ℝ} (ep : 0 < ε) : ∀ᶠ k : ℕ in atTop, 256^k*f k ≤ ε := by
  obtain ⟨m,a⟩ := eventually_atTop.mp h
  have step (n : ℕ) : 256^(m+n)*f (m+n) ≤ (256/257)^n * (256^m*f m) := by
    induction n with
    | zero => simp
    | succ n ih =>
      rw [← add_assoc,pow_succ,pow_succ]
      linarith only [ih,mul_le_mul_of_nonneg_left (a (m+n) (by omega))
        (by positivity : (0:ℝ) ≤ 256^(m+n))]
  have v := (tendsto_pow_atTop_nhds_zero_of_lt_one
    (by norm_num : (0:ℝ) ≤ 256/257) (by norm_num)).mul_const (256^m*f m)
  rw [zero_mul] at v
  obtain ⟨n,b⟩ := eventually_atTop.mp (v.eventually (gt_mem_nhds ep))
  filter_upwards [eventually_ge_atTop (m+n)] with k hk
  obtain ⟨j,rfl⟩ := Nat.exists_eq_add_of_le (show m ≤ k by omega)
  exact (step j).trans (le_of_lt (b j (by omega)))

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (L : Window)
  {G : GaugeModel} {ι : Type*} (u : ι → Cutoff) (l : Filter ι) (w : ι → ℝ)
  {A : Axis} {d : ℕ} (P : Rotation A d) (hd : 6 ≤ d)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)

def Matches (G : GaugeModel) :=
  ∀ k, Defined L p k ∧ Tendsto (fun i => w i ^ 2 * bare G L (u i) k)
    l (𝓝 (∫ x, smear L x * field p k x))

variable (matched : Matches p L u l w G)
include matched

theorem convergence (k : ℕ) :
    Tendsto (fun i => w i ^ 2 * bare G L (u i) k) l (𝓝 (value p L k)) := by
  rw [← (integrate L p (matched k).1).2]
  exact (matched k).2

include P hd curl in
theorem sufficient
    (h : ∀ᶠ k : ℕ in atTop, ∃ᶠ i in l, 257 * bare G L (u i) (k+1) ≤ bare G L (u i) k) :
    Gap A := by
  have tail : ∀ᶠ k : ℕ in atTop, 257 * value p L (k+1) ≤ value p L k := by
    filter_upwards [h] with k hk
    by_contra! bad
    have a := (convergence p L u l w matched k).eventually_lt
      ((convergence p L u l w matched (k+1)).const_mul 257) bad
    obtain ⟨i,x,y⟩ := (hk.and_eventually a).exists
    apply (not_le_of_gt y)
    rw [mul_left_comm]
    exact mul_le_mul_of_nonneg_left x (sq_nonneg _)
  apply Regular.threshold P hd p curl
  have mp := positive L
  have fp := factor_pos 8
  have ep := div_pos (mul_pos mp (floor_pos P)) fp
  filter_upwards [geometric _ tail ep] with k small
  have a := controls p L (integrate L p (matched k).1).1
  have b := mul_le_mul_of_nonneg_left a (by positivity : (0:ℝ) ≤ 256^k)
  apply le_of_mul_le_mul_left _ mp
  linarith only [(le_div_iff₀ fp).mp (b.trans small)]

#print axioms geometric
#print axioms convergence
#print axioms sufficient
end ObliqueWilson.Time.Angular
