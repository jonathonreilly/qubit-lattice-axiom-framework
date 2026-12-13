OpenAI gpt-6.3-astra, persistent (Codex persistent mode), row 2459, not an audit.

# Do two distant slabs forget a relative shift?

## Question and conventions

**CITED** (BRIEF.txt, “SETTING” and “THE TARGET”, appendix A, lines 7–30). I use the time circle of length \(P\), the mesh \(d_m^{-1}\), and the half-period translation \(S\) in the first spatial coordinate. Links are selected by base point, including outgoing time links. Write \(A,B\) for the ordered arrays in the two slabs, identifying their coordinate sets by time translation. My convention is \(d_{\rm TV}(\mu,\nu)=\sup_D|\mu(D)-\nu(D)|\) for probabilities.

**PROVED.** For a field invariant under the simultaneous spatial shift of both arrays, \(q\) and \(S_2 q\) have identical marginals. Indeed the first array is untouched, and for the second the simultaneous shift gives exactly its translated law. The condition on the joint law does not force independence. For example two copies of the same nonconstant random spatially constant array are unchanged even by separate spatial shifts. This is a logical example, with no assertion of Wilson realizability.

## What is used from the construction

**CITED** (all Lean references below are relative to [the pinned tree](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM), treated here as unrefereed source for definitions). The normalized plaquette price is
\[
s(u)=1-D^{-1}\Re\operatorname{tr}u=\tfrac12 a(u)^2,\qquad 0\le s\le2,
\]
where \(a\) is the normalized Hilbert–Schmidt chord and \(D\) the representation dimension (Gauge/MatrixGroup.lean 76–82, 115–150, 190–198). Wilson/Law.lean 24–29, 55–59, 74–89 gives the weight \(\exp(-\beta\sum_\square s(U_\square))\) against independent probability Haar links, divided by its integral.

