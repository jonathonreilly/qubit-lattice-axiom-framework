import WilsonTimeOrder
import WilsonTransversePeak

/-!
Each dyadic predictor reads the same planes. The shell construction
ensures that every mixed distance is even, so the corresponding
expectation is nonnegative. Bound it at the preceding dyadic scale.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time.Dyadic
open Fold Wave
open Wave.Band.Transverse

variable (c : Cutoff)

def half := c.L^(c.m+c.K)

theorem period_eq : periodN c = 2*half c := rfl

theorem fit {k : ℕ} (ok : room c k) : 2*shell c k + 3 ≤ half c := by
  have h := Nat.mul_le_mul_left (c.L^c.K) ok
  have v : 0 < c.L^c.K := pow_pos (NeZero.pos _) _
  rw [half,pow_add,Nat.mul_comm (c.L^c.m)]
  rw [Nat.mul_add,← Nat.mul_assoc,Nat.mul_comm _ 5,Nat.mul_assoc] at h
  unfold shell
  omega

theorem ready {k : ℕ} (ok : room c k) : Ready (half c) (shell c k) :=
  ⟨(start c).trans_le ((growing c).monotone (Nat.zero_le _)),by have := fit c ok; omega⟩

theorem even (k : ℕ) : ∃ n, shell c k = 2*n := by
  refine ⟨c.L^c.K * 2^(k+6),?_⟩
  rw [shell,index,pow_succ]
  ring

theorem double (k : ℕ) : shell c (k+1) = 2*shell c k := by
  rw [shell,shell,index,index,show k+1+7=k+7+1 by omega,pow_succ]
  ring

variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)

open scoped Classical in
def vector (k : ℕ) : Obs G (periodN c) :=
  if h : room c k then
    aligned (period_eq c) (ready c h) ct c.beta else 0

def entry (G : GaugeModel) (j k : ℕ) :=
  corr G (periodN c) c.beta (shell c j + shell c k)

omit [SecondCountableTopology G.Carrier] in
theorem diagonal (k : ℕ) :
    entry c G k k = pair G c.beta (location c k) := by
  rw [entry,← two_mul]
  rfl

include ct s cy

theorem inner [IsProbabilityMeasure (law G (periodN c) c.beta)]
    {j k : ℕ} (a : room c j) (b : room c k) :
    test (law G (periodN c) c.beta) (vector c ct j) (vector c ct k) = entry c G j k := by
  rw [vector,vector,dif_pos a,dif_pos b]
  exact gram (period_eq c) (ready c a) (ready c b) ct c.beta s cy

theorem positive {j k : ℕ} (a : room c j) (b : room c k) : 0 ≤ entry c G j k := by
  obtain ⟨u,h⟩ := even c j
  obtain ⟨v,l⟩ := even c k
  have x := ready c a
  have y := ready c b
  unfold Ready at x y
  rw [entry,h,l,← Nat.mul_add]
  exact corr_nn ct c.beta s cy (period_eq c) ⟨by omega,by omega⟩

theorem previous {j k : ℕ} (a : j < k+1) (b : room c (k+1)) :
    entry c G j (k+1) ≤ entry c G k k := by
  have h := (growing c).monotone (show j ≤ k by omega)
  have x := (start c).trans_le ((growing c).monotone (Nat.zero_le k))
  have y := fit c b
  rw [double] at y
  obtain ⟨u,r⟩ := even c j
  rw [entry,entry,double,r,← Nat.mul_add,← two_mul]
  exact lower_time ct c.beta s cy (period_eq c) x (by omega) (by omega)

#print axioms fit
#print axioms inner
#print axioms positive
#print axioms previous
end ObliqueWilson.Time.Dyadic
