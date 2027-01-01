import Thermal.LiftMixing
import Thermal.LiftGauge

namespace GapChain.Thermal
open Wilson
noncomputable section
variable {N : Sides} {k : ℕ} {A : Plaquettes N} {U V : Config N}

def blockLinks (k : ℕ) (A : Plaquettes N) :=
  {e : Link N | ∃ p ∈ A, e ∈ nearLinks k p}

def pasteBlock (k : ℕ) (A : Plaquettes N) (U V : Config N) : Config N := by
  classical
  exact fun e => if e ∈ blockLinks k A then U e else V e

theorem paste_cont (k : ℕ) (A : Plaquettes N) :
    Continuous (fun z : Config N × Config N => pasteBlock k A z.1 z.2) := by
  classical
  refine continuous_pi fun e => ?_
  by_cases h : e ∈ blockLinks k A
  · simp only [pasteBlock,if_pos h]
    exact (continuous_apply _).comp continuous_fst
  simp only [pasteBlock,if_neg h]
  exact (continuous_apply _).comp continuous_snd

theorem paste_match (k : ℕ) (A : Plaquettes N) (U V : Config N) :
    ∀ p ∈ A, traceMatch k p U (pasteBlock k A U V) := by
  classical
  intro p hp
  have he : patchField k p U (pasteBlock k A U V) = pasteBlock k A U V := by
    funext e
    by_cases h : e ∈ nearLinks k p
    · have hi : e ∈ blockLinks k A := ⟨p,hp,h⟩
      simp only [patchField,pasteBlock,if_pos h,if_pos hi]
    exact if_neg h
  exact he ▸ patch_trace k p U (pasteBlock k A U V)

theorem paste_change {T S : Config N → Config N} (hs : ∀ X, T (S X) = X)
    (ht : ∀ e : Link N, ∀ X Y : Config N, X e = Y e → T X e = T Y e)
    (h : ∀ e ∈ blockLinks k A, U e = T V e) (X : Config N) :
    pasteBlock k A U X = T (pasteBlock k A V (S X)) := by
  classical
  funext e
  by_cases he : e ∈ blockLinks k A
  · exact (if_pos he : pasteBlock k A U X e = U e).trans
      ((h e he).trans (ht e V _ (if_pos he).symm))
  exact (if_neg he : pasteBlock k A U X e = X e).trans
    (((congrFun (hs X) e).symm).trans (ht e (S X) _ (if_neg he).symm))

def upperBlock (β : ℝ) (k : ℕ) (A : Plaquettes N) (f : C(Config N,ℝ)) (U : Config N) :=
  liftMean β f U + blockBound β k A U / 2

def blockValues (β : ℝ) (k : ℕ) (A : Plaquettes N) (f : C(Config N,ℝ)) :
    C(Config N, C(Config N,ℝ)) :=
  ContinuousMap.curry ⟨fun z => max 0 (1 - upperBlock β k A f (pasteBlock k A z.1 z.2)),by
    have hc : Continuous (upperBlock β k A f) :=
      (lift_mean_cont β f.continuous).add ((block_bound_cont ..).div_const _)
    exact continuous_const.max (continuous_const.sub (hc.comp (paste_cont k A)))⟩

def localBlock (β : ℝ) (k : ℕ) (A : Plaquettes N) (f : C(Config N,ℝ)) (U : Config N) :=
  1 - ‖blockValues β k A f U‖

theorem local_block_cont (β : ℝ) (k : ℕ) (A : Plaquettes N) (f : C(Config N,ℝ)) :
    Continuous (localBlock β k A f) :=
  continuous_const.sub (blockValues β k A f).continuous.norm

#print axioms paste_cont
#print axioms paste_match
#print axioms paste_change
#print axioms local_block_cont
end
end GapChain.Thermal
