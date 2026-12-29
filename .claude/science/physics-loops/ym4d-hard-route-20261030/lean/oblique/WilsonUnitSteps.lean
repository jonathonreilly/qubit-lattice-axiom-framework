import WilsonThin
import WilsonBridge

/-!
In the live matched limit, starting at the first physical radius
and taking unit lattice steps cannot certify the small bound of
the isolated test. The result concerns only that particular choice
of steps. It does not decide the signed test or the dyadic boxes.
-/
noncomputable section
open YangMills.Wilson MeasureTheory StressCharge Filter Topology
namespace ObliqueWilson.Overlap
open Fold

def unitSteps (c : Cutoff) (k : ℕ) :=
  bound (box (periodN c)) c.beta (fun j => shell c 0 + j)
    selectedGauge (shell c k - shell c 0)

private theorem roomier (c : Cutoff) {k : ℕ} (ok : room c k) :
    2 * shell c k + 6 ≤ periodN c := by
  have a := Nat.mul_le_mul_left (c.L^c.K) ok
  unfold periodN siteCount
  rw [pow_add,Nat.mul_comm (c.L^c.m)]
  have g : 0 < c.L^c.K := pow_pos (NeZero.pos _) _
  unfold shell
  rw [Nat.mul_add,← Nat.mul_assoc,Nat.mul_comm _ 5,Nat.mul_assoc] at a
  omega

private theorem lower (c : Cutoff) (k : ℕ) (ok : room c k)
    (ct : Continuous selectedGauge.normalizedRealTrace)
    [SecondCountableTopology selectedGauge.Carrier] :
    |pair selectedGauge c.beta (site c 1 (index k))| ≤
      powerAt (box (periodN c)) c.beta selectedGauge (shell c k) := by
  let y := site c 1 (index k)
  have sep : 2 * shell c k ≤ radius (y 0) := separate c k ok
  have a := (start c).trans_le ((growing c).monotone (Nat.zero_le k))
  apply pair_bound y ct c.beta (box (periodN c)) a
  · exact (show shell c k + 2 ≤ radius (y 0) by omega).trans (component y 0)
  intro x hx
  have l : radius (x 0) ≤ shell c k := (component x 0).trans hx.le
  have b := radius_sub (x 0) ((-y+x) 0)
  rw [show x 0 - (-y+x) 0 = y 0 by simp only [Pi.add_apply,Pi.neg_apply]; abel] at b
  exact (show shell c k ≤ radius ((-y+x) 0) by omega).trans (component _ _)

theorem fail (c : Cutoff) (k : ℕ) (ok : room c k) (ok₀ : room c 0)
    (large : 1 ≤ c.beta) (size : 24 ≤ shell c 0)
    (late : rho^(shell c 0) / (1-rho) < 1/2)
    (live : pair selectedGauge c.beta (site c 1 (index k)) ≠ 0) :
    1/2 * |pair selectedGauge c.beta (site c 1 (index 0))| < unitSteps c k := by
  have : SecondCountableTopology selectedGauge.Carrier :=
    TopologicalSpace.secondCountableTopology_induced
      (Matrix.specialUnitaryGroup (Fin 2) ℂ) (Fin 2 → Fin 2 → ℂ) (fun g => g.val)
  have ct : Continuous selectedGauge.normalizedRealTrace := su_cont 2 le_rfl
  have symm : SymmTrace selectedGauge := su_symm 2 (by decide)
  have le := (growing c).monotone (Nat.zero_le k)
  have e := Nat.add_sub_of_le le
  have endp := (abs_pos.mpr live).trans_le (lower c k ok ct)
  let d := box (periodN c)
  have p : 0 < powerAt d c.beta selectedGauge (shell c 0) := by
    rcases le.eq_or_lt with h|h
    · rw [h]
      exact endp
    exact endp.trans_le ((step d ct symm c.beta (start c) h).trans (paid_le d c.beta ct symm _ _))
  refine (mul_le_mul_of_nonneg_left (lower c 0 ok₀ ct) (by norm_num : (0:ℝ) ≤ 1/2)).trans_lt ?_
  refine lt_of_lt_of_le (mul_lt_mul_of_pos_right
    (show 1/2 < 1 - rho^(shell c 0)/(1-rho) by linarith) p) ?_
  exact thin large _ _ size (by rw [e]; exact roomier c ok) (by rw [e]; exact endp)

theorem late {α ι : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (live : Offset.Live p)
    {l : Filter ι} (u : ι → Cutoff) (fine : Tendsto (fun i => shell (u i) 0) l atTop)
    (grow : ∀ k, ∀ᶠ i in l, room (u i) k) (weak : ∀ᶠ i in l, 1 ≤ (u i).beta)
    (matched : Bridge.matchOne p l selectedGauge u) :
    ∀ᶠ k in atTop, ∀ᶠ i in l, 1/2 * |bare selectedGauge u 1 (index 0) i| < unitSteps (u i) k := by
  obtain ⟨m,_,_,hm⟩ := Offset.endpoint p live
  have neg := (Offset.offset_limit p live Offset.unit_pos hm).1
  have pow : Tendsto R atTop atTop :=
    tendsto_pow_atTop_atTop_of_one_lt (by norm_num : (1:ℝ) < 2)
  obtain ⟨w,lim⟩ := matched
  filter_upwards [(pow.comp (tendsto_add_atTop_nat 7)).eventually neg] with k h
  have a := (lim k).eventually (gt_mem_nhds h)
  have z := (vanishing.comp fine).eventually (gt_mem_nhds (by norm_num : (0:ℝ) < 1/2))
  filter_upwards [grow k,grow 0,weak,fine.eventually (eventually_ge_atTop 24),z,a]
    with i ok ok₀ big size rate prod
  apply fail (u i) k ok ok₀ big size rate
  exact right_ne_zero_of_mul (ne_of_lt prod)

#print axioms fail
#print axioms late
end ObliqueWilson.Overlap
