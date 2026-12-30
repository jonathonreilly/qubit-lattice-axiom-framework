import WilsonStarGauge

/-!
The conditional average of an odd local test changes by more
than 3/2 under each of two changes with disjoint supports.
This is a bound on coordinate oscillations. The test depends
on the gauge of the links.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Local.Star
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N]

omit [NeZero N] in
theorem restricted {f : Field G N → ℝ} {c : Site N → ℝ} (o : Osc f c)
    (S : Finset (Site N)) {U V : Field G N} (eq : ∀ i ∉ S, U i = V i) :
    |f U-f V| ≤ ∑ i ∈ S, c i := by
  induction S using Finset.induction_on generalizing U with
  | empty =>
    have a : U = V := funext fun i => eq i (notMem_empty _)
    simp [a]
  | @insert i S hi ih =>
    rw [sum_insert hi]
    refine (abs_sub_le _ (f (put i U V)) _).trans
      (add_le_add (o.change _ _ _ (put_off _ _ _)) (ih ?_))
    intro j hj
    by_cases a : j = i
    · simp [put,a]
    · rw [put,if_neg a]
      exact eq j (by simp [a,hj])

omit [NeZero N] in
theorem odd (U : Field G N) : contrast (turn U) = -contrast U := by
  have e : mirror (0 : Site N) = 0 := rfl
  simp only [contrast,turn,e,axis,Equiv.swap_apply_left,Equiv.swap_apply_right]
  ring

omit [NeZero N] in
theorem initial (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1) :
    Osc (contrast (G := G) (N := N)) (fun i => if i = 0 then 2 else 0) := by
  refine ⟨fun i => by split <;> norm_num,?_⟩
  intro i U V e
  split
  · rw [abs_le]
    unfold contrast
    constructor <;> linarith only [abs_le.mp (tr (U 0 0)),abs_le.mp (tr (U 0 1)),
      abs_le.mp (tr (V 0 0)),abs_le.mp (tr (V 0 1))]
  next ne => simp [contrast,e 0 (Ne.symm ne)]

variable [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (unit : G.normalizedRealTrace 1 = 1)
  (symm : SymmTrace G) (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1)
  (cy : Cyclic G) (z : G.Carrier)
  (rev : ∀ g, G.normalizedRealTrace (z*g) = -G.normalizedRealTrace g)

omit [SecondCountableTopology G.Carrier] in
theorem erase (i : Site N) (β : ℝ) (f : Field G N → ℝ) (U : Field G N) :
    avg i β f (put i U 1) = avg i β f U := by
  have e (V : Field G N) : put i (put i U 1) V = put i U V := by
    funext x
    by_cases h : x = i <;> simp [put,h]
  simp only [avg,e]

include ct unit symm tr cy rev in
theorem corners (size : 3 ≤ N) {β : ℝ} (large : cutoff G ≤ β) :
    let g := avg (0 : Site N) β (contrast (G := G))
    3/4 < g (gauge (ends (G := G) z 0) 1) ∧
    g (gauge (sourceEnd (G := G) z) 1) < -(3/4) ∧
    g (gauge (ends (G := G) z 1) 1) < -(3/4) := by
  have p := pinned ct unit symm tr (0 : Site N) (by omega) large
  have h := signs cy z rev (by omega : 2 ≤ N)
  have a := fun V => (h V).1
  have b := fun V => (h V).2.1
  have c := fun V => (h V).2.2
  dsimp only
  rw [avg_gauge cy,avg_gauge cy,avg_gauge cy]
  simp only [a,b,c,avg,mul_neg,integral_neg,neg_div,neg_lt_neg_iff]
  exact ⟨p,p,p⟩

include ct unit symm tr cy rev in
theorem amplification (size : 3 ≤ N) {β : ℝ} (large : cutoff G ≤ β)
    {c : Site N → ℝ} (o : Osc (avg 0 β (contrast (G := G))) c) :
    3 < ∑ i, c i := by
  let S := univ.filter (fun x : Site N => level x = -1)
  let U := gauge (ends (G := G) z 0) (1 : Field G N)
  let V := gauge (sourceEnd (G := G) z) (1 : Field G N)
  let W := gauge (ends (G := G) z 1) (1 : Field G N)
  have l := restricted o S (U := put 0 U 1) (V := put 0 V 1) (by
    intro x hx
    by_cases h : x = 0
    · simp [h,put]
    have e : level x ≠ -1 := fun a => hx (mem_filter.mpr ⟨mem_univ _,a⟩)
    simp only [put,if_neg h]
    exact (left_support z h e).symm)
  have r := restricted o Sᶜ (U := U) (V := W) (by
    intro x hx
    have e := (mem_filter.mp (notMem_compl.mp hx)).2
    exact (right_support z size e 0).trans (right_support z size e 1).symm)
  rw [erase,erase] at l
  obtain ⟨a,b,d⟩ := corners ct unit symm tr cy z rev size large
  rw [← sum_add_sum_compl S]
  unfold U V at l
  unfold U W at r
  linarith only [(abs_le.mp l).2,(abs_le.mp r).2,a,b,d]

#print axioms initial
#print axioms odd
#print axioms corners
#print axioms amplification
end ObliqueWilson.Local.Star
