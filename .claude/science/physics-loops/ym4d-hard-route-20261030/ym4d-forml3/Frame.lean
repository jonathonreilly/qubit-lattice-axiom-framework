import Init

set_option autoImplicit false

namespace FormL3

universe u

structure GroupLaws (G : Type u) where
  one : G
  mul : G → G → G
  inv : G → G
  assoc : ∀ (a b c : G), mul (mul a b) c = mul a (mul b c)
  one_mul : ∀ (a : G), mul one a = a
  mul_one : ∀ (a : G), mul a one = a
  inv_mul : ∀ (a : G), mul (inv a) a = one
  mul_inv : ∀ (a : G), mul a (inv a) = one

namespace GroupLaws

variable {G : Type u}

theorem undoRight (s : GroupLaws G) (a b : G) :
    s.mul (s.mul a (s.inv b)) b = a := by
  rw [s.assoc, s.inv_mul, s.mul_one]

theorem undoLeft (s : GroupLaws G) (a b : G) :
    s.mul (s.inv a) (s.mul a b) = b := by
  rw [← s.assoc, s.inv_mul, s.one_mul]

def storeLoop (s : GroupLaws G) (pv edge pw coarse : G) : G :=
  s.mul (s.mul (s.mul pv edge) (s.inv pw)) (s.inv coarse)

theorem readStoredLoop (s : GroupLaws G) (pv edge pw coarse : G) :
    s.mul (s.inv pv) (s.mul (s.mul (s.storeLoop pv edge pw coarse) coarse) pw)
      = edge := by
  unfold storeLoop
  rw [s.undoRight (s.mul (s.mul pv edge) (s.inv pw)) coarse,
      s.undoRight (s.mul pv edge) pw, s.undoLeft pv edge]

theorem sewSharedFrame (s : GroupLaws G) (left frame edge : G) :
    s.mul (s.mul left frame) (s.mul (s.inv frame) edge) = s.mul left edge := by
  rw [s.assoc left frame (s.mul (s.inv frame) edge),
      ← s.assoc frame (s.inv frame) edge, s.mul_inv frame, s.one_mul edge]

end GroupLaws

#print axioms GroupLaws.readStoredLoop
#print axioms GroupLaws.sewSharedFrame

end FormL3
