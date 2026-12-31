import WilsonSliceOrbit

/-!
Propagate the absolute difference to the two times to be compared.
Integrate the row inequalities, keeping the unnormalized mass change.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Flow
open Fold Wave Transfer

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]

open scoped Classical

def ratio (f b : Obs G N) (U : PairKernel G N) : PairKernel G N :=
  if p : Pos f ∧ Pos b ∧ Strict U then
    ⟨fun y => Real.log (U y) - Real.log (f y.1) - Real.log (b y.2),
      ((U.continuous.log (fun y => (p.2.2 y).ne')).sub
        ((f.continuous.comp continuous_fst).log (fun y => (p.1 y.1).ne'))).sub
        ((b.continuous.comp continuous_snd).log (fun y => (p.2.1 y.2).ne'))⟩
  else 0

def entropy (f b : Obs G N) (U : PairKernel G N) :=
  ip f (act (U * ratio f b U) b)

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem ratio_eq {f b : Obs G N} {U : PairKernel G N}
    (pf : Pos f) (pb : Pos b) (pu : Strict U) (x : Field G N) :
    LogRow (f x) (sectionAt U x) b (sectionAt (ratio f b U) x) := by
  intro y
  simp only [ratio,dif_pos (And.intro pf (And.intro pb pu)),sectionAt,
    ContinuousMap.coe_mk]

variable {f b w v : Obs G N} {U V W T : PairKernel G N} {d : ℝ}

theorem balance (s : Sym T) (p : Strict T)
    (pf : Pos f) (pb : Pos b) (pw : Pos w) (pv : Pos v)
    (pu : Strict U) (ph : Strict W) (pe : Strict V)
    (g : ∀ x, act T (sectionAt U x) = sectionAt W x)
    (h : ∀ x, act T (sectionAt W x) = sectionAt V x)
    (j : act T v = w) (k : act T w = b) (hd : 0 ≤ d) :
    d * ip f (act |U-V| b) ≤ d^2/2*(ip f (act U b) + ip f (act V b)) +
      2*(entropy f b U - entropy f v V) +
      4*(ip f (act V b) - ip f (act U b)) + d * ip f (act V |b-v|) := by
  have a : d • act |U-V| b ≤ (d^2/2) • (act U b + act V b) +
      (2:ℝ) • (act (U * ratio f b U) b - act (V * ratio f v V) v) +
      (4:ℝ) • (act V b - act U b) + d • act V |b-v| := by
    intro x
    exact two_edges s p (fun _ => pu _) (fun _ => ph _) (fun _ => pe _) pv pw pb
      (g x) (h x) j k (ratio_eq pf pb pu x) (ratio_eq pf pw ph x) (ratio_eq pf pv pe x) hd
  have t := ip_mono pf a
  simp only [map_smul,map_add,map_sub,smul_eq_mul] at t
  exact t

namespace Powers
variable {K : ℕ → PairKernel G N} {m i j : ℕ} (a : Powers K m)
include a

theorem propagate (pf : Pos f) (hi : 0 < i) (hm : i+j+2 ≤ m) :
    ip f (act |K (i+j) - K (i+j+2)| f) ≤
      ip f (act |K i-K (i+2)| (orbit (K 1) f j)) := by
  apply ip_mono pf
  intro x
  have t := abs_diff a.pos (sectionAt (K i) x) (sectionAt (K (i+2)) x) j
  rw [a.rows hi (by omega),a.rows (by omega) (by omega),
    show i+2+j=i+j+2 by omega] at t
  have z := ip_mono pf t
  rw [← shift_ip a.sym] at z
  exact z

end Powers
#print axioms ratio_eq
#print axioms balance
#print axioms Powers.propagate
end ObliqueWilson.Time.Flow
