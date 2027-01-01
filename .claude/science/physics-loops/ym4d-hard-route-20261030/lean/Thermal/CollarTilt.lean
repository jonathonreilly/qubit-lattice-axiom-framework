import Thermal.CollarRatio

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {o : Fin (N 0)} {E : Finset (Site N)} {r d i : ℕ} {β w m : ℝ}
variable {f g : Config N → ℝ}

/-- An exterior change, evaluated as a function of the integrated links. -/
def collarTilt (β : ℝ) (E : Finset (Site N)) (U V Y : Config N) :=
  Real.exp (-β * (action (refit E V Y) - action (refit E U Y)))

theorem collar_tilt_cont (β : ℝ) (E : Finset (Site N)) (U V : Config N) :
    Continuous (collarTilt β E U V) :=
  Continuous.rexp (continuous_const.mul (((continuous_action N).comp (refit_fibre_cont E V)).sub
    ((continuous_action N).comp (refit_fibre_cont E U))))

theorem collar_tilt_mass (β : ℝ) (E : Finset (Site N)) (U V : Config N) :
    ribbonIntegral β E (collarTilt β E U V) U = ribbonMass β E V := by
  have h (W Y : Config N) : refit E W (refit E U Y) = refit E W Y := by
    funext e
    simp only [refit]; split <;> rfl
  apply integral_congr_ae
  refine ae_of_all _ fun Y => ?_
  dsimp only [density,collarTilt]
  rw [h,h,← Real.exp_add]
  congr 1
  ring

/-- The base sites that can occur in a plaquette based at x. -/
def collarStar (x y : Site N) := y = x ∨ ∃ j : Dir, y = step x j

theorem collar_star_time {x y : Site N} (h : collarStar x y) (o : Fin (N 0)) :
    ribbonHeight o y = ribbonHeight o x ∨ ribbonHeight o y = ribbonHeight o (step x 0) := by
  rcases h with rfl|⟨j,rfl⟩
  · exact Or.inl rfl
  by_cases hj : j = 0
  · subst j; exact Or.inr rfl
  exact Or.inl (ribbon_height_space o x j hj)

theorem collar_star_dist {x y z : Site N} (hy : collarStar x y) (hz : collarStar x z)
    (o : Fin (N 0)) : ribbonHeight o y ≤ ribbonHeight o z + 1 := by
  have h : ribbonHeight o (step x 0) ≤ ribbonHeight o x + 1 ∧
      ribbonHeight o x ≤ ribbonHeight o (step x 0) + 1 := by
    simpa [ribbonHeight,step] using cyclic_next o (x 0)
  have := collar_star_time hy o
  have := collar_star_time hz o
  omega

def collarAgrees (E : Finset (Site N)) (P : Site N → Prop) (U V : Config N) :=
  ∀ e : Link N, P e.1 → ¬(e.2 = 1 ∧ e.1 ∈ E) → U e = V e

theorem collar_face_eq {P : Site N → Prop} {U V : Config N}
    (h : collarAgrees E P U V) (Y : Config N) (x : Site N)
    (hx : ∀ y, collarStar x y → P y) (p : Plane) :
    ribbonFace (refit E U Y) x p = ribbonFace (refit E V Y) x p := by
  have he (y : Site N) (hy : collarStar x y) (j : Dir) :
      refit E U Y (y,j) = refit E V Y (y,j) := by
    unfold refit
    split
    · rfl
    · exact h _ (hx y hy) ‹_›
  simp only [ribbonFace,transport,he x (Or.inl rfl),
    he (step x p.val.1) (Or.inr ⟨_,rfl⟩),he (step x p.val.2) (Or.inr ⟨_,rfl⟩)]

theorem collar_tilt_reads {P R : Site N → Prop} {U V : Config N}
    (β : ℝ) (h : collarAgrees E P U V)
    (hs : ∀ x, (∀ y, collarStar x y → P y) ∨ (∀ y, collarStar x y → R y)) :
    ribbonReads E R (collarTilt β E U V) := by
  intro Y Z he
  unfold collarTilt
  refine congrArg Real.exp (congrArg (fun t : ℝ => -β * t) ?_)
  simp only [action_eq_geometric,← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun x _ => Finset.sum_congr rfl fun p _ => ?_
  change ribbonFace (refit E V Y) x p - ribbonFace (refit E U Y) x p =
    ribbonFace (refit E V Z) x p - ribbonFace (refit E U Z) x p
  rcases hs x with hx|hx
  · rw [collar_face_eq h Y x hx,collar_face_eq h Z x hx,sub_self,sub_self]
  have eq (W : Config N) : ribbonFace (refit E W Y) x p = ribbonFace (refit E W Z) x p := by
    have hu (y : Site N) (hy : collarStar x y) (j : Dir) :
        refit E W Y (y,j) = refit E W Z (y,j) := by
      unfold refit
      split
      · exact he _ (Or.inr (Or.inr (hx y hy)))
      rfl
    simp only [ribbonFace,transport,hu x (Or.inl rfl),
      hu (step x p.val.1) (Or.inr ⟨_,rfl⟩),hu (step x p.val.2) (Or.inr ⟨_,rfl⟩)]
  rw [eq V,eq U]

#print axioms collar_tilt_cont
#print axioms collar_tilt_mass
#print axioms collar_star_time
#print axioms collar_star_dist
#print axioms collar_face_eq
#print axioms collar_tilt_reads
end
end GapChain.Thermal
