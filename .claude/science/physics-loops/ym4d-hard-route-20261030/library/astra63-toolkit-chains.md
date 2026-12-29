*Row 2756, gpt-6.3-astra max, state after its first session, 29 December 2026, 17:08 UTC. Written by the author, NOT CHECKED by another model, Lean drafts not run. The job goes on; the final file will replace this one.*

# A neutral estimate for the Wilson field

> Expert prompt, reconstructed in the spirit of Tadeusz Balaban.
> Build a gauge-covariant block integration that measures how much of a slow singlet survives each shell. Keep the signed interaction through the first scale at which it can dissipate. A charged estimate loses the singlet, a spectral test assumes the decay, and a library sweep misses the intermediate estimates. Compute the first gain on the Wilson measure, carry the scale costs, and run the identical calculation on the massless controls.

## Current summary

**ARGUED.** Keep the Clay target, including existence, identification and nontriviality. I chose SU(2) because both the corner bracket and the full four-coordinate face calculation can be paid explicitly. The immediate question is how much an arbitrarily slow **neutral scalar** must change under an update that leaves the Wilson action *exactly fixed*. No purchase, account or other owner resource is needed for this attack.

**PROVED on paper, main result (50), (58), (59).** Consider the ordinary finite four-dimensional periodic Wilson law, \(\beta\ge1\), with lengths as in §§4 and 11, or the law after arbitrary noisy observations of parallel spatial walls as in §5. Pick a deterministic sparse set of time links, split it into seven classes with no shared plaquette within a class, and choose one class uniformly. At each chosen link keep its angle relative to its staple and independently redraw only the direction on the two-sphere. The exterior is unchanged. Write \(\mathcal D(f)=E|f(U')-f(U)|^2/2\) for this **one simultaneous step**, and \(L\) for the positive scalar diffusion generator of the true law. Then
\[
 \mathcal D(f)\le C\|df\|^2,\qquad
 \|df\|^2\le A_*\big(\mathcal D(f)+\|Lf\|^2\big),\qquad
 A_*\le(C\beta(\ell+1))^{C(\ell+1)} .
\]
The list has at most \(99V/\ell^3\) entries in the ordinary law, with \(V\) sites. In a posterior its size is at most \(CV/\ell^3+22V_{\rm wall}\), uniformly in the values and noise. A unit slow eigenfunction of rate \(0<\lambda\le1/(2A_*)\) therefore loses at least \(\lambda/(2A_*)\) in this step. An even gauge-invariant Maxwell wave has exactly zero loss, arbitrarily slow rate and a nonvanishing separated correlation (§9).

**How the proof works.** Two differentiated inputs isolate one face. A Lie bracket recovers the rotation missing at a corner. Testing the iterated identities backwards avoids a double exponential in the cell length (§§2–4). On eleven time links the angular tests leave a common radial coefficient. A second harmonic of the squared Wilson drift, two compensating time links and the positive sphere eigenvalue remove it. Conditional polynomial sublevel bounds pay for all divisions (§11). A one-link heat estimate at the opposite pole permits arbitrarily precise wall reports (§5).

**PROVED on paper, physical separation.** The exact-action version of (39) iterates with telescoping errors. At distances \(R\) with \(\beta=O(\log R)\) take \(\ell\) of order \(\sqrt{\log R}\). The price is \(R^{o(1)}\). A normalized mark with order-one wall prediction must incur at least \(c/A_*\) integrated loss **after** field diffusion time \(R^{2-\epsilon}\) for any fixed \(0<\epsilon<1\). Equations (61)–(63) control the whole wall prediction by the scalar Poisson change, with an optimal ordering of the angular averages. Equations (44), (46), (48) bound imbalanced counts, order tests and individual count groups in the covariance expansion. The Gaussian control in §9.2 passes those latter tests and retains a large common sum.

**FAILED so far.** There is no small upper bound on the surviving slow contribution, no one-box start, and no physical mass proved. The diffusion rate is not the Hamiltonian energy. Next, control the outer tail and the conditional middle term of (63). The late loss in (40) with (50) avoids a global inverse moment. This is an open job. Proofs are by the author, with finite checks described at the end, no independent review and no Lean run. [TRIED.md](TRIED.md) records the attempts. [Input fingerprints](work/sources.sha256) identify the local snapshot.

## 1. Decision and controls

CITED. [Jaffe and Witten §4, p. 6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) include axiomatic existence and a finite positive spectral threshold. The [November README](./_releases/OpenAI-YM-20261104/README.md) describes the comparator outputs and explicitly leaves the gap and uniqueness open. I use neither a construction nor a matching claim below. Bare coupling of order one and order-one running coupling are different. I want bounds on a finite four-torus with constants that can be evaluated when the inverse spacing grows exponentially in the bare Wilson parameter.

CITED as controls, not theorem inputs. In [2732 §4.9](drafts/push/2732.md) fair conditional cell signs are multiplied over a large block. Leaving one sign free hides that block spin. A calculation on thin slabs alone will not see this change. In §4.10 the thin tubes change even the one-face weights. In [2744 §§14.1,14.3](drafts/push/2744.md) an improvement changes sign while all the stress pairs agree. I only need the warning about their inputs, and do not import any Ising, improvement or spectral theorem.

ARGUED. Work inside the original density. The challenge in [2746 §§26–30](drafts/push/2746.md) is the integral over *all* directions of the squared wall force, including rates arbitrarily near zero. At a single link the exceptional posterior in (120) defeats the proposed uniform covariance budget. Multiplying a small probability by the number of wall links is too expensive. The mixed test in [2719 §2](drafts/push/2719.md) sees two parallel links via two others, but dropping an entire axis from the moving field is a large restriction. I will try to reach the actual four-direction response by determining it from far fewer entries. A single action derivative mixes six staples. A second derivative at a different link isolates just one face. The question is whether the resulting control can be passed on, even around a corner.

## 2. A propagation rule on one square

**PROVED on paper.** Use a finite four-dimensional rectangular torus with periods at least four, group SU(2) identified with unit quaternions, metric the unit three-sphere. Give each positive link one variable. Use probability Haar times the normalized weight with negative logarithm, up to a constant,
\[
 S=\beta\sum_p(1-\operatorname{Re}P_p),\qquad \beta\ge1.                 \tag{1}
\]
Here \(P_p\) is the ordered holonomy. Independent fixed central signs multiplying each \(P_p\) are harmless. No boundary, smooth-field or gauge restriction on the sampled configuration will be imposed. Write \(d\) for configuration exterior differentiation, \(\delta\) for its weighted adjoint and \(L=\delta d\) on functions. On one-forms use
\[
 H=d\delta+\delta d,\qquad Q(u)=\|\delta u\|^2+\|du\|^2.
\]
All norms integrate in the stated probability and sum in the indicated component indices. A link projection keeps coefficients on those links. Other variables in their arguments are untouched.

Consider a growing list of links. In one round, whenever two distinct sides of a square are listed, add its other sides. Simultaneous additions use just the old list. No orientation condition. Denote the initial list by \(O\). We will show that after \(k\ge1\) rounds covering the lattice,
\[
 \boxed{\quad \|u\|^2\le K_k\left(Q(u)+\|1_O u\|^2\right),\qquad
         K_k=(C\beta(k+1))^{C(k+1)} .\quad}                            \tag{2}
\]
The constant is absolute. The estimate will apply also to nonclosed forms. In particular there is no assumption about the inverse diffusion moment of a physical source. The first step is a differential identity. We will bound its iterations by working on the *test* side.

The period-two cover on the `plaquette-lines` card would give only one input on each square. One derivative sees a sum over its six incident plaquettes. We use a smaller but differently placed set of inputs below.

### 2.1 The mixed derivative

Let \(X,Y\) be fixed unit invariant frame derivatives on distinct links of a square. They are Killing fields and commute. Left or right multiplication and inversion of the link convention are allowed. Put \({\cal L}_X\) for Lie derivative, \(i_X\) for contraction. On one-forms
\[
 [ {\cal L}_X,\delta ]u=u(\nabla XS),\qquad
 [ {\cal L}_X,[{\cal L}_Y,\delta]]u=u(\nabla XYS).
\]
Indeed unweighted codifferentiation commutes with isometries, the drift term is \(i_{\nabla S}\), and an isometry transports gradients. Thus, with \(w=du\),
\[
\begin{split}
 u(\nabla XYS)={}&XY\delta u-X\delta(d\,u(Y)+i_Yw)
       -Y\delta(d\,u(X)+i_Xw)\\
       &+\delta\big(d(Yu(X))+{\cal L}_Y i_X w\big).                   \tag{3}
\end{split}
\]
This follows by expanding the commutator and using
\({\cal L}_X u=d(u(X))+i_Xdu\), directly the alternating derivative formula. For \(u=df\) it is the independent scalar calculation
\([X,[Y,L]]f=XYLf-XLYf-YLXf+LYXf\), since the unweighted Laplacian commutes with the two flows. The mixed derivative kills every action term except the unique common face. This is where the weight of the actual field enters. Arbitrary extra potentials of individual links do not change the left side, though they can affect estimates on the right.

Contract (3) only on the two *unlisted* links by subtracting the components on the two input links from its left side, and divide by \(\beta\). The subtractions use only listed data with smooth bounded coefficients. Equation (3) now supplies a first order functional of the other two entries, as an expression in the listed entries and the two errors \(\delta u,w\).

### 2.2 Adjacent inputs

Orient the remaining edges \(C,D\) out of their common vertex. Up to cyclic permutation and reversal the word is \(A B C^{-1}D\). Vary the inputs by \(A\mapsto A\exp(t a)\), \(B\mapsto\exp(s b)B\). The double insertion in the real part is \(AabB\). Use the four choices of imaginary unit axes whose products are \(-1,i,j,k\), for example \((i,i),(j,k),(k,i),(i,j)\). Thus the four linear readings differentiate, on the remaining links only, the four coordinates in an orthonormal frame of \(C^{-1}D\). For \(C\mapsto\exp(t c)C,\ D\mapsto\exp(t d')D\) the change is \(C^{-1}(d'-c)D\). Left and right multiplications are real orthogonal. Hence by a transpose with pointwise coefficients the readings give each of
\[
 u(R_a),\qquad R_a=E^C_a-E^D_a,\qquad E^C_a(C)=aC,\quad a=i,j,k.    \tag{4}
\]
All reconstruction coefficients are polynomials of bounded degree in the link coordinates, including the signs. No inverse singular value depending on the field occurs.

The common rotation is really absent from (4). To recover it, take two of these *constant frame* differences. Then
\[
 u([R_a,R_b])=R_a(u(R_b))-R_b(u(R_a))-w(R_a,R_b),\qquad
 [R_a,R_b]=-(E^C_{[a,b]}+E^D_{[a,b]}).                               \tag{5}
\]
The minus sign comes from \(aC\), whose bracket with \(bC\) is \((ba-ab)C\). For cyclic axes \([a,b]=2c\). This gives sums as well as differences, hence all six components. Coefficients in the transpose in (4) are differentiated when the expression is used in (5). Freezing those coefficients in (5) could lose the whole sum. The same recovery also follows by differentiating \(u\) on the two-link motions \((\exp(ta),\exp(-ta))\) and \((\exp(sb),\exp(-sb))\) in a commutator loop, whose two group commutators have the same signed term at order \(ts\).

### 2.3 Opposite inputs

For clarity write the oriented word as \(A B C D\) using inverses as needed. The inputs are \(B,D\). Besides the three imaginary insertions use one repeated derivative at either input, \(X^2 B=-B\), and likewise for \(D\). These readings are supplied by the same nested commutators, now with up to four Killing derivatives, using at least one at each input. Indeed
\[
 \operatorname{ad}_{{\cal L}_{X_1}}\cdots
 \operatorname{ad}_{{\cal L}_{X_j}}\delta=i_{\nabla(X_1\cdots X_j S)} .
\]
Expand the left side. Terms with derivatives of \(u\) to the right of \(\delta\) use the contraction identity of (3) on the innermost derivative, then commute the others through \(d\). Every resulting scalar term uses \(L\) once or \(\delta u\). Each remaining error under \(\delta\) is a product of Lie derivatives of \(i_X w\).

The sixteen readings after subtraction now differentiate the real parts of \(A q C r\) with \(q,r\) ranging over two orthonormal quaternion bases (translations of the four insertions). Use velocities \(A x,y C\). The sum of squares is
\[
 \sum_{q,r}\operatorname{Re}(A(xq+qy)Cr)^2
       =\sum_q|xq+qy|^2=4(|x|^2+|y|^2).                            \tag{6}
\]
The real-part coordinates preserve length, and \(\sum_q qy\bar q=0\) for imaginary \(y\), first on \(1,i,j,k\) by conjugation, then on any orthonormal basis by bilinearity. Polarization gives a left inverse equal to one quarter the transpose. This version costs a further derivative relative to [2719 (5)](drafts/push/2719.md) and avoids making a tangent-only exception.

In either geometry the value of a new component is a sum of a bounded number of differential words on old components, plus errors. For the old components the alphabet is scalar \(L\), single frame derivatives, and multiplication by bounded-degree local polynomials. The word length is bounded by an absolute constant. The scalar error starts with at least one frame derivative on \(\delta u\). The two-form error is a local component of \(w\), or contractions \(i_X w\) followed by Lie derivatives and a single \(\delta\), with possible outer scalar derivatives and multipliers. These descriptions include a change from right to left frames via degree-two rotation matrices. They are linear identities. No term requires multiplying two old components.
## 3. The price of iteration

**PROVED.** We prove (2) without estimating a succession of square roots. The loss from doing that would be exponential in the number of rounds even in the *exponent* on \(\beta\). The useful combination here is a skew differentiation as in the design rule of `skew-flux`, an ordered commutator count suggested by `modular-ode`, and a divergence estimate as in 2719 §2.3. None of the external analytic or spectral theorems on those cards is assumed.

### 3.1 A derivative estimate independent of the number of variables

Fix the global frame \(D_b\) of the three left multiplication derivatives at each link. Write \(J_r z=(D_{b_1}\ldots D_{b_r}z)_{b_1,\dots,b_r}\) for the ordered array on component functions, with its full square-sum norm. We claim for \(z\) in the spectral band \(0\le H\le1\)
\[
           \|J_r z\|\le (C\sqrt\beta)^r r!\,\|z\| .                 \tag{7}
\]
For a fixed finite lattice all spectral manipulations can first be made on finite linear combinations of smooth eigenforms of the elliptic operator on the compact product. Standard compact elliptic spectral theory is used here. Below is the uniform estimate, for which compactness alone gives no constants.

In normal frames the integrated identity on one-forms is
\[
 Q(z)=\|\nabla z\|^2+\langle z,(2I+\nabla^2 S)z\rangle .             \tag{8}
\]
Indeed the mixed second derivatives in \(d\delta_0+\delta_0d\) cancel up to the Ricci contraction, equal to \(2I\) on the product of round three-spheres. Adding \(i_{\nabla S}\) to \(\delta_0\) adds the covariant drift and the Hessian by the product rule. Each plaquette has four incident links and each link six plaquettes. The Hessian has norm at most \(C\beta\) by the bounded row and column sums of its block norms. In the fixed frame, the corresponding operator equation is
\[
              Hz=Lz+B Dz+V z.                                    \tag{9}
\]
Here \(L=\sum_b D_b^*D_b\) is applied componentwise, \(D_b^*=-D_b+D_b S\) with the last term a multiplier. The constant bounded first-order array \(B\) differentiates only on the output link, and has bounded multiplicities. Indeed the sphere connection has constant coefficients in invariant frames by the invariant metric and bracket formula. In the rough derivative square, its cross terms give \(B\), and the remaining connection terms, including the drift times the connection, have degree bounded by an absolute constant. Thus \(V\) is a matrix of local polynomials with bounded row and column multiplicities, coefficients \(O(\beta)\), with a bounded number of monomials of bounded degree per entry. The same is true of the commutator coefficients in
\[
                  [D_b,L]=\sum_c (D_cD_bS)D_c,                    \tag{10}
\]
by Killing invariance. Entries couple only equal or face-neighbor links.

For details of the induction set \(A_r=\sup\|J_r z\|\) over unit vectors in the band. Equations (8)–(9) give \(A_1\le C\sqrt\beta\), and for \(r\ge1\)
\[
 A_{r+1}^2\le A_r\left[
 A_r+C A_{r+1}
    +C\beta(r+1)\sum_{j=0}^r {r\choose j} C^j A_{r-j}\right].       \tag{11}
\]
For the left side use \(\langle J_r z,LJ_r z\rangle\). In \(J_r Lz\) the \(Hz\) term costs \(A_r\) since \(Hz\) is in the same band of norm at most one, and the constant first-order term costs \(C A_{r+1}\). For a product with \(V\), each of \(j\) differentiated coefficient indices has at most a fixed number of choices per matrix entry. Every derivative of order \(j\) there costs \(C^{j+1}\beta\), by differentiating products of bounded length in the quaternion frame. Squared summation over output rows uses bounded column multiplicity. For the commutator expand at one of the \(r\) positions using (10). The index at that position is now an output row of the commutator matrix, and the derivative \(D_c\) in (10) replaces the lost derivative of the argument. Taking \(j\) derivatives on that matrix leaves \(r-j\) on the argument. This gives precisely the same bound times \(r\), and proves (11). These counts would fail for degree or incidence growing with the volume.

Use \(B_r=(K\sqrt\beta)^r r!\) as a majorant. If \(A_j\le B_j\) through \(r\), the sum costs at most \(B_r\exp(C/(K\sqrt\beta))\). Absorb half the \(A_{r+1}^2\) by the elementary product inequality. The remainder is at most \(C'\beta(r+1) B_r^2\) for \(K\ge1\). Increasing \(K\) once proves (7).

### 3.2 Testing a word

A scalar adjoint word of length \(m\) in the alphabet following (6), applied to a component of a band vector \(z\), costs at most
\[
                       (C\beta(m+1))^{C(m+1)}\|z\|               \tag{12}
\]
also with one further full \(J_1\) derivative. Here and in the following use of (12), take one word per output link and sum squares over outputs. The bound holds if the starting components are those of the output links, with a bounded multiplicity. To see the count explicitly, expand \(D_b^*\) into a derivative and a local multiplier. Commute the innermost \(L\) to the right through derivatives by (10) and through multipliers by
\[
 L(Fv)=F Lv+(LF)v-2\sum_b(D_b F)D_b v .
\]
Keep multipliers as individual factors of bounded degree. On any such single factor \(LF\) expands into boundedly many products of bounded-degree factors by the displayed scalar formula for \(L\). Only its own links enter the sum. A commutator either removes this \(L\) or the uncommuted term moves it further to the right. At the final component replace \(Lz\) by (9), with the \(Hz\) alternative treated as another band vector. Repeat. Each elimination increases length by at most a constant, meets at most \(C(m+1)\) positions and creates at most \(C(m+1)\) alternatives including the one reaching the component. Matrix entries change that component only to a bounded-degree neighbor. This gives at most \((C(m+1))^{C(m+1)}\) terms with factors bounded in product by \((C\beta)^{C(m+1)}\). Expanding the remaining derivative products by Leibniz adds at most another such count. The terminal terms on \(H^j z\) have at most \(C(m+1)\) derivatives. For each displacement history the component assignment has multiplicity at most \(C^{m+1}\), by the reverse neighborhood count, so (7) applies after summation. For the extra \(J_1\) use the same proof after expansion, with its free index summed by (7) if on the vector, or by bounded support on a differentiated factor. These arguments also permit a fixed number of extra full frame derivatives. A local Lie derivative on a one-form is a frame derivative of all entries plus a constant bracket matrix on the one indicated link, so its adjoint has the same bounds on the resulting arrays.

### 3.3 Testing the errors and summing

For each terminal component choose a witnessing face for its first appearance. Substitute the identities of §2 backwards. A branch ends on an original component or on one error term. The number of branches per output is at most \(C^{k+1}\), not the number of complete binary proof trees, since substitution is linear. Every branch has word length at most \(C(k+1)\). The multiplicity at any particular link visited by branches from different outputs, counting histories, is at most \(C^{k+1}\) by bounded incidence. The possibly nonlocal operator \(L\) is dealt with by (12), never by counting its summands on an arbitrary input.

Pair the resulting identity with the corresponding component of \(u=z\) in the band. Move the scalar words onto the tests. Contributions ending at listed entries or individual two-form entries cost (12) times \(\|1_Ou\|\) or \(\|du\|\), allowing the indicated multiplicities. When a term ends in \(\delta{\cal L}_{Y_1}\cdots{\cal L}_{Y_j}i_Xw\), move the divergence to \(d\) on the scalar test, then the Lie derivatives by adjunction. Here \(j\le3\) is fixed, so the full derivative version of (12) suffices. On the error side the square sum of \(\|i_Xw\|\) costs at most \(2C^{k+1}\|w\|^2\), since each first leg occurs with bounded history multiplicity.

It is essential to avoid summing a copy of \(\|\delta u\|^2\) for each output. Every term ending there has an innermost \(D_b\) on this scalar error. After all outer adjunctions collect the tests at that index into a single one-form \(v\), in the fixed frame, so the adjoint sum is \(\sum_b D_b^*v_b=\delta v\). If the derivative is in the other invariant frame, convert it to the fixed frame before this adjunction. The extra multipliers are local orthogonal matrices. By the multiplicity bound and (12), \(\|v\|+\|J_1v\|\) costs (12) with an enlarged constant. Hence \(\|\delta v\|^2\le Q(v)\le C(\|J_1v\|^2+\beta\|v\|^2)\) by (8). This proves
\[
 \|u\|^2\le(C\beta(k+1))^{C(k+1)}
          \|u\|\big(\|1_Ou\|+\|du\|+\|\delta u\|\big)
\]
on the band. For arbitrary \(u\), the part above energy one has norm at most \(\sqrt{Q(u)}\). Its removal changes the observed norm by at most that amount, and the energy of the projected vector is at most \(Q(u)\). Squaring and increasing the absolute constant gives (2), first on smooth forms and then by form closure.

**Scope.** The same proof holds on a rectangular set of free links with the complement pinned if the rounds use full free squares. The potentials from partially fixed squares have the same degree and incidence, and only the unique common plaquette matters in (3). For arbitrary reports on a wall the high derivative estimate need not be uniform. We treat that case separately below.
## 4. Sparse placement and a redraw that fixes the action

### 4.1 A list in just one direction

**PROVED.** Fix direction 0. In a rectangular cell of side lengths (edge counts) between \(\ell\) and \(2\ell\), start with the time links on the time axis from its lower corner. Also take the time links starting at time zero of the cell at *all sites of the three spatial axes* through that corner, including their far endpoints. This costs at most \(8\ell+1\) time links. Opposite pairs on each such row give the spatial axis at cell time zero in one round. Now all four axes are present. A rectangle fills from its two axes by adding the far sides from the near corner of each unit square in order of increasing sum of coordinates. More generally the edge in direction \(i\) starting at \(x\) is already on an axis or has \(x_j>0\) for some \(j\ne i\). Use the two sides at \(x-e_j\) in directions \(i,j\). Their starting sum is one smaller. This induction fills all four-dimensional cells in at most \(8\ell+1\) rounds.

Partition each periodic coordinate into intervals of these lengths when its period is at least \(2\ell\), sharing endpoints, for instance by adding the remainder to the last length. Thus all links are covered, including seams. If \(V\) is the site count the initial set satisfies
\[
            O\subset\{\text{time links}\},\qquad |O|\le9V/\ell^3.    \tag{13}
\]
No gauge has been fixed on any line. All translations of the pattern work. The resulting \(K\) in (2) is at most \((C\beta(\ell+1))^{C(\ell+1)}\).

### 4.2 Discard the entire staple angle

**PROVED.** In fact only a part of the motion on the listed links is needed. Fix every link except \(e\). The density on \(U_e\) is proportional to
\(\exp(\beta\operatorname{Re}(U_e B))\) with \(B\) the sum of the six staples, converting an inverse occurrence by conjugating the real-part word. Put \(q=U_e B/|B|\), using \(q=U_e\) when \(B=0\), and \(t=\beta|B|\le6\beta\). Right translation leaves the frame \(aU_e\) unchanged in coordinates. In
\[
 q=c+s n,\quad c=\cos\theta,\ s=\sin\theta,\quad 0<\theta<\pi,\quad n\in S^2
\]
the measure is proportional to \(s^2 e^{tc}d\theta\,dn\), with \(dn\) uniform probability. Keep \(\theta\) and the exterior fixed and resample \(n\) only. This leaves the full Wilson action fixed, even before averaging. Write \(P_e\) on the **three frame coefficients at \(e\)** for subtraction of their conditional mean over \(n\). For every one-form
\[
 \boxed{\quad
 \|u_e\|^2\le C(1+\beta)\big(\|P_e u_e\|^2+\|(du)_{ee}\|^2\big).
 \quad}                                                            \tag{14}
\]
Here \(ee\) denotes the three alternating component pairs within a single sphere. This improves on an unrestricted fresh-link argument. For example, averaging
\((du)_{ab}=D_a u_b-D_b u_a+2u_c\)
for cyclic \(a,b,c\) on a whole link bounds its mean by the full redraw and \(du\), since \(E(D_aS)^2=E D_a^2 S\le6\beta\). That argument does not condition on \(\theta\).

**Proof of (14).** At each \(\theta\) decompose the restriction of the form to this sphere factor into
\(\alpha=f\,d\theta+\alpha_S\). In tangent directions \(v\) of the unit two-sphere the left velocity is
\[
             dq\,\bar q=n\,d\theta+sc\,dn+s^2 n\times dn .
\]
Orthogonally project \(f\) onto \(r\cdot n\) and \(\alpha_S(v)\) onto
\(h\cdot v+g\cdot(n\times v)\), with vectors depending on \(\theta\). The two angular triples are orthogonal. Their squared norms are \(2|h|^2/3,2|g|^2/3\) in unit-sphere coordinates, since \(\int nn^\top dn=I/3\) and \(\int n\,dn=0\). The angular norms in the three-sphere metric cost an extra \(s^{-2}\). The retained frame vector is
\[
 n(n\cdot r)+(I-nn^\top)b+n\times z,\qquad
               b=(ch+sg)/s,\quad z=(sh-cg)/s .                     \tag{15}
\]
Indeed pairing against the displayed left velocity recovers \(\alpha\)'s projection. This subspace contains every constant frame vector. The deleted part is therefore charged entirely to the conditional variance.

Let \(W(\theta)^2\) be the angular mean of the squared norm of \(d\alpha\) in the three-sphere metric. Then
\[
          |h'-r|\le C s W,\qquad |g|\le C s^2 W .                  \tag{16}
\]
For the first bound project \(\partial_\theta\alpha_S-d_S f\) onto \(d_S(a\cdot n)\). Integration by parts uses \(-\Delta_{S^2}(a\cdot n)=2a\cdot n\), obtained from the polar Laplacian on the linear function. For the second, test the two-form \(d_S\alpha_S\) against \((a\cdot n)\) times the unit area form. Integration by parts pairs \(\alpha_S\) against the quarter turn of \(d_S(a\cdot n)\), up to sign. This reads \(2g\cdot a/3\) up to sign. Mixed and angular two-form components scale by \(s^{-1},s^{-2}\) in length. This proves (16), without discarding any derivative of the orthogonal remainder by assumption.

Replacing \(r\) by \(h'\) and \(g\) by zero changes the projected vector in angular norm by at most \(CsW\). What remains is the exact gradient of \(h\cdot n\). Put \(k=h/s\). Its mean is \(c k+s k'/3\) and its angular variance is
\[
                  \tfrac29 s^2 |k'|^2+\tfrac23 s^2|k|^2 .           \tag{17}
\]
Indeed (15) becomes \(ck+s n(n\cdot k')+s n\times k\). After subtracting the mean the two variable parts are even and odd, and the variance of \(nn^\top k'\) is \(2|k'|^2/9\).

Write \(E_\theta\) for the normalized radial integral. Integrate the derivative of \(s^3 c e^{tc}|k|^2\). The endpoints vanish for smooth forms because \(h=O(s)\) from the angular metric factor, with \(h/s\) smooth up to the radial ends by (15) or the smooth left velocity. This gives
\[
 3E_\theta c^2|k|^2
 = E_\theta[(1+tc)s^2|k|^2-2sc\,k\cdot k']
 \le E_\theta[(1+t)s^2|k|^2+c^2|k|^2+s^2|k'|^2] .
\]
Thus (17) controls the squared norm of this exact gradient at price \(C(1+t)\). The difference from the projection costs \(C E_\theta W^2\) in squared norm before paying the price. Orthogonal projection preserves the mean, and the conditional variance of the projection cannot exceed that of the full vector. Adding the deleted part proves (14) after exterior averaging. Approximation in the form norm extends the result. A sharpness check for the power on one link is \(h=s a\) with \(|a|=1\). The gradient norm squared is at least \(2/3\), and the loss is \(2E_\theta s^2/3\le 2/t\) for \(t>0\), since integrating \((s^3e^{tc})'\) gives \(t E_\theta s^2=3E_\theta c\).

### 4.3 What is measured

**PROVED.** Let \(P\) act componentwise by \(P_e\) on \(O\) and zero elsewhere. It is an orthogonal projection in the original law, even for overlapping staples. There is no simultaneous redraw assumption. For a single link use the notation \(U^{(e)}\) for the redraw just defined. Then
\[
 \begin{split}
 \|Pu\|^2&=\tfrac12\sum_{e\in O} E|u_e(U)-u_e(U^{(e)})|^2,\\
 \|u\|^2&\le K\left(Q(u)+\|Pu\|^2\right),\qquad
             K=(C\beta(\ell+1))^{C(\ell+1)} .                      \tag{18}
 \end{split}
\]
This follows by summing (14), since each within-link pair is counted at most once, then using (2). Gauge rotations at the tail act by the same rotation on both frame vectors when \(B\ne0\). For \(B=0\) the alignment convention is immaterial almost surely in the ordinary law. Indeed one other link occurs in just one staple and has a continuous conditional density. Thus for gauge-invariant sources this is a neutral reading.

The full angular redraw can even be replaced at factor two in the upper bound on its loss by a single random half turn, an elementary version of `axis-quadrature`. Rotate \(n\) by \(\pi\) about a uniform independent unit axis \(a\). The new dot product with \(n\) is \(2(a\cdot n)^2-1\), so its density relative to the uniform dot product on \([-1,1]\) is \(1/\sqrt{2(1+x)}\ge1/2\). Azimuth is uniform. Thus the squared half-turn difference averaged over the pair dominates half the full redraw difference. No angular update can by itself change a function of the fixed exterior and angle. The passage through the exterior derivative in (14) is essential.
## 5. Keep every report, including at the opposite pole

**PROVED.** Take one time wall or several distinct parallel walls \(X\), each consisting of all spatial links in its slice. Assume successive wall spacings at least \(2\ell+2\), spatial periods at least \(2\ell\), all periods at least four. Use the same independent reports as in [2746 §§25–28](drafts/push/2746.md), heat at time \(s>0\) with generator \(\Delta/3\) on the unit sphere. Thus the conditional probability \(\nu=\nu_{s,y}\) of the *whole* field has density proportional to
\[
                  e^{-S(U)}\prod_{e\in X} k_s(U_e,y_e).
\]
Use \(\delta_\nu,H_\nu,Q_\nu,L_\nu\) in this density. There is a deterministic list of **time** links \(O\) of size at most
\[
                 C V/\ell^3+2V_{\rm wall},                       \tag{19}
\]
where \(V_{\rm wall}\) counts wall sites, such that for every \(y\) and \(s\)
\[
       \boxed{\quad \|u\|_\nu^2\le K\big(Q_\nu(u)+\|Pu\|_\nu^2\big),
             \qquad K=(C\beta(\ell+1))^{C(\ell+1)} .\quad}          \tag{20}
\]
\(P\) still uses just the action-preserving angular fluctuations (18), now in the posterior norm. These time links have no direct report. In particular the one-link law used in (14) is unchanged with the exterior fixed. There is no threshold on the posterior force covariance, no count of rare reports, and no use of the sign of the Hessian of the full posterior.

Here is why a separate argument is needed for the walls. Applying (7) at order proportional to \(\ell\) with a bound on all the derivatives of \(\log k_s\) would make the estimate deteriorate with \(s\). Even a power loss at every round matters. Instead use a one-link estimate when the noise is small and only *one round* of (3) near the wall when it is larger.

### 5.1 Hodge energy of one strongly pinned sphere

**PROVED.** Let \(\delta_s\) use just the probability \(k_s(q,y)dq\) on \(S^3\). For small \(s>0\),
\[
             \|d\alpha\|^2+\|\delta_s\alpha\|^2
                         \ge c_*s^{-1}\|\alpha\|^2                 \tag{21}
\]
for every one-form. Also at every fixed derivative order \(j\ge1\) the frame derivatives of \(\log k_s\) are at most \(C_j(1+s^{-1})^{C_j}\), uniformly including the poles.

We give details because scalar confinement around \(y\) alone does not control arbitrary one-forms near \(-y\). Write \(\theta=d(q,y),\ a=3/4\). The image formula used in [2746 §28.1](drafts/push/2746.md) is
\[
 k_s=C_0 e^{s/3}s^{-3/2}
       (\sin\theta)^{-1}\sum_{j\in\mathbb Z}(\theta+2\pi j)
                           e^{-a(\theta+2\pi j)^2/s}.              \tag{22}
\]
For a derivation, the radial Laplacian is \(\partial_\theta^2+2\cot\theta\,\partial_\theta\), conjugated by multiplication by \(\sin\theta\) to \(\partial_\theta^2+1\). The sine expansion for the pole mass has coefficients \(l\) for \(\sin(l\theta)/\sin\theta\), by orthogonality with normalized radial weight \(2\sin^2\theta/\pi\) and evaluation at zero. Heating multiplies these by \(e^{-(l^2-1)s/3}\). Fourier expanding the periodized real Gaussian and differentiating gives (22). For \(s\) bounded below, smooth positivity and uniform convergence with all fixed derivatives to the constant one at infinity give the derivative assertions.

For small \(s\) put \(b=\log k_s\). On \(0\le\theta\le\pi/2\) one has up to an additive constant
\[
 b=-a\theta^2/s+\log(\theta/\sin\theta)+O(e^{-c/s})
\]
with every fixed number of derivatives. On \(\pi/2\le\theta\le\pi\) write \(u=\pi-\theta\). The corresponding expression is
\[
 b=-a(\pi-u)^2/s+
      \log\left((\pi-u)(1-e^{-z})/\sin u\right)+O(e^{-c/s}),\quad
 z=4a\pi u/s-\log((\pi+u)/(\pi-u)).                               \tag{23}
\]
To justify derivatives of the errors, pair the omitted terms by reflection in the nearest pole. Their numerators vanish at that pole and after any fixed number of derivatives are bounded by a power of \(s^{-1}\) times a Gaussian of length at least \(3\pi/2\) in the first chart and \(5\pi/2\) in the second. The sum has that bound by Gaussian summation. Division by the distance to the pole costs one more derivative by the integral formula for a difference quotient. The leading quotient is at least \(c e^{-a\theta^2/s}\), since \(z\asymp u/s\). After factoring out this Gaussian its fixed derivatives grow at most polynomially in \(1/s\), by the same difference quotient. This proves the error estimates. The even extensions at the poles give the frame bounds there as well. More explicitly on a ball of radius \(s\) rescale the normal coordinates by \(s\) and use the even smooth radial expressions, with each division by radius of an odd derivative bounded by the next derivative. Outside these balls the polar coordinate derivative factors cost at most fixed powers of \(1/s\).

Use two estimates for the form. Near \(\theta=0\), say \(\theta\le1\), \(\nabla^2(-b)\ge c I/s\) by the radial and tangential eigenvalues \(-b''\) and \(-b'\cot\theta\), so (8) proves the claim on that support. Away from zero conjugate the weighted form to unweighted Haar by \(\alpha\mapsto e^{b/2}\alpha\). In addition to the nonnegative rough derivative and \(2I\), the potential is
\[
                  (|\nabla b|^2/4+\Delta b/2)I-\nabla^2 b.         \tag{24}
\]
This follows by expanding the derivative of \(e^{-b/2}\) and integrating the cross term once. For \(\theta\ge1/2,\ \pi-\theta\ge M s\), where \(M\) is a sufficiently large fixed number, this potential is at least \(c I/s^2\). Indeed in the second chart the logarithmic term in (23) has first and second derivatives bounded by \(C/u,C/u^2\). For the exponential factor use \(z\asymp u/s,\ |z'|\le C/s,\ |z''|\le C\) and \(u\ge Ms\). Thus \(|\nabla b|\ge c/s\), while the Hessian norm is bounded by \(C/s+C/(su)+C/u^2\), allowing absorption by choosing \(M\) large and then \(s\) small. The first chart away from zero has the same conclusion directly.

In the remaining ball set \(x=u/s\le M\). After subtraction of a constant the radial log converges in \(C^2\) in rescaled normal coordinates to
\[
              B(x)=\log(\sinh(\kappa x)/(\kappa x)),\quad
                        \kappa=2a\pi .
\]
Indeed the leading numerator in (22) there after removal of \(2e^{-a\pi^2/s}\) is \(e^{-as x^2}(\pi\sinh(\kappa x)-s x\cosh(\kappa x))\), and the denominator is \(\sin(sx)\). The even quotient gives convergence also at zero. The limiting eigenvalues of \(s^2\nabla^2 b\) are \(B''\) and \(B'/x\) twice. Both are positive and \(B''\le B'/x\). Positivity follows from \(\sinh v>v\), \(v=\kappa x>0\), and the common value at zero is \(\kappa^2/3\). The comparison reduces to
\[
        v\sinh v\cosh v+v^2-2\sinh^2v\ge0.
\]
In the series of \((v/2)\sinh(2v)+v^2-\cosh(2v)+1\) the quadratic coefficient vanishes and those of \(v^{2j}\) for \(j\ge2\) are \(2^{2j}(j/2-1)/(2j)!\). Consequently half the trace minus the largest eigenvalue is at least \(B''/2\), uniformly positive on \([0,M]\). This proves the required bound in (24) even at the antipode.

Finally choose two smooth real cutoffs whose squares sum to one, subordinate to the near and far regions overlapping at \(1/2<\theta<1\). The sum of their form energies equals the original energy plus the integral of the sum of squared cutoff gradients times \(|\alpha|^2\) by (8). This bounded error is absorbed for small \(s\). This proves (21).

### 5.2 Join the two estimates

**PROVED.** Include all time links touching a wall in \(O\). Between two successive walls use the cell construction of §4.1 on the closed interval of slices strictly between them, with the three periodic spatial coordinates. The length in time edges is at least \(2\ell\), so (19) follows. Write \(W\) for the wall link indices, \(F\) for their complement. The additional time links, though in \(F\), are already listed. All rounds inside the cells use only full free squares.

With \(u_W,u_F\) the corresponding restrictions, let \(Q_W,Q_F\) stand for their individual energies in the full posterior. By (8) all cross terms come from the mixed Wilson Hessian. The report potentials are diagonal in link indices. Thus
\[
        Q_W+Q_F\le Q_\nu(u)+C\beta\|u_W\|\|u_F\| .                 \tag{25}
\]
Freeze the wall values. On the free variables the conditional one-form energy of \(u_F\) is bounded after averaging by \(Q_F\), because the extra squares are the derivatives of \(u_F\) along \(W\). In (2) use the free cells, with the already listed extra time links. The one-link proof (14) applies throughout. Hence for some \(K_0\ge 2+\beta\) of the size in (20),
\[
                   \|u_F\|^2\le K_0(Q_F+\|Pu\|^2).                \tag{26}
\]
The constants are uniform in the frozen wall values.

Normalize \(\|u\|=1\), put \(D=Q_\nu(u)+\|Pu\|^2\), and assume \(D\le1\). When \(s\) is small, (21) gives
\[
                   Q_W\ge(c_*/(2s)-C\beta^2)\|u_W\|^2.            \tag{27}
\]
For this step one can condition separately at each wall link in (8). The diagonal one-link expression uses the heat weight times \(e^l\), where \(l\) is linear on a sphere with \(|dl|\le6\beta\). Under the isometry multiplying a form by \(e^{l/2}\) up to normalization, exterior differentiation and its weighted adjoint change by exterior multiplication and contraction by \(-dl/2\). The squared pair costs at least half its heat-only value minus \(C\beta^2\) times the squared norm. Sum over the wall outputs. All other rough squares are nonnegative and the off-diagonal Wilson matrix costs at most \(C\beta\). This proves (27).

In particular, for \(s\le c_1 K_0^{-6}\), (25) and (27) imply
\(\|u_W\|\le C(\sqrt{sD}+\beta s)\). Insert in \(1=\|u_W\|^2+\|u_F\|^2\) using (25)–(26). By taking \(c_1\) small, \(\|u_W\|^2+C K_0\beta\|u_W\|\le1/2\), so \(D\ge1/(2K_0)\).

For \(s\ge c_1 K_0^{-6}\) the derivatives needed for a **single** application of (3)–(6) cost at most \(C K_0^C\). In detail, keep only outputs in \(W\), using the two time links of the plaquette immediately above each wall edge as the opposite inputs. Both are listed. The calculation in §3 gives, for the band vector \(z=1_{[0,1]}(H_\nu)u\),
\[
        \|z_W\|^2\le C K_0^C \|z\|
          \big(\|1_Oz\|+\sqrt{Q_\nu(z)}\big).                     \tag{28}
\]
Only a bounded derivative order is used because the depth is one. In (9)–(12) the additional coefficients are one-link functions, obeying the polynomial bounds of §5.1 through any such fixed order. Their derivatives have just one possible link index. Leibniz and (10) therefore give the stated price without any higher order bound for the full depth. The left side is the restricted pairing, so there is no division by its norm. Now \(\|u-z\|\le\sqrt D\) and (14) gives \(\|1_Ou\|\le C\sqrt{1+\beta}\sqrt D\). Thus \(\|u_W\|\le C K_0^C D^{1/4}\). Equations (25)–(26) imply \(1\le C K_0^C D^{1/4}\). A fixed power of \(K_0\) is still of the size in (20). This proves the uniform posterior statement.

The argument requires no assertion that the singular zero-time conditional law has derivatives along frozen links. It works up to that endpoint from every positive time. The heat estimate and the one-round test do different jobs.
## 6. How much of a physical signal this removes

**PROVED.** Use either the true unconditioned law (18) or any of the true posterior laws (20). Drop the probability subscript for this section. \(P\) acts on one-forms. In particular it is not a pinning potential in the action. Fix \(0<\lambda\le1\). For a real scalar \(G\) put
\[
 v_\lambda(G)=(H+\lambda P)^{-1}dG,\qquad
 B_\lambda(F,G)=\langle dF,v_\lambda(G)\rangle,\qquad
 N_G=\operatorname{sd}(G).
\]
At \(\lambda=0\), \(v_0=dL^{-1}(G-EG)\), so \(B_0=\operatorname{Cov}\). Indeed \(Hd=dL\). The scalar nullspace is constant by connectedness. A zero one-form would be closed, hence exact on the simply connected finite product by path integration, and coclosed, hence zero. Compact ellipticity gives a positive bottom at each fixed law, with no uniformity inferred at zero. The differentiations defining \(B\) extend by the bounds below to \(L^2\) sources. In estimations using only the form equation, \(dG\) acts as \(v\mapsto\langle G,\delta v\rangle\).

### 6.1 Uniform bounds and a positive subtraction

Let distance be in the graph of links joined by a common plaquette. Suppose \(F,G\) read sets of links at distance at least \(R\). Then
\[
\begin{split}
 0\le B_\lambda(G,G)&\le N_G^2,\\
 |B_\lambda(F,G)|&\le 2 e^{-\alpha R}N_F N_G,\qquad
                 \alpha=c\sqrt{\lambda/(\beta K)},\\
 \operatorname{Cov}(F,G)
   &=B_\lambda(F,G)+
          \int_0^\lambda\langle P v_b(F),P v_b(G)\rangle\,db,\\
 \int_0^\infty\|P v_b(G)\|^2\,db &\le N_G^2 .                        \tag{29}
\end{split}
\]
The first and last inequalities need no separation. There is no number of links in the estimates.

**Proof.** Put \(A_\lambda=H+\lambda P\), which dominates \(\lambda I/K\) by (18) or (20). The energy of \(v=v_\lambda\) equals \(\langle G-EG,\delta v\rangle\le N_G\langle v,A_\lambda v\rangle^{1/2}\). Use the deterministic weight \(w_e=e^{\alpha\min(R,\operatorname{dist}(e,\operatorname{supp}G))}\). It commutes with \(P\), although \(P_e\) can use all incident staples. The difference between the energy of \(wv\) and \(\langle w^2v,A_\lambda v\rangle\) is bounded by \(C\beta\alpha^2\|wv\|^2\) for \(\alpha\le1\). In (8) only the off-diagonal blocks survive, with factor \(-(w_e-w_f)^2\) on the real pairing at an unordered pair. Their row sums are bounded by \(C\beta\) even in the posterior. Choose \(c\) so the error is absorbed by half the weighted energy. The source equals the unweighted one since \(w=1\) there. Thus
\[
           \langle wv,A_\lambda wv\rangle\le2N_G^2,\qquad
           \|wv\|\le\sqrt{2K/\lambda}\,N_G .                       \tag{30}
\]
Pair \(wv\) against \(dF\), integrating by parts without differentiating \(F\) in the bound. This proves the second line of (29). Differentiate the bounded inverse in \(b\) at fixed lattice and use \(P^2=P\), then integrate. Positivity of the remaining diagonal term at any upper endpoint proves the last line. Smooth approximations on the specified link sets and the uniform norm bounds pass the conclusions to square-integrable sources.

Thus with \(b\) fixed, the new integrand is exactly one half the sum over \(O\) of mean products of changes under one shared angular redraw, evaluating the two velocities before and after it. Its integral on **any** positive price interval is a positive bilinear form. This is a decomposition of the covariance of the unmodified law. A small price acting on this small part removes the entire separated covariance up to the displayed error. There is no sign claimed for its individual off-diagonal values.

### 6.2 A bound on the actual wall force in every direction

In this subsection use the posterior \(\nu_{s,y}\) and \(G\) off the walls. Use left frame components on all wall links, with \(\sigma_i=-D_i S\) the original Wilson score. The actual vector of interest is \(J_i=\operatorname{Cov}_\nu(G,\sigma_i)\). Write
\[
 r_\lambda=G-\nu G-\delta_\nu v_\lambda(G),\qquad
 J_i^\lambda=\nu[r_\lambda\sigma_i] .
\]
Then **for every report**, when the separation of \(G\) from the walls is at least \(R\ge2\),
\[
 \boxed{\quad
   |J-J^\lambda|\le C\beta\sqrt{K/\lambda}\ e^{-\alpha(R-1)} N_G,\qquad
   \|r_\lambda\|_\nu^2\le\int_0^\lambda\|Pv_b(G)\|_\nu^2\,db .
 \quad}                                                            \tag{31}
\]
The vector norm includes all wall indices and colors. Its bound permits any direction selected after seeing the whole report. In \(J-J^\lambda\) use the derivatives of the **original** scores:
\(\nu[(\delta_\nu v_\lambda)\sigma_i]=\nu[d\sigma_i\cdot v_\lambda]\).
The Jacobian has deterministic operator norm at most \(C\beta\) by bounded incidence and acts only within one step of the wall. This and (30) give the first bound by Jensen. For the second expand the square and use \(\|\delta_\nu v_\lambda\|^2\le B_\lambda(G,G)\), then (29). Equivalently on centered scalars \(G\mapsto r_\lambda\) is the positive contraction \(I-\delta_\nu A_\lambda^{-1}d\). This is a residual for the *whole* signal, including the slow modes in [2746 §30](drafts/push/2746.md). No lower bound on their rates was inserted.

For an exact representation of what remains at each report,
\[
                 J_i^\lambda=\int_0^\lambda
                 \langle Pv_b(G),Pv_b(\sigma_i)\rangle_\nu\,db .   \tag{32}
\]
The squared norm of a sum of these integrals does not permit dropping the cross terms. In particular the last bound of (29) with \(G=\sigma_i\) cannot simply be summed over all \(i\) at no cost.

### 6.3 The integrated force and ordinary unmodified Poisson response

Return first to the original law \(\mu\) without reports. It suffices now to use the smaller list (13), with **no extra links at walls**. Let \(X\) be the clean walls and \(G\) be supported at distance \(R\ge2\). All of the following right hand quantities use \(\mu\) alone. Then
\[
\begin{split}
 \left(\frac23\int_0^\infty E_{Y_s}|J(s,Y_s)|^2\,ds\right)^{1/2}
 &=\operatorname{sd}_\mu E[G\mid X]\\
 &\le 2e^{-\alpha R}N_G+
           \left(\int_0^\lambda\|P v_b(G)\|_\mu^2\,db\right)^{1/2}\\
 &\le 2e^{-\alpha R}N_G+\sqrt\lambda\,\|P d L^{-1}(G-\mu G)\|_\mu .
                                                                    \tag{33}
\end{split}
\]
In particular the last line involves **no modification even of the diffusion operator**. The norm there is precisely the single-link sum in (18) for the original Poisson solution, with the full equation solved before the angular redraw.

For the equality, put \(p_s(y)\) for the report density, \(q_s(y)=E[G\mid Y_s=y]\). Differentiate the likelihood, moving the matching left derivative onto the true variable by Haar integration and simultaneous rotation of \(X_e,y_e\). Since \(G\) misses the walls, \(D_{y_i}q_s=J_i\). Both \(p_s\) and \(p_sq_s\) solve report heat. Differentiating \(\int p_s q_s^2\) and integrating by parts gives \(-2\int p_s |J|^2/3\). At infinity heat converges to Haar. At zero the clean prediction is recovered in squared norm by approximating it by continuous functions of \(X\) and using these on the reports. Conditional expectation minimizes squared loss and cannot outperform the clean wall by the Markov property of the channel. These arguments also justify the identity for \(L^2\) marks by approximation. For the first inequality take the supremum of (29) over unit centered \(F(X)\) and apply Cauchy–Schwarz to the integral using its total budget for \(F\). For the second, \(\|P v_b\|^2\) decreases since its derivative is \(-2\langle P v_b,A_b^{-1}P v_b\rangle\).

There is a version **with no exponential remainder**. It locates the cost near any separating band. Let \(0\le\chi\le1\) on the link graph be one near \(X\), zero on the support of \(G\), with neighbor differences at most \(C/R\). Let \(A\) include both endpoints of every nonconstant neighbor pair. Set
\[
            m_e=\exp[-c\,\operatorname{dist}(e,A)/\sqrt{\beta K}],
        \qquad v=dL^{-1}(G-\mu G).
\]
Then
\[
 \boxed{\quad
 \operatorname{Var}E[G\mid X]
 \le {C\beta K\over R^2}
       \left(N_G^2+\tfrac12\sum_{e\in O}m_e^2
                    E|v_e(U)-v_e(U^{(e)})|^2\right).
 \quad}                                                            \tag{34}
\]
Indeed \(\langle dF(X),v\rangle=\langle dF,\chi v\rangle\) for smooth \(F\). Thus the variance is at most \(Q(\chi v)\) by integration by parts and duality. The pairing of \(\chi^2v\) with \(Hv=dG\) vanishes. Subtraction using (8) gives \(Q(\chi v)\le C\beta R^{-2}\|1_Av\|^2\). For the last localization use the product rule
\[
 Q(mv)=\langle m^2 v,Hv\rangle+O(c^2/K)\|mv\|^2 .
\]
Here \(\langle m^2v,dG\rangle=\langle\delta(m^2v),G-\mu G\rangle\), bounded by \(N_G\sqrt{Q(m^2v)}\). To bound this energy split the form \(mv\) by the two index multipliers \(m/2\) and \(\sqrt{1-m^2/4}\). Their squares sum to one and both have neighbor differences at most \(Cc/\sqrt{\beta K}\). In the sum of the two energies the diagonal contributions are unchanged and off-diagonal errors are bounded by the sum of squared multiplier differences times the neighboring block norms, just as in (30). Drop the second nonnegative energy. This yields
\[
          Q(m^2v)\le4 Q(mv)+C(c^2/K)\|mv\|^2 .
\]
Consequently \(Q(mv)\le C N_G^2+C(c^2/K)\|mv\|^2\) by Young's inequality. Apply (18) to \(mv\), absorb for small enough \(c\) and use \(P m=m P\). This proves (34). The exterior tails on the right have a weight, not a bound on the possibly very large unweighted velocity there. They cannot be truncated for free.

## 7. A bound for scalar readings under an actual Wilson update

**PROVED.** There is a consequence with neither an inverse on one-forms nor a derivative in the measured quantity. It concerns *neutral scalar functions*, including the slow part of a remote mark in each posterior, not just a velocity chosen to solve a modified equation.

Use (13) in the original law or (19) in any posterior. Color the listed time links in at most seven classes so that two in a class never share a plaquette. Indeed a time link shares plaquettes with at most six other time links. Pad with empty classes. In a class, keep every other link fixed. At each chosen link fix the orbit under left multiplication by the circle \(\exp(\xi a)\) in one fixed color axis. Resample the angles simultaneously and independently with their conditional Wilson densities. For this operation one can also orient the link in reverse, using \(U_e^{-1}\). The conditional independence uses the actual four-link action and the absence of reports on time links. On each orbit the exponent is a linear combination of sine and cosine plus a constant. The conditional angle law is consequently a translate of a probability proportional to \(e^{b\cos\xi}\), \(b\ge0\), including \(b=0\).

Pick the class and one of the three axes uniformly, using the same axis number on the whole class in the prescribed frames. Let \(U'\) be the result. Define the scalar loss by
\[
                 D_O(f)=\tfrac12 E|f(U')-f(U)|^2.                  \tag{35}
\]
The exterior and the orbits are retained, so each class-axis loss is exactly the squared error of an orthogonal conditional expectation. In particular this preserves the actual law. In contrast to (18) the scalar operation can change the action of a sample.

There is a constant \(A\le(C\beta(\ell+1))^{C(\ell+1)}\) such that
\[
 \boxed{\quad
       D_O(f)\le C\|df\|^2,\qquad
       \|df\|^2\le A\big(D_O(f)+\|Lf\|^2\big).
       \quad}                                                       \tag{36}
\]
In any scalar band \(0\le L\le1/(2A)\),
\[
             \frac1{2A}\langle f,Lf\rangle\le D_O(f)
                 \le C\langle f,Lf\rangle .                        \tag{37}
\]
The spectral cutoff is a sufficient range. It is not an asserted bound on the smallest positive eigenvalue. Equation (37) gives a lower bound for how much an arbitrary slow signal has to change in **one simultaneous sparse update**. The order in (35) matters. A sum of separate changes alone would not prove this statement about a simultaneous redraw.

**Proof.** On the circle put the maximum at zero. For \(0\le x\le\pi\), bound the squared difference from the value at zero by \(x\int_0^x |f'(v)|^2\,dv\). On swapping integrals, monotonicity of the density on that arc gives a multiplier at most \(\pi^2/2\) times the density at \(v\). Do the same on the other arc. The variance is no larger, and the result passes to a product by successive conditional expectations and Jensen. This proves the first inequality even before the class-axis average.

For a class and an axis let \(\mathcal I\) be the specified derivatives, \(L_{\mathcal I}=\sum_{j\in\mathcal I}D_j^*D_j\), \(E_{\mathcal I}\) the corresponding conditional expectation. Then
\[
 \sum_{j\in\mathcal I}\|D_j f\|^2
   =\langle f-E_{\mathcal I}f,L_{\mathcal I}f\rangle,\qquad
 \|L_{\mathcal I}f\|^2\le C(\|Lf\|^2+\beta\|df\|^2)                 \tag{38}
\]
in the unconditioned law. The first line follows by orbit integration. For the second apply (8) to the one-form keeping only the indicated orthonormal entries of \(df\). Its connection derivative costs \(C(\|\nabla df\|^2+\|df\|^2)\) by the bounded sphere connection, also with reversed orientations. Use \(Q(df)=\|Lf\|^2\) and (8) on \(df\). In a posterior the same second estimate holds. To see this, write \(F\) for the non-wall indices as in (25). All derivatives of \((df)_F\), including those in wall variables, are paid by \(Q_F+C\beta\|df\|^2\) since the pin Hessian has no free block. And \(Q_F\le Q(df)+C\beta\|df\|^2\) by (25). Thus (38) has no pin constant.

Sum (38) by Cauchy–Schwarz over the at most 21 choices. This bounds \(\|1_O df\|^2\) by
\(C\sqrt{D_O(f)}(\|Lf\|+\sqrt\beta\|df\|)\).
Insert in the uncentered link version (2), or (20) with \(\|P df\|\le\|1_O df\|\). Absorbing half the left side gives (36), for instance with \(A=C(1+\beta)K^2\). The spectral theorem now gives (37). There is no factor equal to the size of a class anywhere in (38).

For gauge-invariant \(f\) the common axis can be fixed once for the whole experiment. In the unconditioned law use a simultaneous global gauge rotation. In a posterior orient each link out of a site off the walls, possible by their spacing, and rotate all non-wall sites by one common group element. The report likelihood is unchanged. This conjugates the chosen circle axes while preserving the orbit experiment and the mark if it is invariant under those transformations. The same invariance holds for scalar spectral filters of such a mark, by the commutation of isometries preserving the density with \(L\). Hence the three averaged losses are equal. The comparison needs only the integrated symmetry. A prescribed exterior need not have three equal losses.

### 7.1 A repeatable time step on the unmodified field

**PROVED.** For the scalar diffusion set \(h_t=e^{-tL}(G-EG)\), \(U(t)=\|h_t\|^2\), \(E(t)=\|dh_t\|^2\). These times are field diffusion times, not Euclidean distances. For \(0<T<T'\),
\[
 \boxed{\quad
 c\int_T^{T'}D_O(h_t)\,dt\le U(T)-U(T')
 \le 2A\int_T^{T'}D_O(h_t)\,dt+A(E(T)-E(T')) .\quad}             \tag{39}
\]
Indeed \(U'=-2E,\ E'=-2\|Lh_t\|^2\), so integrate (36). This applies on every doubling and the end errors telescope across any number of them. For \(T'=\infty\), the two terminal values vanish by connectedness at fixed lattice and \(E(T)\le N_G^2/(2eT)\) by the scalar maximum of \(x e^{-2Tx}\). The same statement holds for each posterior without an exceptional report.

Here is a direct consequence for the **original physical wall problem** using no inverse in the readings. For \(m\in(0,\beta]\), \(T>0\) and \(R\) as in (33), all terms on the right are in the original law with the smaller list (13):
\[
 \begin{split}
 \operatorname{sd} E[G\mid X]
 &\le \big(2e^{-c R\sqrt{m/\beta}}+mT\big)N_G\\
 &\quad+\left(2A\int_T^\infty D_O(h_t)\,dt+
                       {A\over 2eT} N_G^2\right)^{1/2}.              \tag{40}
 \end{split}
\]
Indeed use (30)'s proof with \(H+mI\), lower bound \(m\), to estimate the pairing of a unit wall test with \(L(L+m)^{-1}(G-EG)\). For the complementary multiplier use
\(m(L+m)^{-1}(G-EG)=\int_0^\infty m e^{-mt}h_t\,dt\).
The integral to \(T\) costs at most \(mT N_G\) and the rest at most \(\|h_T\|\). Use (39). One single redraw applied to a spatial wall function itself is invisible. Its effect on a slow scalar *after field diffusion* cannot be so discarded.

**PROVED, slow posterior sector explicitly.** In any posterior let \(G_0=G-\nu G\) and \(q=m(m+L_\nu)^{-1}G_0\), exactly the retained scalar in 2746 §30 for its choice of \(m\). No band limit is needed:
\[
          \|d q\|_\nu^2\le A D_O(q)+A m^2\|G_0\|_\nu^2 .             \tag{41}
\]
This is (36) and the scalar bound \(\|L_\nu q\|\le m\|G_0\|\). The correction is quadratic in the prescribed rate, not in the number of reports. It is possible that \(q\) has very small derivative because its mass is at rates far below \(m\). Equation (39) reaches those rates too, with the lower endpoint \(T\) fixed and \(T'\) allowed to increase without any additional cost in the last term.
## 8. Test the remaining overlap across many disjoint lists

**PROVED.** A stronger cancellation estimate is possible for the *whole* covariance. Group the expansion by how many times each angular fluctuation occurs, summing all orders of the letters **before** taking absolute values. The sum of absolute values of the groups with too few occurrences of even one list is exponentially small. This still allows arbitrarily many occurrences in all lists.

### 8.1 Geometry for the test

Take any finite family of \(M\ge1\) projections \(P_j\) satisfying (18) with common upper constant \(K\) and commuting with deterministic link weights. Use (20) for a posterior. Set \(D\ge1\) an upper bound on the norm of \(\sum_jP_j\), for example one for disjoint lists and \(M\) always.

In the original law we can use \(\ell^2\) **disjoint** lists of time links when \(\ell\) is odd. Use interval lengths between \(\ell\) and \(2\ell\) as in §4. In every coordinate label the first \(\ell\) sites of each half-open interval by \(0,\ldots,\ell-1\), leaving any surplus sites unlabeled. For a fixed label the gaps between its successive sites in this coordinate are the original interval lengths. For \(j,k\) modulo \(\ell\) place a copy of the grid with corner labels
\[
                    (k-j,\ j,\ k,\ j+k).                           \tag{42}
\]
Its time stems have the last three labels fixed. Its three lines of time links at a base time have the specified time label and two of the last three labels fixed. Use the entire line in the remaining coordinate, including surplus sites. For different pairs the spatial triples differ in at least two entries, so a stem cannot intersect any other list. If the time labels agree the spatial triples differ in all three entries, since 2 is invertible. Two spatial lines have at least one common fixed axis, so they too are disjoint. This uses only elementary modular addition. The union has density at most \(9/\ell\) per lattice site and one can use the construction in all four directions separately, retaining disjointness. For a posterior one can instead repeat the grids in the interior cells and include the common exceptional time layers in every list, using \(D=M\). The disjointness assertion concerns the original law.

### 8.2 The estimate

For separated scalar marks define
\[
 {\cal B}(z)=\left\langle dF,
   \left(H+\sum_{j=1}^M(1-z_j)P_j\right)^{-1}dG\right\rangle
       =\sum_{\mathbf n\ge0} b_{\mathbf n} z^{\mathbf n},            \tag{43}
\]
using a complex inner product linear in its second argument. At \(z=\mathbf1\) this is the actual covariance for real marks. At fixed lattice and law the series reaches that point absolutely *after grouping*. Indeed \(H\) has a strictly positive bottom there, so a slightly enlarged closed unit polydisk is admissible by the real part bound. The enlargement may have no useful uniform size. At zero one has the expansion with inverse \(A^{-1}\), \(A=H+\sum_jP_j\), between successive insertions of \(z_jP_j\), also at the two ends. Thus \(b_{\mathbf n}\) sums all orders of the given label counts. No probability law on the ordered products is assumed.

Put \(N=\sum n_j,\ B=KD\), enlarging \(K\) to at least 2. For \(0<a\le1/2\) and any integer \(k\ge1\), let the discarded indices be those satisfying, for **some** \(j\),
\[
                  n_j< k \quad\text{or}\quad n_j<N/(32 B).
\]
Then
\[
 \boxed{\ \sum_{\rm discarded}|b_{\mathbf n}|
 \le C M (1+k)(C B/a)^M
       \exp\left(2ak-cR\sqrt{a/(\beta K)}\right)N_F N_G .\ }       \tag{44}
\]
In particular words may be arbitrarily long in the other lists. Neither a rank factor nor an assumed correlation estimate enters.

**Proof.** First allow \(|z_j|\le1-a\) and all other radii to increase to \(1+a/(2B)\). The real part of the form in (43) dominates
\[
                 Q+a\|P_j u\|^2-a\|u\|^2/(2K)
                 \ \ge\ Q/2+a\|u\|^2/(2K),                        \tag{45}
\]
using (18) and \(a\le1/2\), with \(Q=Q(u)\). Thus the inverse is analytic on a neighborhood of this closed polydisk. One way to see existence is to conjugate the form by \((1+H)^{-1/2}\). The resulting bounded operator and its adjoint have real parts bounded below, hence closed and dense range, and local analyticity follows by a norm series. At the unweighted solution \(v\) its real energy is at most \(2N_G^2\) by (45) and pairing with \(\delta v\). The exponential weight argument in (30) works taking real parts. All complex additions commute with the weights, and the only off-diagonal costs are still the real Wilson Hessian. Consequently \(|{\cal B}(z)|\le C e^{-cR\sqrt{a/(\beta K)}}N_F N_G\).

Cauchy's coefficient bound multiplies this by
\[
       (1-a)^{-n_j}(1+a/(2B))^{-(N-n_j)}
                   \le \exp(2a n_j-a(N-n_j)/(4B)).
\]
For \(n_j<k\) sum \(k\) choices at cost \(e^{2ak}\) and a geometric series for every other coordinate. For \(n_j<N/(32B)\) the exponent is at most \(-aN/(8B)\), so sum all geometric series. The union bound proves (44). This is a use of simultaneous complex radii in which the missing analyticity input on the `common-strip` card can actually be paid. Keeping the other radii exactly one would not have allowed the absolute sum.

There is a posterior force version. Replace the first argument by all \(\sigma_i\) as in (31), so each coefficient is a vector. The same bound holds with the sum of Euclidean norms and \(N_F\) replaced by \(C\beta\sqrt{K/a}\), \(R\) by \(R-1\). Indeed (45) gives the weighted solution norm \(C\sqrt{K/a}N_G\). Apply the original score Jacobian and the vector Cauchy integral. No wall area is paid. With \(M=1\), each occurrence is literally the projection onto the action-preserving fluctuations of the responses on the listed time links.

### 8.3 Size at physical distance

**PROVED as bounds on finite laws along any such sequence.** Let \(R\to\infty\), periods comparable to \(R\) or larger, \(1\le\beta\le C_0\log(2+R)\). For posteriors assume a bounded number of walls separated by at least a positive multiple of \(R\). Choose \(\ell\) odd of order \(\sqrt{\log(2+R)}\). Then \(K,A=R^{o(1)}\), with \(A\) as in (36), and the lists have vanishing density. No choice of a renormalized length has been inferred. These are in particular bounds at fixed physical separations on meshes with the given logarithmic relation.

* For any fixed \(0<\epsilon<1\), taking \(\lambda=R^{-2+\epsilon}\) in (29)–(33) makes the short part \(O(\exp(-R^{\epsilon/3}))\) times the specified input norms for all sufficiently large \(R\). In (31) any interval of noise times of polynomial length has the same conclusion in integrated squared norm with a possible smaller exponent, since \(E N_G^2\le\operatorname{Var}_\mu G\). This only estimates \(J-J^\lambda\).
* In (40) take \(m=R^{-2+\epsilon/2}\), \(T=R^{2-\epsilon}\). Both additive errors vanish for bounded \(N_G\). Thus if a normalized mark retains a fixed wall prediction, the ordinary sparse scalar redraw loss integrated **after** this time is at least \(c/A\). This needs no conversion of the diffusion clock to a physical Hamiltonian.
* In (44) take \(k=\lfloor R^{2-\epsilon}\rfloor\), \(a=R^{-2+3\epsilon/2}\). Then \(ak\le R^{\epsilon/2}\) while \(R\sqrt{a/(\beta K)}=R^{3\epsilon/4-o(1)}\). Even for \(M=4\ell^2,\ D\le M\), the log of the prefactor is \(O((1+\log R)^2)\). Thus the discarded sum is at most \(\exp(-R^{\epsilon/2}) N_F N_G\) eventually, and likewise for the posterior force with just \(N_G\) and the stated placements. The bound holds uniformly for every unit test on the clean wall. In particular by duality the **sum** of the discarded terms contributes at most this error in norm to the prediction. This last statement does not interchange supremum and sum.

**FAILED to go from that loss to smallness at the physical point.** At \(z=\mathbf1\) (45) has no reserve. On a vector \(u\) of small \(Q\), enlarging *all* radii to \(1+\eta\) spends \(\eta\sum\|P_j u\|^2\), which by (18) is at least \(\eta M(\|u\|^2/K-Q(u))\). Thus an extension by the same positive-real-part argument at that point requires an actual bound on the low modes. Nor does a small norm for each individual insertion dispose of all orders. With \(T_j=A^{-1/2}P_jA^{-1/2}\), their sum is \(I-A^{-1/2}HA^{-1/2}\). A unit \(u\) of energy \(q<1/(2K)\) tested via \(A^{1/2}u\) gives its Rayleigh quotient at least \(1-2Kq/M\). The variable-radius estimate excludes imbalanced groups, even in very high total degree. My calculation leaves the balanced groups unresolved.
## 9. Sharp tests against gapless fields

### 9.1 A neutral Maxwell counterexample

**PROVED.** Use the finite noncompact free Maxwell field on the periodic \(n^4\) lattice, \(4\mid n\), with action \(\beta\|d_{\rm lat}A\|^2/2\). Remove exact spatial-temporal gauge gradients and all four harmonic constants by orthogonal projection. Equivalently use the Gaussian on the mean-zero divergence-free subspace. The metric is the ambient link metric restricted to that subspace. On it the precision matrix is \(\beta\Delta_{\rm lat}\), acting componentwise. This follows by expanding the discrete curl square plus divergence square using the commuting differences and their adjoints. We use a sector whose embedding in the link coordinates needs no longitudinal correction.

At time \(t\) read the component \(A_2\) against the normalized real spatial wave proportional to \(\cos(2\pi x_1/n)\), constant in \(x_2,x_3\). Call this scalar \(Z_t\). This is a local-in-time gauge-invariant functional even before projection, by summation in direction 2. Equivalently it is a linear combination of \(12\)-curls on the slice by taking a periodic antiderivative of the zero-mean wave. The span of the \(n\) test vectors is a reducing subspace for the precision operator. Its Gaussian precision is
\[
             \beta(\Delta_{\rm time}+\omega_n^2),\qquad
                    \omega_n^2=4\sin^2(\pi/n).
\]
Take \(F_t=(Z_t^2/E Z_t^2-1)/\sqrt 2\), so \(E F_t=0,\ \|F_t\|=1\). This tests an **even neutral** signal. With three independent colors one can sum the three such marks divided by \(\sqrt3\) for a rotation-invariant example.

For \(\cosh b_n=1+\omega_n^2/2\), the normalized covariance of the \(Z\)'s at lag \(r\) is
\[
  \rho_n(r)=\frac{e^{-b_n r}+e^{-b_n(n-r)}}{1+e^{-b_n n}},
                  \qquad 0\le r\le n .
\]
Indeed the numerator solves the homogeneous second order difference equation off zero and has positive jump of the inverse equation at zero. Dividing by its zero value normalizes the unique inverse column. Since \(n b_n\to 2\pi\), \(E F_0 F_{n/4}=\rho_n(n/4)^2\) tends to a strictly positive constant. The square follows by expressing the second normalized Gaussian as \(\rho Z+\sqrt{1-\rho^2}Z'\) with independent standard inputs.

The scalar diffusion on this subspace is the Gaussian one with unit mobility. The drift stays in the subspace, so the Poisson solution and every heat evolution of \(F_t\) depend only on these spatial transverse waves. Their velocity on **every time link is exactly zero**. This remains true with the gauge redundancy removed, since each of the displayed test vectors is already transverse. Any temporal resampling leaving the spatial wave fixed, or any penalty just on temporal velocity components, is invisible. For example, in a comparison with constraints one may resample on the allowed fiber of temporal variables. One may also keep unconstrained links and add the usual quadratic divergence square and harmonic penalty to the Gaussian action, leaving this transverse calculation unchanged. In that version the time-link resamplings are ordinary nondegenerate conditional Gaussians.

Thus (33) with its final term zero and \(\lambda=1\), (34) with its weighted sum zero and (40) with \(D_O(h_t)=0\) all fail, even if \(\beta\) grows logarithmically. In (43) only the coefficient of index zero survives for these marks. The no-time-motion property alone also refutes (18) and (37) directly. Let \(Z\) read the normalized **constant time wave** of the same nonconstant spatial mode and \(f=Z^2/EZ^2-1\). Acting on this centered polynomial gives \(Lf=2\beta\omega_n^2 f\) by the one-dimensional Gaussian formula. Its nonzero exact gradient has one-form Rayleigh quotient \(2\beta\omega_n^2\to0\), while its time entries vanish. With \(K,A=n^{o(1)}\) the proposed inequalities in this comparison would be contradictory. This last check does not use any inverse formula at separated points. The algebraic failure is already visible in (5), where abelian brackets are zero, and (6), where two opposite variations of equal and opposite oriented size cancel.

### 9.2 What can still imitate the high counts

**PROVED, control of the inference from (43)–(45) alone.** In an auxiliary real Gaussian field on the time circle take precision \(H_0=\Delta_{\rm time}+n^{-2}\) and let \(F,G\) read unit-variance normalized coordinates \(n/4\) apart. On constant one-forms use the component projections onto \(M\) residue classes of sites, \(M\mid n\). Any single such list satisfies
\[
 \|x\|^2\le 2M \sum_{i\ {\rm listed}}|x_i|^2
                         +2M^2\sum_i|x_{i+1}-x_i|^2 .
\]
Telescope each entry from the last listed site and apply Cauchy–Schwarz on the interval. Hence the proof of (44) holds directly with \(K=2M^2,D=1\) and \(\beta=1\) in the localization cost. Take \(M\) fixed or slowly growing on divisible periods. But the same difference equation as in §9.1 now gives a strictly positive limiting correlation since \(n b_n\to1\). In fact every coefficient is nonnegative here. The inverse of \(H_0+I\) has nonnegative entries by expanding in the two shifts divided by \(3+n^{-2}\). The marked projections are nonnegative diagonal matrices. The covariance lives in the balanced high counts. This example is a test of the analytic step. It lacks the SU(2) action, the angular projections and the Lie identities. It does not refute cancellation particular to Wilson in that remaining sum.

### 9.3 The two controls from the brief

**ARGUED with an exact algebra check.** The construction in 2732 §4.9 changes the weight of all links through products of medians. For a closed version with fair signs, if all signs but one are fixed in a block, its spin is that sign times a fixed sign. A neighboring block with specified nonzero neighbor sum therefore biases the last sign by the factor \(\exp(J s c)\), \(c\ne0\). Thus in general the conditional law inside the last cell at fixed exterior is changed even though an untouched free sign hides the product in the slab marginal. The modified density is not the smooth plaquette density used in (3). A smooth long-range interaction would also contribute mixed derivatives which cannot just be removed from the right hand calculation. For the tube construction §4.10, a face of weight one gives zero on the left of the mixed commutator, and division by the Wilson coefficient does not recover the motion there. I have not inferred that each conclusion separately must fail on either model. For the scalar improvement pair of 2744 §14 the source of (5) is absent for either improvement. Knowing the entire stress two-point table would not supply the bracket or the redraw comparison.

**ARGUED.** The fixed-box test in [2722 §7](drafts/push/2722.md) is important. When \(R\) stays fixed and \(\beta\) increases, the exponential in (29) becomes ineffective. Thus the useful scale estimates require growth in size relative to \(\beta\). Even at growing physical distances the charge made here is in field diffusion and in a decomposition of the covariance. A universal Hamiltonian lower edge would require controlling the *sum still present* at the physical point. No identification of the diffusion clock with the inverse physical gap is made.

## 10. Keep the order, and go inside the high counts

**PROVED.** Two further tests work at the physical value of all the untested variables. The first reads the order of the insertions, even when the record is noncommutative. The second resolves the number of occurrences of one letter almost to the diffusive scale. These are bounds on **signed sums**, with a specified grouping, not assertions that the expansion samples random walks.

### 10.1 A permutation recording the order of the labels

In (43) let \(S_j\) be arbitrary permutations of \(q\ge2\) states, acting on columns by permuting the basis. Require that their undirected graph be connected. Start at a fixed state \(a\). On each insertion of \(P_j\) apply \(S_j\), in order starting at the \(G\) end. Let \(c_b\) be the sum of amplitudes finishing in state \(b\), adding all words of each length before summing lengths. Then
\[
 \boxed{\quad
 \left(\sum_b\left|c_b-\frac{\operatorname{Cov}(F,G)}q\right|^2\right)^{1/2}
 \le C\exp\!\left(-\frac{cR}{q\sqrt{M\beta K}}\right)N_FN_G .
 \quad}                                                             \tag{46}
\]
There is no condition on the total length. In particular, the estimate detects order, for example with the permutations interchanging states 1 and 2, and 2 and 3, respectively. It does not require that a label be repeated in consecutive positions.

**Proof.** Put \(A=H+\sum P_j,\ T_j=A^{-1/2}P_j A^{-1/2}\). If \(H\ge hI,\ h>0\) for this fixed lattice, then \(\|\sum T_j\|\le D/(D+h)\) by comparing the quadratic forms of \(\sum P_j\) and \(A\). Also
\[
      \left\|\sum_j T_j\otimes S_j\right\|\le\left\|\sum_jT_j\right\|.
\]
Apply Cauchy–Schwarz between the stacked vectors with entries \((T_j^{1/2}\otimes I)x\) and \((T_j^{1/2}\otimes S_j)y\). The norm series with these insertions and \(A^{-1/2}\) at both ends converges. It is the inverse of
\[
        {\cal H}=H\otimes I+\sum_j P_j\otimes(I-S_j).
\]
Thus \(c_b=\langle dF\otimes e_b,{\cal H}^{-1}(dG\otimes e_a)\rangle\). The constant state vector gives exactly the stated mean in each component. On its orthogonal complement, writing \(Q\) for the sum of the component energies,
\[
 \begin{split}
 \operatorname{Re}\langle u,{\cal H}u\rangle
    &=Q(u)+\tfrac12\sum_j \|P_j(I-S_j)u\|^2,\\
 c q^{-2}\|u\|^2
    &\le \sum_j\|(I-S_j)u\|^2
      \le K\big(4M Q(u)+\sum_j\|P_j(I-S_j)u\|^2\big).
 \end{split}                                                       \tag{47}
\]
Indeed the first inequality follows by summing squared pair differences divided by \(2q\), telescoping each pair along a simple path of length below \(q\). The second is (18) or (20) on each difference, since permutations commute with \(H\). The real energy thus dominates \(Q/2+c\|u\|^2/(KMq^2)\). The weights in (30) commute with all the new terms. Use the projection of \(e_a\) off the constants at the source and an arbitrary unit vector at the test. The weighted real energy is bounded by \(C N_G^2\), giving (46) by duality. In the wall-force version take the Euclidean norm over **both** final states and all score components, replace \(R\) by \(R-1\) and \(N_F\) by \(C\beta q\sqrt{KM}\), by the same weighted norm and Jacobian estimate as (31).

For §8.3 the difference in (46) tends to zero exponentially in a power of \(R\) even in the sum of the absolute errors for \(q\le R^{1-\epsilon}\). This holds for arbitrary choices of the permutations for each lattice. In the Maxwell example with only time lists all words except the empty word vanish, so (46) already fails for one transposition.

### 10.2 A sharper scale for one count

Let \(C_k\) be the sum for exactly \(k\) uses of a designated list, with all other counts unrestricted. Its generating function is
\[
 B(z)=\langle dF,(H+(1-z)P)^{-1}dG\rangle,\quad P=P_j .
\]
In particular \(C_k\) is defined by grouping in (43), and is independent of the other lists. Then
\[
 \begin{split}
 |B(e^{i\theta})|&\le C\exp(-cR\sqrt{|\theta|/(\beta K)})N_FN_G,
                           \qquad -\pi\le\theta\le\pi,\\
 \sup_{k\ge0}|C_k| &\le C\min(1,\beta K/R^2)N_FN_G,\\
 \sup_{0\le r<q}\left|\sum_{k\equiv r\bmod q} C_k-
                       \operatorname{Cov}(F,G)/q\right|
   &\le C q^{-1}\exp(-c R/\sqrt{q\beta K})N_FN_G
                  \qquad (2\le q\le R^2/(\beta K)).
 \end{split}                                                       \tag{48}
\]
The square root of the phase in the first line matters. The real part of \(1-e^{i\theta}\) alone would give the absolute phase in the exponent.

**Proof.** Multiply the whole form by \(e^{i\varphi}\) with \(\varphi=(\pi/4)\operatorname{sign}(\theta)\) for nonzero \(\theta\). The new real part dominates \(c(Q+|\theta|\|Pu\|^2)\), hence \(c'(Q+|\theta|\|u\|^2/K)\). Indeed \((1-\cos\theta+|\sin\theta|)/\sqrt2\ge c|\theta|\). There is now an imaginary first order cost from the real spatial weight, which cannot simply be dropped.

Here is the needed estimate. Let \(f_e\) be the truncated link distance in (30), \(w=e^{\alpha f}\), \(x=wv\). Write \(J=[f,H]\). On the form domain, for \(|t|\le1\),
\[
 e^{itf} H e^{-itf}=H+it J+E_t,\quad \|E_t\|\le C\beta t^2,\qquad
 w H w^{-1}=H+\alpha J+E',\quad \|E'\|\le C\beta\alpha^2 .
\]
Only the neighboring Wilson Hessian blocks change, so both remainder bounds follow from the scalar exponential remainders and the row sum bound. Positivity of the first expression for **both signs** of \(t\) gives
\[
       |\langle x,Jx\rangle|\le Q(x)/t+C\beta t\|x\|^2,\qquad 0<t\le1.
\]
Choose \(t=C_1\alpha\) with \(C_1\) a large absolute constant. Thus we lose an arbitrarily small fixed fraction of \(Q(x)\) and \(C_2\beta\alpha^2\|x\|^2\) in the rotated real energy. With \(\alpha=c_2\sqrt{|\theta|/(\beta K)}\) both costs are absorbed. The source pairing with \(w^2v\) is unchanged, bounded by \(N_G\sqrt{Q(v)}\), and the unweighted rotated equation gives \(Q(v)\le C N_G^2\). This proves the first line by testing at the far support, including \(\theta=0\) by covariance Cauchy–Schwarz. Fourier inversion and integration of \(\exp(-x\sqrt{\theta})\) prove the second. The finite Fourier filter for the third costs at most \(2C q^{-1}\sum_{s\ge1}\exp(-c R\sqrt{s/(q\beta K)})\) times the norm product. For \(R/\sqrt{q\beta K}\ge1\) extracting half the first exponent leaves a convergent numerical series. This proves (48). In §8.3 even the sum of the absolute errors over residues vanishes for \(q\le R^{2-\epsilon}\).

For completeness, a joint estimate on **every** fixed count vector, including balanced ones, follows without rotating. On the unit torus take a letter with maximum \(|\theta_j|\) in \([0,\pi]\). The unrotated cost is at least \(c\max|\theta_j|^2\), hence (30) bounds the modulus by \(C e^{-cR\max|\theta_j|/\sqrt{\beta K}}N_FN_G\). Use \(\max|\theta_j|\ge\sum|\theta_j|/M\) and integrate each variable to get
\[
      \sup_{\mathbf n}|b_{\mathbf n}|
        \le C\min(1,C M\sqrt{\beta K}/R)^M N_FN_G.                 \tag{49}
\]
Rotating separately for different signs inside the *same* equation would require a new argument.

**FAILED as a bound on the total.** The control of §9.2 also passes (46), (48) and (49) by the proofs just given. Uniform signed contributions by final state can have a large common mean. A small individual coefficient or even a small sum over all imbalanced coefficients does not pay for the number of balanced ones. The common mean is precisely where the physical answer is.


## 11. The slow scalar must change even at exactly fixed action

**PROVED on paper.** There is a stronger unmodified-field conclusion. In (35)–(41) one can redraw only the **directions** \(n\) in §4.2. The operation on the scalar now leaves the full action exactly the same, for every single draw. There is no change of a time-link staple angle, thermal noise in the total action, or use of an auxiliary inverse in the measured loss. The price is an absolute increase in the thickness of the list and in the exponent constant. The assertion includes all the posteriors in (20).

Require spatial periods at least 10 for the following convenient placement. At each time link of \(O\) put a patch \(T\) of time links at the same step in time. Its spatial positions relative to its center are
\[
           0,\quad \pm e_1,\pm e_2,\pm e_3,\quad
                      \pm2e_1,\pm3e_1 .
\]
Write \(\mathcal T\) for the union, so \(|\mathcal T|\le11|O|\). Use the seven classes as before, formed on this enlarged set. Take one class uniformly, keep the exterior and every individual angle, and draw all the directions independently. The conditional probability is a product of uniform spheres since no two links in the class share a face. Write \(\mathcal D(f)\) for half the mean squared scalar change. With \(A_*\le(C\beta(\ell+1))^{C(\ell+1)}\),
\[
 \boxed{\quad \mathcal D(f)\le C\|1_{\mathcal T}df\|^2,\qquad
      \|df\|^2\le A_*\big(\mathcal D(f)+\|Lf\|^2\big).\quad}           \tag{50}
\]
Use the appropriate \(L\) throughout. For the upper bound, on the unit two-sphere a difference between two independent points can be integrated along their shortest geodesic at cost at most \(\pi^2\) times the mean squared derivative. Indeed at each fixed fraction of the arc the point is uniform by rotations. The metric factor \(\sin^2\theta\) only improves the bound. Tensorize as in §7. The hard direction is the second inequality. In particular one cannot deduce it by comparing the two scalar redraws in one link. An arbitrary function of \(S\) is completely invisible to this one.

### 11.1 A local differential calculation for the second inequality

We give the calculation also for a law in which the wall links are frozen. Use the full Wilson law, the positive-time posterior, or the conditional law on the free links with wall values fixed. Write \(V\) for the negative log density in the variables used, \(g_i=D_i V,\ V_2=\sum g_i^2,\ u_i=D_i f\). Indices denote single frame entries. Call an index internal if it belongs to the time links of \(T\), and external otherwise. In the frozen case there are no indices on the fixed links. For internal \(i\),
\[
 Lg_i=\kappa g_i+\sum_k g_k D_k g_i,\qquad
 [D_i,L]=\sum_k(D_k g_i)D_k,\qquad
               2\sum_k g_k D_k g_i=D_i V_2 .                        \tag{51}
\]
Here \(\kappa=12\) except that \(\kappa=9\) for a time step touching one frozen wall. In fact each nonconstant coordinate of a unit sphere has positive Haar Laplacian eigenvalue 3. Every face involving that time step has four varying links or exactly three in the exceptional frozen case. The Haar Laplacian commutes with \(D_i\), the reports do not involve \(i\), and the bracket contribution to the last sum vanishes by antisymmetry. The same \(\kappa\) applies throughout each patch.

For internal entries \(i,j\) of a **single** link let \(Y_{ij}=g_iD_j-g_jD_i\). We show locally, away from explicitly described polynomial zeros, that each central \(u_i\) is a linear combination of differential words on
\[
                 Y_{ab}f\quad\hbox{and}\quad D_j Lf,                \tag{52}
\]
where \(a,b\) belong to a single patch link and \(j\) is internal. All lengths and counts are absolute constants. Our alphabet is that of §3, with smooth local coefficients allowed on the open set of the calculation. We write \(\equiv\) for equality modulo such finite sums. This convention permits differentiation, multiplication by a smooth coefficient and application of \(L\) to an equality. When the coefficient is a quotient it is used only on this open set. All the displayed deductions below are linear in \(f\).

On each patch link choose the first axis as pivot, excluding \(g_{\rm pivot}=0\). Then \(u_i\equiv c_e g_i\) there, \(c_e=u_{\rm pivot}/g_{\rm pivot}\). For neighboring patch links \(e,e'\) take the two commuting cross derivatives of \(f\) in opposite orders. Contract against vectors orthogonal to the respective link gradients, **after** differentiating. This gives
\[
        (c_e-c_{e'})\,x^\top (D_e D_{e'} V)y\equiv0
               \quad(x\perp g_e,\ y\perp g_{e'}).
\]
The mixed matrix between tangent three-planes has rank three whenever the common signed face has nonzero real part. In unit quaternion coordinates the face is \(\langle U_e,M U_{e'}\rangle\) with \(M\) orthogonal. Projection of one tangent three-plane onto the other is invertible if their normals have nonzero dot product. Thus its restriction as a pairing of the two indicated two-planes is nonzero, since a two-plane cannot map into a line under an invertible map. For an explicit division sum the squared matrix entries between the two projections and use the transpose. The patch is connected in the spatial nearest-neighbor graph. Consequently one common scalar \(c\), chosen from the central pivot, satisfies \(u_i\equiv c g_i\) for every internal \(i\).

Taking the curl again, now on all these indices, gives \(D_i c\equiv a g_i\), then \(D_i a\equiv a_1 g_i\), using the same pivot for each division. For indices of the same link the bracket in the curl cancels because it is internal and has the same coefficient \(c\) on both sides. For external \(k\) set
\[
       v_k=u_k-cg_k,\quad t_k=D_kc-a g_k,\quad w_k=v_k-2t_k.
\]
Commutation on different links gives
\[
 D_i v_k\equiv g_i t_k,\qquad
 D_i t_k\equiv g_i(D_k a-a_1 g_k).
\]
In particular every internal direction tangent to \(V\) annihilates \(w_k\) modulo (52). Use (51) and the product rule on \(D_i Lf=L u_i+[D_i,L]f\). With \(b=Lc+\kappa c\) this yields
\[
       0\equiv b g_i+(c-a)D_i V_2+
                         \sum_{k\ {\rm external}} (D_i g_k)w_k.     \tag{53}
\]
Only neighbors of \(i\) occur in this sum. There are no summed undifferentiated copies of \(Lf\).

**Remove \(c-a\).** Freeze all but the central time link \(U\), and write the six signed real face coordinates as \(U\cdot B_p\) in \(\mathbb R^4,\ B=\sum B_p\). Let \(Y\) be the infinitesimal rotation of \(U\) by the skew matrix corresponding to the dual two-form \(*(B\wedge j)\), for a fixed quaternion unit \(j\). It fixes \(B\) and \(j\), has speed \(\omega=|B\wedge j|\) on their perpendicular plane and is zero if that plane is undefined. It is internal and tangent to \(V\). It kills \(c,a,w_k\) modulo (52). Each external \(g_k\) is affine in \(U\). Contract (53) with \(Y\) and apply \(Y^2+\omega^2\). The linear terms disappear, leaving
\[
                      (c-a)(Y^3+\omega^2Y)V_2\equiv0.              \tag{54}
\]
This multiplier is a nonzero polynomial in the time links even with **every spatial link fixed**. To see it, the quadratic part of \(V_2\) in \(U\), modulo constants on the sphere, is
\[
       -\beta^2\big((U\cdot B)^2+
                              m\sum_p(U\cdot B_p)^2\big),\qquad
               m=3\ \text{or}\ 2 .
\]
The central gradient contributes the first term. Each other free link of a face contributes one copy of the second by orthogonal projection onto its tangent plane. The six faces have distinct other links. All remaining cross terms, including any wall drift, are affine. The \(B_p\) can be set independently by the six neighboring time links, each acting by an orthogonal map. Choose them \(i,-i,1,1,1,1\) in quaternion notation. Then \(Y\) rotates the \(i,k\) plane, and at \(U=(i+k)/\sqrt2\) the second harmonic from the squared \(i\) coordinate has nonzero first derivative. On that harmonic \(Y^3+\omega^2Y=-3\omega^2Y\). Hence off the zero set in (54) we have \(a\equiv c,\ a_1\equiv c\).

**Remove \(b\) and the external terms.** With (54), (53) reads \(b g_i+\sum_k(D_i g_k)w_k\equiv0\). For each spatial neighbor link of the center in the time-link array, choose arbitrary derivatives \(D_i,D_j\) at the center and that neighbor respectively. Let \(r,s\) be the pivot entries of the patch links at \(+3e_1,-3e_1\). Differentiate the system and contract on the differentiating index with \(D_i-(g_i/g_r)D_r\) and on the equation index with \(D_j-(g_j/g_s)D_s\). The coefficients of both contractions are taken **after differentiation**. The first annihilates \(w_k\) and the second kills the term differentiating \(b\). No other pair among the four cross pairs shares a face. Thus
\[
           b D_iD_j V+\sum_{k\ {\rm external}}w_k D_kD_iD_j V
                          \equiv0.                                 \tag{55}
\]
Only the two spatial legs of this one face can enter the sum, or the one remaining spatial leg if the other is frozen. The extra two time links are what permit *all* \(3\times3\) readings, despite the constraint on variations.

Here is the rank check. In the orthogonal representation of the face above, the matrix \(b M+\dot M\), with \(\dot M\) its variation on the external legs, restricts to zero as a pairing of the two tangent three-planes modulo the errors. To check injectivity set the nine readings to zero. The full matrix then has rank at most two. Since \(M^\top\dot M\) is skew, \(bI+M^\top\dot M\) is invertible for real \(b\ne0\), so \(b=0\). Now the skew map sends the second tangent plane into the line with normal vector \(M^\top U_e\) to the transported first plane. For a vector in the second plane not orthogonal to that normal the image must be zero by skew symmetry. Such vectors are dense there unless the two normals are parallel, excluded by requiring the absolute face coordinate below one. A skew map vanishing on a three-plane in four dimensions is zero. Finally \(\dot M=0\) implies zero variations on both spatial legs. After fixed isometries this is the map \(x\mapsto p x+x q\) with \(p,q\) imaginary, injective in its parameters by (6). Fixing one leg preserves injectivity. The transpose times inverse Gram matrix therefore gives \(b\equiv0\) and \(w_k\equiv0\) on all spatial legs meeting the center.

Now \(D_i w_k\equiv-g_i t_k\) since \(a\equiv a_1\equiv c\). Taking the central pivot gives \(t_k\equiv0\) on those same legs. Apply the product calculation (53) to \(c\) in place of \(f\), retaining \(D_i Lc\) on the left. Its internal gradient coefficient and next coefficient are both \(c\) modulo the errors, and the external remainder there is \(t_k-2t_k\). Hence at the center
\[
            0\equiv D_i b\equiv b g_i-\sum_{k\ {\rm external}}
                         (D_i g_k)t_k+\kappa c g_i
                      \equiv\kappa u_i .
\]
Every external neighbor of the center is among the recovered legs. Since \(\kappa>0\), this proves the claimed word identity. The calculation would fail for a quadratic flat field with constant Laplacian of the potential. It uses the second harmonic, the full rank on a noncentral face, and the nonzero sphere eigenvalue at different steps.


### 11.2 Paying for divisions without an assumption on the field

**PROVED.** Write \(B_0\ge2+\beta\) for a bound also covering the required fixed orders of derivatives of the one-link log likelihoods when present, up to absolute powers of \(B_0\). The order needed below is a fixed number independent of \(\ell\). In the frozen and original laws take \(B_0=2+\beta\). For \(0<\eta<1/2\) we first prove
\[
 \|1_O df\|^2\le \eta\|df\|^2+
        C(B_0/\eta)^C\big(\mathcal D(f)+\|Lf\|^2\big).              \tag{56}
\]
All sums will have bounded local multiplicity, even if patches overlap.

For each center take the product \(p\) of the finitely many polynomial nonvanishing tests in §11.1. Remove powers of \(\beta\) by using \(g_i/\beta\) on time links, the mixed matrix divided by \(\beta\) and (54)'s multiplier divided by \(\beta^2\). Include the pivots, the nonzero face coordinates and one minus their squares where needed, and the denominators from the Gram inversions after clearing pivots and squared gradient lengths. Use unnormalized projections \(|g_e|^2 I-g_eg_e^\top\) in the mixed two-plane test with gradients normalized by \(\beta\). None of these tests depends on a wall likelihood. Each is nonzero as a polynomial restricted to the local time-link product for each choice of spatial links. For a pivot this follows by setting the neighboring staples in one direction and choosing the link itself. For the two matrix tests this follows from their proved rank on the intersection of the pivot and face conditions. A finite intersection of these open dense sets is dense since nonzero analytic functions on the connected sphere product cannot vanish on an open set. The second harmonic check was separate for exactly this reason. The family of coefficients is compact over the spatial links and sign choices, and all patches have bounded size. In particular the maximum of \(|p|\) over local time links has a strictly positive uniform lower bound.

For fixed other links and product Haar on the bounded set of time links entering \(p\),
\[
                       \Pr(|p|<\tau)\le C\tau^\gamma                \tag{57}
\]
with absolute \(\gamma>0\). Here are details of the elementary uniformity argument. Parametrize each unit sphere by ordinary spherical angles. Their joint density is bounded on a fixed product of intervals and the polynomial becomes a trigonometric polynomial of bounded degree in boundedly many variables. Some Fourier coefficient has modulus bounded below by a constant, since the supremum is so bounded below. In one variable of degree \(d>0\), a sublevel set of length \(m\) supplies \(2d+1\) circle points at mutual chord distances at least \(c_d m\), by deleting short arcs successively. Interpolate the polynomial obtained by multiplying by \(e^{id x}\). All coefficients are then bounded by \(C_d\tau m^{-2d}\) by the Lagrange formula. In more variables keep the coefficient polynomial in the other variables containing the specified Fourier coefficient. Except on a set bounded by induction it has size at least \(\sqrt\tau\). Apply the one-variable argument on the other slices, reducing the dimension by one at each induction. Constants and zero degrees cause no problem. One can enlarge the angle intervals to full periods for this estimate. This proves (57).

For a band form \(z\) as in §3, conjugate one central component to product Haar on these time links by multiplying by the square root of its conditional density, giving \(h\) with the same conditional squared norm. Only the Wilson drift differentiates on these links. Thus the sum of the integrated local Haar derivative squares of \(h\) is at most \(C B_0^C\|z\|^2\) by (8) and (9), with fixed-order bounds for the pins. On this fixed-dimensional product the Haar spectral cutoff at eigenvalue \(N^2,\ N\ge1\), has dimension at most \(C N^C\). Its projection kernel has constant diagonal by transitivity, equal to the dimension in probability measure. Hence the low part of \(h\) has supremum squared at most \(C N^C\|h\|_2^2\), and the high part has squared norm at most \(N^{-2}\|dh\|_2^2\). The elementary harmonic count is given in §12. Apply (57) and sum after conditional integration. The contribution to the squared central norms on \(|p|<2\tau\) is at most
\[
                C(N^C\tau^\gamma+B_0^C/N^2)\|z\|^2 .
\]
Choosing \(N\) and then \(\tau^{-1}\) sufficiently large powers of \(C B_0/\eta\) makes this at most \(\eta\|z\|^2/8\). This controls concentration of the **test form itself**. An exceptional probability bound on the base measure would not suffice.

For \(z=df\) in the band, pair the identities for \(u_i\) with \(z_i\) multiplied by a smooth cutoff in \(p/\tau\), zero for \(|p|\le\tau\), one for \(|p|\ge2\tau\), between zero and one elsewhere. Every fixed derivative needed of every coefficient on the cutoff support costs at most \(C(B_0/\eta)^C\). Indeed the normalized denominators are uniformly bounded above, their product is separated from zero there, and each differentiation increases their powers by a bounded amount. The intervening expressions \(c,a,b,t_k,w_k\) have been eliminated by the algebra, so the only input terms are (52). Extending the cutoff tests by zero permits the integrations by parts on the entire product. As in (12), all adjoint tests and their first full derivatives have square-sum norm at most \(C(B_0/\eta)^C\|z\|\). Here the word lengths are absolutely bounded. The same expansion works for smooth local coefficients since \(L\) on such a coefficient uses just its own links and one further neighborhood, with bounded derivatives at each of these finitely many steps. The band derivative proof (11) at fixed order costs only a fixed power of \(B_0\). All of this applies also to the frozen case.

For \(D_j Lf\) collect by index and use a single weighted divergence as in §3.3. For the \(Y_{ab}f\) terms collect the vector coefficients of the derivatives by link and then by class into at most seven one-forms \(v\), each supported on that class with \(v\) tangent to the individual fixed angles. Each \(\|\delta v\|\) is bounded by \(C(B_0/\eta)^C\|z\|\) by (8). For the simultaneous angular expectation \(E_{\rm class}\),
\[
       \langle v,df\rangle=\langle\delta v,f-E_{\rm class}f\rangle .
\]
Indeed on each orbit of fixed exterior and angles, tangent differentiation integrates to zero against its adjoint applied to \(v\) and the constant test. Equivalently test against smooth functions of those retained variables and then approximate bounded measurable ones. The sets of zero staple and polar endpoints are null, by the continuous conditional densities and the independent variation of a neighboring time link. This is why the estimate has no number of links multiplying the simultaneous scalar loss. We have bounded the regular part by
\[
             C(B_0/\eta)^C\|z\|\big(\sqrt{\mathcal D(f)}+\|Lf\|\big).
\]
Use the product inequality with a small multiple of \(\eta\|z\|^2\). For general \(f\) take its scalar band \(f_0=1_{[0,1]}(L)f\), so \(z=df_0\) is in the form band. Both \(\|f-f_0\|\) and \(\|d(f-f_0)\|\) are at most \(\|Lf\|\). Each class loss is the squared norm of an orthogonal projection, so \(\sqrt{\mathcal D(f_0)}\le\sqrt{\mathcal D(f)}+\|Lf\|\). Enlarging constants and using a smaller \(\eta\) in the band estimate proves (56).

### 11.3 Uniformity and the meaning of the result

**PROVED.** For the original law combine (2) on \(df\) with (56) at \(\eta=1/(4K)\), absorbing the small term. For fixed wall links the same argument applies on the free variables with the cells in §5.2. All lists in this argument are deterministic and do not use a wall report. In particular there is a common \(A_0\ge2+\beta\) of the size in (50) such that after averaging the frozen estimate under a posterior,
\[
          \|(df)_F\|^2\le A_0(\mathcal D(f)+Q_F).
\]
The conditional scalar Laplacian squared norm equals the conditional energy of the exact free gradient, which after averaging is bounded by \(Q_F\), as in (26). The angular redraw is identical before and after freezing. Normalize \(\|df\|=1\), put \(D_*=\mathcal D(f)+\|Lf\|^2\) and assume \(D_*\le1\). For \(s\le c_1 A_0^{-6}\), (25) and (27) give \(\|(df)_W\|\le C(\sqrt{sD_*}+\beta s)\). Hence
\[
         1\le\|(df)_W\|^2+A_0(D_*+C\beta\|(df)_W\|).
\]
For small absolute \(c_1\) this forces \(D_*\ge1/(2A_0)\). For \(s\ge c_1 A_0^{-6}\) use (56) in the whole posterior with \(B_0\le C A_0^C\) by §5.1. Combine with (20) using \(\|P df\|\le\|1_Odf\|\). The same absorption proves (50) with the advertised common size of \(A_*\). This also treats \(D_*>1\) and zero gradients.

As consequences, (37), (39), (40), (41) all hold with \(\mathcal D,A_*\) in place of \(D_O,A\). In particular for a slow scalar of unit variance with \(Lf=\lambda f,\ 0<\lambda\le 1/(2A_*)\),
\[
          \tfrac12 E|f(U')-f(U)|^2\ \ge\ \lambda/(2A_*)             \tag{58}
\]
with **no change at all in the action**. At \(\beta=O(\log R)\) with the placements of §8.3 the price remains \(R^{o(1)}\). If a unit mark retains a wall prediction bounded below, then for any fixed \(0<\epsilon<1\) the integrated loss under these very same action-preserving steps after \(R^{2-\epsilon}\) is at least \(c/A_*\) eventually, by (40). Maxwell's mark in §9.1 has zero time-link loss at every diffusion time. This is a separation of actual neutral scalar readings.

One can replace each selected direction redraw by a half turn about an **independently** uniform axis at each link, still in a single simultaneous operation. Indeed by §4.3 the conditional Markov operator on one sphere is half projection onto constants plus half a symmetric Markov contraction. Its norm on mean-zero functions is at most \(1/2\). Decomposing the product Hilbert space into constant or centered subspaces on each factor, the product has the same norm bound off the joint constants. The loss is therefore between \(1/2\) and \(3/2\) times the class loss. This makes no assertion about correlated axes across links.

**FAILED as a bound on \(\lambda\) itself.** The lower bound is proportional to the rate. Even the exact-action restriction leaves the possibility of \(o(R^{-2})\) losses for very slow modes. Measuring the action density alone misses all the changes in (58). The formula does not permit inserting a typical ultraviolet rate in place of \(\lambda\).


### 11.4 A spatial bound using exactly the simultaneous scalar change

**PROVED.** We can keep the locality in link indices needed by (30) **and** measure a simultaneous change in a scalar. For the redraw in (50) there is a positive contraction \(P_*=T^*T\) on one-forms, commuting with every deterministic link multiplier, with
\[
 \boxed{\quad \|T df\|^2=\mathcal D(f),\qquad
           \|u\|^2\le K_*(Q(u)+\|T u\|^2),\qquad
          K_*\le(C\beta(\ell+1))^{C(\ell+1)} .\quad}                \tag{59}
\]
It is generally not a projection. We need the second inequality on **all** forms.

On each of the seven classes, given the exterior and the angles, the fiber is a product of round two-spheres of radii \(\sin\theta_e\le1\), with uniform probability. For one link let \(R_e\) take the tangential restriction of \(u_e\) to the mean-zero scalar whose differential is the orthogonal projection of that restriction onto gradients on the sphere. Thus \(R_e df=f-E_e f\), where \(E_e\) averages only that direction. The norm of \(R_e\) is at most one by the sphere Poincaré bound (the first nonzero eigenvalue is \(2/\sin^2\theta_e\)). These are measurable fiber operations, for example by the spherical polynomial expansions after rescaling. Choose **any deterministic order** on each class and put
\[
             (Tu)_e=7^{-1/2}\Big(\prod_{j<e}E_j\Big)R_e u_e        \tag{60}
\]
using only preceding links of its own class. Unlisted outputs are zero. Thus \(T\) reads only the input *component* at its own link, though the coefficients can depend on all the variables. Orthogonality of successive differences of the nested averages gives the equality in (59). Taking a separate full variance on each link without the preceding averages would generally overcount the simultaneous loss.

For a general form on one conditional product let its restriction be \(d_{\rm fib} p+r\), with \(p\) centered on the product, \(r\) orthogonal to gradients. Solve the scalar Laplacian on this product to obtain the decomposition. Then
\[
       \|r\|_{\rm fib}^2\le\|d_{\rm fib} r\|_{\rm fib}^2
                            \le\|(du)|_{\rm fib}\|_{\rm fib}^2 .
\]
Indeed \(r\) is coclosed, the Ricci tensor on the product is at least the metric, and the unweighted form identity (8) with this Ricci tensor gives the inequality. Restriction commutes with exterior differentiation. This argument is on each regular fiber, so no radial derivatives of \(p\) are needed. Summing over classes and integrating gives total squared error at most \(\|du\|^2\), since the retained alternating pairs are disjoint. The squared norms of the seven potentials \(p\), averaged over classes, are bounded by \(C(\|Tu\|^2+\|du\|^2)\) by (60) on their gradients and contraction on the remainders.

Here are the details for transferring §11.1–2 to these data. Start with \(u\) arbitrary, using
\[
 D_i\delta u=L u_i+\delta i_{D_i}du+\sum_k u_k D_k g_i .
\]
This is the single Killing derivative identity in (3). Replace the input \(Y_{ab}f\) by \(g_a u_b-g_bu_a\). Use the same notion of equality modulo errors, now including components of \(du\), \(D_i\delta u\) and \(\delta i_{D_i}du\). All curls of \(u\) used in deriving a common coefficient, and in differentiating \(v_k\), are valid modulo the corresponding components of \(du\). Equation (53) follows from the displayed identity. All subsequent differentiations of \(c,a,g\) are of scalars. Thus the word calculation gives exactly these inputs. The errors added here have bounded first-leg multiplicity, since \(k\) is used only for neighbors of a fixed patch and \(\delta i_{D_i}du\) is kept as a divergence. The test argument in §3.3 bounds them by \(C(B_0/\eta)^C\|z\|\sqrt{Q(u)}\) in the band pairing. In particular \(D_i\delta u\) uses one collected divergence, and \(\delta i_{D_i}du\) uses a full derivative of a scalar test.

For the grouped tangent tests \(v\) of §11.2 the fiber decomposition gives a pairing with \(r\), bounded by the test norm times the error norm, and a pairing with \(p\) against the fiber divergence of \(v\). The latter divergence equals the full weighted divergence for this tangent \(v\). Indeed integrating against any smooth scalar and disintegrating over exterior and angles differentiates only along the fibers. Its full norm was already bounded by (8). Use the bound on the seven centered potentials. The sublevel argument is unchanged. Projecting off the high band costs at most \(\sqrt{Q(u)}\) also in the \(T\) norm. We have proved (56) with \(df,\mathcal D(f),\|Lf\|^2\) replaced by \(u,\|Tu\|^2,Q(u)\). The same absorption and the two wall cases of §11.3 apply verbatim to forms, with conditional free energy bounded by \(Q_F\). In the frozen step the ordering and the conditional operations are the same for all frozen values. This proves (59).

**Consequence for the wall signal.** Put \(p_G=L^{-1}(G-EG)\) in the original law. For \(X,G,R\) as in (33), \(U'\) the **one** simultaneous action-preserving step of §11, and \(0<\lambda\le1\),
\[
 \boxed{\quad
 \left(\frac23\int_0^\infty E|J(s,Y_s)|^2\,ds\right)^{1/2}
 \le 2e^{-cR\sqrt{\lambda/(\beta K_*)}}N_G+
              \left(\frac\lambda2 E|p_G(U')-p_G(U)|^2\right)^{1/2}.
 \quad}                                                            \tag{61}
\]
There is no sum of single-link variances or wall area here. To get this, use (29) with \(H+bT^*T\). Differentiating the inverse gives \(\langle T v_b(F),T v_b(G)\rangle\); its diagonal decreases since the derivative there is \(-2\langle P_*v_b,(H+bP_*)^{-1}P_*v_b\rangle\). All spatial multipliers commute as before, giving (33) in this version. The weighted bound (34) likewise uses \(\sum m_e^2\|(T d p_G)_e\|^2\). In particular it holds with the *smallest* such right hand side over deterministic orders in (60), with common constants. For this weighted version one can put the links furthest from the band first, so closer increments are taken after averaging the further directions. This assertion follows from the formula for the increments and requires no optimality of that ordering.

Equations (31), (44), (46) and (48) also work with \(P_j=T_j^*T_j\) for these lists, writing the quadratic costs as \(\|T_j u\|^2\) and using \(D\le M\) for overlapping expanded lists. Here \(T_j\) denotes (60) for list \(j\), not the compressed insertion of §10. The proofs use positivity, the observation inequality, commutation with spatial multipliers, and the square root of the positive insertion in (47). No idempotence is required. This gives a simultaneous scalar interpretation at the zero-price endpoint. For \(b>0\) the velocity need not be an exact form and the fiber correction cannot be ignored.


## 12. Analytic details and the open step

### 12.1 The fixed-lattice spectral facts used above

**PROVED.** For clarity here is one justification of the compact spectral arguments. No bound for a lowest positive eigenvalue is imported. On \(S^d\), \(d=2,3\), restrictions of harmonic homogeneous polynomials of degree \(l\) have positive Laplace eigenvalue \(l(l+d-1)\) by separating the Euclidean radial derivatives. They span the polynomial restrictions. Indeed
\(\Delta(|x|^{2j}h_l)=2j(2l+d+2j-1)|x|^{2j-2}h_l\)
for a homogeneous harmonic \(h_l\), so by induction on degree one can lift the Laplacian of a polynomial and subtract the lift to leave a harmonic polynomial. Polynomial restrictions are dense by polynomial approximation, and distinct eigenvalues give orthogonality by integration by parts. On a finite product use tensor products. This gives a complete orthogonal basis, finite multiplicities and at most polynomial counting in the cutoff for each fixed product by counting monomials. It also gives the scalar inverse on centered functions on the angular fibers. The diagonal of a spectral projection kernel is constant by the transitive isometry action, with integral its rank.

For the weighted operators on a product of three-spheres, multiply by the square root of the smooth strictly positive density to move to Haar measure. The scalar principal part is the positive product Laplacian \(L_0\), componentwise in the fixed form frame. By the product rule and (9) the rest is first order with smooth bounded coefficients at each fixed lattice and positive heat time. For any \(a\) large, this remainder times \((L_0+a)^{-1}\) has norm \(O(a^{-1/2})\), using \(\|Dv\|^2=\langle v,L_0 v\rangle\). A norm series therefore gives an inverse for the shifted operator on the domain of \(L_0\), compact since \((L_0+a)^{-1}\) is compact. It is symmetric by integration by parts and approximation by finite harmonic sums, hence its everywhere-defined inverse operator in the sense of the shifted resolvent is bounded self-adjoint. The compact self-adjoint spectral theorem supplies the eigenbasis. The nonnegative form is the closure from smooth sections by the same graph approximation, or equivalently by completing the eigenbasis in the form norm.

For smoothness, the frame derivatives commute with \(L_0\), and the squared norm of the whole ordered array of order \(r\) is \(\langle v,L_0^r v\rangle\) by induction. Consequently an eigenvector with derivatives through order \(r\ge1\) in squared norm has \(L_0 v\) through order \(r-1\) by the equation and Leibniz, hence has derivatives through \(r+1\) by the harmonic expansion. The same assertions apply in the completed derivative spaces by truncating harmonics. Polynomial counting and the kernel diagonal bound give uniform convergence of all differentiated dyadic harmonic sums by Cauchy–Schwarz, taking sufficiently many squared derivatives. For smooth data on a finite product of two-spheres the same convergence holds for the scalar Poisson solution, using the rotation generators whose negative sum of squares is the positive sphere Laplacian, as seen by embedding the sphere in Euclidean space. Thus the smooth calculations on the regular fibers in §11.4 are justified. On the heat spheres (22) gives positivity for sufficiently small times by the estimates around both poles, and convolution gives positivity for all larger times. None of the fixed-lattice regularity constants is used for an estimate claimed to be uniform in the volume.

### 12.2 What still has to be paid

**PROVED, a quantitative obstruction to a shortcut.** For the ordinary Poisson scalar in (61) the elementary bound from (50) and spectral calculus gives only
\[
           \mathcal D(p_G)\le C\langle G-EG,L^{-1}(G-EG)\rangle .
\]
In fact (50) also gives the reverse bound up to the price \(A_*\) and the additive \(N_G^2\) inside its parentheses. Thus replacing the unweighted simultaneous loss by a uniform global bound using only its size need not simplify the inverse-moment problem. The late loss in (40) with (50) is finite without any such moment assumption. In (59) the order of the updates is a new freedom **only after spatial weighting**.

**FAILED / first open step.** For a normalized distant neutral mark no small upper bound on the late loss, on the spatially weighted loss, or on the total signed balanced contribution has been obtained. In particular there is no proved one-box start for item 1, no control of the mass in the continuum, and no claim of a construction or of matching. All constants called absolute are existence bounds. No numerical claim about a feasible box follows.

**GUESS for the next calculation.** In the weighted version of (34) from (59)–(61), put distant links first in each class. Bound the part of the Poisson change in the middle *after averaging those directions*, working conditionally on the individual retained angles. A cutoff supported in the middle creates the neighbor Hessian term proportional to the squared change of the cutoff times the velocity squared at its two edges. The global inverse moment need not control that term at physical size. A useful next advance would localize the §11 identities at those two edges, or obtain cancellation between the two separately ordered responses there. A proof must also defeat §9.2. The order and the shell constraint together are what that control does not test. This is an open calculation, not a proposed proof of a gap.


### 12.3 Optimizing the order exactly

**PROVED.** The first part of the preceding calculation can be done without a search. In (60) order each class by **increasing** \(m_e^2\), thus furthest first. For a class \(C\) write \(E_{C,t}\) for averaging only the directions with \(m_e^2\le t\) and \(E_C\) for averaging the entire class. Then
\[
 \min_{\rm orders}\sum_e m_e^2\|(Tdf)_e\|^2
   =\frac17\sum_C\int_0^1\|(E_{C,t}-E_C)f\|^2\,dt .                \tag{62}
\]
Indeed on each conditional product decompose \(f\) with the mutually orthogonal projections
\(\prod_{e\in J}(I-E_e)\prod_{e\in C\setminus J} E_e\)
for subsets \(J\) of the class. These sum to identity. Each nonempty subset is charged once, to its **first** link in (60). Sorting minimizes its charge and does so simultaneously for every subset. The component survives in the integrand precisely for \(t<\min_{e\in J}m_e^2\). This proves (62), including ties, by finite summation. The product decomposition is only a proof, not a prescription to enumerate subsets.

For any thickness \(b\ge0\), let \(E_{C,{\rm far}}\) average all the class directions at distance greater than \(b\) from the band \(A\) of (34). The contribution of subsets containing any such link, regardless of their extent inside the band, is bounded by \(e^{-2cb/\sqrt{\beta K_*}}\mathcal D(f)\) after class averaging. The remaining contribution is at most \(\frac17\sum_C\|(E_{C,{\rm far}}-E_C)f\|^2\). In particular the weighted form of (34) gives
\[
 \operatorname{Var}E[G\mid X]\le {C\beta K_*\over R^2}
 \left(
 N_G^2+
 e^{-2cb/\sqrt{\beta K_*}}\mathcal D(p_G)+
 \frac17\sum_C\|(E_{C,{\rm far}}-E_C)p_G\|^2
 \right).                                                         \tag{63}
\]
The coefficient on the terms involving even one far direction can be made exponentially small. Their unweighted norm remains unknown. For a fixed \(b\), only directions in the band and its \(b\)-neighborhood survive in the last term, with the exterior and **all retained angles** still present. In §12.2 the outstanding task is now to estimate this explicit conditional difference and control the weighted tail. Dropping either solely because the band is thin would lose the proof.


## 13. Taking up the spatial estimate

**ARGUED.** The first session's question, prompted in the spirit of David Brydges, led to (63). The next question is whether the response needed in the middle can be measured without paying for an arbitrarily large global Poisson solution. I will keep track of the rate and of the support of the scalar used in that measurement separately. In particular an exponentially small coefficient multiplying an uncontrolled global norm is not a small error.

### 13.1 The division problem

**FAILED** by direct restriction of (59). On applying it to a spatial cutoff times a response, the new energy contains the neighboring Hessian cost from (34). Enlarging the support to control that term repeats the problem. An arbitrary global Poisson norm cannot be paid this way. The restriction idea on the `exterior-response` card would require the correct energy after minimizing over the outside. Dropping outside components need not minimize it.

**ARGUED, route.** The local identities in §11 can instead be used in a weak norm. There are two difficulties. Multiplication by a local polynomial with zeros is not invertible on distributions, and the exterior entries of a response can be very large. Use the curl to split each of the exterior entries into a constant on a small patch of configuration space and a derivative of the desired entries. The constant enters the equation only in a finite-dimensional space of polynomials. Test just these polynomials with extra powers of the factor that was divided out. This leaves a smoothing error. The finite iteration idea of `smoothing-inverse` can now be used *before* the sublevel estimate. This is important because a distribution supported at a polynomial zero need not be small in any given negative norm.

### 13.2 A local estimate with no exterior norm

**PROVED on paper, ordinary law.** Use the geometry of §11. A set \(I\) of output links may have any shape. Choose a full grid as in §4.1. Keep as centers only those members of the grid within graph distance \(C_0(\ell+1)\) of \(I\), with \(C_0\) a sufficiently large absolute constant. Form their eleven-link patches and the seven classes on their union \(B\). Use (60) just on these classes, with any order, writing \(T_B\) for the operator and \(\mathcal D_B\) for (50)'s simultaneous scalar loss there. Then
\[
 \boxed{\quad
   \|1_Iu\|^2\le K_{\rm loc}\big(Q(u)+\|T_Bu\|^2\big),\qquad
   K_{\rm loc}\le (C\beta(\ell+1))^{C(\ell+1)^3}.
 \quad}                                                         \tag{64}
\]
There is **zero** charge to the size of \(u\) outside the measurement. The global error \(Q(u)\) is allowed, as it is exactly the known source variance for the Poisson velocity. The support of the coefficient functions of \(u\) is unrestricted. In (64) the angular draw is made in the band alone. An additional averaging away from the band will be treated separately. I give this proof for (1), without arbitrary report potentials.

Here and below \(W^r\) denotes the scalar norm from \((1+L)^{r/2}\), in the original probability, using duality for negative orders. Arrays use the square sum. For a nonnegative integer \(r\) this is equivalent to the norm from all \(J_j,\ j\le r\) of §3, in both directions with cost at most
\[
                   (C\beta(r+1))^{C(r+1)^2}.                      \tag{65}
\]
All bounds in the proof are independent of the number of links. To check (65), the fixed scalar \(L\) satisfies
\(\|Lh\|\le C(\|J_2h\|+\sqrt\beta\|J_1h\|)\) by (8) applied to \(dh\), and the reverse bound for \(J_2\) with the same lower order term by that identity in the other direction. Apply both to every entry of \(J_j h\). Commuting \(L\) through \(J_j\) by (10) costs at most \((C\beta(j+1))^{C(j+1)}\) times the array norm through \(j\), by the position and incidence count of (11). Thus \(1+L\) maps arrays through \(j+2\) to arrays through \(j\) at this price. Conversely the order \(j+2\) array is bounded at that price by the arrays of \((1+L)h\) through \(j\) and of \(h\) through \(j+1\). Induction from orders zero and one, using spectral monotonicity, gives (65). This proof uses the scalar norms on components and never a dimension-dependent trace of an arbitrary Hessian.

Consequently one frame derivative costs one order, multiplication by a bounded-degree local polynomial costs zero orders and \((1+L)^{-1}\) gains two. For negative orders take adjoints, using \(D_i^*=-D_i+g_i\), \(g_i=D_iS\). At signed orders bounded by \(r\), a single such operation with coefficient size \(O(1+\beta)\) costs at most (65) with an enlarged \(C\), by Leibniz and bounded local support. A full divergence on test arrays satisfies
\(\|\delta v\|\le C(\|J_1 v\|+\sqrt\beta\|v\|)\) by (8). In particular, writing \(w=du\),
\[
 e_i=D_i\delta u-\delta i_{D_i}w,\qquad
 Lu_i+\sum_k(D_k g_i)u_k=e_i,\qquad
 \sum_i\|e_i\|_{W^{-1}}^2\le C\beta Q(u).                           \tag{66}
\]
Here \(i_{D_i}\) means contraction. The equation follows by the first bracket identity in §2.1. For the last inequality pair the first term with all tests at once and use one divergence. Pair the second with individual \(d\)'s of the tests, counting each alternating pair twice. This avoids a repeated copy of the scalar source.

### 13.3 Weak data from the exact-action measurements

**PROVED.** For one retained patch write \(J\) for its frame indices, \(x\) for its eleven variables and \(y\) for all remaining ones. There is a polynomial \(p=p_J(x,y)\) of absolutely bounded degree and local support, independent of \(\beta\), and a fixed integer \(s\ge2\) such that
\[
 \inf_y\max_x |p(x,y)|\ge c>0,\qquad
 \sum_J\sum_{i\in J}\|p_J u_i\|_{W^{-s}}^2
             \le C\beta^C\big(Q(u)+\|T_Bu\|^2\big).               \tag{67}
\]
The lower bound here holds with **all** exterior variables fixed. For this purpose take a sufficiently high fixed power of the product in §11.2. Every pivot can be made nonzero using just the internal variables. Indeed each patch site has a nearest neighbor in the patch whose independent variation adds an arbitrary unit vector to that site's staple, and then varying the site itself gives a nonzero pivot. Each required internal face can be varied. The mixed rank conditions follow on the intersection of the indicated open dense sets. The six neighbors used for (54) are internal. Thus the product is nonzero for each exterior and compactness on just its bounded neighborhood gives the first bound. The proof of (57) now uses \(x\) alone.

For the second bound use the form identities of §11.4. The central recovery also recovers every internal component since \(u_i\equiv c g_i\) and \(c\) is the central pivot quotient. All denominators in the finite expressions, including those after product differentiation, divide a sufficiently high fixed power of the product, up to powers of \(\beta\). Expand the words on smooth inputs, clearing the denominators on the left of the operators. They then hold everywhere by continuity from the open dense set. Equivalently one may keep each \(L\) on its argument, using the rule of §3.2 to move a rational factor outside it. This uses only boundedly many local indices because the factor is local. All coefficient derivatives of the remaining fixed orders cost \(C\beta^C\).

Pair these identities with arbitrary scalar tests of \(W^s\) square-sum norm one. Choose \(s\) larger than the absolute maximal differential order plus two. After moving the words, each resulting test through one further derivative has square-sum norm at most \(C\beta^C\) by (65) and bounded patch overlap. Terms from \(e_i\) use (66), and the local curl terms use \(\|w\|\). In the angular terms the collected tests form seven tangent vector fields of the same norm bound. On each class use the fiber potential and remainder of §11.4. Pair the potential against the divergence of the collected field, bounded by (8), and the remainder against that field. This costs \(C\beta^C(\|T_Bu\|+\|w\|)\) in total by (60) and the fiber estimate, with no number of sites. This proves (67) by duality. No sublevel truncation of \(u\) has been used.

### 13.4 Removing the exterior entries exactly

**PROVED.** Here is the step that permits localization. On a retained patch put \(Z=(u_i)_{i\in J}\), \(P=p_J\). There are linear operators giving
\[
              Z=F+\mathcal B Z,\qquad
 \begin{split}
 \|F\|_{W^{-s}}&\le C\beta^C
   \left(\|P Z\|_{W^{-s}}+\|e_J\|_{W^{-1}}+\|w_J\|\right),\\
 \|\mathcal B v\|_{W^{j+1}}&\le C\beta^C\|v\|_{W^j},
                                 \qquad -s\le j\le0,               \tag{68}
 \end{split}
\]
where \(w_J\) uses only pairs with one leg in \(J\) and the other on an exterior neighbor of the patch. The norm of \(u_k\) for such an exterior \(k\) does not occur. In this section \(C\) can depend on the fixed orders of (67).

Cover the product of the eleven spheres by coordinate boxes of diameter \(O(\rho)\), \(\rho=c/(1+\beta)\), and use a smooth partition \(\chi_b\) supported in their interiors. One can subdivide a fixed finite chart cover into cubes with a concentric enlargement of fixed ratio, use rescaled bumps and normalize their sum. The number and every fixed derivative cost at most a polynomial in \(\beta\). Use bounded regular charts with slightly larger domains. Write \(t\) for the coordinates rescaled to a fixed open cube, \(d t\) for Lebesgue measure there. Use the following two operations on each box.

1. Let \(M_b\) average in these coordinates against a product of smooth probability bumps supported strictly inside the cube. For a scalar \(h\) there are integral operators \(R_{ba}\) such that
\[
                 h-M_b h=\sum_{a\in J}R_{ba} D_a h.
\]
In one coordinate \(v\), integrate the derivative from the bump point to \(v\), then average the bump point. With \(A\) the bump distribution function, the kernel acting on the derivative at \(r\) is \(A(r)-1_{\{r>v\}}\). For several coordinates telescope the successive means and convert each coordinate derivative to the local frame. Multiplied on the output by a smooth interior cutoff this gives an order zero map on \(W^j\) for all the fixed positive and negative orders used here, with cost \(C\beta^C\). It is enough that the output is used on a smaller cube, also when used inside another integral.

2. Let \(\mathcal V\) be a fixed finite-dimensional space of restrictions of coordinate polynomials in \(x\), containing every \(D_k g_i\), \(i\in J,\ k\notin J\), at fixed \(y\). Use a fixed independent basis \(v_l\). Define \(\Pi_b\) by polynomial reproduction with weight \(\psi_b P^4\), where \(\psi_b\) is an interior smooth bump positive on a smaller cube. Thus
\[
  G_{lm}=\int\psi_b P^4 v_l v_m\,dt,\qquad
  \Pi_b h=\sum_{l,m}v_l (G^{-1})_{lm}\int \psi_b P^4 v_m h\,dt .
\]
We have \(\Pi_b v=v\) on \(\mathcal V\). The operation \(\Pi_b=\widetilde\Pi_b P^4\) and the operation \(\widetilde\Pi_b\) alone have order zero after an output cutoff as above.

Here are details of the uniform bounds for these assertions. For \(\sum a_l^2=1\), the functions \(P^2\sum a_l v_l\) are in a fixed finite-dimensional space of real analytic functions on the connected product. None vanishes identically, by (67) and independence. Their coefficient family is compact, using only the finitely many exterior neighbors. By compactness and analyticity there is a fixed order \(d\) and a positive lower bound for the largest absolute coordinate jet through \(d\) at **every** possible box center, also at the centers of the smaller cubes. Otherwise a convergent sequence would give a nonzero analytic function flat at a point. In rescaled coordinates the Taylor polynomial through \(d\) has some coefficient at least \(c\rho^d\), and its norm on a fixed inner cube is at least \(c'\rho^d\) by equivalence of norms on polynomials. The remainder is \(O(\rho^{d+1})\). Take \(c\) in \(\rho\) sufficiently small. Thus \(G\ge c'\rho^{2d} I\). Differentiating the inverse costs only powers of \(\beta\), and only a bounded number of exterior indices can differentiate any of its entries.

For the integral bounds, the ratio of the two probability densities including chart Jacobians at input and output with the same exterior is bounded by an absolute constant. Only a bounded number of action terms change, each by \(O(\beta\rho)\). All fixed derivatives of the ratio cost powers of \(\beta\) and only local variables enter. The box integration operators with smooth kernels are bounded by Cauchy–Schwarz on the unit cube, and the same applies to their weighted adjoints with this density ratio. Untouched variables in partial integrations are parameters. For the primitive above, differentiating an integral with variable endpoint gives a boundary evaluation **at the output coordinate** of the input or its derivatives, which is bounded in the output \(L^2\) norm. The transposed kernel has the same property. In the adjoint the primitive vanishes near the ends of the integrated interval since \(A\) is zero or one there and the test has an interior cutoff. Bump averages have interior adjoint support too. Thus there are no boundary distributions from extension by zero. Rescaling, conversion to frame derivatives and Leibniz give the positive integer estimates by (65), also for the adjoints. Free exterior derivative arrays on the input sum in their own norm. Derivatives on coefficients have bounded local multiplicity. Duality proves the negative estimates. Interior cutoffs can be inserted equal to one on the required supports of \(\chi_b,\psi_b\) and the averaging bumps, in a slightly enlarged box. These details keep the cost polynomial even though a comparison to Haar on the whole patch could cost \(e^{C\beta}\).

Set \(\Pi=\sum_b\chi_b\Pi_b\), and use \(K_{ik}=D_k g_i\) in (66). On different links the curl gives \(D_a u_k=D_k u_a+w_{ak}\). Therefore for each \(k\notin J\) entering that equation
\[
 (I-\Pi)(K_{ik}u_k)=
  \sum_b\chi_b(I-\Pi_b)
       \left[K_{ik}\sum_{a\in J}R_{ba}(D_k u_a+w_{ak})\right].
                                                                  \tag{69}
\]
The missing term is exactly \(K_{ik} M_b u_k\), reproduced in each box. This is the only place where potentially arbitrarily large exterior values had to be removed. The fact that the same transfer works at every \(y\) is essential.

Now write \((1+L)Z=Z+\Pi LZ+(I-\Pi)LZ\). In \(\Pi LZ\) use
\[
 P^4 Lh=L(P^4h)-(L P^4)h+2\sum_a (D_a P^4)D_a h .
\]
Each term is an operator of order at most two on \(P h\) with local smooth coefficients of polynomial cost. Indeed \(L P^4\) contains a factor \(P^2\), and \(P^3D_a h=P^2D_a(Ph)-P^2(D_a P)h\). Consequently \(\|\Pi LZ\|_{W^{-s-2}}\le C\beta^C\|P Z\|_{W^{-s}}\). In \((I-\Pi)LZ\) use (66) and (69). After applying \((1+L)^{-1}\), put the \(e_J,w_J,\Pi LZ\) terms in \(F\). All other terms act on \(Z\) with at most one derivative before gaining two, giving exactly (68). Every exterior neighbor sum here has absolutely bounded length.

### 13.5 Smoothing before division

**PROVED.** Write \(M=\|Z\|_{W^{-s}}\) and \(D=\|P Z\|_{W^{-s}}+\|e_J\|_{W^{-1}}+\|w_J\|\). Iterating (68) exactly \(s+1\) times gives
\[
 Z=b+h,\qquad
 \|b\|_{W^{-s}}\le C\beta^C D,\qquad
 \|h\|_{W^1}\le C\beta^C M,\qquad
 \|P h\|_{W^{-s}}\le C\beta^C D.                                  \tag{70}
\]
Here \(h=\mathcal B^{s+1}Z\) and \(b\) is the finite sum on \(F\). The last assertion uses \(P h=P Z-P b\). No bound on a spectral radius of \(\mathcal B\) is needed. Interpolation by Hölder on the scalar spectral measure gives
\[
 \|P h\|\le (C\beta^C)D^{1/(s+1)} M^{s/(s+1)}.
\]
On \(|P|<\tau\), the conditional product Haar cutoff of §11.2 on just \(x\), after multiplying \(h\) by the square root of the true conditional density, gives
\[
 \|1_{\{|P|<\tau\}} h\|^2
       \le C\big(N^C \tau^\gamma+\beta^2/N^2\big)\|h\|_{W^1}^2 .
\]
The only extra derivative is the bounded link drift. Choose \(N\) and then \(\tau^{-1}\) to be sufficiently large powers of \(C\beta\) to make this norm at most \(M/4\). On the complement use \(\tau^{-1}\|P h\|\). Hence
\[
 M\le C\beta^C D+M/4+C\beta^C D^{1/(s+1)} M^{s/(s+1)} ,
\]
which implies \(M\le C\beta^C D\) by absorption. This argument uses a small-set bound only on the **smoothed remainder**. Applying it directly to a distribution with only a weak norm would be unjustified. Sum in the patches, using bounded multiplicities for \(e_J,w_J\) and (67). We have proved
\[
       \sum_J\sum_{i\in J}\|u_i\|_{W^{-s}}^2
                     \le C\beta^C(Q(u)+\|T_Bu\|^2).              \tag{71}
\]

### 13.6 From weak patch data to strong interior data

**PROVED.** Choose \(m\) of order \(\ell+1\) large enough to cover \(s\) plus the maximal total differential order in a branch of §3.3 for \(8\ell+1\) rounds, plus two. By (3)–(6) and (71),
\[
 \sum_{\operatorname{dist}(i,I)\le m}\|u_i\|_{W^{-m}}^2
      \le K_{\rm loc}(Q(u)+\|T_Bu\|^2).                            \tag{72}
\]
Indeed only starting centers at most \(8\ell+1\) further steps away can be used. This fixes the required absolute \(C_0\) in (64). Pair against \(W^m\) tests and apply (65) for at most \(C(\ell+1)\) operations at orders at most \(m+2\). One branch costs at most \((C\beta(m+1))^{C(m+1)^3}\). The geometric number of branches and reverse multiplicities fit in the same bound. The scalar-source terms collect at their innermost derivative into one divergence as in §3.3. For two-form terms under a divergence move it to the full test derivative and bound the remaining fixed number of Lie derivatives by the corresponding ordered arrays. In the two-form norm each specified first leg occurs with at most the history multiplicity. These error terms require no outside norm of \(u\).

To lift (72), use the exact equation (66) in the form
\[
   u_i=(1+L)^{-1}\big[u_i-\sum_k K_{ik}u_k\big]+(1+L)^{-1}e_i .
\]
The square bracket uses only same or adjacent indices. The first operator gains two orders on the scalar scale and the error has square-summed \(W^1\) norm bounded by \(C\sqrt{\beta Q(u)}\). Starting with \(W^{-m}\), gain one order at a time, shrinking the index set by one layer each time. The costs by (65) for all \(m\) steps are still of the form in (64). This proves (64) for smooth forms, then on the form domain by closure. The two gain arguments play different roles. The one in (68) stays in a **fixed patch** despite the exterior terms. This last one can afford to spend a layer of lattice distance per order because it already has weak data throughout the enlarged region.

### 13.7 Consequence for the physical wall

**PROVED.** Take \(I=A\) in (34) and use (64) on \(u=dp_G\), \(p_G=L^{-1}(G-EG)\). Now \(Q(u)=N_G^2\). The first cutoff calculation of (34) gives directly
\[
 \boxed{\quad
  \frac23\int_0^\infty E|J(s,Y_s)|^2\,ds
  =\operatorname{Var}E[G\mid X]\le
  {C\beta K_{\rm loc}\over R^2}\left(N_G^2+\mathcal D_B(p_G)\right).
 \quad}                                                          \tag{73}
\]
Here the only redrawn time directions are in a \(C(\ell+1)\)-neighborhood of the **transition band**. There is no tail whatsoever. This differs from deleting the first term with a Poisson norm in (63) while keeping the last term unchanged. In (73) a simultaneous difference that also depends on the far directions counts at full strength. The scalar is still the Poisson solution on the whole field.

At \(\beta=O(\log R)\) take, for instance, \(\ell\) of order \((\log R)^{1/4}\). Then \(K_{\rm loc}=R^{o(1)}\). For a unit mark retaining fixed positive prediction variance, **every** macroscopic separating band of the stated type must carry at least \(R^{2-o(1)}\) squared Poisson change. In §9.1 the Poisson solution is independent of every temporal variable and the prediction variance is bounded below. Thus (73) fails for light. This deduction does not use a lower bound on the field diffusion rate.

## 14. Evidence, scope and sources

**Evidence status.** PROVED in this file means an author proof on paper under the stated finite-law hypotheses. The two counterexamples test different implications. Neither a second model nor a proof checker has certified the argument. No result here relies on floating point, a fitted exponent, or Monte Carlo. I did not run a continuum comparator, a simulation or a repository test suite. I used the local physics-loop and no-go-discipline guidance for keeping the claims and controls separate. No repository workflow was run. The local job files are the only outputs.

[grid.py](work/grid.py) enumerated all squares independently of the coordinate-sum proof for four-cubes of sides 1 through 6, and explicitly checked the intersections and cardinalities of the modular families for odd moduli 3 through 13. [The log](work/grid.log) records the results. These are exact finite examples, with no implication for untested sizes. [Sparse.lean](work/Sparse.lean) contains only finite algebra, including the central signs, power sum, radial and angular algebra, part of the pole comparison, the scalar product calculation and several cancellations in §11. **Unrun** because Lean is unavailable. It does not formalize the analytic estimates, the geometric rank argument or the lattice proof. [sources.sha256](work/sources.sha256) gives the fingerprints of the principal local inputs. The TSV was queried for the inputs and outputs of the calculations, without a separate sweep of the newest entries.

### Directly read for statements and context

* Arthur Jaffe and Edward Witten, [Quantum Yang–Mills Theory](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6), §4, p. 6, problem statement and mass gap. Read the relevant passage. The opening prompt is my own reconstruction, not a quotation or endorsement by the named experts.
* OpenAI, [Wilson Yang–Mills comparators](./_releases/OpenAI-YM-20261104/README.md), “What the comparators verify”, lines 1–15. Read the local description of the scope, including the explicit gap and uniqueness exclusions. I have not certified the claims of the release.
* Local research sessions, [Found by the parallel sessions](drafts/push/README.md), items 1, 56, 61, 62, 78, 82–87, for problem selection and provenance. The following links identify the authors by the local session records, with no inferred human attribution. I read the indicated passages, not the entire long files.
* Session 2719, [What can be bounded before exponential decay?](drafts/push/2719.md), §§2.1–2.4 including (5), (8)–(10), §3.2 (15), §14 (57). Session 2722, [Check of the one-form bound (57) of 2719.md](drafts/push/2722.md), §§3, 7. Mixed differentiation, divergence bookkeeping and the fixed-box control. The mixed word argument for growing lists and the scalar estimate in this file give their own proofs.
* Session 2746, [The sign and the saving](drafts/push/2746.md), §§25–27, §28 including (120) and §28.1 (121), §30. The report model, heat images, force and slow mark define the target. The exceptional score calculation in (120) is cited as motivation only. The heat and force identities used in the proof are derived here.
* Session 2732, [An input that fails for a photon and in a fixed box, and what it gives](drafts/push/2732.md), §§4.9–4.10. Session 2744, [The signed rotation on the two bent faces](drafts/push/2744.md), §§14.1 and 14.3 including (B71). Used as controls in §§1 and 9.3. No theorem about either model is needed in §11.
* Context for the alternatives only. Session 2723, [One physical length of the signed forcing](drafts/push/2723.md), §21. Session 2743, [The flat ring](drafts/push/2743.md), §4. Session 2735, [The sign at one angle](drafts/push/2735.md), §62 and (216). Session 2753, [What survives integration over the links?](drafts/push/2753.md), §§1 and 12. I used none of their proposed continuum or gap inferences.

### Library leads and their origins

I read the local cards linked below. For the named outside works in this subsection I know the mathematical content used here **only through the cards**. Bibliographic metadata or an authorship note is not a reading of the paper. No quantitative theorem from the underlying papers is assumed. Some paper links were unavailable in the browsing interface. Titles and locations follow the cards, with author metadata checked separately where needed.

* [Plaquette lines](./_math-tools/tools/plaquette-lines.md), statement and limitations. Zain Khan, with the mathematical text credited to Claude in the [project attribution](https://github.com/zainkhan20078-spec/yang-mills-mass-gap-attempt/tree/1d284b2a4f3fb6a4ffd0407a2b10fc3101ee3d98#who), [Reducing the Four-Dimensional SU(2) Yang–Mills Mass Gap to a Finite-Box Inequality](https://github.com/zainkhan20078-spec/yang-mills-mass-gap-attempt/blob/1d284b2a4f3fb6a4ffd0407a2b10fc3101ee3d98/Zain-Khan-Yang-Mills-paper.pdf), §3, Lemma 3.4 and Theorem 3.5, pp. 4–5. Tested the number of available inputs.
* [Skew flux](./_math-tools/tools/skew-flux.md), cancellation of the highest derivative. OpenAI, [The critical dimension for one-phase Bernoulli minimizers](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026.pdf), §§3–5, 7.1–7.3. The OpenAI preprints here and below have the [collection's attribution](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2).
* [Modular ODE](./_math-tools/tools/modular-ode.md), growth histories. Mark Gladden, [Positive preimages and terminal-noise obstructions for quantum Gibbs states](https://hexagonmath.org/2612.07494v1), §3 and Appendix A. [Port metric](./_math-tools/tools/port-metric.md), word count compared after the calculation. Mark Gladden, [Sparse-port rigidity of calibrated nonlinear diffusions](https://hexagonmath.org/2612.07493v1), §§2–3.
* [Stopped square tilt](./_math-tools/tools/stopped-square-tilt.md), terminal variance budget. OpenAI, [A spectral gap throughout the high-temperature Sherrington–Kirkpatrick phase](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/A-spectral-gap-throughout-the-high-temperature-Sherrington-Kirkpatrick-phase-September-24-2026/main.pdf), §2. [Invariant localization](./_math-tools/tools/invariant-localization.md), conditional covariance budget. Afonso S. Bandeira, Yuansi Chen and Almut Rödder, [Mixing of Symmetry-Aware Markov Chains](https://arxiv.org/pdf/2612.35953#page=10), Lemma 2.6 and Proposition 3.11.
* [Common strip](./_math-tools/tools/common-strip.md), simultaneous damping and continuation. OpenAI, [Uniform quasipolynomial-time trace reconstruction](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Uniform-quasipolynomial-time-trace-reconstruction-October-5-2026/uniform-trace-reconstruction.pdf), §4, and OpenAI, [A latest-anchor induction with spectrally compact masks for worst-case trace reconstruction](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/A-latest-anchor-induction-with-spectrally-compact-masks-for-worst-case-trace-reconstruction-October-5-2026/paper.pdf), “Selection and interpolation at the stopping stage”, (8)–(9).
* [Nonbacktracking compression](./_math-tools/tools/nonbacktracking-compression.md), compressed operator sum. OpenAI, [Ordinary two-point correlations of multiplicative functions](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/final.pdf), Part I §8 transfer lemma and §5 trace construction. [Frustration parity](./_math-tools/tools/frustration-parity.md), endpoint records and limits of complementary sign pairing. Yan Ru Pei, [Gaussian fluctuations of free and ground-state energies in two-dimensional disordered quantum spins](https://hexagonmath.org/2612.05715v1), §4 “Cost of frustration”.
* Two local results used directly as design leads. The Codex library entries [Conditional variance from a finite list of rotation angles](./_math-tools/tools/axis-quadrature.md), “Statement” and “Why it works”, lines 13–26, and [Fixed and random circle redraws under a linear tilt on SU(2)](./_math-tools/tools/circle-redraw-2026-12-24-b00.md), lines 13–35, “A fixed triple and its large-tilt limit” and “Limits”, lines 64–96. Each entry identifies its rotation or Wilson calculation as a separate local derivation. I used those local questions about angles and axes, not results from the chemistry or topology works listed as their background. The half-turn minorization, circle bound and simultaneous products here are proved in §§4, 7 and 11.

