import WilsonSliceFlowStep

/-!
At most one increment of the moment sequence and a difference
of slopes survive summation. No contraction premise on the transfer.
-/
noncomputable section
namespace ObliqueWilson.Time.Flow

variable (u : ℕ → ℝ) (cv : ∀ i, 2*u (i+1) ≤ u i + u (i+2))
  {L : ℕ} {M : ℝ} (nn : ∀ i, 0 ≤ u i) (cap : ∀ i, i ≤ 4*L+2 → u i ≤ M)
include cv

theorem slope (i n : ℕ) :
    n*(u (i+1)-u i) ≤ u (i+n)-u i := by
  have h (k : ℕ) : u (i+1)-u i ≤ u (i+k+1)-u (i+k) := by
    induction k with
    | zero => exact le_rfl
    | succ k ih =>
      rw [← add_assoc i k 1]
      linarith only [cv (i+k),ih]
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Nat.cast_succ,← add_assoc i n 1]
    linarith only [h n,ih]

theorem sum_edges (E : ℕ → ℝ) {X : ℝ} (pl : 0 < L)
    (step : ∀ i j, 0 < i → i+j+2=4*L →
      X ≤ 2*(E i-E (i+2))+(u (j+2)-2*u (j+1)+u j)/2) :
    L*X ≤ 2*(E L-E (3*L))+
      ((u (3*L+1)-u (3*L))-(u (L+1)-u L))/2 := by
  have h (n : ℕ) (hn : n ≤ L) :
      n*X ≤ 2*(E (3*L-2*n)-E (3*L)) +
        ((u (L+2*n+1)-u (L+2*n))-(u (L+1)-u L))/2 := by
    induction n with
    | zero => simp
    | succ n ih =>
      let j := L+2*n
      let i := 3*L-2*(n+1)
      have a := step i j (by unfold i; omega) (by unfold i j; omega)
      have b := ih (by omega)
      rw [show 3*L-2*n = i+2 by unfold i; omega] at b
      rw [Nat.cast_succ,show L+2*(n+1) = j+2 by unfold j; omega]
      change ((n:ℝ)+1)*X ≤ 2*(E i-E (3*L)) + ((u (j+2+1)-u (j+2))-(u (L+1)-u L))/2
      change (n:ℝ)*X ≤ 2*(E (i+2)-E (3*L)) + ((u (j+1)-u j)-(u (L+1)-u L))/2 at b
      linarith only [a,b,cv (j+1)]
  simpa only [show 3*L-2*L=L by omega,show L+2*L=3*L by omega] using h L le_rfl

include nn cap

theorem sum_bound (E : ℕ → ℝ) {d v A : ℝ} (pl : 0 < L)
    (step : ∀ i j, 0 < i → i+j+2=4*L →
      d*v ≤ 2*d^2*M+2*(E i-E (i+2))+4*(u (2*L+1)-u (2*L))+
        (u (j+2)-2*u (j+1)+u j)/2)
    (first : E L ≤ A*M+1) (last : -M ≤ E (3*L)) (hm : 1 ≤ M) :
    L*(d*v) ≤ 2*L*d^2*M+2*A*M+10*M := by
  have a := sum_edges u cv E (X:=d*v-2*d^2*M-4*(u (2*L+1)-u (2*L))) pl
    (fun i j p e => by linarith only [step i j p e])
  linarith only [a,first,last,hm,cap (3*L+1) (by omega),nn (3*L),nn (L+1),cap L (by omega),
    slope u cv (2*L) L,cap (2*L+L) (by omega),nn (2*L)]

#print axioms slope
#print axioms sum_edges
#print axioms sum_bound
end ObliqueWilson.Time.Flow
