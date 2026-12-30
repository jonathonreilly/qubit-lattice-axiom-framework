import WilsonTimeCompare
import WilsonTimeColour

/-!
At any finite stage the squared output is an upper bound on the
antipodal pair. Erasing its remaining interior dependence at zero
coupling gives a computable width in the original probability law.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time.Slab
open Fold Wave

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (L : Slab N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)

def run : ℕ → Obs G N
  | 0 => L.update ct β 0 (src ct N)
  | n+1 => L.update ct β (n+1) (run n)

def top (n : ℕ) := energyOf β (L.run ct β n)

def width (n : ℕ) :=
  let f := L.run ct β n
  energyOf β (f - L.update ct 0 (n+1) f)

theorem retains (n : ℕ) : Kept (L.binary n) (L.mask n) (L.run ct β n) := by
  cases n <;> rw [run] <;> exact project_kept _ _ _ _ _

variable [IsProbabilityMeasure (law G N β)]

theorem read (n : ℕ) (g : Obs G N) (hg : Kept L.depth (tailMask 3) g) :
    test (law G N β) g (L.run ct β n) = test (law G N β) g (src ct N) := by
  induction n with
  | zero => exact project_test _ _ _ _ _ _ (L.larger _ hg)
  | succ n ih =>
    rw [run,update,project_test _ _ _ _ _ _ (L.larger _ hg),ih]

theorem distance (n : ℕ) :
    energyOf β (L.run ct β n - pred ct β L) = L.top ct β n - powerAt L.depth β G 3 := by
  have k : Kept L.depth (tailMask 3) (pred ct β L) := predict_keep _ _ _
  have e := (L.read ct β n _ k).trans ((pred_test ct β L _ k).symm)
  exact (split_norm β _ _ e).trans (congrArg (L.top ct β n - ·) (pred_power ct β L))

theorem sandwich (n : ℕ) :
    0 ≤ L.top ct β n - powerAt L.depth β G 3 ∧
    L.top ct β n - powerAt L.depth β G 3 ≤ L.width ct β n := by
  let f := L.run ct β n
  let u := pred ct β L
  let v := L.update ct 0 (n+1) f
  let μ := law G N β
  have k : Kept L.depth (tailMask 3) (u-v) := by
    intro U V
    have t := L.erase ct n (L.retains ct β n)
    simp only [ContinuousMap.sub_apply,v,f,t U V]
    rw [show u (sew L.depth (tailMask 3) U V) = u U from predict_keep _ _ _ U V]
  have e : test μ (u-v) (f-v) = energyOf β (u-v) := by
    change test μ (u-v) (f-v) = test μ (u-v) (u-v)
    rw [map_sub,map_sub,L.read ct β n _ k,pred_test ct β L _ k]
  rw [← L.distance ct β n]
  refine ⟨(square μ).pos (f-u),?_⟩
  change energyOf β (f-u) ≤ energyOf β (f-v)
  rw [show f-u=(f-v)-(u-v) by abel,split_norm β _ _ e]
  exact sub_le_self _ ((square μ).pos (u-v))

variable (s : SymmTrace G) (cy : Cyclic G)

include s cy in
theorem bracket (h : L.opposed) (n : ℕ) :
    L.top ct β n - L.width ct β n ≤ pair G β (point (N := N) (2*L.a)) ∧
    pair G β (point (N := N) (2*L.a)) ≤ L.top ct β n := by
  rw [Time.identity L ct s cy β h]
  obtain ⟨p,b⟩ := L.sandwich ct β n
  constructor <;> linarith only [p,b]

#print axioms read
#print axioms distance
#print axioms sandwich
#print axioms bracket
end ObliqueWilson.Time.Slab
