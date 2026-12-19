-- capability probe for my own check file (not part of the check)
#check (1 : Rat)
example (a b : Rat) (h : a ≤ b) : a ≤ b + 0 := by grind
example (a0 a1 a2 b0 : Rat) (h1 : a0 - a1 ≤ b0 - a0) (h2 : a1 - a2 ≤ b0 - a1)
    (h3 : a2 ≤ b0 - a2) : a0 ≤ 7 * (b0 - a0) := by grind
example (x y z kx ky kz gxy gyx gxz gzx gyz gzy : Int) :
    ((z - y) * kx - (z - x) * ky + (y - x) * kz)
      - ((gxz - gyz) + (gyx - gzx) - (gxy - gzy))
    = (z * kx - x * kz - (gxz - gzx)) - (y * kx - x * ky - (gxy - gyx))
      - (z * ky - y * kz - (gyz - gzy)) := by grind
example : (256 : Rat) * 7 / 8 = 224 := by decide
