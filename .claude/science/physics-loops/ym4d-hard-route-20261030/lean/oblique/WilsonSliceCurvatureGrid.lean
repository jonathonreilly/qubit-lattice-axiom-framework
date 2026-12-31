import WilsonSliceCurvatureWall

/-!
Measure time in multiples of the first physical spacing. Matching
will only be needed at powers of two.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Curvature
open Fold Wave ObliqueWilson.Time.Dyadic

variable (c : Cutoff)

def atTime (i : ℕ) := i*shell c 0

theorem multiple (m : ℕ) : atTime c (2^m) = shell c m := by
  simp only [atTime,shell,index,Nat.zero_add,pow_add]
  ring

theorem order {i j : ℕ} (le : i ≤ j) : atTime c i ≤ atTime c j :=
  Nat.mul_le_mul_right _ le

theorem early {i : ℕ} (h : 1 ≤ i) : 3 ≤ atTime c i := by
  have he : 3 ≤ atTime c 1 := by rw [atTime,one_mul]; have := start c; omega
  exact he.trans (order c h)

theorem space {m i : ℕ} (h : room c (m+1)) (le : i ≤ 2^m+1) :
    2*atTime c i+3 ≤ half c := by
  have b : 1 ≤ (2:ℕ)^m := one_le_pow₀ (by decide)
  have a := order c (show i ≤ 2^(m+1) by rw [pow_succ]; omega)
  rw [multiple] at a
  have := fit c h
  omega

def sample (G : GaugeModel) (i : ℕ) := corr G (periodN c) c.beta (2*atTime c i)

theorem match_entry (G : GaugeModel) (m : ℕ) :
    sample c G (2^m) = entry c G m m := by rw [sample,multiple,entry,two_mul]

theorem match_series (G : GaugeModel) (m : ℕ) :
    samples (sample c G) m = Dyadic.series c G (m+1) := by
  simp only [samples,match_entry,Dyadic.series,Dyadic.diag]

def probeAt {G : GaugeModel} (g : ℕ → Obs G (periodN c)) (i : ℕ) :=
  evidence c.beta (g i) (atTime c (i-1)) (atTime c (i+1))

variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)
  {m : ℕ} (h : room c (m+1))

include ct s cy h

theorem falling {n : ℕ} (p : 1 ≤ n) (l : n ≤ 2^m+1) : falls (sample c G) n := by
  constructor
  · have r := space c h l
    exact corr_nn ct c.beta s cy (period_eq c) ⟨early c p,by omega⟩
  intro i j ip le jn
  have v := order c le
  have r := space c h (jn.trans l)
  exact lower_time ct c.beta s cy (period_eq c) (early c ip) v (by omega)

theorem detected (g : ℕ → Obs G (periodN c)) (test : ∀ i, wall (g i)) :
    ∀ i ∈ Ico 5 (2^m+1), probeAt c g i ≤ diff (sample c G) i := by
  intro i hi
  obtain ⟨lo,up⟩ := mem_Ico.mp hi
  have a : Ready (half c) (atTime c (i-1)) :=
    ⟨early c (by omega),by have := space c h (by omega : i-1 ≤ 2^m+1); omega⟩
  have b : Ready (half c) (atTime c (i+1)) :=
    ⟨early c (by omega),by have := space c h (by omega : i+1 ≤ 2^m+1); omega⟩
  have mid : atTime c (i-1) + atTime c (i+1) = 2*atTime c i := by
    unfold atTime
    rw [← Nat.add_mul,show i-1+(i+1)=2*i by omega,Nat.mul_assoc]
  have v := bounds ct s cy c.beta (period_eq c) a b (test i)
  rw [mid] at v
  exact v

#print axioms multiple
#print axioms match_series
#print axioms falling
#print axioms detected
end ObliqueWilson.Time.Curvature
