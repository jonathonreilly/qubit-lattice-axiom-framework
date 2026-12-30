import WilsonTimeOrder

/-!
The alternating time differences use steps of two lattice sites.
The squared norm of an order-p vector difference gives the
order-2p scalar difference exactly, including the periodic image.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time.Regular
open Fold Wave

def diff (f : ℕ → ℝ) : ℕ → ℕ → ℝ
  | 0 => f
  | p+1 => fun k => diff f p k - diff f p (k+1)

variable {N H : ℕ} [NeZero N] (per : N = 2*H)
  {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)
  (s : SymmTrace G) (cy : Cyclic G)

def values (G : GaugeModel) (N : ℕ) [NeZero N] (β : ℝ) (t : ℕ) := corr G N β (2*t)

open scoped Classical in
def shift : ℕ → ℕ → Obs G N
  | 0 => fun a => if h : Ready H a then aligned per h ct β else 0
  | p+1 => fun a => shift p a - shift p (a+2)

include s cy in
theorem product [IsProbabilityMeasure (law G N β)] (p q a b i : ℕ)
    (ha : 3 ≤ a) (hb : 3 ≤ b) (fa : a+2*p+3 ≤ H) (fb : b+2*q+3 ≤ H)
    (e : a+b = 2*i) :
    test (law G N β) (shift per ct β p a) (shift per ct β q b) =
      diff (values G N β) (p+q) i := by
  induction p generalizing a i with
  | zero =>
    rw [Nat.zero_add]
    induction q generalizing b i with
    | zero =>
      have x : Ready H a := ⟨ha,by omega⟩
      have y : Ready H b := ⟨hb,by omega⟩
      simp only [shift,dif_pos x,dif_pos y]
      rw [gram per x y ct β s cy,e]
      rfl
    | succ q ih =>
      simp only [shift.eq_2, map_sub]
      rw [ih (b:=b) (i:=i) hb (by omega) e,
        ih (b:=b+2) (i:=i+1) (by omega) (by omega) (by omega)]
      rfl
  | succ p ih =>
    simp only [shift.eq_2]
    rw [symmetry,map_sub,symmetry _ _ (shift per ct β p a),
      symmetry _ _ (shift per ct β p (a+2)),ih a i ha (by omega) e,
      ih (a+2) (i+1) (by omega) (by omega) (by omega),
      show p+1+q=p+q+1 by omega]
    rfl

include per ct s cy in
theorem even (p a : ℕ) (ha : 3 ≤ a) (fa : a+2*p+3 ≤ H) :
    0 ≤ diff (values G N β) (2*p) a := by
  let := probability (N := N) G ct β
  rw [two_mul,← product per ct β s cy p p a a a ha ha fa fa (by omega)]
  exact (square _).pos _

include per ct in
theorem reverse (p a b : ℕ) (e : a+b+p = H) :
    diff (values G N β) p a = (-1:ℝ)^p * diff (values G N β) p b := by
  induction p generalizing a b with
  | zero =>
    rw [diff,pow_zero,one_mul,values,values,show 2*a=N-2*b by omega]
    exact reverse_corr ct β _ (by omega)
  | succ p ih =>
    simp only [diff.eq_2]
    rw [pow_succ,ih a (b+1) (by omega),ih (a+1) b (by omega)]
    ring

#print axioms product
#print axioms even
#print axioms reverse
end ObliqueWilson.Time.Regular
