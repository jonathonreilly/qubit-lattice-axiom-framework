import Thermal.SquareOrders
import Thermal.ForestPairs

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section

variable {R : Box} {k : PairFn (Slice R)} {s l : List (Edge R)}

theorem tree_product (hs : pointsDown s) (hl : pointsDown l) (hk : StrictAmp k)
    (hg : endGauge k) (hf : endGauge (reverseEnds k)) :
    ∃ u q : C(Slice R,ℝ), ‖trial u‖^2 * ‖trial q‖^2 = costMass k ∧
      amplitudeError k (firstWeight u * lastWeight q) ≤ 16 * squareSum s l k hk := by
  have hq : finalOnly (omitFirst s k) := fun x y => forest_constant hs hf y x
  let q := rowAt (omitFirst s k) 1
  have he : lastWeight q = omitFirst s k := by
    apply ContinuousMap.ext
    rintro ⟨x,y⟩
    exact (hq x y).symm
  let a := hideAll l k
  let b := hideAll l (omitFirst s k)
  have hp : StrictAmp b := hide_positive l (omitFirst_pos s hk)
  have ht : endGauge (omitFirst s k) := gauge_front_hide (k := reverseEnds k) hg s
  let u : C(Slice R, ℝ) := ⟨fun x => a (x,1) / b (x,1),Continuous.div
    (by fun_prop) (by fun_prop) (fun x => (hp (x,1)).ne')⟩
  have hu : StrictAmp (firstWeight u) :=
    fun z => div_pos (hide_positive l hk (z.1,1)) (hp _)
  have hw : ∀ z, a z = firstWeight u z * b z := by
    rintro ⟨x,y⟩
    change hideAll l k (x,y) = a (x,1) / b (x,1) * hideAll l (omitFirst s k) (x,y)
    rw [forest_constant hl hg x y,forest_constant hl ht x y,div_mul_cancel₀ _ (hp _).ne']
  have hm := (cost_matches hp hu hw).2
  have hx : weighted b ((firstWeight u)^2) = weighted (omitFirst s k) ((firstWeight u)^2) :=
    weighted_all l _ (u^2)
  refine ⟨u,q,?_,?_⟩
  · rw [← weighted_split,he,← hx,hm]
    exact all_mass l k
  · rw [he]
    have hz : StrictAmp (firstWeight u * omitFirst s k) :=
      fun z => mul_pos (hu z) (omitFirst_pos s hk z)
    refine (amplitude_floor hk hz).trans ((square_outer s l hk hq hu).trans ?_)
    have hd : hideAll l k = firstWeight u * hideAll l (omitFirst s k) := ContinuousMap.ext hw
    rw [hd,triangle_self,zero_add]

theorem product_error (k : PairFn (Slice R)) (u q : C(Slice R,ℝ))
    (hm : ‖trial u‖^2 * ‖trial q‖^2 = costMass k) :
    amplitudeError k (firstWeight u * lastWeight q) =
      2 * (costMass k - pairingMass k (lastWeight q) (firstWeight u)) := by
  have hi : Integrable (fun z => k z ^ 2) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  have hj : Integrable (fun z => lastWeight q z ^ 2 * ((firstWeight u)^2) z) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  have hl : Integrable (fun z => k z * (firstWeight u z * lastWeight q z)) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  have he : 2 * (costMass k - pairingMass k (lastWeight q) (firstWeight u)) =
      costMass k + weighted (lastWeight q) ((firstWeight u)^2) -
        2 * pairingMass k (lastWeight q) (firstWeight u) := by
    rw [weighted_split,hm]
    ring
  have hp : Integrable (fun z => lastWeight q z ^ 2 * ((firstWeight u)^2) z -
      2 * (k z * (firstWeight u z * lastWeight q z))) (boundaryLaw R) :=
    hj.sub (hl.const_mul _)
  rw [he,costMass,mass2,weighted,pairingMass,← integral_const_mul,add_sub_assoc,
    ← integral_sub hj (hl.const_mul _),← integral_add hi hp]
  refine integral_congr_ae (ae_of_all _ fun z => ?_)
  simp only [ContinuousMap.mul_apply,ContinuousMap.pow_apply]
  ring

#print axioms tree_product
#print axioms product_error
end
end GapChain.Thermal
