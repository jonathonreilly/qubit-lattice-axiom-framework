import WilsonRelativeDecay
import WilsonTransverse
import WilsonRefine

/-!
Strong bare coupling and a nonzero matched signal arbitrarily
far away force even the *renormalized prediction power* at any
fixed physical shell above each fixed exponential in the mesh
factor. The normalization itself is not bounded in this test.
-/
noncomputable section
open MeasureTheory YangMills.Wilson StressCharge Filter Topology
namespace ObliqueWilson.Wave.Band
open Fold

variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G)
  (tr : ∀ x, |G.normalizedRealTrace x| ≤ 1)
  {ι : Type*} (u : ι → Cutoff) (l : Filter ι) (w : ι → ℝ)
  (fine : Tendsto (fun i => Local.mesh (u i)) l atTop)

def persistent (G : GaugeModel) : Prop :=
  ∃ᶠ k in atTop, ∃ ε : ℝ, 0 < ε ∧ ∀ᶠ i in l, ε ≤ w i^2 * power (u i) G k

theorem one_escape (c : Cutoff) {k b : ℕ} (big : b+1 ≤ index (k+1))
    {a x y : ℝ} (ap : 0 ≤ a) (late : R (shell c (k+1)) * x ≤ y)
    (nonzero : 1 < R (Local.mesh c) * (a*x)) :
    R (b * Local.mesh c) < a*y := by
  have e : R (b * Local.mesh c) * R (Local.mesh c) ≤ R (shell c (k+1)) := by
    rw [R,R,R,← pow_add,← Nat.succ_mul]
    apply pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 2)
    rw [shell,Nat.mul_comm (c.L^c.K)]
    exact Nat.mul_le_mul_right _ big
  have p := R_pos (Local.mesh c)
  have ax : 0 ≤ a*x := by
    by_contra! neg
    linarith only [mul_neg_of_pos_of_neg p neg,nonzero]
  calc
    _ < R (b*Local.mesh c) * (R (Local.mesh c) * (a*x)) :=
      lt_mul_of_one_lt_right (R_pos _) nonzero
    _ ≤ R (shell c (k+1)) * (a*x) := by rw [← mul_assoc]; exact mul_le_mul_of_nonneg_right e ax
    _ = a * (R (shell c (k+1)) * x) := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_left late ap

include ct s tr fine in
theorem prediction_escape (live : persistent u l w G) (j b : ℕ) :
    ∀ᶠ i in l, |(u i).beta| ≤ 1/64000 →
      R (b * Local.mesh (u i)) < w i^2 * power (u i) G j := by
  have idx : Tendsto index atTop atTop :=
    (tendsto_pow_atTop_atTop_of_one_lt (by decide : (1:ℕ) < 2)).comp (tendsto_add_atTop_nat 7)
  obtain ⟨n,hn⟩ := eventually_atTop.mp (idx.eventually (eventually_ge_atTop (b+1)))
  obtain ⟨m,⟨ε,p,h⟩,big⟩ := (live.and_eventually (eventually_ge_atTop (n+j+2))).exists
  obtain ⟨k,rfl⟩ := Nat.exists_eq_add_of_le' (show 2 ≤ m by omega)
  have pow : Tendsto R atTop atTop :=
    tendsto_pow_atTop_atTop_of_one_lt (by norm_num : (1:ℝ) < 2)
  filter_upwards [h,(pow.comp fine).eventually (eventually_gt_atTop (1/ε))] with i a lge small
  have g : 1 < R (Local.mesh (u i)) * (w i^2 * power (u i) G (k+2)) :=
    ((div_lt_iff₀ p).mp lge).trans_le (mul_le_mul_of_nonneg_left a (R_pos _).le)
  exact (one_escape (u i) (hn (k+1) (by omega)) (sq_nonneg _) (exponential ct s tr _ small k) g).trans_le
    (mul_le_mul_of_nonneg_left (power_anti ct _ (by omega)) (sq_nonneg _))

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (space : ∀ k, ∀ᶠ i in l, room (u i) k)

include ct space in
theorem oblique_persistent (live : Offset.Live p)
    (matchPair : ∀ k, Tendsto (fun i => w i^2 * bare G u 1 (index k) i)
      l (𝓝 (Offset.corr p Offset.unit 1 (R (k+7))))) :
    persistent u l w G := by
  obtain ⟨m,_,_,hm⟩ := Offset.endpoint p live
  have neg := (Offset.offset_limit p live Offset.unit_pos hm).1
  have pow : Tendsto R atTop atTop :=
    tendsto_pow_atTop_atTop_of_one_lt (by norm_num : (1:ℝ) < 2)
  apply Eventually.frequently
  filter_upwards [(pow.comp (tendsto_add_atTop_nat 7)).eventually neg] with k e
  let v := |Offset.corr p Offset.unit 1 (R (k+7))|
  have vp : 0 < v := abs_pos.mpr (ne_of_lt e)
  refine ⟨v/2,by positivity,?_⟩
  filter_upwards [(matchPair k).abs.eventually (lt_mem_nhds (show v/2 < v by linarith)),
    space k] with i t h
  apply t.le.trans
  rw [abs_mul,abs_of_nonneg (sq_nonneg _)]
  exact mul_le_mul_of_nonneg_left (pair_le ct _ k h) (sq_nonneg _)

include ct space in
theorem transverse_persistent (matchAxis : Transverse.matched p G u l w)
    (live : ∃ᶠ k in atTop, 0 < (p.u (R (k+8))).pair 0 0) :
    persistent u l w G := by
  refine live.mono fun k e => ⟨_,half_pos e,?_⟩
  filter_upwards [(matchAxis k).eventually (lt_mem_nhds (half_lt_self e)),
    space k] with i t h
  exact t.le.trans (mul_le_mul_of_nonneg_left
    ((le_abs_self _).trans (Transverse.lattice _ ct k h)) (sq_nonneg _))

#print axioms one_escape
#print axioms prediction_escape
#print axioms oblique_persistent
#print axioms transverse_persistent
end ObliqueWilson.Wave.Band
