#check @Rat.mul_le_mul_of_nonneg_left
#check @Rat.mul_nonneg
#check @Lean.Grind.CommRing
#check @Lean.Grind.Field
#check @Lean.Grind.OrderedRing
example {α : Type} [Lean.Grind.CommRing α] (x y z kx ky kz gxy gyx gxz gzx gyz gzy : α) :
    ((z - y) * kx - (z - x) * ky + (y - x) * kz)
      - ((gxz - gyz) + (gyx - gzx) - (gxy - gzy))
    = (z * kx - x * kz - (gxz - gzx)) - (y * kx - x * ky - (gxy - gyx))
      - (z * ky - y * kz - (gyz - gzy)) := by grind
example : (256 : Rat) * 7 / 8 = 224 := by grind
example (t X Y : Rat) (h : X ≤ Y) : t * t * X ≤ t * t * Y := by grind
example (t u : Rat) (hu : 0 < u) (h1 : u ≤ t) (h2 : t < 2 * u) : t * t ≤ 4 * (u * u) := by grind
