import Thermal.RibbonCost
import Thermal.RibbonMean
import Thermal.LiftDistance

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides}

def ribbonHeight (o : Fin (N 0)) (x : Site N) := cyclicGap o (x 0)

def ribbonCut (o : Fin (N 0)) (i : ℕ) : Finset (Site N) :=
  Finset.univ.filter (fun x => ribbonHeight o x ≤ i)

abbrev ribbonCross (o : Fin (N 0)) (i : ℕ) (x : Site N) :=
  min (ribbonHeight o x) (ribbonHeight o (step x 0)) = i ∧
    ribbonHeight o x ≠ ribbonHeight o (step x 0)

def ribbonTime : Plane := ⟨(0,1),by decide⟩
def ribbonSide : Plane := ⟨(1,2),by decide⟩

def ribbonFace (U : Config N) (x : Site N) (p : Plane) :=
  1 - halfTrace (transport U x p.val.1 p.val.2)

def ribbonDelta (U V : Config N) (x : Site N) :=
  let a := U (x,1) * U (step x 1,0)
  let b := U (x,0) * U (step x 0,1)
  let c := V (x,1) * V (step x 1,0)
  let d := V (x,0) * V (step x 0,1)
  loss a d + loss c b - (loss a b + loss c d)

def mates (U V : Config N) := ∀ (x : Site N) (j : Dir), j ≠ 1 → U (x,j) = V (x,j)

theorem refit_mates (E : Finset (Site N)) (U Y Z : Config N) :
    mates (refit E U Y) (refit E U Z) := by
  intro x j hj
  simp [refit,hj]

theorem refit_exchange (S E : Finset (Site N)) (U Y Z : Config N) :
    refit E U (refit S Y Z) = refit S (refit E U Y) (refit E U Z) := by
  funext e
  simp only [refit]
  split <;> split <;> rfl

theorem ribbon_time_loss (U : Config N) (x : Site N) :
    ribbonFace U x ribbonTime = loss (U (x,1) * U (step x 1,0)) (U (x,0) * U (step x 0,1)) := by
  change 1 - halfTrace (transport U x 0 1) = _
  rw [halfTrace_reverse U x 1 0]
  simp [transport,loss,mul_assoc]

theorem ribbon_height_space (o : Fin (N 0)) (x : Site N) (j : Dir) (hj : j ≠ 0) :
    ribbonHeight o (step x j) = ribbonHeight o x := by
  simp [ribbonHeight,step,Ne.symm hj]

theorem ribbon_cut_mem (o : Fin (N 0)) (i : ℕ) (x : Site N) :
    x ∈ ribbonCut o i ↔ ribbonHeight o x ≤ i := by simp [ribbonCut]

theorem ribbon_cut_iff (o : Fin (N 0)) (i : ℕ) (x : Site N) :
    ribbonCross o i x ↔ ¬(x ∈ ribbonCut o i ↔ step x 0 ∈ ribbonCut o i) := by
  have h : ribbonHeight o (step x 0) ≤ ribbonHeight o x + 1 ∧
      ribbonHeight o x ≤ ribbonHeight o (step x 0) + 1 := by
    simpa [ribbonHeight,step] using cyclic_next o (x 0)
  rw [ribbonCross,ribbon_cut_mem,ribbon_cut_mem]
  omega

theorem ribbon_spatial (o : Fin (N 0)) (i : ℕ) {U V : Config N} (hm : mates U V)
    (x : Site N) (p : Plane) (hp : p ≠ ribbonTime) :
    ribbonFace (refit (ribbonCut o i) U V) x p =
      if x ∈ ribbonCut o i then ribbonFace V x p else ribbonFace U x p := by
  obtain ⟨⟨a,b⟩,hab⟩ := p
  change a < b at hab
  have hb : b ≠ 0 := ne_of_gt (lt_of_le_of_lt (Fin.zero_le a) hab)
  have ha : b = 1 → a ≠ 0 := by
    rintro rfl rfl
    exact hp rfl
  have he (y : Site N) (j : Dir) (h : j = 1 → ribbonHeight o y = ribbonHeight o x) :
      refit (ribbonCut o i) U V (y,j) = if x ∈ ribbonCut o i then V (y,j) else U (y,j) := by
    by_cases hj : j = 1
    · simp [refit,hj,ribbon_cut_mem,h hj]
    simp [refit,hj,hm y j hj]
  simp only [ribbonFace,transport,he x a (fun _ => rfl),he x b (fun _ => rfl),
    he (step x a) b (fun h => ribbon_height_space o x a (ha h)),
    he (step x b) a (fun _ => ribbon_height_space o x b hb)]
  split <;> rfl

#print axioms refit_mates
#print axioms refit_exchange
#print axioms ribbon_time_loss
#print axioms ribbon_height_space
#print axioms ribbon_cut_mem
#print axioms ribbon_cut_iff
#print axioms ribbon_spatial
end
end GapChain.Thermal
