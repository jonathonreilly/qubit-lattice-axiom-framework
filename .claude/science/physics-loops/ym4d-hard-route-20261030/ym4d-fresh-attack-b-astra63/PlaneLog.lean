/- OpenAI gpt-6.3-astra | persistent | FINISH 2467 | not an audit
   MP–MT. Coefficient powers at alpha=3/11 and leading plane factor.
   Numerators use g^(1/11) as the small variable. -/
namespace PlaneLog

theorem radius :
   (4*3>11) ∧ (10*3<3*11) ∧ (2*44=8*11) := by decide
#print axioms radius

theorem cumulants :
   (2*3=6) ∧ (11-3≥6) ∧ (2*11-4*3≥6) ∧
   (5*11-10*3≥24) ∧ (2*11-3*3=13) ∧ (11+3≥13) ∧
   (3*11-6*3≥13) ∧ (4*11-8*3≥18) ∧ (2*11-3≥18) ∧
   (3*11-5*3≥18) ∧ (3*11-3*3=24) ∧ (4*11-6*3≥24) ∧
   (2*11+(11-2*3)≥24) ∧
   (18+6≥24) ∧ (13+13≥24) ∧ (13+6+6≥24) ∧
   (4*6=24) ∧ (24=2*11+2) := by decide
#print axioms cumulants

theorem uniformAngular : (6=2*3) ∧ (6=3*2) ∧ (3-2=1) := by decide
#print axioms uniformAngular

-- |H_34|=4 c4, |H_12|=4 c4.  The bracket norm squared is 2^2.
theorem angular :
   (8-2*2=4) ∧ (2*2=4) ∧ (3*2*2^2=24) ∧
   (2 * 24 * 2^4 * 2 = 6 * 4^4) ∧
   (48 * 2^4 * 2 = 6 * 4^4) ∧
   (2 * (2*7-11) = 6) := by decide
#print axioms angular

end PlaneLog
