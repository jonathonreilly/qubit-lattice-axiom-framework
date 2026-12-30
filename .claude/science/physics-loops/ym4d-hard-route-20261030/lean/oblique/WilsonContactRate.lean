import WilsonScreening
import WilsonStripTest

/-!
In a live matched SU(2) limit, masks retaining the lattice neighbor
at every moving outer boundary of one window fail the positive
product test. This does not estimate the actual sweep sum from
below or decide the test with a thinner mask.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset Filter StressCharge
namespace ObliqueWilson.Wave
open Fold Orbit Overlap

private theorem space (c : Cutoff) {m : ℕ} (ok : room c m) :
    2*((4+4*2^m)*(c.L^c.K))+6 ≤ periodN c := by
  have e : index m = 128*2^m := by rw [index,pow_add]; ring
  unfold room at ok
  rw [e] at ok
  have tp : 0 < (2:ℕ)^m := by positivity
  have l := Nat.mul_le_mul_right (c.L^c.K) (by omega : 4+4*2^m+3 ≤ c.L^c.m)
  have p : 0 < c.L^c.K := pow_pos (NeZero.pos _) _
  rw [Nat.add_mul] at l
  unfold periodN siteCount
  rw [pow_add]
  omega

variable [SecondCountableTopology selectedGauge.Carrier]
  (ct : Continuous selectedGauge.normalizedRealTrace) (symm : SymmTrace selectedGauge)

theorem contact_cost (c : Cutoff) {m : ℕ} (mp : 0 < m)
    (size : 24 ≤ 2^m) (late : rho^(2^m)/(1-rho) ≤ 128)
    (ok : room c m) (ok₀ : room c 0) (large : 1 ≤ c.beta)
    (live : pair selectedGauge c.beta (site c 1 (index m)) ≠ 0)
    {K : ℕ → Bool} (h : Grid K (c.L^c.K)) (next : neighbors K (c.L^c.K) (2^m)) :
    m * |pair selectedGauge c.beta (site c 1 (index 0))| < pathCost ct symm c K m := by
  let G := selectedGauge
  let := probability (N := periodN c) selectedGauge ct c.beta
  let d := box (periodN c)
  let b := c.L^c.K
  let z := corr d ct c.beta b 0
  have pos : 0 < z := by
    have p := (abs_pos.mpr live).trans_le (box_pair c ct symm m ok)
    unfold envelope bound at p
    have s : 0 < powerAt d c.beta G (shell c 0) :=
      pos_of_mul_pos_left p (prod_nonneg (fun _ _ => ratio_nn _ _ _ _ _))
    have a : 4*b < shell c 0 := by
      change 4*b < b*128
      have := h.pos
      unfold b at *
      omega
    have bp : 0 < b := h.pos
    refine s.trans_le ((Fold.step d ct symm c.beta (by omega : 2 < 4*b) a).trans
      ((paid_le d c.beta ct symm _ _).trans ?_))
    simp only [z,corr,moment,pow_zero,Module.End.one_apply,powerAt,sq]
    exact le_rfl
  have ref : |pair selectedGauge c.beta (site c 1 (index 0))| ≤ z :=
    reference_le ct symm c ok₀
  obtain ⟨w⟩ := Two.frame c.beta large
  have l := screened ct w h symm (su_cyclic 2 (by decide)) (2^m) size late (space c ok) next
  let F := fun k : ℕ => ((2:ℝ)^k)^4 * unmarked d ct c.beta symm K b (2^k) (2^k)
  have a : F m ≤ ∑ k ∈ range (2*m), F k := single_le_sum
    (fun k _ => mul_nonneg (by positivity : 0 ≤ ((2:ℝ)^k)^4)
      (product_nn d ct c.beta symm K b (2^k) (2^k))) (mem_range.mpr (by omega))
  have pow : (m:ℝ) ≤ ((2:ℝ)^m)^4 := by
    have t : m ≤ 2^(m*4) := (show m < 2^m from Nat.lt_two_pow_self).le.trans
      (pow_le_pow_right₀ (by decide : (1:ℕ) ≤ 2) (by omega))
    rw [← pow_mul]
    exact_mod_cast t
  have mul := mul_le_mul_of_nonneg_right pow pos.le
  have s := mul_le_mul_of_nonneg_left l (by positivity : 0 ≤ ((2:ℝ)^m)^4)
  have t := mul_le_mul_of_nonneg_left ref (Nat.cast_nonneg (α := ℝ) m)
  change _ < 496*z + 7680 * ∑ k ∈ range (2*m), F k
  change ((2:ℝ)^m)^4 * (z/2) ≤ F m at s
  linarith only [a,s,t,mul,pos,mul_nonneg (Nat.cast_nonneg (α := ℝ) m) pos.le]

theorem contact_late {α ι : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
    (live : Offset.Live p) {l : Filter ι} (u : ι → Cutoff)
    (grow : ∀ k, ∀ᶠ i in l, room (u i) k) (weak : ∀ᶠ i in l, 1 ≤ (u i).beta)
    (matched : Bridge.matchOne p l selectedGauge u) :
    ∀ᶠ m : ℕ in atTop, ∀ᶠ i in l, ∀ K, Grid K ((u i).L^(u i).K) →
      neighbors K ((u i).L^(u i).K) (2^m) →
      m * |bare selectedGauge u 1 (index 0) i| < pathCost ct symm (u i) K m := by
  obtain ⟨m,_,_,hm⟩ := Offset.endpoint p live
  have neg := (Offset.offset_limit p live Offset.unit_pos hm).1
  have pow : Tendsto R atTop atTop :=
    tendsto_pow_atTop_atTop_of_one_lt (by norm_num : (1:ℝ) < 2)
  have t : Tendsto (fun k : ℕ => (2:ℕ)^k) atTop atTop :=
    tendsto_pow_atTop_atTop_of_one_lt (by decide : (1:ℕ) < 2)
  have z := (vanishing.comp t).eventually (gt_mem_nhds (by norm_num : (0:ℝ) < 128))
  obtain ⟨w,lim⟩ := matched
  filter_upwards [(pow.comp (tendsto_add_atTop_nat 7)).eventually neg,
    eventually_gt_atTop 0,t.eventually (eventually_ge_atTop 24),z] with k h kpos size late
  have a := (lim k).eventually (gt_mem_nhds h)
  filter_upwards [grow k,grow 0,weak,a] with i ok ok₀ big prod
  exact fun _ g n => contact_cost ct symm (u i) kpos size late.le ok ok₀ big
    (right_ne_zero_of_mul (ne_of_lt prod)) g n

#print axioms contact_cost
#print axioms contact_late
end ObliqueWilson.Wave
