import Thermal.RoomGauge
import Thermal.RoomCube

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
open Kernel Wilson.Periodic Wilson.Assembly ShortSteps
variable {R : Box} {β : ℝ} {t : ℕ} {k : PairFn (Slice R)}

theorem room_gauge_slice (n : ℕ) (R : Box) (t : Fin n)
    (g : Site (sides n R) → SU2) (X : Config (sides n R)) :
    pinSlice n R t (siteGauge g X) =
      gaugeAction R (pinSlice n R t X,fun x => g (site n R (t,x))) := by
  have hs (x : Vertex R) (i : Fin 3) :
      step (site n R (t,x)) i.succ = site n R (t,spatialStep x i) := by
    funext j
    cases j using Fin.cases with
    | zero =>
      change (if (0 : Dir) = i.succ then finRotate n t else t) = t
      exact if_neg (Fin.succ_ne_zero i).symm
    | succ a =>
      change (if a.succ = i.succ then finRotate (spatialSides R a) (x a) else x a) =
        (if a = i then finRotate (spatialSides R a) (x a) else x a)
      simp only [Fin.succ_inj]
  funext e
  change g (site n R (t,e.1)) * X (site n R (t,e.1),e.2.succ) *
    (g (step (site n R (t,e.1)) e.2.succ))⁻¹ =
    g (site n R (t,e.1)) * X (site n R (t,e.1),e.2.succ) *
      (g (site n R (t,spatialStep e.1 e.2)))⁻¹
  rw [hs]

theorem room_fraction_gauge (β : ℝ) (R : Box) (t : ℕ) (x y : Slice R) (g h : Gauges R) :
    let K := cylinder β R t
    let H := roomFraction K (cylinder_strict β R t)
    H (gaugeAction R (x,g),gaugeAction R (y,h)) = H (x,y) := by
  let K := cylinder β R t
  have he : endGauge K := cylinder_endGauge β R t
  have hm (v : Slice R) (a : Gauges R) : marginal K (gaugeAction R (v,a)) = marginal K v := by
    have hh : marginal K (gaugeAction R (v,a)) ^ 2 = marginal K v ^ 2 := by
      rw [marginal_square,marginal_square]
      simp only [he _ _ a]
    exact (sq_eq_sq₀ (marginal_pos (cylinder_strict β R t) _).le
      (marginal_pos (cylinder_strict β R t) _).le).mp hh
  have hk : K (gaugeAction R (x,g),gaugeAction R (y,h)) = K (x,y) := by
    rw [he _ _ h]
    exact (cylinder_reverse β t _ _).trans ((he y x g).trans (cylinder_reverse β t _ _))
  change roomFraction K _ _ = roomFraction K _ _
  simp only [roomFraction,ContinuousMap.coe_mk,hk,pinRef,ContinuousMap.mul_apply,
    firstWeight,lastWeight,pinRoot,ContinuousMap.smul_apply,hm]

theorem room_probe_gauge (β : ℝ) (R : Box) (t : ℕ) : roomInvariant (roomProbe β R t) := by
  intro g h U V
  simp only [roomProbe,roomLift,pinEnds,room_gauge_slice]
  exact room_fraction_gauge β R t _ _ _ _

theorem room_witness_gauge (β : ℝ) (k t r l d : ℕ) :
    roomInvariant (roomWitness β k t r l d) :=
  room_double_gauge _ _ _ _ _ _ (room_probe_test ..) (room_probe_gauge β (testCube t) t)

#print axioms room_gauge_slice
#print axioms room_fraction_gauge
#print axioms room_probe_gauge
#print axioms room_witness_gauge
end
end GapChain.Thermal
