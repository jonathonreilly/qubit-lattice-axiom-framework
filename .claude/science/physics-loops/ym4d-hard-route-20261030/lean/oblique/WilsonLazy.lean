import WilsonSums
import WilsonProject

/-!
Positive moments for the average of the identity and an isometry.
The walk has an explicit inverse, so finite Laurent polynomials
can be used on continuous fields without a completion.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Wave
variable {N : ℕ} {G : GaugeModel} [NeZero N] [SecondCountableTopology G.Carrier]
  (μ : Measure (Field G N)) [IsFiniteMeasure μ]

abbrev Op (G : GaugeModel) (N : ℕ) := Module.End ℝ (Obs G N)
def adj (A B : Op G N) := ∀ f g, test μ (A f) g = test μ f (B g)

variable {μ} {A B C D : Op G N}

theorem adj.mul (h : adj μ A B) (k : adj μ C D) : adj μ (A*C) (D*B) :=
  fun f g => (h (C f) g).trans (k f (B g))

theorem adj.pow (h : adj μ A B) (j : ℕ) : adj μ (A^j) (B^j) := by
  induction j with
  | zero => exact fun f g => by simp
  | succ j ih => rw [pow_succ A,pow_succ' B]; exact ih.mul h

theorem adj.rev (h : adj μ A B) : adj μ B A :=
  fun f g => (symmetry μ _ _).trans ((h g f).symm.trans (symmetry μ _ _))

theorem adj.sums (h : adj μ A A) (n : ℕ) : adj μ (Wave.sums A n) (Wave.sums A n) := by
  intro f g
  rw [symmetry]
  simp only [Wave.sums,LinearMap.sum_apply,map_sum]
  exact Finset.sum_congr rfl fun j _ => (symmetry μ _ _).trans (h.pow j f g)

variable (μ) (T S : Op G N)
def half (T : Op G N) := (1/2:ℝ) • (1+T)
def lazyStep := half S * half T

structure InversePair : Prop where
  iso : ∀ f, (square μ).q (T f) = (square μ).q f
  left : S * T = 1
  right : T * S = 1

variable {μ T S} (h : InversePair μ T S)
include h

theorem InversePair.reverse : InversePair μ S T where
  left := h.right
  right := h.left
  iso f := by rw [← h.iso (S f),← Module.End.mul_apply,h.right,Module.End.one_apply]

theorem InversePair.test_eq (f g : Obs G N) : test μ (T f) (T g) = test μ f g := by
  have e := h.iso (f+g)
  have plus (v w : Obs G N) :
      (square μ).q (v+w) = (square μ).q v + (square μ).q w + 2 * test μ v w := by
    change test μ (v+w) (v+w) = test μ v v + test μ w w + 2 * test μ v w
    rw [map_add,symmetry _ (v+w) v,symmetry _ (v+w) w,map_add,map_add,symmetry μ w v]
    ring
  rw [map_add,plus,plus,h.iso,h.iso] at e
  linarith

theorem InversePair.half_adj : adj μ (half T) (half S) := by
  intro f g
  have e : test μ (T f) g = test μ f (S g) := by
    have t := h.test_eq f (S g)
    rw [← Module.End.mul_apply,h.right,Module.End.one_apply] at t
    exact t
  rw [symmetry]
  simp only [half,LinearMap.smul_apply,LinearMap.add_apply,Module.End.one_apply,map_smul,map_add]
  rw [symmetry μ g f,symmetry μ g (T f),e]

theorem InversePair.self : adj μ (lazyStep T S) (lazyStep T S) :=
  h.half_adj.rev.mul h.half_adj

theorem InversePair.moment_sq (f : Obs G N) (j : ℕ) :
    moment (lazyStep T S) f (test μ f) j = (square μ).q (((half T)^j) f) := by
  have c : Commute (half S) (half T) := by
    change half S * half T = half T * half S
    simp only [half,smul_mul_assoc,mul_smul_comm,add_mul,mul_add,one_mul,mul_one,h.left,h.right]
    abel
  rw [moment,lazyStep,c.mul_pow,Module.End.mul_apply]
  exact (h.half_adj.pow j f (((half T)^j) f)).symm

theorem InversePair.decreasing (f : Obs G N) :
    Antitone (moment (lazyStep T S) f (test μ f)) := by
  apply antitone_nat_of_succ_le
  intro n
  rw [h.moment_sq,h.moment_sq,pow_succ',Module.End.mul_apply]
  have a := contraction T (square μ) h.iso 1 (((half T)^n) f)
  simpa only [avg,pow_zero,pow_one,mul_one,half] using a

#print axioms InversePair.self
#print axioms InversePair.moment_sq
#print axioms InversePair.decreasing
end ObliqueWilson.Wave
