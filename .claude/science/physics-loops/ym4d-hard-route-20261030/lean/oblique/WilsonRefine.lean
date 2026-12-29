import WilsonDecay
import WilsonBox

/-!
A limit check. If one live heat law matches the same normalized
pair at every dyadic separation, remaining at very small |β| on
late grids would require a superexponential square normalization.
-/
noncomputable section
open YangMills.Wilson Filter Topology StressCharge MeasureTheory
namespace ObliqueWilson.Local
open Fold

def mesh (c : Cutoff) := c.L^c.K

variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1)
  (symm : SymmTrace G)
include ct tr symm

theorem lattice (c : Cutoff) (k : ℕ) (ok : room c k) (small : |c.beta| ≤ 1/64000)
    (b : ℕ) (large : b+1 ≤ index k) (w : ℝ) (low : w^2 ≤ R (b * mesh c)) :
    |w^2 * pair G c.beta (site c 1 (index k))| ≤ 128000 / R (mesh c) := by
  let y := site c 1 (index k)
  let d := box (periodN c)
  have a : b * mesh c + mesh c ≤ d.r y := by
    rw [← Nat.succ_mul]
    have r : shell c k ≤ d.r y :=
      (show shell c k ≤ 2 * shell c k by omega).trans ((separate c k ok).trans (component y 0))
    exact (Nat.mul_le_mul_right (mesh c) large).trans
      ((Nat.mul_comm _ (mesh c)).le.trans r)
  have u : R (b * mesh c) * R (mesh c) ≤ R (d.r y) := by
    unfold R
    rw [← pow_add]
    exact pow_le_pow_right₀ (by norm_num) a
  rw [abs_mul,abs_of_nonneg (sq_nonneg _)]
  refine (mul_le_mul low (exponential d y ct tr symm small) (abs_nonneg _) (R_pos _).le).trans ?_
  change R (b * mesh c) * (128000 / R (d.r y)) ≤ _
  rw [← mul_div_assoc,div_le_div_iff₀ (R_pos _) (R_pos _)]
  linarith only [u]

theorem escape {α ι : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
    (live : Offset.Live p) {l : Filter ι} (u : ι → Cutoff) (w : ι → ℝ)
    (fine : Tendsto (fun i => mesh (u i)) l atTop)
    (grow : ∀ k, ∀ᶠ i in l, room (u i) k)
    (matchPair : ∀ k, Tendsto (fun i => w i^2 * bare G u 1 (index k) i)
      l (𝓝 (Offset.corr p Offset.unit 1 (R (k+7))))) (b : ℕ) :
    ∀ᶠ i in l, |(u i).beta| ≤ 1/64000 → R (b * mesh (u i)) < w i^2 := by
  obtain ⟨m,_,_,hm⟩ := Offset.endpoint p live
  have neg := (Offset.offset_limit p live Offset.unit_pos hm).1
  have pow : Tendsto R atTop atTop :=
    tendsto_pow_atTop_atTop_of_one_lt (by norm_num : (1:ℝ) < 2)
  have idx : Tendsto index atTop atTop :=
    (tendsto_pow_atTop_atTop_of_one_lt (by decide : (1:ℕ) < 2)).comp (tendsto_add_atTop_nat 7)
  obtain ⟨k,large,h⟩ := ((idx.eventually (eventually_ge_atTop (b+1))).and
    ((pow.comp (tendsto_add_atTop_nat 7)).eventually neg)).exists
  let v := |Offset.corr p Offset.unit 1 (R (k+7))|
  have vp : 0 < v := abs_pos.mpr (ne_of_lt h)
  have hit := (matchPair k).abs.eventually (lt_mem_nhds (show v/2 < v by linarith))
  have last := (pow.comp fine).eventually (eventually_gt_atTop (128000 / (v/2)))
  filter_upwards [grow k,hit,last] with i ok e t small
  by_contra! low
  have x : 128000 / R (mesh (u i)) < v/2 :=
    (div_lt_iff₀ (R_pos _)).mpr (by
      rw [mul_comm]
      exact (div_lt_iff₀ (by positivity : 0 < v/2)).mp t)
  exact (not_le.mpr e) ((lattice ct tr symm (u i) k ok small b large (w i) low).trans x.le)

#print axioms lattice
#print axioms escape
end ObliqueWilson.Local
