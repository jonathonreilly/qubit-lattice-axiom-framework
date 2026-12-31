import WilsonSliceFlowVariation

/-!
Interpolate powers up to k using the kernel norm at nk.
Normalize the subsequence of moments by a geometric sequence.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Flow
open Fold Wave Transfer

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]

theorem interpolate (u : ℕ → ℝ) {M : ℝ} {n : ℕ} (pm : 0 < M)
    (pn : 0 < n) (a : u 0 ≤ 1) (b : u n ≤ M^n)
    (cv : ∀ i, 2*M*u (i+1) ≤ M^2*u i + u (i+2)) : u 1 ≤ M := by
  let v (i : ℕ) := u i / M^i
  have f : v 0 ≤ 1 := by simpa [v]
  have t : v n ≤ 1 := (div_le_one (by positivity : 0 < M^n)).mpr b
  have h : v 1 ≤ 1 := by
    refine maximum v f t ?_ 1 (by decide) pn
    intro i _ _
    simp only [v,pow_add,pow_one]
    field_simp
    linarith only [cv i]
  simpa using (div_le_one (by positivity : 0 < M^1)).mp h

variable {f : Obs G N}

theorem hs_unit (U : PairKernel G N) (unit : n2 f = 1) : n2 (act U f) ≤ hs U := by
  let g := act U f
  have a := hs_nn (U - tensor g f)
  rw [hs_sub,tensor_hs,tensor_pair,show ip f f = 1 from unit] at a
  change 0 ≤ hs U - 2*n2 g + n2 g * 1 at a
  change n2 g ≤ hs U
  linarith only [a]

theorem scaled_cv {T : PairKernel G N} (s : Sym T) (f : Obs G N) (k : ℕ) (M : ℝ) (i : ℕ) :
    2*M*moment T f ((i+1)*k) ≤ M^2*moment T f (i*k) + moment T f ((i+2)*k) := by
  let x := orbit T f (i*k)
  let y := orbit T f ((i+2)*k)
  have e : ip y x = moment T f ((i+1)*k) := cross s f _ _ _ (by ring)
  have a := n2_nn (y-M • x)
  rw [sub_sq,map_smul,smul_eq_mul,e,show n2 (M • x) = M^2*n2 x from (square _).scale _ _] at a
  change _ ≤ M^2*n2 x + n2 y
  linarith only [a]

namespace Powers
variable {K : ℕ → PairKernel G N} {n k : ℕ} {M : ℝ} (a : Powers K (n*k))
include a

theorem envelope (pk : 0 < k) (pn : 0 < n) (pm : 1 ≤ M)
    (h : hs (K (n*k)) ≤ M^n) (unit : n2 f = 1) :
    ∀ r, r ≤ k → moment (K 1) f r ≤ M := by
  let u := moment (K 1) f
  have x : u 0 ≤ 1 := unit.le
  have b := (hs_unit _ unit).trans h
  rw [a.apply_at f (by positivity) le_rfl] at b
  have y : u k ≤ M := by
    have t := interpolate (fun i => u (i*k)) (zero_lt_one.trans_le pm)
      pn (by simpa using x) b (scaled_cv a.sym f k M)
    simpa using t
  intro r e
  exact maximum u (x.trans pm) y (fun i _ _ => convex a.sym f i) r (Nat.zero_le r) e

end Powers
#print axioms interpolate
#print axioms hs_unit
#print axioms Powers.envelope
end ObliqueWilson.Time.Flow
