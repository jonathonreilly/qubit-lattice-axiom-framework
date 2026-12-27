# The cost of sharing information between tensors, and what it can do for the mass gap

lead: anthropic/claude-opus-5-6, 2026-12-27. Written for FINISH rows 2671 and 2672 on the owner's request (consider the whole theory and all its uses, not only the published one).
Marks: READ = read in the source named. DERIVED = follows in a few lines, given here; not checked by another model. ABSTRACT = only the abstract or a library entry was read. IDEA = a proposal, nothing proved. No mass gap is proved here and no band endpoint moves.

## 1. The theory in one page

- READ (OpenAI, "Euclidean geometry in the asymptotic spectrum of tensors", 24 November 2026, introduction, Theorem 1.1). Put the indices of a tensor at points of a Euclidean space. There is a price H, additive under tensor products, that never rises when a linear map acts at one point. A wire that carries one bit from x to y costs |x-y|. One bit shared by a set S of points costs the normalized mean width of its convex hull (unit triangle 3/2, not the 2 of two wires). A sum of m tensors costs at most the largest price plus W(S) log2 m. The price is convex when the points move along lines.
- READ (same, section on crossing). Curvature comes from one identity: two crossing wires are a sum of two tensors, one cheap across one cut and one cheap across the other, with t^2+u^2 shared between them. The construction starts from Anthropic's crossing (VP versus VNP).
- READ (OpenAI, "Arithmetic tensor geometry", 11 December 2026, Theorem 1.1 with (1.1)). Size matters here. If Y = Z+G+L, Y a product of shared indices, Z with b fractional bits, G divisible by 2^q, alpha = log(1+3|L|/|Y|) in Frobenius norm, beta = b/(b+q), alpha+beta < 1, then (1-alpha-beta)(P(Y)-P(Z)) <= (alpha+beta) diam(S) log D_Y + W(S) log 3. This corrects our earlier remark that the theory ignores how large the numbers are. The November price does ignore it; this inequality does not. But it is a statement about targets Y that are products of shared indices, and D_Y counts all entries.
- Library entries wire-perimeter and postselected-witness (READ there): a sum of M wire images of cost c has squared overlap at most M 2^((c-w)/W(S)) with such a target. The same law is in arXiv:2612.39574 (ABSTRACT).

## 2. The version that keeps track of size, and our cold box inside it

READ: Jensen and Vrana, arXiv:1807.05130, Theorem 4.1; Vrana, arXiv:2008.11108, Theorem 1.1. Replace "local linear maps" by "local operations with a success probability". The admissible prices are then functionals f with f(sqrt(p) psi) = p^alpha f(psi), 0 <= alpha <= 1, multiplicative, additive on direct sums, monotone under trace-nonincreasing local operations. For two sites they are exactly f_alpha(psi) = Tr rho^alpha, rho the reduced density of psi. For k sites a family F^(alpha,theta) is known, theta a probability on the sites; whether there are more is open. At alpha = 0 one gets the size-blind theory of section 1.

DERIVED. Let T be the transfer matrix of a spatial box, Z(t) = Tr T^t, and psi_t the kernel of T^t read as a state on two slices. Then rho = T^(2t) and

  f_alpha(psi_t) = Z(2 alpha t)   (0 < alpha <= 1; T^(2 alpha t) is trace class).

So every two-site price is a partition function at another temperature, and

  p(r) = 2 log Z(r,(2r)^3) - log Z((2r)^4) = H_(1/2)(psi_r),

the Renyi entropy of order 1/2 of the state that half a torus of side 2r puts on its two end slices. It is the logarithm of the largest squared overlap with an unnormalized maximally entangled pair. (alpha = 1 gives the purity of row 839, identity I2, seen from the thermal side; a random 6 by 6 matrix agrees to 9 decimals.) In words: a box is cold exactly when the two ends share less than 1/46 of a nat = 0.03 bits in this measure. The published theory therefore contains our criterion as its two-site case. All of that is a dictionary and restates the gap.

DERIVED, numbers. For free photons in the box r x (2r)^3, without zero modes and flux sectors (both only add), p = 1.943 at every scale; for one free massless scalar field, without its zero mode, 0.972; for three free photons 5.83. Our proved entrance is p <= 1/46 = 0.022, and the unchecked one of row 2665 is p <= log(7/6) = 0.154. Correction, 27 December, from the first hour of row 2672: the entrance cannot be raised to the photon's value. A theory with two equal vacua has p = log 2 = 0.693 at every size, so no entrance above log 2 exists for any shape of box, and symmetry with positivity alone gives at most 0.166 for the shape r x (2r)^3 (one-coupling.md, section 8.3). Raising the entrance is therefore a small gain. Our own simulation (GUIDE; no-gap-account.md, section 8.3) has p = 5.7, 3.7, 1.4, 0.5, 0.2 for SU(2) at r sqrt(sigma) = 1.0, 1.2, 1.43, 1.6, 1.8: the whole difficulty is to prove that fall.

