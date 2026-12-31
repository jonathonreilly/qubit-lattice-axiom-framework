import WilsonPlaneSlope
import WilsonPlaneEndpoints

/-!
A lower bound on the entropy increment starting from one plane.
The partition function and the expected action refer to the
same periodic law. There is no estimate on its spectrum here.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time.Information
open Fold Wave Split

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)

namespace Strip
variable (s : SymmTrace G) (cy : Cyclic G) (p : Partition N)
  [IsProbabilityMeasure (law G N β)]

theorem terminal (L : Slab N) (op : L.opposed) (s : SymmTrace G) (cy : Cyclic G) :
    2 * meanLog β (send ct β L (root ct β L.b)) ≤
      J ct β N 1 + Real.log (Split.Z G N β) := by
  let f := send ct β L (root ct β L.b)
  have pf := positive ct β L (root_pos ct β L.b)
  have pd := (one N L.a).pos ct β
  have cmp := integral_mono (log_integrable β (f:=f*f) (fun U => mul_pos (pf U) (pf U)))
    ((log_integrable β pd).add (integrable_const (Real.log (Split.Z G N β)))) (fun U => by
      simp only [Pi.add_apply,ContinuousMap.mul_apply]
      rw [← Real.log_mul (pd U).ne' (Z_pos G ct N β).ne']
      exact Real.log_le_log (mul_pos (pf U) (pf U))
        (by rw [← sq]; exact end_bound ct β s cy L op U))
  simp only [Pi.add_apply] at cmp
  rw [integral_add (log_integrable β pd) (integrable_const _),integral_const,
    probReal_univ,one_smul] at cmp
  have := L.span
  have := L.right
  change meanLog β (f*f) ≤ (one N L.a).entropy ct β + _ at cmp
  rw [log_mul β pf pf,
    linear ct β L.a 1 (by omega) (by omega) (fun x => in_block x _ _)] at cmp
  rw [two_mul]
  exact cmp

theorem initial (i : ℕ) (h : i < N) : 2 * meanLog β (root (N:=N) ct β i) = J ct β N 1 := by
  rw [two_mul,← log_mul β (root_pos ct β i) (root_pos ct β i),root_sq]
  exact linear ct β i 1 h (by omega) (fun x => in_block x _ _)

theorem half :
    2 * bulk p.L ct β = J ct β N N := by
  have join : part p.L.depth ct β true =
      part p.A.depth ct β true * part p.B.depth ct β true := by
    ext U
    exact join_pieces p.L p.A p.B p.l p.r p.m β U
  change 2 * meanLog β (part p.L.depth ct β true) = _
  rw [join,log_mul β (fun _ => Real.exp_pos _) (fun _ => Real.exp_pos _)]
  exact p.bulk_eq ct β

def rate (p : Partition N) :=
  (J ct β N N - Real.log (Split.Z G N β)) / (2*p.H)

def slack (p : Partition N) (t : ℕ) := rise ct β N t - t * rate ct β p

omit [IsProbabilityMeasure (law G N β)] in
theorem full : (2*(p.H:ℝ)) * rate ct β p = J ct β N N - Real.log (Split.Z G N β) := by
  have hp : 0 < p.H := by have := p.lengths; omega
  exact mul_div_cancel₀ _ (by positivity)

include s cy in
theorem floor {t : ℕ} (lo : 3 ≤ t) (fit : t+1 < N) :
    0 ≤ slack ct β p t := by
  have hp : 0 < p.H := by have := p.lengths; omega
  have op : p.L.opposed := by
    unfold Slab.opposed
    have := p.per
    have := p.opp
    omega
  have a := terminal ct β p.L op s cy
  have b := initial (N:=N) ct β p.L.b (by have := p.L.right; omega)
  have h := total ct β lo fit p.H p.L p.opp _ (root_kept ct β _) (root_pos ct β _)
  have k : (t:ℝ) * rate ct β p * (2*p.H) ≤ rise ct β N t * (2*p.H) := by
    linarith only [h,mul_le_mul_of_nonneg_left a (Nat.cast_nonneg (α:=ℝ) t),
      congrArg (fun v => (t:ℝ)*v) b,congrArg (fun v => (t:ℝ)*v) (half ct β p),
      congrArg (fun v => (t:ℝ)*v) (full ct β p)]
  exact sub_nonneg.mpr (le_of_mul_le_mul_right k (by positivity))

#print axioms terminal
#print axioms initial
#print axioms full
#print axioms floor
end Strip
end ObliqueWilson.Time.Information
