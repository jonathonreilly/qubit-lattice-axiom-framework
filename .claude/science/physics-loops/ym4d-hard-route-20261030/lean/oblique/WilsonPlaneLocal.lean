import WilsonPlaneStake

/-! A fixed-site estimate for the actual double strip with no thermal
input. The parameters may depend on the period. The bound is useful
when the number of junctions dominates the local cost. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Junction
open Fold Wave Split Strip

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)

theorem pack (j : ℕ) (hj : j < N) :
    ∃ D : Finset (Face N), Response.spaced D ∧
      (∀ p ∈ D, (p.val.1 2).val = j) ∧ N^3 ≤ D.card * 25 := by
  let X := univ.filter (fun p : Face N => (p.val.1 2).val = j)
  obtain ⟨D,h,sep,q⟩ := Response.select X
  refine ⟨D,sep,fun p hp => (mem_filter.mp (h hp)).2,le_trans ?_ q⟩
  let f : (Fin 3 → ZMod N) → Site N := fun x => ![x 0,x 1,(j:ZMod N),x 2]
  have i : Function.Injective f := by
    intro x y eq
    funext a
    fin_cases a
    · exact congrFun eq 0
    · exact congrFun eq 1
    · exact congrFun eq 3
  have k : (univ : Finset (Fin 3 → ZMod N)).card ≤ (Response.bases X).card := by
    refine card_le_card_of_injOn f ?_ i.injOn
    intro x _
    refine mem_image.mpr ⟨⟨(f x,0,1),show (0:Fin 4) < 1 by decide⟩,mem_filter.mpr ⟨mem_univ _,?_⟩,rfl⟩
    exact (ZMod.val_natCast N j).trans (Nat.mod_eq_of_lt hj)
  simpa [ZMod.card] using k

def setup {H : ℕ} (per : N = 2*H) (big : 6 ≤ H) : Partition N where
  A := ⟨3,5,le_rfl,le_rfl,by omega⟩
  B := ⟨5,3+H,by omega,by omega,by omega⟩
  L := ⟨3,3+H,le_rfl,by omega,by omega⟩
  l := rfl
  r := rfl
  m := rfl
  H := H
  t := 2
  per := per
  opp := rfl
  first := rfl

variable (tr : ∀ a, |G.normalizedRealTrace a| ≤ 1) (r : Fin 4 → G.Carrier)
include tr

theorem spatial_gain (t : ℕ) :
    earns (N:=N) ct β t ((N:ℝ)^3 / 25 * (errorAt ct β r N t ^ 2 / (8*cap β^2))) := by
  obtain ⟨δ,h,eq⟩ := stake (error_bound ct β r tr (N:=N) t) (Real.exp_pos _)
  intro L A B l v e a b g hg _
  have w := A.span
  have z := B.span
  have k := B.right
  obtain ⟨D,sep,on,large⟩ := pack A.b (N:=N) (by omega)
  obtain ⟨p,u,c⟩ := many ct β r tr A B e a b D on h
  refine ⟨_,_,insert_all ct β r δ L hg D sep ?_,p,u,?_⟩
  · intro x hx
    rw [on x hx]
    omega
  rw [c,eq]
  exact mul_le_mul_of_nonneg_right ((div_le_iff₀ (by norm_num : (0:ℝ)<25)).mpr
    (by exact_mod_cast large)) (by positivity)

theorem local_bound (s : SymmTrace G) (cy : Cyclic G) (bp : 0 < β) {q t : ℕ}
    (ht : 2 ≤ t) (hq : 1 ≤ q) (per : N = 4*q*t) (big : 12 ≤ N) :
    q * errorAt ct β r N t ^ 2 ≤ 12800 * β * cap β ^ 2 := by
  have h : N = 2*(q*(2*t)) := by rw [per]; ring
  let p := setup h (by omega)
  have k := (area ct β s cy p ht (spatial_gain ct β tr r t) hq rfl).trans
    (mul_le_mul_of_nonneg_left (density ct β p tr bp) (by norm_num))
  have pos : 0 < cap β := Real.exp_pos _
  field_simp at k
  linarith only [k]

#print axioms pack
#print axioms spatial_gain
#print axioms local_bound
end ObliqueWilson.Time.Information.Junction
