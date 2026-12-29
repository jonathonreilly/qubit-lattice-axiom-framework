import WilsonPath

/-!
Compute the full squared norm by orthogonality. Each cost uses
just two consecutive cuts. For the initial one-wall prediction,
the weight in the integral is the original squared prediction.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
  [IsProbabilityMeasure (law G N β)] (K : ℕ → Bool) (b : ℕ)

def toll (f : Obs G N) (j : ℕ) :=
  test (law G N β) (edge d ct β K b f j) (edge d ct β K b f j)

def resistance (f : Obs G N) (n : ℕ) := ∑ j ∈ range n, toll d ct β K b f j

variable {K b} (h : Grid K b) {f : Obs G N} (hf : Kept d (walls b 0) f)
  (symm : SymmTrace G)

include h hf symm in
theorem flow_square (n : ℕ) :
    test (law G N β) (flow d ct β K b f n) (flow d ct β K b f n) =
    4 * test (law G N β) f f + resistance d ct β K b f n := by
  let μ := law G N β
  let F := flow d ct β K b f
  let E := edge d ct β K b f
  induction n with
  | zero =>
    simp only [flow,resistance,range_zero,sum_empty,add_zero,map_smul,smul_eq_mul]
    rw [symmetry μ _ f,map_smul,smul_eq_mul]
    ring
  | succ n ih =>
    have e : test μ (E n) (F n) = 0 := by
      unfold F flow
      rw [map_add,map_smul,map_sum,symmetry μ (E n) f,edge_even d ct β h hf n hf,
        smul_zero,zero_add]
      exact sum_eq_zero fun j hj => edge_cross d ct β h hf symm (mem_range.mp hj).ne
    have step : F (n+1) = F n + E n := by simp only [F,flow,sum_range_succ,add_assoc,E]
    change test μ (F (n+1)) (F (n+1)) = _
    rw [step,map_add,symmetry μ (_+_) (F n),symmetry μ (_+_) (E n),
      map_add,map_add,symmetry μ (F n) (E n),e,ih,resistance,resistance,sum_range_succ]
    simp only [toll,E,μ,add_zero,zero_add,add_assoc]

include h hf symm in
theorem one_step (odd : ∀ U, f (turn U) = -f U) (n : ℕ)
    (y : Obs G N) (hy : Kept d (walls b 1) y) (near : inside d ((2*n+1)*b) y) (a : ℝ) :
    let μ := law G N β
    4 * a * test μ f f ≤
      4 * test μ f f + resistance d ct β K b f (n+1) + a^2 * test μ (f-y) (f-y) := by
  let μ := law G N β
  let F := flow d ct β K b f (n+1)
  have pair : test μ (f-y) F = 2 * test μ f f := by
    rw [symmetry,map_sub,symmetry μ F f,symmetry μ F y,flow_even d ct β h hf _ f hf,
      local_odd d ct β h hf symm odd n y hy near,sub_zero]
  have q : 0 ≤ test μ (F - a • (f-y)) (F - a • (f-y)) := (square μ).pos _
  rw [map_sub,map_smul,symmetry _ (_ - _) F,symmetry _ (_ - _) (f-y),map_sub,map_smul,
    map_sub (test μ (f-y)),map_smul,symmetry μ F (f-y),pair,flow_square d ct β h hf symm] at q
  simp only [smul_eq_mul] at q
  dsimp only
  linarith only [q]

omit [IsProbabilityMeasure (law G N β)] in
include symm in
theorem source_flip (bp : 0 < b) (i : ℕ) (U : Field G N) :
    source d ct β b (flip d i U) = if 4*b ≤ i then -source d ct β b U else source d ct β b U := by
  split
  next e =>
    change predict d β (4*b) (flip d i U) = -predict d β (4*b) U
    rw [← predict_turn d symm]
    exact predict_layer d ct β (by omega) (fun _ hx => if_pos (hx.le.trans e))
  next e =>
    exact predict_layer d ct β (by omega : 2 < 4*b) (fun _ hx => if_neg (by omega))

include symm in
theorem toll_eq (K : ℕ → Bool) (bp : 0 < b) (j : ℕ) :
    toll d ct β K b (source d ct β b) j =
      ∫ U, (source d ct β b U)^2 *
        (ratio d ct β K ((2*j+1)*b) U - ratio d ct β K (2*j*b) U)^2 ∂law G N β := by
  let f := source d ct β b
  let E := edge d ct β K b f j
  change (∫ U, E U * E U ∂law G N β) = _
  apply integral_congr_ae
  filter_upwards with U
  have e := same_flips d b bp (j := 2*j+1) (k := 2*j) (source_even d ct β bp)
    (fun _ => by omega) U
  simp only [E,edge,send,move,f,ContinuousMap.sub_apply,ContinuousMap.mul_apply,
    ContinuousMap.comp_apply,ContinuousMap.coe_mk]
  rw [e,source_flip d ct β symm bp]
  split <;> ring

include h symm in
theorem integrated (n : ℕ) (big : ∀ x, d.r x ≤ (2*n+1)*b) (J : ℕ) :
    4 * series d ct β b J ≤ 4 * powerAt d β G (4*b) +
      resistance d ct β K b (source d ct β b) (n+1) := by
  have k := source_even d ct β h.pos
  have odd : ∀ U, source d ct β b (turn U) = -source d ct β b U := predict_turn d symm β _
  have a := series_bound d ct β h.pos J (flow d ct β K b (source d ct β b) (n+1))
    (flow_even d ct β h k _) (flow_odd d ct β h k symm odd n big)
  rw [flow_square d ct β h k symm] at a
  simp only [powerAt,sq]
  exact a

#print axioms flow_square
#print axioms one_step
#print axioms toll_eq
#print axioms integrated
end ObliqueWilson.Wave
