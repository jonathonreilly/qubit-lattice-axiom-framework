import WilsonTimeInkPair

/-!
Even steps in a circle of length N. The formula for a
difference retains both arcs, no matter which is longer.
-/
noncomputable section
namespace ObliqueWilson.Time.Ink
open Regular

def read (r : ℝ) (N t : ℕ) := pair r (2*t-1) (N-2*t-1)
def amplitude (r : ℝ) (N : ℕ) := ((1-r)/4)^2 / (1+r^N)

theorem read_eq (r : ℝ) (N t : ℕ) (lo : 1 ≤ t) (hi : 2*t < N) :
    read r N t = amplitude r N * (r^(2*t-1)+r^(N-2*t-1)) := by
  rw [read,correlation,show 2*t-1+(N-2*t-1)+2=N by omega,amplitude]
  ring

theorem formula (r : ℝ) (N t p : ℕ) (lo : 1 ≤ t) (hi : 2*(t+p) < N) :
    diff (read r N) p t = amplitude r N * (1-r^2)^p *
      (r^(2*t-1) + (-1:ℝ)^p * r^(N-2*(t+p)-1)) := by
  induction p generalizing t with
  | zero => simpa [diff] using read_eq r N t lo hi
  | succ p ih =>
    change diff (read r N) p t - diff (read r N) p (t+1) = _
    rw [ih t lo (by omega),ih (t+1) (by omega) (by omega),
      show 2*(t+1)-1=2*t-1+2 by omega,show t+1+p=t+(p+1) by omega,
      show N-2*(t+p)-1=N-2*(t+(p+1))-1+2 by omega,pow_add r (2*t-1),pow_add r (N-2*(t+(p+1))-1) 2,
      pow_succ (1-r^2),pow_succ (-1:ℝ)]
    ring

theorem cost_eq (r : ℝ) (N t : ℕ) (lo : 1 ≤ t) (hi : 2*(t+8) < N) :
    localCost (read r N) t = amplitude r N * ((t:ℝ)*(1-r^2))^8 *
      (r^(2*t-1) + r^(N-2*(t+8)-1)) := by
  rw [localCost,formula r N t 8 lo hi,mul_pow]
  ring

theorem cost_pos {r : ℝ} (rp : 0 < r) {N t : ℕ} (lo : 1 ≤ t) (hi : 2*(t+8) < N) :
    0 ≤ localCost (read r N) t := by
  rw [cost_eq r N t lo hi,amplitude]
  positivity

#print axioms formula
#print axioms cost_eq
#print axioms cost_pos
end ObliqueWilson.Time.Ink