## 3. What no result of this theory can do by itself

DERIVED. A price inequality that holds for all tensors holds for the boxes of a free photon theory, where every reading is the same at all scales. So it cannot force a reading to fall from above the photon value. It can do two things: (i) raise the value below which the fall is automatic; (ii) count something that the group makes expensive, if the measure of Yang-Mills theory is used as well. Softly broken N = 2 SU(2) theory has the same colour indices and a massless photon, so the presence of colour indices alone cannot be the reason.

Three known obstructions from our record and library: the November price sees support only, so diagonals (1,eps) and (1,1) cost the same; the crossing decomposition has large coefficients (library entry fermion-crossing: relative branch size must grow), so it is not stable in norm as it stands; Haar boundary states come with no given low-rank structure.

## 4. Uses, by what they would do here

Each is an IDEA with the first test that would kill it.

1. Raise the entrance. With only two ends we use f_(1/2) and f_1. A torus of side 2r cut into eight or sixteen pieces is a many-site tensor, and gluing is a local operation, so every F^(alpha,theta) gives an inequality between the readings of the pieces and of the whole. Do they give a doubling law with an entrance above log(7/6)? Test: a free massless field must violate the hypothesis or saturate the law.
2. Geometry with size. Do Euclidean prices exist for alpha > 0? Two sites: wire price (1-alpha)|x-y| for flat wires, Renyi entropies for weighted ones. If a flat family exists, the reading of a long box would satisfy a quadratic (parallelogram) inequality between two crossing directions, which reflection positivity does not give. This is a tool nobody has built, as far as the searches of 26 and 27 December show. Test: the crossing identity needs branches of bounded norm; if the norm loss is exponential for every alpha > 0, the flat family does not exist, and that is a theorem worth having.
3. Colour wires. In the character expansion a U(1) sheet carries only a label; an SU(2) sheet of spin j also carries wires of dimension 2j+1 along its edges. In the size-blind price that is an extra cost, length times log(2j+1), which U(1) does not pay. The question is whether the actual weights make the field pay it at large distance. Test: the N = 2 theory pays it locally and still has a photon, so the argument must use what is integrated out.
4. Approximate preparation. If a cheap network approximates the slice-to-slice state, the overlap law bounds how much is shared; if the state shares a definite amount at every scale, any network of local pieces that prepares it needs at least a definite budget through each shell. Compare that budget with what the Yang-Mills measure supplies at one physical size.
5. Interpolation. Prices are convex when sites move together. Read as the size of a box, that is a convexity in shape that goes beyond log-convexity of Z(t) in one direction. Test: write it out for f_alpha and compare with Hölder; if it is the same inequality, the use is dead.
6. Path averages and log loss. arXiv:2612.21913 (READ in part) shows a heat equation from averaging prices over random placements, and that the price curve lies above its tangent by a multiple of the expected log loss from using wrong odds. The analogue here is the response of a reading to the coupling (relative entropy), which is where Theorem 3.6 of row 2648 lives. Test: does it improve the factor r in |dp/dbeta|?
7. Arithmetic. The moments of SU(2) traces are integers (Catalan numbers), so Z of a finite box is a power series in beta with rational coefficients of controlled denominators. The December comparison across places bounds sizes at one place by sizes at others. Whether that says anything uniform in the volume is unknown; the denominators grow with the volume, which is the likely death.
8. Grid state sums. "Paths, trees and grids separate Valiant's hierarchy" (READ, section on cuts) prices the state sum of a square grid, the same kind of object as a lattice partition function, by using a different cut for each term. It is a hardness result for exact formulas, not a statement about correlations. Its device, one price for terms that are cheap across different cuts, is what a proof with different ordered regions in different field configurations would need.

## 5. What outside readers say

The finite Euclidean core has a Lean formalization, and other groups already use it: Bell pairs and Regge curvature (arXiv:2612.41042), post-selected circuits (2612.39574), noncommutative circuits (2612.06725), diversities (2612.34058). Critics point to earlier uncredited work on diversities and to comparisons with physics that prove nothing about physics. A search on 26 and 27 December found no use on lattice gauge theory, partition functions or correlation length. Separate and older: tensor renormalization as a road to the gap (Meurice, arXiv:2612.06189, READ in part) lays out a programme with numerical tests and does not use prices.

## 6. Order of attack

3 with 4 (the only ones that can see the group) and 2 (a tool nobody has built; a refutation is also a result). Use 1 is limited by log 2. For two sites use 5 is Hoelder's inequality (row 2672). 6 is a quick test, 7 a long shot. Since 27 December separate attacks run: 2673 (use 2), 2674 (use 3), 2675 (own choice from the sources), 2676 (tensor renormalization with prices), 2677 (uses taken from networks, curved space and circuits), 2678 (try to prove that prices cannot do it).