**CHECKED by the author against the pinned definitions.** Lattice/Scale.lean 21–35, 60, 108–123 and RG/History.lean 54–81, 88–119, 192–231 use one schedule, a strictly increasing sequence of permitted periods, and an actual parameter \(\beta_{N,p,m}\) in the band \([b_m/2,2b_m]\) for \(m\le N\), where \(N=N_*\) and \(P\) is the \(p\)-th period. The top Wilson parameter in “starts” is \(\beta_{N,p,N}\). Equality to \(b_N\) is not in that clause. The calendar value is fixed at a given level, while equality to \(\bar\beta\) is imposed at level zero by “reaches”. The results using the block kernel and the top Wilson law work also with the literal top parameter \(b_N\) in BRIEF.txt 10. Any use of the additional represented-density assumptions is identified separately. No existence proof of the history is being invoked here. The [upstream README](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/README.md#L5-L15), lines 5–15, expressly leaves the mass gap open.

### Finite physical dependence of the block maps

**PROVED.** Put \(m=m_*\) and define
\[
R_m=\sum_{j=m}^\infty \frac{J(j+1)+4}{d_j}.
\]
This is finite and tends to zero as \(m\to\infty\). Indeed \(J(j+1)\le J(m+1)+(j-m)\) and \(d_j\ge 3^{j-m}d_m\) by RG/History.lean 88–95 and Lattice/Scale.lean 21–35. No extra condition S is needed for this fact.

At step \(j+1\to j\), take one coarse positive bond of base \(x\). Its two frames read the fine boxes of radius \((J(j+1)+3)l_j\) about the two embedded endpoints. Coordinate-order routes stay in the box of their endpoints by Lattice/Box.lean 13–16, 33–44. The score uses only such routes. On the minimizing branch uniqueness makes the minimizing frame a function of just this box. The alternative uses the internal faces and internal bonds of the same box. Connector paths run straight for \(l_j\) steps between corresponding points of the endpoint boxes. This includes even predictor tags of zero weight. Hence all fine reads, including endpoints, are within physical max-distance \((J(j+1)+4)/d_j\) of \(x\). See RG/Patch.lean 44–55, 93–115, 123–179, RG/Block.lean 25–67 and the embedding in Lattice/Subdivision.lean 17–27.

There is one random tag per site shared by incident bonds. Given the input field the frame tags are independent, the predictor tags are conditionally independent given the frames, and the output noises are independent given these tags and the field. This follows by multiplying the factors in RG/Block.lean 42–67. The tag sums are one by the nonempty fallback and normalized weights (RG/Patch.lean 79–91, 137–145, 165–179). Right Haar invariance normalizes each translated noise. The finite branch choices are Borel, since the minimizers on the open branches are unique minima of continuous scores on compact spaces, hence continuous there by the subsequence criterion, and the other choices have finite Borel tests. See also RG/Measurable.lean 38–144. Thus different sites, bonds and steps can be sampled with separate random inputs, reusing the same frame tag at each occurrence of its site.

Induction and the triangle inequality now put the entire input for each slab in its \(R_m\)-enlargement at the top, with all intermediate random inputs in the same physical enlargement. For sufficiently large \(P\) the two enlargements are disjoint. Conditional on the top field the two output arrays then have a product law \(K_A\otimes K_B\), each kernel reading only its own enlarged window. Disjointness is used for the **random inputs**, not to declare independent any two pieces of the Wilson field.

**PROVED.** These window kernels intertwine spatial translation by \(P/2\). Indeed RG/History.lean 111–125 gives simultaneous equivariance of each entire step, and the embedding respects the physical shift. To pass to a window marginal, extend its fine input arbitrarily, translate the extension, and use the read bound to remove the extension again. Full signed-coordinate and gauge symmetry of the unconditioned blocked field follow by the same induction, since plaquette prices and product Haar are invariant at the top, and arbitrary gauges on embedded sites extend to all sites. For the top symmetries compare Wilson/Symmetry.lean 19–69, 90–101. The step push of the unnormalized density preserves mass by integrating in the output variable first. Consequently the pointwise equalities in RG/History.lean 167–174, 214–218, 225–231 really do give the normalized probabilities used here.

Write \(Q\) for the top law restricted to any two disjoint full spatial time windows containing these reads, with endpoints chosen sufficiently far out to include all the required links. Then
\[
 d_{\rm TV}(q,S_2q)\ \le\ d_{\rm TV}(Q,S_2Q).                         \tag{1}
\]
Indeed \(q\) and its translate are the images of the two top laws under the same product kernel. Testing an event after the kernel tests a function taking values in \([0,1]\) before it, and layer cake gives (1).

**PROVED.** At fixed \(m,P\) the blocked two-window densities for \(N>m\) are relatively compact in uniform norm, hence in total variation. They are mixtures of translates of the last product noise, with parameter in the fixed compact band at \(m+1\). Joint continuity in parameter, output and centers on compact spaces, and positivity of the normalizing integral, give uniform equicontinuity and uniform finite upper and positive lower bounds. Apply Arzelà–Ascoli. This observation allows a limsup at fixed \(P\) to be realized at a subsequential density. It gives no uniform control as the number of links grows with \(P\).

## The two gaps and the spatially odd part of transfer

### A positive operator at the Wilson level

**PROVED.** Keep the top parameter \(\beta=\beta_{N,p,N}\) fixed in all auxiliary boxes (likewise for the literal choice \(b_N\)). For a spatial three-torus let \(x,y\) be spatial link arrays with product Haar measure \(dx,dy\). Write \(V(x)\) for the sum of spatial plaquette prices and \(M(x)=\exp[-\beta V(x)/2]\). With \(u\) an array of temporal links, equivalently a site gauge, put
\[
 C(x,y)=\prod_{e\ {\rm spatial}}\exp[-\beta s(x_e y_e^{-1})],
 \qquad T(x,y)= M(x)M(y)\int C(x,u\cdot y)\,du .
\]
The gauge action is \((u\cdot y)_{vw}=u_v y_{vw}u_w^{-1}\). Multiplication around a temporal plaquette gives precisely the price in this formula, up to conjugation or inversion. In a cyclic product each spatial weight occurs in two halves. Hence the partition function for time length \(r\ge2\) in lattice steps is \(Z(r)=\operatorname{Tr}T^r\). For clarity, \(T\) is Hilbert–Schmidt by its bounded kernel and the trace identity follows by splitting the cycle into two paths and integrating the product of their kernels.

The operator is self-adjoint and positive semidefinite. In fact one factor of \(C\) is a positive constant times \(\exp(\beta\langle x_e,y_e\rangle)\) for the real matrix inner product \(D^{-1}\Re\operatorname{tr}(xy^*)\). Its power series is a uniformly convergent sum of positive tensor kernels. Products preserve this property. Simultaneous gauge invariance of \(C\) implies that it commutes with the orthogonal projection given by Haar averaging over site gauges. Inserting this projection and multiplying on both sides by \(M\) gives \(T\). Its continuous kernel is strictly positive. The compact spectral theorem gives a top eigenvalue \(\lambda_0>0\). Taking absolute values in its Rayleigh quotient shows a real top eigenfunction has a fixed sign, since otherwise the quotient strictly increases. The positive integral kernel then makes the nonnegative eigenfunction strictly positive. Two such eigenfunctions cannot be orthogonal, so \(\lambda_0\) is simple. The same argument works in **each** coordinate direction on a rectangular torus.

For time transfer let \(S\) also denote the spatial half-shift acting unitarily on slice functions. It commutes with \(T\), is an involution and fixes the positive normalized top eigenfunction by simplicity. Define, for \(r\ge1\),
\[
 E_r=T^r(I+S)/2,\qquad O_r=T^r(I-S)/2.
\]
Both operators are positive semidefinite. Pointwise \(E_r(x,y)>0\), \(|O_r(x,y)|\le E_r(x,y)\), since their kernels are the half-sum and half-difference of \(T^r(x,y)\) and \(T^r(x,Sy)\). Define \(Z_+(r)=\operatorname{Tr}E_r,\ Z_-(r)=\operatorname{Tr}O_r\) for \(r\ge2\). They sum to \(Z(r)\). Their difference is the partition function obtained by closing time with the spatial half-shift, by the same path integration. In particular \(Z_-(r)\) is a nonnegative trace, possibly zero. No claim about positivity of the entries of \(O_r\) is needed.

### A comparison without a count of slab observables

**PROVED.** Put \(n=P d_N\). Choose integer \(k=\lceil(P/16+R_m)d_N\rceil+1\). For large enough \(P\), uniformly in \(N\ge m\), the first observation window runs from slice \(-k\) to \(k\), with all spatial slices inclusive and all temporal bonds between them. Translate by \(n/2\) steps for the second. The extra step covers outgoing boundary links. Write \(h=2k\) and \(g=n/2-h\), so \(2g\ge n/2\) for sufficiently large \(P\), and \(g/d_N\) differs from \(3P/8\) by an amount bounded in terms of \(m\). For these windows of the **unblocked** field let \(\delta_{\rm w}=d_{\rm TV}(Q,S_2Q)\). Define
\[
 I_g=\int |O_g(x,y)| E_{n-g}(y,x)\,dx\,dy.
\]
Then
\[
 \boxed{\quad
 \frac{2Z_-(n)}{Z(n)}
 \ \le\ \frac{I_g+Z_-(n)}{Z(n)}
 \ \le\ \delta_{\rm w}
 \ \le\ \frac{2 I_g}{Z(n)}
 \ \le\ \frac{2\sqrt{Z_-(2g)\,Z_+(2n-2g)}}{Z(n)} .
 \quad}                                                        \tag{2}
\]
Only the upper bounds transfer immediately to \(q\).

To prove this, use successive endpoint slices \(x,y,z,w\) in cyclic order, with the two windows running from \(x\) to \(y\) and from \(z\) to \(w\). Write \(H=T^h\). The internal path weights, including the temporal links, are unchanged by shifting an entire window. Their endpoint integrals are \(H(x,y)\) and \(H(z,w)\). After integrating the gaps the density difference thus has the common internal factor times
\[
 \frac{2}{Z(n)}\,[O_g(y,z) E_g(w,x)+ E_g(y,z) O_g(w,x)].
\]
The absolute value may be taken before integrating the common nonnegative factor. Let \(dL=H(x,y)H(z,w)E_g(y,z)E_g(w,x)\,dx\,dy\,dz\,dw\), and let \(a=O_g(y,z)/E_g(y,z)\), \(b=O_g(w,x)/E_g(w,x)\). Consequently
\[
 Z(n)\delta_{\rm w}=\int|a+b|\,dL,\qquad
 \int|a|\,dL=\int|b|\,dL=I_g,\qquad \int ab\,dL=Z_-(n).
\]
These follow from operator composition, since \(H E_g H=E_{n-g}\). The last two inequalities of (2) use the triangle inequality and Hilbert–Schmidt Cauchy–Schwarz, including \(O_g^2=O_{2g}\).

For the lower bounds split each \(H=T^k T^k\) at its middle slice. Conditional on the two middle slices \(u,v\) under the normalized enlarged measure \(L\), \(a,b\) are independent and identically distributed. In fact the first pair \(y,z\) has weight \(T^k(u,y)E_g(y,z)T^k(z,v)\). The pair \(x,w\) has the same weight by symmetry, and \(O_g/E_g\) is symmetric. Put \(f_t(r)=\operatorname{sign}(r)\mathbf1_{\{|r|>t\}}\). For real \(a,b\in[-1,1]\),
\[
 |a+b|=\max(|a|,|b|)+\int_0^1 f_t(a) f_t(b)\,dt .
\]
The conditional expectation of the integral is \(\int_0^1(\mathbb E[f_t(a)\mid u,v])^2dt\), at least \((\mathbb E[a\mid u,v])^2=\mathbb E[ab\mid u,v]\). The maximum dominates \(|a|\), which in turn dominates \(ab\). This proves (2). In particular \(I_g/Z(n)\) controls the window variation in **both** directions up to a factor two. It retains the shift distinction even when there is a large shift-invariant sector.

**PROVED.** Write \(s_r=\sum_{j>0}(\lambda_j/\lambda_0)^r\) for the excited trace including multiplicity. A useful consequence is
\[
 d_{\rm TV}(q,S_2q)\le 2\sqrt{s_{2g}(1+s_{2g})}.                 \tag{3}
\]
Indeed \(Z(n)\ge\lambda_0^n\), the odd sector omits the top eigenfunction, and \(2n-2g\ge2g\). A bound only on the first excited eigenvalue does not by itself bound the sum in (3) if the number of low states can grow. The proof of (2) treats an arbitrary joint event, avoiding any extension from separate bounded observables by a dimension-dependent basis expansion.

## One bounded physical box would suffice

**CITED (method only).** The use of a logarithmic partition-function difference, positivity and repeated doubling is suggested by the unrefereed OpenAI preprints [*Sharp mass bounds for the two-dimensional O(4) model*](https://github.com/openai/math/blob/main/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/paper.pdf), §2, pp. 9–12 (scratch/o4.txt 441–616), and [*The canonical massive continuum limit of the two-dimensional O(3) model*](https://github.com/openai/math/blob/main/preprints/The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026/massive-continuum-o3.pdf), §8.2, pp. 70–71 (scratch/o3.txt 3814–3919). The following argument is given in full. No spin-model mixing assertion is imported.

**CITED (prior work on this method).** The higher-dimensional purity test is already in T. Grover, [*Extensions of the Haldane gap proof*](https://arxiv.org/abs/2611.07400), §III, equations (7)–(14) (scratch/grover.txt 184–266). For discussion specifically for Wilson theory see also [Rayn-McLean, §2](https://github.com/HaveMindHive/su2-gap-criterion-note/blob/main/YM_lattice-SU2-gap-criterion-note_v1.3_11-22-2026.md#L26-L31) (dl/turaq/criterion.md 26–31). I treat these as unrefereed and do not claim priority for the criterion. Here it is the sum over all transfer eigenvalues at a **shorter** time, combined with (1)–(2), that gives a joint TV conclusion.

Let \(Z_\beta(\boldsymbol r)\) be the Wilson partition function on the rectangular four-torus of integer side lengths \(r_i\ge 4\) in **fine lattice steps**, using the same probability Haar convention as above. Use \(Z_\beta(L\mathbf1)\) for the cube. Put \(c=2^4\) and
\[
 \Delta_\beta(L)=c\log Z_\beta(L\mathbf1)-\log Z_\beta(2L\mathbf1).
\]
These are auxiliary Wilson integrals at a single fixed \(\beta\), even if the auxiliary periods are outside the schedule. No represented history is assumed on auxiliary boxes. A term in \(\log Z\) proportional to volume cancels identically.

**PROVED, finite-size criterion.** Suppose there are \(M<\infty\), \(0<\eta<2/(c^2-1)\), and an unbounded set of allowed \(P\) such that for each such \(P\) and every sufficiently large \(N\) (onset may depend on \(P\)), some integer \(L\) satisfies
\[
 4\le L\le M d_N,\qquad \Delta_{\beta_{N,p,N}}(L)\le\eta .           \tag{4}
\]
Then the question's half-period estimate holds for **each** fixed \(m\), on a tail of that set. For the literal top specification, replace \(\beta_{N,p,N}\) by \(b_N\) everywhere. In that case (4) can be tested just once per cutoff, independently of \(P\). The premise is a fixed-accuracy test at bounded physical size. Its validity here is unproved.

**Proof.** For the duration of the proof suppress \(\beta\). Write \(D_i\boldsymbol r\) for doubling the \(i\)-th side, \(V(\boldsymbol r)=\prod_i r_i\), \(f=\log Z/V\), and
\[
 p_i(\boldsymbol r)=2\log Z(\boldsymbol r)-\log Z(D_i\boldsymbol r)
                 =2V(\boldsymbol r)[f(\boldsymbol r)-f(D_i\boldsymbol r)] .
\]
In direction \(i\) take eigenvalues of the corresponding transfer and set \(w_j=\lambda_j^{r_i}/Z(\boldsymbol r)\). Then \(e^{-p_i}=\sum_j w_j^2\le w_0\), so \(p_i\ge0\) and \(s_{r_i}\le e^{p_i}-1\). More generally \(f\) is decreasing in each side, since \(Z^{1/r_i}\) is the \(\ell^{r_i}\) norm of this fixed eigenvalue list, decreasing with the exponent by dividing through by the smaller-exponent norm. In particular \(\Delta(L)\ge0\).

Let \(p=p_i(\boldsymbol r)\), \(s=s_{r_i}\). We have \(s_{2r_i}\le s^2\), whence
\[
  p\ \ge\ 1-e^{-p}
   =1-\frac{1+s_{2r_i}}{(1+s)^2}
   \ \ge\ \frac{2s}{(1+s)^2}\ \ge\ 2s e^{-2p}.
\]
Consequently
\[
 p_i(D_i\boldsymbol r)\le2\log(1+s_{2r_i})\le2s^2
       \le\tfrac12 e^{4p}p^2\le p^2\qquad (p\le1/8),             \tag{5}
\]
using \(\log 2>1/2\). The new issue in several dimensions is how to use (5) after other sides have grown.

Set \(\delta=\Delta(L)\le\eta\). Start with \(\boldsymbol y_0=2L\mathbf1\) and double each side once in order to reach \(\boldsymbol y_4=4L\mathbf1\). Put
\[
 B_j=V(\boldsymbol y_0)[f(L\mathbf1)-f(\boldsymbol y_j)].
\]
Then \(B_0=\delta\). For the next direction \(i\), halve its side in \(\boldsymbol y_j\) to obtain \(\boldsymbol z\). Every component of \(\boldsymbol z\) is at least \(L\), so monotonicity gives
\[
 p_i(\boldsymbol z)\le 2^j B_j.
\]
Provided this is at most \(1/8\), (5) gives
\[
 B_{j+1}-B_j=2^{-j-1}p_i(\boldsymbol y_j)
                 \le 2^{j-1}B_j^2 .
\]
Thus
\[
 B_j\le \frac{\delta}{1-(2^j-1)\delta/2}.                         \tag{6}
\]
Indeed the recursion gives \(1/B_{j+1}\ge 1/B_j-2^{j-1}\) for \(B_j>0\), and zero stays zero. The bound (6) justifies each use of (5) inductively, since for \(j<4\)
\[
 2^j B_j\le \frac{c\delta}{2-(c-1)\delta}
       \le\frac1{c-1}\le\frac18.
\]
It follows that
\[
 \Delta(2L)=c(B_4-B_0)\le
 \frac{c(c-1)}{2-(c-1)\eta}\,\Delta(L)^2 = C_\eta\,\Delta(L)^2 .
                                                                    \tag{7}
\]
The threshold on \(\eta\) is precisely what makes \(\rho=C_\eta\eta<1\). Induction gives \(\Delta(2^jL)\le C_\eta^{-1}\rho^{2^j}\).

For \(n=P d_N\ge 2L\) choose \(r=2^jL\le n/2<2r\). The box \((n/2,n,n,n)\) and its time double lie between the cubes of sides \(r\) and \(4r\). Once more by monotonicity,
\[
 p_{\rm time}(n/2,n,n,n)
  \le n^4[f(r\mathbf1)-f(4r\mathbf1)]
  \le c\,[\Delta(r)+c^{-1}\Delta(2r)] .
\]
Now \(2^j>n/(4L)\ge P/(4M)\). Thus the last display is bounded by a constant times \(\exp[-P\log(1/\rho)/(4M)]\). Since \(2g\ge n/2\), \(s_{2g}\le s_{n/2}\le e^{p_{\rm time}}-1\). Equation (3) gives the requested estimate after absorbing the constant by taking any \(0<\kappa<\log(1/\rho)/(8M)\) and sufficiently large \(P\). All constants and this last onset are uniform in the eligible cutoffs. This proves the criterion, including interpolation off the dyadic sequence. \(\square\)

**PROVED, contrapositive.** A failure of the target would imply that for every fixed \(M\) and each such \(\eta\), for all sufficiently large allowed \(P\) there are arbitrarily large \(N\) on which \(\Delta_{\beta_{N,p,N}}(L)>\eta\) **simultaneously** for all integers \(4\le L\le M d_N\). A single large value of this defect does not conversely refute the target. In particular the test charges shift-even excitations too.

## What the observations can see

### Exact reflection of the blocked windows

**PROVED.** Delete the outward time links whose bases are on the last time slice of each observed slab in increasing cyclic time. For large \(P\) every deleted bond has its own terminal site incident to no other observed bond. Gauge transformations at these sites act by independent arbitrary right translations on the deleted bonds alone. Averaging this invariance over Haar gives exactly independent Haar factors, independent even of the retained arrays. Their deletion preserves the TV distance, by marginalization in one direction and reattaching the same independent factors in the other.

Identify the second retained slab with the first by reflection \(t\mapsto P/2-t\), including inversion and the change of base point on time links. This works because the retained time links now have both endpoints in the slab. Reflection commutes with \(S\). Let \(z\) be the pair of top spatial slices at \(P/4,3P/4\), of law \(\pi\). They are genuine lattice slices at every level. Given \(z\), the fine fields in the two halves are independent: each plaquette belongs to one half, apart from spatial terms on the cuts that are fixed. The two conditional laws are mirror images since the reflection fixes the cut data. The enlarged input cones are inside their respective open halves. Step equivariance under the reflection and conditional independence of the block random inputs therefore give a common conditional probability \(K_z\) for the two identified outputs, which are conditionally independent. This argument uses a cut of the **fine** law and does not assume a Markov property for the coarse links.

For \(N>m\) write \(k_z\) for the density of \(K_z\) against the retained product Haar measure \(da\), and \(h_z(a)=[k_z(a)-k_z(Sa)]/2\). Simultaneous spatial invariance makes the even-odd cross terms vanish after averaging over \(z\). In detail, the kernel of the joint density is \(\int k_z(a)k_z(b)d\pi(z)\), invariant under \((a,b)\mapsto(Sa,Sb)\). Projecting it on the odd part in the second variable gives the odd part in both. Thus, with \(\delta=d_{\rm TV}(q,S_2q)\),
\[
 \boxed{\quad \delta=\iint\left|\int h_z(a)h_z(b)\,d\pi(z)\right|da\,db .\quad}      \tag{8}
\]
In particular for every real bounded \(F\), \(|F|\le1,\ F(Sa)=-F(a)\),
\[
 \int (K_z F)^2\,d\pi(z)=\mathbb E_q[F(A)F(B^{\rm refl})]
     \le\delta\le \int d_{\rm TV}(K_z,SK_z)^2\,d\pi(z).             \tag{9}
\]
This follows by integrating (8) with the signed test for the lower bound and moving the absolute value inside for the upper bound. This time the lower bound is for the requested blocked law. An odd witness may for instance be a bounded function of a nontrivial spatial Fourier component of plaquette prices, with the real test chosen odd. No lower estimate on its reflected moment is assumed.

### Reduction to responses of single pairs of bonds under random pins

**PROVED.** There is a reduction at the level of the observed law which retains the half-shift cancellation. It avoids controlling a norm on the tensor product of all slab observables. It needs **conditional** two-bond information, which can be harder to obtain than unconditional two-point decay.

Use the retained arrays in (8), each of length \(K=O_m(P^4)\). Write \(q^+=q,\ q^-=S_2 q\) in these coordinates. Enumerate the two arrays in any fixed orders, \(A_1,\ldots,A_K\) and \(B_1,\ldots,B_K\). For each \(i,j\) pin only the two strict prefixes \(z=(A_{<i},B_{<j})\). This \(z\) is now observed data, different from the cut data in (8). Write \(p^\pm(z)\) for its densities and \(u^\pm(x,y\mid z)\) for the conditional densities of \(A_i,B_j\), with marginals \(u_1^\pm,u_2^\pm\). Always use product probability Haar, including \(dx\,dy\) on the pair. Set
\[
 C^\pm_z(x,y)=\frac{u^\pm(x,y\mid z)}
          {u^\pm_1(x\mid z)\,u^\pm_2(y\mid z)},\qquad
 D_{ij}=\int \min(p^+(z),p^-(z))\,\|C^+_z-C^-_z\|_{L^1(dx\,dy)}\,dz .
\]
There is a constant \(C_m<\infty\), independent of volumes, cutoffs \(N>m\), and the orders, such that
\[
  \max_{i,j}D_{ij}\le C_m\delta,\qquad
  \delta\le C_m\sum_{i,j}D_{ij}.                                  \tag{10}
\]
In particular, uniform exponential smallness of these pair responses in a single choice of orders is **equivalent at the level of positive rates** to the target, with the same ordering of limits. A stronger, purely unshifted sufficient estimate is
\[
 \delta\le C_m\sum_{i,j}\sum_{\epsilon\in\{+,-\}}
       \int p^\epsilon(z)
       \|u^\epsilon(\cdot,\cdot\mid z)-u^\epsilon_1u^\epsilon_2\|_1\,dz .  \tag{11}
\]
Both terms here are ordinary conditional dependence under the actual law, using the shifted order and relabeling for the second. No uniformly good estimate for arbitrarily prescribed, possibly atypical, pins is required.

**Proof.** There are constants \(0<a_m\le1\le b'_m<\infty\) bounding every single last-step noise density below and above, by the fixed parameter band, \(0\le s\le2\), and RG/Block.lean 48–67. Given the fine input and all tags in this last step, the observations are independent translates of that noise. Pinning any other observations simply reweights this mixture. Hence each \(u^\pm\) lies between \(a_m^2\) and \((b'_m)^2\), and the marginal bounds are \(a_m,b'_m\), with no dependence on how much has been pinned. We take the positive conditional versions furnished by density ratios.

For the first inequality of (10), the map \(u\mapsto u/(u_1u_2)\) on these bounded densities is Lipschitz in \(L^1\), by subtracting the quotients and using \(L^1\) contraction of marginals. Further,
\[
 \int\min(p^+,p^-)\|u^+-u^-\|_1\,dz
 \le\|p^+u^+-p^-u^-\|_1+\|p^+-p^-\|_1\le4\delta .
\]
The first estimate follows by subtracting on the smaller common mass, and the last by marginalization.

For the converse, at a complete sample let \(L_{ij}\) be the log density ratio of the two laws on the two **inclusive** prefixes. Thus \(L_{i0}=L_{0j}=0\). Cancellation of the four prefix densities gives the pointwise identity
\[
 L_{ij}-L_{i-1,j}-L_{i,j-1}+L_{i-1,j-1}
       =\log C_z^+(A_i,B_j)-\log C_z^-(A_i,B_j)=:b_{ij}.
\]
A stopped telescoping inequality avoids evaluating a shifted conditional on very unlikely shifted data:
\[
 \min(1,|L_{KK}|)\le
       \sum_{i,j}\mathbf1_{\{|L_{i-1,j-1}|\le1\}}\,|b_{ij}| .
\]
Indeed if all ratios in log have modulus at most one, sum over the full rectangle. Otherwise take a corner with modulus greater than one minimizing the sum of the indices and sum over the rectangle ending there. All strict predecessor tests in this rectangle pass. Since
\(\delta=\mathbb E_{q^+}(1-e^{-L_{KK}})_+\le\mathbb E_{q^+}\min(1,|L_{KK}|)\),
we may average this inequality. On each retained prefix \(p^+\le e\min(p^+,p^-)\). The conditional density of the tested pair is bounded above and the logarithm is Lipschitz on the common compact range of \(C^\pm\). This proves (10). Subtracting one from each quotient and using the lower bounds on its denominator gives (11), after enlarging \(C_m\). Polynomial factors from the number of pairs can be absorbed by decreasing a positive exponential rate. \(\square\)

**PROVED.** The local quantity in (11) has an exact meaning one step up. Let \(W\) denote the level-\((m+1)\) field and last-step tags, and \(k_e(v;W)\) the normalized noise density at \(v\) centered on its predictor for bond \(e\). Then, at two distinct sites or bonds \(e,f\) under the corresponding pinning,
\[
 (u-u_1u_2)(x,y\mid z)
       =\operatorname{Cov}\big(k_e(x;W),k_f(y;W)\mid z\big).       \tag{12}
\]
Indeed the posterior of \(W\) is reweighted by the product of the pinned noise factors and the remaining noises stay conditionally independent. Thus the observables in (12) are uniformly bounded and local at the next finer level, and the pins are confined to the observation windows. Equation (12) is not a decay estimate.

## An unconditional large-field estimate within the represented hypotheses

**PROVED under the represented hypotheses including schedule S** (appendix A 9–30). Here and below “unconditional” within those hypotheses means no infrared mixing assumption. At sufficiently late \(m\), write \(b,H,\tau\) as there, put \(\alpha=c_l\) (the linear clip coefficient), \(l=l_{m-1}\), and \(\Phi(a)=\min(a^2,\tau a)\). For any fixed set \(\mathcal D\) of level-\(m\) plaquettes, uniformly in \(P,N\ge m\) with \(P\) in the schedule,
\[
 \mathbb E\exp\left(\frac{b\alpha}{4}
                  \sum_{p\in\mathcal D}\Phi(a_p)\right)
 \le \exp\{ C\, l^4\log b\,|\mathcal D|\}.                       \tag{13}
\]
In particular, for every \(0<\epsilon<1\), at all sufficiently late levels, for arbitrary sets of sites \(X\),
\[
 \Pr(X\subseteq{\rm flags})\le
                 \exp\{-H^{2-\epsilon}|X|\}.                     \tag{14}
\]
This is a joint estimate, with no separation restriction on \(X\). It also quantifies weak fluctuations of **curvature**. Individual links are Haar by gauge invariance.

**Proof of a global bound.** Let \(V=(Pd_m)^4\), and drop the common vacuum factor, writing the density before normalization as \(\exp(-F)g\). First \(0<g\le1\). Positivity follows pointwise from the history and strict positivity of the noises or bare law. For the upper bound, fix the entire flag set and sum absolute products over disjoint families with inventories partitioning it. Pick a flag. Exactly one label must cover it by its inventory. The sum of absolute bounds over these choices is at most \(\exp(-H^{1/5})\) by (495). After removing its inventory, discarding the incompatibilities with that label can only increase the remaining absolute sum. Induct on the number of remaining flags, starting with one empty product for no flags. The same induction works for any prescribed subset of the flags, summing over inventories contained in that subset. This also justifies the rearrangement even for countably many labels. The relevant definitions are RG/Activities.lean 42–61, 77–85, 102–138 and RG/ActivityBounds.lean 38–63.

The kinetic normalization in RG/PathActions.lean 145–172 gives \(c_d\le1\) by its diagonal identity. Since \(c_l<c_d/16\), the clipped price is at least \(\alpha\Phi(a)\). Rows contribute nonnegative squares even with the keep test. Each nonzero masked monomial of degree \(r\) costs in absolute value at most its coefficient sum times \(\tau^r\): its footprint contains all vertices of each slotted plaquette, transported curvature has norm bounded by chord, and any flag there kills the term. See RG/PathActions.lean 24–48, 71–95, 125–133, 158–172, 197–229, Gauge/Curvature.lean 60–73 and RG/Masks.lean 30–43, 71–79. Signed channels permute the plaquette chord sum. The regular terms have total absolute bound \(V b^{-11/10}\) by the zeroth-order bound. Hence
\[
 F\ \ge\ \tfrac12 b\alpha\sum_p\Phi(a_p)
       -V\left[H^{o(1)}\{b(\tau^3+\tau^4)+\tau^2\}+b^{-11/10}\right].
\]
The bracket tends to zero by \(H=b^{o(1)}\).

For the normalizing integral restrict every link to chord \(\le b^{-1}\). This has prior probability at least \(\exp(-C V\log b)\). Indeed a maximal \(b^{-1}\)-separated subset of the compact matrix group for normalized chord distance has polynomial cardinality in \(b\), by disjoint half-radius balls in the ambient real matrix space. Its \(b^{-1}\)-balls cover the group and have identical Haar volumes. There are four links per site. On this event every plaquette chord is at most \(4/b<\tau\) by the chord triangle inequality, so \(g=1\). Each row has norm at most \(4H^{o(1)}/b\), using the absolute row sums. Together with \(c_d\le1\) and the preceding monomial bounds, \(F\le C V\). This proves a lower bound \(\exp(-C' V\log b)\) on the integral. Combining gives
\[
 \mathbb E\exp\left(\tfrac12 b\alpha\sum_p\Phi(a_p)\right)
                                      \le e^{C V\log b}.          \tag{15}
\]
At the bare level the same proof follows directly from \(s=a^2/2\) and \(\alpha<1/16\).

**Proof of localization of (15).** This step needs reflection across **coarse** planes with a buffer. It need not hold for unbuffered coarse bond observables. In coarse lattice units \(R_m d_m=O(J(m)+1)\) by the geometric sum and slow increment above. The “columns” lower bound in RG/History.lean 36–52 and “logCost” at \(m-1\) in lines 88–109 imply \(\log l\ge J(m)^2\log 2\). Thus \(R_m d_m=o(l)\), while \(l=H^{o(1)}\) by S. Tile by cubes of side \(l\) in coarse steps. The number along each direction is \(P d_{m-1}\), even, so all face reflections and the opposite cuts are lattice symmetries. Keep in each cube those plaquettes with every vertex at distance at least \(\lceil R_m d_m\rceil+2\) from the faces inside the cube. Call them its core. All their top reads and intermediate random inputs are strictly interior by the cone bound.

Let \(Y\) in a cube be the exponential in (15) restricted to its core. All \(Y\)'s are reflected copies, since signed coordinate reflections only permute and possibly reverse or conjugate plaquette holonomies. With \(M_c=V/l^4\) cubes, for any subset \(I\) of them,
\[
 \mathbb E\prod_{D\in I}Y_D
        \le\left(\mathbb E\prod_DY_D\right)^{|I|/M_c}.              \tag{16}
\]
Here is a proof. Cut along any grid face plane and its opposite. Given the two top tangential slices, the two halves have independent inputs and the same law after reflection, just as for (8). Cauchy–Schwarz bounds the square of a pattern expectation by the product for the two patterns obtained by mirroring either half. The same inequality holds after dividing each expectation by the right side of (16), since the counts add. A pattern maximizing this normalized ratio therefore stays maximizing under either mirroring. Starting from a maximizer, in one direction take a longest cyclic run of identical layers. If its length is less than half the side in cubes, mirror at its end copying the half containing the run, at least doubling that length. If it has reached half, copy a constant half. The resulting maximizing pattern is constant along this coordinate. Repeat in the other coordinates, which preserves previous constancies. A constant pattern has normalized ratio one, proving (16).

For any translate of the grid, retain the part of \(\mathcal D\) in the cores, and use \(I\) consisting of the cubes meeting this retained part. Since \(Y_D\ge1\), (15)–(16) bound the exponential moment of this part with coefficient \(b\alpha/2\) by \(\exp(C l^4\log b\,|\mathcal D|)\). Average over the \(l^4\) integral grid offsets. Each plaquette is retained for a fraction tending uniformly to one, since the omitted strips have relative width \(O((R_m d_m+1)/l)\). This fraction is at least half for late \(m\). Jensen applied to the exponential of the average proves (13).

**Consequences.** Markov's inequality applied to (13) bounds the probability that every plaquette of \(\mathcal D\) has chord \(>\tau\) by
\[
 \exp\{-[\alpha H^2/4-C l^4\log b]|\mathcal D|\}.
\]
A flag at a given site has only a fixed number of possible incident plaquette witnesses, and a single witness serves at most four sites. Summing over the choices gives (14), since \(\alpha^{-1},l,\log b=H^{o(1)}\). For a single plaquette Jensen gives \(\mathbb E\Phi(a_p)\le H^{o(1)}/b\), and the chord is at most two on the tail of the last display. In particular \(\mathbb E a_p^2\le H^{o(1)}/b\). This proves the weak-field interpretation used here. \(\square\)

**PROVED.** In particular a chain of flags cannot by itself account for subexponential memory. For example let \(r_m\ge1\) be an integer range in coarse steps with \(\log(2r_m+1)=o(H)\) as \(m\to\infty\). Connect flagged sites at max-distance at most \(r_m\). For any sufficiently late fixed \(m\), the probability of a component of diameter at least \(P d_m/8\) is at most \(\exp(-c_m P)\) for all sufficiently large \(P\), uniformly in cutoff. Indeed it would contain a simple path with at least \(P d_m/(8r_m)\) steps. There are at most \(V(2r_m+1)^{4k}\) paths of \(k\) steps, and each simple path costs at most \(\exp[-H^{3/2}(k+1)]\) by (14). Take the ceiling of the required length and use an initial segment. This covers in particular ranges that grow only as \(H^{o(1)}\). This estimate says nothing yet about transmission through unflagged sites, nor does it make a signed family of forced labels a probability law.

## Conditional separation for the actual signed gas

Here distances and lengths are in level-\(m\) steps unless noted. For vertex distances use the periodic max metric, and for link sets use the minimum distance of their endpoint sets. Write \(\mu\) for the **whole** level-\(m\) field law and \(V=(P d_m)^4\).

**PROVED for \(SU(2)\) under the represented assumptions including S.** For all sufficiently late fixed \(m\) there are \(C_m,\gamma_m>0\) independent of \(N\ge m,P\) such that for two disjoint sets \(A,D\) of bonds at distance \(r\), writing \(C\) for all the other bonds,
\[
 \int d_{\rm TV}\big(\mu_{AD\mid C},\mu_{A\mid C}\otimes\mu_{D\mid C}\big)\,d\mu_C
          \le C_m V e^{-\gamma_m r}.                              \tag{17}
\]
There is no smallness condition on the volumes of \(A,D\). This concerns dependence **after fixing every intervening link**. The passage to the unconditioned relative shift is discussed below. The mechanism in (17) is a local extension of small curvature combined with cancellation in two copies of the forced gas. The extension is where the topology of \(SU(2)\) enters.

### 1. A uniform price for changing a finite set

**PROVED.** There are constants \(C_0,C_1\), independent of late levels, such that the decomposition of \(F\) into local terms can be chosen with
\[
  F=\sum_\lambda F_\lambda,\qquad
  \sup_e\sum_{\lambda:e\ {\rm read}}\|F_\lambda\|_\infty
           e^{u\,{\rm diam}_\lambda}\le b^{C_0},
       \qquad u\ge b^{-C_0}.                                      \tag{18}
\]
Here the diameter includes all endpoints read by the term. To see this, the row keep test reads to radius at most \(2+\lceil r_c\log(2/\tau)\rceil\) because the chord is at most two. Expand a row square as the double sum of inner products. Absolute summability follows from the row bounds. Each pair of paths, and likewise each atom, has all reads in a ball of radius at most \(R=O(1+r_c\log(2/\tau)+L')\) about the anchor, where \(L'\) is total path length including plaquette steps. This includes extra flag reads. One bond is seen from at most \(O((1+R)^4)\) anchors. Take \(u\) small enough that \(2uR\) consumes at most half the length exponent plus a bounded constant, and absorb the polynomial by the remaining exponential width, at cost polynomial in the reciprocal width and \(1+r_c\log(2/\tau)\). Slot bounds and the finite number of orientations suffice for the sup norms. The clip itself is bounded. For the regular terms a support covered by \(\nu\) connected-union \(B\)-balls has diameter at most \((2B+1)\nu\), since the graph of ball centers with edges of length at most \(2B+1\) is connected. Include one extra layer for flags. Retain a fixed fraction of the support exponent to sum over centers at distance \(d\) from \(e\), giving a convergent bound by a polynomial in \(1+B\) from the sum of \(\exp(-c' d/(2B+1))\). This proves (18) by S and \(H=b^{o(1)}\). For these read conventions see Lattice/Support.lean 41–75 and RG/Masks.lean 85–111, 145–167.

Write \(W=\exp(-F)g\). The last noise formula gives
\[
 |\log W(U)-\log W(U')|\le 2c_p\beta_{N,p,m+1}
\]
for a single bond change when \(N>m\): each mixture component has this ratio bound. The band and S bound the right side by a polynomial in \(b\). At the bare level use the bounded number of incident plaquettes instead. Thus for \(k\) changed bonds,
\[
       |\log g(U)-\log g(U')|\le b^{C_1}k .                       \tag{19}
\]
This is a ratio bound on the **summed** gas. No lower bound on any particular signed activity is used.

### 2. A local repair lemma

**PROVED.** Subdivide the coarse torus into grid boxes with integer sides in \([t,2t]\), where \(t=\lceil K_0/\sqrt{\tau}\rceil\) and \(K_0\) is a sufficiently large fixed constant. Such a subdivision exists for late levels by distributing integer remainders, since \(P d_m/t\to\infty\). For a configuration mark the base of every plaquette of chord \(>t^{-2}\). Extra marks are allowed. There is a repair to a field with all chords \(\le\tau\), changing only bonds within distance \(O(t)\) of the marks. The repair can be performed separately on groups of marks farther than a fixed large multiple of \(t\) from one another. With the mark set fixed, the value at a repaired bond depends only on the field within \(O(t)\). We give the details because a sharp discontinuity at the clipping threshold would make an approximate repair inadequate.

Work with unit quaternions for \(SU(2)\). The quaternion chord and the specified faithful matrix chord are comparable. Near the identity this follows in exponential coordinates from the injective differential of the representation (its kernel would exponentiate into the kernel of the representation), and away from the identity by compactness and faithfulness. Both distances are bi-invariant. Constants below may depend on the fixed representation.

Select each grid cell of dimensions two, three and four containing any mark, including its boundary. Selection is upward closed among incident cells. Unselected cells have all internal plaquettes of chord at most \(t^{-2}\), and no selected face. Keep all grid one-dimensional edges with their subdivisions. Process selected cells in increasing dimension, keeping their boundary bonds as already assigned.

* In a rectangular two-cell of sides \(a,b'\), write its ordered boundary holonomy based at a corner as \(\exp X\) with \(|X|\le\pi\) in quaternion coordinates. With the axes ordered to traverse the boundary positively, assign horizontal bonds one and vertical bonds in column \(i\) the value \(\exp(i X/(ab'))\), with \(i\) the integer column index. This has the prescribed boundary holonomy and plaquette chords \(O(t^{-2})\). A gauge on the boundary matches the given boundary links exactly, by solving along the cycle starting with identity at the corner. Consistency at the last edge follows from equality of holonomies. Extend the gauge to the interior arbitrarily.
* For a three- or four-cell of dimension \(k\), suppose its boundary plaquette chords are \(\le C/t^2\). We show it can be filled with bound \(C'/t^2\), where \(C'\) depends on \(C\) but not \(t\). First gauge the boundary to have link chords \(O(1/t)\). On the bottom face use coordinate-order transport from a corner. An extra bond appended to a coordinate path can be commuted into place with \(O(t)\) plaquettes, so the gauged bond is small by bi-invariance and the triangle inequality. Extend this gauge up the sides by making the vertical bonds identity. Each horizontal side bond then changes by \(O(t^{-2})\) per height. This covers the rim of the top face. On the whole top face take a separate coordinate-order gauge. The relative gauge on its rim has adjacent increments \(O(1/t)\), because both systems of rim bonds have this bound.

  To match these gauges, the relative map from the rim to \(S^3\) extends over the top grid with increments \(O(1/t)\). Indeed rim graph distance is bounded by a constant times ambient max-distance. On the same face take coordinate paths, on incident faces go via their intersection, and on opposite faces use a detour of length \(O(t)\) when the distance is at least \(t\). Partition the rim into \(O(\xi^{-(k-2)})\) pieces of diameter \(O(\xi t)\) for fixed small \(\xi>0\) and large \(t\). Their images have diameter \(O(\xi)\). The \(\xi\)-neighborhood of the image has round volume \(O(\xi^{3-(k-2)})\), by the elementary ball volume bound on \(S^3\). As \(k-2<3\), a pole can be chosen a fixed distance away. Stereographic projection from this pole is Lipschitz on the image with bounded constant. Extend each real coordinate with the same Lipschitz bound \(C''/t\) by the infimum over rim points \(y\) of the value at \(y\) plus \(C''\,{\rm dist}(x,y)/t\). The inverse stereographic map has bounded derivative. This proves the extension and, by multiplying the top gauge by it, the asserted boundary gauge.

  Here is an explicit fill in that gauge. In centered box coordinates let \(\rho\) be max-radius rescaled to one at the boundary (divide each coordinate by its own half-side). Project the region \(\rho\ge1/3\) radially to the boundary and round to boundary grid vertices, fixing vertices already on the boundary. Adjacent projected vertices have bounded graph distance by the Lipschitz bound for the radial map on that region and the preceding face-path argument. For each edge with both ends projected use the boundary transport \(W_e\) on a bounded-length connecting path, with the edge itself on the boundary and inverses on reversal. These links have chord \(O(1/t)\). Around any plaquette so defined their product has chord \(O(1/t^2)\). In fact the concatenated boundary loop has bounded length. For large \(t\) the boundary faces it meets contain no opposite pair. Pick a common point of these faces within bounded distance by fixing their specified coordinates in one loop vertex. Coordinate-order paths from the common point to loop vertices stay in each face containing the vertex and common point. Each edge comparison therefore uses a bounded number of boundary plaquettes. Multiplying the comparisons proves the claimed bound.

  Take a Lipschitz scalar cutoff of \(\rho\), zero up to \(1/2\) and one at one, evaluated at the smaller endpoint radius, and call it \(\lambda_e\). Assign \(\exp(\lambda_e\log W_e)\) using the small logarithm, or identity where the cutoff vanishes. A plaquette with any nonzero cutoff lies wholly in the projection region for large \(t\). In oriented order its four initial logarithms sum to \(O(1/t^2)\), since the product differs from identity by that much and products of two logarithms cost \(O(1/t^2)\) by Taylor's formula. Multiplying by the cutoffs preserves this sum bound because the four cutoffs differ by \(O(1/t)\). Expanding the exponential product again gives the same curvature bound after tapering. Undo the boundary gauge, extended arbitrarily inside.

The finitely many dimension steps thus give a bound \(C_*/t^2\) with \(C_*\) independent of \(K_0,t\). Choose \(K_0^2\ge\max(1,C_*)\). Every plaquette lies in some four-cell. Cell interiors agree along the prescribed faces and no unselected cell is changed. A selected cell and all its subfaces lie within \(2t\) of one of its marks. Use fixed choices for identical local data in the construction. The asserted locality and independent switching follow, since cells selected by well-separated groups cannot meet. Only pointwise comparisons are needed, so no random choice of extension is involved. \(\square\)

**PROVED.** For every vertex set \(X\), the probability that all of \(X\) are marked by the threshold rule alone is at most \(\exp(-H^{3/2}|X|)\) for sufficiently late \(m\). This follows exactly as for (14) using (13), because \(t^{-2}\ge c_*\tau\) for a fixed \(c_*>0\). This slightly earlier marking threshold leaves room for the repair.

### 3. An absolutely summable expansion before enforcing all flags

**PROVED.** Denote forced label supports by \(S_i\), inventories by \(I_i\), the bounds from (495) by \(k_i\), and \(w=\exp(-H^{1/5})\). Take \(c_s>0\) a fixed lower support exponent, and put \(\nu_i=\nu(S_i)\), \(v_B=(2B+1)^4\). Thus \(|S_i|\le v_B\nu_i\) and
\[
 \sup_x\sum_{i:x\in S_i} k_i e^{c_s\nu_i}\le w .
\]
Introduce commuting formal variables \(z_x\) with \(z_x^2=0\). Use \(z^I=\prod_{x\in I}z_x\). At a given field \(U\) form
\[
 {\cal Z}(U;z)=
 \sum_{\text{pairwise disjoint supports}}\ \prod_i K_i(U)\,z^{I_i},
\]
where the sum is over finite sets of indices, including the empty set. Its coefficient of \(z^{{\rm flags}(U)}\) is precisely \(g(U)\). Every label carries at least one inventory site. Thus log and exp around constant terms one and zero are finite in positive total degree, and the following is an identity of coefficients.

For an ordered list \(\gamma=(i_1,\ldots,i_n)\), join list positions when the corresponding supports meet. Denote this graph by \(\Gamma\). Let \(\theta(\Gamma)\) be the sum of \((-1)^{|E'|}\) over its connected spanning edge sets \(E'\), with value one on one vertex. Then
\[
 \log{\cal Z}(U;z)=\sum_\gamma h_\gamma(U) z^{I_\gamma},\qquad
 h_\gamma=\frac{\theta(\Gamma)}{n!}\prod_{j=1}^n K_{i_j},
                                                                    \tag{20}
\]
where only nonempty connected lists with disjoint inventories need be retained, \(I_\gamma=\bigcup_j I_{i_j}\). To verify, expand the product over all pairs of positions of \(1-\mathbf1_{\{S_{i_j}\cap S_{i_k}\ne\varnothing\}}\), summing ordered lists with \(1/n!\). It enforces the disjointness condition, including exclusion of repeats. Group the terms of the graph expansion by connected components. Distributing list positions over the components gives exactly the exponential of (20). One can first take finitely many labels.

Let \(L_\gamma=\sum_j\nu_{i_j}\), \(U_\gamma=\bigcup_j S_{i_j}\), \(a_\gamma=|\theta(\Gamma)|\prod_j k_{i_j}/n!\). We have
\[
 \sup_x \sum_{\gamma:x\in U_\gamma} a_\gamma e^{3c_s L_\gamma/4}
             \le w .                                               \tag{21}
\]
Here are details of the absolute estimate. The modulus of \(\theta\) is bounded by the number of spanning trees. Order the edges and associate to each connected subgraph its greedy spanning tree, taking edges in that order whenever they join different components. For a given tree the allowed extras are precisely those edges later than every edge on their tree path. The alternating sum over subsets of those extras has modulus at most one. Now root a contributing tree at a position whose support contains \(x\), overcounting if necessary. Give a label weight \(b_i'=k_i e^{3c_s\nu_i/4}\). The sums of rooted trees of depth at most \(d\), with specified root label \(i\), have the upper majorants
\[
 T_i^{(0)}=b_i',\qquad T_i^{(d+1)}
       = b_i'\exp\left(\sum_{j:S_j\cap S_i\ne\varnothing} T_j^{(d)}\right).
\]
Indeed pointing one of the \(n\) positions changes \(1/n!\) to \(1/(n-1)!\) with root fixed first, and partitioning the other positions among unordered rooted children gives the exponential series. We have dropped inventory restrictions. Since \(v_B w\le c_s/4\) for late \(m\), induction gives \(T_i^{(d)}\le k_i e^{c_s\nu_i}\) using \(\sum_{j:S_j\cap S_i\ne\varnothing} k_j e^{c_s\nu_j}\le |S_i|w\). Sum over \(i\) containing \(x\) and let \(d\) increase. This proves (21) and justifies passage to countably many labels. In particular (20) is **not** a small-activity expansion of \(\log g\), for which the empty term can be missing.

### 4. Switching marked regions

**PROVED.** Fix a common set \(Y\) of marked bases containing every base above the repair threshold in each configuration being compared. Split \(Y\) into components by joining points at distance at most \(s_0\), where \(s_0\) is a sufficiently large fixed multiple of \(t\). Call the component index set \({\cal M}\), with point sets \(Y_i\), \(i\in{\cal M}\). These indices are distinct from the earlier label indices. For \(J\subseteq{\cal M}\) put \(Y_J=\bigcup_{i\in J}Y_i,\ k(J)=|Y_J|\). For \(E\subseteq{\cal M}\) let \(U_E\) be the field with components of \(E\) left original and all others repaired, and \(G_U(E)=g(U_E)\). The flags are precisely the disjoint union of the original flag sets \(F_i\) associated to the active components. Indeed each original flagged plaquette is based at a mark, adjacent marks of a given flag are in the same component, and repair introduces no flags on its region. In particular \(G_U(\varnothing)=1\). By (19),
\[
  \frac{G_U({\cal M}\setminus J)}{G_U({\cal M})}
               \le \exp\{b^{C_2} k(J)\},                           \tag{22}
\]
as only \(O(t^4 k(J))\) bonds are changed.

We describe an expansion of \(G_U(E)\) in which deleting any group of components gives exactly the same formula restricted to the remaining indices. For a list in (20) the coefficient \(h_\gamma(U_E)\) reads only \(U_\gamma\) enlarged by one for flag queries. Take \({\cal T}_\gamma\) to be the indices with marks within \(C_*'t\) of \(U_\gamma\), using a sufficiently large fixed \(C_*'\). Only switches in \({\cal T}_\gamma\) can affect this coefficient. Drop lists whose inventory is not in \(\bigcup_i F_i\). Let \(M_\gamma\) be the nonempty set of indices whose \(F_i\) meet \(I_\gamma\). These indices are in \({\cal T}_\gamma\) and must be active for a nonzero term. Expand dependence on the optional indices by inclusion and exclusion. For \(L\subseteq{\cal T}_\gamma\setminus M_\gamma\) set
\[
 d_{\gamma,L}(U)=
   \sum_{Q\subseteq L}(-1)^{|L|-|Q|} h_\gamma(U_{M_\gamma\cup Q}),
         \qquad J_{\gamma,L}=M_\gamma\cup L.
\]
Then \(h_\gamma(U_E)=\sum_{L:J_{\gamma,L}\subseteq E}d_{\gamma,L}(U)\), by summing the signs. We call \((\gamma,L)\) a record, on the indices \(J_{\gamma,L}\), with inventory \(I_\gamma\).

The following estimates make the expansion useful. The union of the connected covers for the labels in a connected list can be traversed, visiting the ball centers, with length \(O((B+1)L_\gamma)\). This follows by walking a spanning tree on the centers with steps of at most \(2B+1\). Thus points of \(U_\gamma\) picked one per distinct nearby component can be joined in that length up to a constant: they are separated by at least \(s_0-2C_*'t\), much larger than \(B\) since \(t/(1+B)\to\infty\), so each visited ball serves at most one. Including the short approaches to the selected marks gives a connecting tree among those representatives of length \(O((B+1)L_\gamma)\) when there are at least two. More explicitly their number is at most \(1+C(B+1)L_\gamma/s_0\), by the separated visits in the tour. The extra approach length \(O(t)\) per point can therefore be absorbed when at least two points occur. Increase the fixed multiplier in \(s_0\) as needed. In particular
\[
 \sum_L |d_{\gamma,L}(U)|\le
  3^{|{\cal T}_\gamma|}a_\gamma\le 3 e^{c_s L_\gamma/4}a_\gamma .
\]
For any fixed \(J\subseteq{\cal M}\) the sum of \(|d_{\gamma,L}|e^{c_s L_\gamma/2}\) over all records on subsets of \(J\) is at most \(Cw k(J)\). Indeed each has at least one site of \(I_\gamma\) in \(\bigcup_{i\in J}F_i\), these flags number at most \(C k(J)\), and (21) applies at each such site.

Exponentiate (20) and extract the coefficient for the flags of \(U_E\). The result is a sum over unordered collections of records on subsets of \(E\) with inventories partitioning \(\bigcup_{i\in E}F_i\), of products of their \(d_{\gamma,L}\). The ordering factorial cancels because inventories are nonempty and disjoint. The sum of the absolute products for collections confined to \(J\), even without requiring exact coverage, with the weight \(\exp((c_s/2)\sum L_\gamma)\), is at most
\[
                      \exp(C w k(J)).                             \tag{23}
\]
This follows by bounding the product of one plus each absolute weighted record by the exponential of their sum. In this representation ordinary geometric support clashes have already been accounted for in (20). Across disjoint index sets the only remaining bookkeeping is membership of a record and coverage of its mandatory flags. In particular summing over collections on \(E\setminus J\) alone with their required coverage gives precisely \(G_U(E\setminus J)\), even if the original inspected supports reached switched-off components.

### 5. Two copies and cancellation

**PROVED.** Use four configurations \(U^{ab}\) with \(a,b\in\{0,1\}\). They have common values on \(C\), the two choices indexed by \(a\) on \(A\), and the two choices indexed by \(b\) on \(D\). It suffices to consider \(r>4\). No plaquette can see both choices, so the union \(Y\) of the marks from \(U^{00}\) and \(U^{11}\) is also the union from \(U^{10}\) and \(U^{01}\). Use exactly this \(Y\) for all four repairs. Put \(g_{ab}=g(U^{ab})\).

Expand each of the products \(g_{00}g_{11}\) and \(g_{10}g_{01}\) as two collections on the same indices \({\cal M}\). Join the indices of each record within either copy, and take the connected components of the resulting graph including isolated vertices. A component touches \(A\) if some mark in it or some \(U_\gamma\) of a record in it lies within \(C't\) of the endpoint set of \(A\). Define contact with \(D\) likewise. Use \(C'\) larger than the locality constants for the repair and for flag queries. These geometric tests are independent of which copy owns a record. A component that does not touch \(A\) has identical local data for calculating its coefficients and required flags when the \(A\)-choice alone changes. Indeed the set of marks, the switch neighborhoods and the sets \({\cal T}_\gamma\) are fixed. The original flags on that component are determined near its marks. Each switched evaluation in the inclusion-exclusion formula reads only the \(O(t)\)-enlargement of \(U_\gamma\). The analogous statement holds for \(D\).

Call a component mixed if it touches both sides. Terms with no mixed component cancel in \(g_{00}g_{11}-g_{10}g_{01}\). Exchange the two collections on every component touching \(A\), leaving the others in place. On exchanged components the \(A\)-data follow the records and the change of \(D\) cannot be seen. On the others the change of \(A\) cannot be seen. This preserves weights and coverage, including the empty flag condition at isolated vertices. It is a bijection by reversal.

For the remaining signed sums use the identity
\[
 \mathbf1_{\{\text{some mixed component}\}}=
 \sum_{\emptyset\ne{\cal J}\subseteq\{\text{mixed components}\}}
                         (-1)^{|{\cal J}|-1}.
\]
Fix the selected components and their records. All unselected records must be confined to the complement of their union \(J_*\) in the index set, and may otherwise vary freely subject to coverage there. Thus the unselected sum in the first product is exactly
\(G_{U^{00}}({\cal M}\setminus J_*)G_{U^{11}}({\cal M}\setminus J_*)\),
a **positive** number, and likewise in the second product. Take absolute values only after this summation. Equation (22) bounds the ratio to the respective original product by \(\prod_{J\in{\cal J}}\exp(2b^{C_2} k(J))\). This step avoids an absolute-sum factor exponential in the total volume.

Write \(\ell(Y_J)\) for the length of a minimum spanning tree in the torus metric on the marked points of a nonempty \(J\) (zero on one point). For a connected mixed component on \(J\) put \({\cal L}=\sum L_\gamma\) over its records in both copies. Then
\[
           r+\ell(Y_J)\le C s_0 k(J)+C(B+1){\cal L}.               \tag{24}
\]
Indeed points of each individual mark component are connected at cost at most \(s_0\) per point. For a record joining distinct components use the connecting tours in step 4 to attach them. Together these connect every marked point in \(Y_J\). Each external contact costs at most \(O(t)\) from a mark or \(O(t+(B+1)L_\gamma)\) from a record to one of its mandatory marks. This also bounds the distance between the two sides via that connected set. This proves (24), including the case of a single large mark component.

By (23) in both copies, extracting the cost of \({\cal L}\) via (24) and including the ratio from (22), the total price for a selected mixed component on \(J\) is bounded by
\[
 W_J=\exp\left\{M_0 k(J)-\lambda\big(r+\ell(Y_J)\big)\right\},
    \qquad \lambda=\frac{a_0}{B+1},\qquad M_0\le b^{C_3},          \tag{25}
\]
for fixed \(a_0>0\) sufficiently small and \(M_0\ge1\). Summing over nonempty unordered sets of selected components, dropping disjointness in this upper bound, gives
\[
 \frac{|g_{00}g_{11}-g_{10}g_{01}|}{g_{00}g_{11}+g_{10}g_{01}}
            \le \min\left(1,\exp\left(\sum_{\varnothing\ne J\subseteq{\cal M}}
                                  W_J\right)-1\right).            \tag{26}
\]
In particular there is no assumption that positive single-label conditional probabilities exist.

### 6. Averaging the exceptional sets

**PROVED.** Draw \(U^{00}\) from \(\mu\), then \(U^{11}\) independently given its \(C\)-values from the same conditional law, with those values shared. For any specified set \(X\) of \(k\) sites, the probability that \(X\subseteq Y\) is bounded by \(2^k\exp(-H^{3/2} k/2)\). In each assignment to the two sources of marks, at least half are required in one of the two fields, each of which marginally has the true law. No independence of their marks is required.

For every \(v>0\) we have
\[
       \sum_{|X|=k} e^{-v\ell(X)}
              \le V[C(1+v^{-1})^4]^{k-1}\qquad(k\ge1).            \tag{27}
\]
List the sites of \(X\) in order of first visit in a doubled tree traversal. The sum of the distances of successive listed sites is at most \(2\ell(X)\). Sum over all ordered lists, even with repetitions. Each next-site sum of \(e^{-v\,{\rm dist}/2}\) is bounded by \(C(1+v^{-1})^4\), by summing max-distance shells on the lattice.

Choose \(L_0\ge1\) polynomially bounded in \(b\) so large that \(M_0/L_0\le\lambda/4\) and
\[
  C(1+4/\lambda)^4 e^{-\lambda L_0/4}\le1/2
\]
with \(C\) from (27). Call a pair exceptional if some nonempty subset \(X\subseteq Y\) satisfies \(r+\ell(X)\le L_0|X|\). Then \(|X|\ge r/L_0\). The number of possibilities for size \(k\) with \(\ell(X)\le L_0k\) is bounded by \(V e^k[C(1+L_0)^4]^{k-1}\), by (27). Since \(\log(1+L_0)=O(\log b)=o(H^{3/2})\), the union bound summed over \(k\ge r/L_0\) gives probability at most \(C_m V e^{-a_m r}\) with \(a_m>0\).

Off the exceptional set each \(W_J\) in (25) is bounded by
\[
  e^{-\lambda r/4}\, e^{-\lambda\ell(Y_J)/4}\,
  e^{-\lambda L_0 k(J)/4}.
\]
Different \(J\)'s have different \(Y_J\)'s. Apply (27) again and sum the geometric series. This gives \(\sum_J W_J\le C V e^{-\lambda r/4}\). Since \(\min(1,e^x-1)\le 2x\) for \(x\ge0\), (26) has an exponentially small mean with prefactor \(C_m V\).

**Conclusion of (17).** In the cross difference \(F_{00}+F_{11}-F_{10}-F_{01}\) every term reading only one side cancels, so (18) gives a bound \(C V b^{C_0}e^{-ur}\). For positive numbers \(a,b',x,y\), the relative difference \(|ax-b'y|/(ax+b'y)\) is at most \(|a-b'|/(a+b')+|x-y|/(x+y)\), by the addition formula for the hyperbolic tangent of half the log ratio. Combining with (26) gives an exponentially small expectation of
\[
                   \frac{|W_{00}W_{11}-W_{10}W_{01}|}
                        {W_{00}W_{11}+W_{10}W_{01}},
\]
where now \(W_{ab}\) are the actual unnormalized densities. The joint two-copy density and the one after interchanging their \(A\)-values have exactly these two numerator products divided by the same factor \(Z\int W(a,b',C)\,da\,db'\), where \(Z=\int W\). The displayed relative difference is invariant under the interchange. Hence its expectation is exactly the TV distance of the two two-copy laws, by integrating against their average. Projecting onto the first copy gives the two laws in (17). The trivial bound one absorbs small \(r\). This completes the proof. \(\square\)

### 7. Thinner observations suffice

**PROVED for \(SU(2)\) with S.** In each observed slab keep just its two inner boundary layers (inside the slab), of thickness \(w_0\) lattice steps. More precisely keep bonds whose base time is within \(w_0\) steps of either extreme included time slice. Let \(\delta_{\partial}\) be the TV shift discrepancy for the resulting four layers, using the same shift on both layers of the second slab. Then
\[
     \delta_{\partial}\le \delta\le
       \delta_{\partial}+ C_m (P d_m)^4 e^{-\gamma_m w_0}.           \tag{28}
\]
Indeed take \(A\) in (17) to be the discarded interior of one slab, \(C\) its retained boundary layers, \(D\) the entire exterior of that slab. Their relevant separation is at least \(w_0-O(1)\). Project onto this slab and the other slab. The joint law changes by at most the error of (17) when the interior is redrawn from its one-slab conditional distribution given the retained layers. The analogous error for the other interior is bounded using the original law too: the two redraw kernels commute and are contractions in TV, so the triangle inequality uses just the two original-law errors. The two redraws applied together use only the retained arrays. They intertwine the relative shift by one-slab translation invariance, so the discrepancy after both redraws is at most \(\delta_{\partial}\). Comparing each of the original and shifted laws to its redrawn version proves the upper bound. Projection proves the lower bound. The same argument works with the terminal Haar bonds removed.

For any fixed positive physical fraction smaller than half the slab thickness, taking \(w_0\) that fraction of \(P d_m\) rounded down gives an exponentially small loss. A thickness independent of \(P\) would not follow with exponentially small error from this argument. In particular (17) and (28) do not justify deleting the entire gap, or replacing its random boundary law by an independent product.

## The Gaussian check, including a color-invariant test

**PROVED for comparison models only.** Let \(n=P d_m\) at fixed mesh. Use the mean-zero lattice Gaussian free field on the four-torus with covariance the inverse of the positive nearest-neighbor Laplacian on constants' orthogonal complement. A fixed overall scale in the covariance is immaterial. The cosine mode of first spatial frequency on a time slice is real and is reversed by \(S\). Its time covariance is proportional to the periodic inverse of the one-dimensional positive Laplacian plus \(\xi^2\), with \(\xi=2\sin(\pi/n)\), by diagonalizing the spatial translations. More generally the Green function of the time operator for \(\xi>0\) is
\[
 G_\xi(t)=\frac{\sum_{k\in\mathbb Z}e^{-\omega|t+kn|}}{2\sinh\omega},
       \qquad \cosh\omega=1+\xi^2/2 .
\]
Substitution in the second difference gives zero away from a source and one at it before periodization, proving the formula. The normalized half-time correlation is
\[
       \rho_n=G_\xi(n/2)/G_\xi(0)=1/\cosh(n\omega/2)
                  \longrightarrow 1/\cosh\pi .
\]
Thus \(e^{-\pi}\) describes just one propagation factor. For a centered normal pair with correlation \(\rho_n\) the probability of equal signs is \(1/2+\arcsin(\rho_n)/\pi\), by using a rotationally invariant planar normal and two projections at angle \(\arccos\rho_n\). After the shift it is \(1/2-\arcsin(\rho_n)/\pi\). The resulting lower bound on TV has a strictly positive limit. The central slices alone suffice.

There is also a polynomial witness using only squared free curvatures. Take independent copies of the same Gaussian for vector potentials \(A_\mu^c\) with three colors \(c\), and put
\(X^c=\nabla_1 A_2^c-\nabla_2 A_1^c\) with forward lattice differences in steps. The curl is invariant under linearized gauge additions of gradients, and \(|X|^2\) is invariant even under rotations of the color vector at its point. A single component has variance \(v\le1\) because its full Fourier multiplier for covariance is a partial sum of the Laplacian symbol divided by the full symbol, with zero at the constant. Let \(c_0,c_S\) denote its covariance between opposite times at spatial separation zero and at the half-shift. If \(k\) is the spatial frequency index, put \(\xi_j=2\sin(\pi k_j/n)\), \(\xi=|\boldsymbol\xi|\). Then
\[
 c_0\pm c_S=n^{-3}\sum_{k\ne0}(1\pm(-1)^{k_1})
                             (\xi_1^2+\xi_2^2)\,G_\xi(n/2).
\]
Every summand is nonnegative. For the minus sign keep \(k=(1,0,0)\), for the plus sign keep \(k=(0,1,0)\). In each case \(n\xi\to 2\pi\) and \(G_\xi(n/2)=1/[2\sinh\omega\,\sinh(n\omega/2)]\) is bounded below by a positive multiple of \(n\). Hence \(c_0^2-c_S^2\ge c n^{-8}\) with \(c>0\). The expectation of the product of the two bounded observations \(\exp(-|X|^2)\) at the two points is
\[
          \big[(1+2v)^2-4c_{\rm pair}^2\big]^{-3/2}
\]
by diagonalizing the two-by-two covariance separately in each color and integrating the two independent normal squares. Its derivative in \(c_{\rm pair}^2\) is bounded below by a fixed positive number for \(v\le1\). This gives a TV lower bound of order at least \(n^{-8}\) even for just these nonlinear observations. Neither construction is the prescribed compact interacting gauge law.

## A lower bound in the interacting theory

**PROVED for the represented \(SU(2)\) histories with S.** There exist fixed \(\epsilon,c,C>0\) such that, writing \(L=\lfloor b_m^\epsilon\rfloor\), at all sufficiently late \(m\), uniformly in the permitted \(P\) and \(N\ge m\),
\[
 \boxed{\displaystyle
   d_{\rm TV}(q_{P,N},S_2q_{P,N})\ \ge\
                    c\exp(-C P d_m/L).}                          \tag{29}
\]
In fact the central time slices of the slabs suffice. In **lattice steps** a rate valid at every sufficiently late mesh cannot stay bounded away from zero. In **physical units** this result only gives an upper bound of order \(d_m/L\) on a candidate decay rate. It is compatible with the target.

The proof first finds a signal at a time distance \(4L\) in lattice steps. It uses an approximately Gaussian curvature observable at wavelengths much longer than the path and noise ranges but still very short in physical units. The approximation will be made only at this short distance. Reflection propagates a strict lower bound to arbitrarily long distances on the same torus without accumulating approximation errors.

### A local comparison with no volume factor

**PROVED.** We need a pointwise consequence of the proof of (17). In the rest of this section a negligible probability or error means \(O_D(b^{-D})\) for every fixed \(D>0\), uniformly in \(N,P\). Fix a region \(A_0\) of at most polynomially many bonds in \(b\). For a draw \(U\) from \(\mu\), outside an event of negligible probability, the following holds simultaneously for all changes \(U'\) on \(A_0\) which preserve the set of threshold marks from step 2 (threshold \(t^{-2}\)):
\[
                         |\log g(U')-\log g(U)|\text{ is negligible}.       \tag{30}
\]
Here negligible bounds may depend on the polynomial bound on \(|A_0|\). For \(N=m\) we can also use the bare law directly with \(g=1\).

To prove (30), first anchor the geometric estimate (24). In each selected mixed component one can include a point \(x\) of the endpoint set of \(A_0\) in the connecting tree, at the cost already allowed for contact with that set. Thus in (25) one may replace \(\ell(X)\), \(X=Y_J\), by \(\min_x\ell(X\cup\{x\})\), decreasing \(a_0\) if necessary. A tree using auxiliary points costs at most a factor two when converted to a tree on the specified points by a doubled tour. For \(|X|=k\), (27) with the anchor costs at most
\[
             C |A_0|[C(1+v^{-1})^4]^k .
\]
Start the doubled tour at \(x\), allowing \(x\in X\) by listing it again with a zero step. Repeat step 6 with this change and with just the marks of \(U\). For any \(r\) the exceptional probability is at most \(C|A_0| e^{-r/L_0}\), enlarging the polynomial \(L_0\) as necessary. Indeed after including the counting factor, the cost of size \(k\) is at most \(C|A_0|e^{-2k}\) for late levels. Off this event \(\sum W_J\le C|A_0| e^{-\lambda r/4}\). These bounds use common marks and hold regardless of the particular alternative choices on the two sides.

Take \(r=\lceil b^D\rceil\) for a sufficiently large fixed exponent so both bounds are negligible and \(r\gg t\). With all but negligible probability there are no marks within \(3r\) of \(A_0\), by the single-site estimate in step 2 and a polynomial union bound. Expand each of \(g(U),g(U')\) separately by step 4. The terms without any component touching \(A_0\) are identical, including their coverage requirements, and cancel on subtraction. Every component touching \(A_0\) contains a mark at distance at least \(3r\) from it. Thus the anchored (24) holds for each such component with \(r\) on the left, using just **one** collection. Apply the inclusion-exclusion in step 5 to components touching \(A_0\). As there, each unselected sum is a positive gas factor on the complement, controlled by (22). Hence the normalized difference \(|g(U)-g(U')|/(g(U)+g(U'))\) obeys (26) with these anchored prices. It is negligible, uniformly over the allowed changes. Inverting the hyperbolic tangent at zero proves (30). The case of no marks is immediate.


**PROVED.** The same anchoring in the original two-copy proof replaces \(V\) in (17) by \(\min(|A|,|D|)\), with altered constants. Use either side as the anchor. For the \(F\) cross terms sum (18) just over that side. The two-source mark bound suffices in the anchored exceptional-set sum.

### The linear problem on the cover

**PROVED.** We use real link and oriented plaquette arrays on \(\mathbb Z^4\), with the standard counting inner products. Write \(d_0\) here for the forward gradient and \(d\) for the plaquette curl \((dv)_{ij}=\nabla_i v_j-\nabla_j v_i\), \(i<j\). This local use of \(d_0\) as an operator is independent of the mesh notation. The linearized kinetic form on plaquette arrays is
\[
 K=c_d I+\operatorname{ave}_{s} P_s^* R^* R P_s,\qquad
      (R f)_i(x)=\sum_j r_{ij} f_{a_{ij}}(x+y_{ij}).
\]
Here \(r_{ij}\), \(a_{ij}\), \(y_{ij}\) are respectively the row coefficient, slot axes and walk endpoint for row \(i\), entry \(j\). The map \(P_s\) permutes oriented cells by the signed coordinate transformation, with a minus sign when the ordering of the oriented face is reversed, and the unit base adjustments for reflected axes. This is the map on the linear curl, as is seen by summing the four signed bond values around a square. \(K\) acts identically in each color. At the bare level one may take \(K=I\). Otherwise RG/PathActions.lean 24–48, 140–172, 174–229 and S imply
\[
 K\ge c_d I,\quad K(0)=I,\quad
 c_d^{-1}+\sum_x (1+|x|)^a\|K(x)\|_{\rm ker}\le H^{o(1)}
                         \quad\text{for each fixed }a.           \tag{31}
\]
The middle expression \(K(0)\) is the Fourier symbol at zero. The last sum is over the translation-invariant convolution kernel. Indeed at zero the identity is precisely the kinetic normalization, conjugated by signed permutations and averaged. The length weights of the rows give the kernel bounds by convolution, even with a further factor \(\exp(u'|x|)\), \((u')^{-1}=H^{o(1)}\). In these estimates either fixed lattice norm may be used.

For a finitely supported two-form \(f\), define \(v(f)\) by Fourier multiplication on \([-\pi,\pi]^4\), ignoring the point zero,
\[
 v(f)=(d^*K d+d_0d_0^*)^{-1}d^*f,\qquad {\cal P}_K f=d v(f).
\]
These formulas apply componentwise to colors. At frequency \(k\) the gradient is the column with entries \(h_i=e^{\mathrm i k_i}-1\) and the curl is exterior multiplication by \(h\). Consequently \(d^*d+d_0d_0^*=|h|^2 I\) on links, by expanding the squared norm of the wedge product. The inverse above has norm at most \(c_d^{-1}|h|^{-2}\). The gradient part of the solution is zero by orthogonality, so \(d^*(Kdv(f)-f)=0\). In particular
\[
                  \langle Kdv(f),d x\rangle=\langle f,d x\rangle          \tag{32}
\]
for any finite link array \(x\).

The kernel of \(v\) and its lattice differences of orders \(j=0,1,2\) have bounds \(H^{o(1)}(1+|z|)^{-3-j}\) at displacement \(z\). To see this, on \(|k|\asymp a\le1\) the matrix being inverted and its derivatives of order \(p\) are \(O(H^{o(1)}a^{2-p})\), by (31). Differentiating the inverse identity inductively bounds inverse derivatives by \(O(H^{o(1)}a^{-2-p})\). The difference multipliers give total derivative bounds \(O(H^{o(1)}a^{j-1-p})\) for the multiplier in question. Use a smooth cutoff equal to one near zero and subtract its rescalings at successive dyadic radii to partition the punctured neighborhood, with a smooth remainder away from zero. On each annulus integration by parts \(p\) times in the largest coordinate of \(z\), or absolute integration, gives a bound \(C_p H^{o(1)} a^{3+j}(1+a|z|)^{-p}\). Sum with fixed \(p>3+j\). This also proves convergence of the defining Fourier integrals.

### Wave packets on single slices

**PROVED.** Choose a real smooth function \(\phi\) compactly supported in \((-1,1)^3\), odd in the first coordinate, with nonzero first moment in that coordinate. For instance multiply a nonnegative even bump by the first coordinate. Use axes 1,2 for spatial plaquettes. For center time \(a\) and spatial center zero set
\[
 f_a(\boldsymbol x,t)_{12}=\mathbf1_{\{t=a\}}L^{-1}\phi(\boldsymbol x/L),
 \qquad (f_a)_{ij}=0\quad(ij\ne12).
\]
Throughout take \(a=0\) or \(4L\). Use \(f\) for a linear combination of these arrays with bounded fixed color coefficients, allowing the two coefficients to differ. It has zero sum, \(\|f\|_1\le C L^2\) and absolute first moment at most \(C L^3\). For \(v=v(f)\) the kernel estimates and the zero sum imply
\[
 \|v\|_\infty\le H^{o(1)}C L^2,\qquad
 |v(z)|\le C H^{o(1)} L^3 |z|^{-4},\quad
 |dv(z)|\le C H^{o(1)} L^3 |z|^{-5}\quad (|z|\ge 20L).           \tag{33}
\]
For the last two estimates subtract the kernel at \(z\) and sum consecutive first differences along paths of length \(O(L)\) to each shifted argument.

For the scalar packets the limiting covariance is
\[
 \langle f_a,{\cal P}_K f_{a'}\rangle\ \longrightarrow\
 D(s)=\int_{\mathbb R^3}
     |\widehat\phi(u)|^2\,\frac{u_1^2+u_2^2}{2|u|}\,
        e^{-|u|s}\,\frac{du}{(2\pi)^3},\qquad s=|a-a'|/L .        \tag{34}
\]
Here \(\widehat\phi(u)=\int e^{-\mathrm i u\cdot x}\phi(x)\,dx\). In particular \(D(0)>D(4)>0\), since the first moment ensures the transform is nonzero on an open set off the zero axes of the numerator.

For details change variables in the Fourier integral to \(k=(u,w)/L\), with \(w\) the time frequency in the new units. The spatial packet transform divided by \(L^2\) tends to \(\widehat\phi(u)\) by Riemann summation and is bounded by \(C_p(1+|u|)^{-p}\) for each \(p\). This follows by applying \(p\) spatial differences to the sampled smooth function and using \(|e^{\mathrm i x}-1|\ge 2|x|/\pi\) on the frequency interval. The \(L^4\) factor cancels the volume rescaling. The \(12,12\) entry of \({\cal P}_K(k)\) is bounded by \(C c_d^{-1}|u|^2/(|u|^2+w^2)\), by the inverse bound and the two derivatives in \(d^* f\). On \(|(u,w)|\le L^{1/2}\), (31) gives \(K(k)=I+O(H^{o(1)} L^{-1/2})\) uniformly. Here the preceding multiplier bound holds with a fixed constant, and its pointwise limit away from zero is \((u_1^2+u_2^2)/(|u|^2+w^2)\). Indeed the scaled gradient tends to \(\mathrm i(u,w)\). Outside that region the absolute integral tends to zero. For \(|u|\) large use the arbitrary spatial powers and integrate in \(w\) at cost \(C |u|\). For \(|w|\) larger than a fixed multiple of \(L^{1/2}\) use \(C |u|^2 L^{-1/2}\) for the integrated bound. Both absorb \(c_d^{-1}=H^{o(1)}\). Finally integrate the time phase using the inverse Fourier transform of \(1/(w^2+|u|^2)\), which follows by directly transforming \(e^{-|u||s|}/(2|u|)\). This proves (34), uniformly for all the kinetic arrays in the hypotheses.


### Local change of variables in the nonlinear law

**PROVED.** At level \(m\) write \(\beta=\beta_{N,p,m}\). Define \(X_a\) to be the color vector obtained by summing \(\sqrt\beta\) times the projected \(12\)-plaquette curvatures on slice \(a\) with the coefficients \(f_a\), parallel transported to \((0,a)\) on spatial coordinate-order paths. In joint characteristic functions transport \(X_{4L}\) further to \((0,0)\) along the time axis. The individual norms and rotation-invariant tests then still use just single slices. Write \(Y_f\) for the real pairing of these two vectors with their chosen color coefficients. For every \(|J_0|\le1\) depending on links outside the radius \(R_*= \lceil L^6\rceil\) cube about zero, we will prove
\[
 \mathbb E[J_0 e^{\mathrm i Y_f}]=
           \mathbb E[J_0]\,e^{-\langle f,{\cal P}_K f\rangle/2}+o(1).       \tag{35}
\]
All errors as \(m\to\infty\) are uniform in \(P,N\), bounded color coefficients and \(J_0\). No exterior values are prescribed. In particular \(J_0\) may involve the spatially shifted packets. The cube and all polynomial-size buffers used below embed without wraparound for late \(m\), since \(d_m=\exp((b_m-\bar\beta)/g_G)\).

Here are details of the error controls. We take \(0<\epsilon\) sufficiently small, and use \(\theta=b^{-1/8}\) as the step of a change of variables. Bounds denoted by \(\operatorname{poly}(R_*,H)\) below have fixed finite degrees independent of \(\epsilon\). We will only need to choose \(\epsilon>0\) once, after the bounds are specified. In particular \(H=b^{o(1)}\), while \(H^C=o(L)\) for each fixed \(C\).

Let \(v_c\) be \(v(f)\) multiplied by a scalar cutoff of the base point equal to one inside radius \(R_*/8\), vanishing beyond \(R_*/4\), with adjacent increments \(O(1/R_*)\), using max-radius. Use a coordinate-order tree from zero in the cube, taking time first and then the spatial coordinates, allowing either sign on each axis. Each path to a vertex consists of the corresponding signed coordinate segments. Its prefixes are tree paths too. Gauge by these path holonomies, with root gauge identity, so the tree links become identity. Denote the gauges by \(g_z^{\rm tr}\), so the transformed bond \(e=(z,z')\) is \(g_z^{\rm tr}U_e(g_{z'}^{\rm tr})^{-1}\).

Use the following map \(\Psi\) on the original links. On \(e\) in the support of \(v_c\), left multiply in the original tree gauge by \(\exp(\theta v_{c,e}/\sqrt\beta)\) in Lie coordinates. In the original variables this is left multiplication by that element conjugated back by \(g_z^{\rm tr}\). On tree edges always perform the prescription **in the parent-to-child orientation**, using \(-v_{c,e}\) for the reversed positive edge. Indeed in the original tree gauge the tree bond equals identity, so this gives precisely the specified change of the positive bond in that gauge as well. All other links are fixed. This map is invertible and preserves product Haar exactly. Apply the change first conceptually as a triangular map on the tree variables ordered by increasing depth. The multiplying element uses only old ancestor values. The nontree changes use only old tree values besides the link being translated. Successive inversion and Haar invariance (also on reversed edges) prove the assertion. This deals with the possible dependence of a moving frame on the field.

Take \(A_0\) to be all bonds in the inner half cube. Restrict initially to the event of (30), using the explicit no-mark buffer and nonexceptional anchored set in its proof, and require all plaquettes in and touching the radius \(R_*\) cube to have chord \(\le t^{-2}/2\). Call the resulting event \(E\). Its complement has negligible probability by (13) and the proof of (30). The changes of **ungauged** links under \(\Psi\) or its inverse have chord at most \(C\theta H^{o(1)}L^2/\sqrt b=o(t^{-2})\) by (33), for small \(\epsilon\). So no marks change on \(E\), and \(\mu((\Psi E)^c)\) is also negligible. Indeed use the same good conditions at the image with \(t^{-2}/4\) in the cube. Inversion keeps the mark set and ensures membership in \(E\). All exceptional tests used here outside the cube depend just on the marks. At the bare level the gas tests can simply be omitted.

On \(E\) let \(x_e\) be \(\sqrt\beta\) times the Lie logarithm of the original tree-gauged link, extended by zero beyond the cube. All the internal link chords are \(O(R_* H/\sqrt b)\), by commuting a final bond through a coordinate-order path at a cost of \(O(R_*)\) plaquettes. Hence \(|x_e|\le C R_* H\). At plaquettes internal to the cube,
\[
       |(dx)_p|\le C H,\qquad
       Y_f=\langle f,dx\rangle+O(b^{-1/2}\operatorname{poly}(R_*,H)).       \tag{36}
\]
In fact the first-order plaquette in this gauge is the signed sum of the four logarithms. The matrix product differs from identity plus this sum by \(O(R_*^2 H^2/b)\). The projection in Gauge/Colors.lean 45–76, 91–121, 156–177, Gauge/Curvature.lean 47–73, 75–98 is the normalized skew projection, with derivative identity on these Lie coordinates and norm bounded by chord. This proves the first bound using the chord condition and \(R_*^2 H^2/\sqrt b=o(1)\). The packet paths are in the tree, which gives the second bound by summation. For \(\Psi U\) use the **old** gauge. Products of the multipliers and old links have first-order scaled term \(x+\theta v_c\), with errors of the same polynomial type. The packet transports in this gauge now differ from identity by \(O(b^{-1/2}\operatorname{poly}(R_*,H))\) by the path length bound. Consequently
\[
 Y_f(\Psi U)-Y_f(U)=\theta \langle f,dv_c\rangle+
                   O(b^{-1/2}\operatorname{poly}(R_*,H)).
\]
Here \(\langle f,dv_c\rangle=\langle f,{\cal P}_K f\rangle=:D_f\), because the cutoff equals one around the packets.

In the same notation we have
\[
 F(\Psi U)-F(U)=\theta\langle Kdv_c,dx\rangle+
       O\big((\theta^2+b^{-1/2})\operatorname{poly}(R_*,H)\big).             \tag{37}
\]
To justify this on the full torus, first retain in the difference of the principal actions only terms reading changed bonds. Drop paths of total length above \(R_*/20\) in the expanded rows and in the atoms. The difference error is negligible by the proof of (18), since the reciprocal length width and the keep radius are \(H^{o(1)}\) and \(R_*\) grows as a positive power of \(b\). The same tail argument applies to the corresponding quadratic forms with the zero-extended \(x\), since \(v_c\) is supported inside radius \(R_*/4\). There is no volume factor other than a polynomial in \(R_*\) from the changed bonds. All remaining affected tests see healthy fields on both sides, so their masks and row selectors equal one. They lie strictly inside the cube. Signed channels only permute the linear curls as in (31).

For clarity, a walk or product of \(a\) matrices differing from identity by at most \(M/\sqrt b\) has a remainder after the linear terms bounded by \(C (aM)^2/b\) when \(aM/\sqrt b\le1\). This follows by summing products with at least two increments, including the Taylor remainders for exponentials. Here \(a=O(R_*)\), \(M=O(R_*H+H^{o(1)}L^2)\). The chord square to second order is the squared physical Lie norm by the color normalization. Transport along a walk changes a projected curvature by at most a constant times the walk's deviation from identity times the curvature norm. Thus the clipped direct part and the retained row squares times \(\beta\) give the two quadratic forms \(\langle d x,Kd x\rangle/2\) and \(\langle d(x+\theta v_c),K d(x+\theta v_c)\rangle/2\) in their difference, up to \(O(b^{-1/2}\operatorname{poly}(R_*,H))\). Row coefficient absolute sums are \(H^{o(1)}\), there are \(O(R_*^4)\) relevant anchors, and the quadratic-in-\(\theta\) term costs \(O(\theta^2\operatorname{poly}(R_*,H))\). Cubics and quartics times \(\beta\) and the two-slot terms without \(\beta\) have combined absolute cost \(O(b^{-1/2}\operatorname{poly}(R_*,H))\) there, by the slot bounds. The affected regular terms cost at most \(O(b^{-11/10} H^{o(1)} R_*^4)\) by their anchored support bound as in (18). This proves (37), using only absolute estimates on these remainders. For the bare law the direct chord expansion alone suffices.


To replace \(v_c\) by \(v\) in (37), use (33). Outside radius \(R_*/8-O(1)\), the error in the curl has sup norm at most \(C H^{o(1)}L^3 R_*^{-5}\), including the cutoff derivative. Inside it is zero. Thus the same sup estimate holds after applying \(K\), by (31). On the other hand \(\|dx\|_1\le C H R_*^4\) by (36), allowing \(O(R_* H)\) on the \(O(R_*^3)\) boundary plaquettes of the zero extension. The product \(O(H^{1+o(1)} L^3/R_*)\) tends to zero. Equations (32) and (36) give
\[
                     \langle Kdv_c,dx\rangle=Y_f+o(1).
\]

Now all polynomial bounds above have fixed degrees. Choose \(\epsilon>0\) sufficiently small that the conditions on the matrix expansions and the mark preservation hold, and that \(\theta\) times every such polynomial, including the square of the bound \(C H L^2+1\) on \(|Y_f|\) from (36), tends to zero. This is possible since \(R_*=O(b^{6\epsilon})\) and \(H=b^{o(1)}\). In particular \(b^{-1/2}\) times every such polynomial is \(o(\theta)\). By (30), (37), Taylor expansion and \(W=e^{-F}g\), uniformly on \(E\),
\[
 \frac{W(\Psi U)}{W(U)}=1-\theta Y_f+o(\theta),\qquad
     Y_f(\Psi U)=Y_f+\theta D_f+o(\theta).
\]
\(D_f\) is bounded by (34). For \(0\le q'\le1\), integrate the change of variables in \(J_0 e^{\mathrm i q' Y_f}\) from \(E\) to \(\Psi E\). The errors from their complements are negligible, including for first moments since globally \(|Y_f|\le C\sqrt b L^2\). The variable \(J_0\) is unchanged. Subtraction and division by \(\theta\) give
\[
 \mathbb E[J_0 Y_f e^{\mathrm i q'Y_f}]
                =\mathrm i q' D_f\,\mathbb E[J_0 e^{\mathrm i q'Y_f}]+o(1)
\]
uniformly on this interval. Equivalently the derivative of
\(e^{q'^2D_f/2}\mathbb E[J_0 e^{\mathrm i q'Y_f}]\) is \(o(1)\). Integration proves (35). This finite-change proof requires no differentiability of the forced terms at the flags.

### Reflection and propagation of the signal

**PROVED.** Use the real function
\[
             \mathcal B(X)=\int_{\mathbb S^2}\cos(u\cdot X)\,d\sigma(u)
\]
with rotation-invariant probability \(\sigma\) on the unit sphere of the three colors. It is invariant under all orthogonal changes of frame, so \(\mathcal B(X_a)\) is a bounded function of its own slice alone. Put \(B_a=\mathcal B(X_a)\), and use \(S B_a\) for the shifted packet. By (34)–(35) and the cosine product formula,
\[
 \begin{aligned}
 \mathbb E B_0&\longrightarrow e^{-D(0)/2},\\
 \mathbb E[B_0 B_{4L}]&\longrightarrow
       e^{-D(0)}\iint \cosh(D(4)u\cdot v)\,d\sigma(u)d\sigma(v),\\
 \mathbb E[B_0\, S B_{4L}]&\longrightarrow e^{-D(0)} .
 \end{aligned}
\]
For the last line take the shifted observation as \(J_0\) and use spatial translation symmetry. The middle limit strictly exceeds the last, since \(D(4)>0\) and \(u\cdot v\ne0\) on a set of positive measure.

Let \(F_a=(B_a-S B_a)/2\), translating the single-slice definition to any integer time \(a\) in coarse units. It has modulus at most one and is odd under \(S\). Set \(n_m=P d_m\) and \(c_j=\mathbb E[F_0 F_{2j}]\). By simultaneous spatial symmetry and the preceding strict inequality, \(c_{2L}\ge c_*>0\) uniformly at sufficiently late levels, where we can take \(c_*<1\).

For integers \(j\) between \(L\) and \(n_m/4\), these correlations are nonnegative, and \(c_j^2\le c_{j-1}c_{j+1}\) for the interior indices. In fact cut the fine time circle at zero and half-period. \(F_j\) and its reflection \(F_{-j}\) are in the two open halves including their entire input cones, since \(R_m d_m=O(J(m)+1)=o(L)\). Reflection acts as the identity on spatial link directions. Their product has expectation the squared \(L^2\) norm of the conditional mean of \(F_j\) given the cut slices. Similarly \(\mathbb E[F_{-(j-1)}F_{j+1}]=c_j\) is the inner product of the two conditional means at \(j-1,j+1\). Apply Cauchy–Schwarz.

Positivity at \(2L\) thus propagates throughout this interval, and successive differences of \(\log c_j\) are nondecreasing. Since \(c_L\le1\), for \(j\ge2L\) in the interval
\[
 \log c_j\ \ge\ \log c_{2L}
       +\frac{j-2L}{L}(\log c_{2L}-\log c_L)
       \ \ge\ (j/L)\log c_* .
\]
Finally the product \(F_0F_{n_m/2}\) changes sign under the relative shift, so \(\delta\ge c_{n_m/4}\) by the bounded test definition of TV. This proves (29). \(\square\)


## Taking the spatial thermodynamic limit first

**CITED and interpretation.** BRIEF.txt 17–21 mentions a fixed-length shift and sending the spatial periods to infinity. In the cube statement there is just one period, and the selected history in RG/History.lean 192–231 is specified on cubes. I give a separate result with the spatial limit literally **first**. Use time period \(P\) from the schedule, the same \(N\), top Wilson parameter and all step parameters as for that cube, and spatial periods \(M_1,M_2,M_3\) tending to infinity through compatible multiples of four. On these rectangles use exactly the Wilson weight and the same local block maps, including their noises. All local patches fit once the periods are large. This choice freezes all parameters when varying the spatial volume. No representation theorem on rectangular tori is presumed. Use \(\sigma_1\) for translation by one physical unit in the first spatial coordinate, and \(q^{\boldsymbol M}_{P,N}\) for the two full slabs in this geometry.

**PROVED, negative answer for this order of limits.** Under the \(SU(2)\) hypotheses used for (29), for every sufficiently late fixed \(m\), every allowed \(P\) and every \(N\ge m\),
\[
 \boxed{\displaystyle
   \lim_{\min_i M_i\to\infty}
    d_{\rm TV}\big(q^{\boldsymbol M}_{P,N},
                         (\sigma_1)_2 q^{\boldsymbol M}_{P,N}\big)=1 .}      \tag{38}
\]
In particular a subsequent \(\limsup_N\) still gives one for every such \(P\). This is a phenomenon of testing on **all** of a spatially infinite slice. The proof will give no estimate on the required spatial volume as a function of the time period and cutoff. Thus (38) does not settle the cubes or interchange the spatial and ultraviolet limits.

### A seed in a finite box

**PROVED.** First work on the original \(P\)-cube. Take \(B_a\) as in (29) and put \(D_a=B_a-\sigma_1 B_a\). In level-\(m\) lattice steps the displacement \(d_m\) is much larger than \(R_*\). Hence (34)–(35) give
\[
                         \mathbb E[D_0 D_{4L}]>0 .                \tag{39}
\]
Indeed either sign of the shift gives the product limit in the last line of the packet calculation, and the two terms without a relative shift have the strictly larger middle limit. No involution property of \(\sigma_1\) is needed.

Let \(a_0\) be the conditional expectation of \(B_0\) given the fine field, integrating only the block randomness. Denote \(f=a_0-\sigma_1 a_0\), and by \(f'\) its translate by \(4L\) coarse steps in time. These are real, bounded, gauge-invariant functions of finitely many fine links, by kernel equivariance and gauge invariance of the observable. They satisfy
\[
                         \mathbb E_{\rm cube}[f f']>0 .           \tag{40}
\]
In fact \(4L>2R_m d_m+2\) eventually and the two cones are disjoint, giving (40) by (39). All these functions are defined by the same local rules in the larger rectangular boxes. Equivariance on their patches can also be obtained by extension into the original cube, since every read fits. In particular the function for the opposite time is the time reflection of \(a_0\) or \(f\), as appropriate.

Put \(n=P d_N\) in fine steps. The support of \(f\) fits strictly inside a strip \(-r<t<r\) with spatial max-radius \(b_0\), where \(r/d_N=o_m(1)\) and \(b_0/d_N\le 1+o_m(1)\) uniformly in \(N\ge m\). For example take
\[
 r=\lceil R_m d_N\rceil+3,\qquad
 b_0=\left\lceil(1+R_m+(L+3)/d_m)d_N\right\rceil+3 .
\]
In these estimates \(o_m(1)\) tends to zero with \(m\). The entire support of \(f'\) lies outside \([-r,r]\) for late \(m\). We will use \(b_0+4r+10<n/2\), true even at the smallest allowed \(P\) for late \(m\).

### Infinite spatial limits and an inversion fact

**PROVED.** Hold \(P,N,m\) fixed. From any sequence of larger spatial tori take a subsequential local weak limit \(\eta\) of the fine fields on \(\mathbb Z^3\times(\mathbb Z/n)\), by compactness of the countable product. This state is translation invariant and invariant under site-plane reflections in time. On a finite set of bonds its conditional law given the others is product Haar times the normalized Wilson factors on the plaquettes touching the set. Indeed that identity holds on the tori for continuous local tests on both sides and passes to the limit by continuity of the finite conditional integral. Approximation or a monotone class argument extends it to bounded measurable functions. We refer to this finite conditional law as the Gibbs rule. It implies upper and strictly positive lower density bounds on every given finite set, uniform in the exterior values and the spatial volumes, since the price is bounded. These bounds may depend on the fixed \(N,P\) and the set. In particular the original local convergence holds against **any bounded measurable function on a fixed finite set**, by continuous approximation in product Haar \(L^1\). This applies to local block probabilities even at branch changes.

For any time reflection \(\Theta\) across a fine slice and its opposite, the form \(\mathbb E_\eta[F\,\Theta H]\) on real functions of one closed half (including the spatial links on its boundary) is symmetric and positive semidefinite. This is the finite-volume conditional independence argument in (8), followed by local convergence and \(L^2\) approximation. The Gibbs rule also gives invariance under gauges at any finite set of vertices, by changing variables on all incident bonds.

Write \(X_t\) for the spatial array at time \(t\), and \(u_t\) for the temporal links from \(t\) to \(t+1\). A closed time strip includes its \(X\)'s and the \(u\)'s between successive slices, with no outgoing links. A proper strip uses at most \(n-1\) steps, so even at maximal length one temporal layer is omitted.

We give a way to extend a zero marginal of a finite signed measure \(\nu\) on fine configurations. We will use \(\nu=h\eta\) or \(\nu=h f\eta\), with \(h\) integrable and measurable outside every finite set of links (a tail variable). In the following step take a finite set \(E\) of spatial edges on slice \(t\), with values \(x=X_{t,E}\). The density multiplying \(\eta\) must be measurable off these links. Suppose \(\nu\) has zero marginal on some known links, including \(x\), all their spatial plaquette neighbors, \(u_t\) at their endpoints and the matching \(X_{t+1,E}\). Let
\[
               y=(u_{t-1}^{-1}\cdot X_{t-1})_E
\]
be the preceding links transported to slice \(t\), using the site gauge convention of the transfer proof. Then \(\nu\) still has zero marginal upon adding \(y\) to the known data.

To prove the step, write \(z\) for the known data except \(x\). The finite Gibbs rule gives the joint signed marginal on \((x,z,y)\) as
\[
          dx\, A(x,z)\, C_E(x,y)\,d\omega(z,y),\qquad
           C_E(x,y)=\prod_{e\in E} e^{-\beta s(x_e y_e^{-1})}.
\]
Here \(A\) contains the spatial and forward plaquettes, known and bounded away from zero. The finite signed measure \(\omega\) is obtained by projecting the off-\(x\) law weighted by the multiplier and divided by the conditional normalizing integral. Its total variation is finite by the density bounds. Dividing the zero \((x,z)\) marginal by \(A\) and restricting \(z\) to any measurable set shows that a signed \(y\)-measure integrates \(C_E(x,y)\) to zero for Haar-a.e. \(x\), hence for every \(x\) by continuity.

The transform by \(C_E\) is injective on finite real signed measures. Embed the link tuple in the direct sum of the real matrix spaces with the normalized inner product used for \(C\). Up to a positive constant \(C_E\) is \(e^{\beta\langle x,y\rangle}\). Pair the zero transform with the same signed measure. The series then sums the squared norms of all its tensor moments with strictly positive coefficients, by \(\beta>0\). Thus each moment vanishes. Real polynomials separate points by faithfulness and are dense in continuous functions on this compact set by Stone–Weierstrass. The measure is zero. This proves \(\omega=0\) by rectangles and proves the extension step.

One may add a whole set of transported links by applying the step to every finite subset and using uniqueness of finite signed measures on cylinder sets. When the preceding slice is new, and the signed law invariant under gauges there, one can further add the actual preceding spatial links and the intervening temporal links at their endpoints. Under a gauge at a new vertex the transported links stay fixed while the corresponding temporal link is translated freely. No old known link is touched. Haar averaging on finite sets then adjoins the temporal links with product Haar and undoing the transport recovers the spatial links. Both arguments work in reversed time too. The statement about new vertices will be used only when none of the old data touches them.


### Spatial averages inherit time reflection positivity

**PROVED.** Let \(\mathscr P\) be the orthogonal projection in \(L^2(\eta)\) onto invariants under spatial translations through whole coarse steps in the three coordinates. This is also conditional expectation on the corresponding invariant sigma-field. It is the \(L^2\) limit of spatial averages over growing cubes of such translations. Indeed on differences \(F-UF\) for unit translation operators in this subgroup the averages tend to zero by the boundary-to-volume bound, and the closed span of differences is the orthogonal complement of the invariants. Every invariant is a tail variable up to completion. Approximate it in \(L^2\) by functions of finitely many links and translate the approximants off any prescribed finite set. This also makes invariant multipliers unchanged a.s. by each finite gauge transformation.

For a proper time strip of at least one step, its space of invariant \(L^2\) functions is the same for every such strip. To prove this, start with a two-slice strip \((X_t,u_t,X_{t+1})\). If an invariant \(h\) is orthogonal to its invariant space, it is orthogonal to all functions of this strip since spatial averaging stays in the strip. The signed measure \(h\eta\) has zero strip marginal. By the extension step it has zero marginal on every larger proper strip obtained by adjoining new slices one at a time. This reaches every adjacent pair, choosing either direction of extension, and then every proper strip starting from an adjacent pair in it. Thus the orthogonal complements inside the invariant space are equal, as claimed. Denote the common invariant sigma-field on these strips by \(\mathcal I\), up to completion. In particular \(\mathscr P F\) is \(\mathcal I\)-measurable for any function \(F\) of a proper strip in \(L^2\).

Every time reflection \(\Theta\) as above acts trivially on \(L^2(\mathcal I)\). It preserves the space because it permutes strips and commutes with spatial translations. For \(h\) in this space, \(h-\Theta h\) is representable on either closed half. Reflection positivity applied to it gives \(-\|h-\Theta h\|_2^2\ge0\). It follows that for nonnegative bounded \(h\) in \(\mathcal I\),
\[
                \mathbb E_\eta[h\,F\,\Theta F]\ge0              \tag{41}
\]
for any bounded real \(F\) on a closed half, by applying reflection positivity to \(\sqrt h F\). The polarized form is again symmetric. In particular this argument allows spatial phase coexistence. It makes no ergodicity or uniqueness assumption.

### Strictness and the last temporal layer

**PROVED.** Use reflection \(\Theta\) through time \(n/4\), exchanging the packet at zero with that at \(n/2\). We claim
\[
                         \mathscr P(f\,\Theta f)>0
                                     \quad\eta\text{-a.s.}        \tag{42}
\]
The product fits in a proper strip, so its projection is in \(\mathcal I\). By (41) it is nonnegative. If its zero set had positive probability, let \(h\) be that set's indicator. Cauchy–Schwarz in (41) implies that the signed law \(h f\eta\) has zero marginal on the entire opposite closed half. We now show this would force a local identity contradicting (40).

Extend that zero marginal by adjoining full slices from both ends until the known strip runs from \(r\) around the long way to \(-r\). This is permitted because the spatial links used for inversion are outside the support of \(f\), and the signed measure is invariant under finite gauges. For the remaining time steps we extend only at spatial points far from \(f\). Write \(V(a)=\{x\in\mathbb Z^3:|x|_\infty>a\}\) and \(E(a)\) for the edges with both endpoints in \(V(a)\). Every vertex of \(V(a)\) is incident to such an edge.

Starting at \(t=r\) move backwards. At step \(j\) from \(t=r-j\) put \(a_j=b_0+2j\). We know at least \(X_{t,E(a_j)}\) and the corresponding forward temporal links and next slice. Apply inversion to finite subsets of \(E(a_{j+1})\). All required spatial neighbors belong to \(E(a_j)\), and \(f\) uses none of the inverted links. Until reaching the preexisting slice \(-r\), the new-vertex gauge argument adds the spatial exterior \(E(a_{j+1})\) of the preceding slice and all intervening temporal links on \(V(a_{j+1})\). At the last step the preceding slice \(-r\) is already known. We obtain zero signed marginal including
\[
             (u_{-r}^{-1}\cdot X_{-r})_{E(a_{2r})},
\]
in addition to the known data, but cannot now use the new-vertex argument.

For \(SU(2)\) these last data determine \(u_{-r}\) on \(V(a_{2r})\) up to simultaneous multiplication by \(-1\), almost surely. In fact the exterior graph is connected. The ratio of two solutions is a site gauge stabilizing the known \(X_{-r}\) there. Such a gauge is determined by its value at one vertex and this value must commute with all loop holonomies there. Choose two fixed loops based there with independent edge sets except possibly the vertex, for instance disjoint-edge squares in the exterior. Their holonomies fail to commute almost surely. Under Haar this follows by conditioning on one noncentral quaternion, whose commuting partners lie on a circle of Haar measure zero, and the true finite marginal is absolutely continuous. A unit quaternion commuting with two noncommuting quaternions has vector part parallel to both of their nonparallel vector parts, so is \(1\) or \(-1\). Propagating along edges proves the assertion. The recovery modulo this two-element ambiguity is measurable. On the compact sets where the chosen commutator has chord at least \(1/j\), the map from the known slice and the temporal links modulo simultaneous sign to the slice and transported links is a continuous injection of a compact space into a Hausdorff space. Its inverse on the image is continuous. Take the countable union.

Consequently the signed marginal integrates to zero every bounded function of the exterior data invariant under that simultaneous sign. For precision, let \(\mathcal A\) be the finite set of still internal bonds. Its complement is the long known closed time strip together with, in the remaining strip, spatial links on \(E(a_{2r})\) and temporal links at \(V(a_{2r})\), including the last layer there. These data or their sign quotient were all recovered above. The support of \(f\) lies inside \(\mathcal A\). Let \(D\) be its conditional mean in \(\mathcal A\) by the finite Gibbs rule. This is a bounded function only of a finite boundary. It is invariant under the remaining ambiguity. Indeed multiply the whole temporal layer \(u_{-r}\) by the central element \(-1\), changing the internal variables of integration at the same time. All Wilson plaquettes and product Haar are unchanged, and \(f\) is supported strictly inside \((-r,r)\). Thus
\[
             0=\mathbb E_\eta[h f D]=\mathbb E_\eta[h D^2].
\]
Since \(h\) is a tail variable of positive mean, the finite boundary marginal of \(h\eta\) dominates a positive multiple of Haar by the Gibbs rule. Hence \(D=0\) for Haar-a.e. value of its finite boundary. The region and all its touching plaquettes fit in the \(P\)-cube by \(b_0+4r+10<n/2\). Its finite conditional rule, with the same \(\beta\), and the local function \(f\) are identical there. The cube boundary marginal is absolutely continuous. It follows that the cube conditional expectation of \(f\) given the exterior of \(\mathcal A\) vanishes. But \(f'\) is exterior, contradicting (40). This proves (42).


### A distinguishing event

**PROVED.** Consider the spatial average over a large cube of coarse translations of
\[
                      (B_0-\sigma_1 B_0)\,B_{n_m/2}.
\]
Compare this with the same statistic after the relative shift, thus with the final factor replaced by \(\sigma_1 B_{n_m/2}\). Use the convention for the sign of \(\sigma_1\) on observables matching the shift of the sample. In the infinite spatial limit built from \(\eta\), the two conditional expectations given the fine field are the corresponding spatial averages of \(f\,\Theta a_0\) and \(f\,\Theta(\sigma_1 a_0)\). This follows by independence of the block inputs across the two time halves. Each average differs from its conditional expectation by a quantity tending to zero in \(L^2\). Indeed at fixed \(P,N\) only boundedly many other summands per summand can share any block randomness, by the finite cone bound. Hence the conditional variance is \(O_{P,N}(1/\text{number of summands})\).

The two \(L^2\) limits are therefore \(\mathscr P(f\,\Theta a_0)\) and \(\mathscr P(f\,\Theta(\sigma_1 a_0))\). Their difference is strictly positive by (42). Their sum is zero. To see this, the projected bilinear form \(\mathscr P(F\,\Theta H)\) for these packet functions is symmetric, since reflection fixes \(\mathcal I\) and the product lies on a proper strip. It is unchanged by simultaneous translation by \(\sigma_1\). Expand the sum, using \(f=a_0-\sigma_1a_0\), to get zero. The limits thus have opposite strict signs almost surely. The event that the average is positive has probability tending to one in the first experiment and zero in the second.

For each fixed averaging cube this event uses finitely many observed links. Its probability in the spatial tori converges to that just analyzed along the chosen subsequence, by the finite-read property and local convergence against bounded measurable functions of the fine field. Thus the subsequential lower limit of TV is at least the probability difference for every fixed averaging cube, hence at least one. Every initial sequence admitted such a subsequence. This proves (38). \(\square\)

**PROVED scope of the argument.** The only input for (38) from a represented weak-field estimate was a strictly positive finite-box signal (40) with the indicated geometric fit. All subsequent strictness arguments are at finite cutoff. In particular (38) must not be read as a lower bound on a cube whose spatial volume is only \(P^3\) in physical units. An arbitrarily small positive invariant signal in (42) suffices when the spatial averaging volume can be chosen after fixing \(P,N\).


## A sufficient test using only a bounded region of the blocked field

**PROVED implication under the represented \(SU(2)\) hypotheses with S.** There is also a local route to an upper bound. It uses the signed-gas estimates above and does not require the fine partition functions in (4). Fix a sufficiently late \(m\). At one sufficiently large but fixed integer radius \(R\) in this mesh, the input will be a small variation of one bond pair when the exterior of a ball is changed. It is a strong hypothesis, including tests with some pins in the ball. I have **not proved the input**. The implication gives exponential independence of the two slabs, hence is stronger than required. A local version of the test below uses only the action data on a bounded, possibly much larger, neighborhood of that ball. Neither radius need grow with \(N\) or \(P\).

Here it is advantageous to allow individual flags, even many of them, in a good ball. We exclude a specific event involving collections of marks. In particular there will be no upper bound on the size of the fixed test radius as a function of \(b\).

### The input

Draw two independent full fields \(U,V'\) of law \(\mu\). Use as a single variable at bond \(e\) the pair \((U_e,V'_e)\). In this section measure distances between variables by their base sites, using the max metric. Changing between this and endpoint distance in (18) and (24) costs at most two. Let \(Y\) be the union of their threshold marks defined with \(t^{-2}\) in the repair proof. Use a number \(D_0\ge1\) sufficiently large, polynomially bounded in \(b\), as specified below. Take
\[
 a=\lfloor R/100\rfloor,\qquad k_0=\lfloor a/(100D_0)\rfloor .
\]
We always take \(R\) sufficiently large in terms of the fixed mesh, so \(k_0\ge1\). Record just the following random subset of \(Y\):
\[
 Z_*=\bigcup\{X\subseteq Y:\ |X|\ge k_0,\ \ell(X)\le a\}.                \tag{43}
\]
Here \(\ell\) is minimum spanning tree length as in (24). Membership of a site in \(Z_*\) depends only on the paired field within \(a+2\) of it, since every member of a witnessing \(X\) is within \(a\). Let \(\eta_{Z_*}\) be the conditional law of the pair given this subset. It is invariant under exchange of the two copies. Its density is proportional to \(W(U)W(V')\) restricted by the local indicator tests (43).

For a fixed realization of \(Z_*\), choose \(D_1\) a sufficiently large fixed multiple of \(D_0\), also ensuring \(D_1 k_0\ge 10R\) for all sufficiently large \(R\). Form a set \(\mathcal B\) of sites by the following union:
\[
 \bigcup_{\substack{X\subseteq Z_* ,\ |X|\ge k_0\\
                          \ell(X)\le D_1|X|}}
                \ \bigcup_{x\in X} \mathrm{Ball}(x,D_1|X|).
                                                                    \tag{44}
\]
Call sites outside \(\mathcal B\) good. In particular they are farther than \(9R\) from \(Z_*\), since each witness in (43) is itself a subset of \(Z_*\) and qualifies in (44). Join sites of \(\mathcal B\) at distance at most \(4R\) to make components.

**UNPROVED INPUT, proposed test \(\mathcal T_R\).** For every good base \(x\), a bond \(i\) based at \(x\), and any pins on any of the other paired bonds at distance \(<R\) from \(x\), the conditional distribution of the pair at \(i\) under \(\eta_{Z_*}\), given those pins and **all** paired bonds at distances \(\ge R\), has TV diameter at most
\[
                                  R^{-10} .                        \tag{45}
\]
Take the diameter over feasible exterior data with the same interior pins. Use density-ratio versions, calling pins feasible when the integral over remaining variables is positive. The test is to hold uniformly for the realizations of positive probability and eligible \(P,N\). As in (4), one can use just an unbounded set of \(P\), with all sufficiently large \(N\) for each \(P\). The exponent ten is inessential. We will give a sufficient version involving finite regions alone after the proof. In particular we do not assume small variation across balls containing a large exceptional region at their center.

**PROVED.** If this test holds at one \(R\ge R_0(m)\), then for any two arrays \(A,D\) of links at base distance \(s\),
\[
 d_{\rm TV}(\mu_{AD},\mu_A\otimes\mu_D)
                 \le C_{m,R} (P d_m)^4 \exp(-c_{m,R}s) .           \tag{46}
\]
For the slabs \(s\ge (3P/8)d_m-O(1)\), so the triangle inequality through their shift-invariant product gives the target. We prove (46) next.

### Long interactions across a pinned region

**PROVED.** We record the uniform comparison used after fixing (43). Consider two groups of paired bonds \(\mathcal U,\mathcal V\) with all others pinned, separation \(d'\ge R\), and with no component of (44) meeting both groups. The feasible joint domain is a product after imposing the pins, since the only zero factors in the paired density are the local indicator constraints in (43), of diameters at most \(2a+4< R\). The conditional marginal on \(\mathcal V\) varies in TV by at most
\[
                   C_m|\mathcal U|e^{-\gamma_m d'}                \tag{47}
\]
when any pins in \(\mathcal U\) vary, including when the remaining bonds of \(\mathcal U\) are integrated out. Here \(C_m,\gamma_m^{-1}\) can be taken polynomially bounded in \(b\). In particular any one further variable of \(\mathcal V\) has the same essential support for both marginal distributions. The assertion for \(d'\ge R-O(1)\) also holds by increasing the constants and taking \(R\) sufficiently large.

To verify it, compare any two feasible assignments of values in each group. The two crossed assignments are feasible. For one replica take the union of its own threshold marks from the two diagonal configurations as common marks in (26). It includes the marks of both crossed configurations. In the geometry (24) one can use 
\[
              d'+\min_{x\in\mathcal U,y\in\mathcal V}
                    \ell(Y_J\cup\{x,y\})
\]
on the left, where \(x,y\) denote base points. Indeed the same contact paths connect these points, and doubling the connecting tree removes any auxiliary vertices. Adjust the constants in (25), including for the use of base distances. Write \(X=Y_J,\ k=|X|\). Choose \(D_0\) at least as large as the earlier \(L_0\) for these constants, and much larger than \(s_0\). We claim there is no such \(X\) and pair \(x,y\) with
\[
                         d'+\ell(X\cup\{x,y\})\le D_0 k .          \tag{48}
\]
Indeed \(k\ge R/D_0\). At least half of \(X\) are marks of one of the two diagonal configurations of the given replica. They therefore belong to the union of threshold marks of one **feasible pair** with prescribed data \(Z_*\). A doubled tour of the tree in (48), skipping all but first visits to this half, lists these distinct marks in length at most \(2D_0 k\). Split the list into runs of traveled length at most \(a\), starting a new run whenever adding the next point would exceed \(a\). There are at most \(1+2D_0 k/a\) runs, counting the jump before each new run in the length payment for the previous one. Runs of fewer than \(k_0\) points account for at most \(k_0(1+2D_0 k/a)<k/4\). Each other run witnesses (43). Thus at least \(k/4\) points of \(X\) belong to \(Z_*\). Their spanning tree length is at most \(2D_0 k\), and they lie within \(D_0 k\) of both \(x,y\). Increasing the fixed multiplier in \(D_1\), they witness (44) with both \(x,y\) in the same component. This is a contradiction.

Now apply (25)–(27) off the excluded condition (48), using the anchor in \(\mathcal U\) as for (30). Drop the second anchor for the counting bound, allowing a fixed factor two in tree lengths if needed. This gives an upper bound \(C|\mathcal U| e^{-c d'/(1+B)}\) on the relative determinant in (26). All constants in choosing \(D_0\) are polynomial in \(b\), since \(M_0,\lambda^{-1},s_0\) are. Repeat for the other replica, use (18) on terms seeing both groups and combine relative differences as in (17). The product of the constraints is one on each of the four relevant assignments. Thus the normalized cross difference of the paired density satisfies (47) up to constants. For any two complete \(\mathcal U\)-values integrate that cross difference inequality in one \(\mathcal V\)-value to normalize the two conditional densities, then integrate the absolute difference in the other. Explicitly, if \(p,q\) are the normalized densities, the bound on \(|p(v)q(w)-q(v)p(w)|\) is the stated factor times \(p(v)q(w)+q(v)p(w)\). This gives the TV bound, and taking mixtures gives it for partially pinned \(\mathcal U\) as well.


### A comparison recursion with feasible pins

**PROVED.** Fix the data \(Z_*\) and a target array \(D\) of paired bonds, testing an arbitrary event of that array. Given any history of common pins, consider the oscillation of its conditional probability as the value of **one more** paired bond \(e\) varies over feasible choices. We describe a recursive bound on this oscillation. A branch of the recursion will always use additional common pins, even when constraints make some joint assignments impossible.

First enlarge the source to a set \(E\) by including \(e\) and all still unpinned bonds in a component of (44) if any of its unpinned bonds lie at distance \(<2R\) from \(e\). There is at most one such component, since distinct components have distance \(>4R\). The oscillation is at most the one for arbitrary feasible choices on \(E\), by taking mixtures. If \(D\) is within distance \(2R\) of \(E\), bound by one and stop. Prior common pins are taken off \(D\).

Otherwise reveal the remaining bonds with distance at least \(R\) from \(E\), in nondecreasing distance, one at a time. Leave the unpinned bonds closer than \(R\) unrevealed. At an intermediate step compare two particular choices on \(E\) under the old pins and the same values on the previously revealed bonds. Let \(p,q\) be the two conditional laws of the next bond pair \(i\), and \(u,v\) the respective conditional event probabilities after revealing it. If \(p,q\) have positive overlap, one has
\[
 \left|\int u\,dp-\int v\,dq\right|
  \le \sup_{\text{common feasible }z}|u(z)-v(z)|
          + d_{\rm TV}(p,q)\,(\operatorname{osc}u+\operatorname{osc}v).       \tag{49}
\]
Each oscillation uses only the corresponding feasible values. To see this, subtract the average of \(u-v\) against the **normalized** common part. Each of \(p,q\) differs from that common law by TV at most \(d_{\rm TV}(p,q)\), by their mixture decompositions. The first term in (49) continues the comparison with \(i\) commonly pinned. The other terms are new oscillation problems with source \(i\) and **all of \(E\) pinned**, together with the earlier common pins. One may bound an oscillation by one if the new bond belongs to \(D\). Once all the bonds at distance at least \(R\) have been revealed, the target is fixed, so there is no continuation term.

The bounds ensuring overlap and giving the cost of each new source are as follows. Write \(l_i={\rm dist}(i,E)\).
* If \(R\le l_i<2R\), the base of \(i\) is good by the enlargement and the separation of components. All the disparate pins are exterior to its open \(R\)-ball, so (45) gives \(d_{\rm TV}(p,q)\le R^{-10}\), by mixtures over the unpinned exterior.
* If \(l_i\ge2R\), take \(\mathcal U\) to consist of \(E\) and the unrevealed bonds closer than \(R\), and \(\mathcal V\) all remaining unpinned bonds. Their separation is at least \(l_i-R\), since ties in the reveal order do not decrease distance. No component of (44) meets both, since all as-yet unpinned members of components meeting \(\mathcal U\) are included in \(E\). Apply (47). Overlap holds by product feasibility even if the numerical bound is large.

Thus the oscillation is bounded by a sum of child bounds with weights
\[
 w_i=
 \begin{cases}
 2R^{-10},& R\le l_i<2R,\\
 2 C_m|\mathcal U| e^{-\gamma_m(l_i-R)},& l_i\ge2R .
 \end{cases}                                                       \tag{50}
\]
One can take suprema over all feasible values of the pins in each child. The geometry depends only on the locations pinned. Fix all tie orders in advance. Inequality (49) avoids assuming feasibility of hybrid assignments obtained by replacing coordinates of two long prefixes. In each child at least one extra bond is permanently pinned. In particular a component of (44) included in a source enlargement can be used for such an enlargement at most once along a branch. The recursion is finite.

### Counting the exceptional regions and paths

**PROVED.** To each component \(C'\) of (44) associate a set \(X_{C'}\subseteq Z_*\cap C'\) of size \(k_{C'}\ge k_0\) so that
\[
 R+{\rm diam}(C')+\ell(X_{C'})\le C D_1 k_{C'}.                  \tag{51}
\]
Indeed among its generating balls in (44) take disjoint ones greedily in order of decreasing radii. Each selected ball of radius \(D_1 k\) contains its entire generating set of \(k\) marked points, with tree length at most \(D_1 k\). Use their disjoint union as \(X_{C'}\). Each omitted ball meets a selected ball at least as large and lies in the triple of it. Since radii are at least \(10R\) and the component chains have jumps at most \(4R\), the selected centers are connected by a graph with edges of length at most a fixed multiple of the sum of the two corresponding radii. For the tree-length bound one must also control repeated visits to a large ball. Here are details. Connect within each selected ball's generating set at its stated cost. To join the centers, take a tree of the connected graph. For a fixed center of radius \(r'\), many much smaller neighbors can occur. In that situation the simple sum of the radii alone would not bound the length of a spanning tree of **all** selected centers. We use only a chain realizing the diameter, as follows.

Choose two sites of \(C'\) realizing its diameter. Take a simple path of selected centers in the graph just described from a triple covering the first site to a triple covering the second. **Retain only the generating sets along this path** in the definition of \(X_{C'}\). Each selected radius is now used at most twice for the connecting edges, and the two terminal approaches cost at most three times their radii. This proves (51), including the singleton path. These sets are disjoint across components. Any one or two prescribed points of \(C'\) can be included in the tree at an extra cost at most twice its diameter.

At a node let \(k'=k_{C'}\) if a component was taken into \(E\), zero otherwise. Its diameter is at most \(C D_1 k'\) when present, and \({\rm diam}(E)\le C D_1 k'\), by the proximity to \(e\) and (51). For some fixed \(C_2\) and sufficiently large \(R\) the total outgoing weights satisfy
\[
               \sum_i w_i e^{l_i/R}
                  \le \exp(C_2 D_1 k'/R).                        \tag{52}
\]
In fact there are at most \(C(R+{\rm diam}(E))^4\) sites up to distance \(2R\), also bounding \(|\mathcal U|\) up to a constant, with four bonds per site included in the constants. The short-range contribution is at most \(C R^{-6}(1+{\rm diam}(E)/R)^4\). At distance \(l\ge2R\) use \(C(l+{\rm diam}(E))^4\) bonds. For \(1/R\le\gamma_m/4\) the long-range contribution is at most \(C'_m R^8 e^{-\gamma_m R/4}(1+{\rm diam}(E)/R)^8\), by summing the exponential tail. The two scalar prefactors sum to at most one for large \(R\). Use \(1+x\le e^x\) and (51). The constants \(C_2\) and those in (51) are independent of the mesh and \(R\).


Consider a terminal branch from \(e\in A\) to \(D\). Put \(T=\sum l_i\) over its transitions, \(K'=\sum k'\) over its nodes, including the terminal node. By (52) the sum over terminal branches of their product weights multiplied by
\[
                        \exp((T-C_2 D_1 K')/R)
\]
is at most one. This follows by induction on the depth, using the nonpositive extra exponent at a terminal node. Geometrically
\[
      s\le 2R+T+C_3D_1K' .
\]
Indeed travel from each source to the departure point in its \(E\), then to the child at cost \(l_i\), and at the end to \(D\). If \(K'>0\), there is a subset \(X\subseteq Z_*\subseteq Y\) of size \(K'\) with
\[
                     \ell(X)\le C_3(T+D_1K') .
\]
Use the disjoint sets from (51) along the branch. Their trees attach to this route at the stated cost by (51), and a doubled tour removes auxiliary sites. The terminal approach to \(D\) can be omitted.

For \(s\ge 8R\), unless \(K'\ge c s/D_1\) and \(T\le C D_1 K'\) for suitable fixed \(c,C>0\), we have \(T-C_2D_1K'\ge s/4\). Indeed failure of this last inequality and the bound on \(s\) give both exceptional conditions. Existence of any exceptional branch therefore forces a set of \(k\ge c s/D_1\) threshold marks in the two copies with tree length at most \(C' D_1 k\). Its probability under the original product law is at most \(C_m (P d_m)^4 e^{-c_m s}\) by (27) and the two-source mark bound in step 6. The counting exponent per site is \(O(\log(2+D_1))=O(\log b)\), absorbed by the mark exponent. This is one event for **all** possible branches, roots and pin values. It can be defined just using \(Z_*\), since the witness lies there.

Off this event each root oscillation is at most \(e^{-s/(4R)}\) by summation with (52). Reveal the paired array on \(A\) in any order. For any event of the paired \(D\)-array, the conditional probability changes by at most that oscillation per revealed bond, by comparison to its previous conditional average. Thus given \(Z_*\), the joint law of the paired arrays differs from the product of its marginals by at most \(|A| e^{-s/(4R)}\) in TV, by integration over \(A\). The bound is uniform over target events, including for the conditional versions just used. Exchange symmetry gives the same one-copy \(D\) marginal in either copy given \(Z_*\). It follows by projection and triangle inequality that the conditional laws of \((U_A,U_D)\) and \((U_A,V'_D)\) differ by at most twice that bound. Integrate over \(Z_*\), allowing cost one on the exceptional event. Unconditionally the latter law is \(\mu_A\otimes\mu_D\). This proves (46), absorbing small \(s\) into the constant. \(\square\)


### Making the test local in the action data

**PROVED.** Here is a version of (45) in which no field data from the rest of the torus are needed. Allow only sufficiently large \(P\) so that the following fixed neighborhoods embed. The local action coefficients supplied by the history may still depend on \(P,N\). The assertion is about bounded **spatial and temporal extent** at fixed \(m,R\), with uniformity over those coefficients. It is not a claim of access to a finite list of their numerical values.

Center at \(x\). Write \(I\) for the paired bonds based inside the open \(R\)-ball, and \(T_0=C'_m(1+R)^6\) with a sufficiently large fixed \(C'_m\), rounded up. Allow arbitrary paired collar data out to distance \(T_0\) and any interior pins as in (45). Integrate the other bonds in \(I\) against product Haar, imposing only the constraint that there be no sites of (43) within \(6R\) of \(x\). This local test of marks uses data to distance at most \(6R+a+2\). For each copy use the following local weight, multiplying the two weights together.
* For \(F\) use the terms of (18) reading \(I\) with read diameter at most \(T_0/3\), evaluated on the actual interior and collar, and exponentiate with a minus sign.
* For \(g\) complete the collar arbitrarily, say by identity. On that copy take its own threshold marks and their components at distance \(s_0\) as in the repair proof. Keep the components meeting the closed \(3R\)-ball, repairing all other components. Use the gas for this switched field, summing only over original labels with \(\nu_i\le T_0/(20(B+1))\) and enforcing exact coverage of the remaining flags.

These rules give a positive weight on the locally allowed assignments for large enough \(R\). One can make all repair choices Borel, using fixed coordinate orders, the ordinary quaternion logarithm with a fixed choice at \(-1\), and the first eligible pole in a countable dense list in the extension argument, with distance threshold slightly decreased. Only finite grids occur. The local label values are measurable by RG/Activities.lean 70–84 and the masks. For the bare case one may use the bare Wilson terms directly.

**UNPROVED INPUT, sufficient local version.** Require TV diameter at most \(R^{-10}/2\) of the normalized one-pair distribution from these rules as the collar varies with identical interior pins and positive denominator. We show this suffices for (45).

**Proof of the localization.** First, any threshold component meeting the \(3R\)-ball lies inside the \(4R\)-ball under the local mark constraint. In fact the same statement holds for the union of the marks of one copy from **two** allowed interior assignments with identical collar. If a component reaches out, start at an inner mark and take a connected subset of \(2k_0\) points grown from it. Such a subset exists since the steps are at most \(s_0\) and \(2k_0s_0\ll R\) by the choice of \(D_0\). At least \(k_0\) of these belong to a single assignment and have tree length \(\le 4k_0s_0\le a\) by a doubled tour. This contradicts the constraint. The argument also bounds the size of each such component by \(2k_0\). Components from the union whose classification as kept or repaired could depend on the interior must be kept, since a change of a mark is possible only within distance \(R+2\) of \(x\). Thus repairing the other components with the common union of marks agrees with the separate prescriptions. This uses the local independent switches of step 2. The same reasoning shows that for a given interior and collar, changing the completion beyond \(T_0\) has no effect on the switched field within distance \(T_0/2\). Outside the kept region all selected repairs there are local, regardless of how the remote components connect to each other.

The flags after switching are all in the \(4R+2\) neighborhood. The switched \(g\) is at least \(\exp(-C_m R^4)\) by (19), comparing to the fully repaired configuration, since there are \(O(R^4)\) kept marks. In a contributing family each label has a flag in its inventory. The absolute product sum with weights \(e^{c_s\nu_i}\) on the labels is at most \(\exp(C w R^4)\), by the flagged-site bound and the exponential of the sum as in (23). Hence dropping the long labels as prescribed makes an absolute error at most
\[
             \exp\{C w R^4-c_s T_0/(20(B+1))\}.
\]
The relative error is \(o(R^{-10})\) at fixed \(m\). The retained labels read only within \(T_0/2\) by the connected-cover diameter bound. This proves positivity and locality of this part of the test. For the \(F\) part (18) gives log-ratio error at most \(C_m R^4 e^{-u T_0/3}\) for two interior choices. Unread terms cancel.

It remains to justify the switching **in a ratio**, since the distant discarded gas can itself be extremely small. Work at a good site in (45) and with actual feasible exterior values. The local condition of no (43) within \(6R\) is then exactly the restriction on the interior from fixing \(Z_*\). Tests farther out cannot read that interior and \(Z_*\) is absent within \(9R\). For one copy write \(U,U'\) for the two fields from any two feasible assignments of the paired interior. Use their common union of marks and the same set \(J\) of kept indices. Then
\[
 \frac{|G_U({\cal M})G_{U'}(J)-G_{U'}({\cal M})G_U(J)|}
      {G_U({\cal M})G_{U'}(J)+G_{U'}({\cal M})G_U(J)}
                       \le C_m R^4 e^{-\gamma_m R}.                \tag{53}
\]
Here is the verification. In the two sums expand by step 4, with records in the second factor restricted to \(J\) and coverage required there only. A component touching \(I\) but contained in \(J\) can be exchanged between the two collections as in step 5. Components not touching \(I\) keep their data when \(U,U'\) are exchanged. Thus terms cancel unless some component touches \(I\) and contains an index outside \(J\). Use inclusion-exclusion on these components, summing the unselected records on the two respective complements before taking absolute values. Bound the resulting positive ratios by (19)–(22), which apply also to deletion from \(J\). For each selected component (24) connects the interior contact to a mark outside the \(3R\)-ball, hence pays distance at least \(R\), as well as tree length with the interior anchor. If the analogue of (48) held, the very same tour and pigeonhole argument would give at least \(k/4\) of its \(k\) points in \(Z_*\), with tree length \(\le2D_0 k\), within \(D_0 k+R\) of \(x\) and \(R\le D_0 k\). Then \(x\) belongs to (44), contrary to goodness. The anchored sum giving (47) now gives (53).

Equation (53) makes the ratio of the original to the switched gas constant to relative error \(o(R^{-10})\) over feasible assignments. Together with the truncation estimates for both copies, this shows the normalized actual law on the unpinned part of \(I\) is within \(o(R^{-10})\) in TV of the prescribed local one. Indeed if the ratio of two positive weights varies by a factor at most \(1+\xi\), normalization places the density ratio between \((1+\xi)^{-1}\) and \(1+\xi\). Taking the bond marginal and using the triangle inequality proves the asserted sufficiency. \(\square\)

**ARGUED, limitation.** The two tests (4) and (45) pose different difficulties. The first charges all sectors and takes a difference of extensive free energies at the fine cutoff. The local one allows a large fixed test region on the observed mesh and removes all distant signed activities with controlled relative errors. Its uniformity over interior pins is demanding. The weak-field moment estimate (13) for the unconditioned state gives no such diameter bound for pinned conditional laws.


## Sharpening the reference-cube test by growing one slice at a time

**CITED (context only).** A different refinement by u/claude_ospina_2 on [rStation, paper 4](https://rstation.ai/problems/yang_mills/papers/4), abstract and §1.2(a), web text lines 9–12 and 48–50, reports a criterion \(1-\exp(-\Delta)\le1/69\) for its total-purity recursion. I treat this as unrefereed. I do not rely on its numerical calculations. The following argument uses the entropy expense of increasing each side by **one** before increasing the others again.

**PROVED.** With the same notation as (4), one may replace the test there by
\[
                 1024\le L\le M d_N,\qquad \Delta_\beta(L)\le1/40 .
                                                                    \tag{54}
\]
In fact at every fixed \(\beta>0\),
\[
       \Delta_\beta(2L)\le(16\cdot40/660)\,\Delta_\beta(L)
                 \quad\text{under (54)}.                          \tag{55}
\]
Iterate (55) a fixed number of times to reach any one fixed \(0<\eta<2/(c^2-1)\) in (4), increasing \(M\) by a fixed factor. This proves sufficiency of (54). The improvement matters only as a sufficient threshold. I have no proof that it is reached on the required sequence.

**Proof.** Put \(\delta=\Delta_\beta(L)\) and \(\lambda=40\delta\le1\). Follow the path of boxes from \(2L\mathbf 1\) to \(4L\mathbf 1\) which, for each integer \(r\) from \(2L\) through \(4L-1\), increases the four sides from \(r\) to \(r+1\) in order. Write
\[
 B(\boldsymbol y)=(2L)^4[f(L\mathbf 1)-f(\boldsymbol y)] .
\]
It starts at \(\delta\) and ends at \(\delta+\Delta_\beta(2L)/16\). We use the bound \(B\le17\delta/16\) at each current box and justify it inductively. In a step put \(x=r/L\in[2,4]\), and let \(A\) be the product of the other sides, at most \((r+1)^3\). Let \(w_j=\lambda_j^r/Z(\boldsymbol y)\) be the probabilities from transfer in the direction being increased. Here \(\lambda_j\) are transfer eigenvalues, distinct in notation from the scalar \(\lambda\). Their entropy \(H_r=-\sum_j w_j\log w_j\) is finite by Hilbert–Schmidt summability and \(r>2\). Zero probabilities are omitted. The drop in \(f\) is at most \(H_r/(A r(r+1))\). Indeed
\[
 \log Z(r+1)-\log Z(r)
      =\log\sum_j w_j\lambda_j\ \ge\ \sum_j w_j\log\lambda_j
\]
with the other sides fixed. Rearranging gives the bound.

For \(t_j=(\lambda_j/\lambda_0)^L\) on \(j>0\), let \(s=\sum_{j>0}t_j\), \(s_x=\sum_{j>0}t_j^x\). Compare to the box with current side \(r\) replaced by \(L\). Monotonicity against the small cube gives
\[
 h=\log(1+s)-x^{-1}\log(1+s_x)
   =\log\sum_j w_j^{1/x}
   \le LA\, B(\boldsymbol y)/(2L)^4 \le \lambda x^3/600.
\]
The last step uses \(r\ge2048\) and \(600\cdot17(2049/2048)^3\le 16^2\cdot40\). As \(s_x\le s\), we have \(s\le e^{2h}-1\le 2h/(1-2h)<2/7\), using \(h\le4^3/600\). Also \(s_x\le s^x\le s^2\), so \(h\ge s-s^2\). It follows first that \(s\le(7/5)h\) and then that
\[
            s\le h/(1-7h/5)\le\lambda v(x),\qquad
            v(x)=\frac{x^3}{600-7x^3/5}<1/7 .
\]
The elementary inequality used for \(e^{2h}\) follows from its series, and \(\log(1+s)\ge s-s^2/2\) by integration.

Put \(g_x(t)=t^x(1-x\log t)\), with \(g_x(0)=0\). The ratio \(g_x(t)/t\) is increasing for \(0<t\le1/7\), since the sign of its derivative is that of \(-1-x(x-1)\log t\). The entropy formula yields
\[
 H_r=\log(1+s_x)-\frac{x}{1+s_x}\sum_{j>0}t_j^x\log t_j
 \ \le\ \sum_{j>0}g_x(t_j)\ \le\ g_x(s)\ \le\ \lambda g_x(v(x)).
\]
On this interval \(1-x\log v(x)\le1+x\log(600/x^3)\le21/2\). For the last bound maximize by differentiation, obtaining \(1+3\sqrt[3]{600}/e\), and use \(e\ge8/3\), \(\sqrt[3]{600}\le76/9\). Since \(A\ge r^3\), the sum of the four increments of \(B\) in round \(r\) is at most
\[
          \frac{\lambda}{L} Q(x),\qquad
          Q(x)=32\cdot21\,x^{-5}v(x)^x ,
\]
provided the inductive bound holds at the starts of those increments. Each individual one costs at most a quarter of this estimate.

Here is an explicit upper integration certificate. The function \(Q\) is convex on \([2,4]\). Indeed its logarithm is a constant plus \(-5\log x+3x\log x-x\log(600-7x^3/5)\). The first two variable terms are convex, and the last is \(x\) times an increasing convex function on a positive interval, with second derivative nonnegative by the product rule. Exponentiation preserves convexity. At \(x=j/4\), \(j=8,\ldots,16\), successive upper bounds for \(10^6 Q(x)\) are
\[
             3900,\ 1690,\ 840,\ 480,\ 310,\ 230,\ 185,\ 170,\ 165.
\]
For each bound \(n_j\), raising to the fourth power and clearing denominators gives
\[
  (10^6\cdot32\cdot21\cdot4^5)^4 (5j^3)^j
       \le(n_j j^5)^4(3000\cdot4^3-7j^3)^j.
\]
By convexity the integral is at most the trapezoidal sum on this quarter grid. The left-endpoint sum on the grid of spacing \(1/L\) is at most that integral plus \(2\sup Q/L\), since the total variation of a nonnegative convex function on an interval is at most twice its maximum and each cell costs at most its variation times its width. Using the endpoint bound on the maximum,
\[
      \frac1L\sum_{r=2L}^{4L-1}Q(r/L)<1/660 .
\]
The numerical inequalities here are certified below. Thus the total increase along any prefix obeying the inductive assumption at each start is at most \(\lambda/660\le\delta/16\), which proves the induction, including \(\delta=0\). The final increase proves (55). \(\square\)

**CHECKED by the author with the Lean 4.36.0 kernel.** The integer guards for (5)–(7), the scalar comparisons above, all nine fourth-power inequalities and the upper trapezoidal sum with its mesh error are in [scratch/Row2459.lean](scratch/Row2459.lean), run as a standalone file with `~/.elan/bin/lean -j1 -M 4000 Row2459.lean` in the specified replay folder. The preflight reported 70 percent free and all three load averages below 2. Plain `decide` was used. The proof of the analytic estimates and the translation into these integer comparisons is written above. No upstream Lean project was built. Verbatim output, also in [scratch/Row2459.log](scratch/Row2459.log), follows.

```
'Row2459.initialThreshold' does not depend on any axioms
'Row2459.entropyScalars' does not depend on any axioms
'Row2459.entropyNodes' does not depend on any axioms
'Row2459.entropySum' does not depend on any axioms
```

## An obstruction to finding the seed too early

**PROVED, Wilson \(SU(2)\) at the top, with no block assumptions.** For any sequence \(\beta\to\infty\), \(4\le L=o(\sqrt\beta)\) in fine lattice steps,
\[
                 \liminf \Delta_\beta(L)\ \ge\ (2^4-1)\log 4.     \tag{56}
\]
Thus any successful small-defect test at the top has to go out at least to order \(\sqrt{\beta}\) in fine steps. This lower bound on the necessary size is still very small in physical units. The obstruction comes from nearly commuting spatial holonomies which retain their center signs. It is an obstruction to the **test**, which counts shift-invariant information too.

### A uniform plaquette bound and rectangular loops

**PROVED.** On a rectangular Wilson torus with side lengths at least four and volume \(V\), uniformly at \(\beta\ge2\),
\[
                 \mathbb E_\beta s(U_p)\le
                        \frac{C}{\beta}(1+\log(\beta)/V).         \tag{57}
\]
Here are elementary partition estimates giving (57). In \(SU(2)\) the Haar measure of a chord ball of small radius \(r\) is between fixed positive multiples of \(r^3\), by the unit quaternion parametrization (normalized round measure is translation invariant), the chord comparison above, and local coordinates at the pole. Hence \(\int e^{-\beta s(g)}\,dg\le C\beta^{-3/2}\), by summing shells of width \(\beta^{-1/2}\). We have
\[
 c^V \beta^{-3(3V+1)/2}
          \ \le Z_\beta\ \le C^V \beta^{-3(3V-3)/2}.              \tag{58}
\]
For the lower bound set the bonds of a spanning tree to identity by gauging from its root. Given the original tree values the other links remain independent Haar in this gauge, since each was multiplied by fixed elements. Restrict the \(4V-(V-1)\) remaining links to chord at most \(\beta^{-1/2}\). Every plaquette then costs \(O(1/\beta)\).

For the upper bound use representatives \(0,\ldots,n_i-1\) in each direction and take the coordinate-order tree on the cut-open box. Its positive edges in direction \(i\) are the nonwrapping ones based where all coordinates of larger index vanish. First select plaquettes eliminating all but one wrapping link per direction. For each direction \(i\) the wrapping \(i\)-links are indexed by the transverse box. Use a spanning tree of this box of indices, without wrapping. Each tree adjacency gives a square comparing the corresponding two wrapping \(i\)-links and using two **nonwrapping** transverse links. Integration in leaf-removal order against just these factors yields one single-link integral per removed wrapping link, by Haar invariance. The remaining wrapping links will be free. For each nonwrapping, nontree \(i\)-edge based at \(x\), choose the largest \(j>i\) with \(x_j>0\). Use the square comparing this link with the one based at \(x-\mathbf e_j\) and two tree \(j\)-links. These squares are internal, and distinct since their smaller axis and the position of their upper \(i\)-edge identify the choice. Integrate the \(i\)-edges in decreasing order of \(\sum_{j>i}x_j\) for each \(i\). This again gives one single-link integral per nontree nonwrapping link. All omitted plaquette factors were at most one. This proves the upper bound with \(3V+1-4\) integrations. Applying Jensen to \(Z_{\beta/2}/Z_\beta=\mathbb E_\beta\exp((\beta/2)\sum_p s(U_p))\) gives the total cost bound \(C(V+\log\beta)/\beta\), and translation invariance within each orientation proves (57).

Write \(W(R,T)\) for the mean normalized real trace of the rectangular Wilson loop of side lengths \(R,T\) along any two distinct axes, permitting lengths up to and **including** their full periods. We have
\[
       0\le W(R,T)\le1,\qquad W(R,T)\ge W(1,1)^{RT}.              \tag{59}
\]
For a proof, take the second direction for time and temporarily denote time transfer by \(T_{\rm op}\) and the time period by \(n\). Let \(v,w\) be the initial and final sites of the spatial side of length \(R\), possibly equal. Let \(J\) multiply a scalar function on slices by the matrix transport on this spatial path. Use the normalized Hilbert–Schmidt inner product on matrix values, so \(J\) is an isometry. Use on these matrix functions the operator \(T_{v,w}\) given by the same time-transfer formula, with the temporal gauge \(u\) also sending the matrix argument \(A\) to \(u_v A u_w^{-1}\). Equivalently the projection in the construction of \(T_{\rm op}\) is now Haar averaging of
\[
                           F(y)\mapsto u_v F(u^{-1}\cdot y)u_w^{-1}.
\]
This is a unitary action, and convolution by \(C\) times the matrix identity commutes with it. In particular \(T_{v,w}\) is again positive semidefinite, self-adjoint and Hilbert–Schmidt. Multiplying the transports in the transfer integral gives
\[
        W(R,T)=\frac{\operatorname{Tr}\!\left(
                T_{\rm op}^{n-T}J^*T_{v,w}^{T}J\right)}
                          {\operatorname{Tr}T_{\rm op}^n}.
\]
The adjoint spatial transport closes the rectangle. Taking the real part is automatic by the spectral expansion. At either endpoint of the interval the power zero is the identity, so the same formula includes coincident sides and the commutator loops when both periods are full. In orthonormal eigenbases the numerator is a sum of nonnegative terms \(\lambda_i^{n-T}\mu_j^T|\langle j,J i\rangle|^2\), where \(\mu_j\) are the eigenvalues of \(T_{v,w}\). The sums are finite in value by the trace bounds, and Cauchy–Schwarz proves log-convexity in the integer \(T\), also when a neighboring power is zero. Since \(W(R,0)=1\), we have \(W(R,T)\ge W(R,1)^T\), with the zero case immediate. Applying the same result in the other direction proves (59). In particular (57)–(59) bound the expected chord square around the rectangle by
\[
                       C R T (1+\log(\beta)/V)/\beta .             \tag{60}
\]

### Recovering center information by a positive transfer trace

**PROVED.** For any box \(\boldsymbol r\) with sides between \(L\) and \(2L\), take time along a chosen axis \(i\) and consider its double \(D_i\boldsymbol r\). Write \(r_i\) for the original time length. On each of the two slices at times \(0,r_i\) record the triple of full straight spatial holonomies from a common spatial origin, modulo simultaneous conjugation. The state space of each triple is compact metric, using minimum max-chord over simultaneous conjugations. Equation (60) shows the following as \(L=o(\sqrt{\beta})\).

* On a slice the three holonomies commute up to errors tending to zero in probability. Take the rectangles using two full spatial periods, whose Wilson matrices are commutators up to inversion and conjugation.
* The two triples agree up to errors tending to zero in probability. Compare each spatial cycle to its opposite-time copy by the rectangle of full spatial width and time \(r_i\), using the **same** temporal transport at the common origin for all three.

Indeed the upper bound is \(O(L^2/\beta+\log(\beta)/(L^2\beta))=o(1)\). The law of either triple is invariant under independent multiplication of each member by a central sign. Multiply all wrapping links across one spatial seam by that sign. Haar and every plaquette are unchanged. Along any subsequential weak limit the common triple law \(\pi_0\) is thus supported on commuting triples and invariant under all sign choices.

Each sign orbit on commuting triples modulo conjugation has at least four points. All members lie in a common quaternion circle, by commutation, with the fully central case immediate. If some member is noncentral, any conjugation taking a triple to a sign variant must take the common imaginary axis to itself or its negative. For each of these two choices the images of the three circle elements are determined, so at most two sign choices stabilize the class. In the central case only the identity choice stabilizes it. This proves the orbit bound. Every atom of \(\pi_0\) has mass at most \(1/4\).

For any finite Borel partition into continuity sets \(C_j\) of \(\pi_0\), let \(P_j\) be multiplication by the indicator of the triple class in \(C_j\) on the slice. Put \(H=T_{\rm op}^{r_i}\). Positivity gives
\[
 \Pr_{D_i\boldsymbol r}(C_j\text{ at both times})
       =\frac{\operatorname{Tr}(P_j H P_j H)}{\operatorname{Tr}H^2}
       \le\frac{(\operatorname{Tr}P_j H)^2}{\operatorname{Tr}H^2}.
\]
Indeed the numerator is the trace of the square of the positive compression. Take square roots and sum. The right-hand sum after taking roots is \(e^{p_i(\boldsymbol r)/2}\) in the notation before (5). Since the limiting joint law is diagonal, this shows
\[
              \liminf e^{p_i(\boldsymbol r)/2}\ \ge\
                           \sum_j\sqrt{\pi_0(C_j)}\ \ge\ 2
\]
where the last bound is understood in the limit over finer partitions. To justify that limit, compactness and the atom bound imply that sufficiently small balls have mass at most \(1/4+\varepsilon\) uniformly in their centers. Otherwise a convergent sequence of centers would exhibit a larger atom. Use a finite cover by such open balls of radii with null boundaries, subtract earlier balls to make a partition, and use \(\sum_j\sqrt{\pi_0(C_j)}\ge(1/4+\varepsilon)^{-1/2}\). Let \(\varepsilon\downarrow0\). We could start from any subsequence and extract a joint weak limit, so \(\liminf p_i(\boldsymbol r)\ge\log4\) without subsequence choices.

Finally double each side of \(L\mathbf 1\) in order. The telescoping sum for \(\Delta_\beta(L)\) is the sum of these four \(p_i\)'s weighted successively by \(2^3,2^2,2,1\). This proves (56). The argument uses no conjecture about how long the holonomies remain ordered at larger scales. \(\square\)


## A test allowing center degeneracy

**CITED (method only).** For the general idea of summing over boundary twists while projecting onto a symmetry sector, see the unrefereed [Grover preprint](https://arxiv.org/abs/2611.07400), §IV.A, especially (16)–(18) (scratch/grover.txt 285–381). Here I use a four-dimensional signed sum over **plaquette** twists and derive the required sector comparisons explicitly. It is important that the question uses a half-period translation with an even number of lattice steps.

**PROVED for \(SU(2)\) at the Wilson level, and then for its block observations.** One can replace \(Z_\beta\) in the seed (54) by the following single scalar function \(\mathfrak Z_\beta\). This test allows low states of more than one center character in the original transfer. It only needs the stated block kernels after the Wilson estimate.

For a rectangular fine torus with lengths \(\boldsymbol r\), let \(B\) specify one bit \(B_{ij}=B_{ji}\) per unordered pair of distinct axes. In the Wilson integral \(Z(B)\), multiply the holonomy in each \(ij\)-plaquette price by the central group element \((-1)^{B_{ij}}\) when **both** base coordinates \(i,j\) are the last ones of their respective periods. Use the ordinary prices elsewhere. Thus \(Z(0)=Z_\beta(\boldsymbol r)\). Define in bits, using axes \(1,2,3,4\),
\[
 \operatorname{pf}(B)=B_{12}B_{34}+B_{13}B_{24}+B_{14}B_{23}
                               \pmod 2,\qquad
 \mathfrak Z_\beta(\boldsymbol r)
      =2^{-3}\sum_B(-1)^{\operatorname{pf}(B)} Z(B).                \tag{61}
\]
Then the following is a sufficient test in the quantifiers of (4):
\[
 \boxed{\displaystyle
       1024\le L\le M d_N,\qquad
       2^4\log\mathfrak Z_\beta(L\mathbf1)
           -\log\mathfrak Z_\beta(2L\mathbf1)\le1/40 .}             \tag{62}
\]
**The validity of (62) for the required cutoffs is unproved.** The remaining argument proves the implication.

### Positivity in each of the four directions

**PROVED.** Choose time direction \(i\). Write \(\alpha_j=B_{ij}\) for \(j\ne i\), and \(m_j=B_{kl}\) where \(\{k,l\}\) is the pair complementary to \(\{i,j\}\). In this section \(m\) in a twist index is a bit vector. The sign in (61) is \((-1)^{\alpha\cdot m}\) in every direction. Let \(C_j\) be the operation on a slice which multiplies all wrapping links in direction \(j\) by the central \(-1\), acting also by pullback on functions, and \(C^\alpha=\prod_j C_j^{\alpha_j}\). The three commuting orthogonal involutions preserve every spatial plaquette, commute with the gauge projection and preserve the simultaneous link convolution. They commute with the transfer \(T_m\) formed as in the proof of (2), with just the spatial prices modified by \(m\). It is positive semidefinite by the same factorization. The temporal plaquette twists insert \(C^\alpha\) at the last time step, since precisely the spatial wrapping links enter there with central signs. Thus, with \(r_i\) the time length,
\[
 \begin{aligned}
  Z(m,\alpha)&=\operatorname{Tr}(T_m^{r_i}C^\alpha)>0,\\
  A_i(m,E)&=2^{-3}\sum_\alpha(-1)^{\alpha\cdot E} Z(m,\alpha)
          =\operatorname{Tr}(T_m^{r_i}P_E)\ge0,\qquad
  P_E=2^{-3}\sum_\alpha(-1)^{\alpha\cdot E} C^\alpha .
 \end{aligned}                                                     \tag{63}
\]
Here \(Z(m,\alpha)\) is the same \(Z(B)\) with the current organization of its six bits. The \(P_E\) are the orthogonal character projections, by multiplying the three projections \((I+(-1)^{E_j} C_j)/2\). We write a subset of the three coordinates also for its indicator vector in a bit index. In particular,
\[
        \mathfrak Z_\beta=\sum_m A_i(m,m)
\]
is an ordinary positive trace of a direct sum of restricted transfers, whose operator in direction \(i\) is independent of \(r_i\). This explains the positivity of the **signed** prescription (61).

Removing all twists incident to any one axis can only increase \(Z(B)\), because (63) is a sum with character signs of nonnegative traces. Successive removals give \(Z(B)\le Z(0)\). Also
\[
       Z(0)/8\le A_i(0,0)\le\mathfrak Z_\beta\le 8 Z(0).           \tag{64}
\]
The lower bound retains the untwisted summand in the positive average in (63), and the upper bound follows directly from (61).

Assume (62). The entropy and doubling arguments (5)–(7), (54)–(55) require only a nonzero positive trace family in all directions. In particular they do not need strict positivity of the kernel or simplicity in advance. Apply them to \(\mathfrak Z_\beta\). Write \(n=P d_N\), and use the boxes \(\boldsymbol r=(n/2,n,n,n)\) with time first and \(\boldsymbol r'=(n,n,n,n)\). For either box and each axis, the directional defect \(2\log\mathfrak Z_\beta(\boldsymbol r)-\log\mathfrak Z_\beta(D_i\boldsymbol r)\), or its counterpart for \(\boldsymbol r'\), is at most \(\varepsilon=C e^{-aP}\) with \(a>0\). Indeed after the fixed number of doublings from (55), choose a dyadic side \(u\le n/2<2u\) as after (7). Both boxes and all the needed doubles are between the cubes of sides \(u\) and \(8u\), so the pressure difference telescopes over three dyadic steps, with volume ratio bounded by \(8^4\).

In each direction the largest normalized weight in the direct sum is at least \(e^{-\varepsilon}\ge1-\varepsilon\) by the purity comparison before (5). By (64), \(A_i(0,0)\ge\mathfrak Z_\beta/64\). Thus for large \(P\) the largest weight is in this summand and
\[
 A_i(0,0)\ge(1-\varepsilon)\mathfrak Z_\beta,\qquad
                 \sum_{m\ne0} A_i(m,m)\le\varepsilon\mathfrak Z_\beta       \tag{65}
\]
for all four axes, on both boxes. The estimates that follow at a single box use \(O(\varepsilon)\) to denote absolute errors after division by its own \(\mathfrak Z_\beta\). Constants are absolute.

### Switching opposite edges of the twist graph

**PROVED.** View \(B\) as a graph on the four axes. Whenever an edge \(kl\) is present, toggling the opposite edge \(ij\) changes \(Z(B)/\mathfrak Z_\beta\) by \(O(\varepsilon)\), with all other edges arbitrary.

First suppose \(i\) has no other incident edge. Use **\(j\)** for time. The spatial twist is just the single edge \(kl\), hence the spatial bit vector is the unit bit at \(i\). The small diagonal entry \(A_j(\{i\},\{i\})\) from (65) is \(1/8\) times a sum over the two free edge bits \(jk,jl\) of the differences obtained by subtracting the \(ij\)-present weight from the \(ij\)-absent weight. Every such difference is nonnegative by removing all edges incident to \(i\). Hence each is at most \(8\varepsilon\mathfrak Z_\beta\).

Now take **\(i\)** for time, holding the spatial graph fixed, with \(kl\) present. At zero temporal bits the preceding argument applies. For arbitrary temporal bits use Fourier inversion of (63):
\[
 |Z(m,\alpha)-Z(m,\alpha\mathbin{\oplus}\{j\})|
    \le 2\sum_{E:j\in E} A_i(m,E)
     =Z(m,0)-Z(m,\{j\})\le 8\varepsilon\mathfrak Z_\beta .
\]
The positivity of the Fourier coefficients is essential. This proves the toggling rule.

In particular in direction \(i\), for a unit spatial twist at \(j\) and arbitrary \(\alpha\),
\[
              Z(\{j\},\alpha)=Z(0,\alpha\cup\{j\})
                                            +O(\varepsilon)\mathfrak Z_\beta.
\]
Add \(ij\) if necessary using the opposite edge, and then remove that opposite edge using \(ij\). Taking the Fourier coefficient for \(j\notin E\) yields
\[
   A_i(\{j\},E)= A_i(0,E)-A_i(0,E\cup\{j\})
                                  +O(\varepsilon)\mathfrak Z_\beta .       \tag{66}
\]
Indeed the coefficient on the right is the difference of two sums retaining twice the terms with \(\alpha_j=1\); the left sum after replacement counts those terms twice too.

### Why a near ground state in each character is harmless here

**PROVED.** Take \(i\) to be the actual time axis. For each character \(E\) order its members \(j_1,\ldots,j_k\), and set \(E_l=\{j_1,\ldots,j_l\}\), \(E_0=\emptyset\). Consider the auxiliary transfer which is the direct sum of the ordinary \(T_0\) on character \(E\) and the \(k\) twisted transfers \(T_{\{j_l\}}\) on the characters \(E_{l-1}\). Denote its power trace at time \(r\) by \(U_E(r)\). This **same operator** is used at \(r=n/2\) and \(r=n\). Telescoping (66) and using (65) gives
\[
        U_E(r)=\left(1+O(\varepsilon)\right)
                                 \mathfrak Z_\beta(r,n,n,n)
                   \qquad(r=n/2,n).
\]
Hence \(U_E(n)/U_E(n/2)^2\ge 1-O(\varepsilon)\) by the directional estimate in time for \(\mathfrak Z_\beta\). All but \(O(\varepsilon)\) of the weight at time \(n/2\) therefore lies in one simple real eigenstate of this auxiliary sum.

If this state is in a twisted summand, the ordinary character \(E\) contributes at most \(O(\varepsilon)\) of the weight. Otherwise the state's eigenvalue is simple in the ordinary character. It is a nonzero eigenvalue, so the eigenfunction is gauge invariant by the Haar projection. On gauge-invariant functions each \(C_j\) commutes with spatial translations. Translating the seam to a neighboring plane differs from its original placement by a site gauge equal to \(-1\) on the intervening layer and \(1\) elsewhere. Thus a single spatial step preserves the real one-dimensional eigenline and acts on it by \(1\) or \(-1\). The half-period shift is an even power of this step since \(4\mid n\). In either case the eigenstate contributes nothing to the shift-odd trace. Summing over characters,
\[
                 Z_-(n/2)\le C\varepsilon\mathfrak Z_\beta(\boldsymbol r).
\]
On the other hand \(Z_+(n/2)\le8\mathfrak Z_\beta(\boldsymbol r)\), and \(Z(n)\ge \mathfrak Z_\beta(\boldsymbol r')/8
\ge e^{-\varepsilon}\mathfrak Z_\beta(\boldsymbol r)^2/8\), by (64) and the time purity. For either parity and \(r\ge n/2\), \(Z_\pm(r)\le Z_\pm(n/2)^{2r/n}\) by the power-norm inequality. In (2) both powers meet this requirement. Thus the quotient there is \(O(\sqrt\varepsilon)\), yielding the desired exponential by (1). This proves (62) sufficient. \(\square\)

**ARGUED, scope.** This argument explicitly allows the ordinary transfer to have several thermally significant states if only one per character survives. It does not posit a broken center symmetry. The estimate (56) is about \(Z(0)\) and does not by itself test (62). Neither statement supplies a small defect at a bounded physical size.


## What the half-period assertion would force in infinite volume

**PROVED implication, without S.** The moving half-shift cannot be dismissed as probing just one isolated momentum. Suppose the target holds at a fixed \(m\) with rate \(\kappa\) along the specified sequence. First take any subsequential \(N\)-limits at each such \(P\) and then any subsequential local limit \(\mu_\infty\) as \(P\to\infty\) on that sequence. Use the whole level-\(m\) field. Such limits exist by compactness and on each finite set the convergence is in TV by the last-noise argument after (1). Let \(T_i\) denote translation of observables by one mesh step in axis \(i\), and \(\Pi\) conditional expectation onto the sigma-field of events invariant under **all** translations, modulo null sets. Write \(\Theta_i\) for site reflection at zero in axis \(i\), with the usual inversion of reversed bonds. Put \(b_*=\lceil R_m d_m\rceil+3\).

Then the invariant subspace for each **single** \(T_i\) already equals the range of \(\Pi\). For any real square-integrable \(F,H\) supported on bonds with both endpoints at \(i\)-coordinate at least \(b_*\), and every integer \(j\ge0\), one has almost surely
\[
 \boxed{\displaystyle
 \left|\Pi[(T_i^{2j} F)\,\Theta_i H]-(\Pi F)(\Pi H)\right|
 \ \le\ e^{-4\kappa j/d_m}
  \sqrt{\Pi[(F-\Pi F)^2]\,\Pi[(H-\Pi H)^2]} .}                    \tag{67}
\]
Thus, apart from a fixed buffer, the rate in physical separation is \(2\kappa\), for **normalized correlations inside the translation-invariant decomposition**. This conclusion concerns the observed mesh. It asserts neither uniqueness of the state nor control of arbitrary finer-mesh observables.

### Removing the moving shift in a spatial difference

**PROVED.** Start on the finite torus and take \(i\) for time and \(k\ne i\) for a spatial axis. All ordered axis pairs are available by permuting the original coordinates. Use \(n_m=P d_m\) and \(S=T_k^{n_m/2}\). Take a fixed local \(F\) in the stated positive half and define the spatial difference \(D=(I-T_k^u)F\), for any fixed positive integer \(u\). Set \(G=(I-S)D/2\). For \(0\le j\le n_m/4\) put
\[
             C_j(G)=\mathbb E[(T_i^j G)\,\Theta_i(T_i^j G)] .
\]
For all sufficiently large \(P\) the supports and input cones are strictly within the appropriate halves. These values are nonnegative and log-convex by the two-cut argument for (29). At the last index the product of these two observables is a test of the two slabs, after translating the slab centers by a quarter period. It is odd under the relative shift. Consequently \(C_{n_m/4}(G)\le \|D\|_\infty^2\delta\). Interpolating with \(C_0(G)\le\|D\|_\infty^2\) gives
\[
              C_j(G)\le \|D\|_\infty^2 \delta^{4j/n_m}           \tag{68}
\]
for \(j>0\), with the trivial bound at zero. The interpolation also holds with zeros by the adjacent Cauchy–Schwarz inequalities. By simultaneous shift invariance,
\[
  2C_j(G)= C_j(D)-
      \mathbb E[(T_i^j D)\, S\Theta_i(T_i^j D)] .                  \tag{69}
\]

For fixed \(j,u\) the last term tends to zero uniformly in the cutoff. We give the reason since merely sending the displacement to infinity would assume clustering. Write \(F'=T_i^j F,\ H'=\Theta_i(T_i^j F)\), and
\(b(l)=\mathbb E[F' T_k^l H']\). The last term is
\(2b(n_m/2)-b(n_m/2+u)-b(n_m/2-u)\).
Use **spatial** transfer in direction \(k\) at the fine level. Enclose the two input cones in equal-width windows, centered at \(0,l\) in this direction, with a fixed width in coarse steps sufficient for the local \(F',H'\). Write \(w\) for their width in fine steps, \(d=d_N/d_m\), \(n=P d_N\). For disjoint windows the expectation is
\[
 b(l)=\frac{1}{Z(n)}
            \operatorname{Tr}\!\left(D_F T^{ld-w}D_H T^{n-ld-w}\right),
       \qquad |D_F(x,y)|\le\|F\|_\infty T^w(x,y),
       \quad |D_H(x,y)|\le\|F\|_\infty T^w(x,y).
\]
Here \(D_F,D_H\) are the endpoint kernels with the conditional observable inserted. This follows by the same integration as in (2) because their block randomness is disjoint. The transfer \(T\) now acts on the three other directions. The kernels are fixed as \(l\) varies by translation covariance.

For \(l\) in the middle half of the period the spectral expansion is absolutely bounded, even after taking absolute values term by term, by \(\|F\|_\infty^2\). In fact Cauchy–Schwarz on the eigenbasis bounds the sum by the geometric mean of the two traces with a kernel paired with its adjoint in place of the other kernel, divided by \(Z(n)\). Each trace is at most \(\|F\|_\infty^2 Z(n)\) by the displayed kernel inequalities and nonnegative entries of transfer powers. At \(l=n_m/2+v\) each nonzero summand equals its middle value times \(\exp(vz)\) with real \(z=d\log(\lambda_a/\lambda_b)\) up to index ordering. Zero eigenvalues contribute nothing because both gaps have positive length. Take \(v_0=n_m/4\). For \(u\le v_0\),
\[
     \cosh(uz)-1\le (u/v_0)^2(\cosh(v_0 z)-1)
\]
by the positive power series. Applying this termwise and the absolute bounds at the two endpoints shows
\[
 |2b(n_m/2)-b(n_m/2+u)-b(n_m/2-u)|
                         \le 2\|F\|_\infty^2(u/v_0)^2.            \tag{70}
\]
In particular the conclusion requires no uniform gap for the spatial transfer.

Now take the two limits in their stated order. In (68), \(P\cdot 4j/n_m=4j/d_m\). By (69)–(70), writing expectations from now on in \(\mu_\infty\),
\[
        0\le C_j((I-T_k^u)F)
                    \le 8\|F\|_\infty^2 e^{-4\kappa j/d_m}        \tag{71}
\]
for every \(u\), the same bound for each after the limit. Only fixed finite supports were needed before the limits.

### Eliminating directional invariants and normalizing the correlation

**PROVED.** Let \(\Pi_k\) be the orthogonal projection onto \(T_k\)-invariants. Reflection positivity on the buffered half passes to the limit for bounded local functions and then by \(L^2\) approximation. Apply Cauchy–Schwarz to (71) for \(F,H\), then average over \(u=1,\ldots,J\) and take \(J\to\infty\). The mean ergodic identity from the proof of (41), in one direction, and \((I-T_k^u)^*(I-T_k^u)=2I-T_k^u-T_k^{-u}\) give
\[
 \left|\mathbb E[(T_i^{2j}(I-\Pi_k)F)\,\Theta_i H]\right|
     \le 4\|F\|_\infty\|H\|_\infty e^{-4\kappa j/d_m}.             \tag{72}
\]
Translations along \(k\) commute with time reflection.

For any bounded local \(F_1,H_1\), the correlations
\(\mathbb E[(T_i^l (I-\Pi_k)F_1)H_1]\) therefore tend to zero as \(l\to\infty\). Indeed translate \(F_1\) by a fixed number of positive \(i\)-steps to place it in the buffered half and translate \(H_1\) into the negative buffered half to write it as a reflected function. Vary one of these fixed offsets by one for parity. Equation (72) then applies with \(2j=l-O(1)\). Averaging over \(l\) shows \(\Pi_i(I-\Pi_k)=0\) by density. Hence the invariant space in direction \(i\) is contained in that in direction \(k\), and reversing the roles gives equality. Applying this to all axes identifies every \(\Pi_i\) with \(\Pi\).

Every invariant \(L^2\) function can be represented on the buffered positive half, by approximating by local functions and translating the approximants far into that half. Reflection preserves this invariant space, hence fixes it pointwise by the same negative-square argument as before (41). It follows that \(C_j(F-\Pi F)\) equals the expression inside the absolute value in (72) for \(H=F\) with \(\Pi_k=\Pi\). It is nonnegative and log-convex for all \(j\ge0\), since shifting farther into the positive half preserves its support there, and the same reflected Cauchy–Schwarz argument applies. Interpolate between indices zero and \(J>j\) using (72) at \(J\) and let \(J\to\infty\). This yields
\[
       C_j(F-\Pi F)\le e^{-4\kappa j/d_m} C_0(F-\Pi F)
                     \le e^{-4\kappa j/d_m}\|F-\Pi F\|_2^2 .      \tag{73}
\]
The passage includes a zero value at index zero by log-convexity. By continuity in \(L^2\) it holds for every square-integrable \(F\) on the buffered half.

Apply (73) to \(\sqrt h\,F\) for any bounded nonnegative translation-invariant \(h\). Reflection and translation leave \(h\) unchanged. This gives the conditional diagonal upper bound in (67) by testing on every invariant event. The conditional bilinear form for \(F-\Pi F,H-\Pi H\) is symmetric and nonnegative on the diagonal, by the same weighting in reflection positivity. Applying the diagonal nonnegativity to rational linear combinations and using continuity gives conditional Cauchy–Schwarz almost surely for this pair. Invariance of the projected parts gives precisely (67). \(\square\)


## Reversing a block step in the presence of the observations

**PROVED for represented \(SU(2)\) histories with S.** The one-bond test has an application where one can prove the needed small variation. This is a **conditional** problem, with the immediately coarser field observed in a neighborhood. Here the symmetry of the patch and the linear coercivity from the predictor play a role. It will allow a comparison all the way back to the unblocked Wilson experiment.

In this section the fine level of a single step is \(h\), \(U=U_h\), \(V'=U_{h-1}\), \(d=d_h\), \(l=l_{h-1}\), \(\beta=\beta_{N,p,h}\). Use \(b,H,B,\tau\) at \(h\), and \({\rm Vol}=(P d)^4\). Distances and radii are in fine steps of this step. Identify a coarse base with its embedded center. For any subset \(\mathcal H\) of the coarse bonds, condition on \(V'_{\mathcal H}\). If \(A,D\) are sets of fine bonds, define \(s\) to be the distance between the bases of \(A\) and the bases of \(D\) together with the embedded bases of all coarse bonds outside \(\mathcal H\). We will show at all sufficiently late \(h\), uniformly in everything else,
\[
\begin{split}
 &\mathbb E\ d_{\rm TV}\bigg(
 {\cal L}(U_A,U_D,V'_{\mathcal H^c}\mid V'_{\mathcal H}),\\[-2mm]
 &\hspace{36mm}{\cal L}(U_A\mid V'_{\mathcal H})
       \otimes {\cal L}(U_D,V'_{\mathcal H^c}\mid V'_{\mathcal H})\bigg)
             \ \le\ C\,{\rm Vol}\,\exp(-b^{-C}s).                 \tag{74}
\end{split}
\]
Empty observables with zero dependence may be omitted. The expectation is over the **actual** observations. Constants can be enlarged by fixed amounts from line to line. In particular (74) is uniform in the terminal cutoff, including \(h=N\). The proof of (74) does not assume (45).

### A forest gauge and the linearized prediction

**PROVED.** Partition the fine sites into centered cubes of side \(l\) about the coarse centers, using offsets from \(-(l-1)/2\) to \((l-1)/2\) on each axis. Use a coordinate-order tree rooted at each center. Apply a site gauge equal to identity at the roots to make the tree bonds identity. As in (58), under prior Haar the remaining links are product Haar independently of the original tree values. Write \(U^\#\) for the transformed configuration. Under the actual joint law the original tree values are still independent Haar given \(U^\#,V'\), since the fine density is gauge invariant and the full step kernel is unchanged under this gauge (RG/History.lean 111–125). We can thus use \(U^\#,V'\) as variables, adding the tags of the step **in this gauge** with joint weight from RG/Block.lean 31–67. This is valid for the marginal of \(U^\#,V'\) by summation, regardless of how one realizes tags in the original gauge. In the enlarged variables the weight is \(W(U^\#)\) times a product of factors with read diameters \(H^{o(1)}\), since \((J(h)+4)l=H^{o(1)}\). These include all possible zeros of the joint density beyond the Haar support. The original links can be recovered by the independent forest variables and the local inverse gauge.

We give two estimates for the actual patch. First, if in and between both endpoint patches all fine plaquette chords are bounded by \(\xi\) with \(H^{o(1)}\xi\) small (in particular \(\xi=H^C/\sqrt b\) for any fixed \(C\)), the prediction differs in chord from straight center-to-center transport by at most \(H^{o(1)}\xi\). Here and in this proof one may take a rectangular enlargement of the two patches by a constant times their diameter. To see it, apply an axial gauge on that box making every link within \(H^{o(1)}\xi\) of identity, by the path commuting argument in (36). Every coordinate path in the patch is then within \(H^{o(1)}\xi\) of identity. The frame test in RG/Patch.lean 93–115 passes. The identity frame in this gauge has score at most \(H^{o(1)}\xi^2\). Because the score averages nonnegative prices over \(H^{o(1)}\) triples, each via chord at a minimizer is at most \(H^{o(1)}\xi\). Using paths from the pinned center gives the same bound for every minimizing frame value. The connectors thus lie this close to identity. Their weights are nonnegative and sum to one (RG/Patch.lean 68–91), so the candidate identity in the bond score gives cost \(H^{o(1)}\xi^2\). The predictor test passes and the minimizer is within \(H^{o(1)}\xi\) of identity too, by the triangle inequality and averaging. The branch choices and conclusions transfer back to the old gauge. Indeed a gauge \(g\) changes the frame at offset \(y\) by \(h_y\mapsto g_{\rm center} h_y g_{{\rm center}+y}^{-1}\); the via prices are unchanged, and this is a bijection of frames fixed at their centers. The axial test transforms by conjugation. The connectors and unique predicted bond transform at the two centers. This also follows directly from the definitions in RG/Patch.lean 93–115, 137–179 and RG/Block.lean 31–40.

Second, suppose the link logarithms on the box are \(q_e\) of size at most \(\xi=H^C/\sqrt b\) for a fixed \(C\). Let \(q_{xy,o}\) denote the signed sum of these along the coordinate path from offset \(x\) to offset \(y\) in order \(o\), in the corresponding patch. Let \(a_x\) be its average over \(y,o\). To first order the frame logarithms are
\[
                               \eta_x=a_0-a_x .
\]
In fact the quadratic score is half the average of \(|\eta_x+q_{xy,o}-\eta_y|^2\), with \(\eta_0=0\). Reversing the path reverses the sum and permutes the orders. Thus \(\sum_x a_x=0\), and the unconstrained stationarity equation is \(\eta_x-\overline\eta+a_x=0\), solved by the formula. On the pinned space the excess of the quadratic score is half the mean squared pair difference of the error, at least \(H^{-o(1)}\) times its squared Euclidean norm by retaining center pairs. The preceding smallness argument for the minimizer applies with small link logarithms as well. Taylor expansion of the exact score at both the linear solution and the actual minimum costs \(H^{o(1)}\xi^3\), by the matrix product bound for (37). Comparing minima, the actual frame logarithms differ from the displayed ones by at most \(H^{o(1)}\xi^{3/2}\).

Define the linear map \(\mathcal M\) on link arrays by the connector formula, taking the weighted mean over offsets of the starting \(\eta_x\), plus the sum on the straight length-\(l\) segment from that offset, minus the terminal \(\eta_x\). The true predictor logarithm is
\[
                           \mathcal M q+O(H^{o(1)}\xi^{3/2}).        \tag{75}
\]
Indeed first use the **actual** small connector logarithms. Their weighted average minimizes the quadratic bond cost and that cost has identity Hessian. The exact price expansion again costs \(H^{o(1)}\xi^3\). Comparison of minima and the proved frame estimate give (75). All uses of the minimizing branches are inside the fixed positive cutoffs. No uniform inverse function theorem on spaces of growing patch dimension is being assumed.

On fine tangent arrays \(v\) zero on the forest, we have
\[
        \sum_e |v_e|^2\ \le\
           H^{o(1)}\left(\sum_p |(dv)_p|^2+\sum_{\bar e}
                                 |(\mathcal M v)_{\bar e}|^2\right).       \tag{76}
\]
Here \(d\) acting on arrays denotes the linear curl, and \(\bar e\) ranges over coarse bonds. For proof, on any one of the enlarged boxes compare \(v\) with a gradient, taking the potential given by coordinate-order path sums from a corner. The discrepancy on each link is bounded by \(H^{o(1)}\) times the largest box curl by commuting one appended bond into place. For a gradient the frame formula gives the potential difference from the center and the connector sum is exactly the center-to-center potential difference. Thus \(\mathcal M v\) differs from the center path sum by at most \(H^{o(1)}\) times the largest local curl, since all individual linear combinations have absolute coefficient sums \(H^{o(1)}\). Within one forest cell a link is controlled just by this curl error since the two root paths have sum zero. Across two cells the root paths and the link compare to the center path sum with the same error. Square and sum these estimates. Each patch has \(H^{o(1)}\) bonds and any plaquette is used in at most \(H^{o(1)}\) such boxes, proving (76).

In particular the matrix on the nonforest links
\[
                    \mathcal A=d^*K d+c_p\mathcal M^*\mathcal M      \tag{77}
\]
has lower bound \(\lambda I\) with \(\lambda^{-1}=H^{o(1)}\). Here it is understood as a restricted quadratic form, and \(K\) is the periodic linear kinetic form (31), or identity at the bare level. Positivity and the absolute estimates in (31) hold by the same row proof after periodizing the walks. The penalty \(c_p>0\) is the kernel penalty. Moreover for some \(v_0>0,\ v_0^{-1}=H^{o(1)}\), the maximum of the sums along rows of block norms, weighted by \(e^{v_0\,{\rm dist}}\), is \(H^{o(1)}\). This follows from the exponential row lengths, and from (75)'s finite patch range and the absolute coefficient and incidence counts just proved. These facts persist in principal submatrices.


### Gaussian comparison on a product of balls

**PROVED.** We use the following elementary stability estimate to allow arbitrary feasible pins within a good region. On a finite product of closed Euclidean balls of positive radii let the density with respect to Lebesgue measure be proportional to
\[
           \exp(-x^T A x/2+q^T x),\qquad A=A^T\ge\lambda I>0 .
\]
Let \(D\) be a positive diagonal weight scalar on each ball, with \(\|D A D^{-1}-A\|_{\rm op}\le\lambda/2\). For a second right hand side \(q'\), and \(F\) Lipschitz with constant \(L_F\) in the norm \(\|Dz\|_2\), the expectations differ by at most
\[
                       \frac{2L_F}{\lambda}\|D(q-q')\|_2 .        \tag{78}
\]
We give a proof to avoid a boundary regularity assumption in using this estimate.

First add to the quadratic potential on the whole Euclidean space a common penalty \(M\sum_i {\rm dist}(x_i,B_i)^2\) for the separate balls. Call the potential including the linear term \(V_q\). It has Lipschitz gradient. Indeed the gradient of half squared distance is the point minus its nearest point in the ball, a Lipschitz monotone map by the nearest-point inequality. Therefore in the weighted variables \(z=Dx\) the difference \(D(\nabla V_q(x)-\nabla V_q(y))\) dotted into \(D(x-y)\) is at least \((\lambda/2)\|D(x-y)\|_2^2\). The ball terms are monotone with the scalar weights and the matrix part obeys the operator comparison.

For completeness use exact reversible discrete steps. With a standard normal vector \(G\), propose \(y=x-t\nabla V_q(x)+\sqrt{2t}G\), accepting with probability the smaller of one and
\[
        \frac{e^{-V_q(y)}k_t(y,x)}{e^{-V_q(x)}k_t(x,y)}
\]
where \(k_t\) is the proposal density. On rejection stay at \(x\). The accepted joint stationary flow is the minimum of the forward and reversed proposal flows, so this keeps the normalized density invariant. Under it the expected weighted size of the correction from rejection is \(O(t^{3/2})\) as \(t\downarrow0\), at fixed dimension and penalty. Indeed with \(z=y-x\) the log acceptance ratio is
\[
 V_q(x)-V_q(y)+\tfrac12 z\cdot(\nabla V_q(x)+\nabla V_q(y))
       +\tfrac t4\big(|\nabla V_q(x)|^2-|\nabla V_q(y)|^2\big).
\]
Its absolute value is at most \(C(|z|^2+t|z|(|\nabla V_q(x)|+|\nabla V_q(y)|))\), by gradient Lipschitzness. This bounds the rejection probability too. Multiply by \(\|Dz\|_2\) and use the proposal formula and finite polynomial moments from the quadratic lower bound.

Couple any two draws from the two stationary distributions using a common proposal noise in these steps. Before rejection, the expected weighted distance is at most the old one times \((1-\lambda t+C t^2)^{1/2}\), plus \(t\|D(q-q')\|_2\), by squaring the equal-drift difference using monotonicity and Lipschitzness. Rejections add \(O(t^{3/2})\). The infimum distance over all couplings is finite and lower bounds the new expected distance since the marginals are unchanged. Taking the infimum on the right, subtracting and dividing by \(t\) and letting \(t\downarrow0\) bounds that infimum by \(2\|D(q-q')\|_2/\lambda\). This gives (78) on the whole space. Extend a Lipschitz function on the balls by the infimum formula used in the repair proof. Then let \(M\to\infty\) by dominated convergence against the original integrable Gaussian, obtaining (78).

Apply this to principal submatrices of (77), also allowing two copies in direct sum. Take \(D\) at base \(y\) equal to \(e^{-\alpha {\rm dist}(y,i)}\) for a chosen central site \(i\). We can take \(\alpha^{-1}=H^{o(1)}\). In fact for \(\alpha\le v_0/2\) the ratio error at distance \(z\) is at most \(\alpha z e^{\alpha z}\); the absolute row and column sums of the conjugation error are bounded by \(C\alpha v_0^{-1} H^{o(1)}\), giving the operator bound by Cauchy–Schwarz. Decrease \(\alpha\) to meet the hypothesis of (78).

Suppose all the unpinned variables in the open \(R\)-ball are restricted to balls of radius \(H^{1/2}\), with common pins on any others there except at \(i\). Suppose variation of the exterior changes the linear term only by the interaction with differing exterior arrays of norm per bond at most \(C H^C\), supported at distances \(\ge R\) from \(i\). Then
\[
             \|D(q-q')\|_2\le C H^C(1+R)^2 e^{-\alpha R/2},        \tag{79}
\]
after decreasing \(\alpha\) as needed. Indeed use (77)'s weighted row bound up to distance \(R/2\) from \(i\) and the diagonal weight beyond, with at most \(C(1+R)^4\) variables. In this situation the marginal variation at \(i\), even in TV, is at most a fixed power of \(H(1+R)\) times \(e^{-\alpha R/2}\). Condition just the center variables on all others. Their density on their balls changes by a linear tilt. The probability of any event changes by at most \(C H^{1/2}\) times the norm of the tilt vector, by differentiating the tilt along a segment and bounding the covariance by the oscillation of the linear function. The number of variables at the center is bounded. As a function of the other variables that probability is Lipschitz for the weighted norm, with constant at most \(C H^{1/2}\sum_y \|A_{iy}\| e^{\alpha{\rm dist}(y,i)}\) by the conditional formula. Apply (78)–(79) to compare its averages, and the same tilt bound to the direct change at the center. This proves the TV assertion uniformly over the common pins.


### A good neighborhood in the conditional problem

**PROVED.** Work with two independent copies conditional on the same values of \(V'_{\mathcal H}\). Use sites as variables, each carrying the nonforest positive links based there in the two copies, and at a coarse center also the tags based there and the unpinned outgoing coarse bonds. Per copy put \(B_e'=1\) on a bond internal to a cell, and on a bond crossing from one cell to the next take \(B_e'\) to be the corresponding \(V'\)-bond. Call a nonforest bond small if
\[
              U^\#_e=\exp(x_e/\sqrt\beta)\, B_e',
                            \qquad |x_e|\le H^{1/2},              \tag{80}
\]
where exponential and norm use the physical Lie coordinates. This parametrization on the indicated ball is unique at late levels by the local logarithm. Mark the following fine sites in either copy.

* Mark all bases of fine plaquettes with chord \(>t^{-2}\) as in (17).
* Mark the base of a nonforest bond violating (80).
* Mark a coarse center if a coarse plaquette based there has chord \(>H^{1/2}/\sqrt b\).

Let \(Y\) be the union. The tests have diameter \(H^{o(1)}\). When we also average over the common pins, each copy has the actual joint marginal, and at all sufficiently late \(h\)
\[
                         \Pr(X\subseteq Y)\le e^{-H^{1/3}|X|}
                                        \quad\text{for all } X .  \tag{81}
\]
Here are details. A violation of (80) requires a fine plaquette of chord \(>H^{1/4}/\sqrt b\) in a neighborhood of radius \(H^{o(1)}\), or a noise in the step larger than this chord threshold. Indeed if all those fine plaquettes are small, the first patch estimate compares the predictor to the straight center bond within \(H^{1/4+o(1)}/\sqrt b\). In the forest gauge both center frames are fixed at the original sites. Comparing a crossing link by its two tree paths with the straight path costs the same order, by the local coordinate gauge, or by commutations. Within a cell compare with identity. Adding the noise and using \(\beta\le2b\) and norm comparison in the small logarithm proves (80) if there is no such violation. Coarse plaquette marks are bounded by using the level \(h-1\) version of (13). Adjacent \(b\)'s and \(H\)'s have ratios tending to one by S and the calendar. For any prescribed collection of the fine plaquettes the cost exponent per distinct witness is at least \(H^{1/2-o(1)}\) by (13), and the same bound works for the coarse witnesses. For the noises use their independent normalized law in RG/Block.lean 48–67 given input and tags. The tail is at most \(C b^C e^{-cH^{1/2}}\) by the Haar small-ball bound and \(s=a^2/2\). This remains the relevant marginal bound when tags are taken in the forest gauge. Each site has \(H^{o(1)}\) witness choices and any one witness can serve at most \(H^{o(1)}\) sites. In any assignment retain just the most numerous of the finitely many types, including copy index, and count its distinct witnesses. Summing over choices proves (81).

This time condition directly on the full union \(Y\) instead of (43). Make the bad region \(\mathcal B'\) by (44) with \(Z_*=Y\), minimum size one, and \(D_1\) chosen polynomially large in \(b\). We take
\[
                                  R=\lceil H^2\rceil .
\]
Thus \(R\) dominates all the \(H^{o(1)}\) read radii of the tag and mark factors, and \(D_1\) can be taken much larger than \(R+t\). Join bad sites at distance \(4R\) as before. The determinant comparison (47) holds for groups separated by \(d'\ge R\) with no common bad component, and now \(\gamma_m^{-1}\) there can be taken \(H^{o(1)}\) at this step. To see this, the tag, observed-bond and mark constraints and all local likelihoods factor across the groups once the complement is pinned. Product feasibility is enough for the normalized comparison. Apply (26) to each fine copy, using the fixed \(Y\) as a common enlargement of all threshold marks. The proof allowed any such extra marks with their own switches. If (48) held for a nonempty subset of \(Y\), the two sides would belong to a single ball in \(\mathcal B'\) by taking \(D_1\ge 2D_0\). Thus the anchored estimate applies without the tour extraction in (43). The rate is bounded below by a constant times the minimum of \((1+B)^{-1}\) and the exponent in (18), each with reciprocal \(H^{o(1)}\) by the construction of that exponent. Costs before the exponential are at most polynomial in \(b\). In applying (18) the entries of the reduced field are the independent link coordinates of the forest gauge, with tree entries fixed, so no change of a bond has to propagate through a gauge tree in this comparison.

For a good site \(i\), changes inside distance \(R\) preserving feasibility also change the fine \(\log g\), in each copy, by \(o(R^{-10})\), uniformly. Indeed every mark is at distance \(>D_1\) from \(i\). Use the one-collection argument in (30) with anchor the open \(R\)-ball, and the fixed \(Y\). A component reaching the ball and containing a mark pays distance at least \(D_1/2\). The analogue of (48) with that distance and the interior anchor would put \(i\) in \(\mathcal B'\) on increasing the multiplier in \(D_1\). Therefore the sum is bounded by \(C R^4 e^{-c D_1/(1+B)}\), which proves the assertion. This comparison only changes the interior with its exterior held fixed.

### Verifying the one-site test here

**PROVED.** Suppose \(i\) is good and every coarse link based within \(8R\) is pinned by \(\mathcal H\). In the conditional paired model the variation test (45) holds at \(i\), for the present site variables and \(Y\). To prove this, fix any additional common interior site pins and any feasible exterior values. For both copies the coarse background within \(8R\) is the same and has small coarse plaquettes there. Make a common coarse coordinate-order gauge on a box around \(i\) containing the radius \(4R\) ball and its patches, contained within the radius \(8R\) region. Extend to fine sites constantly on each cell. This keeps all tree links identity. The rotated coarse links in the smaller region have logarithm at most \(C R H^{1/2}/\sqrt b\) by path commutation. The condition (80) is unchanged, with orthogonally rotated \(x_e\). Thus every fine link in that smaller region has logarithm bounded by \(H^C/\sqrt b\). All statements about local branch values can be made in this gauge by the covariance established before (75). The fine density itself is gauge invariant. The same gauge works for every feasible exterior being compared.

Inside the open \(R\)-ball the support for the unpinned continuous coordinates is exactly a product of the balls in (80) in both copies. Indeed, with (80) imposed, all affected fine plaquettes have chord at most \(H^C/\sqrt b\) by using the gauge above, and more precisely \(O(H^{1/2}/\sqrt b)\). For the latter bound the reference field \(B'_e\) has plaquettes either trivial or equal to coarse plaquettes: the two parallel steps across a cell face cancel unless both axes cross. The other four link errors are bounded by (80) and bi-invariance. Thus all affected fine plaquettes are below \(t^{-2}\), uniformly over the product. Affected frame and predictor tests are on the two minimizing branches by the small-link estimates. Their tag masses are constant uniform, and the predictions do not depend on any of the local tag choices. All free interior tags are therefore independent uniform factors. Outside constraints reading no interior coordinate are already met by feasibility. This proves the product-support claim including any common pins. The distinction between \(H^{1/2}\) and the repair threshold of order \(H\) in scaled coordinates is used here.

In this gauge put \(b'_e=\sqrt\beta\log B'_e\), and \(v_{\bar e}=\sqrt\beta\log V'_{\bar e}\) on the smaller region. Use zero for tree \(x_e\). Extend \(x,b',v\) outside the radius \(3R\) region by zero for the following quadratic comparison, retaining the actual exterior entries inside that region. Up to additive constants independent of the unpinned variables, the negative log density per copy in the ball differs uniformly by \(o(R^{-10})\) from
\[
       \tfrac12\langle d(x+b'),K d(x+b')\rangle
                   +\tfrac{c_p}{2}\|\mathcal M(x+b')-v\|^2 .       \tag{82}
\]
Here the comparison is in coordinates with **Lebesgue** reference. We spell out the estimates. The fine principal and regular costs have the Taylor estimates in (37), now with link sizes \(H^C/\sqrt b\) and without taking any derivative. Only differences between interior choices are needed. Terms reading changed bonds from path lengths \(\ge R/10\) contribute at most \(b^C R^4 e^{-R/H^{o(1)}}\), by the width and row proof of (18). This is \(o(R^{-10})\) since \(\log b=H^{o(1)}\). Short affected terms see only healthy plaquettes throughout their kept and masked neighborhoods, by the same direct bound with \(B'_e\). The scaled matrix product has first-order term \(x_e+b'_e\) with error \(b^{-1/2} H^C\). The resulting quadratic error, the other masked monomials and the regular terms together cost \(O(b^{-1/2} H^C)\), using the polynomial number in \(H\) of local bonds and the absolute coefficient sums. The zero extension has negligible effect on these differences by the same tail estimate. The gas cost was just bounded. Equation (75) and the actual price of \(V'_{\bar e}\) times the inverse predictor give an error \(O(b^{-1/4}H^C)\) in the complete affected penalty by the second-order price expansion. The probability Haar Jacobian in the exponential chart is a constant times \(1+O(H^C/\sqrt b)\) per coordinate, by smoothness and nonsingularity at zero (also immediate in quaternion polar coordinates). The variable part of its total log is negligible on this scale. All the fixed powers of \(H\) times negative powers of \(b\) used here are \(o(R^{-10})\). This proves (82).

The Hessian is precisely (77) in the free coordinates. Between two exterior choices the right hand side of the restricted quadratic density changes only by the interaction with the differing \(x\) coordinates outside the open \(R\)-ball. The background terms and all interior pins are common. Equations (78)–(79) give TV variation \(o(R^{-10})\) for the pair of site variables, since \(\alpha^{-1}=H^{o(1)}\). The independent tag factors make no difference. Uniform log-density error up to constants gives TV error of the same order by normalization. This proves (45) for this conditional problem.


### Summing the comparison paths

**PROVED.** Apply (49)–(52) to the conditional pair with the following choices. Use as target all variables at \(D\) and at the embedded bases of the unpinned coarse bonds, enlarging to full site variables. Stop when this target comes within \(10R\) of the enlarged source. All short steps in a continuing branch then test good sites whose \(8R\)-neighborhoods contain only pinned coarse data. Thus the just-proved test applies. Long steps use the version of (47) proved for \(Y\). The estimates in (52) hold because each long-distance prefactor is bounded by \(b^C\), while \(R\gamma_m\) there grows as \(H^{2-o(1)}\). The number of **sites** per ball, independent of tag alphabet sizes, gives the counting bound. The estimate (51) holds verbatim with \(Y\) and minimum size one since \(D_1\gg R\). The exceptional paths force a set of at least \(c s/D_1\) sites with tree length bounded by \(C D_1\) times its size, adjusting \(s\ge8R\) to \(s\ge 40R\) for the new stopping distance. Averaging over the pins and \(Y\), (81) pays for these sets because \(\log D_1=O(\log b)=o(H^{1/3})\). Thus their probability is bounded by \(C\,{\rm Vol}\,\exp(-c s/D_1)\). The other paths give \(C\,{\rm Vol}\,\exp(-s/(4R))\). Both bounds are of the form on the right of (74), with \(D_1\) polynomial in \(b\) and small \(s\) absorbed by increasing \(C\).

As for (46), first project the paired law to the first copy on both sets and then compare with the first copy on one set and the second on the other. Exchange symmetry at fixed \(Y\) gives the variation bound. Integrating out \(Y\) now yields the difference from independence **conditional on \(V'_{\mathcal H}\)**, and we have estimated the mean of that difference. To return from the forest gauge, the original tree variables used for the two sets are independent of all reduced variables and of one another at separation greater than \(4l\). Tree entries themselves were deterministic in the reduced field. The inverse transformations on the two arrays are separate local kernels, hence contract TV. The small separations are already allowed for. This proves (74). \(\square\)

### A summable reverse comparison all the way to Wilson

**PROVED.** Write \(\delta_h(a)\) for the shift discrepancy of the level-\(h\) observations with half-thickness \(aP\) in physical units, including outgoing time links. In particular the target uses \(a=1/16\). For one step and \(0<a<a+w\le1/8\), (74) implies
\[
       \delta_h(a)\ \le\ \delta_{h-1}(a+w)
             + C (P d_h)^4 \exp(-b_h^{-C} w P d_h).               \tag{83}
\]
Indeed use \(A\) the first fine slab, \(D\) the other fine slab and \(\mathcal H\) the first enlarged coarse slab. The distance to its exterior and to the other fine slab is at least \(w P d_h-O(1)\), using embedded base points. Project (74) and redraw the fine slab from its conditional law given just its own enlarged coarse slab. The mean TV bound controls the change of the joint law including both coarse slabs and both fine ones. Apply the same argument for the other slab and use commuting redraws and contraction as in (28). The two redraw kernels intertwine the shifts by simultaneous translation invariance of the joint step. Comparing also the shifted experiments and absorbing fixed constants gives (83).

For all sufficiently late \(m\) put
\[
 w_h=d_h^{-1/2},\qquad \zeta_m=\sum_{h>m} w_h .
\]
The sum converges and tends to zero as \(m\to\infty\). For \(0<a<a+\zeta_m\le1/8\), uniformly in \(P,N\ge m\) in the sense of the original schedule, iteration yields
\[
 \boxed{\displaystyle \delta_N(a)
        \le \delta_m(a+\zeta_m)+C\exp(-cP d_{m+1}^{1/3}).}         \tag{84}
\]
In fact \(b_h=\bar\beta+g_G\log d_h\), so \(b_h^{-C}\sqrt{d_h}\) eventually dominates \(d_h^{1/3}\) with room to absorb the prefactor. The remaining sum of exponentials is bounded as displayed by \(d_{h+1}\ge3d_h\). At the last step enlarge to \(a+\zeta_m\) by projection monotonicity. More generally, at any such fixed \(m\), one can replace all \(w_h\) by a common positive multiple of them to make the thickness loss arbitrarily small, with a correspondingly smaller positive exponential rate and a constant depending on that choice. For this last statement absorb the finitely many early-step prefactors using half their positive rates for large \(P\).

Here \(\delta_N\) uses the actual top Wilson law with **no noises at all**. In the forward direction (1) gives
\[
                  \delta_m(a)\le
             \delta_N\big(a+(R_m+2/d_N)/P\big)                   \tag{85}
\]
for large \(P\) by including the enlarged read cones in the top slabs. Equations (84)–(85) show in particular that an affirmative answer at a sufficiently late fixed level forces exponential forgetting for the unblocked Wilson slabs of **any strictly smaller positive fractional thickness**. Conversely a Wilson upper bound with any strictly larger fractional thickness suffices. These comparisons preserve the order of limits. They do not remove a positive physical gap between the observations, and the conditional mass in (77) comes from observing the coarse data throughout a neighborhood. Dropping those observations inside the gap removes the term used to obtain (76)–(77).


### A cutoff-uniform area bound on information and thermal purity

**PROVED under the same hypotheses.** On the fine Wilson torus let \(X,X'\) be the spatial link slices at times zero and half-period. Using natural logarithms for mutual information, at all sufficiently large permitted \(P\), uniformly in \(N\) beyond a fixed late level,
\[
  -\log\frac{Z_\beta(2n,n,n,n)}{Z_\beta(n,n,n,n)^2}
                 \ \le\ 2 I(X;X')\ \le\ C P^3,\qquad n=P d_N.     \tag{86}
\]
Here \(C\) may depend on the chosen fixed level and history. This estimate controls growth with the ultraviolet cutoff. It does not make the left-hand side small as \(P\) grows.

**Proof.** We give the refinement of (74) needed to avoid a volume loss for each revealed bond. Use a single source site \(e\) in the forest variables (all nonforest bonds based there), and allow any additional prior pins of those fine site variables off the source and target, as well as the coarse pins of (74). Work with two copies conditional on all these pins and then average over them. Bound (81) still holds in this experiment because each full marginal is unchanged. The verification of the local test explicitly allowed common interior pins, and the deterministic comparison held for arbitrary feasible common histories. A common pin of just the fine variables at a site leaves its other coordinates available in that site variable. For a branch starting at \(e\), the counting argument for an exceptional path now also gives
\[
                  \ell(X_{\rm mark}\cup\{e\})\le C D_1 |X_{\rm mark}|
\]
for the witness set of its marks. Use the same route from the source, including its starting point. The anchored version of (27) thus removes \({\rm Vol}\) entirely. The averaged one-site conditional TV dependence on the far variables is at most \(C e^{-b^{-C}s}\), where \(s\) is measured from \(e\). The target may be any projection of far fine site variables and coarse outputs on the unpinned side.

For these one-site **fine** variables the conditional densities with or without the target have upper and lower bounds \(e^{\pm b^C}\) against their product Haar. Here the tags are marginalized and the auxiliary mark set is no longer fixed. Indeed the original fine density has the single-bond log-ratio bound used for (19). The extra factor, even with all coarse outputs given, is the step density. When some fine links at the site change, only \(H^{o(1)}\) frame tags can have changed laws and only \(H^{o(1)}\) coarse bonds read any of these frames or the changed links. Bound the translated noise densities at all such bonds between \(e^{-C b}\) and \(e^{C b}\) by the price bound. Sum out their predictor tags and the affected frame tags by normalization. What remains is identical for the two choices, giving the claimed log-ratio bound. Integrating out other variables, and normalizing, preserves these uniform conditional bounds. Marginalizing the tags before this argument is necessary because a particular tag can have zero weight.

For two probability densities \(p,q\) in this range the relative entropy of \(p\) to \(q\) is bounded by \(4 b^C d_{\rm TV}(p,q)\). Add the nonnegative reverse relative entropy and integrate \((p-q)\log(p/q)\). Consequently the conditional mutual information of the one-site variables and the distant target given the previous pins is at most \(C b^C e^{-b^{-C}s}\), by the TV conclusion just proved. This uses the identity equating the mean conditional TV from independence to the mean TV between the two one-site conditional laws, with and without the target.

Apply this to slab arrays \(A,D\) separated by at least a quarter period. Take \(\mathcal H_A,\mathcal H_D\) to be respective coarse enlargements by a width \(w\) in **physical** units, with \(wd\gg l\) and \(w\le P/16\). For clarity write \(V_A,V_D\) here for these two arrays of \(V'\). The information chain rule and monotonicity give
\[
 I(U_A;U_D)\le I(V_A;V_D)+I(U_A;U_D,V_D\mid V_A)
                                      +I(V_A;U_D\mid V_D).        \tag{87}
\]
Indeed the right side is \(I((U_A,V_A);(U_D,V_D))\) after expanding in the indicated order. The last two terms sum to at most
\[
                  C b^C (|A|+|D|)\,\exp(-b^{-C}wd).
\]
To see this, enlarge the fine arrays to full nonforest site groups at their bases and use the independent forest gauges to generate the original arrays. Gauges used for the distant groups are disjoint. For the first conditional term reveal the fine site groups of \(A\) successively, retaining all previous ones as common pins. Apply the one-site bound with \(\mathcal H_A\), the target containing the far reduced groups and \(V_D\), and separation at least \(wd-O(1)\). For the second term reverse the roles. The information chain rule here follows by factoring the conditional densities and adding their log ratios. Monotonicity under projection follows from the same rule and nonnegativity of conditional relative entropy.

Starting from the two central slices iterate (87) down to a fixed late level \(m\) using widths \(w_h=d_h^{-1/2}\) in physical units. At level \(h\) the half-width already accumulated is \(\sum_{k>h}w_k\le C\), the two arrays remain separated by at least a quarter period for large \(P\), and their sizes sum to at most \(C P^3 d_h^4\). As in (84), the errors therefore sum to \(O(P^3)\). At the terminal fixed level the information is at most a constant depending on \(m\) times the number of observed bonds, by the final noise density bounds from (10), or the one-bond bare ratio at \(N=m\). This proves the second inequality of (86).

For the first, put \(K=T^{n/2}\) at the top. The joint density is \(K(x,y)^2/Z(n)\) and the one-slice density is \(p(x)=T^n(x,x)/Z(n)\). The integral of the geometric mean of the joint and the product density equals
\[
        \langle\sqrt p,K\sqrt p\rangle/\sqrt{Z(n)}
                 \le\lambda_0^{n/2}/\sqrt{Z(n)} .
\]
By Jensen applied under the joint law, the mutual information is at least minus twice the log of this integral. Hence \(I(X;X')\ge\log(Z(n)/\lambda_0^n)\). Use \(Z(2n)\ge\lambda_0^{2n}\) to conclude (86). \(\square\)


## One averaged test on a single blocked cube

**PROVED implication under the represented \(SU(2)\) hypotheses with S.** For the literal \(P\)-independent top choice \(\beta=b_N\), the following suffices. Fix one sufficiently late \(m\) and **one** permitted physical period \(P_0\). Test the law of \(U_m\) at \(P_0\), at a fixed accuracy independent of the cutoff. This test uses only probabilities in the bounded observed field, without prescribing arbitrary atypical pins. It requires a small dependence estimate which I have not proved. The implication is obtained by (74) and a local resampling argument comparing partition functions. There is no need for a represented density on a rectangular or doubled auxiliary torus.

The same implication works for \(P\)-dependent top parameters if for each target \(P,N\) one has the indicated reference test and step hypotheses on a reference cube of **bounded** physical period at the **same** top parameter. Having them just at the possibly different parameter of another scheduled period would not justify the comparison. The argument using (62) is available without this reference-history proviso because it tests the top Wilson integrals directly.

### A resampling lemma for partition functions

**PROVED.** Consider a family of variables on a torus of physical period \(P_0\) with product reference measure, with local positive unnormalized weight \(W\), a product of factors centered at points of the torus. The variables and factors may occur at many different lattice levels. The same local factors copied periodically to the torus of period \(2P_0\) give a weight \(\widetilde W\). Call the normalizing integrals \(Z,\widetilde Z\). Let a trial sampler with law \(\nu\) have the following properties.

1. It uses independent random inputs attached to torus points and can be copied periodically to the doubled torus with independent inputs there. Its positive normalized density \(v\) and the lifted normalized density \(\widetilde v\) factor by the same local rules.
2. After generating the fields, each summand of \(\log(W/v)\), using the individual log factors with their signs, depends only on inputs within max-distance \(P_0/20\) of its center, and the corresponding formula on the double uses just the lifted neighborhood. The factors need not have bounded oscillations uniformly in the number of levels.

Define \(c=2^4\), \(J= (2\cdot 8)^4\), \(K=c+2J+2\), \(\xi=1/(200K)\) and \(\epsilon_0=\xi^2/4\). Then
\[
                   d_{\rm TV}(\nu,W/Z)\le\epsilon_0
       \quad\Longrightarrow\quad
                   c\log Z-\log\widetilde Z\le1/40.                \tag{88}
\]

Indeed on the base, for the random sum \(F=\log(W/v)\) computed from independent inputs,
\[
                       \Pr(|F-\log Z|>\xi)\le\xi .
\]
The expectation under the trial of \(|W/(Zv)-1|\) is at most \(2\epsilon_0\), and a log deviation greater than \(\xi\) costs at least \(1-e^{-\xi}\ge\xi/2\). On the double begin with all sheets using the same base inputs. The lifted sum \(\widetilde F\) then equals \(cF\) exactly. Partition the double into \(J\) half-open cubes of side \(P_0/8\), and resample the inputs in these cubes one at a time, each time using independent fresh inputs. At the end they are all independent. At any intermediate step, inputs at distinct **base** locations or distinct base labels are still independent. The change in \(\widetilde F\) at one update reads only that cube enlarged by \(2P_0/20\) on each side. This region projects injectively to the base. Its old and new inputs jointly have the same law there as in an ordinary resampling of the projected cube on the base, since exactly the entries in the cube are refreshed. The lifted change is exactly the base change in these local formulas, including across the periodic seams. Thus each change exceeds \(2\xi\) in modulus with probability at most \(2\xi\) by the base estimate. This argument does not require independence of the changes.

Except on a set of probability at most \((1+2J)\xi\), the final sum is at least \(c\log Z-(c+2J)\xi\). Integrate its exponential in the final independent inputs. By normalization of the lifted sampler, that integral is \(\widetilde Z\). Hence the defect is at most
\((c+2J)\xi-\log(1-(1+2J)\xi)\le3K\xi<1/40\), using \(-\log(1-x)\le2x\) for \(0\le x\le1/2\). This proves (88). In particular the estimate spends a fixed number of resampling errors even as the total number of fine links goes to infinity.

### The test and its lift

**PROPOSED, UNPROVED INPUT.** On the \(P_0\)-cube at level \(m\), divide each axis cyclically into a fixed even number \(J_0\) of consecutive intervals, their lengths differing by at most one. Use the resulting boxes of bond bases. Color by the vector of interval parities in the four axes, with any fixed order of the \(2^4\) colors. Choose \(J_0\) sufficiently large as specified below, independently of \(P_0,N\), and \(m\) late enough that the minimum interval length \(r_0=\lfloor P_0d_m/J_0\rfloor\) is large. For each box \(C\) let \(C^+\) be its base neighborhood of radius \(\lfloor r_0/3\rfloor\). Define the following probability law \(\nu_m\), using the actual level-\(m\) law \(\mu_m\) as a source of conditional distributions. In color order fill the boxes of each color independently, drawing each box from its conditional distribution under \(\mu_m\) given just the already filled bases of earlier colors in \(C^+\). Require
\[
                     d_{\rm TV}(\nu_m,\mu_m)\le\epsilon_0/2 .       \tag{89}
\]
The input is for all sufficiently large \(N\) at the fixed \(P_0,m\). For example it suffices that the sum, over boxes in any order refining the colors, of the mean TV difference between conditioning on the whole preceding list and conditioning on the indicated nearby part be at most \(\epsilon_0/2\), with the average under \(\mu_m\). This last sufficiency follows by telescoping the two sequential products, using true prefixes and trial suffixes and integrating out the latter. Excluding far **conditional** dependence in this averaged sense is a real hypothesis.

**PROVED.** At sufficiently late fixed \(m\) the test (89) implies (54) with \(L=P_0d_N\), hence the desired estimate under the parameter matching just specified.

The true joint law on levels \(m,\ldots,N\) is sampled by taking the actual \(m\)-law and then the exact reverse step conditionals. This follows from the product of forward kernels and ordinary conditioning. Its density before normalization is
\[
     W_{\rm top}(U_N)\prod_{h=m+1}^N Q_h(U_{h-1}\mid U_h),           \tag{90}
\]
where the first factor is bare Wilson and \(Q_h\) is the normalized full patch density. The normalizer is the top Wilson integral. On the double use exactly the same local kernels with the parameters of this base cube. Their normalization uses just patchwise branch properties, valid on the cover. Thus the doubled normalizer is the desired Wilson integral at \(2L\). For the locality of the log factors we can include the step tags in (90) only if their possible zeros are dealt with. Instead the following construction keeps the positive full kernels and avoids treating their log as a short-range function without proof.


Specifically, adjoin to the prior at step \(h\) independent \([0,1]\)-uniform variables \(s_h\) for the frame and predictor tags. Use inverse cumulative probabilities in fixed orders to choose the tags, applying the rule to the forest-gauged \(U_h^\#\), and keep \(s_h\) among the variables of the joint law. Resolve interval endpoints by a fixed measurable convention. Replace \(Q_h\) in the augmented density by the product of strictly positive bond noises with those predictors. Integration over \(s_h\) recovers exactly \(Q_h\) by gauge equivariance with root gauges fixed. This holds on the double as well, by locality and the equivariance in the base patches, or by using this forest version on the double as the definition of a normalized step there. All factors of the augmented weight are local with read radius \(H_h^{o(1)}/d_h\) or one fine step at the top. In particular there is **no** assertion that taking the logarithm after a sum over interacting frame tags preserves locality.

The proof of (74) applies with the uniforms \(s_h\) in the site variables in place of the discrete tags. Indeed the enlarged weight still has the same product of local likelihood factors, now positive, and the same union-mark probabilities. On a good ball the minimizing branches make the predictors independent of the uniforms, giving product uniforms as before. All oscillation and comparison bounds are unchanged. In this version (74) holds also for reduced site variables including these uniforms, conditioned on arbitrary additional earlier reduced site groups, and then **averaged over those pins**. This is exactly the pinned comparison in the proof of (86), now for a set of sources by revealing one source site after another or using (46)'s array argument. The original tree values are again separate independent Haar coordinates. All \(s_h\) here are part of the field sampled by the trial, distinct from the independent inputs used to **generate** the trial.

For each reverse step use fine-site boxes with axis lengths between \(r_h=\lfloor\sqrt{P_0d_h}\rfloor\) and \(2r_h\). This can be done with an even number of intervals on each axis, since the number of possible intervals is large and an even number can be chosen between the bounds for the count. Use the same parity coloring, and a buffer of \(\lfloor r_h/3\rfloor\) fine steps. Given level \(h-1\), generate the reduced site variables at \(h\), including uniforms, according to their actual conditional distributions for each box given only
* the coarse observations whose embedded bases lie in the buffered box, and
* the previously filled sites of earlier colors in the buffered box.

Use independent draws per box at a color. Distinct same-color boxes are at least \(r_h\) apart in some direction. Draw the separate independent tree values and recover the original links by inverse forest gauge. This defines a normalized trial step. In the true sequential law one would condition also on the far coarse observations and all far previously filled sites, including earlier boxes of the same color. In the pinned version of (74) they are at separation at least \(r_h/3-O(1)\) from the box being generated, and all the near coarse observations are given. Taking the expected difference of these conditionals under the true prefix gives an error at most
\[
                 C(P_0d_h)^4 e^{-b_h^{-C} r_h}
\]
per box, adjusting the power of \(b_h\) to absorb fixed factors in the exponent. This is the mean conditional TV identity as in (86). The true reverse law needs no still coarser information given the preceding whole level, including when the previous step's auxiliary uniforms have been sampled. Thus telescoping products from the base upward, with true prefixes and trial suffixes, costs in total at most
\[
             \epsilon_0/2+\sum_{h>m} C(P_0 d_h)^8
                                      e^{-b_h^{-C} r_h}\le\epsilon_0
\]
for sufficiently late \(m\), uniformly in \(P_0\ge4\). Indeed the powers of \(b_h\) are at most polylogarithmic in \(P_0d_h\), and \(d_h\) grows at least geometrically.

It remains to check the mapping and density localities in (88). The sampler density is the product of its sequential conditional densities in the indicated variables. The forest gauge change between reduced links with separate tree values and the full links preserves product Haar in either direction, by the conditional translation argument for (58). Thus when expressing the density in full link coordinates one uses only additional reads inside single cells. At every finite cutoff all required conditional densities have positive bounded versions: the joint law of any step against product Haar and uniforms has fixed finite positive upper and lower bounds by the fine law and the price bounds. Use ratios of integrals to define the versions, also for the marginal at the test level. Measurable generation in each box with fresh inputs is possible, for example by rejection sampling with the finite envelope, independent product proposals and uniforms. The zero-probability failure of an infinite sequence can be assigned a fixed output. Attach each input sequence at the box anchor. The doubled sampler copies each conditional table **as a function of its stated neighborhood**, using the period-\(P_0\) coefficients. It need not be a true reverse kernel for the doubled torus. The order and independent generation ensure normalization there.

For explicit size control use \(J_0\) any even integer so large that \(10^3/J_0<1/100\). Each base color adds at most \(4P_0/J_0\) to an input radius, by the box diameters, collar and one rounding step for late \(m\). At step \(h>m\) each color adds at most \(4r_h/d_h\), with the extra cell and patch radii for transforms and weight factors bounded by \(r_h/d_h\) apiece at late levels. There are \(2^4\) colors per step. The input radius for each local log summand, including its own reads and the propagation down to the base sampler inputs, is therefore bounded by
\[
        10^3\left(P_0/J_0+\sum_{h>m} \sqrt{P_0/d_h}\right)
                         < P_0/20
\]
for sufficiently late \(m\). Indeed in a single step moving from the anchor of a factor through the at most \(2^4\) ordered draws and the forest and patch reads costs at most \(10^3\) times the indicated step scale, also for a log factor reading both endpoints of a forward step. The geometric sum divided by \(P_0\) tends uniformly to zero. The periodic rules and neighborhoods lift without collision. We have proved both requirements of (88) for the augmented joint experiment. Its normalizers are exactly the two Wilson integrals at \(P_0d_N\) and \(2P_0d_N\). Applying (88), (54) and (1) finishes the implication. \(\square\)

**ARGUED, significance of (89).** In this route the input can be sought on the original observed field at a single physical period. No partition-function subtraction at a diverging lattice size or worst-case pinning estimate is used in that input. The test is stronger than the desired conclusion in that this sampler has independent distant outputs wherever their input sets are disjoint. The sum of errors in reconstructing the finer levels has been controlled separately. Showing that the conditional box draws at the starting mesh have small aggregate error remains an infrared problem.


## A bound on the pressure error without the unproved test

**PROVED for the represented \(SU(2)\) hypotheses with S.** The resampling argument can be used unconditionally if one pays for a collar of coarse variables. Let \(f_\beta(\boldsymbol r)=(\prod_i r_i)^{-1}\log Z_\beta(\boldsymbol r)\) as before, and \(f_{\beta,\infty}=\inf_{\boldsymbol r} f_\beta(\boldsymbol r)\) over rectangles of integer lengths at least four. At each \(P,N\) use the **actual** top parameter for both quantities. Put \(n=P d_N\). Then, for all \(P\) in the schedule and all sufficiently large \(N\),
\[
  0\le A_\beta(n):=n^4\big(f_\beta(n\mathbf1)-f_{\beta,\infty}\big)
                    \ \le\ C P^3\log(2P).                        \tag{91}
\]
In particular \(\Delta_\beta(n)\le 2^4 C P^3\log(2P)\). This is a uniform bound on the finite-size error in the **full** logarithmic partition function with the bulk term subtracted. It controls a possible divergence in the cutoff. It is much too large as a function of \(P\) to give (54). There is no matching of parameters across scheduled periods in (91).

### Holding the collar fixed

**PROVED.** Use the augmented density (90) with uniforms, and fix one sufficiently late \(m\), independently of \(P,N\), with \(N>m\). Use all the reverse samplers in the proof of (89)'s implication, with larger or smaller boxes as follows. For \(h>m\) take
\[
 r_h=\left\lceil b_h^{C_0}\big(\sqrt{d_h}+\log(2P)\big)\right\rceil
\]
as the minimum side in fine steps, with maximum \(2r_h\). Choose \(C_0\) a fixed sufficiently large constant. As there, the box counts, buffers, and radius bounds are valid since \(r_h/(P d_h)\to0\) uniformly in \(P\). For every prescribed positive constant \(\varepsilon_1\) we can make the sum of the reverse conditional errors less than \(\varepsilon_1\), uniformly in \(P,N\), by starting sufficiently late. Indeed in the error sum after (90) one now has \(b_h^{-C}r_h\) larger than \(12\log(2P)+\sqrt{d_h}\) by taking \(C_0>C\) and \(m\) large. This dominates the box and site counts and leaves a summable tail. Use the **exact** marginal at \(m\) in this comparison.

Treat level \(m\) momentarily as given. For every local log factor of the weight and of the reverse sampler densities, the radius of dependence on the level-\(m\) entries and independent reverse inputs together can be bounded by
\[
         \rho=10^3 \sum_{h>m} r_h/d_h
                  \ \le\ C_m\log(2P),\qquad \rho<P/100 .
\]
This follows by the same color and patch count as in (90), using \(b_h=O(1+\log d_h)\). The last inequality holds uniformly in \(P\) for late enough \(m\), since both series obtained by separating \(\sqrt{d_h}\) and \(\log(2P)\) have tails tending to zero.

Use half-open cells in a lift to the covering space. In the period cell \([0,P)^4\) let \(V\) contain all level-\(m\) bonds with base within \(4\rho\) of any face, and \(X\) all other bonds at that level. Thus
\[
                  |V|\le C_m P^3(1+\rho)
                              \le C'_m P^3\log(2P)
\]
where the size counts bonds. The level-\(m\) marginal has a strictly positive density and the marginal density \(p(V)\) obeys \(\log p(V)\ge-C_m|V|\) by the last noises in the forward direction.

Fix \(V=v_0\) for the moment. On the other variables use the exact conditional sampler for \(X\) given \(v_0\), followed by the local trial reverse steps. Denote its normalized density by \(v\). On average over \(v_0\) the TV distance from the true augmented conditional law is at most \(\varepsilon_1\), since the two joint laws use the same level-\(m\) marginal. Fix a \(v_0\) with conditional TV at most \(2\varepsilon_1\). The unnormalized density \(W\) with that collar has integral \(Z p(v_0)\), \(Z=Z_\beta(n\mathbf1)\). With
\[
                 F=\log(W/v),\qquad a=\log Z+\log p(v_0)
\]
the trial probability of \(|F-a|>1\) is at most \(C\varepsilon_1\), by the argument of (88). All drawing and conditional density versions can be chosen as in (90). The log of the conditional density for \(X\) itself is now one additional summand on the whole interior. It reads only that interior. Treat the draw of \(X\) as a single independent input with its stated law.


### Lifting to an arbitrary number of cells

**PROVED.** Use a cube of period \(kP\), \(k\ge3\) integral, with \(K=k^4\) period cells. Put the same \(v_0\) on the collars of every cell, use the lifted local weight, and use the lifted trial sampler with one independent interior input per cell and the local reverse rules everywhere. Write \(\widetilde F\) for the log weight minus the log trial density as before. Each summand other than the single-interior density terms has radius at most \(\rho\) in its reverse inputs and its reads of level \(m\). In particular it can read at most **one** interior.

Start with all inputs periodically repeated across the \(K\) cells. Then \(\widetilde F=K F\). Make the following updates with independent fresh inputs.

1. Refresh all interior inputs, with one update per cell. A changed summand touches at most one such update. The change due to a given cell equals the change in \(F\) on the base under a refresh of \(X\), since all reverse inputs are still periodic. The terms reading that interior correspond one to one to the base terms reading \(X\), by the collar width.
2. Subdivide each cell into \(J'=8^4\) half-open cubes of side \(P/8\). In the same order of the \(J'\) positions in every cell, refresh all reverse inputs in the small cubes at a given position, with one update per small cube. No summand touches two updates at the same position. The change for a small cube uses only reverse inputs or level-\(m\) entries within the cube enlarged by \(2\rho\) on each side. These reads project injectively to the base for the reverse inputs. The enlargement meets at most one interior, by the two collars of width \(4\rho\) between interiors. Even at corners this holds in each coordinate separately. Thus, averaging also over the initial inputs, the change has the law of a change in \(F\) under an ordinary base refresh. Indeed distinct projected reverse labels used in the change are independent with their prescribed laws, and if an interior array is used it is a single independent draw from the conditional table at \(v_0\). The single-interior density terms do not change here.

Call a change bad if its absolute value exceeds two. Each bad probability is at most \(2C\varepsilon_1\) by the base estimate. To control **arbitrarily many cells**, condition on all initial inputs. For any one of the \(1+J'\) types of updates, conditional bad probabilities are identical across period cells, by translation of the rules and simultaneous order within that type. Each update then uses only independent fresh inputs attached to cells within max-distance one in the cell lattice. Hence its bad event is independent of the whole family of events outside max-distance two. The number of other events within distance two is bounded by an absolute constant \(D\), for example \(5^4(1+J')\). Fix \(x=1/(2(D+1))\), \(p=x(1-x)^D>0\). By Markov's inequality and a union bound over **types**, choosing \(\varepsilon_1\) sufficiently small absolutely, there is a choice of initial inputs with \(F\ge a-1\) and every conditional bad probability at most \(p\).

With these deterministic initial inputs the probability that no update is bad is at least \((1-x)^{(1+J')K}\). Here is the elementary local lemma argument. Induct on the size of a set of other events conditioned absent. For a given event, conditioning just on the absence of non-neighbors leaves its probability at most \(p\). The conditional probability of also avoiding the at most \(D\) neighbors is at least \((1-x)^D\) by adding them one at a time and using the induction hypothesis. With no neighbors there is no extra conditioning to do. Division thus gives probability at most \(x\) for the event under the full conditioning, starting with the unconditional bound. Multiplication of the successive complementary probabilities proves the assertion and justifies positive denominators.

The final inputs are independent with precisely the lifted trial laws. On the event of no bad update,
\[
                  \widetilde F\ge K(a-1)-2(1+J')K .
\]
Integrating its exponential gives the frozen-collar integral at least \(\exp[K(a-C)]\) for an absolute \(C\). Finally unfreeze the collars. In the augmented weight the level-\(m\) links occur only as outputs in the noises of the \(m+1\) step. Changing arbitrary collar entries costs a factor of at most \(\exp(C_m K |V|)\) in either direction, pointwise, by the price bound. Integrating over those entries with probability Haar yields
\[
          \log Z_\beta(kn\mathbf1)\ge
            K\big(\log Z_\beta(n\mathbf1)-C_m(1+|V|)\big).
\]
All forward kernels on the cover are normalized, as in (90). Taking \(k\to\infty\) proves (91), because coordinatewise pressure monotonicity gives \(f_\beta(kn\mathbf1)\downarrow f_{\beta,\infty}\), finite by bounded prices. \(\square\)


### Local comparison to any larger periodic geometry

**PROVED.** A useful consequence holds without any representation assumption on the other geometry. Let \(\boldsymbol r\ge n\mathbf 1\) have even integer lengths. Use Wilson at the same \(\beta\). Suppose \(0\le H_0\le1\) reads only links with both endpoints in a box of side lengths \(n/2\) in lattice steps (including endpoints). Use that same observation on both tori, with the same orientation and relative coordinates. Then
\[
 \boxed{\displaystyle
       \mathbb E_{\boldsymbol r} H_0
        \ \le\ e^{A_\beta(n)}(\mathbb E_{n\mathbf1}H_0)^{1/16}.}   \tag{92}
\]
The estimate itself uses only Wilson transfer. Together with (91) it gives a uniform absolute-continuity bound at fixed physical size, independent of all the larger lengths and of the cutoff. Bounded conditional probabilities of observations whose block cones fit in the box are eligible functions \(H_0\).

Here is a derivation allowing incommensurate larger lengths. Put \(w=n/2\), and in each direction let \(K_i\) be the largest power of two with \(K_i w\le r_i\). Thus \(K_i\ge2\) and \(K_i\ge r_i/n\). Reflect across the end of the occupied interval in that axis and append the reflected product. As long as the occupied length is at most \(r_i/2\), reflection positivity and Cauchy–Schwarz against the constant one show that the new expectation is at least the square of the old. Indeed condition on the spatial links at the two cuts in that direction, as for (8). Repeat to get \(K_i\) contiguous copies alternating in orientation. Doing this in all axes gives a product whose expectation is at least \((\mathbb E_{\boldsymbol r} H_0)^{\prod_i K_i}\).

Now compress one axis \(i\) at a time to length \(n\). In the current geometry \(\boldsymbol y\) the uncompressed \(i\) length is \(r_i\). Let \(D\) be the length-\(w\) path kernel with the first interval's product inserted, including all as yet uncompressed transverse reflections. Reflected intervals give \(D^*\), by reversing the paths. Products of boundary-slice functions are included by multiplication at the common endpoints. The current expectation has numerator
\[
  \operatorname{Tr}\!\left((DD^*)^{K_i/2}T^{r_i-K_i w}\right)
         \ \le\ (\operatorname{Tr}DD^*)^{K_i/2}\lambda_0^{r_i-K_i w},
\]
by positivity and the trace power bound. Here \(T,\lambda_0\) refer to this direction and transverse geometry. On the compressed geometry \(\boldsymbol y'\), \(\operatorname{Tr}DD^*\) is \(Z_\beta(\boldsymbol y')\) times the expectation with the first two intervals. Dropping the reflected interval only increases this expectation, since the factors are in \([0,1]\). Also \(\lambda_0^n\le Z_\beta(\boldsymbol y')\). Thus compression costs at most
\[
        \exp\{V(\boldsymbol y)(f_\beta(\boldsymbol y')-
                                     f_\beta(\boldsymbol y))\}
\]
times the new one-interval expectation to the power \(K_i/2\). Here \(V\) denotes volume in lattice sites. The orientation of the retained interval is unchanged.

In composing these estimates, each volume is multiplied by the preceding powers \(K_j/2\), giving at most \(V(\boldsymbol r)\), since \(K_j/2\le r_j/n\). The pressure increments are nonnegative and telescope to at most \(f_\beta(n\mathbf1)-f_{\beta,\infty}\). Take the \((\prod_i K_i)\)-th root and use \(V(\boldsymbol r)/\prod_i K_i\le n^4\). This proves (92), including the exponent \(1/16\). \(\square\)


## A finite ordinary two-slab test, with no pins

**PROVED implication under S.** I next give a route that uses ordinary unconditioned probabilities on a finite list of **fixed-mesh** cubes. It suffices to have small TV dependence of two thin parallel slabs on average in each of finitely many ranges of side lengths, at an **absolute fixed accuracy**. Here dependence means TV from the product of the two marginals. No test of a sampler is needed. This sufficient condition charges spatially invariant shared information too.

First use the literal \(P\)-independent top parameter \(b_N\), or more generally any one choice \(\beta_N\) with a represented reference history on a **single** fixed permitted cube of physical side \(P_0\) at that same parameter. Use the reference step parameters at this cutoff on all auxiliary cubes in the test. They are defined by the same local rules, with the forest version of (90) permissible, and will only be needed down to \(m\). There is no assumption of a represented density on the test cubes. The same construction works separately at each target parameter with uniform reference hypotheses, as specified after the proof.

Choose a finite \(B_0\ge1\) bounding \(16 A_{\beta_N}(P_0d_N)\) for all sufficiently large \(N\), possible by (91). Fix a positive integer \(J_1\) with
\[
                           2^{-J_1} B_0<1/80 .
\]
Take \(m\) sufficiently late, fixed independently of \(N\). In each of the \(J_1\) ranges
\[
  R=2^jP_0,\qquad j=1,\ldots,J_1,\qquad
  s=4k/d_m\in[R,2R),\quad k\in\mathbb Z,                          \tag{93}
\]
use the auxiliary cube of physical side \(s\), with \(s d_N\) fine steps. Observe the two level-\(m\) slabs about zero and \(s/2\) of half-width \(s/16\), by the same base-point rule as in the question. All sides from \(m\) through \(N\) are divisible by four. Write \(b_{\rm ind}(s,m,N)\) for the TV of their joint law from the product of its marginals. Use the arithmetic mean over the \(K_R=R d_m/4\) samples of one range.

**GUESSED input, unproved.** For one such late \(m\), suppose that for each of (93)'s ranges, for all sufficiently large \(N\),
\[
 \boxed{\displaystyle
                 K_R^{-1}\!\!\sum_{k=K_R}^{2K_R-1}
                          b_{\rm ind}(4k/d_m,m,N)\le\eta_0 .}      \tag{94}
\]
Here \(\eta_0>0\) can be chosen **universally**, as below. The required lateness of \(m\) can depend on the fixed reference data, \(J_1,P_0\), and the universal accuracy. Thus the number of observations in the test can be large, but need not grow with the cutoff or the target periods. I have not shown (94).

**PROVED.** Condition (94) implies the target for every fixed observation level. The proof has two parts. One transfers a reverse comparison to geometries where only the Wilson and local blocking definitions are available. The other turns an average of ordinary independence errors into a bound on the total pressure defect. In the second part it is important to control high-entropy tails of the transfer spectrum.

### Reconstructing local fine data on the auxiliary cubes

**PROVED.** In the following local argument it suffices that \(s\) lie in the bounded range from \(P_0\) to \(2^{J_1+1}P_0\) and have compatible side lengths as above. Constants may depend on this range. Put
\[
                     u_h=d_h^{-1/3},\qquad h>m .
\]
Working at step \(h\to h-1\), use the variables \(U_h^\#\) of (74) and the forward uniforms of (90). At a fine site \(i\) let \(X_i\) be its group of nonforest links in this gauge. Condition on the coarse links with bases in any set containing the radius \(5u_h\) neighborhood of \(i\) in physical units, and on any previous groups \(X_j\) away from \(i\). Let \(Z_{\rm near}\) consist of just these pins with bases at distance at most \(2u_h\). Then on the auxiliary torus the conditional law of \(X_i\) given **all** the pins and any additional distant fine groups or coarse observations at distances at least \(5u_h\) differs from a kernel of \(Z_{\rm near}\) alone in mean TV by at most
\[
                            C e^{-c d_h^{1/3}} .                  \tag{95}
\]
The kernel can be taken from the reference cube. Previous groups can be arbitrarily close to the source, with the estimate averaged over their actual values. The statement is only used for possible sets of observations, with repetitions discarded.

To see this, use the augmented law from level \(h-1\) to \(N\), in original link coordinates with the additional uniforms, including all forward steps in between. The joint weight is the product of the Wilson plaquette factors and the positive noise factors of (90). For all sufficiently late \(h\) their physical read diameters are less than \(u_h/10\), including all forest gauge operations, by S. The same is true of the read radii of the reduced groups \(X_j\). Let \(Y\) consist of all original links and all uniforms at all these levels with bases in the closed annulus from \((3/2)u_h\) to \((5/2)u_h\) about \(i\). Given \(Y\), the variables strictly inside and strictly outside the annulus are independent by the product weight. Indeed no factor reads both. The additional pins in \(Z_{\rm near}\) read only the inside and \(Y\), and all the other pins read only the outside and \(Y\) since their bases are at distance \(>2u_h\). Thus
\[
       {\cal L}(X_i\mid Z_{\rm near},Y)
\]
is the very same conditional kernel on both tori. The finite interior weights after fixing \(Y\) agree, and the interior pin functions agree. This also holds for the regular conditional versions almost everywhere since the full laws on the local variables are equivalent to product reference at fixed cutoff. We can take the conditional of the interior law with its given pins. If \(Y\) is added to the conditioning in (95), this kernel is the resulting law.

On the reference cube I claim
\[
 \mathbb E\,d_{\rm TV}\big(
 {\cal L}(X_i\mid Z_{\rm near},Y),
 {\cal L}(X_i\mid Z_{\rm near})\big)
                              \le C e^{-c d_h^{1/3}}.             \tag{96}
\]
Here it is essential to allow information from **all finer levels** in the annulus. First take just the level-\((h-1)\) links and the level-\(h\) links and uniforms in \(Y\), and include all original \(U_h\) outside radius \(u_h\). Use (74) in its version with arbitrary previous reduced pins and uniforms proved for (86) and (90). Indeed every coarse link with base up to \(2u_h\) is given, and all nongiven target entries at this stage are distant. To recover the original \(U_h\) on the far set use reduced groups up to \(O(l_{h-1}/d_h)\) closer and independent forest variables. This gives a bound \(C(P_0d_h)^4 \exp(-c b_h^{-C}u_h d_h)\) on the mean distance from conditional independence. Fixed pins also appearing in \(Y\) can simply be copied.


Next generate the higher levels in reverse order of blocking. Starting from \(a_h=u_h\), put \(a_k=a_{k-1}+d_k^{-1/2}\) for \(k>h\). These radii are all \(<(3/2)u_h\) for late \(h\), by geometric growth. Retain only the higher links and uniforms at distances at least \(a_k\) at each level. In the exact reverse draws for level \(k\), replace the conditional given the entire \(U_{k-1}\) by the conditional given just \(U_{k-1}\) at distances at least \(a_{k-1}\). For these retained outputs the mean TV expense is bounded by
\[
                    C(P_0d_k)^4\exp(-c b_k^{-C}\sqrt{d_k})
\]
by (74) with uniforms, using as source the distant level-\(k\) groups and as target the missing coarse data. The independent forest trees for the original links consume only \(O(l_{k-1})\) steps of this buffer. In the exact law a reverse draw is independent of all earlier, coarser draws given the whole preceding link level. Consequently the replacement bound for the joint law with \(X_i,Z_{\rm near}\) and the other retained data follows by telescoping with exact prefixes and replacement suffixes. More explicitly, conditional on the true whole prefix the retained draw has its exact kernel given \(U_{k-1}\), and after that draw the replacement kernels use only retained data. Integrate out any unretained variables. The costs sum to \(C e^{-c d_h^{1/3}}\) as in (84). In the resulting experiment the whole higher annulus is sampled from the already retained far \(U_h\) by a separate kernel. This cannot increase the earlier dependence from \(X_i\) given \(Z_{\rm near}\). Returning to the exact experiment costs at most twice the replacement error in the conditional dependence, by the triangle inequality and projection onto the retained variables with \(Z_{\rm near}\). The marginal of \(X_i,Z_{\rm near}\) never changed. This proves (96).

The TV integrand in (96) is a function in \([0,1]\) of \(Y,Z_{\rm near}\) with the two **reference** kernels. After averaging over the forward uniforms, its value given the fine Wilson input reads only a box of radius \(3u_h\) for late \(h\), say. Indeed the extra radii are bounded by a constant times \(\sum_{k\ge h} H_k^{o(1)}/d_k=o(u_h)\), including the \(h\to h-1\) generation. This bound follows directly by domination by \(d_k^{-1/2}\) on late levels and geometric summation. The local functions and uniform laws are identical on the two tori. Apply (92) with \(n=P_0 d_N\) and (91) to the integrand. The result on the auxiliary torus is at most \(C e^{-c d_h^{1/3}}\) with adjusted constants. Since the first conditional kernel is common to the two geometries, the independence given the annulus and conditional Jensen now prove (95). This use of (92) concerns **one local error function** at a time. Applying (92) directly to an entire large slab would be unjustified.

In particular the TV dependence of two opposite **raw spatial slices** on a test cube is at most
\[
                         b_{\rm ind}(s,m,N)+o_m(1)                \tag{97}
\]
uniformly in the stated bounded range and \(N\ge m\). To see this, at each step enlarge the two current windows by \(6u_h\) on each side to give the observed coarse windows. Their total accumulated enlargement at level \(m\) is smaller than \(s/16\) for large \(m\). To reconstruct a fine window, reveal its reduced site groups one at a time, conditioned on its own enlarged coarse window and all previous groups there in the fine window. Formula (95) gives mean TV error at most \(2C e^{-c d_h^{1/3}}\) between these conditionals and those also given the opposite fine window's reduced groups and the opposite enlarged coarse window, by comparing both to the same near kernel. This uses the conditional law identity for mean TV, averaging over the actual prefixes. Recover original links with the independent tree variables, disjoint between windows. Telescoping as in (83) gives a product reconstruction of the two windows with total error at most \(C(s d_h)^4 e^{-c d_h^{1/3}}\) at the step. One can first replace one window by its exact draw given its own coarse window alone, then replace the other by contraction, just as for (83). These exact separate conditionals preserve each marginal. The product of the two true coarse marginals therefore maps to the product of the two true fine marginals. Sum the errors over \(h>m\), using the fixed upper bound for \(s\) and geometric growth, then project the enlarged coarse observations from the two test slabs. This proves (97).


### From average dependence to a small defect

**PROVED.** In any transfer direction on an even box side \(r\), denote the probabilities \(\lambda_j^r/Z\) by \(w_j\), and put \(\alpha=1-w_0\). If \(d\) denotes TV dependence of its two opposite raw spatial slices, their Hellinger integral with the product of their marginals is at least \(1-d\), by pointwise domination of the minimum. As in (86) it is at most \(\sqrt{w_0}\). Consequently
\[
        \alpha\le1-e^{-p_i}\le1-w_0^2\le4d.                       \tag{98}
\]
The first two comparisons use \(\sum w_j^2\le w_0\) and \(\sum w_j^2\ge w_0^2\). They hold on odd sides too, without the last comparison.

Take an octave \([R,2R]\) in (93) and let \(L=R d_N\). As in (55) grow all four sides from \(L\) to \(2L\) one step at a time, using four increments in each round \(r=L,\ldots,2L-1\). For each increment record \(\alpha\) in its direction in the current box \(\boldsymbol y\), whose entries are \(r\) or \(r+1\). Let \(\bar\alpha\) be the arithmetic mean of these \(4L\) numbers. Then
\[
            \bar\alpha \le 4 K_R^{-1}\!\sum_{k=K_R}^{2K_R-1}
                      b_{\rm ind}(4k/d_m,m,N)+o_m(1).             \tag{99}
\]
Here are the interpolation details. All boxes between the two cubes, and their one-direction doubles, have coordinates in \([2 n_0,4L]\) with \(n_0=P_0d_N\). For a varying length \(t\) in one axis with fixed other sides of product \(Q\), use the same transfer to define
\[
      f_\beta(t)=Q^{-1}t^{-1}\log\sum_j\lambda_j^t
\]
also on real lengths in that axis. As a function of \(z=1/t\) this is increasing and convex. Monotonicity follows by power norms as before, and convexity follows by Hölder, or by writing \(z\log\sum_j e^{(\log\lambda_j)/z}\) as the perspective of the convex log-sum-exponential. Explicitly, at \(z=\theta z_1+(1-\theta)z_2\), use Hölder weights \(\theta z_1/z,(1-\theta)z_2/z\) on the two series. When \(n_0\le t\le4L\) the range of values has length at most \(A_{\beta_N}(n_0)/n_0^4\) by monotonicity against the integer cube of side \(n_0\) and the infinite-volume infimum. At \(t\ge2n_0\), convexity and comparison to \(z=1/n_0\) thus bound the slope in \(z\) by \(2 A_{\beta_N}(n_0)/n_0^3\).

Round \(r\) down to the nearest multiple \(s d_N\) of \(4d_N/d_m\), and replace the current box by that cube. The change in each length and its double is \(O(d_N/d_m)\). Applying the slope bound one coordinate at a time shows that \(p_i=2V(f_\beta(\boldsymbol y)-f_\beta(D_i\boldsymbol y))\) changes by \(O(1/d_m)\) uniformly in \(N\). Indeed the change in reciprocal length is \(O((d_N/d_m)n_0^{-2})\), volumes are \(O(n_0^4)\), and their relative changes are \(O(1/d_m)\), with constants depending on the finite range. The original pressure differences are \(O(n_0^{-4})\). Thus the change in \(1-e^{-p_i}\) obeys the same bound. On the rounded cube all four directions have the same \(p_i\) by symmetry. Apply (98) in time and then (97). Each sample accounts for the same number \(4d_N/d_m\) of rounds. This proves (99).

For any one increment, write \(H(w)=-\sum_j w_j\log w_j\) and set \(\phi(t)=t+2t\log(1/t)\) for \(0<t\le1\), \(\phi(0)=0\). Then
\[
 H(w)\le \phi(\alpha)+2\alpha\log\sum_j\sqrt{w_j}
       \le \phi(\alpha)+\alpha\big(16\Delta_{\beta_N}(L/2)
                                              +\Delta_{\beta_N}(L)\big).
                                                                    \tag{100}
\]
For the first inequality split off the largest weight and normalize the remaining probabilities by \(\alpha\) when it is positive. Their entropy is at most twice the log of the sum of their square roots by Jensen's inequality for the logarithm. The binary entropy is at most \(\alpha+\alpha\log(1/\alpha)\). For the second inequality, twice the indicated log equals the current volume times the pressure drop from the box with the active side halved to the current one. This holds also for odd \(r\) by using real powers in that direction. All these pressures are between those for the \(L/2\) and \(2L\) cubes. The volume is at most \((2L)^4\), giving (100).

The entropy estimate for increasing a side by one before (55) bounds the pressure drop by \(H(w)/(V(\boldsymbol y)(r+1))\). Multiply by \((2L)^4\) and sum. Using \(V(\boldsymbol y)\ge L^4\) and concavity of \(\phi\) gives, suppressing the parameter,
\[
        \Delta(L)\le64\left(\phi(\bar\alpha)
                     +\bar\alpha\,(16\Delta(L/2)+\Delta(L))\right).
                                                                    \tag{101}
\]
This is the reason a fixed small **average** of independence errors suffices. Small excited weight alone need not imply small entropy. Here the entropy of any residual spectrum is charged against two consecutive scales, multiplied by its weight.

Choose a universal \(\tau_0>0\) so small that whenever \(0\le x\le\tau_0\),
\[
       64x<1/2,\qquad 128\cdot16x\le1/2,\qquad
                                      128\phi(x)\le1/160.
\]
This is possible by continuity. Take \(\eta_0=\tau_0/8\). Under (94), for sufficiently late \(m\), (99) gives \(\bar\alpha\le\tau_0\). Equation (101) now implies
\[
                        \Delta(L)\le 1/160+\tfrac12\Delta(L/2).
\]
Starting from \(\Delta(n_0)\le B_0\) and iterating over (93), the final defect is less than \(1/80+1/80=1/40\). Its side length lies between \(1024\) and \(2^{J_1}P_0 d_N\) for late cutoffs. Apply (54) and (1). This proves the implication. \(\square\)

**PROVED scope.** If the target parameter depends on the period, the same implication applies when there is a matched reference cube with the above hypotheses uniformly at that parameter, and (94) holds for the required pairs of target periods and cutoffs. For the literal choice \(b_N\), a single reference period works. In particular, in this latter setting failure of the target forces, for every sufficiently late \(m\), a violation of the absolute-accuracy test on some range in this **fixed bounded list**, at arbitrarily large cutoffs. This is a contrapositive of sufficiency. It would be incorrect to infer failure of the half-shift bound from a violation of (94).


## Four rectangular experiments and a surface bound

**PROVED.** There is a still shorter test if one allows rectangular probes. I give precise equivalence with a **sufficient seed**, so that its strength relative to the question is explicit. Use a sequence of top parameters \(\beta_N\) and a reference cube of fixed physical side \(P_0\) at those parameters as for (93). In particular this applies to the literal calendar. Given a multiple of four \(R\ge P_0\), take four rectangular tori, indexed by \(j=0,1,2,3\), of physical sides
\[
               (\underbrace{2R,\ldots,2R}_{j},
                       \underbrace{R,\ldots,R}_{4-j}) .          \tag{102}
\]
Take the first still short axis as time and the two ordinary slabs of half-width \(R/16\) as in (94). Use the local maps with the reference parameters and observe at a common late \(m\). Let \(d_j(R,m,N)\) be their TV from the product of marginals. These are **ordinary independence** tests, with no shift. The following are equivalent.

1. For every sufficiently large \(N\), the Wilson seed (54) holds with some \(L\le M d_N\) for a fixed \(M\).
2. For some fixed \(R\), at arbitrarily late fixed levels \(m\),
\[
                       \max_{0\le j\le3}\limsup_N d_j(R,m,N)
                                                     \le \epsilon_2 .     \tag{103}
\]
Here \(\epsilon_2>0\) is any fixed number small enough that \(15[-4\log(1-2\epsilon_2)]<1/40\) and \(2\epsilon_2<1\). For the sufficient direction from (103) one such level, sufficiently late in terms of \(R,\epsilon_2\) and the reference data, suffices. **Whether (103) holds is unproved.**

**Proof.** The local argument (95) is unchanged for all compatible rectangular tori with every physical side at least \(P_0\). Indeed (92) works with exactly the same bound in these geometries. The reference estimates in (96), the annulus size, and the read radii use only the fixed reference geometry. The dependence of the accumulated error in (97) on the tested size is solely through the volume count and having room for the enlarged windows. For the four fixed tori it is \(o_m(1)\) as there. Thus under (103) the TV from independence for the raw opposite slices on every one of them is at most \(2\epsilon_2\) eventually. By the Hellinger estimate in (98) this implies
\[
                 p_{j+1}\le-4\log(1-2\epsilon_2)
\]
on the \(j\)-th box. In the successive doublings at fixed parameter, the total \(\Delta_{\beta_N}(R d_N)\) is exactly the sum of these four defects with weights \(2^{3-j}\), by telescoping the logarithms. This proves (54).

Conversely (54) gives, by (5)–(7) and (55), exponentially small directional defects at all large physical sizes of bounded aspect ratio. This follows by the pressure interpolation after (7), taking a fixed number of dyadic increments to cover the given ratio. For example the \(j\)-th rectangle with time side shortened to half and all its one-direction doubles fit between cubes of sides \(u\) and \(16u\) for a dyadic seed descendant \(u\le R d_N/2<2u\). In particular in time the excited sum \(s_{n/2}\) with \(n=R d_N\) is at most \(C e^{-cR}\), uniformly for the four geometries and late cutoffs.

To verify the ordinary independence conclusion for thick raw windows, keep the setup of (2) with the relevant transverse lengths, writing \(G_g=\lambda_0^g\,|\psi_0\rangle\langle\psi_0|\) for the ground part, with \(\psi_0>0\) normalized. Replace both gaps \(T^g\) by \(G_g\). The resulting law, normalized by \(\lambda_0^n\), is a product since its two windows have separate ground endpoints. In the unnormalized density integral, replacing one gap at a time costs at most
\[
                  \lambda_0^n \sqrt{s_{2g}(1+s_{2g})}
\]
per gap in \(L^1\). Indeed the difference kernel has Hilbert–Schmidt norm \(\lambda_0^g\sqrt{s_{2g}}\) and the complementary path integrates to either \(T^{n-g}\) or \(G_{n-g}\), with nonnegative kernel and norm at most \(\lambda_0^{n-g}\sqrt{1+s_{2g}}\). This is Cauchy–Schwarz as in (2). Normalization and projection onto each marginal then give at most a constant times \(\sqrt{s_{2g}(1+s_{2g})}\) for TV from the product of the **actual** marginals. Use \(2g\ge n/2\) and (1)'s product-kernel argument. The cone estimate holds uniformly for every \(m\) beyond a fixed level. Hence for a sufficiently large fixed \(R\), (103) holds even on an entire tail of observation levels. This proves the equivalence. \(\square\)

**PROVED, surface bound with a matched fixed reference.** For the same sequence \(\beta_N\), in (91) one can take
\[
                 A_{\beta_N}(R d_N)\le C R^3                     \tag{104}
\]
for every multiple of four \(R\ge P_0\), uniformly in sufficiently large \(N\). The constant can depend on the reference cube. In particular (104) applies for all larger target periods with literal top choice \(b_N\). With only a period-dependent band and a history on each cube at its **own** parameter, (91) is the uniform statement proved above.

To see (104), use (95) on (102), now for arbitrary \(R\), with its size-independent constants. The one-site log-ratio argument of (86) uses only the last noise or the bare action and the bounded local step prices. Thus it applies on these tori without the represented formula. In detail, for marginal \(U_h\) use the last step \(h+1\to h\) with all its tags averaged to get the one-bond log-ratio \(O(b_{h+1})\), or the bare price at the top. The marginal is gauge invariant by the local block choice, so the forest change preserves this argument. For the joint with \(U_{h-1}\) use the step ratio proof of (86), summing out its tags. These give conditional one-site bounds \(e^{\pm b_h^C}\) whether or not the distant variables are pinned. Thus the mean TV estimate from (95) for the two site conditionals in (97) gives a conditional information expense at most \(C b_h^C e^{-c d_h^{1/3}}\), by the symmetrized relative entropy bound used in (86).

Start with the central slices and use the widths \(6u_h\) in the proof of (97). Stop at one sufficiently late **fixed** \(m\), so that the total accumulated width fits even at \(P_0\). At any level \(h\) the two current arrays contain at most \(C R^3 d_h^4\) bonds, since the physical half-width is bounded by a fixed constant and each transverse length is at most \(2R\). The argument of (87) therefore bounds the raw mutual information by \(C_m R^3\) at the last level plus
\[
                   C R^3\sum_{h>m} d_h^4 b_h^C e^{-c d_h^{1/3}}
                                      \le C' R^3.
\]
For clarity, in using original links in this argument the step laws can be defined by the original patch transition at each rectangle. Their equivariance at arbitrary gauges and translation on the whole torus follows by the same local frame and connector transformation as before (75), including the fallback branches. On the frame fallback the selected tree transports transform at the center and the endpoint, the tests use gauge-invariant plaquette and loop prices, and the finite tree weights are unchanged. The fallback predictor uses one of the same connectors with fixed weights (RG/Patch.lean 93–115, 123–179, RG/Block.lean 31–67). Equivalently, for the **one-bond** log-ratio on reduced configurations one only needs the last-noise ratio on original links: integrating over the original trees with the same tree values preserves this ratio. For the disjoint independent trees in (87) one uses gauge invariance. The version with the forest at every step has the same conditional kernel, since its center gauges are identity.

The first inequality in (86) bounds the four directional defects on (102) accordingly, and telescoping their weighted sum gives \(\Delta_{\beta_N}(R d_N)\le C R^3\). Finally
\[
                 A_{\beta_N}(R d_N)
                     =\sum_{j\ge0}16^{-j-1}\Delta_{\beta_N}(2^j R d_N)
                     \le C' R^3
\]
by pressure monotonicity and geometric summation. This proves (104). \(\square\)


## A lower bound extensive in the transverse volume

**PROVED under S with a matched reference cube as for (104).** In one transfer direction take a physical time length \(p\ge P_0\) and spatial periods \(M_1,M_2,M_3\ge P_0\), all multiples of four. Let \(n=p d_N\), \(V_s=M_1M_2M_3\) in **physical** units, and keep \(\beta_N\) throughout. With the spatial geometry understood in \(Z\) and \(\lambda_0\), there are constants \(c,C>0\) independent of these four lengths and of all sufficiently large cutoffs such that
\[
 \boxed{\displaystyle
  c V_s e^{-C p}\ \le\
       \log\frac{Z(n)}{\lambda_0^n}
       \ \le\ 2\log Z(n)-\log Z(2n)
       \ \le\ C V_s .}                                           \tag{105}
\]
In particular the thermal trace per unit spatial volume does not collapse to its ground contribution at any fixed finite period in the cutoff limit, in the logarithmic sense of (105). The upper bounds follow from \(e^{-p_i}\le w_0\) and the proof of (104), which works with the actual product of the transverse lengths in its site count and with \(p\ge P_0\). For the **lower** bound I use a family of separated noisy bits with a short-time reflection signal. The key device is a product of small tests in an orthonormal basis built from conditional means. Directly assuming independent packets would not be justified.

### A signal in the stationary ground-state process

**PROVED.** In the transfer direction use the normalized ground eigenfunction \(\psi_0>0\), with spatial slice density \(\psi_0^2\) and Markov transition
\[
               \frac{T(x,y)\psi_0(y)}{\lambda_0\psi_0(x)}\,dy .
\]
It preserves that density and is reversible by the kernel symmetry. Add the temporal links by their usual conditional law on each step. For any fixed spatial torus and cutoff this is the limit on every bounded time window of the Wilson laws with time length going to infinity. Indeed \(T^r/\lambda_0^r\) converges in Hilbert–Schmidt norm to the ground projection by the simple top and square summability. Insert the bounded window kernel as in (70) and divide the trace by \(Z/\lambda_0^{\text{length}}\to1\). The convergence holds for arbitrary bounded measurable window tests. Apply the prescribed local block maps to this stationary process, with parameters from the reference and embedding aligned along the time axis.

In this process one has the following two estimates at observation level \(m\), as \(m\) increases, uniformly in \(N\ge m\) and the spatial periods. Use \(L\) and \(B_a=\mathcal B(X_a)\) from the proof of (29), with packet definition and parameters from the reference cube. Write \(\mu_0=e^{-D(0)/2}\) and
\[
       c_0=e^{-D(0)}
                  \left(\iint\cosh(D(4)u\cdot v)\,d\sigma(u)d\sigma(v)-1\right)>0 .
\]
For \(\eta_m=d_m^{-1/3}\) and \(\mathcal D\) any collection of other level-\(m\) links at physical distance at least \(4\eta_m\) from the packet center,
\[
 \begin{split}
     \mathbb E\,|\mathbb E[B_0-\mu_0\mid\mathcal D]|&=o_m(1),\\
     \mathbb E[(B_0-\mu_0)(B_{4L}-\mu_0)]&=c_0+o_m(1).            \tag{106}
 \end{split}
\]
We will only use finite collections in the first line.

Here is a transfer of the assertions to this process which avoids assuming any weak-field representation of the ground state. Begin on the reference cube with the observables \(B_0\) and \((B_0-\mu_0)(B_{4L}-\mu_0)\). By (34)–(35) and the cosine integrals, each conditional mean, given all level-\(m\) links at distance at least \(\eta_m\) from the origin, differs in \(L^1\) from its stated constant by \(o_m(1)\). Indeed the sign of a conditional deviation is an allowed remote multiplier in (35), since \(R_*/d_m=o(\eta_m)\), and all color coefficients used in the sphere integrals are bounded. Include also the annulus data \(Y\) from the proof of (96) with \(u_h\) replaced by \(\eta_m\), now just on levels \(m,\ldots,N\) with the uniforms for steps above \(m\). The error remains \(o_m(1)\). To verify this, redraw the higher annular data from the distant \(U_m\) by the reverse comparison in (96) starting at \(a_m=\eta_m\). The entire cost is \(O(e^{-c d_m^{1/3}})\), and any bounded test of the new data is then a bounded test of the distant \(U_m\) after conditional averaging.

In particular the absolute conditional-mean errors **given just the annulus** have expectation \(o_m(1)\). The interior rule given this annulus is common to every larger compatible periodic geometry, by the product density argument of (95). Each error is a bounded function of the annulus with a local read in the top field after averaging the forward inputs. Apply (92) with reference side \(P_0d_N\), dividing by a fixed bound as needed, and use (91). This gives \(o_m(1)\) there too, since the reference pressure cost is fixed. Conditional on the annulus the interiors are independent of the outside, so the same estimates hold against any bounded remote multiplier on \(\mathcal D\). Send the time period to infinity at fixed other parameters as above. For the first assertion one can take the supremum over the multiplier after passing to the limit, using the same error for each multiplier. This proves (106).


### From the signal to the power trace

**PROVED.** Fix a sufficiently late level \(m\). Take packet centers on a single observed spatial slice, separated by at least \(8\eta_m\), so the other packets' links are always at least \(4\eta_m\) away from a given center. For example, use the integer physical spatial grid at late \(m\), giving \(b'=V_s\) centers. Use two such arrays at times \(-2L,2L\) in observed lattice units. Generate a bit \(X_i\in\{-1,1\}\) per packet on the positive slice with conditional mean \((B_i-\mu_0)/4\), independently given the packets, and bits \(Y_i\) by the same rule on the negative slice with separate randomness. Here the subscript denotes spatial center. The one-array laws agree and we denote that law by \(\pi\). For a fixed order of centers let
\[
            u_i(X_{<i})=\mathbb E[X_i\mid X_{<i}],\qquad
            f_i(X)=\frac{X_i-u_i(X_{<i})}{\sqrt{1-u_i(X_{<i})^2}} .
\]
All bit arrays have positive probability and \(|u_i|\le1/2\). Hence \(|f_i|\le2\). By (106), \(\mathbb E |u_i|=o_m(1)\) uniformly, since any bounded function of the earlier bits averages to a bounded remote multiplier. Also \(\mathbb E X_iY_i=c_0/16+o_m(1)\). As \(|f_i(X)-X_i|\le C |u_i|\), for all sufficiently late fixed \(m\) there is a fixed \(a>0\) with
\[
                             \mathbb E f_i(X) f_i(Y)\ge a
                                      \quad(1\le i\le b').         \tag{107}
\]
For any subset \(J\) of the centers set \(F_J(X)=\prod_{i\in J} f_i(X)\), including the constant one. These functions are orthonormal in \(L^2(\pi)\): in descending index order integrate factors that occur twice by their conditional second moment one, and the largest index occurring just once gives conditional mean zero.

Cut the fine process at observed times \(-L,L\). The cones of the two arrays lie on the outer sides of the cuts since \(R_m d_m=o(L)\). Conditional expectation from an array to its nearest cut gives a common contraction \(\mathcal C\) from \(L^2(\pi)\) to \(L^2(dx)\), where the conditional mean given the slice \(x\) is multiplied by \(\psi_0(x)\). The contraction follows from conditional Jensen. The two maps agree by reflection in time, because the packet depends only on spatial bonds and the local block law intertwines reflection. For the latter one may extend each finite read into the reference cube for the equivariance identity, then use independent block draws where read cones are disjoint. Alternatively the reflected local tags are obtained by reflecting the offsets and permuting the coordinate orders in the patch. By the Markov kernel displayed above, with \(r=2L d_N/d_m\),
\[
 q_J:=\mathbb E F_J(X)F_J(Y)
       =\langle\mathcal C F_J,(T/\lambda_0)^r\mathcal C F_J\rangle
       \ge0 .
\]
Set \(k=\lceil n/r\rceil\), at least two here. By the eigenbasis, convexity of \(t^k\) for \(t\ge0\), and \(\|\mathcal C F_J\|\le1\),
\[
 \sum_J q_J^k
    \le \sum_J\langle\mathcal C F_J,(T/\lambda_0)^{rk}\mathcal C F_J\rangle
    \le \operatorname{Tr}(T/\lambda_0)^{rk}
    \le Z(n)/\lambda_0^n .                                       \tag{108}
\]
The first inequality adds any missing weight at zero in Jensen's inequality. For the second, the sum of the squared coefficients of the \(\mathcal C F_J\) at any fixed normalized eigenvector is at most one by the adjoint contraction and orthonormality.

For \(0<t\le1/8\), expand the product and use (107) with \(\log(1+z)\ge z-2z^2\) for \(|z|\le1/2\):
\[
 \begin{split}
 \log\sum_J t^{|J|} q_J
   &=\log\mathbb E\prod_i(1+t f_i(X) f_i(Y))\\
   &\ge b'(a t-32t^2).
 \end{split}
\]
By Hölder the left side is at most
\[
             k^{-1}\log\sum_J q_J^k+
                       (1-1/k)b'\log(1+t^{k/(k-1)}).
\]
Take \(t=\omega^{k-1}\) for a fixed \(0<\omega<1/8\) with \(33\omega<a/2\). Then \(t^{k/(k-1)}=\omega t\), so
\[
               \log\sum_J q_J^k\ge k b' a\,\omega^{k-1}/2.
\]
As \(k\le1+p d_m/(2L)\) and \(m\) is now fixed, (108) proves (105). \(\square\)

**PROVED consequences and scope.** For the raw opposite spatial slices let \(Q_0\) be the joint law. Every product law \(v_1\otimes v_2\) on the two arrays satisfies
\[
 d_{\rm TV}(Q_0,v_1\otimes v_2)\ge
          1-\exp(-c V_s e^{-C p}) .                             \tag{109}
\]
Indeed use the densities of the absolutely continuous parts of \(v_i\) against Haar. Their square roots have norm at most one, and their pairing through \(T^{n/2}/\sqrt{Z(n)}\) is the Hellinger integral, at most \(\lambda_0^{n/2}/\sqrt{Z(n)}\). Singular parts add no overlap. The minimum of the measures has mass at most this integral. Use (105) and adjust constants. Also \(A_{\beta_N}(p d_N)\ge c p^3 e^{-Cp}\) on cubes, since the pressure with the given transverse size and time length tending to infinity is at least \(f_{\beta_N,\infty}\).

Neither (105) nor (109) projects out spatially invariant information. In particular a shifted joint law is **not** a product law. The power trace lower bound is compatible with exponential forgetting in the cube question. The uniformity in \(N\) in (109) by itself does not upgrade (38) to a statement with the ultraviolet limit first.


## What survives if the cutoff goes first in the fixed-shift experiment

**PROVED under S.** Return to the geometry and frozen parameters of (38). Fix the time period \(p=P\), let \(M_{\min}=\min_i M_i\), and take the shift by one physical unit. Write \(\delta_{m,N}^{\boldsymbol M}\) for TV under this shift on the blocked windows. There is the following estimate, valid even for simultaneous limits:
\[
 \boxed{\displaystyle
   \liminf_{\substack{M_{\min}\to\infty\\N\to\infty}}
        \delta_{m,N}^{\boldsymbol M}
       \ \ge\ 1-C(p)\exp(-c(p)d_m^{1/3}) .}                       \tag{110}
\]
This holds for all sufficiently late fixed \(m\), with \(p\) fixed. One can take \(C(p)=C e^{C p}\), \(c(p)=c>0\) if the parameters of one fixed reference cube can be used for every \(p\) as in (105), with the same block maps. There is always the choice of the \(p\)-cube itself as reference for the fixed-\(p\) result. Thus, for raw Wilson slabs of **any fixed positive fractional half-width less than \(1/4\)**, the joint limit of the fixed-shift TV is **one**, including the order \(N\) first. In (110) the onset in \(m\) or the bound can depend on \(p\). I do not get a negative answer for a single fixed blocked level at unbounded \(p\) in the cutoff-first interpretation from (110) alone.

The proof uses (105), spatial reflection of a common part of the two laws, and an information bound on cuts in space. There is no claim of independence or uniqueness of spatial Gibbs phases. The distinction between an ordinary product and a shifted law in (109) is important here.

### A bound for an arbitrary common part

**PROVED.** Use \(Q\) for the full joint law of the levels and \(q\) for its observed two-slab marginal, with \(N>m\). Put \(q'=(\sigma_1)_2q\), \(\alpha_0=1-d_{\rm TV}(q,q')\). All densities are positive. Change \(Q\) to a probability \(R\) by the Radon–Nikodym derivative
\[
                   \frac{\min(q,q')}{\alpha_0 q}
\]
evaluated on the observed arrays. Thus \(D(R\|Q)\le\log(1/\alpha_0)\), using \(D\) for relative entropy, and the observed law under \(R\) is dominated by **both** \(q/\alpha_0\) and \(q'/\alpha_0\). Denote the full observed arrays by \(A,B\), and the two raw central spatial slices by \(X,X'\). We claim
\[
 \begin{split}
 c V_s e^{-C p}\ \le\ \log(Z(n)/\lambda_0^n)
       &\le I_R(X;X')+\log(1/\alpha_0)\\
       &\le I_R(A;B)+2\log(1/\alpha_0)
                +C V_s \alpha_0^{-1}e^{-c d_m^{1/3}}.              \tag{111}
 \end{split}
\]
Take constants for the chosen reference. Here \(n=p d_N\). For the first line use (105) and the Hellinger estimate of (109) against the product of the two **\(R\)-marginals**. In fact for probabilities \(P_1,P_2\) and any third probability \(P'\) absolutely continuous relative to both, Jensen gives
\[
             -2\log \int\sqrt{dP_1\,dP_2}
                    \le D(P'\|P_1)+D(P'\|P_2)
\]
by integrating the geometric mean of the two density ratios with respect to \(P'\). Use the joint law of \(X,X'\) under \(R\) for \(P'\), and project \(D(R\|Q)\).

For the second line of (111) we give some details on retaining the conditioning history. This avoids paying a separate \(\log(1/\alpha_0)\) at each of arbitrarily many levels. Starting with the central slices use half-widths \(\sum_{k>h,\,k\le N} 6u_k\) at level \(h>m\), with \(u_k=d_k^{-1/3}\), and the full observed slabs at \(m\). At \(h>m\) record in each window all the reduced site groups with bases there and the original tree variables in cells needed for inversion at both endpoints of the window's links. This contains the desired original links and consumes at most \(O(l_{h-1}/d_h)\) extra physical distance. The tree sets for the two sides are disjoint. Denote the current records by \(A_h,B_h\), with \(A_m=A,B_m=B\). Use \(\mathcal A,\mathcal B\) for the respective **whole lists from \(m\) through \(h-1\)**, and \(Z=(\mathcal A,\mathcal B)\).

The mean absolute log of the following likelihood ratio under \(Q\) is small:
\[
 \mathbb E_Q\left|\log
    \frac{Q(A_h,B_h\mid Z)}
           {Q(A_h\mid\mathcal A)\,Q(B_h\mid\mathcal B)}\right|
             \le C V_s d_h^4 b_h^C e^{-c d_h^{1/3}}.               \tag{112}
\]
Indeed factor both laws sequentially, first the groups of one window, then the other. Under \(Q\) all original tree values in this draw are independent Haar, independent also of the lower levels and reduced groups, and their ratios are one. For the reduced groups the two conditionals being compared both include the previous groups of their own window and the full nearby original \(U_{h-1}\), which is recoverable from the recorded variables. They are both mixtures of conditionals given the full \(U_{h-1}\), their previous groups, and optionally the opposite distant groups. The extra lower-level draws do not affect the conditional given the full \(U_{h-1}\). The radius \(5u_h\) is within the preceding window, by the width choice, and all opposite groups are distant. Consequently both conditionals are within the error of (95) on average of the **same** near kernel, by conditional Jensen. The conditional densities are bounded by \(e^{\pm b_h^C}\) as in (104). For two normalized densities \(f,g\) in those bounds,
\[
           \int f\,|\log(f/g)|\le
                         C(1+b_h^C) \int |f-g|.
\]
For \(f\le g\) use \(f\log(g/f)\le g-f\), and for \(f>g\) split \(f=(f-g)+g\) and use the same inequality on the second term. The number of groups here is \(O(V_s d_h^4)\) because the accumulated widths are bounded. This proves (112).

The increase in \(I_R(\mathcal A;\mathcal B)\) on appending \(A_h,B_h\) is at most
\[
     \mathbb E_R\log
             \frac{R(A_h,B_h\mid Z)}
                  {Q(A_h\mid\mathcal A)\,Q(B_h\mid\mathcal B)} .
\]
Indeed with \(R\) in place of \(Q\) in the denominator it is exactly the increase by the chain rule. The substitution adds two nonnegative conditional relative entropies. Split the ratio through \(Q(A_h,B_h\mid Z)\). The terms with \(R/Q\) telescope, summing to at most \(D(R\|Q)\) by the chain rule on the entire recorded list. The other terms are bounded by the right side of (112) times \(1/\alpha_0\), since \(R\le Q/\alpha_0\). Their sum is at most \(C V_s\alpha_0^{-1}e^{-c d_m^{1/3}}\) after adjusting constants, by the growth of the meshes. The final lists project onto \(X,X'\). This proves (111).


### Information across spatial cuts

**PROVED.** Fix \(p,m\) and consider sequences with \(\alpha_0\ge\eta>0\), \(N,M_{\min}\to\infty\). We will show
\[
                               I_R(A;B)=o(V_s).                    \tag{113}
\]
Constants in this part may depend on \(\eta,m,p\). First take a spatial rectangle of base points of side lengths \(L_1,L_2,L_3\) in whole physical units, all at least a sufficiently large fixed constant. Write \(D_0=L_1L_2L_3\) here. Include the two observed windows in it, and let \(C_0\) be their combined array in the rectangle. For a collection of other such rectangles separated from it by a fixed sufficiently wide physical gap \(g_0\), write \(C_1\) for their combined observations. At fixed lengths take spatial periods sufficiently large that the first rectangle and its \(g_0\)-enlargement embed. Then under the unmodified law
\[
                 I_Q(C_0;C_1)\le C_{m,p}D_0\sum_i L_i^{-1}.      \tag{114}
\]

For proof choose integer \(g_0\) much larger than \(1+R_m\) and the total reverse widths from a fixed late level. The top reads for the two arrays are separated by two concentric spatial shells about the first rectangle, each running through the **whole time circle**. For example use bases at max-distance between \(g_0/3\) and \(g_0/3+4/d_N\) from it, and likewise at \(2g_0/3\). Given either shell of raw links, the raw links to its two sides are independent since no plaquette sees both. The block randomness for the two sets of observations is separate. Thus the observations form a Markov chain through the two raw shells in order, and their information is at most that between the shells, by the chain rule.

Reconstruct these shells as in (104), enlarging each by \(6u_h\) at step \(h\). This only needs that both enlargements stay separated and that each current group has its \(5u_h\)-neighborhood in its own coarser observation. The number of groups at any level \(h\) is \(O_{m,p}(D_0 d_h^4\sum_i L_i^{-1})\), since these regions stay in shells of bounded physical width through a fixed time period. This count follows by covering each shell by the six face strips of bounded thickness, allowing one mesh step in rounding. The sums in the proof of (104) with this count, plus the fixed-level noise bound, prove (114).

Tile space by as many such rectangles as fit with cyclic separating gaps \(g_0\) along each coordinate. For instance start them at multiples of \(L_i+g_0\) and use \(\lfloor M_i/(L_i+g_0)\rfloor\) in direction \(i\). Label the resulting pairs of observed arrays \(C_j=(A^j,B^j)\), \(j=1,\ldots,J\). Temporarily omit the gaps and the leftover portion. For a distribution \(P'\) on these records write \({\rm TC}_{P'}=D(P'_{\{C_j\}}\|\prod_j P'_{C_j})\), its total correlation. By the chain rule and (114),
\[
      {\rm TC}_Q\le C_{m,p}J D_0\sum_i L_i^{-1},\qquad
      {\rm TC}_R\le \log(1/\eta)+\eta^{-1}({\rm TC}_Q+1).
\]
For the second inequality compare first against the product of the \(Q\)-marginals, which adds the sum of marginal relative entropies to \({\rm TC}_R\). Split the log ratio through \(Q\) on the retained records. Its first part costs at most \(\log(1/\eta)\), and the second is bounded by \(1/\eta\) times the mean of the positive part under \(Q\). The negative part has mean at most one by \(-t\log t\le1\) on \([0,1]\) against the product law.

By expanding the log ratios,
\[
        I_R((A^j)_j;(B^j)_j)\le
                         \sum_j I_R(A^j;B^j)+{\rm TC}_R .
\]
In fact equality holds after subtracting the two nonnegative total correlations within the first and the second families on the right. Restoring the omitted variables costs at most a constant times their number in the information bound. To verify this with continuous links, let \(O\) be all omitted variables and \(D\) all retained variables. The increment is at most the mean relative entropy of \(R(O\mid D)\) to product Haar, since using the two appropriate side conditionals in the denominator instead would give the exact increment. Each full observed density \(q,q'\) has log-ratio bounded by \(C_m\) for changing one link, by the last noises. So does their minimum, and therefore this conditional relative entropy is at most \(C_m |O|\). At fixed \(m,p,L_i\), the upper limit of \(|O|/V_s\) is at most \(C_{m,p}g_0\sum_i L_i^{-1}\), by the retained volume fraction. This proves
\[
  \limsup \frac{I_R(A;B)}{V_s}
       \le \limsup \frac{I_R(A^1;B^1)}{D_0}
                    +C_{\eta,m,p,g_0}\sum_i L_i^{-1}.            \tag{115}
\]
We used simultaneous spatial translation invariance of \(R\), inherited from \(q,q'\), and \(J D_0\le V_s\).


### Reflection forces zero information per unit volume for the common part

**PROVED.** Take a subsequence realizing the left upper limit of (115) and on it a common subsequential local limit \(q_\infty,r_\infty\) of the observed laws under \(Q,R\). On every finite spatial block the densities converge uniformly after subselection. For \(q\) this was shown after (1). For the \(R\)-law, each last noise is uniformly log-Lipschitz in the observed link at fixed \(m\), by smoothness of the price and the parameter band. Thus changing one link a distance \(b\) changes either of \(q,q'\) by a ratio between \(e^{-C_m b}\) and \(e^{C_m b}\). This holds for the minimum and its finite marginals as well. Normalization gives positive lower and finite upper bounds on each fixed block. Use Arzelà–Ascoli, a diagonal subsequence and consistency. In particular the finite-block mutual informations converge to those under \(r_\infty\). Domination passes to the limit first on cylinders and then on their sigma-field:
\[
         r_\infty\le \eta^{-1}q_\infty,\qquad
         r_\infty\le \eta^{-1}(\sigma_1)_2 q_\infty .
\]

Let \(\theta\) be spatial reflection at zero in the direction of the fixed shift. It acts on both observed arrays and preserves their index domains, with inversion of the reflected spatial bonds. In \(q_\infty\) it fixes **every function invariant under the simultaneous translation by one physical unit in this axis**, almost surely. Indeed spatial reflection positivity holds for the observables supported beyond a fixed positive buffer by the input cones and the top cut argument of (8). It passes to the limit by the local convergence. An invariant function in \(L^2\) is measurable on that buffered half-space by translating its local approximants far into it. So is its reflection. Applying reflection positivity to their difference gives its negative squared norm nonnegative. This proves the claim.

The density of \(r_\infty\) relative to \(q_\infty\) is bounded and invariant under this simultaneous translation, since both measures are invariant. It follows that \(r_\infty\) is \(\theta\)-invariant. The translated domination gives invariance under \((\sigma_1)_2\theta(\sigma_1)_2^{-1}\) by the same proof conjugated by the shift. Composing the reflections gives **separate** translation invariance of the second slab by two physical units. Together with simultaneous invariance this gives separate translation invariance of the first by two units as well. This step uses the whole common law. It does not require temporal reflection positivity in individual spatial phases.

Fix the two transverse rectangle lengths \(L_2,L_3\) and consider columns of length two in the first direction in the first slab, denoted by \((Y_j)_{j\in\mathbb Z}\). Take \(L_1=2k\), so \(A^1=(Y_1,\ldots,Y_k)\) after a translation. Under \(r_\infty\) the pair of this entire column process and \(B^1\) is invariant under shifting the **column process only**. Let \(\mathcal I_Y\) denote its invariant sigma-field. Then \(A^1\) and \(B^1\) are conditionally independent given \(\mathcal I_Y\). Indeed for any bounded function \(F\) of the process and test \(G\) of \(B^1\), replace \(F\) in the expectation of \(FG\) by its shift average and then by its \(L^2\) limit \(\mathbb E[F\mid\mathcal I_Y]\). Inserting any invariant factor proves the conditional statement. Also \(\mathcal I_Y\) is contained in the negative past \(\sigma(Y_j:j\le0)\) up to completion, by translating local approximants.

Here are entropy details to show
\[
                    I_{r_\infty}(A^1;B^1)=o(k)
                  \qquad(L_2,L_3\ {\rm fixed}).                  \tag{116}
\]
Use entropy relative to product probability Haar, with the sign \(H_k=-\int p_k\log p_k\) for the density of \(k\) columns. It is finite and at least \(-C k\) for a constant depending on the column, by the finite per-link log ratios. The increments \(H_k-H_{k-1}\), with \(H_0=0\), decrease by stationarity and conditioning, since they are the conditional entropies of a column given successively longer pasts. Thus they decrease to a finite number \(h\), and \(H_k/k\to h\). The information between \(k\) columns and any preceding \(l\) columns is
\[
                  H_k+H_l-H_{l+k}\le H_k-kh .
\]
The same bound holds for the whole negative past. One verification is to take finite measurable partitions of the two variables, approximate the past partition in probability by finite-past partitions, and pass to the limit in the finite probability tables. Relative entropy is the supremum over such finite product partitions. To see the latter fact, conditional averages of a density on increasing generating finite partitions converge to it in \(L^1\), by approximation by simple functions from the generating algebra and contraction. Along a pointwise convergent subsequence Jensen and Fatou for \(t\log t\), bounded below, give the supremum. For a possible singular part, approximate a positive-mass null set by the same algebra in the sum of the two measures, giving unbounded finite-partition relative entropy. These arguments apply on the countable compact product spaces here. Data processing through \(\mathcal I_Y\) therefore gives \(I_{r_\infty}(A^1;B^1)\le H_k-kh=o(k)\). This proves (116).

In (115) pass to this local limit, send \(k\to\infty\) first and then \(L_2,L_3\to\infty\). This proves (113).

Finally suppose the upper limit of \(\alpha_0\) is positive. Take a subsequence on which it tends to that positive value, so the argument of (113) applies with some fixed \(\eta>0\). Divide (111) by \(V_s\) and use (113). The limiting value of \(\alpha_0\) is at most \(C e^{C p} e^{-c d_m^{1/3}}\) with reference-dependent constants. If the upper limit is zero the conclusion holds as well. This proves (110). For the raw conclusion, the proof for the blocked windows used only the space available for the summable enlargements in (111). It works with any smaller fixed positive fractional half-width by taking \(m\) sufficiently late. For each such \(m\), these smaller blocked windows are generated separately from the given raw ones by the cone bound. Apply data processing for the fixed shift and then let \(m\) grow at fixed \(p\). This proves the asserted raw limit. \(\square\)


## Exchange of the random inputs gives a long-distance reverse estimate

**PROVED under S for the same matched auxiliary geometries as in (104).** The error in (95) can in fact be made exponentially small in the distance to the missing observations, uniformly over larger rectangular volumes. This has an implication for a **fixed** observation level in the fixed-shift experiment even if the spatial limit is taken after the ultraviolet limit. I give the precise parameter proviso below. The proof uses only one fixed represented cube and the local forward rules on the larger tori. In particular there is no hypothesis of small TV from a local sampler for the **unconditioned** field.

Fix the reference physical side \(P_0\). In this section take arbitrary four rectangular physical lengths \(r_i'\ge P_0\) divisible by four. The larger torus uses the same \(\beta_N\) **and step parameters** as this reference. These parameters may change with \(N\). As in (95), take any fixed set \(\mathcal C\) of previous nonforest site groups \(X_j\) on level \(h\) and any set \(\mathcal H\) of observed \(V'=U_{h-1}\) links. Use \(Z\) to denote all these pins. Distances in this section are physical max-distances, with site groups located at their bases. Suppose for \(i\notin\mathcal C\) all unobserved coarse bases are at least \(s\) away from \(i\). Let \(D\) denote any list of level-\(h\) site groups or level-\((h-1)\) observations at distance at least \(s\). For all sufficiently late \(h\), uniformly in the volumes, the choice of pins and \(N\ge h\),
\[
 \boxed{\displaystyle
   \mathbb E\,d_{\rm TV}\big({\cal L}(X_i\mid Z,D),{\cal L}(X_i\mid Z)\big)
                   \le C\exp(-c d_h^{1/3}s).}                     \tag{117}
\]
Constants may depend on the fixed reference. It suffices to prove this for \(s\ge1\). For \(5u_h\le s<1\), compare both conditional laws to the near kernel by (95) and the triangle inequality. For \(s<5u_h\) enlarge \(C\).

Here is the idea of the proof for \(s\ge1\). On the small reference torus we know how to sample the full finer history to high TV accuracy given the observations. Use that sampler to choose coordinates in which the prior is independent uniforms. In these coordinates the log of the exact density relative to the sampler is local even though it need not be uniformly small. On the large torus we compare two histories with common pins by exchanging their random inputs in small cells. A site at which a local exchange has high cost will be a rare event. The issue is to bound **many** such events in the two conditional copies. Reflection positivity will be used for events of just **one unconditioned copy**, not asserted for the conditional pair.

### A joint estimate for local errors from one copy

**PROVED.** The following consequence of the proof of (92) is useful. In this paragraph put \(n_0=P_0d_N\) and \(\boldsymbol r=d_N\boldsymbol r'\). Tile the larger torus by physical unit cubes, with a common offset on the fine lattice. On distinct cubes let \(0\le H_j\le1\) be functions of fine bonds in those cubes, with the entire reads in the closed cubes. If their individual expectations on the reference cube, placed with those same local coordinates, are \(\le\epsilon\le1\), then
\[
          \mathbb E_{\boldsymbol r}\prod_{j=1}^k H_j
             \le
          \left[e^{A_{\beta_N}(n_0)/P_0^4}\,
                          \epsilon^{1/(16 P_0^4)}\right]^k .      \tag{118}
\]
The roles of \(j\) here are cube labels. The functions need not be identical.

To verify this, first bound the product expectation by the product of the chessboard bounds of the individual functions. Namely each bound is the expectation of that function disseminated by alternating reflections to every unit cube, to the reciprocal power of the number \(M=\prod_i r_i'\) of unit cubes. The maximizing-pattern proof of (16) works for the finite list of labels together with a unit factor, identifying each cube with a model cube by alternating reflections in the coordinates. Normalize the expectation of any pattern by the product of its individual bounds. The denominator is multiplicative under mirroring in the squared inequality. A maximal ratio stays maximal on mirroring either half. Make the pattern constant in each coordinate by doubling a longest run of equal layers as there. Constant patterns have ratio one. For zero bounds use strictly positive approximations and then a limit. Even side counts give the required consistency at periodic seams.

For one disseminated pattern, group the unit cubes along each axis into \(K_i\) consecutive intervals of width \(P_0/2\) physical units, with \(K_i\) the largest power of two fitting, dropping the functions in any remaining strip. Start on a unit face. Since the original pattern reflects at every unit face, including the grouping faces, the compression step of (92) applies. At the end there are retained functions on a box of widths \(P_0/2\) on the reference cube, whose product expectation is at most \(\epsilon\) by retaining just one of them. Reflections and translations of that function give the same reference expectation. As in (92), the pressure cost in the log is at most \(M A_{\beta_N}(n_0)/P_0^4\), and the power of the retained expectation is \(\prod_i(K_i/2)\ge M/(16P_0^4)\). Taking the \(M\)-th root gives (118).

In particular the estimate applies to local functions of a forward history with extra randomness, after first taking their separate expectations over the forward random inputs on disjoint reads. It suffices that all reads including these inputs lie within the corresponding unit cubes. The parameter matching is used in identifying each such single conditional expectation with the reference function.


### Coordinates from the reverse sampler

**PROVED.** For positions of the coarser pins keep all of \(V'\) as an array. Its entries outside \(\mathcal H\) will be free variables with Haar reference. Given full \(V'\) and the groups in \(\mathcal C\), make a normalized trial sampler on the remaining variables from \(h\) up to \(N\), including the forward uniforms for all steps down to \(h-1\). This is a modification of the reverse part of (90). We specify the details that matter for locality.

* At each level \(k\ge h\), use the same partition in every physical unit interval into an even number of consecutive integer intervals of lengths between \(\lfloor\sqrt{d_k}\rfloor\) and \(2\lfloor\sqrt{d_k}\rfloor\). Such a count exists at late levels by the length bounds. Use the parity colors on product boxes, as before, and the buffer \(\lfloor\lfloor\sqrt{d_k}\rfloor/3\rfloor\). These partitions and the order repeat every physical unit.
* For level \(h\) use the forest-gauged groups and forward uniforms, drawing in a box just the variables other than the given groups from \(\mathcal C\). Use their conditional law **on the reference cube** given the nearby \(V'\), nearby groups from \(\mathcal C\), and nearby already filled groups and uniforms from previous colors. Here nearby means in the buffered box. No pins outside it enter the table. At subsequent \(k>h\) use the same rule with the preceding complete link level and no extra prescribed groups at \(k\). Always draw the independent original tree variables separately and undo the forest gauge to supply the next level's input.
* On larger geometries every conditional table is the function just described, placed by local coordinates from the reference torus. For an arbitrary pattern \(\mathcal C\), only its restriction to the buffer is used. Each needed restriction fits on the reference cube. Uniform inputs for a box are attached to its base corner, and the separate tree inputs at their bonds.

On the reference cube this sampler, with \(V',\mathcal C\)-values supplied from their **true** joint law, differs from the true full joint law by at most
\[
                            \delta_h^*=\exp(-10 d_h^{1/3})         \tag{119}
\]
in TV for late \(h\), uniformly in the specified locations. Indeed (74) with the additional common pins and uniforms as in (90) gives error at most \(C(P_0d_k)^4 e^{-c b_k^{-C}\sqrt{d_k}}\) per draw in a box, with true prefixes. At \(h\) include the nearby given groups as previous pins and the distant ones in the target. The conditional comparison allows the uniforms of previous colors among the local pins, since they are part of the site variables in that proof. Separate independent trees do not affect the comparison. At \(k>h\) the preceding full level is sufficient in the true reverse law. Summing the errors as in (90) proves (119), since even after the polynomial counts the exponent dominates any fixed multiple of \(d_k^{1/3}\). This is a statement averaged over all values of the given data. No pointwise approximation at atypical data is asserted.

Use a sampling map **invertible modulo null sets** for each conditional table. One explicit way is to use fixed probability coordinates for Haar, followed by successive conditional cumulative probabilities in the box. For \(SU(2)\) the Haar probability is the uniform sphere law in unit quaternions, by orthogonal invariance and uniqueness. Spherical coordinates with their one-dimensional cumulative probabilities give independent uniform coordinates off the coordinate singularities of measure zero. Each conditional table of the remaining continuous variables, including the forward uniform variables, has density bounded above and below by positive finite constants at each finite cutoff, as in (90). The one-dimensional conditional cumulative functions are continuous strictly increasing bijections of the unit interval. Their inverses are measurable by comparison on rationals. Thus both the map and its inverse use just the same box and conditioning variables, and their reference measure relation is exactly the stated conditional density, by iterated integration. Measurable choices on null sets are immaterial. The separate tree maps have the same property.

Denote by \(z\) the trial inputs together with the unobserved \(V'\)-links. Conditional on the common pins \(Z\), take product reference for \(z\). The exact conditional density in these coordinates is proportional to \(\exp L(z)\), where
\[
          L=\log W-\log v .
\]
Here \(W\) is the unnormalized augmented weight from \(N\) down to \(h-1\) and \(v\) is the trial density of the remaining variables given full \(V'\) and the \(\mathcal C\)-groups. Evaluations are after the trial coordinate map. The forest transformations preserve product Haar with the tree entries retained. The formula follows by the conditional density transformations, since the value of \(V'\) itself is either supplied or integrated with product Haar. In particular it uses **no normalizing constant depending on a free \(V'\)** other than the already normalized local tables in \(v\).

As a sum of individual log factors, \(L\) has physical read radii at most
\[
                            C\sum_{k\ge h}d_k^{-1/2}=o_h(1)       \tag{120}
\]
in inputs and prescribed data. Indeed each level uses a fixed number of colors, the displayed box sizes, and the smaller cell and patch reads, as counted in (90). Recovering any one input from the full history uses only the inverse box map, its nearby conditioning variables and the tree operations. Recovering it from the top field and the forward random inputs has the same radius bound after increasing \(C\), by the forward cones. This includes the reading of which groups are given. In all local comparisons below these readings can be copied to the reference, extending a local pin pattern arbitrarily outside the enlarged neighborhood. For the physical unit translations the centered forests, trial partitions, embeddings and tables all agree. The inverse-coordinate use of the augmented law is legitimate by absolute continuity at each finite cutoff. Also a finite list of exchanges of inputs in two copies still avoids the exceptional null sets, by equivalence of the two-copy law with product reference given the pins.


### Rare costly exchanges

**PROVED.** Divide each physical unit into \(K_0\) equal intervals in each coordinate, with \(K_0\) a fixed sufficiently large integer, for example \(10^3\). Call the resulting small half-open cubes cells in the rest of this argument. Use max-distance on the graph of their indices, with periodicity. Choose \(h\) so late that (120), including the inverse and forward bounds, is smaller than a tenth of a cell side. Group inputs into cells by their attached locations. Every local summand of \(L\) touches cells of diameter at most two. Its full change when the inputs of a cell \(x\) are replaced thus uses only the cells in \(\mathcal N_x\), the ball of radius two about \(x\), and the local prescribed data there, allowing one extra cell for endpoint conventions. For specificity one can take \(\mathcal N_x\) of radius three, with this padding included.

Draw two conditionally independent inputs \(z,z'\) from the **true** density given \(Z\). Call \(x\) interior if the cells up to distance ten from it contain no unobserved \(V'\). Put \(\epsilon_h=\exp(-d_h^{1/3})\). For an interior cell consider every choice of one of the two inputs in each cell of \(\mathcal N_x\). Call \(x\) costly if for some choice, exchanging the choice at \(x\) changes \(L\) by more than \(\epsilon_h\) in absolute value. It is enough to compute the change of summands reading \(x\), even on a large torus. This event stays unchanged if the two inputs are exchanged independently in any cells. We claim that for every set \(E\) of interior cells, **after averaging over \(Z\)**,
\[
              \Pr(\text{all cells of }E\text{ costly})
                               \le e^{-c d_h^{1/3}|E|} .           \tag{121}
\]

To prove this, define two one-copy local quantities, both in \([0,1]\).

* \(m_x\) is the probability of the costly-cell test with two independent **product reference** arrays on \(\mathcal N_x\), using the given nearby common data.
* \(g_x\) is the TV of the exact conditional law of the inputs on \(\mathcal N_x\), given the exterior inputs and the common data, from product reference there. It is computed just by normalizing the exponential of the summands of \(L\) reading \(\mathcal N_x\).

By (120), \(m_x\) and \(g_x\) use only the local inputs and pins up to distance at most ten from \(x\), and all their reads in the top and forward generation can, for late \(h\), be taken within twelve cells. In particular they agree with the reference rules with full \(V'\) supplied, even when some more distant \(V'\)-entries are unobserved. Indeed those entries do not vary in the conditional for \(g_x\) and do not enter any affected factor. Both can be evaluated on a **single** true history after recovering inputs by the local inverse. For \(m_x\) only the prescribed data are needed.

On the reference cube,
\[
                      \mathbb E m_x\le C\delta_h^*/\epsilon_h,
                \qquad \mathbb E g_x\le 2\delta_h^* .             \tag{122}
\]
For \(m_x\), use the trial with full \(V'\) and the \(\mathcal C\)-groups from their true joint law. By (119), the log of the likelihood ratio to this trial differs from zero in absolute value by more than \(\epsilon_h/2\) with probability at most \(C\delta_h^*/\epsilon_h\) under the trial, as in (88). That log is \(L\) minus a constant depending on the supplied data. A fixed mixed choice of the independent inputs has the same product distribution, as does the choice after switching at \(x\). Extend each by any common independent product inputs outside \(\mathcal N_x\). The two constants cancel. The number of mixed choices being tested is an absolute constant, giving the first bound. For \(g_x\), the joint law of the supplied data and all inputs is within \(\delta_h^*\) of the law with the same supplied data and independent uniform inputs by (119) and inversion. Replacing just the inputs in \(\mathcal N_x\) by independent ones therefore changes that joint law by at most twice this error by the triangle inequality and contraction. This TV is the mean conditional TV in the second bound.

From \(E\) retain a subset \(E'\) of size at least \(|E|/K_0^4\) whose cell positions inside physical units are identical. The retained neighborhoods have disjoint reads. For either choice \(b_x=m_x\) or \(g_x\), and every subset \(E''\subseteq E'\), the one-copy law on the large torus satisfies
\[
                      \mathbb E\prod_{x\in E''} b_x
                              \le e^{-c d_h^{1/3}|E''|}.          \tag{123}
\]
Indeed choose unit cubes containing the read neighborhoods with room to spare, using an offset rounded to a fine step. Apply (118) to the functions averaged over the disjoint forward random inputs given the top. A placement for measuring each separate reference expectation can be translated by whole physical units to preserve its alignments, since all the chosen cell positions agree. The reference expectation uses its own prescribed local pin pattern, and (122) holds for every such pattern. The constant \(A_{\beta_N}(n_0)\) is bounded independently of \(N\) by (91), and \(P_0\) is fixed. This proves (123).

Condition now on \(Z\) and all the inputs outside the union of the \(\mathcal N_x\) for \(x\in E'\) in **both** copies. The conditional law inside factors over these neighborhoods and between copies, by the range of the log factors. At \(x\) the conditional chance of the costly event is at most \(m_x+g_x(z)+g_x(z')\), by the triangle inequality for products. Expand the product of these bounds. In each term keep just a most numerous type among the three, dropping the other factors since they are bounded by one. Each copy has the true one-copy marginal after averaging over the common pins. Apply (123) to the retained factors and sum at most \(3^{|E'|}\) terms. The exponential in \(d_h^{1/3}\) absorbs this count at late levels and proves (121).


### The binary exchange variables

**PROVED.** Randomly exchange the two input arrays in each cell with independent fair signs. Given the resulting relabeled arrays and \(Z\), the signs that restore the two original copies have mass proportional to
\[
                 \exp\big(L(z^\sigma)+L(z^{-\sigma})\big),
\]
where \(z^\sigma\) takes the first relabeled cell input for sign \(+1\) and the second for sign \(-1\). This is Bayes' formula, since each exchange preserves the two product reference measures together. Use the finite expansion
\[
          L(z^\sigma)+L(z^{-\sigma})
                         =c_\varnothing+
                          \sum_B c_B\prod_{x\in B}\sigma_x .       \tag{124}
\]
Every nonempty \(B\) here has even cardinality, by the global flip, and diameter at most two by (120). Indeed the products of signs form an orthonormal basis for the uniform sign measure by independent summation, and a summand depending only on a set of signs has coefficients only on subsets of that set. Each cell belongs to at most an absolute constant \(D\) of the possible \(B\)'s. If \(B\) contains an interior cell \(x\) that is not costly, \(|c_B|\le\epsilon_h\). To see this average the discrete difference in (124) under flipping \(x\) against the sign product and divide by two. Each of the two changes of \(L\) is bounded by \(\epsilon_h\).

For each term put a random active edge on its whole set \(B\), using
\[
  e^{c_B\prod_{x\in B}\sigma_x}
     =e^{-|c_B|}\left(1+(e^{2|c_B|}-1)
              \mathbf1_{\{\prod_{x\in B}\sigma_x=\operatorname{sign} c_B\}}\right),
\]
omitting coefficients zero. Expand the product of these positive terms. Given signs the edges are independently active with probability at most \(1-e^{-2|c_B|}\). Given the edges the signs are uniform on the assignments satisfying the active constraints. In particular they are invariant under a simultaneous flip on each connected component, since every active edge has even size.

The source \(X_i\) reads only a fixed number of cells within two cells of its base. The target list likewise reads only cells within two of its bases, and any unobserved coarse links are themselves inputs. Stop a path also on reaching any noninterior cell. If no active component from the source cells reaches target cells or noninterior cells, flip every component meeting the source. This exchanges the two recovered source values and keeps the first target list unchanged. This operation preserves the sign law conditional on the relabeled data and the edge configuration. Thus the conditional TV comparison between a source and target from the first copy and the source from the second with the first target is bounded, after averaging, by the probability of such a connection. Before introducing the exchanges these copies were independent given \(Z\), so the comparison is exactly the left side of (117).

A connection for \(s\ge1\) requires a simple path of cells with jumps of length at most two in cell units and at least \(c_1 K_0 s\) steps before or up to the first hit, for an absolute \(c_1>0\), by the triangle inequality, the ten-cell margin and the choice of \(K_0\). Use an initial segment of fixed integer length \(k\) comparable to \(K_0 s\). Its \(k\) departure cells are interior. For any specified such path, if at least half the departures are costly the probability is at most \(2^k e^{-c d_h^{1/3} k/2}\), by (121). This estimate is unchanged by the random relabeling. Otherwise at least half the departures need an active incident edge of small coefficient. Because edge sizes are bounded by a fixed constant \(D'\), this requires at least \(k/(2D')\) distinct such edges. With the relabeled arrays and signs fixed, use independence of activation and probability at most \(2\epsilon_h\) for each, summing at most \((1+D)^k\) incidence choices. This also costs at most \(e^{-c' d_h^{1/3} k}\) for late \(h\). There are at most \(C(5^4)^k\) cell paths, including source choices. Absorb this factor too. This proves (117). \(\square\)

### Fixed level and unbounded time periods

**PROVED, with the following exact choice of parameters.** Suppose the rectangular fixed-shift experiment for all \(p\ge P_0\) uses one reference history's top and step parameters at each \(N\), as in (117). This includes the case that all those parameters are prescribed independently of the period and the reference satisfies the represented assumptions with S. The local kernels and Wilson law are those of the problem. Only the reference cube needs the quantitative representation. Then for every sufficiently late **fixed** level \(m\), there are positive \(c_m,C_m\) such that
\[
 \boxed{\displaystyle
     \liminf_{\substack{M_{\min}\to\infty\\N\to\infty}}
       d_{\rm TV}\big(q^{\boldsymbol M}_{p,N},
                            (\sigma_1)_2 q^{\boldsymbol M}_{p,N}\big)
                     \ge 1-C_m e^{-c_m p}
              \qquad(p\ge P_0).}                                 \tag{125}
\]
In particular this gives a negative answer for the fixed-shift, infinite-space variant with this matching even if \(N\) goes first.

To prove this, in (111) use widths \(w_h=p d_h^{-1/6}\) for \(h>m\). For sufficiently late \(m\) their sum is at most \(p/16\) uniformly in \(p\). In (112) use (117) with \(s=w_h/2\). The near conditioning contains all the original coarse observations in this radius, and an extra opposite list or a completion of the omitted coarse observations is distant. More precisely, as the common pins for (117) take all the coarse links in this radius and the previous groups of the same window. Use all remaining coarse links as the target, also including the distant opposite groups when needed. The two kernels being compared in (112) are mixtures of these enlarged conditionals as before, since the lower-level history is irrelevant given the whole coarse field. Thus their mean TV difference is at most \(C e^{-c p d_h^{1/6}}\). The site count is now at most \(C V_s p d_h^4\). Summing as in (111) gives the last error there bounded by
\[
                          C V_s\alpha_0^{-1}
                                      e^{-c p d_m^{1/6}}
\]
after absorbing polynomial factors. Equation (113) was for fixed \(p,m\) and still applies. Comparing to (105) yields the limiting upper bound \(C e^{C p-c p d_m^{1/6}}\) on the common mass. Take \(m\) so large that \(c d_m^{1/6}>C\), proving (125).

**CHECKED by the author, distinction of quantifiers.** RG/History.lean 192–231 does not impose period independence of every actual step parameter. If only the top value \(b_N\) is fixed across periods, (125) applies to the extension using the **fixed reference step parameters**, and one should not infer that varying those parameters arbitrarily with \(p\) is covered by this matching argument. The literal spatial-first conclusion (38) uses each target cube's **own** parameters and needs no such matching. For cutoff first with different available parameters at each \(p\), (110) likewise uses each cube as its own reference, with its stated \(p\)-dependence. None of these estimates for \(M_{\min}\to\infty\) concerns an equal-period cube.

