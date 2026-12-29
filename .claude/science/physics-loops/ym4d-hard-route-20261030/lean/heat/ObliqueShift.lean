import ObliqueCut
import OffsetRaw

/-!
A finite sufficient condition on a prediction from the two diagonal
cuts. The overlap and second-difference estimates are hypotheses.
-/
noncomputable section
open scoped RealInnerProductSpace
open Filter Finset Offset Topology
namespace Oblique

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℝ H]

structure Orbit (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] where
  u : ℕ → H
  same : ∀ i, ‖u i‖ = ‖u 0‖
  translate : ∀ i, ‖u (i+1)-u i‖ = ‖u 1-u 0‖

namespace Orbit
variable (v : Orbit H)

def size := ‖v.u 0‖^2
def overlap (i : ℕ) := ⟪v.u 0,v.u i⟫
def first := ‖v.u 1-v.u 0‖^2
def second := ‖(v.u 2-v.u 1)-(v.u 1-v.u 0)‖^2
def score (n : ℝ) := n^2*(v.overlap 1-v.overlap 2)-critical*v.overlap 1

theorem separation (i : ℕ) : ‖v.u i-v.u 0‖^2 = 2*(v.size - v.overlap i) := by
  rw [norm_sub_sq_real, v.same i,real_inner_comm]
  unfold size overlap
  ring

theorem identity (n : ℝ) :
    2*v.score n = (3*n^2+critical)*v.first - n^2*v.second - 2*critical*v.size := by
  have e : v.second = 4*v.first - ‖v.u 2-v.u 0‖^2 := by
    have b : (v.u 2-v.u 1)+(v.u 1-v.u 0) = v.u 2-v.u 0 := sub_add_sub_cancel _ _ _
    rw [second,← b,norm_sub_sq_real,norm_add_sq_real, v.translate 1,first]
    ring
  have a : v.first = 2*(v.size-v.overlap 1) := v.separation 1
  rw [e,v.separation 2,a,score]
  ring

theorem path (k : ℕ) : 2*(v.size-v.overlap k) ≤ (k:ℝ)^2*v.first := by
  have b : ‖v.u k-v.u 0‖ ≤ k*‖v.u 1-v.u 0‖ := by
    induction k with
    | zero => simp
    | succ i ih =>
      have h := norm_add_le (v.u (i+1)-v.u i) (v.u i-v.u 0)
      rw [sub_add_sub_cancel,v.translate i] at h
      rw [Nat.cast_succ]
      linarith only [h,ih]
  rw [← v.separation,first,← mul_pow]
  exact pow_le_pow_left₀ (norm_nonneg _) b _

def Test (n : ℕ) :=
  (∃ k : ℕ, 6*k ≤ n ∧ 5*v.overlap k ≤ v.size) ∧ 4*v.second ≤ v.first

theorem margin {n : ℕ} (h : v.Test n) : 2*v.size ≤ v.score n := by
  obtain ⟨⟨k,hk,hv⟩,sm⟩ := h
  have a : (6:ℝ)*k ≤ n := by exact_mod_cast hk
  have f : 0 ≤ v.first := sq_nonneg _
  have b := mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (by positivity) a 2) f
  have e := v.identity n
  unfold critical at e
  have s : 0 ≤ v.size := sq_nonneg _
  linarith only [v.path k,b,hv,s,e,f,mul_le_mul_of_nonneg_left sm (sq_nonneg (n:ℝ))]
/-- A test that must hold already for k=1 would be inconsistent
for a nonzero mark. Only impose the test after a fixed initial segment. -/
theorem obstruction (e : 4*v.second ≤ v.first) : 4*v.first ≤ v.size := by
  let w := (v.u 2-v.u 1)-(v.u 1-v.u 0)
  have a := congrArg (fun r : ℝ => r^2) (v.translate 1)
  change ‖v.u 2-v.u 1‖^2 = ‖v.u 1-v.u 0‖^2 at a
  have b : ⟪w,v.u 1⟫ = -v.first := by
    unfold w first
    simp only [inner_sub_left,real_inner_self_eq_norm_sq,norm_sub_sq_real,
      v.same 2,v.same 1,real_inner_comm (v.u 0) (v.u 1)] at a ⊢
    linarith only [a]
  have c := real_inner_mul_inner_self_le w (v.u 1)
  rw [b,real_inner_self_eq_norm_sq,real_inner_self_eq_norm_sq,v.same 1] at c
  change -v.first * -v.first ≤ v.second * v.size at c
  have nn : 0 ≤ v.size := sq_nonneg _
  have f : 0 ≤ v.first := sq_nonneg _
  by_cases z : v.first = 0
  · simpa [z] using nn
  apply le_of_mul_le_mul_left _ (lt_of_le_of_ne f (Ne.symm z))
  linarith only [mul_le_mul_of_nonneg_right e nn,c]

theorem start {n : ℕ} (pos : 0 < v.size) (h : v.Test n) : 18 ≤ n := by
  obtain ⟨⟨k,hk,small⟩,sm⟩ := h
  by_contra! low
  have t : (k:ℝ) ≤ 2 := by exact_mod_cast (by omega : k ≤ 2)
  have f : 0 ≤ v.first := sq_nonneg _
  linarith only [mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (by positivity) t 2) f,
    v.obstruction sm,small,v.path k,pos]
