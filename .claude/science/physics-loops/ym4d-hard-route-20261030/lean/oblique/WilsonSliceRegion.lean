import WilsonSlicePinsker

/-!
The Haar integral of a marginal over a smaller retained set is the
smaller marginal. The retained sets can use different depth maps.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time.Information
open Fold Wave

structure Region (N : ℕ) where
  d : Depth N
  k : ℕ → Bool

namespace Region
variable {N : ℕ} {G : GaugeModel} (A B : Region N)

def has (x : Site N) : Prop := A.k (A.d.r x)
def sub := ∀ x, A.has x → B.has x
def reads (f : Obs G N) := Kept A.d A.k f
abbrev join (U V : Field G N) := sew A.d A.k U V

theorem reads_mono {f : Obs G N} (h : A.sub B) (hf : A.reads f) : B.reads f := by
  intro U V
  apply Band.same_kept A.d hf
  intro x hx
  simp [sew,show B.k (B.d.r x) = true from h x hx]

variable [NeZero N] [SecondCountableTopology G.Carrier]

def avg (f : Obs G N) : Obs G N :=
  ⟨marginal A.d A.k f,marginal_cont A.d A.k f.continuous⟩

theorem reads_avg (f : Obs G N) : A.reads (A.avg f) :=
  marginal_kept A.d A.k f

theorem tower (h : A.sub B) (f : Obs G N) : A.avg (B.avg f) = A.avg f := by
  let ν := base G N
  ext U
  let g := fun p : Field G N × Field G N => f (B.join (A.join U p.1) p.2)
  have c : Continuous g := f.continuous.comp ((sew_cont B.d B.k).comp
    (((sew_cont A.d A.k).comp (continuous_const.prodMk continuous_fst)).prodMk continuous_snd))
  have e (V W : Field G N) : B.join (A.join U V) W = A.join U (B.join V W) := by
    funext x
    by_cases hx : A.k (A.d.r x)
    · simp [join,sew,hx,show B.k (B.d.r x) = true from h x hx]
    · simp [join,sew,hx]
  change (∫ V, ∫ W, g (V,W) ∂ν ∂ν) = ∫ V, f (A.join U V) ∂ν
  rw [← integral_prod g (integrable _ c)]
  simp only [g,e]
  rw [show (fun p : Field G N × Field G N => f (A.join U (B.join p.1 p.2))) =
      (fun p => f (A.join U (exchange B.d B.k p).1)) from rfl,
    exchange_int B.d B.k (fun p => f (A.join U p.1))]
  simpa [ν] using integral_fun_fst (μ := ν) (ν := ν) (fun V => f (A.join U V))

theorem extract (f g : Obs G N) (hg : A.reads g) :
    A.avg (f*g) = A.avg f * g := by
  ext U
  change (∫ V, f (A.join U V) * g (A.join U V) ∂base G N) = _ * _
  simp only [join,show ∀ V, g (sew A.d A.k U V) = g U from hg U,integral_mul_const]
  rfl

variable (ct : Continuous G.normalizedRealTrace) (β : ℝ)
def density : Obs G N := A.avg ⟨weight β,weight_cont ct β⟩

theorem pos (U : Field G N) : 0 < A.density ct β U :=
  marginal_pos A.d A.k (weight_cont ct β) (fun _ => Real.exp_pos _) U

def logD : Obs G N :=
  ⟨fun U => Real.log (A.density ct β U),
    (A.density ct β).continuous.log fun U => (A.pos ct β U).ne'⟩

theorem log_reads : A.reads (A.logD ct β) := by
  intro U V
  exact congrArg Real.log (marginal_kept A.d A.k (weight β) U V)

def entropy := ∫ U, A.logD ct β U ∂law G N β

#print axioms tower
#print axioms extract
#print axioms log_reads
end Region
end ObliqueWilson.Time.Information
