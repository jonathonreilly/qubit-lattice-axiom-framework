import WilsonTimeStep

/-!
Local comparison of coarse and unit differences on the range
where alternating signs hold, with explicit endpoint conditions.
-/
noncomputable section
open YangMills.Wilson
namespace ObliqueWilson.Time.Regular
open Fold

def Shape (f : ℕ → ℝ) (a b n : ℕ) :=
  ∀ p ≤ n, ∀ x, a ≤ x → x ≤ b → 0 ≤ diff f p x

theorem shape {N H : ℕ} [NeZero N] (per : N = 2*H)
    {G : GaugeModel} [SecondCountableTopology G.Carrier]
    (ct : Continuous G.normalizedRealTrace) (β : ℝ)
    (s : SymmTrace G) (cy : Cyclic G)
    {a b n : ℕ} (ha : 3 ≤ a) (fit : 2*b+n ≤ H) :
    Shape (values G N β) a b n := by
  intro p hp x l h
  exact sign per ct β s cy p x (by omega) (by omega)

variable {f : ℕ → ℝ} {a b n : ℕ} (S : Shape f a b n)
include S

theorem Shape.desc {p x y : ℕ} (pn : p < n) (lo : a ≤ x) (le : x ≤ y) (hi : y ≤ b) :
    diff f p y ≤ diff f p x := by
  induction y,le using Nat.le_induction with
  | base => exact le_rfl
  | succ y xy ih =>
    exact (sub_nonneg.mp (S (p+1) pn y (lo.trans xy) (by omega))).trans (ih (by omega))

theorem Shape.bound {p x h : ℕ} (pn : p < n) (lo : a ≤ x) (hi : x+p*h ≤ b) :
    (h:ℝ)^p * diff f p (x+p*h) ≤ block f h p x ∧
      block f h p x ≤ (h:ℝ)^p * diff f p x :=
  control f h p x (fun _ u v => ⟨S.desc pn (lo.trans u) v hi,S.desc pn lo u (v.trans hi)⟩)

theorem Shape.coarse {p x h : ℕ} (pn : p < n) (lo : a ≤ x) (hi : x+p*h ≤ b) :
    0 ≤ block f h p x ∧ block f h p x ≤ f x := by
  induction p generalizing x with
  | zero => exact ⟨S 0 pn.le x lo (by omega),le_rfl⟩
  | succ p ih =>
    have pos := mul_nonneg (by positivity : (0:ℝ) ≤ (h:ℝ)^(p+1))
      (S (p+1) pn.le _ (by omega) hi)
    refine ⟨pos.trans (S.bound pn lo hi).1,?_⟩
    rw [Nat.succ_mul] at hi
    exact (sub_le_self _ (ih (by omega) (show a ≤ x+h by omega) (by omega)).1).trans
      (ih (by omega) lo (by omega)).2

#print axioms shape
#print axioms Shape.desc
#print axioms Shape.bound
#print axioms Shape.coarse
end ObliqueWilson.Time.Regular
