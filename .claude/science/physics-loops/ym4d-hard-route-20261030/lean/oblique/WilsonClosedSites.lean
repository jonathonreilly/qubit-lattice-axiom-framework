import WilsonClosed
import WilsonClosedLaw

/-!
The loops leave the changed zone at their first step and pass
through its missing slice at the other level-zero crossing.
The incoming link paired with the first step closes the loop.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Local.Star.Closed
open Fold
variable {G : GaugeModel} {N : ℕ}

theorem zone_zero (size : 4 ≤ N) : zone (0 : Site N) := by
  simp [zone,level,(nonzero size).1]

theorem away (size : 4 ≤ N) (a : Fin 4) (ha : a ≠ 2) :
    ¬zone (foot N) ∧ ¬zone (foot N + tip N 2) ∧ ¬zone (tip N a) ∧
    ¬zone (corner N a) ∧ ¬zone (corner N a + tip N 2) ∧ ¬zone (foot N + tip N a) := by
  have : Fact (1 < N) := ⟨by omega⟩
  have p : level (foot N) = -2 := by
    simp only [foot,level,Pi.sub_apply,Pi.zero_apply,sum_sub_distrib,tip,Pi.single_apply]
    simp
    ring
  have q (i : Fin 4) (x : Site N) : level (x + tip N i) = level x + 1 := level_step _ _
  have r : level (tip N a) = 1 := by simp [level,tip,Pi.single_apply]
  have s : (corner N a) 2 = -2 := by
    simp [corner,foot,tip,Ne.symm ha]
    ring
  have t : level (corner N a) = 0 := by rw [corner,q,q,p]; ring
  simp [zone,q,r,p,t,s,(nonzero size).1,show (-2:ZMod N)+1 = -1 by ring]

def bill (x : Site N) : ℝ := if zone x then singleSite x else 2

theorem read_loop (size : 4 ≤ N) (a : Fin 4) (ha : a ≠ 2) {U V : Field G N}
    (near : U 0 = V 0) (far : ∀ j, ¬zone j → U j = V j) :
    loop a U = loop a V := by
  obtain ⟨b,c,d,e,f,g⟩ := away size a ha
  simp only [loop,path,zero_add,near,far _ b,far _ c,far _ d,far _ e,far _ f,far _ g]

theorem initial (size : 4 ≤ N) (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1) :
    Osc (input (G := G) (N := N)) bill := by
  refine ⟨fun i => by unfold bill singleSite; split_ifs <;> norm_num,?_⟩
  intro i U V h
  have b : |input U - input V| ≤ 2 := by
    rw [abs_le]
    constructor <;> linarith only [abs_le.mp (bound tr U),abs_le.mp (bound tr V)]
  by_cases e : zone i
  · rw [bill,if_pos e,singleSite]
    split
    · exact b
    next ne =>
      have near := h 0 (Ne.symm ne)
      have far (j) (hj : ¬zone j) := h j (fun eq => hj (eq.symm ▸ e))
      rw [input,input,read_loop size 1 (by decide) near far,read_loop size 0 (by decide) near far]
      simp
  · simpa only [bill,if_neg e] using b

theorem values (size : 4 ≤ N) (z c : G.Carrier) (V : Field G N) :
    loop 0 (put 0 (data (G := G) z c) V) = G.normalizedRealTrace (V 0 0 * z) ∧
    loop 1 (put 0 (data (G := G) z c) V) = G.normalizedRealTrace (V 0 1) := by
  have : Fact (1 < N) := ⟨by omega⟩
  have nz := (nonzero size).1
  have get (x : Site N) (h : ¬zone x) (i : Fin 4) :
      put 0 (data (G := G) z c) V x i =
        if x 2 = -2 ∧ x 0 ≠ 0 ∧ i = 2 then z⁻¹ else 1 := by
    have ne : x ≠ 0 := fun e => h (e.symm ▸ zone_zero size)
    simp [put,data,ne,h]
  have m : (-1 : ZMod N) ≠ -2 := by
    intro h
    exact one_ne_zero (α := ZMod N) (by linear_combination h)
  obtain ⟨b,d,e,f,g,j⟩ := away size 0 (by decide)
  obtain ⟨_,_,u,v,w,k⟩ := away size 1 (by decide)
  simp only [loop,path,zero_add,get _ b,get _ d,get _ e,get _ f,get _ g,get _ j,
    get _ u,get _ v,get _ w,get _ k,show put 0 (data (G := G) z c) V 0 = V 0 by simp [put]]
  simp [corner,foot,tip,show (-1:ZMod N)-1 = -2 by ring,
    show (1:ZMod N)+1 = 2 by ring,show (-2:ZMod N)+1 = -1 by ring,nz,m]

#print axioms initial
#print axioms values
end ObliqueWilson.Local.Star.Closed
