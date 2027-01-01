import Thermal.ArrayForm

/-! Expand the derivative contractions by choosing, at each
position, between no replacement and a coordinate vector. -/

namespace GapChain.Thermal
open Kernel Filter Topology
noncomputable section
variable {X I J : Type*} [TopologicalSpace X] [CompactSpace X]

def tariff (a : ℝ) : Option J → ℝ
  | none => 1
  | some _ => a⁻¹

def replaceCoord [DecidableEq J] (x : J → ℝ) : Option J → J → ℝ
  | none => x
  | some j => fun k => if j = k then 1 else 0

variable [Fintype I] [Fintype J] [DecidableEq J]

def chargeWord (a : ℝ) (r : I → Option J) := ∏ i, tariff a (r i)

def withChanges (x : I → J → ℝ) (r : I → Option J) :=
  fun i => replaceCoord (x i) (r i)

omit [CompactSpace X] in
theorem jet_term_eq (a : ℝ) (v : J → C(X,ℝ)) (x y : X) (j k : J) :
    jetTerm a v (some j) (some k) (x,y) =
    ∑ r : Option J, tariff a r * replaceCoord (fun b => v b y) r j *
      replaceCoord (fun b => v b x) r k := by
  rw [Fintype.sum_option]
  simp [tariff,replaceCoord,jetTerm,mul_ite,eq_comm]

variable [DecidableEq I]

theorem jets_pair (a : ℝ) (v : I → J → C(X,ℝ)) (x y : X) (j k : I → J) :
    prodJets a v (some j) (some k) (x,y) = wordWeight a v (x,y) *
      ∑ r : I → Option J, chargeWord a r * monoValue (withChanges (rawValue v y) r) j *
        monoValue (withChanges (rawValue v x) r) k := by
  simp only [prodJets,wordWeight,Finset.prod_apply,ContinuousMap.prod_apply,
    ContinuousMap.mul_apply,evalSlot,Option.map_some,jet_term_eq,Finset.prod_mul_distrib,
    Fintype.prod_sum,chargeWord,monoValue,withChanges]
  rfl

omit [DecidableEq J] in
theorem charge_sum (a : ℝ) :
    ∑ r : I → Option J, chargeWord a r =
      (1+Fintype.card J * a⁻¹)^Fintype.card I := by
  rw [show (1+Fintype.card J * a⁻¹)^Fintype.card I =
      ∏ _ : I, ∑ j : Option J, tariff a j by simp [Fintype.sum_option,tariff]]
  exact (Fintype.prod_sum (κ := fun _ : I => Option J) (fun _ j => tariff a j)).symm

def readWord (c : (I → J) → ℝ) (x : I → J → ℝ) :=
  ∑ j, c j * monoValue x j

theorem contract_jets (a : ℝ) (v : I → J → C(X,ℝ)) (x y : X) (c : (I → J) → ℝ) :
    (∑ j, ∑ k, c j * c k * prodJets a v (some j) (some k) (x,y)) =
      wordWeight a v (x,y) * ∑ r : I → Option J,
        chargeWord a r * readWord c (withChanges (rawValue v y) r) *
          readWord c (withChanges (rawValue v x) r) := by
  simp only [jets_pair,Finset.mul_sum]
  simp_rw [Finset.sum_comm (s := (Finset.univ : Finset (I → J)))
    (t := (Finset.univ : Finset (I → Option J)))]
  refine Finset.sum_congr rfl fun r _ => ?_
  simp only [readWord,Finset.sum_mul,Finset.mul_sum]
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl fun _ _ => Finset.sum_congr rfl fun _ _ => by ring

#print axioms jet_term_eq
#print axioms jets_pair
#print axioms charge_sum
#print axioms contract_jets
end
end GapChain.Thermal
