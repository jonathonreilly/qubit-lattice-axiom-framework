import Thermal.BothLinks

/-! Sum over positions in an order. The first argument of the
summand lists the links integrated out before this position. -/

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}
variable {k p q : PairFn (Slice R)}

def along : List (Edge R) → (List (Edge R) → Edge R → ℝ) → ℝ
  | [], _ => 0
  | e :: s, h => h [] e + along s (fun u f => h (e :: u) f)

theorem along_le (s : List (Edge R)) (a b : List (Edge R) → Edge R → ℝ)
    (h : ∀ u e v, s = u ++ e :: v → a u e ≤ b u e) :
    along s a ≤ along s b := by
  induction s generalizing a b with
  | nil => exact le_rfl
  | cons e s ih =>
    rw [along,along]
    exact add_le_add (h [] e s rfl) (ih _ _ fun u f v hv => h (e :: u) f v (by simp [hv]))

theorem along_scale (s : List (Edge R)) (r : ℝ) (a : List (Edge R) → Edge R → ℝ) :
    along s (fun u e => r * a u e) = r * along s a := by
  induction s generalizing a with
  | nil => simp [along]
  | cons e s ih =>
    rw [along,along,mul_add,ih (fun u f => a (e::u) f)]

theorem along_chain (s : List (Edge R)) (k q : PairFn (Slice R)) :
    along s (fun v e => linkInformation e (hideAll v k) (hideAll v q)) = chainCost s k q := by
  induction s generalizing k q with
  | nil => rfl
  | cons e s ih =>
    rw [along,chainCost]
    exact congrArg (linkInformation e k q + ·) (ih (hidden e k) (hidden e q))

theorem front_sum (s : List (Edge R)) (e : Edge R) (hk : StrictAmp k)
    (hq : StrictAmp q) (hg : finalOnly q) :
    linkInformation e k q =
      along s (fun u f => pairCost f e (omitFirst u k)) + linkInformation e (omitFirst s k) q := by
  induction s generalizing k with
  | nil => rw [along,zero_add]; rfl
  | cons f s ih =>
    rw [pair_step f e hk hq hg,ih (front_pos f hk),along,add_assoc]
    rfl

theorem omitFirst_end (s : List (Edge R)) (k : PairFn (Slice R)) :
    SameEnd k (omitFirst s k) := by
  induction s generalizing k with
  | nil => exact fun _ _ => rfl
  | cons f s ih =>
    exact fun w hw => (front_end f k w hw).trans (ih (front f k) w hw)

theorem pair_sum {s : List (Edge R)} (hs : ∀ f, f ∈ s)
    (e : Edge R) (hk : StrictAmp k) (hq : StrictAmp q)
    (he : SameEnd k q) (hg : finalOnly q) :
    linkInformation e k q = along s (fun u f => pairCost f e (omitFirst u k)) := by
  have hp := omitFirst_pos s hk
  have hf := omitFirst_final hs k
  have hm : SameEnd (omitFirst s k) q :=
    fun w hw => (omitFirst_end s k w hw).symm.trans (he w hw)
  have hl := link_minimal e hp hq hp hm hg hf
  have hz : linkInformation e (omitFirst s k) (omitFirst s k) = 0 := by simp [linkInformation,logDist]
  rw [hz] at hl
  rw [front_sum s e hk hq hg,le_antisymm hl (link_nonneg e hp hq),add_zero]

def pairSum (s l : List (Edge R)) (k : PairFn (Slice R)) :=
  along l fun v e => along s fun u f => pairCost f e (twoEnds k u v)

theorem pairSum_eq {s : List (Edge R)} (hs : ∀ f, f ∈ s)
    (l : List (Edge R)) (hk : StrictAmp k) :
    pairSum s l k = mutualCost l k := by
  rw [pairSum,mutualCost,← along_chain]
  congr 1
  funext v e
  exact (pair_sum hs e (hide_positive v hk) (hide_positive v (last_pos (marginal_pos hk)))
    (hide_end v (marginal_end k)) (hide_final v (fun _ _ => rfl))).symm

#print axioms along_le
#print axioms along_scale
#print axioms along_chain
#print axioms front_sum
#print axioms omitFirst_end
#print axioms pair_sum
#print axioms pairSum_eq
end
end GapChain.Thermal
