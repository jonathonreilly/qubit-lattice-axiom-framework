import WilsonSliceFlowMoment

/-! One step in the sum over pairs of edges. -/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Flow
open Fold Wave Transfer

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]

def ent (K : ℕ → PairKernel G N) (f : Obs G N) (k i : ℕ) :=
  entropy f (orbit (K 1) f (k-i)) (K i)

def variation (K : ℕ → PairKernel G N) (f : Obs G N) (k : ℕ) :=
  ip f (act |K k - K (k+2)| f)

theorem scalar_step {d v u b c M r e e' t w : ℝ}
    (h : d*u ≤ d^2/2*(b+c)+2*(e-e')+4*(c-b)+d*t)
    (hv : v ≤ u) (ht : 2*d*t ≤ w + d^2*r)
    (hd : 0 ≤ d) (hb : b ≤ M) (hc : c ≤ M) (hr : r ≤ M) (hm : 0 ≤ M) :
    d*v ≤ 2*d^2*M+2*(e-e')+4*(c-b)+w/2 := by
  linarith only [h,mul_le_mul_of_nonneg_left hv hd,ht,
    mul_le_mul_of_nonneg_left hb (sq_nonneg d),
    mul_le_mul_of_nonneg_left hc (sq_nonneg d),
    mul_le_mul_of_nonneg_left hr (sq_nonneg d),mul_nonneg (sq_nonneg d) hm]

namespace Powers
variable {K : ℕ → PairKernel G N} {m i j L : ℕ} {M d : ℝ} {f : Obs G N}
  (a : Powers K m) (pf : Pos f) (hm : 4*L+2 ≤ m)
  (cap : ∀ r, r ≤ 4*L+2 → moment (K 1) f r ≤ M)

include a pf hm cap

theorem step_bound (hd : 0 ≤ d) (hi : 0 < i) (e : i+j+2 = 4*L) :
    let u := moment (K 1) f
    let E := ent K f (4*L)
    d*variation K f (4*L) ≤ 2*d^2*M + 2*(E i-E (i+2)) +
      4*(u (2*L+1)-u (2*L)) + (u (j+2)-2*u (j+1)+u j)/2 := by
  have q := orbit_pos a.pos f pf
  have h := balance a.sym a.pos pf (q (j+2)) (q (j+1)) (q j)
    (a.strict hi (by omega)) (a.strict (i:=i+1) (by omega) (by omega))
    (a.strict (i:=i+2) (by omega) (by omega))
    (a.step i hi (by omega)) (a.step (i+1) (by omega) (by omega)) rfl rfl hd
  rw [a.integrated f hi (by omega) (r:=2*L) (by omega),
    a.integrated f (i:=i+2) (by omega) (by omega) (r:=2*L+1) (by omega)] at h
  have v := a.propagate (i:=i) (j:=j+2) pf hi (by omega)
  rw [show i+(j+2)=4*L by omega] at v
  dsimp only [variation,ent]
  rw [show 4*L-i=j+2 by omega,show 4*L-(i+2)=j by omega]
  exact scalar_step h v (a.correction f (i:=i+2) (by omega) (by omega) d j) hd
    (cap _ (by omega)) (cap _ (by omega)) (cap _ (by omega))
    ((moment_nn f 0).trans (cap 0 (by omega)))

end Powers
#print axioms scalar_step
#print axioms Powers.step_bound
end ObliqueWilson.Time.Flow
