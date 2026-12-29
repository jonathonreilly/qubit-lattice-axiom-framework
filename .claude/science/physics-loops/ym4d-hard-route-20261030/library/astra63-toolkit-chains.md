*Row 2756, gpt-6.3-astra max, state during its third session, 29 December 2026, 18:25 UTC. Written by the author, NOT CHECKED by another model, Lean drafts not run. The job goes on; the final file will replace this one.*

# A neutral estimate for the Wilson field

> Expert prompt, reconstructed in the spirit of Tadeusz Balaban.
> Build a gauge-covariant block integration that measures how much of a slow singlet survives each shell. Keep the signed interaction through the first scale at which it can dissipate. A charged estimate loses the singlet, a spectral test assumes the decay, and a library sweep misses the intermediate estimates. Compute the first gain on the Wilson measure, carry the scale costs, and run the identical calculation on the massless controls.

## Current summary

**ARGUED.** Keep the Clay target, including existence, identification and nontriviality. I chose the ordinary SU(2) Wilson law on finite four-tori at \(\beta\ge1\), with all periods larger than an absolute constant. The sharper question is whether a slow neutral signal has to respond **jointly** to two changes even when they are conditionally independent and preserve the exact action. No owner resource is needed for this work.

**PROVED on paper, (106)–(120).** Fix two links with no shared plaquette and at most an absolute distance \(R_0\) apart. Freeze all other links. At each of the two links keep the angle relative to its staple and independently redraw the direction on the two-sphere. Call the four readings of a scalar \(f\) with neither, either or both changes \(f,f_i,f_j,f_{ij}\). All four fields have exactly the same action. Let \(\mathcal A_2(f)\) be the sum over such pairs of
\[
                     \tfrac14 E|f_{ij}-f_i-f_j+f|^2 .
\]
For an invariant scalar and the positive scalar diffusion generator \(L\) of the actual law,
\[
 \mathcal A_2(f)\le C\|df\|^2,\qquad
 \|df\|^2\le C\beta^C\big(\mathcal A_2(f)+\|Lf\|^2\big).
\]
A unit slow eigenfunction of rate \(\lambda\le c\beta^{-C}\) must therefore pay at least \(c\beta^{-C}\lambda\) in a **mixed** difference. Summing after removing double counts in simultaneous classes also works. The constants and \(R_0\) are existence bounds, with no claim of practical size.

**Mechanism.** Two derivatives at distance two see competing paths, including terms three steps away. One derivative on the intermediate link removes the competing terms. Four quaternion coordinates, exactness of gradient rows and the site gauge identity recover the signal from the remaining path. That gives full draws in (97). Constraining both angles leaves a common radial term. Taking the second radial commutator and then a derivative at a third distant site gives \(3\kappa\) times that term, with the sphere eigenvalue sum \(\kappa=12\), in (114). This eliminates it. For the shortest route to (107) read §§2–3, §11.1–2, §12.1 and §§13.14, 13.17–18.

**PROVED on paper, physical separation.** Consider marks \(G\) of unit variance retaining order-one prediction from a wall at distance \(R\) with \(\beta=O(\log R)\). Write \(h_t=e^{-tL}(G-EG)\). The mixed loss integrated after \(T=R^{2-\epsilon/4}\), \(0<\epsilon<1\), must be at least \(c/\beta^C\). In (118)–(119) this holds even retaining only rates up to \(R^{-2+\epsilon}\) of diffusion on the exterior of a neighborhood of radius about \(R^{1-\epsilon/8}\) around each tested pair. The discarded, conditionally fast part costs \(O(R^{-3\epsilon/4}\log R)\). Equation (92) bounds all orders of joint response in separated regions. For a three-color Maxwell square with nonvanishing prediction, the entire mixed loss, even from time zero with **all** orientations and full link draws available, is at most \(C_{R_0}/(\beta n^3)\) at separation \(n/4\), (121).

**PROVED on paper, spatial step.** The local polynomial projection and finite smoothing argument of §§13.2–6 remove the global Poisson tail. One star fills a box by vertex and square identities. With one fixed pair stencil per cell of side \(\ell\), (123) costs \((C\beta(\ell+1))^{C(\ell+1)^3}\) and uses at most \(CV/\ell^4\) pairs for \(V\) sites. Equation (124) can be repeated over successive neighborhoods. Equation (125) preserves the exact wall prediction after integrating away both banks. It bounds the squared forcing of a scalar on the remaining shell by \(R^{-2+o(1)}\) times the variance lost across that shell, with \(\ell\asymp(\log R)^{1/4}\). The forcing consists of doubly centered contributions slow in their respective exteriors, plus an exponentially small remainder in source norm. The original single-direction results and the exceptional wall reports are in §§4–11.

**FAILED so far.** No small upper bound on the surviving slow, conditionally centered response, no one-box start and no physical mass gap. Small forcing can have a large inverse. The coefficient on the carried error in (124) is small, but the added slow terms are unpaid. Field diffusion time is not Hamiltonian time. A local conjugation of a Gaussian diffusion passes the mixed lower bound while keeping a gapless limit, §13.23. The next calculation has to use more of the Wilson generator. The job remains open. These are author proofs, unreviewed and not kernel checked. [TRIED.md](TRIED.md) records attempts, [the source manifest](work/sources.sha256) the local inputs. §14 lists sources, checks and unrun Lean files.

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

### 13.8 Arbitrary exterior potentials and exact integration of both banks

**PROVED.** There is a stronger way of removing remote variables. Use graph distance in the original link graph. Retain a subset of links and allow an arbitrary smooth real potential on a subset of the retained links called the boundary. In the interior keep precisely (1). More explicitly, every link away from the boundary has its original six complete faces with their original weights, and all other action terms can be arbitrary smooth functions of the boundary alone. There is no independence requirement on the boundary variables for (64). If \(I\) has distance at least \(C_1(\ell+1)\) from the boundary and from any omitted links then (64) holds for this marginal-type law with the **same** bound, without any derivative constant of the boundary potential. Use an absolute \(C_1\) large enough also to include the construction of \(B\). The norms, adjoints and generators use this law. One needs a local replacement for (65). Applying its global version to the new density could give false uniformity.

Here are the details. Use \(W^j\) defined by the new scalar \(L\), with no comparison constant to Haar in those norms. For a specified interior derivative \(D_i\) and a smooth multiplier \(a\) of bounded support with derivatives of orders up to \(r+2\) bounded by \(M\ge1\), the operators
\[
      D_i:W^{j+1}\longrightarrow W^j,\qquad a:W^j\longrightarrow W^j
                                                                  \tag{74}
\]
have norms bounded by \(M(C\beta(r+1))^{C(r+1)^2}\) for \(0\le j\le r\), provided a neighborhood of radius \(C(r+1)\) is interior. For \(D_i\) take \(M=1\). In these statements use the fixed sizes of the local factors of the proof, not products collected into a single factor of growing support.

At order zero use the scalar energy. At order one multiplication uses Leibniz. For a derivative at order one, integrate
\[
 \|D_i h\|_{W^1}^2
   =\langle D_i^* D_i h,(1+L)h\rangle
                  +\langle D_i h,[L,D_i]h\rangle .
\]
The first factor on the right has norm at most \(\|D_i h\|_{W^1}+C\beta\|h\|_{W^1}\); (10) bounds the commutator by \(C\beta\|h\|_{W^1}\). Here and in (74) all drift derivatives in the commutator are local. Absorption proves the base. To pass from \(j-2\) to \(j\), commute \(1+L\) through the specified operation. For \(D_i\) use (10) and (74) at order \(j-2\) on the adjacent derivatives and their coefficients. For \(a\) use \((La)h-2\sum (D_b a)D_b h\), using the assertion at order \(j-2\). To make the constants explicit in this induction, the derivative bound at order \(j\) uses a product of the derivative and multiplier bounds at \(j-2\), with coefficient derivatives \(O(C^{r+1}\beta)\). The multiplier bound at order \(j\) likewise uses their product. The following direct count avoids iterating that coarse product.

For a word of local derivatives and coefficient factors, expand \((1+L)^k\) on its output by moving the innermost copy to the right as in §3.2. The remaining rightmost powers applied to \(h\) are kept as powers. A commutator consumes **one** power, adding at most one derivative for a multiplier and none in net order for a derivative. At each step keep coefficient factors separate. Through \(k\) commutations there are at most \((C(r+k+1))^{C(r+k+1)}\) terms for initial length at most \(r+1\), with total derivatives on the coefficient factors at most \(2k\), cost \(M(C\beta(r+k+1))^{C(r+k+1)}\) for the single exceptional multiplier. For the ordinary local polynomials this follows from (10), the product rule and bounded support of each factor. The same count for derivatives of the exceptional multiplier follows by differentiating it as a single factor, keeping drift factors separate. For clarity, a direct way to close the derivative estimate without even this word count is the following local array bound.