end Orbit

variable {K : Type*} [NormedAddCommGroup K] [InnerProductSpace ℝ K]

/-- One signed insertion Y, with the straight and rotated readings
normalized by their respective partitions. -/
theorem transport (v : Orbit H) (p : Cut K) (a : K) (n : ℕ)
    (glue : p.rotated a = v.score n) (e : v.Test n) :
    2*v.size ≤ p.straight a + Real.sqrt ((p.R^2-1)*p.tail a) := by
  have c := p.compare a
  rw [show (p.straight a - p.rotated a)^2 = (p.rotated a - p.straight a)^2 by ring] at c
  linarith only [glue,v.margin e,Real.le_sqrt_of_sq_le c]

/-- A single comparison of the whole sum allows cancellations in
the seam variance across all selected displacements. -/
theorem aggregate (p : Cut K) (a : K) (v : ℕ → Orbit H) (m n : ℕ)
    (glue : p.rotated a = ∑ j ∈ Ico (m+1) (n+1), ((j:ℝ)+16)^7 * (v j).score j)
    (pass : ∀ j ∈ Ico (m+1) (n+1), (v j).Test j)
    (price : (p.R^2-1)*p.tail a ≤
      (2*∑ j ∈ Ico (m+1) (n+1), ((j:ℝ)+16)^7 * (v j).size)^2) :
    0 ≤ p.straight a := by
  have g : 2 * (∑ j ∈ Ico (m+1) (n+1), ((j:ℝ)+16)^7 * (v j).size) ≤ p.rotated a := by
    rw [glue,mul_sum]
    apply sum_le_sum
    intro j hj
    rw [mul_left_comm]
    exact mul_le_mul_of_nonneg_left ((v j).margin (pass j hj)) (by positivity)
  have z : 0 ≤ ∑ j ∈ Ico (m+1) (n+1), ((j:ℝ)+16)^7 * (v j).size :=
    sum_nonneg fun j _ => mul_nonneg (by positivity) (sq_nonneg _)
  have c := (p.compare a).trans price
  by_contra! neg
  nlinarith only [c,g,z,neg]

/-- Matching at each fixed displacement supports subtracting any
fixed initial segment before testing the signs. -/
theorem gap {ι α : Type*} [MeasurableSpace α] {l : Filter ι}
    {f g : ℕ → ι → ℝ} {p : FaceRay.Data α} (ch : Channels p)
    (matching : Common p l f g) (m : ℕ)
    (q : ℕ → ι → Cut K) (a : ℕ → ι → K) (v : ℕ → ι → ℕ → Orbit H)
    (h : ∃ᶠ n in atTop, ∃ᶠ i in l,
      (q n i).straight (a n i) = raw f g n i - raw f g m i ∧
      (q n i).rotated (a n i) = (∑ j ∈ Ico (m+1) (n+1),
        ((j:ℝ)+16)^7 * (v n i j).score j) ∧
      (∀ j ∈ Ico (m+1) (n+1), (v n i j).Test j) ∧
      ((q n i).R^2-1)*(q n i).tail (a n i) ≤
        (2*∑ j ∈ Ico (m+1) (n+1), ((j:ℝ)+16)^7 * (v n i j).size)^2)
    {A : StressCharge.Axis} {D : ℕ} (charge : StressCharge.Rotation A D) (enough : 20 ≤ D)
    (curl : ∀ t, 0 < t → A.signal t = (p.u t).H) : StressCharge.Gap A := by
  obtain ⟨w,hw⟩ := matching
  have lim (n : ℕ) : Tendsto (fun i => w i ^ 2 * raw f g n i) l
      (𝓝 (total p unit n)) := by
    have one (j : ℕ) (hj : j ∈ Ico 7 (n+1)) :
        Tendsto (fun i => ((j:ℝ)+16)^7 *
          ((j:ℝ)^2*(w i^2*g j i - w i^2*f j i) + critical*(w i^2*f j i))) l
          (𝓝 (((j:ℝ)+16)^7 * Offset.score p unit j)) := by
      have j7 := (mem_Ico.mp hj).1
      obtain ⟨x,y⟩ := hw j (by omega)
      exact (((y.sub x).const_mul _).add (x.const_mul _)).const_mul _
    apply (tendsto_finsetSum _ one).congr'
    filter_upwards with i
    rw [raw,mul_sum]
    exact sum_congr rfl fun j _ => by ring
  apply full_gap p ch (B := total p unit m) _ charge enough curl
  apply h.mono
  intro n freq
  by_contra! bad
  apply freq
  filter_upwards [((lim n).sub (lim m)).eventually (gt_mem_nhds (sub_neg.mpr bad))] with i hi
  rintro ⟨x,y,z,b⟩
  have good := aggregate (q n i) (a n i) (v n i) m n y z b
  rw [x] at good
  rw [← mul_sub] at hi
  exact (not_lt.mpr (mul_nonneg (sq_nonneg _) good)) hi

#print axioms Orbit.identity
#print axioms Orbit.path
#print axioms Orbit.margin
#print axioms Orbit.obstruction
#print axioms Orbit.start
#print axioms transport
#print axioms aggregate
#print axioms gap
end Oblique
