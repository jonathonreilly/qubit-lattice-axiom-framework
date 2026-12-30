import WilsonClosedSites

/-!
The return transport makes the closed, odd input equal to a sum
of link traces when only the four outgoing links at 0 are varied.
The two conditional means are exact negatives of each other.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Local.Star.Closed
open Fold

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (cy : Cyclic G) (z : G.Carrier)
  (rev : ∀ g, G.normalizedRealTrace (z*g) = -G.normalizedRealTrace g)

include cy rev in
omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem trace_sum (size : 4 ≤ N) (c : G.Carrier) (V : Field G N) :
    input (put 0 (data (G := G) z c) V) = link 0 V := by
  obtain ⟨a,b⟩ := values size z c V
  rw [input,a,b,cy _ z,rev,sub_neg_eq_add,link]

include cy rev in
theorem means (size : 4 ≤ N) (β : ℝ) :
    avg 0 β input (data (G := G) (N := N) z 1) = avg 0 β (link (G := G) (N := N) 0) 1 ∧
    avg 0 β input (data (G := G) (N := N) z z) = -avg 0 β (link (G := G) (N := N) 0) 1 := by
  have : Fact (1 < N) := ⟨by omega⟩
  have a (c : G.Carrier) :
      avg 0 β input (data (G := G) (N := N) z c) =
        avg 0 β (fun V : Field G N => link 0 (gauge (slab (G := G) c) V)) 1 := by
    rw [← avg_gauge cy]
    refine law_local _ _ _ _ _ _ (near_data size z c) ?_
    intro V
    rw [trace_sum cy z rev size]
    simp [link,put]
  have e (c : G.Carrier) (V : Field G N) (j : Fin 4) :
      gauge (slab (G := G) c) V 0 j = V 0 j * c := by
    simp only [Fold.gauge,slab,level_step,show level (0 : Site N) = 0 by simp [level]]
    simp [(nonzero size).1.symm]
  have p (V : Field G N) : link 0 (gauge (slab (G := G) (1 : G.Carrier)) V) = link 0 V := by
    simp only [link,e,mul_one]
  have t (V : Field G N) : link 0 (gauge (slab (G := G) z) V) = -link 0 V := by
    have u (x : G.Carrier) : G.normalizedRealTrace (x*z) = -G.normalizedRealTrace x :=
      (cy x z).trans (rev x)
    simp only [link,e,u]
    ring
  rw [a,a]
  simp only [p,t,avg,mul_neg,integral_neg,neg_div,and_self]

#print axioms trace_sum
#print axioms means
end ObliqueWilson.Local.Star.Closed