For every ordered word \(D^\alpha\) of \(n\) specified interior frame derivatives,
\[
               \|D^\alpha h\|\le C_n\|h\|_{W^n},\qquad
               C_n\le (C\beta(n+1))^{C(n+1)^2}.
\]
For \(n\ge2\) omit the first derivative to get \(D^\gamma\). Estimate \(\|D^\gamma h\|_{W^1}^2\) by commuting \(1+L\) to the right in its quadratic form. In the main term move the leftmost derivative of \(D^\gamma(1+L)h\) onto the test. This costs at most \((\|D^\gamma h\|_{W^1}+C\beta\|D^\gamma h\|)\,C_{n-2}\|h\|_{W^n}\). Each term in the single commutator has through \(n-1\) specified derivatives on \(h\), with coefficients and counts bounded in sum by \((C\beta(n+1))^{C(n+1)}\), by (10) and Leibniz. Absorb to obtain the claim with the stated \(C_n\), starting from \(C_0=C_1=1\) for these derivative bounds. The same argument bounds the full \(W^1\) norm of \(D^\gamma h\). Now expand the powers in the preceding paragraph with \(k=\lfloor j/2\rfloor\). For a term with \(b\) powers remaining on \(h\) and \(a'\) specified derivatives, \(2b+a'\le 2k+1\) for an initial derivative, \(2b+a'\le 2k\) for a multiplier. For odd \(j\) use also the \(W^1\) bound on those words and ordinary Leibniz on their coefficients. This proves (74) at the stated price. Every commutation moves the needed neighborhood by at most a constant. Negative orders follow by local adjunction. In a composition at orders up to \(m+2\) the same scalar scale is used at each step, so all supports need their own \(C(m+1)\) neighborhoods, not an iterated enlargement at each application of the norm bound.

For the finitely many box operations of (68), the order zero estimates are unchanged. At order one, a free exterior derivative passes through each integration except for the local differentiated kernel, and the moving endpoint terms are as in §13.4. At higher integer orders commute \(1+L\) as above. More explicitly write \(L=L_{\rm ext}+L_x+\sum_{k\text{ exterior neighbor}} b_k D_k\), with \(L_{\rm ext}\) independent of \(x\), \(L_x\) the second and first derivatives on the patch, and \(b_k\) coming from faces meeting it. The only part of \(L_{\rm ext}\) that fails to commute with a box operation differentiates its local kernel coefficients. The resulting terms have a local drift, up to two coefficient derivatives, or one specified exterior derivative of the input. The other two terms of \(L\) on either side of the operation use at most two specified derivatives. On the output side a derivative of a variable endpoint gives a local evaluation as in §13.4, a second one at most a first derivative there. Thus each commutator maps \(W^j\) to \(W^{j-2}\) by (74) and the box bounds through order \(j-2\), absorbing smooth kernel factors into the same class of operations. The same is true for adjoints, since their density ratio uses only original nearby action terms. Equivalently one can use the individual coordinate primitives, bump averages and local multiplications separately. This proves the required fixed-order bounds by induction.

In (66) and the angular testing, a collected divergence of a field supported in the interior uses only interior Hessian entries in (8). Its full first derivative norm uses exactly the scalar \(W^1\) norm. In (67) and (72) the tests under the final divergence only require this one global derivative after the local words, except for the Lie derivatives following a contraction. There one can commute specified Lie derivatives through the final differential by \({\cal L}_i d=dD_i\) and use \({\cal L}_i^*=-{\cal L}_i+g_i\) for a Killing field. Differentiating the new multipliers uses local derivatives only. The first-leg counts are unchanged. The sublevel bound in (70) uses only patch derivatives. In §13.6 the scalar inverse gains two orders by definition, and every coefficient in (66) used there is interior. These observations prove the assertion, including arbitrary large or nonlocal boundary derivatives. They also show why the support margin required is linear in \(\ell+1\).

**Exact shell law.** Let \(d(e)\) be graph distance to a set \(X\) supporting \(F\). Suppose \(G\) is supported in \(d\ge R\). Keep just
\[
                   S_{a,b}=\{e:a\le d(e)\le b\},\qquad 0<a<b<R .
\]
In this paragraph \(a,b\) are integer levels. Integrating the smaller and larger levels produces two separate smooth positive factors on levels \(a,b\), respectively. Indeed the sides of any face form a clique and cannot differ by more than one level. The two discarded regions are conditionally independent, and the two predictors \(F_a=E[F\mid S_{a,b}],\,G_b=E[G\mid S_{a,b}]\) depend only on their respective end levels. Hence
\[
      \operatorname{Cov}(F,G)
             =\operatorname{Cov}_{S_{a,b}}(F_a,G_b),\qquad
       N_{F_a}\le N_F,\quad N_{G_b}\le N_G.                         \tag{75}
\]
This is the true marginal. Unknown factors may correlate **all** links of one end. They cannot couple the two ends directly. Taking another shell inside this one gives exactly the same marginal and predictors as discarding the whole exterior at once, by conditional expectation and separation. This is an exact spatial iteration, without a claim of strict contraction of (75).

Set \(D=b-a\ge C_2(\ell+1)\) with \(C_2\) large. Take a cutoff equal to one through the first third, zero from the last third, linearly varying in between. Use the band of its changing pairs and (64) on the shell. For \(p=L_{S_{a,b}}^{-1}(G_b-EG_b)\), with no variables from the two discarded regions,
\[
  |\operatorname{Cov}(F,G)|^2
     \le {C\beta K_{\rm loc}\over D^2}\,N_{F_a}^2
                    \big(N_{G_b}^2+\mathcal D_B(p)\big).            \tag{76}
\]
Indeed all new boundary Hessian terms have equal cutoff values at their two indices. The cutoff pairing against \(dG_b\) is zero. This proves (76) as in (34) and (73). In particular one can take the supremum over unit wall tests \(F\) and replace \(N_{F_a}\) by one. The estimate now has **no exterior variables even in the scalar being redrawn**. \(p\) is recomputed with the true marginal generator. Equating it with the conditional expectation of the old Poisson solution would require a false general commutation rule. This bypasses the exterior term of (63) for the purpose of prediction without estimating that term on the original scalar.

### 13.9 The local source and an exact prediction with small angular forcing

**PROVED.** The preceding argument gives more than an inverse moment inequality. In any of the shell laws let \(\mathsf P_a\) be expectation onto the first end and work on centered real scalars. Write \(g=G_b,\ g_a=\mathsf P_a g\) and
\[
      \Delta_{a,b}=\|g\|^2-\|g_a\|^2=\|g-g_a\|^2,\qquad
      r={C\sqrt{\beta K_{\rm loc}}\over D} .
\]
It suffices to take \(r\le1\) in the following statement. There is a scalar \(q\) on the retained shell, obtainable by a **linear** map of \(g\), and an array \(z\) indexed by the time links of \(B\), such that
\[
 \boxed{\begin{gathered}
  \mathsf P_a q=g_a,\qquad \|q-g\|\le C\sqrt{\Delta_{a,b}},\\
  L q=(T_B d)^*z,\qquad
  \|z\|\le C r\sqrt{\Delta_{a,b}},\qquad
  \|dq\|\le\|z\|,\quad \|Lq\|\le\|z\| .
 \end{gathered}}                                                   \tag{77}
\]
The scalar has mean zero. Equivalently,
\[
       |\langle dq,df\rangle|
             \le C r\sqrt{\Delta_{a,b}}\,\sqrt{\mathcal D_B(f)}
                       \quad\text{for every smooth } f.            \tag{78}
\]
In particular the source \(Lq\) averages to zero conditional on the full action and all variables off \(B\) together. The estimate is on the **unmodified** marginal diffusion. No price has been added to it. The cost is the variance actually lost across this shell. The whole prediction at the near end, against every test there at once, is preserved exactly. As a scalar on the original field \(q\) depends only on the shell and has exactly the original prediction from every variable on the near bank. Its gradient norm is unchanged by this lift. The equation for \(Lq\) is for the marginal generator, unless one uses the full-field version below.

**Proof.** Put \(W=T_B d\), a bounded map on scalars of norm at most one by (59) and the definition of the simultaneous loss. The following refinement of (64) is decisive. For \(U\) any centered scalar put \(h=U-\mathsf P_a U\), \(v=d L^{-1}U\). Then
\[
       \|1_A v\|^2\le K_{\rm loc}
               \left(\|h\|^2+\|W L^{-1} U\|^2\right).              \tag{79}
\]
Indeed \(dv=0\) and every occurrence of the scalar error in §§13.2–6 is differentiated at an interior index **before** the word acts on it. In (66) it is \(D_i U=D_i h\). In (3) and the higher brackets the same is true of the innermost derivative. Only interior errors are used for \(A\). The collected divergence bound therefore costs \(\|h\|\), and the fiber calculation is exact on \(v\). This proves (79), also by smooth approximation at fixed lattice. Every smooth end function has zero derivative throughout the required neighborhood. The same proof permits replacing \(\mathsf P_a U\) by **any** scalar independent of that neighborhood. In particular there is no source charge at all for a Poisson response to a wall mark measured far from the wall.

Choose \(\chi\) zero near level \(a\), one near \(b\), changing in the central third, with values the sine of a linear ramp from zero to \(\pi/2\). Both \(\chi\) and its cosine partner have neighbor differences \(O(1/D)\). Write \(A\) for the changing pairs' endpoints. By (8) and \(Hv=dU\),
\[
  Y^2:=Q(\chi v)\le \langle h,\delta(\chi^2 v)\rangle+M^2,\qquad
      Q(\chi^2 v)\le Y^2+M^2,\qquad
             M^2=C\beta D^{-2}\|1_Av\|^2 .
\]
For the first inequality the part \(d\mathsf P_a U\) is killed by \(\chi^2\). The second follows by splitting \(\chi v\) by the sine and cosine and dropping the cosine energy. Both costs vanish on all boundary blocks of the Hessian. Thus \(Y^2\le\|h\|\sqrt{Y^2+M^2}+M^2\), whence \(Y\le\|h\|+\sqrt2 M\) by solving for the square root. Now the crucial signed pairing is
\[
  \langle g,U\rangle
     =\langle g-g_a,\delta(\chi v)\rangle .
\]
Indeed \(\chi\) keeps \(dg\) and kills \(dg_a\), and \(\delta v=U\). This step saves the full projection variance without any derivative cost on a predictor. Hence, increasing \(C\) in \(r\) if needed,
\[
 |\langle g,U\rangle|\le \sqrt{\Delta_{a,b}}\,
     \left[\|h\|+r\sqrt{\|h\|^2+\|W L^{-1}U\|^2}\right].           \tag{80}
\]
For general square-integrable end marks one can first approximate \(g\) by smooth end functions and use the smooth positive marginal kernels, then use duality. The scalar source \(U\) is treated by smooth approximation in the whole shell. All inverses at this point are on a fixed compact product.

To make the linear construction explicit, map \(U\) to \((h,r W L^{-1}U)\) in the direct sum of the orthogonal complement of end functions and the array space. Equation (80) defines a bounded functional there on the closure of this range, of norm at most \(3\sqrt{\Delta_{a,b}}\). Take its Hilbert representative in that closed subspace. It depends linearly on \(g\). Calling the components \(h_0,z/r\), we obtain
\[
        g=h_0+L^{-1}W^*z,\qquad
        \mathsf P_a h_0=0,\qquad
        \|h_0\|^2+\|z\|^2/r^2\le 9\Delta_{a,b}.
\]
Take \(q=L^{-1}W^*z\); \(W\) kills constants. The \(Lq\) bound uses \(\|W\|\le1\). Testing its equation with \(q\) gives \(\|dq\|^2=\langle T_Bdq,z\rangle\le\|dq\|\|z\|\). This proves (77)–(78). On each class \(W\) consists of successive scalar differences, so \(W^*z\) is a sum of differences centered over that class. In particular \(W\) kills every \(L^2\) function of the exterior and the action, proving the conditional assertion. For invariant input the conclusion may be made invariant by gauge averaging, since both the shell law and \(\mathcal D_B\) are invariant. Equivalently the differences of the scalar conditional expectations in \(W\) commute with the gauge action, so the Hilbert construction is equivariant.

**A strengthened direct bound.** With \(U=F_a\) in (80) there is no \(\|h\|\) term, even if \(r>1\):
\[
    |\operatorname{Cov}(F,G)|^2\le
    {C\beta K_{\rm loc}\over D^2}\,
          \Delta_{a,b}\ \mathcal D_B(L^{-1}F_a).                   \tag{81}
\]
Use centered predictors in the inverse. This is the other orientation from (76). It charges the variance **drop** of one side and only the exact-action change on the other. There is also an original-law version. Take \(U=F\), \(g=G\), replace \(g_a\) by \(E[G\mid d\le a]\) and run exactly the same proof without integrating anything out. The true cost is now \(\|G-E[G\mid d\le a]\|^2\). In (77) the projection can keep the entire near bank and the equation uses the original \(L\), though \(q\) then need not be measurable on just the shell. One can also start in the original law with \(g=G_b\). Thus the drop in (81) can be kept while using the original Poisson solution of \(F\). No estimate in this paragraph substitutes a Poisson solution of a conditional mean for a conditional mean of a Poisson solution.

### 13.10 One estimate for a whole run of moving walls

**PROVED.** There is no need to make the shell cost small before starting the iteration. One can also use **the same update** for all the walls, and work entirely in the unmodified law. Write \(G\) for the centered distant mark, \(g_j=E[G\mid d\le j]\), \(j<R\). This is a function of level \(j\) alone, by the face separation in (75). The numbers
\[
                   \Delta_j=\|g_j\|^2-\|g_{j-1}\|^2
                            =\|g_j-g_{j-1}\|^2
\]
are nonnegative. The same convention works with any sequence of successive separating layers for which the predictors use disjoint link sets and the indicated conditional expectations are nested. For example, moving pairs of **spatial** slices as in [2719 §6.1, (30)](drafts/push/2719.md) work in the direction towards the mark. Here a spatial slice includes no time link and separates the two adjacent steps in time since no plaquette uses both steps. Both advancing slices must be moved to have disjoint supports. Use internal layers with a previous layer, so all the predictors below have this property.

Let \(J_0\) be the union of the supports of the readings \(g_j\), \(j\in\mathcal I\), a finite run of distinct such layers. Take \(B\) as in (64) for \(J_0\). Let \(N\) contain the \(C_1(\ell+1)\)-neighborhood of \(J_0\), chosen large enough for all the local errors. Write \(\mathsf P_{\rm out}\) for conditioning on all variables off \(N\). For any centered scalar \(U\) set \(h=U-\mathsf P_{\rm out}U\). Then
\[
 \boxed{\quad
 \sum_{j\in\mathcal I}\frac{|\langle g_j,U\rangle|^2}{\Delta_j}
     \le C\beta K_{\rm loc}
        \left(\|h\|^2+\mathcal D_B(L^{-1}U)\right).
 \quad}                                                          \tag{82}
\]
A term with zero denominator has zero numerator and can be omitted. The law is strictly positive on a finite product, so equality of two centered functions of disjoint variables also implies both are zero. The single \(\mathcal D_B\) is generally smaller than a sum of independent layer costs.

Indeed let \(v=d L^{-1}U\), and let \(\chi_j\) be the indicator of layer \(j\) in link indices. Then
\(\langle g_j,U\rangle=\langle g_j-g_{j-1},\delta(\chi_j v)\rangle\).
By Cauchy–Schwarz it suffices to pay \(\sum_j Q(\chi_j v)\). Formula (8) gives
\[
  \sum_j Q(\chi_j v)
    \le C\left(\sum_{e\in J_0}\|\nabla v_e\|^2
                    +\beta\|1_{J_0}v\|^2\right).
\]
Here the rough derivative of the link block uses its own sphere connection. Another useful calculation avoids even a derivative price. Put \(\chi=1_{J_0}\). Splitting the energy of \(\chi v\) into the disjoint layers changes only off-diagonal blocks, at cost \(C\beta\|\chi v\|^2\). Moreover
\[
 Q(\chi v)\le \langle h,\delta(\chi v)\rangle
                   + C\beta\|1_{J_0^+}v\|^2
\]
where \(J_0^+\) includes one more layer of neighbors, by the cutoff identity and \(\chi^2=\chi\). Absorb half this energy. Apply (79) on \(J_0^+\), enlarging \(B,N\) by the one layer in their construction. This is the convention for \(B,N\) in (82). Every layer is now paid by a single application of the simultaneous estimate. The full-field version also follows with \(B\) the full grid of §11 and \(h=U\), using (59) on all indices in place of (79). Then \(K_*\) replaces \(K_{\rm loc}\).

In particular for any real weights \(a_j\), let \(f=\sum a_j g_j\) and \(\mathcal E=\sum a_j^2\Delta_j\). There is a centered \(q\) on the original field with
\[
 \mathsf P_{\rm out}q=\mathsf P_{\rm out} f,\qquad
 Lq=W^*z,\qquad
 \|q-f\|^2+\|z\|^2\le C\beta K_{\rm loc}\mathcal E,\qquad
      \|dq\|,\|Lq\|\le\|z\|.                                     \tag{83}
\]
Apply weighted Cauchy–Schwarz to (82) and represent the functional of \((h,W L^{-1}U)\) as in (77). For the average of \(n\) consecutive predictors this gives
\[
 \mathcal E
    =\frac{\|g_{\rm last}\|^2-\|g_{\rm before}\|^2}{n^2}
    \le \frac{N_G^2}{n^2}.                                        \tag{84}
\]
The factor \(n^{-2}\) uses both the squared average weight and a telescoping budget. With a fixed fraction of a separation \(R\) available, the forecast of the average on the original wall is **exactly** that of \(G\), since the near bank can be kept off \(N\). Thus the mean-square error of (83), the squared gradient and the squared forcing can all be \(R^{-2+o(1)}N_G^2\) at logarithmic \(\beta\). The estimates apply at each lattice size, with the sum of the drops on any disjoint subintervals bounded by the same \(N_G^2\).

**Test in light.** Use the moving pairs of spatial slices on both sides of \(X\), with the distant single-slice mark \(G=F_{n/4}\) and near test \(U=F_0\) of §9.1. Take levels \(1\le j<n/4\), using the two slices at \(\pm j\); use, for instance, \(n/16\le j\le n/8\) on suitable divisible periods. In the Gaussian comparison use the unconstrained gauge completion there, with a positive mass on the constant mode if needed. For the conditional projections, the nonconstant transverse spatial mode is independent of all the other spatial modes, and its precision on the time circle has nearest-neighbor range. Thus these same projections are nested as asserted, even if a harmonic penalty in another sector is nonlocal. Each numerator in (82) equals the square of the same correlation, bounded below independently of \(n\) for large \(n\). The sum on the left is at least \(c n^2\) by Cauchy–Schwarz and the drop budget of one. The time-link change of \(L^{-1}U\) is zero for any temporal update, including after conditioning, and \(h=0\) for the local version. Even the full-grid bound with \(h=U\) would give just \(n^{o(1)}\). Likewise, a proposed (83) in this comparison has \(\langle q,U\rangle=\langle z,W L^{-1}U\rangle=0\), whereas the projection equality keeps that correlation positive. This contradiction uses the exact angular source restriction. A small gradient alone does not distinguish the fields.

### 13.11 How much joint dependence on distant directions survives

**PROVED.** Turn now to the upper bound problem. We bound an entire part of the **late, unmodified neutral response**, including times arbitrarily large compared to any lattice length. There are two different operations below. One erases every angular subset of large spatial diameter in a simultaneous update. The other tests the remaining dependence on the *full exterior field*, including radial and spatial variables, by conditional diffusion with the nearby links frozen.

For any real one-form on (1), and any \(\rho\ge10\),
\[
  \sum_{\operatorname{dist}(i,j)>\rho}\|D_j u_i\|^2
      \le C\left(Q(u)+\frac{\beta}{\rho^2}\|u\|^2\right).           \tag{85}
\]
To see this, use a family \(\phi_l\) of real functions of link index with \(\sum_l\phi_l^2=1\), supports of graph diameter at most \(\rho\), and \(\sum_l|\phi_l(i)-\phi_l(j)|^2\le C/\rho^2\) for neighbors. For instance use centers in a maximal separated net at distance \(\lfloor\rho/5\rfloor\), take cones decreasing linearly from one to zero over twice this radius, then normalize by the square root of the sum of their squares. The overlap is bounded on these tori. Indeed one graph step moves the base site by at most two lattice steps, and one site step at fixed link direction costs at most a fixed number of graph steps by changing direction first when necessary. Changing direction at the same site costs one. Thus ball volumes at radius \(t\ge1\) are between absolute multiples of \(\prod_{\mu=0}^3\min(1+t,n_\mu)\) for periods \(n_\mu\). Disjoint smaller balls around the net centers give the overlap bound. By (8),
\[
   \sum_l Q(\phi_l u)\le Q(u)+C\beta\rho^{-2}\|u\|^2 .
\]
For a pair further apart than \(\rho\), the two terms of \(d(\phi_l u)\) on that pair cannot occur in the same \(l\). Their summed squares recover both ordered terms on the left of (85). This is a bound on derivatives of the *coefficients*, including all distant variables in their arguments.

For each class \(C\) of the full grid of §11 write \(f_J\) for the orthogonal component of \(f\) on the subset \(J\subset C\) used in (62), understood separately for that class. Put \(\mathcal D_{\le 2\rho}(f)=\frac17\sum_C\sum_{J\ne\varnothing,\ {\rm diam}(J)\le 2\rho}\|f_J\|^2\). Then
\[
\begin{split}
 0\le\mathcal D(f)-\mathcal D_{\le 2\rho}(f)
  &\le C\left(\|Lf\|^2+\beta\rho^{-2}\|df\|^2\right),\\
 \int_T^\infty \big(\mathcal D(h_t)-\mathcal D_{\le 2\rho}(h_t)\big)\,dt
  &\le C\left(T^{-1}+\beta\rho^{-2}\right)N_G^2 .                  \tag{86}
\end{split}
\]
In fact the first bound holds also with an extra factor \(|J|\) in each discarded summand. Every \(i\in J\) has another \(j\in J\) further than \(\rho\) away if the diameter exceeds \(2\rho\). The sum of the squared norms involving an ordered pair is \(\|(I-E_i)(I-E_j)f\|^2\). First use the one-sphere bound from (50) and then its counterpart on the other sphere. The two links have no common face, so the differentiations in the two variables commute with averaging the other direction, with no derivative of its staple. This costs \(C\|D_iD_j f\|^2\) using full link gradients. Sum by (85) on \(df\). Finally \(\int_T^\infty\|Lh_t\|^2dt=\|dh_T\|^2/2\le N_G^2/(4eT)\) and \(\int_T^\infty\|dh_t\|^2dt\le N_G^2/2\), proving the second bound.

For \(\beta=O(\log R),\ \ell\asymp\sqrt{\log R},\ T=R^{2-\epsilon},\ \rho=R^{1-\epsilon/2}\), the total discarded loss is \(O(R^{-2+\epsilon}\log R)N_G^2\). By (40) with (50), for a unit mark retaining order-one prediction the retained part is at least \(c/A_*\). In particular a large-diameter joint change of far angles cannot be responsible for that lower bound. Small diameter **does not** limit the dependence on the fixed angles or on the other links.

### 13.12 Keeping only responses slow even with nearby links frozen

**PROVED.** Let \(i\) now index a link of a class \(C\), with a chosen ordering. Keep the subtraction at \(i\), but average only the earlier members within distance \(\rho\). Write
\[
  B_i f=(I-E_i)\prod_{\substack{j<i,\ j\in C\\ {\rm dist}(i,j)\le\rho}} E_j f,\qquad
  F_i=\{j:{\rm dist}(i,j)>\rho+1\}
                      \ \cup\ \{j\in C:{\rm dist}(i,j)>\rho\}.
\]
Indices in \(F_i\) are *all* links of the first set and the additional class links of the second. There is no face from any link averaged or subtracted in \(B_i\) to any link of \(F_i\). For \(0<\tau\le1\) let \(\Pi_i\) keep rates \([0,\tau]\) of the true Wilson scalar diffusion on \(F_i\) with everything else frozen, including its constant mode. In the full Hilbert space this is the spectral projection for the form \(\sum_{j\in F_i}\|D_j f\|^2\). It acts conditionally, since all other variables are parameters. For instance on the fixed finite products the positive resolvent on each fiber varies measurably by solving in finite harmonic spans and passing to the limit by energy minimization. Continuous spectral filters of the resolvent and then bounded pointwise limits give the projection. At fixed remaining variables the moved class factors and \(F_i\) have product conditional law. Hence \(\Pi_i B_i=B_i\Pi_i\).

Define
\[
                 \mathscr W f=(7^{-1/2}\Pi_i B_i f)_i .
\]
There is no global spectral projection of \(f\) in this definition. The region on which the diffusion runs changes with the location being tested. We have the following simultaneous estimates:
\[
 \boxed{\begin{split}
 \|\mathscr W f\|^2&\le (1+C\tau)\|f\|^2,\\
 \sum_i\|(I-\Pi_i)B_i f\|^2
   &\le C\tau^{-1}(\|Lf\|^2+\beta\rho^{-2}\|df\|^2),\\
 \mathcal D(f)&\le\|\mathscr W f\|^2+
                C\tau^{-1}(\|Lf\|^2+\beta\rho^{-2}\|df\|^2).
 \end{split}}                                                      \tag{87}
\]
The second estimate follows by the spectral theorem and (85), since the derivatives on \(F_i\) commute with \(B_i\) and \((I-E_i)\) costs a single \(i\)-gradient. For the last, in the subset decomposition each nonempty subset is counted by the first member in \(\sum_i\|B_i f\|^2\), possibly also by others. Use orthogonality of the rate cut.

The first bound requires more care because many distant members of a subset can all be first **locally**. For one class test the adjoint sum with arbitrary inputs, writing \(\eta_i=B_i\Pi_i z_i\). On a subset \(J\), the indices with a contribution belong to \(J\) and any two are further apart than \(\rho\), otherwise the later one has already averaged the earlier. Consequently, for each contributing \(i\) their number is at most \(1+|J\cap F_i|\). By Cauchy–Schwarz on each subset and orthogonality,
\[
 \begin{split}
 \left\|\sum_{i\in C}\eta_i\right\|^2
 &\le \sum_{i\in C}\left(\|\eta_i\|^2+
                \sum_{j\in C\cap F_i}\|(I-E_j)\eta_i\|^2\right)\\
 &\le (1+C\tau)\sum_{i\in C}\|\eta_i\|^2 .
 \end{split}                                                       \tag{88}
\]
Use the one-sphere inequality at the far links and the conditional rate band of \(\eta_i\). Each \(\eta_i\) has norm at most \(\|z_i\|\). Sum the seven classes with the normalization in \(\mathscr W\). This proves (87). The extra class links in \(F_i\) avoid a missing layer in the counting argument.

**Actual late response.** In the same notation as (86),
\[
   \int_T^\infty \sum_i\|(I-\Pi_i)B_i h_t\|^2\,dt
            \le \frac{C}{\tau}(T^{-1}+\beta\rho^{-2})N_G^2.         \tag{89}
\]
For any fixed \(0<\epsilon<1\), take \(T=R^{2-\epsilon/4}\), \(\rho=\lceil R^{1-\epsilon/8}\rceil\), \(\tau=R^{-2+\epsilon}\). Then (89) is \(O(R^{-3\epsilon/4}\log R)N_G^2\) in the logarithmic regime. Integrating (87) and using (40) shows that a normalized mark with order-one wall prediction must retain at least \(c/A_*\) in \(\int_T^\infty\|\mathscr W h_t\|^2dt\). Thus the response is forced into modes slow even under conditional evolution **outside a ball of vanishing relative radius about the tested link**. This is not just a cutoff on the original diffusion frequency. The conditional constant part, which depends on the frozen ball alone, remains among these modes.

There is a stronger reading of (83). On forms replace \((I-E_i)f\) by \(R_i u_i\) of (60) in \(\mathscr W\), calling the resulting operator \(\mathscr T\). It is a contraction by the sum of the separate component norms. Earlier local averages and \(R_i\) commute with far derivatives, the latter because the fiber metric, coordinate map and inverse depend only on the staple and the link. Dropping distant preceding averages increases the unfiltered norm. Hence by (85)
\[
 \|Tu\|^2\le\|\mathscr T u\|^2+
           C\tau^{-1}\big(Q(u)+\beta\rho^{-2}\|u\|^2\big).
\]
Use (59). If \(\tau\rho^2\ge C_3\beta K_*\) for a sufficiently large absolute \(C_3\), absorption gives
\[
       \|u\|^2\le C K_*
              \left(\tau^{-1}Q(u)+\|\mathscr T u\|^2\right).
                                                                  \tag{90}
\]
Thus in the full-grid proof of (82) we may use \(C\beta K_* (\tau^{-1}\|U\|^2+\|\mathscr W L^{-1}U\|^2)\) on the right. The same Hilbert representation as (83), now without the outside constraint, gives
\[
 Lq=\mathscr W^* z=7^{-1/2}\sum_i \eta_i,\qquad
 \tau\|f-q\|^2+\|z\|^2\le C\beta K_*\mathcal E,\qquad
 \|dq\|\le\|z\|,\quad\|Lq\|\le(1+C\tau)^{1/2}\|z\| .               \tag{91}
\]
Here \(\eta_i=B_i\Pi_i z_i\) has zero mean over the individual fixed-action direction at \(i\), and is **exactly** in its own conditional exterior band. Its summed squared norm is bounded by \(\|z\|^2\); its total exterior gradient square, summed over all \(i\), by \(\tau\|z\|^2\). Unlike a triangle inequality, (88) costs no volume factor when the sources are assembled. For \(n\asymp R\) in (84) with the choices in (89), (91) gives mean-square error \(R^{-\epsilon+o(1)} N_G^2\), with squared forcing \(R^{-2+o(1)}N_G^2\). Here the prediction is accurate only in norm to the stated tolerance. Use (83) for the exact version. The same Maxwell test rules out (91) for the temporal readings, because its Poisson velocity is zero on all these links.

### 13.13 A repeatable upper bound for interactions of separated regions

**PROVED.** The mixed-difference question behind the card `determinant-tour` can be answered here without assuming entrywise decay of an inverse. There is no such decay available for the slow modes. Use successive spatial margins and the conditional form energy in each occupied region. Unlike a Taylor expansion in the independent link noises, this calculation is after evolution by the interacting Wilson diffusion.

For \(k\ge1\) set
\[
 A_k(s,f)=\sum_{i_1,\ldots,i_k\ {\rm pairwise\ at\ distance}>s}
      \|D_{i_1}\cdots D_{i_k} f\|^2 .
\]
Use ordered frame indices with distances of the underlying links. For \(k=1\) use all indices. For \(k\ge2,\ r\ge C_4 k,\ T>0\),
\[
 \boxed{\quad
 \int_T^\infty A_k(r,h_t)\,dt
       \le \left[C k(T^{-1}+\beta k^2/r^2)\right]^{k-1}N_G^2 .
 \quad}                                                          \tag{92}
\]
There is no imposed cutoff at large times. In a scalar spectral interval \(0\le L\le m\), for \(f\) in that interval we also have
\[
         A_k(r,f)\le
        \left[C(m+\beta k^3/r^2)\right]^{k-1}\|df\|^2 .            \tag{93}
\]
The band assertion includes arbitrarily small nonzero \(m\). These statements do not use a gap. They bound the mixed part even in models where the additive part can propagate freely.

**Proof of the step.** Put \(s=r/k\) and take a family \(\phi_l\) as in (85) with support diameter at most \(s/8\) and summed squared differences \(C/s^2\); take \(C_4\) sufficiently large. At level \(j\), \(1\le j< k\), use ordered \(j\)-tuples of supports \(P_1,\ldots,P_j\) from this family at pairwise distance greater than \((j-1)s+2\). For each label tuple \(l_1,\ldots,l_j\) use the product multiplier \(p_{\mathbf i}=\prod_a\phi_{l_a}(i_a)\) and put \(U_{\mathbf i}=D_{i_1}\cdots D_{i_j} f\) on that product and its one-step neighbors. These indices are separated. Write \(M_j(f)=\sum_{\mathbf l,\mathbf i}p_{\mathbf i}^2\|U_{\mathbf i}\|^2\), so \(M_j(f)\le A_j((j-1)s,f)\). The following is the key bound:
\[
 \begin{split}
 A_{j+1}(js,f)
 &\le \operatorname{Re}\sum_{\mathbf l,\mathbf i} p_{\mathbf i}^2
     \langle U_{\mathbf i},D_{i_1}\cdots D_{i_j} L f\rangle
      + C j\beta s^{-2} A_j((j-1)s,f).                            \tag{94}
 \end{split}
\]
For \(j=1\) ignore the pairwise restrictions on the single slot.

To prove it, commute \(L\) once. The expression for \(D_{i_1}\cdots D_{i_j} L f\) is \(L U_{\mathbf i}\) plus a sum of the matrices \(K_{i_a b}=D_b D_{i_a} S\), one per slot, acting by replacement of that slot by \(b\). Only indices at distance at most one can enter. No derivative hits another slot's coefficient: a nonzero mixed action derivative would need a face containing two separated indices. In particular the commutator has no quadratic term in \(U\).

For fixed labels regard \(V_{\mathbf i}=p_{\mathbf i} U_{\mathbf i}\) as zero off the product. The form of \(L+\sum_a K^{(a)}\) on \(V\) dominates the sum of \(\|D_b V_{\mathbf i}\|^2\) over links \(b\) outside the union of the supports. Indeed split the scalar energy into those derivatives and the derivatives on each \(P_a\). For the latter fix all other slots and take the conditional one-form on \(P_a\). On each individual link its components constitute an exact link gradient times a constant, because the other derivatives are on different links and the multiplier depends only on the link indices. The quadratic form for this slot, including \(K^{(a)}\), is exactly the nonnegative conditional form energy. To check this last assertion use (66) on the conditional variables with the slot field \(v\):
\[
 \sum_i\langle v_i,L_{P_a} v_i+\sum_b K_{ib}v_b\rangle
     =\|\delta_{P_a}v\|^2-\sum_i\langle d_{P_a} v_i,i_{D_i}d_{P_a}v\rangle
     =\|\delta_{P_a}v\|^2+\|d_{P_a}v\|^2 .
\]
The indices in this display are in \(P_a\). Within one link the curl vanishes by exactness there. Across different links the two orders combine into the squared alternating derivative with the indicated sign. This check avoids identifying a componentwise scalar Laplacian with a form Laplacian on arbitrary higher tensors.

Move one multiplier back across the form to obtain the first term on the right of (94). The only errors are off-diagonal \(K\) entries across distinct links in the changed slot. They are symmetric under swapping the two indices, and cost \(C\beta\) times the squared multiplier difference times the sum of the two squared entries of \(U\), by polarization. The separation margin of two allows all these entries in \(A_j((j-1)s,f)\). Sum over labels, dropping restrictions in the nonnegative error bound. In the changed slot use \(C/s^2\), in every other slot the partition sum of one. This proves the stated error by bounded incidence. Finally every tuple with \(j+1\) indices separated by more than \(js\) has, for the first \(j\) indices, only admissible tuples among the nonzero multipliers. Their squared sum is one, and its last index is outside the supports. Its full contribution is paid by the derivative bound on \(V\). This proves (94).

For \(f=h_t\) the first term on the right is exactly \(-\tfrac12\partial_t M_j(h_t)\). Multiply by a ramp increasing from zero to one over \([(j-1)T/k,jT/k]\), constant thereafter, and integrate. The cost is at most \(k/(2T)\) times the preceding time integral, added to \(Cj\beta/s^2\) times the same integral. Start with \(\int_0^\infty A_1(0,h_t)dt=N_G^2/2\). The final integral starts no later than \(T\), with separation threshold no greater than \(r\). This proves (92). One may start with smooth \(G\), then truncate the spectral expansion and use smooth convergence for positive times and lower semicontinuity. For (93) take the best upper constant for \(A_j((j-1)s,f)\) relative to \(\|df\|^2\) on the band. By Cauchy–Schwarz the first term in (94) costs this constant times \(m\|df\|^2\), since \(Lf\) stays in the band and \(\|dLf\|\le m\|df\|\). This proves (93) by induction. Constants and empty bands cause no difficulty.

**Two field interpretations.** If \(J\) is a subset of a class in (62), let \(n_k(J,r)\) be the number of its unordered \(k\)-subsets with pairwise distances greater than \(r\). The sum
\[
 \frac17\sum_C\sum_J n_k(J,r)\int_T^\infty\|(h_t)_J\|^2\,dt
 \le {C^k\over k!}
            [C k(T^{-1}+\beta k^2/r^2)]^{k-1} N_G^2              \tag{95}
\]
follows from (92). For each specified \(k\)-subset apply the \(k\) commuting angular differences and bound by the corresponding mixed derivatives as in (86); each unordered tuple is counted \(k!\) times in the derivative sum. Thus every subset with at least \(k\) mutually separated active directions counts at least once. For \(T\) large and \(k=\lfloor c r/\sqrt\beta\rfloor\ge2\) with \(c\) sufficiently small the bound is \(C e^{-c'k}N_G^2\), using \(k!\ge(k/e)^k\) by integrating \(\log x\). This conclusion concerns angular directions, not harmonic degree within a direction.

More generally take an arbitrary family of link sets \(D_l\) at pairwise distances greater than \(r\). Given their complement their laws are independent. Set \(H_l(t_0)=I-e^{-t_0 L_{D_l}}\) using the true diffusion with everything else frozen. For \(t_0\ge0\), (93) gives
\[
 \sum_{|J|=k}\left\|\prod_{l\in J} H_l(t_0) f\right\|^2
 \le \frac{t_0^k}{k!}\,[C(m+\beta k^3/r^2)]^{k-1}\|df\|^2 .       \tag{96}
\]
Indeed \((1-e^{-x})^2\le x\) on the positive axis. Use the independent conditional spectral expansions on each block, then integrate. The product of the \(k\) form energies is the mixed derivative square because differentiation in distinct blocks commutes with the other blocks' weighted adjoints. The distinct block tuples are disjoint subcollections in the ordered derivative sum. This works for blocks of **any size or shape**. There is an integrated version with (92) in place of (93). At fixed \(k\), if \(m\le \beta/r^2\), a normalized band vector has right side at most \(C_k(t_0\beta/r^2)^k\). This bounds genuinely simultaneous nonlinear changes of slow scalars under long conditional evolutions. A sum of functions of separate blocks can have all these mixed differences zero and still have large first differences. No multiplicative contraction of the first differences follows from (96).

### 13.14 The first nonlinear term cannot disappear

**PROVED on paper.** There is also a lower bound, at the first separation at which two links are independent when the others are fixed. It uses the actual Wilson interaction twice. Suppose all periods are at least eight. Write \(E_i^{\rm link}\) for the **full** one-link conditional average, \(\partial_i^0=I-E_i^{\rm link}\) in this section only, and let \(\mathcal P\) be the unordered link pairs at graph distance exactly two. Thus two such links share no plaquette but have a common neighbor. Set
\[
                  \mathcal I_2(f)=
              \sum_{\{i,j\}\in\mathcal P}\|\partial_i^0\partial_j^0 f\|^2 .
\]
The two averages commute. Each summand is one quarter the expected square of the four-term difference obtained by redrawing the two links independently, subtracting each single change from the joint change. This follows by taking two independent copies in each factor of the conditional product. In particular, additive dependence on the two links contributes zero. For the ordinary law (1),
\[
 \boxed{\quad
  \mathcal I_2(f)\le C\|df\|^2,\qquad
  \|df\|^2\le C\beta^C\left(\mathcal I_2(f)+\|Lf\|^2\right)
       \quad\text{for gauge-invariant }f .
 \quad}                                                          \tag{97}
\]
The full draws used in (97) can change the action. Their importance is the **subtraction**. This is a lower bound on interaction between conditionally independent variables in the slow signal itself. It is different from a bound on how often a single update must be used in a resolvent series.

The upper bound follows by contraction, bounded pair degree and the one-link Poincaré inequality. For the last inequality, in the polar law of §4 the angular variance is controlled by the angular gradient, and the radial density \(\sin^2\theta\, e^{t\cos\theta}\) is unimodal. Indeed the sign of its derivative inside is the sign of \(2c-t(1-c^2)\), with exactly one root in \((-1,1)\) for \(t\ge0\). Use the two monotone arcs from the mode as in §7, and Jensen for the radial derivative of the angular mean. This is uniform in \(t\). The first inequality needs no invariance.

**Proof of the hard direction.** The outward variation idea of `extreme-layer` encounters two paths of exactly the same length. We keep both until they can be separated. Use \(i,j,k\) for links and \(a,b,c\) for the three axes on them. Write, for distinct links,
\[
 M_{ij}^{ab}=D_{i,a}D_{j,b} f,\qquad
 K_{ij}^{ab}=\beta^{-1}D_{i,a}D_{j,b} S .
\]
Here \(K\) is the mixed matrix **divided by** \(\beta\), unlike (66). Both matrices transpose under interchange. Work modulo linear differential words, of bounded local length and multiplicity, on the entries of
\[
     M_{ij}\quad({\rm dist}(i,j)=2),\qquad D_{i,a}D_{j,b}Lf
                              \quad({\rm dist}(i,j)=2).
\]
Write \(\equiv\) for this equality. Use the alphabet of §3 with local polynomial coefficients and bounded powers of \(\beta,\beta^{-1}\). In particular differentiating an identity is permitted. For distance two, commuting \(L\) through two derivatives as in (10) yields
\[
       \sum_{h\sim i} K_{ih}M_{hj}+
       \sum_{h\sim j} M_{ih} K_{hj}\equiv0 .                         \tag{98}
\]
The sums are over distinct plaquette neighbors. There is no face containing both \(i,j\), so the derivative of the other commutator coefficient is zero. Terms on the input link itself are multiples of \(M_{ij}\) and have already been removed. For example in the first sum \(D_b D_{j,c}f\) is used on the intermediate link \(h\); this commutes in these distinct links. Divide by \(\beta\). A first attempt to keep just common neighbors in (98) **fails**: links at distance three from the other endpoint can also contribute, and the hypothesis on \(M\) does not cover them.

Fix a link \(k\) along \(\mu\). Use for \(i,j\) any distinct two of its six parallel translates by signed transverse unit steps. They have distance two. For perpendicular steps there are two parallel paths between them, via \(k\) and via the translate by their sum. Apply **one derivative on \(k\)** to (98). In the first sum any \(h\ne k\) adjacent to \(k\) has distance at most two from \(j\). A neighbor of both \(i\) and \(k\) must be one of the two joining sides of the square between them. Neither of those sides can share a face with \(j\): each goes between corresponding endpoints of \(i,k\), while \(j\) is at a different transverse site. Thus this term already uses a distance-two error. For every other \(h\ne k\), \(K_{ih}\) is independent of \(k\), and \(h\) has distance two from \(k\) via \(i\). Hence \(D_k M_{hj}=D_j M_{hk}\) in component notation, an allowed derivative of an error. This also kills the alternative common neighbor. The second sum is identical with endpoints interchanged. We obtain
\[
             D_{k,c}\big(K_{ik}M_{kj}+M_{ik}K_{kj}\big)
                        \equiv0\qquad(c=1,2,3).                  \tag{99}
\]
The parentheses themselves have **not** been shown to vanish at this stage. The derivative instead of a value at one exterior configuration is important for quantitative bounds.

Write \(n=U_k\in S^3\) in ambient coordinates, and \(E=E(n)\) the four-by-three matrix of its orthonormal frame columns, so \(E E^\top=I-nn^\top\). The normalized action contribution on the \(i,k\) square, up to a constant, has the form \(x^\top O_i n\), \(x=U_i\), with \(O_i\) an orthogonal matrix depending just on the two joining sides. For each \(i\) form a four-row matrix \(\widehat M_i\) from \(M_{ik}\) by appending \(D_{i,1}\) of its first row. Use the same operation on \(K_{ik}\), giving \(\widehat K_i=B_i E\), with \(B_i\) orthogonal, independent of \(n\): its rows are \((D_{i,a}x)^\top O_i\) followed by \(-x^\top O_i\). Here \(B_i\) is a numerical matrix, unrelated to the averaging operator in (87). Define
\[
            A_i=B_i^\top\widehat M_i E^\top,\qquad A_i n=0 .
\]
Each row of \(A_i\), viewed as an ambient tangent vector to \(S^3\), is the gradient on that sphere of a scalar. Indeed it is the gradient of the same linear combination of \(D_{i,a}f\) and \(D_{i,1}^2 f\), with \(n\)-independent coefficients.

Complete the rows in (99) at \(i\) and the columns at \(j\) by these additional derivatives. Derivatives on the other endpoint's \(K\) vanish. Derivatives on the other endpoint's \(M\) are errors by commuting the \(k\) derivative to the outside of \(M_{ij}\). This works also when both additions are used, by differentiating the error identities. Now multiply by \(B_i^\top,B_j\), respectively. They commute with \(D_{k,c}\). Using \(M_{kj}=M_{jk}^\top\), the resulting equations are simply
\[
               D_{k,c}(A_i+A_j^\top)\equiv0,\qquad i\ne j .        \tag{100}
\]
There has been no inversion at a small face real part.

Compare two equations with a common third neighbor. All \(D_{k,c}(A_i-A_{i'})\equiv0\). Since \((A_i-A_{i'})n=0\), differentiating gives \((A_i-A_{i'})D_{k,c}n\equiv0\). The frame columns and \(n\) form an orthonormal basis, so \(A_i\equiv A_{i'}\). Denote a common representative by \(A\). The symmetric matrix \(S_0=A+A^\top\) now satisfies \(D_{k,c}S_0\equiv0\) and \(n^\top S_0 n=0\). One differentiation of the latter gives zero mixed normal-tangent entries modulo the errors, hence \(S_0 n\equiv0\); differentiating that gives \(S_0 E\equiv0\). Thus \(A\) is skew modulo errors.

Finally let \(F_B\) be the four scalar row potentials of a chosen \(A_i\). The one-form \(\sum_B n_B d_n F_B\) vanishes modulo errors because \(n^\top A_i\equiv0\). Its exterior derivative is \(\sum_B d n_B\wedge d_n F_B\). On two tangent vectors \(x,y\) this says \(x^\top(A_i-A_i^\top)y\equiv0\), by exactness of each row. Use the frame for \(x,y\). Both normal components already vanish and \(A_i\) is skew, so \(A_i\equiv0\). Consequently \(M_{ik}\equiv0\) on every pair of opposite parallel sides of a face.

**Use the gauge constraint last.** If \(h\) is perpendicular to \(k\) on a common square, act at the endpoint of \(h\) away from \(k\). The infinitesimal gauge rotation kills each entry of \(u_k=D_k f\) by invariance of \(f\) and disjointness from \(k\). Of the other incident links there, the only one adjacent to \(k\) is the opposite parallel side just treated. Every remaining link has distance two from \(k\). Indeed each shares a face with \(h\) or with that opposite side, by choosing the incident direction perpendicular to its own. The no-wrap geometry follows from the period assumption. Thus \(D_h u_k\equiv0\) as well. At a vertex the three gauge generators use left or right multiplication on every incident link with the appropriate sign, an orthogonal change of frame for the three entries. Apply the gauge identity to \(f\) at the **tail of \(k\)**, then differentiate by \(D_{k,c}\). All derivatives of the other-link terms are now errors and the coefficient on \(k\) is constant in the left multiplication frame. Therefore \(D_{k,c}u_{k,a}\equiv0\) for all \(a,c\). The within-link bracket \([D_{k,a},D_{k,b}]=-2D_{k,c}\) in cyclic order gives \(u_{k,c}\equiv0\). This step would leave constant gradients on a flat abelian link.

**Quantitative passage.** We have expressed every \(u_{k,c}\) by absolutely bounded words on the stated inputs. All displacements, overlaps, orders and differentiations of coefficients are bounded absolutely. Pair against \(u=df\) on the scalar band \(L\le1\), so \(u\) belongs to the form band. Use (12) on the adjoint words, also with two further full derivatives. The \(D_{i,a}D_{j,b}Lf\) terms cost \(C\beta^C\|df\|\|Lf\|\): keep the innermost derivative, collect tests by its index and use (8) on this one test field. For the \(M_{ij}\) terms move the two derivatives onto their individual tests. Each resulting scalar has mean zero conditional on all links except \(i\), and also except \(j\), because the adjoints on these two links commute and each adjoint has that property in its own variable. Thus they pair with \(\partial_i^0\partial_j^0 f\). Each pair occurs boundedly often. This costs \(C\beta^C\|df\|\sqrt{\mathcal I_2(f)}\) by Cauchy–Schwarz. All statements in the word calculation used derivatives of identities, so no evaluation on a measure-zero set is being estimated by an integral. Divide by \(\|df\|\) when nonzero and square. The projection onto the scalar band preserves gauge invariance. For the part above the band use the upper bound in (97) and \(\|df_{>1}\|\le\|Lf\|\), and apply the triangle inequality in the array of mixed changes. This proves (97).

### 13.15 Sparse pairs, no double counting, and a local version

**PROVED.** In (97) we can require that at least one member of every tested pair is a **time link**, and use only pairs in a sparse set. Moreover we can remove multiple counting of simultaneous signals. These two restrictions are useful together.

Given output set \(I\), start with the centers on the time grid of §4.1 within \(C_5(\ell+1)\) steps of \(I\). Keep the pairs at distance exactly two having a time member and lying within a fixed number (say six) of steps of a common such center. Enlarge the absolute \(C_5\) as needed. This uses at most \(CV/\ell^3\) pairs even for the full lattice. Color these pairs with an absolute constant \(b_0\) of colors so that in each color **all endpoints** are distinct and share no plaquette. This is possible by greedy coloring since a link has bounded degree, hence bounded second neighborhoods, and each pair conflicts with only boundedly many others. For a pair \(p=(i,j)\) put \(Q_p=\partial_i^0\partial_j^0\), and for one color \(c\) set
\[
     P_c=I-\prod_{p\in c}(I-Q_p),\qquad
     W_2 f=b_0^{-1/2}(P_c f)_c,\qquad
     \mathcal J_2(f)=\|W_2 f\|^2 .
\]
The endpoints conditionally have a product of their true one-link laws, so the factors commute and \(P_c\) is an orthogonal projection. In the orthogonal subset expansion now on the **full links** of that color it keeps each component containing at least one complete pair just once. In particular
\(\mathcal J_2(f)\le\min(\|f\|^2,\mathcal I_2(f))\).
It also has the following four-configuration upper bound: simultaneously redraw all the first endpoints and, independently conditional on the retained links, all the second endpoints. One quarter the mean square of the joint change less both single changes keeps every subset involving at least one endpoint on each side. That includes every complete pair, so this upper bound on \(\mathcal J_2\) after averaging colors gives another valid measurement, though it may count unrelated changes.

For gauge-invariant \(f\), if \(h\) differs from \(Lf\) only by a function of the variables outside a \(C_6(\ell+1)\)-neighborhood of \(I\), then in the ordinary law
\[
            \|1_I df\|^2\le K_2(\|h\|^2+\mathcal J_2(f)),\qquad
            K_2\le (C\beta(\ell+1))^{C(\ell+1)^3}.                \tag{101}
\]
For \(I\) the whole lattice take \(h=Lf\). In particular one may take \(\ell=1\) at polynomial cost in \(\beta\).

To prove this, use (98)–(100) only with \(k\) a time center. All error pairs contain one of the parallel \(i,j,k\), hence a time member. This remains true in the last gauge argument, where the errors are mixed with \(k\). The same is true for the inputs on \(Lf\), whose innermost derivative therefore kills the exterior term. No pivot denominator occurs. To recover the three entries at each center in a fixed \(W^{-s}\) norm, test all words there as in (67), using (65) with sufficiently large fixed \(s\). For the pair errors in the scalar proof of (97), sum the doubly adjointed tests in each color **before** pairing. Each lies in the range of \(Q_p\), hence of \(P_c\). The sum has norm at most \(C\beta^C\) times the original array test norm. Indeed move just one derivative first, taking also one further full derivative on the resulting test. This costs at most a fixed power by (65), bounded local derivatives of the adjoint drift, and the bound on multiplicity per remaining link. Collect the tests by that remaining index, and take a single divergence using (8). Thus the scalar charge for each color is only \(\|P_c f\|\). The \(Lf\) errors collect as in §13.14 with \(h\) instead. This proves (71)'s weak conclusion on the chosen time centers with \(\|h\|^2+\mathcal J_2(f)\) on the right. Apply §13.6 using only interior errors as in (79) to get (101). For non-smooth data in its Poisson use, approximate the load and its exterior component by smooth functions and gauge average. Projection onto the invariant sector is a contraction preserving supports because the gauge action operates separately on each link.

In the original-law (77)–(84) one may now substitute \(W_2,\mathcal J_2,K_2\) for \(W,\mathcal D_B,K_{\rm loc}\), for invariant marks and invariant tests. In (79) take \(f=L^{-1}U\); the spatial cutoff arguments need the observation only on this exact form. For the Hilbert representation work on the invariant subspace. The conditional averages and the projections onto the specified link sets commute with gauge transformations, so equality of two invariant predictions there is equality against all tests by gauge averaging. In particular (83) gives an approximation to the moving spatial forecast by an actual scalar whose **entire forcing is doubly centered**. More explicitly, expand \(P_c=\sum_{p\in c}Q_p\prod_{p'<p}(I-Q_{p'})\) in any order of the color. The summands are orthogonal projections. Thus \(Lq=b_0^{-1/2}\sum_p z'_p\) with
\[
 E_i^{\rm link}z'_p=E_j^{\rm link}z'_p=0\quad(p=\{i,j\}),\qquad
       \sum_p\|z'_p\|^2\le C\beta K_2\mathcal E .                 \tag{102}
\]
This is separate from the fixed-action construction. It imposes zero conditional mean at either of two noninteracting links.

### 13.16 Nonlinear response at late times, including a frozen-neighborhood test

**PROVED.** On the ordinary field take the full sparse grid in (101). For \(h_t\) of an invariant mark,
\[
 \begin{split}
   \|h_T\|^2&\le 2K_2\int_T^\infty \mathcal J_2(h_t)\,dt
                         +K_2\|dh_T\|^2,\\
   \int_T^\infty\mathcal J_2(h_t)\,dt&\le C N_G^2 .
 \end{split}                                                       \tag{103}
\]
Use the scalar differentiation in (39) and the first inequality of (97). The same holds on every interval \([T,T']\) with the two endpoint differences. In particular this forces a nonlinear contribution at arbitrarily slow rates if a prediction survives. To quantify which part can support it, fix the order within each color. For \(p\) put
\[
 B_p=Q_p \prod_{\substack{p'<p\ {\rm in\ the\ color}\\
                    {\rm dist}(p,p')\le\rho}}(I-Q_{p'}).
\]
Distance between pairs is the least distance of their endpoints. Let \(F_p\) consist of all links at distance greater than \(\rho+3\) from \(p\), together with both endpoints of every pair of that color at distance greater than \(\rho\). The diameter of a pair is two. Thus no moved link of \(B_p\) belongs to or shares a face with \(F_p\). Let \(\Pi_p\) denote the conditional rate projection of §13.12 on \(F_p\) and set \(\mathscr W_2 f=b_0^{-1/2}(\Pi_p B_p f)_p\). Then
\[
 \begin{split}
 \|\mathscr W_2 f\|^2&\le(1+C\tau)\|f\|^2,\\
 \mathcal J_2(f)&\le\|\mathscr W_2 f\|^2+
    b_0^{-1}\sum_p\|(I-\Pi_p)B_p f\|^2,\\
 \int_T^\infty \sum_p\|(I-\Pi_p)B_p h_t\|^2dt
       &\le C\tau^{-1}(T^{-1}+\beta/\rho^2)N_G^2.                 \tag{104}
 \end{split}
\]
For the first bound repeat (88) on the orthogonal subset expansion in full links. The contributing pairs must be complete in the subset and mutually further apart than \(\rho\). Each other contributing pair supplies at least one distinct active link in \(F_p\). Use the full one-link bound of (97) there. For the second bound the first complete pair is always counted. For the last, differentiate only on \(F_p\), use the contraction of all other factors and the single-link bound at one endpoint of \(p\), then (85) and bounded endpoint multiplicity. This proves the assertions, including the norm bound needed when the sources are summed.

For example let \(m>0,\ f\) an invariant scalar in \(0\le L\le m\). If
\[
              C K_2\big[m+\tau^{-1}(m+\beta/\rho^2)\big]\le1/2
\]
with a sufficiently large absolute \(C\), then
\[
           \|\mathscr W_2 f\|^2\ \ge\ \|df\|^2/(2K_2).           \tag{105}
\]
Indeed the unintegrated error from the last proof is at most \(C\tau^{-1}(\|Lf\|^2+\beta\rho^{-2}\|df\|^2)\). Use (101). At \(m=R^{-2+\epsilon/4}\) and the parameters of (89), with \(\ell\asymp(\log R)^{1/4}\), the hypothesis holds eventually. Equations (40), (103) and (104) with that \(T\) give the integrated version: a normalized distant invariant mark with order-one prediction must retain at least \(c/K_2\) in \(\int_T^\infty\|\mathscr W_2 h_t\|^2dt\). The cost can be taken on the slow exterior by (104), while (92) excludes many mutually distant active changes. There is still no lower bound here on the rate \(m\) itself.

### 13.17 Two separate changes at **exactly fixed action**

**PROVED on paper.** We can impose both restrictions at once. Use the ordinary Wilson law, \(\beta\ge1\), all periods sufficiently large by an absolute constant. For two links sharing no face, their individual direction redraws of §4 commute. Let
\[
   \mathcal A_2(f)=
     \sum_{\{i,j\}:\ 2\le {\rm dist}(i,j)\le R_0}
                    \|(I-E_i)(I-E_j)f\|^2 ,                       \tag{106}
\]
where \(E_i\) means the fixed-angle average in §11, and \(R_0\) is a sufficiently large **absolute** integer. This time either link can be spatial. Both staple angles are kept. The four configurations in the difference have identical total action. Then for invariant \(f\)
\[
 \boxed{\quad
       \mathcal A_2(f)\le C\|df\|^2,\qquad
       \|df\|^2\le C\beta^C\big(\mathcal A_2(f)+\|Lf\|^2\big).
 \quad}                                                          \tag{107}
\]
Each term in (106) is again one quarter the expected square of the four-term difference. It vanishes for any sum of separate responses at the two directions conditional on all retained data. The first inequality uses the one-sphere bound and bounded pair degree. A separate argument is needed for the second. In particular one cannot majorize full two-link losses by angular losses on a conditional product with arbitrary radial dependence.

Here is the differential calculation. Letters \(i,j,k\) below are links. Use \(g=dS,\ V_2=|g|^2,\ \kappa=12\) as in (51). At a single link write \(Y_i\) for any of the fields \(g_{i,a}D_{i,b}-g_{i,b}D_{i,a}\) and set
\[
            Z_i=g_{i,1}^{-1}D_{i,1},\qquad R_i=Z_i-Z_i^2 .
\]
In §§13.17–18 \(R_i\) is a radial differential operator, not the fiber inverse of (60). Thus \(Z_i S=1\). Say two links are separated here if they are distinct and share no face, and say they are distant if their graph distance is at least ten. The proof uses only bounded configurations of links, as specified below. Work off the polynomial exceptions, modulo bounded differential words on
\[
        Y_iY_j f\quad (i,j\ {\rm separated}),\qquad
        D_{i,a}Lf .                                               \tag{108}
\]
Both operators in a separated product commute, because their coefficients involve no differentiated link of the other. We will also need that a commutator \([Y_i,L]\) or \([Z_i,L]\) or \([R_i,L]\) commutes with \(Y_j,Z_j,R_j\) for distant \(j\). This follows by expanding the commutator: only links within one step can be differentiated by the commutator and its coefficients use at most two steps. The undifferentiated \(Lf\) is never used as a repeated source.

**Radial rule.** If \(H\) obeys \(Y_l H\equiv0\) on a connected set of links, then there are common coefficients \(c,c',\ldots\) such that \(D_lH\equiv c g_l,\ D_l c\equiv c' g_l,\ldots\) on the set. This is the pivot and adjacent two-plane curl calculation of §11.1. It works for every adjacent pair, since a four-link face is a real bilinear pairing through an orthogonal map in any two of its variables, allowing inverses. The within-link bracket cancels in the curl. Equivalently \(Z_l H\equiv c,\ Z_l c\equiv c'\) at every site of the set. Primes in this calculation denote these common radial derivatives. At any \(j\) with all its neighbors in the set the full-component rule of (53) is
\[
 D_j L H\equiv (L c+\kappa c)g_j+(c-c')D_j V_2 .
                                                                    \tag{109}
\]
Indeed \(\sum_b g_b D_b g_{j,a}=D_{j,a} V_2/2\), and only neighboring entries are needed. Hence
\[
 Y_j L H\equiv(c-c')Y_j V_2,\qquad
 [Z_j,L]H\equiv\kappa Z_j H+(R_j H) Z_j V_2 .                       \tag{110}
\]

**Apply the rule twice.** For a fixed \(i\) and choice \(Y_i\), the function \(F_i=Y_i f\) is radial on the separated sites. Write \(c_i=Z_j F_i,\ b_i=c_i-Z_j c_i\) there, common for the separated \(j\)'s used. For distant \(i,j\) we have
\[
  0\equiv Y_jY_i L f
    \equiv Y_j L F_i+[Y_i,L]F_j
    \equiv b_i\,Y_j V_2+b_j\,Y_i V_2 .                             \tag{111}
\]
For the last equality \(Y_i F_j\equiv0\). Choose two other sites mutually distant and distant from \(i\), with choices of angular fields giving nonzero \(Y V_2\). The three pair equations give \(b_i\equiv0\): for the chosen fields divide by the two factors in each pair and the three resulting ratios are negatives of one another. For an arbitrary choice at \(i\) use the equation against one chosen nonzero factor. This gives
\[
         D_j c_i\equiv c_i g_j,\qquad
         Y_i R_j f\equiv0 \quad(i,j\ {\rm separated}).            \tag{112}
\]
For the second equality use \(R_j F_i\equiv b_i\) and commutation. In particular \(R_j f\) itself obeys the radial rule on the sites separated from \(j\).

For distant \(i,j\) apply \(Z_j\) to \(Y_i L f\equiv0\). By (109) on \(F_i\), (112), and commutation,
\[
        0\equiv Lc_i+\kappa c_i+[Y_i,L]Z_j f .
\]
Apply \(Z_j\) once more and subtract the previous equation. Since (109) on \(c_i\) gives \(Z_j L c_i\equiv Lc_i+\kappa c_i\), the result is
\[
       \kappa c_i\equiv [Y_i,L]R_j f
                \equiv (R_i R_j f)\,Y_i V_2 .                    \tag{113}
\]
The last use of (110) is legitimate by (112). There is still a possible common term, which would not be eliminated by dividing (111) again.

**A third site kills that term.** Write \(D=R_iR_j f,\ s_i=Z_i R_j f,\ s_j=Z_j R_i f\). These two \(s\)'s are scalar functions, unrelated to report times. For positions separated from \(i\) the first equality of (112) and (113) show
\[
                      D_l D\equiv g_l D
\]
whenever \(l\) is sufficiently far from \(i\) that it does not differentiate \(Y_i V_2\); take a choice at \(i\) with that factor nonzero. Here \(D_l D\) denotes the three derivatives of the scalar called \(D\). Use (113) with \(i,j\) interchanged to obtain the same identity near \(i\). In particular \(Z_iD\equiv Z_jD\equiv D\), and (109) is available on \(D\) about a third mutually distant site \(k\).

For \(H\) radial near \(i\) use \([R_i,L]=[Z_i,L]-Z_i[Z_i,L]-[Z_i,L]Z_i\) and (110) on \(H,Z_iH\). Thus
\[
 [R_i,L]H\equiv
 \kappa(Z_i-2Z_i^2)H+
 (R_iH-2Z_iR_i H) Z_i V_2-(R_i H)Z_i^2 V_2 .
\]
Use \(H=R_j f\) and the other order. Since the two commutators have separated supports,
\[
 \begin{split}
 0\equiv R_iR_j L f\equiv
 LD+\kappa(4D-s_i-s_j)
       -D\big((Z_i+Z_i^2)V_2+(Z_j+Z_j^2)V_2\big).                \tag{114}
 \end{split}
\]
Apply \(Z_k-I\). The final term vanishes. The first term gives \(\kappa D\) by (109). By the common radial rule on \(R_j f\), \(Z_k s_i\equiv Z_i s_i\equiv s_i-D\), and likewise \(Z_k s_j\equiv s_j-D\). So the middle term gives \(2\kappa D\). This proves \(3\kappa D\equiv0\), hence by (113) \(c_i\equiv0\). All separated first derivatives \(D_j Y_i f\) have now been recovered. It mattered that the radial rule holds on connected sets reaching the third site.

**Return to full mixed entries.** For separated \(i,j\), \(Y_i D_{j,b} f=D_{j,b}Y_i f\equiv0\). The same holds interchanging the two links. Consequently
\[
                  M_{ij}\equiv a\,g_i g_j^\top .                  \tag{115}
\]
The scalar is \(a=Z_i Z_j f\), common under moving either link along a path separated from the other: use the radial rule on \(Z_j f\) and on \(Z_i f\). Using a spare distant site this relates any required pair to the same distant reference pair. It also gives \(D_l a\equiv a' g_l\) with common \(a'\) on the needed neighborhoods. Explicitly, represent \(a=Z_i Z_j f\) with one endpoint \(j\) distant from the sites where derivatives are to be taken, and use the second common derivative of \(Z_j f\) along the connected set separated from \(j\). Different representatives give the same derivative by differentiating their congruence.

For two distant sites \(i,j\), expand \(D_{i,p}D_{j,q} Lf\) as in (98) before discarding the \(L M_{ij}\) term. All pairs in the expansion are separated, including after a one-step replacement. Substitution of (115), (51) and the product rule gives, in matrix form,
\[
 0\equiv (La+2\kappa a)g_i g_j^\top
    +(a-a')\big((D_i V_2) g_j^\top+g_i(D_j V_2)^\top\big).         \tag{116}
\]
Indeed \(g_i,g_j\) have disjoint derivative supports. Each endpoint supplies one half-derivative of \(V_2\) from \(L g\) and one from its commutator term, while differentiating \(a\) in the product subtracts \(a'D V_2\). Contract at \(i\) with an angular field and use a pivot at \(j\). This gives \(a'\equiv a\) and then \(La+2\kappa a\equiv0\). Applying \(Z_i\) and subtracting, (109) gives \(\kappa a\equiv0\). Thus all the mixed entries needed by (98)–(100) at distance two have indeed been obtained from (108).

### 13.18 Geometry, divisions and the bounded measurement in (107)

**PROVED.** We specify why only a fixed finite stencil of (108) was used. On the infinite four-dimensional lattice the link graph after excluding one link \(i\) and its plaquette neighbors is connected. To see this, place \(i\) along axis 0 at the origin. The excluded links are \(i\), its six parallel transverse neighbors, and all transverse edges at its endpoints. For any remaining link in direction \(\mu\) choose a transverse coordinate different from \(\mu,0\) and translate the link in that coordinate away from zero, one step at a time. For a link parallel to \(i\), increase the absolute transverse coordinate. If the time base is zero the original transverse displacement already has \(\ell^1\) norm at least two, and this remains true. For a transverse link the chosen coordinate does not change along the link, and once nonzero excludes all contact with the endpoints of \(i\). Thus these parallel translates stay admissible. Outside a sufficiently large cube the escaping rays can be joined by admissible paths: go to a larger cube with a spare coordinate held outside the inner one, change direction at a common vertex and move along its faces. To implement a base-site step along the link's own direction, change direction to a perpendicular one at the same base, translate, and change back. Taking a margin of two lattice spacings keeps all the moves outside the excluded region. This proves connectivity. In particular it includes the collinear continuation of \(i\), which need not lie on a face with \(i\).

For a single output in §13.14 start with its finite set of required distance-two pairs. For each, to compare with a distant pair in (115), move one endpoint to a spare distant link, the other to a new reference, and the spare to a second reference. Choose them off all the indicated bounded neighborhoods. Each move uses the preceding connectivity with the other link fixed. For derivatives of \(a\) at the reference pair and its neighbors, use yet another distant link as stationary endpoint, connecting the finitely many required sites away from it. These are finite uses of the conclusion \(D_jY_i f\equiv0\) for separated links. For each needed \(i\), prove that conclusion with the two distant sites of (113)–(114) and the paths for \(F_i\) reaching all the required \(j\)'s. The uses there of radiality of \(R_j f\) or \(R_i f\) along a finite path only require (112) at the links of the path. To obtain (112) at any specified link use (111) for a triple of distant sites, and connect the finitely many neighbors and evaluation sites for the radial rule on each \(F_l\). This last operation uses (108) directly. There is no recursive call to (113). The number of levels of this construction is fixed. Choose one such finite witness in each of the four output directions at the origin. Take \(R_0\) larger than the diameters of their unions including the action neighborhoods, then require all periods large enough for injective copies with a spare collar. This existence convention, even if highly inefficient, gives absolute constants. Translation gives bounded multiplicities for every input. It does not require a connectivity estimate growing with the torus.

The denominators are the pivots, the two-plane readings of §11.1 and the selected \(Y_i V_2\)'s. A suitable choice for the last exists at each link by (54): if every pivot-free angular derivative vanished identically, the same would hold for the rotation there on the open set of regular angles, contradicting its third-plus-first derivative test. Equivalently that rotation is tangent to the level of the face sum, spanned by the angular fields on this open set. All these quantities, with powers of \(\beta\) removed, are polynomials of absolutely bounded degree in a bounded number of links. They are nonzero as functions of the full local product. The pivot and rank tests follow from §11.1 by permuting axes. A finite product is nonzero by analyticity. The sublevel calculation (57) applies to the **whole finite set of variables entering the product**, with no external variables needed in the polynomial. We do not claim a uniform sublevel bound with all spatial links fixed in this argument.

Use the resulting word identities for \(u_k\) from (98)–(100) and (108)–(116) on the scalar band \(L\le1\). Pair with the same component of \(df\), cut off away from the zeros as in §11.2. On the cutoff all derivatives through the fixed required order cost a power of \(C\beta/\eta\) for a removed squared fraction \(\eta\). To see that the discarded fraction can be taken as small as claimed even for overlapping stencils, conjugate to local Haar on each finite product. The derivative of the square root costs \(C\beta\) on an absolutely bounded set of indices. The sum of the test derivative squares costs at most \(C\beta^C\|df\|^2\) by (7). Apply (57) and the same finite harmonic cutoff to get a squared loss bounded by \(C(N^C t^\gamma+\beta^C/N^2)\|df\|^2\) with cutoff threshold \(t\). Choose \(N\) then \(t^{-1}\) polynomially large. The letter \(L\) in each adjoint word uses (12), with the fixed smooth cutoff multipliers handled by Leibniz just as in (56). Each scalar error \(D_{i,a} Lf\) uses a collected divergence. For \(Y_iY_j f\) move both operators to the tests. The two adjoints commute since the links share no face; their coefficients and divergences at one link are independent of the other. Each test has mean zero over either direction because each field is tangent to the retained angle. Thus it pairs with precisely the double difference of (106). Bounded multiplicity gives the claimed inequality on the band by absorption. Projecting off the high band as in (97) proves (107) for general invariant \(f\).

The argument in fact proves the simultaneous projection version. Color the new pairs as in §13.15, with a possibly larger **absolute** color count. In (101)'s definition of \(W_2\) replace \(Q_p\) by \((I-E_i)(I-E_j)\), now using full knowledge of the exterior and fixed angles. Denote the resulting map by \(W_{\rm ang}\) and its squared norm by \(\mathcal J_{\rm ang}\). The sum of the adjointed tests in a color has norm bounded by \(C\beta^C\|df\|\) in the band calculation: move one tangential derivative with its adjoint, retain one full derivative of that test, and collect at the remaining derivative into a single divergence as in §13.15. The sum lies in the range of the corresponding \(P_c\). This proves
\[
  \mathcal J_{\rm ang}(f)\le \min(\|f\|^2,C\|df\|^2),\qquad
  \|df\|^2\le K_{\rm ang}\big(\mathcal J_{\rm ang}(f)+\|Lf\|^2\big),
                   \qquad K_{\rm ang}\le C\beta^C .              \tag{117}
\]
Here and for the lower bounds below the scalar is gauge invariant. These constants account for the entire fixed stencil. No numerical value for its size is asserted.

### 13.19 Applying the two-angle estimate to the actual remote mark

**PROVED.** With invariant \(G\) the full heat evolution, the scalar Poisson solution and the resolvent of \(L\) are invariant. This follows from uniqueness and the isometric gauge action on the probability. Thus (103) and its interval versions hold with \(\mathcal J_{\rm ang},K_{\rm ang}\). The upper bound on the late loss uses (117) and the integral of the gradient energy, so has no inverse moment. The frozen-neighborhood version of (104) holds as well: use the new \(Q_p\), the corresponding order and \(F_p\) with \(\rho+R_0+1\) in place of \(\rho+3\). The proof needs only commutation at nonincident links, the conditional sphere Poincaré inequality, bounded endpoint multiplicity and that every counted subset contains the complete pair. Take \(\rho\ge 2R_0+10\). Write \(\mathscr W_{\rm ang}\) for this version of the map. For example
\[
 \int_T^\infty
       \left(\mathcal J_{\rm ang}(h_t)-\|\mathscr W_{\rm ang}h_t\|^2\right)_+
        dt\le C\tau^{-1}(T^{-1}+\beta/\rho^2) N_G^2 .             \tag{118}
\]
Using the parameters of (89), if \(N_G=1\) and the squared prediction from \(X\) at distance \(R\) is at least a fixed positive constant, then
\[
             \int_T^\infty\|\mathscr W_{\rm ang}h_t\|^2 dt
                          \ \ge\ c/\beta^C                        \tag{119}
\]
for all sufficiently large \(R\). In fact the first part of the proof of (40) with \(m=R^{-2+\epsilon/8}\) gives \(\|h_T\|\) bounded below. Use \(\|dh_T\|^2\le 1/(2eT)\) in (103) and subtract (118). Every retained reading involves **two** mixed directions, all four fields have exactly the same action, and the measurement takes place after arbitrarily long interacting evolution. The exterior filter need not preserve the four individual field values, since it acts on the resulting difference. The elementary unfiltered bound also gives for every invariant unit eigenfunction of sufficiently small rate
\[
              \mathcal J_{\rm ang}(f)\ge\lambda/(2K_{\rm ang})
                 \qquad (0<\lambda\le1/(2K_{\rm ang})).            \tag{120}
\]
Thus (119) is not explained by a lower time cutoff on the rates.

One can also repeat the full-grid proof of (82)–(84) with \(h=U\), replacing \(K_*,\mathcal D\) by \(K_{\rm ang},\mathcal J_{\rm ang}\) on \(L^{-1}U\) by (117). The result is (83) **without** the exterior projection equality, at mean-square error \(C\beta K_{\rm ang}\mathcal E\), with \(Lq=W_{\rm ang}^*z\). Now each summand of (102) is centered over *either* single direction even at fixed action. This last claim needs only the scalar estimate, not a local all-forms version of (117).

### 13.20 A test with rotating photon colors, even allowing every link

**PROVED.** It would be too easy to pass the new test just by choosing a wave with no time polarization if only temporal readings were allowed. We test (107)–(120) with **all orientations** and a genuine two-sphere redraw. Take three independent copies of real noncompact Maxwell on the periodic \(n^4\) lattice. Use the positive regulator
\[
       \frac{\beta}{2}\big(\|d_{\rm lat}A\|^2+\mu^2\|A\|^2\big),
                         \qquad 0<\mu\le n^{-2}.
\]
This keeps the ambient link conditionals well defined. The nonconstant transverse observables below have their Maxwell limit as \(\mu\downarrow0\) by the explicit precision on that subspace. The action is the sum over the colors. At one link, given the rest, the law is a three-dimensional Gaussian with covariance \(\sigma^2 I,\ \sigma^2=1/(\beta(6+\mu^2))\). Fix the radius about its conditional mean and redraw the direction on the two-sphere. This preserves the action exactly, and separated links have independent product conditionals with mutually unchanged centers. Every mixed angular squared change is bounded by the corresponding **full** mixed change, by nesting the conditional projections on that product. The mass term used only for the calculation does not create additional off-diagonal couplings.

Take the three color versions of \(Z_t\) from §9.1 and use the mark
\[
      G_t=\frac{\sum_{c=1}^3(Z_{t,c}^2-V)}{\sqrt6 V},\qquad
 V=E Z_{t,c}^2,\qquad
 M=\Delta_{\rm time}+(\omega_n^2+\mu^2)I .
\]
It is centered of norm one, invariant under global color rotation, and built from gauge-invariant curls. The normalized covariance at lag \(n/4\) has the positive limit in §9.1, by replacing \(\omega_n^2\) by \(\omega_n^2+\mu^2\) there. In particular the clean prediction variance stays bounded below. We have \(V\ge 1/(\beta n(\omega_n^2+\mu^2))\ge c n/\beta\) from the zero time frequency. In the field heat \(h_t\) of \(G_0\), the linear test vector in each square becomes
\(v_e(t)=\phi_x(e^{-\beta t M}e_0)_s\) on links of polarization 2 with spatial site \(x\) and time \(s\), zero otherwise. Here \(\phi\) is the unit spatial wave with \(\|\phi\|_\infty\le\sqrt2 n^{-3/2}\). Only the centering constant changes in addition to this replacement, as follows by applying the Gaussian generator to the centered square.

For separated links \(i,j\), the full mixed projection is precisely
\[
       \frac{2 v_i(t)v_j(t)}{\sqrt6 V}\,
            (A_i-E_i^{\rm link}A_i)\cdot(A_j-E_j^{\rm link}A_j) .
\]
Its squared norm is \(2\sigma^4 v_i(t)^2v_j(t)^2/V^2\). The sum on all the tested pairs costs at most \(C_{R_0}\max_i v_i(t)^2\sum_j v_j(t)^2\) times \(\sigma^4/V^2\), by bounded pair degree. The two vector bounds follow from \(\|e^{-\beta t M} e_0\|\le e^{-c\beta t/n^2}\). Consequently
\[
       \int_0^\infty\mathcal A_2(h_t)\,dt
           \le C_{R_0} n^{-5}\int_0^\infty e^{-c\beta t/n^2}dt
           \le \frac{C_{R_0}}{\beta n^3}.                         \tag{121}
\]
This also bounds the left of (119) because the additional projections in a given \(B_p\) and the final rate projection are contractions on each tested difference. Thus light fails the lower bound by a power even if the entire diffusion time axis and every orientation are offered. No angular projection on a gauge-fixed nonproduct fiber is assumed. The estimate is uniform down to vanishing positive regulator.

For a direct test of (107), use the same mark on the normalized **constant** time wave, as at the end of §9.1. Then \(V=1/(\beta(\omega_n^2+\mu^2))\), \(\lambda=2\beta(\omega_n^2+\mu^2)\), and \(\max_i v_i^2\le2n^{-4}\) initially. The calculation gives \(\mathcal A_2(f)\le C_{R_0}n^{-8}\), even for full redraws. Thus \(C\beta^C(\mathcal A_2(f)+\lambda^2)=o(\lambda)\) for every fixed power at logarithmic \(\beta\). In particular the first-order change required in (120) cannot be manufactured from a diffuse quadratic wave. The same test works for (97).

**ARGUED, scope of the controls.** The marginal shell factorization needs the exact conditional independence across the two ends, which is lost in the hidden-sign control of item 82. The two-step relation (98) and its completion use the weight of each individual face. A removed face in the thin-grid control leaves zero columns where the orthonormal frame was used. In (111)–(114) one needs a common nonzero eigenvalue and a locally varying squared drift. The pair-of-stresses ambiguity of item 83 gives none of these inputs. These checks identify where the mechanisms differ. They do not establish that every inequality here fails in every modified model. In particular (85) and (92) are useful upper bounds even for quadratic models. The separation from light uses the **lower** bounds.

### 13.21 Growing a whole box from one star and localizing the two-angle bound

**PROVED.** For invariant scalars there is an additional propagation rule. Besides the two-input square rule (3)–(6), use the site identity
\[
             \sum_{e\ {\rm incident\ at}\ x} O_{x,e} u_e=0 ,
                            \qquad u=df .                          \tag{122}
\]
Here each \(O_{x,e}\) is either the identity or the signed adjoint change to an incoming frame. This is just differentiation of the vertex gauge rotation in three axes. All matrices are orthogonal with bounded-degree entries. Thus if seven incident links are known, the eighth is a word of order zero in them. This rule is for the actual invariant gradient. It is not a claim about arbitrary forms in (2).

Start from the eight links at an origin. Squares first fill the cube \([-1,1]^4\) in every orthant. At the center of each three-dimensional face of a filled cube \([-j,j]^4,\ j\ge1\), seven incident links are in the cube. Recover the last outward one by (122). All eight half axes of the next cube are now known. To keep the depth linear rather than quadratic in the side, use (122) **simultaneously with** the square rule in the following induction. All links in an orthant with starting point \(x\) measured away from the origin and pointing further outward are known at depth at most \(\sum_\mu |x_\mu|\), up to an absolute initial constant. For an off-axis start, use the two links with start one step nearer in a different nonzero coordinate, as in §4.1. For an axis start at distance \(j\), the inward incident axis link starts at distance \(j-1\). The six transverse links start at the axis site, but each is obtained by a square using the axis link from \(j-1\) and the corresponding transverse link at \(j-1\). Hence one can first do the off-axis and transverse additions at each sum, then the outward axis additions by (122). More precisely a bound of \(2\sum |x_\mu|+1\) suffices, since transverse additions at positive sum \(s\) use only starts of sum \(s-1\), and the remaining axis additions cost one further round. This proves linear depth. The induction in a translated chart on the covering lattice projects to the torus: each identity is on an actual single face or vertex with distinct links, even if several names have the same projection. An output displacement of size \(l\) needs only \(C(l+1)\) rounds and that much neighborhood. The expanding-axis rule would fail if the site identity had a nonzero matter charge.

**Use to handle the exceptional factors locally.** At a single seed star use (98)–(116) to recover its eight components (three entries per link), with the two-angle data (108) in a fixed stencil. Take a product \(p\) of all the cleared nonvanishing factors there, normalized independently of \(\beta\). Take a fixed larger cube \(J\) of links containing the star, all variables entering \(p\) and the finite stencils. It can be taken to contain the entire neighborhoods used in the construction of the seed. Assume large enough periods for this fixed enlargement. By the analytic argument of §13.18,
\[
                       \max_{U_J}|p|\ge c>0
\]
uniformly with the exterior fixed, now for the simple reason that \(p\) has no exterior argument. To apply the box argument of (68) we need weak data for **every** link of \(J\), not only the central star. Run the propagation just proved to fill \(J\) from the eight seed links. Do this as word identities with rational coefficients, then clear a common fixed power \(P=p^a\) of the denominators at the very end. No new division was used in growing the cube. The alphabet and the derivative orders are still fixed. Consequently \(P u_i\), for every \(i\) in this enlarged cube, has the weak bound of (67) with the following changes:
* The inputs \(Y_iY_j f\) use the two successive adjoints and **one** collected divergence per color as in §13.18.
* All source errors have an interior derivative first on \(Lf\), so they cost only \(\|h\|\) if \(Lf-h\) depends on the exterior alone.
* There is no curl error. All bounds apply to the sum over boundedly overlapping copies of the seed stencils, with the colors formed on their **union**.

The conditions for (68)–(71) are now exactly satisfied, with \(x\) all the variables in \(J\), \(P\) in place of the former product and \(Z\) the corresponding gradient entries. In particular each exterior neighbor still acts through a fixed finite space of polynomials in \(x\); making the fixed cube larger changes only absolute constants. The remainder argument uses only the equations on \(J\). It does not assume that \(f\) is a sum of local functions. Thus we have the weak control of every seed star, with no global norm of \(df\) on the right.

**Placement and bound.** Use centers at the corners of the product partition of §4.1, one per half-open cell. Their number is at most \(V/\ell^4\). For a desired set \(I\) of output links keep only centers within \(C_7(\ell+1)\) of \(I\). Use the union of the two-angle pair stencils about those centers, colored as in §13.18, and denote its simultaneous map by \(W_I\). It uses at most \(C V/\ell^4\) pairs, all in a \(C_8(\ell+1)\)-neighborhood of \(I\). As in (79), \(h\) may be \(Lf\) minus **any** function of the exterior beyond a sufficiently large such neighborhood. Then
\[
 \boxed{\quad
       \|1_I df\|^2\le K_{\rm pair}\big(\|h\|^2+\|W_I f\|^2\big),
       \qquad K_{\rm pair}\le(C\beta(\ell+1))^{C(\ell+1)^3}.
 \quad}                                                          \tag{123}
\]
Indeed propagate from the nearest retained star to every link needed in (72) by the linear-depth induction and finish by the inward smoothing of §13.6. The required weak order \(m\) there is \(C(\ell+1)\), since each intermediate output can use its own nearest center at distance \(O(\ell+1)\), regardless of its distance from \(I\). Choose the radius of retained centers to cover that enlargement after fixing \(m\). Multiplicities of paths and the fixed stencil sizes are absorbed exactly as in (72). In a shell put all used neighborhoods strictly in the interior. The same proof works by (74) for gauge-invariant scalars under gauge-invariant marginal laws. Interior site identities use only sites whose incident links are retained, and the local face, bracket and harmonic computations are unchanged.

**Consequences.** In (77)–(84) on invariant marks, in the original law or on the indicated exact shells, take \(W_I,K_{\rm pair}\) for the observation and its constant. In (82) use \(I=J_0^+\); in (77) use the transition set \(A\). Now we have the **exact** prediction equality together with forcing centered over each of two separate fixed-angle directions. In particular (81) holds with \(\|W_I L^{-1} F_a\|^2\) as the entire measurement. The conditional expectations in the color expansion used in (102) are now the direction averages, so for every summand even revealing all other variables and both staple angles leaves zero conditional mean when averaging either one direction. With \(\ell\asymp(\log R)^{1/4}\), the deterministic list has vanishing density, the squared error and squared source cost in (83)–(84) for \(n\asymp R\) are at most \(R^{-2+o(1)}N_G^2\), and the prediction is unchanged. The number of variables on a boundary was never used. Equations (118)–(120) also hold with the sparse full-volume placement and \(K_{\rm pair}\) in place of \(K_{\rm ang}\); the explicit lower bound in (119) is then \(c/K_{\rm pair}\). The pair degree and support radii in (104) still use only the fixed stencil. The counterestimate (121) permits even all pairs of the specified bounded range.

### 13.22 Across space as well as across the diffusion intervals

**PROVED.** The exterior spectral cut and the exact shell calculation can be used together. This gives an iteration on spatial neighborhoods with a strict factor on the error carried to the next size. The additive term in this iteration is a measured slow response. It is not known to be small.

Use first the ordinary law and fixed \(0<\tau\le1\). Write \(K=K_{\rm pair}\), choose \(\rho\ge C(\ell+R_0+1)\), \(I_{j+1}\) the \(5\rho\)-neighborhood of \(I_j\), \(j=0,\ldots,J-1\), and
\[
 A_j=\|1_{I_j}df\|^2,\qquad W_j=W_{I_j},\qquad
 \mathscr W_j=\text{the map of (118) on the pairs of } W_j .
\]
Increase the absolute constant in the lower bound for \(\rho\) to cover the margins in (123). Let \(Lf-h\) depend only on the exterior beyond the required margin of \(I_J\). Then
\[
 \begin{split}
 A_j&\le C K\big(\tau^{-1}\|h\|^2+\|\mathscr W_j f\|^2\big)
                     +\theta A_{j+1},\qquad
                  \theta=C_9\beta K/(\tau\rho^2),\\
 A_0&\le C K\left(\tau^{-1}\|h\|^2+
        \sum_{j<J}\theta^j\|\mathscr W_j f\|^2+
                                \theta^J\|W_J f\|^2\right)
                               \quad(\theta\le\tfrac12).          \tag{124}
 \end{split}
\]
To see the local upper bound behind the first line, put \(v=df\). Cut it by \(\chi\) equal to one on the \(\rho\)-neighborhood of \(I_j\), zero outside the \(3\rho\)-neighborhood, using a sine and cosine ramp as in (80). Its energy costs at most \(C(\|h\|^2+\beta A_{j+1}/\rho^2)\), since \(Hv=dLf\) and all changes are interior. Apply (85) to this cut form. For all tested endpoints in \(W_j\) the differentiated coefficient is unchanged. The additional \(\beta\rho^{-2}\|\chi v\|^2\) is already covered. This proves
\[
 \sum_{p\ {\rm at}\ j}\|(I-\Pi_p) B_p f\|^2
              \le C\tau^{-1}(\|h\|^2+\beta A_{j+1}/\rho^2)
\]
by the proof of (104). Use (123) and iterate, paying the last \(A_J\) with (123) itself. This proves (124). It holds in an exact shell as well if all these enlarged neighborhoods stay interior. In (85) applied to \(\chi v\), the new boundary Hessian blocks make no contribution since both entries there are zero. The conditional exterior diffusion in (104) must then use the true marginal including the end potentials. Its positivity and commutation with the separated interior averages still hold; no gap for that diffusion has been assumed.

**Exact prediction with a quantitative remainder in the source.** In (77) take \(I_0\) the changing pairs' endpoints and use (124) on \(f=L^{-1}U\). The proof of (80) now gives, with the same \(\Delta=\Delta_{a,b}\),
\[
 |\langle g,U\rangle|
 \le\sqrt{\Delta}\left[
 (1+C\sqrt{\beta K/\tau}/D)\|U-\mathsf P_a U\|
 +{C\sqrt{\beta K}\over D}
  \left(\sum_{j<J}\theta^j\|\mathscr W_j f\|^2+
                          \theta^J\|W_J f\|^2\right)^{1/2}\right].
\]
Use the direct sum of these weighted outputs in the Hilbert argument. When \(\sqrt{\beta K/\tau}/D\le1\), it produces an exact predictor \(q\) with
\[
 \begin{gathered}
  \mathsf P_a q=\mathsf P_a g,\qquad \|q-g\|\le C\sqrt\Delta,\qquad
  Lq=\sum_{j<J}\theta^{j/2}\mathscr W_j^* z_j+
                                \theta^{J/2}W_J^* z_J,\\
                   \sum_{j\le J}\|z_j\|^2\le C\beta K\Delta/D^2 .
                                                                    \tag{125}
 \end{gathered}
\]
This is an estimate with **no uncontrolled exterior norm** attached to the last coefficient. Indeed \(\|W_J\|\le1\), so the terminal source has norm at most \(C\theta^{J/2}\sqrt{\beta K\Delta}/D\). Each earlier source is a sum over individual pairs, centered over either direction, with each summand in the actual conditional band on \(F_p\). This follows by commuting \(\Pi_p\) with \(B_p\). The sum of the squared norms of these summands before the color normalization is bounded by \(\|z_j\|^2\) at that step. Since \(\|\mathscr W_j\|^2\le 1+C\tau\) by (88)'s pair argument, geometric Cauchy–Schwarz gives \(\|Lq\|\le C\sqrt{\beta K\Delta}/D\). Also \(\|\mathscr W_j f\|^2\le C\|df\|^2\) by contraction at one endpoint and bounded multiplicity, so testing with \(q\) gives \(\|dq\|\le C\sqrt{\beta K\Delta}/D\). These statements concern \(q\) **with** the terminal term.

For \(D\asymp R,\ \beta=O(\log R)\), take the choices of (89), \(\ell\asymp(\log R)^{1/4}\), and \(J=\lfloor cD/\rho\rfloor\) with \(c\) small. The neighborhoods remain inside the shell with room for (123). Then \(\theta=R^{-3\epsilon/4+o(1)}\) and \(J\ge c'R^{\epsilon/8}\) eventually. The terminal source norm is at most \(C\exp(-c'R^{\epsilon/8})\sqrt\Delta\). All other sources have the exterior cutoff \(R^{-2+\epsilon}\). Thus both the exact conditional prediction and a power-scale separation of the exterior rates can be had in one construction. Applying \(L^{-1}\) to the terminal source alone and declaring its forecast small would be invalid. In a scalar eigenmode with rate \(\lambda\) even a source of norm \(\lambda\) can give a unit output. Equation (125) gives a small remainder in the **source**, not in its inverse.

**Which part is bounded for the actual signal.** Equations (86), (89), (92) and (118) are upper bounds on specified portions of the unmodified late evolution itself. Equation (125) is an exact representation of the transmitted prediction with controls on its forcing, including its variance-drop dependence. It does not imply that the slow exterior contribution in (119) goes away. The latter problem survives even though (124) can be repeated across \(R^{\epsilon/8}\) spatial enlargements.

### 13.23 A gapless control that pays the nonlinear loss

**PROVED.** The new lower bound is genuinely different from the behavior of the Gaussian field with its ordinary diffusion. It still does not imply a physical gap on the strength of its size and the exact-action condition. Here is a control illustrating what a further argument must use. Keep the equilibrium law and change the field diffusion by a **local**, action-preserving conjugation. This example is separate from the two input failures in §9.3.

On the periodic even \(n^4\) lattice take a three-component real Gaussian \(\phi\) with precision \(M=\Delta_{\rm lat}+n^{-2}I\) on each component. At every even site \(x\) (even coordinate sum) append two independent uniform unit vectors \(a_x,b_x\in S^2\). They cost zero action and are mutually independent also across sites. The ordinary generator \(L_0\) is the positive Gaussian diffusion with identity mobility plus the positive sphere Laplacians. Given the odd sites, the even sites are conditionally independent isotropic Gaussians with mean \(m_x=\sigma^2\sum_{y\sim x}\phi_y\) and variance \(\sigma^2=(8+n^{-2})^{-1}\) per component. Let \(R_a=2aa^\top-I\). Use the change of variables \(T\)
\[
       \phi_x\longmapsto m_x+R_{a_x}R_{b_x}(\phi_x-m_x)
                 \quad(x\ {\rm even}),
\]
fixing all other variables. This is smooth, invertible, rotation equivariant and preserves the full action and probability by conditional orthogonality. Both directions have range one. Write \(\mathcal U g=g\circ T\), \(L'=\mathcal U L_0\mathcal U^{-1}\). The new diffusion has the same spectrum and its coefficients remain local by the chain rule. It no longer has the specified Wilson metric. Each of the two auxiliary direction redraws separately preserves the action.

Let \(Q_x=(I-E_{a_x})(I-E_{b_x})\), and \(P=I-\prod_{x\ {\rm even}}(I-Q_x)\). Then with \(E'(f)=\langle f,L'f\rangle\),
\[
         \|P f\|^2\le C E'(f),\qquad
         E'(f)\le C(\|P f\|^2+\|L'f\|^2) .                        \tag{126}
\]
The constants are independent of \(n\). Here is a calculation for the simultaneous measurement, which does not count a signal several times.

On the band \(L'\le1\), write \(f=\mathcal U g\). Since the first sphere rate is two, \(g\) depends on the Gaussian alone. Moreover at each configuration its gradient as an array of sites belongs to the spatial Fourier modes with eigenvalue of \(M\) at most one. Indeed diagonalize \(M\) by the lattice Fourier basis. In each real Gaussian coordinate the normalized Hermite polynomials have rates given by the degree times the precision eigenvalue. This follows by expanding \(\exp(tX-t^2/2)\) for a standardized Gaussian and applying the generator. Orthogonality follows by integrating two generating functions. Completeness follows since a square-integrable function orthogonal to every polynomial has identically zero Gaussian-weighted Laplace transform by its entire Taylor series and thus vanishes by Fourier uniqueness. Products give the joint assertion. No coordinate above rate one can enter \(g\). Shifting a Fourier mode by \((\pi,\pi,\pi,\pi)\) replaces its Laplacian eigenvalue \(l\) by \(16-l\), so the two bands do not meet. Multiplication by the parity sign makes the gradient orthogonal to itself in this pairing. Hence
\(\sum_{x\ {\rm even}}\|\nabla_xg\|^2=E'(f)/2\).

Project \(g\) conditionally on the odd field onto total degree one in the standardized even residuals. Its squared norm is at least
\[
         \tfrac12\sigma^2 E'(f)-\sigma^4\|L_0g\|^2 .
\]
Indeed the first derivative square in residual units weights degree \(d\) by \(d\), and the squared full second derivative array weights it by \(d(d-1)\), by differentiating the same generating functions. Subtract to get a lower estimate of the degree-one weight. The ordinary full Hessian square is bounded by \(\|L_0g\|^2\) by integration by parts as in (8), since \(M\) is positive. Conjugation by \(T\) preserves total degree in the conditional orthogonal decomposition, and so does \(P\), which touches only auxiliary angles. In the degree-one part each term is linear in one residual with coefficient depending on the odd field, and receives the rotation \(R_a R_b\). Its complete-pair projection replaces this matrix by \((R_a+I/3)(R_b+I/3)\). By isotropy \(E R_a=-I/3\) and \(E(R_a+I/3)^\top(R_a+I/3)=8I/9\). Thus the retained fraction is exactly \((8/9)^2\), also for the sum by orthogonality in the residuals. This proves the second bound of (126) on the band. For the upper bound there, \(P\) kills the conditional degree-zero term, and all higher degrees together cost at most \(\sigma^2 E'(f)/2\) by the first derivative estimate. Off the band use \(\|P\|\le1\), \(\|f_{>1}\|^2\le E'(f_{>1})\le\|L'f\|^2\), and the triangle inequality, proving (126).

Take the centered normalized square of the spatially constant wave on a slice, summed over the three colors as in §13.20, then apply \(\mathcal U\). It depends on at most three time slices. The normalized covariance at lag \(n/4\) is unchanged by the conjugation, with \(n b_n\to1\) in §9.1's inverse calculation, so has a positive limit. There is also a unit invariant quadratic eigenfunction of rate \(2/n^2\) from the constant four-dimensional wave. Thus mixed loss of order the slow rate and nondecay on the scale of the box coexist. One can replace \(T\) and \(L'\) by the identity and \(L_0\) while keeping the same equilibrium law; then the measured auxiliary loss on the Gaussian waves is exactly zero. This control does not have the Wilson nearest-neighbor geometry, gauge constraint or generator. In particular it does not disprove (107) on its actual hypotheses or test every conclusion of (123). It invalidates an inference from (126) alone, even for action-preserving pairs and a local diffusion.

**FAILED / first unproved step.** The additive slow term in (124) has no small upper bound. In particular the part of \(\Pi_p\) constant in the exterior variables is unrestricted. It can still depend on the nearby field. A putative improvement justified only by the size of a mixed difference has to account for (126). There is no one-box start or Hamiltonian lower edge proved here.

**GUESS for continuation.** Split the conditional projection in (118) into the constant exterior part and the positive rates at most \(\tau\). The constant part of the adjoint source is a strictly local, doubly centered scalar. Its covariance with any function omitting either endpoint vanishes. Test this part first with the Wilson equation in the original frame, keeping the coefficient \(D_k g_i\) in (66) when moving the source to a neighboring link. The control above has extra second-order mixed derivatives in this equation after conjugation. A bound on the actual Wilson evolution of these local sources, uniform through the first conditional exit time, would use information lost in (126). No such gain is being assumed.

### 13.24 Resumption question

**ARGUED.** Separate the exterior constant in (118) before applying the inverse. For a single local source the relevant question is how much of an almost harmonic **gradient** can be predicted inside a ball. This keeps both the curl and the weighted divergence equation available. Test the boundary terms of local integration explicitly. The conjugated field of §13.23 is a control for this step too.

### 13.25 A mixed change at a prescribed growing separation

**PROVED on paper, new step.** The observation can be moved away from the diagonal. Work on (1), without signs for simplicity, choosing **one** coordinate called time. Let \(s\ge4\) be integral, all periods at least \(C(s+1)^2\). A link occupies its closed time interval of length zero for a spatial link and one for a time link. The span of two links is the length of the smallest interval covering both in a common lift, minimized around the circle. Spatial links with the same spatial edge lie in the same column. Take
\[
   {\cal P}_s=\{\{i,j\}:s\le {\rm span}(i,j)\le C_0s,\quad
                  {\rm spatial\ base\ distance}\le C_0s\}
\]
using periodic spatial \(\ell^1\) distances. Sufficiently large absolute constants suffice. The two links are conditionally independent given the rest. Even their nearest times are at least \(s-2\) apart. Put \(Q_{ij}=(I-E_i^{\rm link})(I-E_j^{\rm link})\) for **full** link contrasts, \(I_s(f)=\sum_{{\cal P}_s}\|Q_{ij} f\|^2\). Then for invariant \(f\)
\[
 \boxed{\begin{split}
 I_s(f)&\le C s^4\|df\|^2,\\
 \|df\|^2&\le K_s\big(\|Lf\|^2+I_s(f)\big),\qquad
 K_s=(C\beta(s+1))^{C(s+1)^2}.
 \end{split}}                                                     \tag{127}
\]
The second line also holds with simultaneous projections as in (101). Their color count is included. These are lower bounds on the part of the slow response involving **both** regions. An upper bound on the transmitted signal does not follow by dropping that part.

**ARGUED, choice of tools.** For (118)'s constant exterior, first try to remove dependence confined to a short interval. The idea of local primitives on the card *patch-variation* meets a boundary error. For \(m=E[f\mid B]\), differentiation at a retained link gives \(D_i m=E[D_i f\mid B]-{\rm Cov}(f,D_i S\mid B)\) by differentiation of the finite integral. The covariance is zero in the interior but can involve the entire exterior at the inner boundary. The moving projections of *overlap-projections* would need an estimate on precisely those forecasts. Instead use *extreme-layer* on the **mixed derivative**, making the error for the larger span the input to the next step. A single subtraction fails. There are two ends. Even after many shifts there is a genuine alternating solution to the outer equation. The design idea of *exterior-telescope* is to sum shifts before testing a variable that the two end terms cannot see. Here the sum has to transport tangent spaces and the obstruction will be a three-link variation of a spatial Wilson face.

### 13.26 The two ends of a strip

**PROVED.** Work locally in a lift. At step \(r\ge1\) write \(\equiv\) for equality modulo sums of linear words on any of
\[
  D_iD_j f\quad({\rm span}(i,j)>r),\qquad D_i Lf.                 \tag{128}
\]
For different links omit the three component indices in displays. The words allow scalar \(L\), frame derivatives and multiplication by bounded-degree local polynomials as in §3, with powers of \(\beta^{\pm1}\). Only the inputs actually used are needed. In particular write \(D_iD_j Lf\) with a specified innermost derivative. We prove that mixed derivatives of span \(r\) are words on (128), with bounds below. We differentiate identities throughout, without evaluating an arbitrary smooth function at a prescribed configuration.

For two spatial links at times \(t,t+r\), put \(A_t=M_{x_t,y_{t+r}}\) with \(M\) as in (98). Here \(x,y\) name columns and occasionally their quaternion variables. A derivative of \(A_t\) on a link extending strictly outside \([t,t+r]\) is zero modulo (128), by commuting it next to the opposite endpoint. Call this confinement to the displayed interval **modulo (128)**. It does not assert genuine measurability.

For column \(x\) write the time face trace as
\[
 H_t=x_t^\top O_t x_{t+1},\qquad
 B_t=E_t^\top O_t E_{t+1},\qquad P_t=E_t E_t^\top=I-x_tx_t^\top .
\]
Here \(E_t=E(x_t)\) is the four-by-three left multiplication frame and \(O_t\) is left and right multiplication by the two joining time links or their inverses. Thus \(H_t={\rm Re}\,P_p\) in (1) and the mixed action derivative is \(-\beta B_t\). Use \(B^x[a,b)=B^x_a\cdots B^x_{b-1}\), empty product the identity.

On \(x_t,y_{t+r+1}\) expand \(D_iD_jLf\) by (10). There is no common face and no derivative on a coefficient of the other endpoint. The \(L M_{ij}\) term is an error. In a commutator only the inward **parallel** link reduces the span. Even the joining time links reach an original extreme. Hence
\[
 B^x_t A_{t+1}+ A_t B^y_{t+r}\equiv0,\qquad
 A_t B^y[t+r,t+r+d)\equiv (-1)^d B^x[t,t+d) A_{t+d}.             \tag{129}
\]
The second identity is a sum of \(d\) transported first identities.

Here is the substitute for division. A linear occurrence of a unit quaternion \(q\) can be replaced by any prescribed \(v\in\mathbb R^4\) by taking the readings \(1,D_1,D_2,D_3\) and their linear combination with coefficients \(v\cdot q,v\cdot D_1q,v\cdot D_2q,v\cdot D_3q\). To kill a term independent of \(q\) use \(-D_1^2\) instead of \(1\). Inverses of unit quaternions are real linear. A coefficient annihilated by these derivatives modulo the inputs acts as constant in the replacement. For the two joining variables of one \(O\) this spans every real four-by-four matrix. Indeed the sixteen maps \(z\mapsto a z b\), \(a,b\in\{1,i,j,k\}\), have Hilbert–Schmidt Gram \(4I\), by \(\sum_q qv\bar q=4{\rm Re}\,v\) on this basis. In particular replace \(B\) by any three-by-three matrix \(X\), by taking \(E_t X E_{t+1}^\top\) for \(O\). Multiple replacements use different time links with coefficients on the left of all derivatives. This is exact at a singular \(B\) as well. If only one joining variable is available its four readings \(B_\nu\) satisfy \(\sum_\nu B_\nu B_\nu^\top=3I\). For each of the three input frame vectors the four images are an orthonormal basis before projection.

**Distinct columns.** Take \(d=r+1\). The face in column \(y\) at step \(t+r\) has a joining link absent from the \(x\) face at that step. Two distinct spatial edges cannot have both endpoints in common here. The link is outside both intervals for \(A_t,A_{t+d}\). Take the four positive-order readings on it in (129). The right side vanishes. On the left replace every subsequent \(B^y\) by the identity using its two joining links, also outside the first interval. The four equations and \(3I\) give \(A_t\equiv0\).

**Same column.** Write \(C_t=B[t,t+r)\). Taking both joining variables of the intervening step gives, for all matrix units \(X\),
\[
        A_t X C_{t+r+1}\equiv(-1)^{r+1} C_t X A_{t+r+1}.          \tag{130}
\]
Replace all factors in \(C_{t+r+1}\) by the identity, applying the same differential operation to the right side. It touches neither \(C_t\) nor \(A_t\) modulo (128). Thus \(A_t X\equiv C_t X H\) for a matrix \(H\) common to all \(X\), confined to the interval on the right. Sum after multiplication on the right by \(X^\top\). Since \(\sum X H X^\top=({\rm tr}\,H)I\), we get \(A_t\equiv c_t^+ C_t\), \(c_t^+={\rm tr}\,H/3\). Using (130) starting at \(t-r-1\) and replacing the left product similarly gives \(A_t\equiv c_t^- C_t\) with a coefficient confined strictly to the left. Both operations use just derivatives and polynomial multipliers in the respective disjoint intervals.

Apply the substitutions on \(C_t\) to \((c_t^+-c_t^-)C_t\equiv0\). This gives equality of the coefficients modulo errors. **Every needed individual derivative** of the common representative \(c_t\) therefore vanishes modulo errors, by choosing the representative on the opposite side. The same holds for \(D_i Lc_t\) by (10), using only neighbors of \(i\). We have not inferred \(Lc_t\equiv0\) by summing over the field. Substitution in (129) and one more identity replacement gives
\[
       A_t\equiv c_t C_t,\qquad D_i c_t\equiv0,\qquad
                   c_{t+1}\equiv-c_t .                          \tag{131}
\]
This is a real obstruction for the **first equation alone**. For example take
\[
 T_t=x_t^\top O_t P_{t+1}O_{t+1}\cdots P_{t+r-1}O_{t+r-1}x_{t+r}.
\]
Its endpoint mixed derivative is \(C_t\). The sum with coefficients \((-1)^t\) on an even circle of length greater than \(2r+2\) realizes this pattern, has no larger span and satisfies (129). Each \(T_t\) is gauge invariant because the projections transform orthogonally and the intermediate rotations cancel. Trying to bound an alternating term just by iterating the outer equation fails.

**Time endpoints.** If at an extreme the tested link is temporal, apply the gauge identity (122) at its outer vertex to the derivative on the other link when that link is disjoint from the vertex. This expresses the temporal slot by the six spatial ones at the extreme and the temporal one continuing outwards. The latter has larger span. This works at either end for \(r\ge2\), and for a temporal and a spatial link at opposite ends for \(r=1\). Two distinct temporal links of the same step have different outer vertices, so one can use the same rule there, too. All coefficient changes are orthogonal and polynomial. Thus for \(r\ge2\) a mixed entry involving a temporal end is already expressed by spatial entries (131) and errors. For \(r=1\) the diagonal within one temporal link will be handled separately.

### 13.27 A transverse face removes the alternating term

**PROVED.** Let \(r\ge2\). Stay on one column. Put \(N_t=M_{x_t,x_{t+r-1}}\). In the equation for \(D_{x_t}D_{x_{t+r}}Lf\), the only terms of smaller span are \(-\beta(B_t N_{t+1}+N_t B_{t+r-1})\). Denote the other terms divided by \(\beta\) by \(F_t\), so
\[
 B_t N_{t+1}+N_t B_{t+r-1}\equiv F_t .
\]
Multiply on the left by \(B[a,t)\), on the right by \(B[t+r,b+r)\), and sum with weights \((-1)^{t-a}\), \(a\le t\le b\). This gives
\[
 N_a B[a+r-1,b+r)+(-1)^{b-a}B[a,b+1)N_{b+1}
 \equiv \sum_{t=a}^b(-1)^{t-a}B[a,t)F_t B[t+r,b+r).              \tag{132}
\]
Take \(a=k-r-2,\ b=k+2\). At time \(k\) choose a spatial face \(p\) containing \(x_k\), with trace \(x_k^\top w\). Write \({\cal V}\) for the product of one positive-order reading from §13.26 on **each of its other three spatial links**. All transports are untouched. Both end terms vanish under \({\cal V}\) modulo errors. In \(N_a\) commute a reading next to the first slot and in \(N_{b+1}\) next to the last. The resulting spans exceed \(r\). The three other links single out this face even in a sum of spatial staples.

Here are the terms on the right, with the sign fixed by \(S_p/\beta=1-x_k^\top w\). For \(k\notin[t,t+r]\) the reading vanishes. Otherwise it is
\[
 {\cal V}F_t\equiv
 c_t\, {\cal V}D_{x_t}D_{x_{t+r}}
           \langle d(-x_k^\top w),dT_t\rangle .                  \tag{133}
\]
To verify this directly, the \(L A_t\) term gives \(c_t L C_t+C_t Lc_t\) before dividing by \(\beta\). The cross derivative vanishes by (131), since \(C_t\) has only the strip variables. The second term is killed by \({\cal V}\) using \(D_i Lc_t\equiv0\). In \(L C_t\) only the drift on \(x_k\) from \(p\) contains all three other spatial links. A temporal face contains at most two spatial links. In the two commutator sums, outward entries have too large a span. Temporal end entries are given by the outer vertex rule, with just time-link or constant frame coefficients when the six spatial slots use frames based at the vertex. In fixed left frames an incoming spatial slot also has its own rotation, but only the spatial slot on the chosen column survives (131). No other spatial variable is then present in these entries. Their mixed action coefficients come from temporal faces. Spatial entries at the same end in a different column vanish. The remaining same-link commutators contain the \(p\) term exactly when \(x_k\) is an endpoint. They are precisely the coefficient derivatives in (133), by (10) applied to the drift of this single face. This proves the formula, including the endpoint case. In particular there is no appeal to independence between \(c_t\) and a face.

The four readings on just one of the other links span every value of \(w\) once fixed nonsingular quaternion multiplications are used on the remaining two (take \(-D_1^2\) there). Recombine **after** differentiation. Since \((-1)^{t-a}c_t\equiv c_a\), the surviving \(r+1\) positions have the same coefficient. Write \(x=x_k,\ P=I-xx^\top\). With the common surrounding \(O\)'s and projections, the matrix at position \(k\) is as follows.
\[
\begin{array}{c|c}
 t<k<t+r&P w x^\top+x w^\top P\\
 k=t&P w x^\top+(x^\top w)P\\
 k=t+r&x w^\top P+(x^\top w)P .
\end{array}
\]
Indeed the interior drift differentiates \(P\) in direction \(-P w\). At the left end it differentiates \(x^\top\) to \(-w^\top P\). Differentiating this in a tangent direction \(v\) gives \((w^\top v)x^\top+(w^\top x)v^\top\), followed by projection from the transport entering the endpoint. The right computation is its transpose. The net insertion is therefore
\[
 r(P w x^\top+x w^\top P)+2(x^\top w)P .                           \tag{134}
\]
Choose \(w=x\) in the recombination. All interior terms vanish. The two ends give \(2P\). Thus \(2c_a B[a,b+r)\equiv0\). Replace the joining links on the entire product to give identity matrices, using (131) on \(c_a\). This gives \(c_a\equiv0\) for every start. All entries of span \(r\ge2\) are recovered. This step needs a spatial face leaving the column. The first relation (129) and transport in the column alone would miss the factor two.

### 13.28 The last time step

**PROVED.** For \(r=1\) keep (129)–(131). Work on a fixed neighborhood of a time link \(h\) and take the local sum \(U=\sum_p c_p H_p\) over time faces there, with the coefficient in (131) for that column and time step. Include all faces needed at \(h\), its neighbors and their incident vertices, with a spare collar. The coefficients act as constants under all the individual differentiations below. In particular (122) holds for \(f_0=f-U\) modulo errors since each trace is gauge invariant. Opposite-time spatial entries of span one vanish for \(f_0\) by (131), including distinct columns. No term in the sum has larger span after discarding derivatives of its coefficient.

For any spatial link at either end of \(h\), differentiate the vertex equation at the *other* end as in §13.26. This kills its mixed derivative with \(h\) on \(f_0\). At the tail of \(h\) itself, differentiate (122) for \(f_0\) by \(D_{h,b}\). Its own coefficient is the identity. All spatial terms just vanished, and the incoming temporal link makes span two. Hence \(D_{h,b}D_{h,a} f_0\equiv0\) in every order. The bracket of two axes gives \(D_h f_0\equiv0\). This calculation works on every time link in the smaller neighborhood.

Take a time face \(p\) through \(h\) and let \(j\) be its opposite time link. On \(D_hLf\equiv0\) use
\[
 D_h L f_0\equiv\sum_l (D_l D_h S) D_l f_0,\qquad
 D_h L U\equiv\sum_q(c_q D_h L H_q+(Lc_q)D_h H_q).
\]
Here \(l\) includes frame indices. The cross derivatives in \(L(c_q H_q)\) are local and vanish modulo errors, as do \(D_h Lc_q\). In the first sum only spatial entries survive and \(D_l f_0\) is constant under \(h,j\) derivatives modulo errors. Thus this sum has degree at most one separately in \(h,j\). So do the \(Lc_q\) terms under these derivatives. Apply on both links the operator \(\Lambda(\Lambda-3)/40\), where \(\Lambda=-\sum_a D_a^2\) at that link. This selects the degree-two part for degrees at most two by the eigenvalues \(0,3,8\). It commutes with \(D_h\). In \(L H_q\) the only term quadratic in **both** \(h,j\) is from the drift of \(p=q\). Indeed each of the two faces must contain both links. The unique common face contributes
\[
               -\beta |d H_p|^2=-4\beta(1-H_p^2).
\]
Also \(H_p^2-1/4\) has degree two in either link. It follows that \(c_p D_h H_p^2\equiv0\). To remove this factor without division write \(z=H_p^2\). Then \(|d_h z|^2=4z(1-z)\), \(\Lambda_h z=8z-2\). Differentiate the equations once to get \(c_p(8z-2)\equiv0\). Since \(4z(1-z)=3/4+(z-1/4)(3-4z)\), this forces \(c_p\equiv0\).

Thus \(D_h f\equiv0\) on the time links. On any desired spatial link use its time face and the two opposite time links as inputs in (6) with \(u=df\). This recovers the spatial entry as well. In particular the argument uses no matter term in (122), and no small singular value of a face has been inverted.

### 13.29 Cost of moving the observation

**PROVED.** Here is explicit bookkeeping for the passage from the algebra to (127). At one step \(r\), on an entry of span \(r\), the conclusions above use words of length \(C(r+1)\) with at most
\((C(r+1))^{C(r+1)}\) terms per output. We count every fixed degree factor, \(\beta^{\pm1}\), and each frame derivative individually, and \(L\) once per occurrence. The coordinates lie within time \(C(r+1)\) of the original interval. When the input columns are different all mixed errors have their columns within constant spatial distance of one or other original column, with **each** endpoint represented, or both near just one original column. For coincident columns all sites are in one constant spatial neighborhood.

Indeed (129) uses \(O(r+1)\) equations with a single \(L\) and bounded-degree local matrices, multiplied by at most \(O(r+1)\) matrices. Expanding fixed-dimensional products is exponential in that length. A sequence of the substitutions of §13.26 adds \(O(r+1)\) multipliers and derivatives in each term, at most exponentially many choices. Leibniz expansion on that many letters costs at most \((C(r+1))^{C(r+1)}\). Confinement errors for \(A_t\) are one extra derivative on an input in (128) by commuting distinct links. Those of the right or left representative use the same operation on the differentiated \(A\) in its shifted interval. The two representatives, comparison, one-step sign relation, (132), and final removal of \(c_a\) are a bounded number of these expansions. A shift of the sign by several steps is a sum of shifted one-step errors, with no repeated substitution of product inverses. In (132) all \(O(r+1)\) terms are added, and (133) uses a single commutation or product rule on the column and on (131). These facts give the length and count just stated. In particular, although confinement was described for arbitrary individual derivatives, it is used only on the columns or their bounded neighborhoods and within the indicated time range. Every time an \(L\) is left unexpanded it is a letter, not a list of sites. The last time step and the vertex rules have only bounded additional cost.

Now start at the last time step and substitute on any terminal mixed pair of span less than \(s\), using its own span for the new \(r\). Every branch strictly increases span. It stops at a source derivative or at a pair of span in \([s,C_0s]\), with spatial base separation at most \(C_0s\) by the one-step bound. The total displacement from the output is \(O((s+1)^2)\), and the word length has that same bound. The logarithm of the term count is \(O((s+1)^2\log(s+1))\). The period hypothesis suffices for all the computations in a lift. Any input link has at most \(C(s+1)^8\) possible output links before counting the terms per output.

Pair this identity for \(df\) with \(df\) itself on the scalar band \(L\le1\). The form lies in \(H\le1\) by intertwining. Use (7)–(12) on the adjoint words with two further derivatives. At each terminal pair leave the two input derivatives to the end. Their adjoints commute and give a test of conditional mean zero in each variable, by conditional integration by parts. This test pairs with \(Q_{ij}f\). Cauchy–Schwarz, the multiplicity bound and (12) cost at most
\[
        (C\beta(s+1))^{C(s+1)^2}\|df\|\sqrt{I_s(f)} .
\]
At a source collect the tests by the last derivative index into a single field, as in §3.3. One divergence by (8) costs the same factor with \(\|Lf\|\) in place of \(\sqrt{I_s(f)}\). No factor of volume occurs. Divide and square, increasing \(C\). In the other direction each summand costs at most \(C\|D_i f\|^2\) by the one-link argument of (97) and independence. Each endpoint has at most \(Cs^4\) partners. This also deals with the part above the band since \(\|df_{>1}\|\le\|Lf\|\). Use spectral approximation as in §12.1. This proves (127).

For the simultaneous variant color the pairs so that all endpoints of a color are distinct and share no face. At most \(b_s\le Cs^4\) colors suffice by the same degree count. Write
\[
       P_c=I-\prod_{p\in c}(I-Q_p),\qquad
                   J_s(f)=b_s^{-1}\sum_c\|P_c f\|^2 .
\]
Within each color the adjointed tests belong to the range of \(P_c\). To sum them first perform one of the two final adjunctions, then collect at the remaining derivative index as for the source. One further full derivative on the tests suffices by (8). This bounds the norm of the sum per color by the same enlarged factor times \(\|df\|\). The \(b_s\) factor is absorbed in \(K_s\), giving (127) with \(J_s\) as claimed. Also \(J_s(f)\le\min(\|f\|^2,C\|df\|^2)\) since a color uses an endpoint only once.

**One strict subtraction from a local prediction.** For each \(i\) project the three gradient components onto functions of *all* links in the time slab within \(\lfloor s/4\rfloor\) of its own interval, using conditional expectation \({\cal C}_{i,s}\). For \(s\ge8\) this slab omits every partner. Then
\[
 \sum_i\|{\cal C}_{i,s}D_i f\|^2
 \le (1-K_s^{-1})\|df\|^2+\|Lf\|^2 .                             \tag{135}
\]
Enlarge \(K_s\) throughout as necessary. Indeed the one-link Poincaré estimate on \((I-E_j^{\rm link})f\) costs \(C\|(I-E_j^{\rm link})D_i f\|^2\) since the \(j\) law is independent of \(i\) given the rest. This in turn costs at most \(C\|(I-{\cal C}_{i,s})D_i f\|^2\) by projection onto nested spaces. Sum with the degree bound and use (127), choosing \(K_s\) at least the coefficient of \(\|Lf\|^2\) before this last enlargement. Orthogonality proves (135). The same holds for any smaller retained sets. For a unit eigenfunction with \(\lambda\le1/(2K_s)\), at least \(1/(2K_s)\) of its squared velocity is missed by these separate predictions. Thus even unlimited spatial information in a short time slab cannot explain the entire slow gradient. Projections in (135) are component by component. A projected gradient need not be a gradient in the same low band, so powering this strict factor is unjustified.

### 13.30 The same step inside a higher derivative

**PROVED.** The step can actually be repeated. The relevant conservation here is that a derivative in a distant region can move by a neighbor when \(L\) is commuted, but cannot disappear. This requires a calculation with the source terms. Merely applying (127) to \(D_j f\) would incur \(\|[D_j,L]f\|\), which need not be small.

Let \(Z\) be a product of \(p\) fixed frame derivatives at different links. Suppose their time intervals are at distance greater than \(B(s+1)^2\) from one another and from an active link \(e\), for an absolute \(B\) sufficiently large. The following identity is meant as a finite **sum of words**. On the left take \(D_e Z f\) with a single specified component per derivative. Its inputs can be restricted to
\[
 \begin{array}{ll}
 D_iD_j Z' f,& \{i,j\}\in{\cal P}_s,\quad
       i,j\text{ within }B(s+1)^2\text{ of }e,\\
 D_l Z' Lf,& l\text{ in the same neighborhood}.
 \end{array}                                                       \tag{136}
\]
In both lines \(Z'\) has one slot per original distant derivative, possibly with changed axes and displaced by at most \(C(s+1)^2\) link steps each. The constants in the separation condition can be taken large enough that all neighborhoods used to compute the coefficients on the active links stay disjoint from the moving slots and their plaquette neighbors. More precisely, first fix the absolute movement and active support bound \(B_0(s+1)^2\) in the proof, then take \(B>10 B_0\) in the hypotheses. The word length per branch is \(C(s+1)^2\), and the number including coefficient choices is at most \((C(p+1)(s+1))^{C(s+1)^2}\).

To prove this, write \(f_Z=Zf\). It obeys the vertex identity at active vertices, since these rotations commute with \(Z\). With frame slots now indicated by single indices,
\[
       L f_Z=Z Lf-\sum_{\nu=1}^p\sum_b
              (D_bD_{z_\nu}S) f_{Z[\nu:b]}.                       \tag{137}
\]
Here \(Z[\nu:b]\) replaces just that derivative by \(D_b\). No derivative on another distant link can touch the coefficient and \(b\) belongs to the same link or a neighbor. This uses the actual second-order part and (10). At one span step perform the following operations for all indicated choices of the distant slots in parallel as algebraic identities.

* In (129) the extra terms are multipliers on shifted mixed entries of span \(r+1\), already admissible. The confinement proof uses just commutation at a distinct link. Thus (130)–(131) hold separately for the different \(Z\)'s. Derivatives of their coefficients on the active neighborhood vanish modulo the enlarged errors. To commute an active derivative with \(L\) on a coefficient use (10) directly on that scalar. No source for the coefficient is postulated.
* In the equation for (132), (137) adds a sum of distant coefficients times \(A_t\) with a displaced slot. Substitute (131) on **that** slot choice. The product \(C_t\) has no other spatial column, the distant multiplier is untouched by \({\cal V}\), and the coefficient is constant under those readings modulo errors. Thus every added term is killed in (133). Everything through (134) remains unchanged.
* At \(r=1\) first obtain \(D_h f_Z\equiv\sum c_{q,Z}D_h H_q\) for temporal \(h\) by the vertex proof, also for the once-displaced choices. The additional terms of \(D_h L f_Z\) are therefore at most first harmonic at \(h\) modulo errors. The two quadratic projections still give \(c_{p,Z}\equiv0\). Finally the expansion of (6) uses derivatives of \(L f_Z\) with at least one temporal input. The added terms use only displaced versions of the already recovered temporal entries. Use the last time step on those choices first.
  
This proves the single step with a bounded number of one-neighbor displacements per branch before going to a **strictly larger** span. The dependence on shifted choices in (132) uses only the outer relation for those choices, not the conclusion of (134). At the last time step the temporal calculation with a displaced slot requires at most the once further displaced outer and vertex calculations. There is no recursion at fixed span. All active derivatives on \(Z Lf\) have an innermost active index. This proves (136) by the count of §13.29, allowing \(C(p+1)\) choices at each commutation. In fact the shifts of any distant slot have length at most \(C(s+1)\) since there are at most \(s\) span steps. The coarser bound in (136) suffices below.

### 13.31 A family of many separated changes

**PROVED.** Choose a final time separation \(d\ge10\) and an order \(k\ge2\). Define integers by
\[
    s_{k-1}=4d,\qquad s_j=\lceil A(s_{j+1}+1)^2\rceil
        \quad(j=k-2,\ldots,1),\qquad M=(s_1+1)^2
\]
where \(A\) is a sufficiently large absolute constant. Require all periods at least \(C M\). Use all unordered \(k\)-sets \(J\) of links with pairwise **time interval distance** at least \(d\) and graph diameter at most \(C M\). Write \({\cal U}_{k,d}\) for this collection, and
\[
 Q_J=\prod_{i\in J}(I-E_i^{\rm link}),\qquad
 {\cal I}_{k,d}(f)=\sum_{J\in{\cal U}_{k,d}}\|Q_J f\|^2 .
\]
The link factors have a product conditional law. In the alternating sum over the \(2^k\) subsets of independent conditional redraws of these \(k\) links, all terms omitting even one of the links cancel. The expected square of this change is \(2^k\|Q_J f\|^2\), by the conditional variance identity in each variable.

For invariant \(f\) on (1) we have
\[
 \boxed{\quad \|df\|^2
    \le K_{k,d}\big(\|Lf\|^2+{\cal I}_{k,d}(f)\big),\qquad
 K_{k,d}=(C\beta M)^{C M}.\quad}                                  \tag{138}
\]
One can again replace the sum by the color average \({\cal J}_{k,d}\) of the squared norms of \(I-\prod_{J\in c}(I-Q_J)\) applied to \(f\). Each color uses disjoint links without face contacts. In particular \({\cal J}_{k,d}\le\min(\|f\|^2,C\|df\|^2)\). No conjectured decay of any correlation is used.

Start with one component of \(df\). At step \(j\) apply (136) with \(s=s_j\) to one active derivative, leaving the other \(j-1\) derivatives as \(Z\). Continue with one of the two new links as active, for example the earlier in the lift. Stop each source branch immediately. Two new slots are at time interval distance at least \(s_j-2\). Later displacements of their descendants, including displacements of the inactive slots, have total length per lineage at most \(B_0\sum_{a>j}(s_a+1)^2\le 2 B_0 s_j/A\), with an enlarged \(B_0\) to cover the graph metric. Thus the separation hypothesis is always met by taking \(A\) sufficiently large, and every final pair is at least \(d\) apart. The sum of all lengths in any word is \(O(M)\), including the final \(k\) adjunctions, since \(\sum(s_a+1)^2\le2M\) and \(k\le M\). The number of terms is \((C M)^{C M}\). Every branch remains within graph distance \(CM\) of the output.

The proof by testing is exactly as follows. On the scalar band through one, pass all derivatives of a terminal mixed term to the tests. They commute between slots, including the adjoints, and give a function with mean zero in each link. For the source pass all but the innermost derivative to the test. Collect by that remaining index and apply (8). For a color of mixed terms one can do the same collection, summing before taking the norm. Every individual fully adjointed test lies in the color range. For each test through one further full derivative (12) applies with \(C M\) letters, including the final single adjunctions expanded into derivatives and drift. There are at most \((C M)^{4k}\) sets through a link by graph volume, hence at most \(C k(C M)^{4k}\) colors by the degree bound. These and the multiplicities are covered by the displayed constant. Cauchy–Schwarz and division as in §13.29 give (138) on the band. The upper bound on a color follows by the one-link bound at one endpoint of each disjoint set and the orthogonal subset decomposition. It gives the same extension above the band. This proves (138) and its simultaneous version.

In particular no fixed additive order, even with arbitrary interactions allowed **within** slabs shorter than \(d\), suffices for all the low modes. More precisely a sum of functions each depending on links in at most \(k-1\) such slabs has zero contrast for every \(J\), by the alternating sum, irrespective of overlap between different summands. If it is invariant and in the generator domain, \(\|Lf\|^2\ge K_{k,d}^{-1}\|df\|^2\). This is a bound for that class. Projection onto a low spectral band need not preserve the class.

### 13.32 Keep the action fixed at every one of the separated changes

**PROVED on paper.** A different argument is required for fixed angles. The following result uses spatial as well as temporal room for moving the links. Fix \(k\ge2,\ d\ge10\). Put \(m_d=(d+1)^{2^{k-1}}\) in §§13.32–36. There are finite constants depending only on \(k\) such that on periods at least \(C_k m_d\), with invariant \(f\), we have
\[
 \begin{split}
 {\cal V}_{k,d}&=\{J: |J|=k,\ \text{all pairwise graph distances at least }d,\
                                {\rm diam}\,J\le C_k m_d\},\\
 Q_J^{\,a}&=\prod_{i\in J}(I-E_i),\qquad
 {\cal A}_{k,d}(f)=\sum_{{\cal V}_{k,d}}\|Q_J^{\,a} f\|^2,\\
 \boxed{\quad\|df\|^2\le K^a_{k,d}\big({\cal A}_{k,d}(f)+\|Lf\|^2\big),
 \qquad K^a_{k,d}=(C_k\beta(d+1))^{C_k m_d} .\quad}                \tag{139}
 \end{split}
\]
Here \(E_i\) keeps the staple angle and averages just the axis. One can again take the color average \({\cal J}^a_{k,d}\) instead of the sum in the lower bound, with \({\cal J}^a_{k,d}\le\min(\|f\|^2,C\|df\|^2)\). All \(2^k\) evaluations in any one contrast have exactly equal Wilson action. The separation in (139) is in the **link graph**, allowing the witnessing links to be at equal time. The time-only conclusion in (138) uses full redraws. At \(k=2\) the exponent in (139) has order \(d^2\), as in (127). We will not need uniformity in \(k\) of the constants in (139).

**Problem in trying to use (107) repeatedly.** When an angular derivative is kept as a distant slot, \([Y_i,L]\) need not contain that angular derivative again. Replacing one slot and carrying angular slots as if they were inert loses the angular constraint. Instead convert a group of angular derivatives into one full derivative and one fewer angular derivative. Carry **only full derivatives** as passive slots in the next conversion. The new issue is how to do the conversion in the presence of any number of other angular derivatives.

### 13.33 Angular and radial equations for several sites

**PROVED.** For the algebra use \(Y_i,Z_i,R_i,V_2,\kappa\) of (108)–(110), and write
\[
        W_i=Z_i-I,\qquad R_i=-Z_i W_i,\qquad y_i=Y_i V_2 .
\]
These \(Z_i\) are radial differential operators, distinct from the product of passive frame derivatives now denoted by \(P\). Set \(u=P f\). All sites named together are well separated, including the passive ones. The room required along paths and at auxiliary sites is specified below. We work on the open set of nonzero pivots and the indicated other polynomial factors. For an angular list \(J\) write \(Y_J=\prod_{i\in J}Y_i\). At a conversion of order \(p\ge1\), work modulo words on
\[
           Y_J u\quad (|J|=p),\qquad D_l Lf .                     \tag{140}
\]
Allow the indicated passive derivatives also with the bounded displacements from (137). We aim to recover \(D_i Y_J u\) when \(|J|=p-1\). Every operation has at least one active derivative on the source \(P Lf\) when it occurs. All the passive coefficients of (137) commute with all active operators. In particular this source convention includes the case \(p=1\) and no passive slots.

We detail the algebra for handling the common radial derivative. If \(Y_l H\equiv0\) for all choices at \(l\) in a connected set, then \(D_l H\equiv g_l H'\) with one \(H'\) and the same rule for subsequent primes. Indeed division by the one-axis pivot first gives individual coefficients. The two-plane curl of §11.1 identifies neighboring coefficients. The ordinary exterior identity \(d^2 H=0\) on that set then gives \(d H'\wedge d S\equiv0\), with derivatives restricted to that set. This also proves the successive rule. In particular a \(Z\) on such a function can be evaluated at any site of the set. Locally at a site with all neighbors included,
\[
 \begin{split}
 [Y_i,L]H&\equiv y_i R_i H,\qquad
 [W_i,L]H\equiv \kappa Z_i H+(R_iH) Z_i V_2,\\
 [R_i,L]H&\equiv \kappa(2R_i-Z_i)H+
       (R_iH-2 Z_iR_iH)Z_i V_2-(R_iH) Z_i^2 V_2 .                \tag{141}
 \end{split}
\]
These are (109)–(110) and expansion of \(Z_i-Z_i^2\). In the first line use \(Y_i H\equiv0\), including its \(L\) derivative. All applications below use radiality on a neighborhood, not just on the indicated site.

We use the following elementary linear algebra on a pool of \(n\) sites. If
\[
       \sum_{i\in T} y_i b_{T\setminus i}\equiv0\qquad (|T|=h+1)
                                                                     \tag{142}
\]
for the indicated assignments, then \(b_J\equiv0\) for all \(h\)-sets in the pool when \(n>2h\) and the \(y_i\)'s are invertible. Divide by their product over \(T\), rescaling \(b_J\) by the reciprocal product on \(J\). The inclusion sum \(U_h\) from \(h\)-sets to \(h+1\)-sets satisfies
\[
        U_h^\top U_h-U_{h-1}U_{h-1}^\top=(n-2h)I
\]
by counting the diagonal and the single replacements. Take \(U_{-1}=0\). This proves existence of a constant left inverse for the unweighted matrix by the Euclidean norm, so the implication also holds for linear congruences. Use at each link a spanning list of angular fields with non-identically-zero \(y_i\). To get such a list add a constant multiple of a field with nonzero polynomial \(y_i\) to each generator if necessary, keeping that field as well. One exists by (54) and the tangent span on regular levels. The algebra applies separately for every assignment from these lists. Linearity restores the original choices.

**Start.** For \(|J|=p-1\), \(F_J=Y_J u\) is radial on the remaining sites by (140). Put
\[
                 D_{1,J}=Z_i F_J,\qquad b_J=R_i F_J .
\]
Both are independent of the auxiliary site \(i\) by radiality. Here \(D_{m,J}\) is the name of a scalar, distinct from the single frame derivatives. On commuting \(Y_T\), \(|T|=p\), through \(L\), the shifted terms in (137) vanish by (140), so (141) gives (142) with \(h=p-1\). Consequently \(b_J\equiv0\) and \(Z_l D_{1,J}\equiv D_{1,J}\), \(Y_l D_{1,J}\equiv0\) on the remaining region. We call these last two relations the radial equations in this argument. In particular \(W_l D_{1,J}\equiv0\).

Commute \(R_i Y_J\) through \(L\) instead. The term \(L R_i F_J\) and the shifted terms of (137) vanish since \(b_J\equiv0\) also for the shifted choices. The radial commutator at \(i\) gives \(-\kappa D_{1,J}\). For \(j\in J\) the function \(R_i Y_{J\setminus j}u\) is radial at the available sites because applying any further angular derivative gives a vanished \(b\). Thus
\[
  -\kappa D_{1,J}+\sum_{j\in J} y_j D_{2,J\setminus j}\equiv0,
       \qquad D_{2,H}=R_i R_l Y_H u\quad (|H|=p-2).              \tag{143}
\]
The two auxiliary indices in \(D_{2,H}\) can each be moved while fixing the other by the same radiality. For \(p=1\) the sum is empty and the proof is already finished.

### 13.34 Why there is no last radial term at any order

**PROVED.** For \(2\le m\le p,\ |J|=p-m\) use distinct auxiliary sites outside \(J\) to define
\[
       D_{m,J}=\prod_{a=1}^{m} R_{i_a}
                     \prod_{b=1}^{m-2} W_{l_b}\ Y_J u .           \tag{144}
\]
We prove independence of the auxiliary positions, the radial equations on the remaining region, and
\[
  (2m-1)\kappa D_{m,J}
                 +\sum_{j\in J} y_j D_{m+1,J\setminus j}\equiv0.    \tag{145}
\]
An empty sum does not require defining the next order. Thus at the last step \((2p-1)\kappa D_{p,\varnothing}\equiv0\), and descending through (145) and (143) kills \(D_{1,J}\). The radial rule on \(F_J\) then gives \(D_i F_J\equiv0\), the desired conversion. The three-site factor \(3\kappa\) in (114) is the first nontrivial instance.

Here are details of the induction.

1. **Motion.** For \(m=2\) use (143)'s proof. For \(m>2\) remove a single \(R\) in (144). The result is radial on the free region because applying one further \(Y\) gives \(W_l D_{m-1,J'}\) for \(J'\) augmented by that site, zero by the preceding radial equations. Removing a single \(W\) instead works because the angular derivative is \(R_i D_{m-1,J'}\), also zero. Thus each factor can be moved separately using radiality of its argument. An unused position permits exchanges. The same argument permits taking radial derivatives on (144) near any free site, or after moving an auxiliary index out of the way. In particular applying \(Y\) at a new site gives zero, by commuting it past the last factor and using the radiality just shown.
2. **Exponential derivative.** Apply \(W_z\) at a spare site to (143) or the preceding (145), with the *same* \(z\) for all subsets of the pool. It annihilates the first scalar. Since it commutes with multiplication by all the \(y_j\) in the pool, (142) implies \(W_z D_{m,J}\equiv0\). This uses the independence of the choices of auxiliary positions just established. Together with motion this gives the radial equations. In particular \(Z_{i_a} D_{m,J}\equiv D_{m,J}\) even at an occupied position, by moving that position first.
3. **Commutation.** Apply the operator of (144) to \(Lu\), commute \(L\) to the left, and then apply \(W_z\) at a new site. The shifted terms of (137) are killed by step 2 for the shifted choices. This only uses the radial equations at level \(m\), not (145) at that level. The first term \(W_z L D_{m,J}\) gives \(\kappa D_{m,J}\) by (141). For a removed \(R_i\) let \(H\) be its argument. The \(Z_i V_2,Z_i^2 V_2\) terms of (141) have coefficients \(-D_{m,J}\), so disappear under \(W_z\). On the remaining part use \(W_z Z_i H\equiv (Z_i^2-Z_i)H=-D_{m,J}\) by radiality of \(H\) jointly at \(i,z\). Each of the \(m\) factors contributes \(\kappa D_{m,J}\). For a removed \(W_i\), \(R_i H=-Z_i D_{m,J}\equiv-D_{m,J}\), and \(W_z Z_i H\equiv Z_i W_i H\equiv D_{m,J}\). Thus each of the \(m-2\) such factors contributes the same amount. The count is \(1+m+(m-2)=2m-1\).
4. **Angular terms.** For \(j\in J\) move \(W_z\) through \([Y_j,L]\), valid by separation. The argument is now the product of the \(m\) operators \(R\), the \(m-2\) operators \(W\), one additional \(W_z\) and the remaining angular derivatives on \(u\). It is radial about \(j\) because inserting one more \(Y\) gives \(W_z D_{m,J'}\equiv0\). Thus (141) gives precisely \(y_j D_{m+1,J\setminus j}\). This proves (145).

The induction is triangular in the stated sense. First prove a level's motion and radial equations, then its commutation equation, and only then use that equation for the next level. There is no use of a gap or smallness at any point.

### 13.35 Room, denominators and order of the estimate

**PROVED.** We give the details needed when \(d\) grows. In the conversion of §§13.33–34 an application at well separated positions produces a finite list of requests at smaller separations. All path requests can be made in parallel as sums. The following observations quantify this statement.

* Use the maximum coordinate distance of base sites on a lift, comparable to link graph distance up to universal multiplicative and additive constants, by the coordinate-step construction in §13.11. Given \(q\le C(k+1)\) specified positions separated by at least \(D\) in this metric, \(D\) sufficiently large, extra positions for any one pool, reserve positions, and temporary exchanges can be put at mutual and existing distances at least \(D\) within an enlarged box of side \(C_k(H+D)\), where \(H\) bounds the original diameter. For example use a line beyond the largest first coordinate, with step \(2\lceil D\rceil\). Only \(2h+1\) pool members are needed in (142). Keep the other fixed slots apart from the entire pool. Auxiliary slots can be moved to fresh positions before taking a derivative at a previously used site.
* To compare at two free sites keep all **other** fixed sites forbidden. Follow coordinate paths between the free sites, detouring around cubes of radius \(\lfloor D/4\rfloor\) about the forbidden sites along the faces of the cubes. The cubes and their one-step enlargements are disjoint for large \(D\). A coordinate segment crosses each cube at most once, and any two boundary sites can be joined there by \(O(D)\) coordinate steps since at least two directions are available. A coordinate path can be realized by links sharing faces as in §13.18, with at most a constant displacement and number of additional steps per site. Thus the comparison uses \(O_k(H+D+1)\) steps at distance at least \(D/10\) from the fixed sites. For derivatives and the neighbors in the radial rule keep a constant extra margin. The comparison of two values of \(Z H\) is a **sum** of adjacent differences. In the two-plane test each difference is obtained from a bounded local word on the angular errors with one local division. No derivative is transported through the length of the path. For higher primes first write \(D_l H\equiv c g_l\) with the common \(c\), then use the curl for \(c\); only a fixed number of such operations is used per (141). Coherence of a choice of reference is obtained by comparing both choices to the same fresh position. Comparisons at nearby free sites need separation from the stationary sites only, not from one another.
* In particular, for (142) one can represent every \(b_J\) or every \(W_z D_{m,J}\) with auxiliaries outside the whole pool. For two representations in one comparison first move each to fresh positions outside both lists. Move one slot at a time, with all slots that remain stationary at that move avoided. This also works if a position in one list coincides with a different position of the other. Only the mutual separations in each actual list matter. For radiality on the path, apply the earlier level with the free site at the current path link; no other path link has to be treated as a simultaneous slot. For \(W_z D_{m,J}\) near a previously occupied auxiliary site use the same comparison before differentiating, then a pool avoiding \(z\).
* For fixed \(k\) the number of **successive** uses of these constructions on any one term is bounded by a number depending only on \(k\). To see this, in one conversion (142) at the start uses the radial rule on \(Y_J u\) directly from (140). At increasing \(m\), motion uses the previous radial equations, the new radial equations use the preceding commutation and motion, and the new commutation uses just these and (141). The final descent uses only the commutation equations. A shifted passive slot at a commutation uses the already obtained same-level equations on that slot choice. Thus substituting earlier identities gives a finite expression tree of depth bounded in terms of \(p\) alone when a path sum is counted as one level. An adjacent difference uses only the original angular errors for that invocation of the radial rule. Differentiating a previously obtained identity adds the indicated orders to its word length, irrespective of the number of summands. There are just \(k\) conversions. In particular passive displacement is bounded in terms of \(k\). All local uses have spare room by starting at separation \(C'_k(d+1)\) with \(C'_k\) sufficiently large, allowing a factor, for example 100, in separation for each successive construction. Boxes enlarge by at most a factor depending on \(k\) each time. Periods at least \(C_k m_d\) suffice after increasing the constant to cover these lifts.

Start the proof of (138) with final time distance \(\lceil C''_k(d+1)\rceil\) chosen for this room. Its \(M\) is bounded by \(C_k m_d\) by the explicit recurrence. In each terminal \(k\)-derivative leave \(k-1\) slots passive and apply the conversion with \(p=1\). Then leave \(k-2\) passive and convert one angular and one full slot using \(p=2\). Continue to \(p=k\), commuting only separated factors. On a terminal derivative of \(Lf\) no conversion is needed. This expresses every desired entry of \(df\) by words on \(D_l Lf\) and the angular products \(Y_J f\) of (139). All conversions together add orders bounded in terms of \(k\) and multiply term counts by at most \((C_k m_d)^{C_k}\) before expanding outer words. These bounds follow from the finite depth just established, the length of each path sum and the fixed pool left inverses. There is no product of the denominators of a whole path.

**Estimating the words.** All divisions in these conversions use the individual local polynomials of §13.18 or the finitely many nonzero choices of \(y_i\) specified at (142), removing powers of \(\beta\). They have bounded degree and support, each nonzero on a fixed product of spheres. Thus (57) applies individually. For each output use a smooth cutoff which is zero when any required absolute polynomial value is below \(t\) and one if all exceed \(2t\), multiplying the separate cutoffs. One can include every translate of every type in the \(C_k m_d\) neighborhood. There are at most \(C_k m_d^4\) such factors. Conjugate one test component to conditional Haar on the **fixed support of a single factor** as in §13.18. The summed high-frequency cost through one derivative is \(C\beta^C\|df\|^2\) per relative placement on the low band, by (7) and the bounded drift on that support. The low-frequency cost on the sublevel is \(C N^C t^\gamma\|df\|^2\) by (57) and §12.1. A union bound thus costs at most
\[
      C_k m_d^4(N^{C_k}t^{\gamma_k}+\beta^{C_k}/N^2)\|df\|^2 .
\]
Choose \(N\) and then \(t^{-1}\) polynomially large in \(C_k\beta m_d\) for a loss below \(1/2\). This costs no exponential of the volume in a conditional density comparison.

In pairing with the cutoff times \(df\), use (12) with \(C_k m_d\) letters. The rational coefficients are used only on the support of these tests, with smooth extensions away from it. To check the price, the derivative of order \(j\) of a fixed inverse factor there is bounded by \((C_k(j+1)/t)^{C_k(j+1)}\) by Leibniz. Cutoffs through order \(n=C_k m_d\) can be made with derivative bounds \((C(n+1)/t)^{Cj}\) at positive orders \(j\le n\): convolve a step with \(n+1\) probability boxes of widths \(t/(C(n+1))\) and a final smooth probability kernel of comparable width, placing each derivative on a different box. Apply to both signs. Use \(n\) large enough for twice the word length and the final adjunctions. Each differentiated cutoff factor costs one choice out of \(C_k m_d^4\), while undifferentiated cutoff factors cost at most one. Moving \(L\) through a cutoff differentiates at most two factors and sums only over the same support. Thus the counting of (12), including the two free final derivatives used in the adjoint estimate, is within \((C_k\beta m_d)^{C_k m_d}\). Absorb the factor \(2^{k-1}\) from \(\log m_d\) into \(C_k\).

Each terminal angular test after all \(k\) adjunctions has zero mean on every individual direction, conditional on its staple angle and all other links, as in §13.18. Each \(Y_i\) annihilates functions of the retained data and the adjoints commute across the separated sites. Collecting the last derivative as a divergence for each color works exactly as for (138), writing \(Y_i\) as its frame combination before that adjunction. The color count and all placement multiplicities are polynomial in \(m_d\) at fixed \(k\). For the upper bound within a color use the single-link bound and the fact that the angular losses are bounded by the full-link losses on this conditional product. The same argument extends above the band. This proves (139). The denominators, cutoffs and passive commutations are needed only for the lower bound.

### 13.36 A loss for the original nearby pair when only a bounded number of remote links are withheld

**PROVED.** We can use the two-slot and three-slot calculations differently. This is an upper bound on the **predictable part** of the original angular reading, with the rest of the field revealed except for a sparse list. It does not require measuring a change to a whole slab.

Use \(s\) sufficiently large and periods \(\ge C(s+1)^2\). Partition each coordinate into intervals of lengths between \(\ell\) and \(2\ell\), with \(\ell=\lfloor c_0 s\rfloor\) for an absolute sufficiently small positive constant. Use the product corners as a deterministic grid. Take all nearby pairs \(p\) of (106), increasing the absolute \(R_0\) as needed. Write
\[
 U_p=(I-E_{p_1})(I-E_{p_2}),\qquad
 A(f)=\sum_p\|U_p f\|^2 .
\]
For each \(p\) omit only links in fixed-radius cubes about grid points, at time interval distance from \(p\) between \(s\) and \(C_1s\), and spatial base distance at most \(C_1s\) from \(p\). Distances to the pair take the nearer endpoint. Denote the list by \(D(p)\), and conditional expectation given **every other link** by \(P_p^0\). The cube radius and \(C_1\) are sufficiently large absolute constants. Then
\[
 \begin{split}
 |D(p)|&\le C,\qquad |\bigcup_p D(p)|\le C V/s^4,\\
 \boxed{\quad \|df\|^2
  \le K_s\left(\|Lf\|^2+
       \sum_p\|(I-P_p^0)U_p f\|^2\right).\quad}                  \tag{146}
 \end{split}
\]
Here \(V\) is the number of vertices and \(K_s\) has the order in (127) with enlarged constants. This is for the original invariant scalar. By orthogonality the sum is precisely \(A(f)-\sum_p\|P_p^0 U_p f\|^2\). Thus for \(\|Lf\|^2\le\|df\|^2/(2K_s)\),
\[
       \sum_p\|P_p^0 U_p f\|^2
               \le (1-c/K_s) A(f).                              \tag{147}
\]
We used \(A(f)\le C\|df\|^2\) by bounded degree. The constants are independent of the size, the coupling and the placements within the stated partition rule. There can be a large absolute number of links on one list. The point is its independence of \(s\).

**Proof.** Use the word construction for (127) at \(4s\). On a terminal pair \(D_i D_j f\), move the second slot to the eight-link star at a grid point within \(C\ell\) of \(j\), with the first slot passive. Here is the verification of that movement. Starting with a star, fill to distance \(C\ell\) by the linear-depth vertex and square construction of §13.21. The depth bound can also be seen by induction on the sum of absolute starting coordinates in an orthant. For a link pointing away from the origin, if another coordinate is nonzero, the two known links at the start one step back in that other coordinate complete its face. At an axis site obtain all transverse links this way before using the vertex rule on the outward axis link. Hence at most two rounds per unit of coordinate sum suffice.

Use that construction on \(D_i f\). All its active vertex identities hold. For the face rule (3)–(6) the source \(L D_i f\) in an innermost differentiated error equals \(D_i Lf\) minus the commutator in (137). Every such source term has a derivative on a **listed input link** of that face. Active derivatives commute with the distant coefficient, so the new terms are just listed entries with a shifted passive slot, possibly with outer derivatives. In detail, expanding the nested brackets gives a term with all input derivatives on \(L D_i f\), plus terms with \(L\) on a nonempty word of input derivatives of \(D_i f\). In the latter use the innermost input as the earlier entry. The subtractions on the left of (3) are on listed entries as well. Thus this is a genuine induction on rounds, with passive displacement at most a constant per round. Each branch costs \(C(\ell+1)\) letters and at most \((C(\ell+1))^{C(\ell+1)}\) choices. Make \(c_0\) small so the original distance \(4s-2\) in time permits all shifts and still leaves separation greater than \(2s\). Spatial distances remain \(O(s)\).

Now take the displaced first slot as active and the star slot as passive. Apply (136) once at a **fixed** sufficiently large separation, then the two conversions of §§13.33–35 with \(p=1,2\) on the new nearby pair. In this use keep all auxiliary sites and paths within an absolute distance of the active column. The remote slot is already outside this entire construction and needs no path to it. The conversions concern only the two active indices. We are left with
\[
                     Y_{p_1}Y_{p_2} D_j f,\qquad j\in D(p),
\]
and the ordinary differentiated source errors. Both the displacement from the star and the new pair diameter are bounded by absolute constants. Packing gives the cardinality bounds in (146).

Test as in (139). The order is \(C(s+1)^2\) and all required cutoffs are on individual fixed-size factors in the \(C(s+1)^2\) neighborhood. The last three adjunctions give a test centered at both directions and in the full conditional link \(j\). It therefore pairs with \((I-E_j^{\rm link})U_p f\), whose norm is at most \(\|(I-P_p^0) U_p f\|\) by nesting. There are only boundedly many choices of \(j\) per \(p\). Summing and treating the high band as in (139) proves (146). Equivalently, \(P_p^0\) commutes with \(U_p\) here by conditional independence. No action constraint on the withheld links has been asserted. Only the two observed angular changes are required to preserve it.

### 13.37 What this removes on the late, unmodified response

**PROVED.** The split also holds **within** the exterior rate test up to a quantified error. Put \(A_t=A(h_t)\), \(h_t=e^{-tL}(G-EG)\), and take \(G\) invariant. Set \(F_p\) here to all links further than \(\rho\) from pair \(p\), with \(\rho\ge C_2 s\) so large that \(D(p)\) and its one-step neighborhood are disjoint from \(F_p\). Use \(\Pi_p\) for rates in \([0,\tau]\) of the actual conditional diffusion on \(F_p\) as in (87). We use **individual** \(U_p\)'s, without the earlier-pair products in (118). They have bounded multiplicity. Because the conditional laws on \(F_p,D(p)\) and the two endpoints factor given the rest, \(U_p,\Pi_p,P_p^0\) commute. Define
\[
 \begin{split}
 B_t&=\sum_p\|\Pi_p U_p h_t\|^2,\qquad
 B_t^0=\sum_p\|P_p^0\Pi_p U_p h_t\|^2,\qquad
 B_t-B_t^0=\sum_p\|(I-P_p^0)\Pi_p U_p h_t\|^2 .
 \end{split}
\]
By (85) with \(u=dh_t\),
\[
 \int_T^\infty (A_t-B_t)\,dt
       \le C\tau^{-1}(T^{-1}+\beta/\rho^2)N_G^2.                 \tag{148}
\]
Indeed use the conditional spectral estimate above \(\tau\), commute each exterior derivative through \(U_p\), and bound the angular difference at one endpoint by its full derivative. There are boundedly many pairs per endpoint. On any interval \(0<T<T'\), integration of (146) then gives
\[
 \boxed{\begin{split}
 \int_T^{T'} (B_t-B_t^0)\,dt
 &\ge {\|h_T\|^2-\|h_{T'}\|^2\over 2 K_s}
       -{\|dh_T\|^2-\|dh_{T'}\|^2\over2}
       -\int_T^{T'}(A_t-B_t)\,dt .
 \end{split}}                                                     \tag{149}
\]
This uses \(-\partial_t\|dh_t\|^2=2\|Lh_t\|^2\). In particular the errors telescope or integrate once on consecutive intervals. There is no inverse diffusion moment in this inequality.

For a unit-variance mark with \({\rm sd}\,E[G\mid X]\ge a>0\) across distance \(R\), take \(\beta=O(\log R)\) and
\[
 0<\epsilon<1,\quad T=R^{2-\epsilon/4},\quad
 \rho=\lceil R^{1-\epsilon/8}\rceil,\quad\tau=R^{-2+\epsilon},
 \qquad s=\lfloor(\log R)^{1/3}\rfloor .
\]
Assume the period condition in (146). By (30) with \(H+mI\), \(m=R^{-2+\epsilon/8}\), and the first step of (40), \(\|h_T\|\ge a-2e^{-c R\sqrt{m/\beta}}-mT\ge a/2\) eventually. Since \(K_s=R^{o(1)}\) and \(\|dh_T\|^2\le 1/(2eT)\), (148) costs \(O(R^{-3\epsilon/4}\log R)\). Taking \(T'=\infty\) gives
\[
   \int_T^\infty(B_t-B_t^0)\,dt\ge c_a/K_s,\qquad
   \int_T^\infty B_t^0\,dt\le
         (1-c'_a/K_s)\int_T^\infty B_t\,dt.                        \tag{150}
\]
For the last inequality use \(\int_T^\infty B_t\,dt\le C\). Thus a fraction at least \(R^{-o(1)}\) of the retained response cannot be predicted even given the whole field except boundedly many chosen links per pair, at a distance tending to infinity in lattice units. Prediction from all links **within** time distance \(s/2\), or all links outside the indicated remote time bands, can do no better. On an invariant scalar band \(L\le m\) the same loss holds without the prediction premise, relative to \(\|df\|^2\), whenever
\[
                K_s[m+C\tau^{-1}(m+\beta/\rho^2)]\le1/2
\]
by the unintegrated version of (148). The exact constant part for a diffusion resampling the small set \(D(p)\) is removed by \(I-P_p^0\). The constant part for the **much larger distance cutoff** \(F_p\) can still depend on \(D(p)\), and may pay the entire lower bound. These two constants must not be identified.

## 14. Evidence, scope and sources

**Evidence status.** PROVED in this file means an author proof on paper under the stated finite-law hypotheses. The controls in §§9, 13.20 and 13.23 test different implications. Neither a second model nor a proof checker has certified the argument. No result here relies on floating point, a fitted exponent, or Monte Carlo. I did not run a continuum comparator, a simulation or a repository test suite. I used the local physics-loop and no-go-discipline guidance for keeping the claims and controls separate. No repository workflow was run. The local job files are the only outputs.

[grid.py](work/grid.py) enumerated all squares independently of the coordinate-sum proof for four-cubes of sides 1 through 6, and explicitly checked the intersections and cardinalities of the modular families for odd moduli 3 through 13. [The log](work/grid.log) records the results. These are exact finite examples, with no implication for untested sizes. [Sparse.lean](work/Sparse.lean) contains only finite algebra, including the central signs, power sum, radial and angular algebra, part of the pole comparison, the scalar product calculation and several cancellations in §11. **Unrun** because Lean is unavailable. It does not formalize the analytic estimates, the geometric rank argument or the lattice proof. [sources.sha256](work/sources.sha256) gives the fingerprints of the principal local inputs. The TSV was queried for the inputs and outputs of the calculations, without a separate sweep of the newest entries.

[star.py](work/star.py) independently enumerates actual faces and the adjacent-link sets used at (98)–(100). On each of periods 8, 9 and 12 it tested 120 ordered choices with 96 alternative paths, found 1,512 terms beyond distance two in the counted first sum and checked 48 outer-vertex incidences. [Exact log](work/star.log). [grow.py](work/grow.py) enumerates both closure rules simultaneously without using the coordinate-order proof of §13.21. The [log](work/grow.log) gives full coverage in 3, 8, 13 and 18 rounds on cubes of radii 1 through 4. The integer checks are finite examples only. [Interaction.lean](work/Interaction.lean) supplies additional finite scalar algebra for (68), the contrast, cutoff cost, (100), (111)–(116), the growth rounds and absorption. **Unrun.** It does not certify the differential module, the finite stencil existence argument, spectral estimates or field claims. The local physics-loop repository checklist was absent here. No repository workflow or review was undertaken.

### Directly read for statements and context

* Arthur Jaffe and Edward Witten, [Quantum Yang–Mills Theory](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6), §4, p. 6, problem statement and mass gap. Read the relevant passage. The opening prompt is my own reconstruction, not a quotation or endorsement by the named experts.
* OpenAI, [Wilson Yang–Mills comparators](./_releases/OpenAI-YM-20261104/README.md), “What the comparators verify”, lines 1–15. Read the local description of the scope, including the explicit gap and uniqueness exclusions. I have not certified the claims of the release.
* Local research sessions, [Found by the parallel sessions](drafts/push/README.md), items 1, 56, 61, 62, 78, 82–87, for problem selection and provenance. The following links identify the authors by the local session records, with no inferred human attribution. I read the indicated passages, not the entire long files.
* Session 2719, [What can be bounded before exponential decay?](drafts/push/2719.md), §§2.1–2.4 including (5), (8)–(10), §3.2 (15), §6.1 (30) on predictions of two moving walls, §14 (57). Session 2722, [Check of the one-form bound (57) of 2719.md](drafts/push/2722.md), §§3, 7. Mixed differentiation, divergence bookkeeping and the fixed-box control. The mixed word argument for growing lists and the scalar estimate in this file give their own proofs.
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


### Additional sources for §13

I read the local cards listed here, and the attributed works are leads through the record. I consulted the arXiv title and abstract pages for author metadata and the scalar QED repository description. I did not use any unverified estimate from the papers. The formulae for the Wilson law, the mixed upper and lower bounds and the conjugated Gaussian calculation are derived in this file.

* [Exterior response](./_math-tools/tools/exterior-response.md), “Statement” and “Limits”. Matthias Schlottbom, [Convergence of diffusion synthetic acceleration in several space dimensions](https://arxiv.org/abs/2612.40690), Lemmas 3.1–3.2, 3.7 and Theorems 2.5, 3.9. I tested the comparison of a restricted response with the minimum exterior energy in §13.1.
* [Smoothing inverse](./_math-tools/tools/smoothing-inverse.md), “Why it works”, finite-power variant. Zhong Tan, Yucong Wang and Yunshun Wu, [Global well-posedness for the no-slip Navier–Stokes equations in a half-plane with measure-valued initial vorticity](https://arxiv.org/pdf/2612.40261v1#page=13), §3, Lemmas 3.2–3.3 and (3.13), pp. 13–15. The iteration at (70) uses a finite expansion only.
* [Exterior primitive](./_math-tools/tools/exterior-primitive.md), the zero-moment correction in “Why it works”. OpenAI, [Quantitative Near-Kerr Evolution and Generic C² Future Inextendibility](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Quantitative-Near-Kerr-Evolution-and-Generic-C2-Future-Inextendibility-September-23-2026/paper.pdf), Appendix D, exterior right inverse and §9, protected correction. Context for local primitives. The coordinate integral in §13.4 has no asserted gain of a derivative.
* [Averaged end flux](./_math-tools/tools/averaged-end-flux.md), “Why it works”, integration of a cutoff error. Žan Bajuk, [Area formula and uniqueness for non-compact curve shortening flow](https://arxiv.org/pdf/2612.41310#page=15), §5, Proposition 5.2, Lemma 5.3, Theorem 5.4 and Appendix B, Proposition B.2. Context for integrating a leakage estimate. The positive energies in (85)–(89) supply their own bounds.
* [Determinant tour](./_math-tools/tools/determinant-tour.md), “Statement” and “Limits”. M. Goldstein and A. Guevara, [The mass gap of the three-dimensional Higgs models](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/paper/mass_gap_abelian_higgs_3d.pdf#page=34), Lemma 8.3, p. 34, and [repository attribution](https://github.com/marikgoldstein/qed3-mass-gap). Used the question about summation over separated changes, without the determinant formula or its inverse decay assumption.
* [Extreme layer](./_math-tools/tools/extreme-layer.md), “Why it works” and the Yang–Mills warning on coincident characters. Z. C. Tu, [Absence of Finite-Range Additive Conserved Quantities in the Three-Dimensional Ising Transfer Matrix: A Lorentz-Geometric Approach](https://arxiv.org/pdf/2612.32158#page=6), Theorem 1 and Lemmas 3–6. The exterior subtraction motivated (98). The competing-path derivative, four-row completion, row curl and third radial derivative here are separate Wilson calculations.
